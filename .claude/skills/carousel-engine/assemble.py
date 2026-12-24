#!/usr/bin/env python3
"""assemble.py — build the deliverables from rendered slides.

Produces:
  1. carousel.pdf   — VECTOR-TEXT pdf (Chromium print engine, fonts embedded).
                      LinkedIn recompresses uploads; raster text blurs, vector
                      text survives, and the text layer feeds LinkedIn's
                      semantic ranker + accessibility mode. Falls back to
                      img2pdf (raster) only if the print path fails.
  2. contact_sheet.png — every slide side by side in order, for flow review.
  3. thumbs/slide-XX-thumb.png — 432px-wide feed-size previews for the
                      pixel critic's small-size legibility pass.

Usage:
  python .claude/skills/carousel-engine/assemble.py \
      --slides-dir out/run/slides --render-dir out/run/render \
      --out-dir out/run/final

The PDF's document title comes from copy.json's `document_title` (found beside
--slides-dir, or named with --copy). --title is a fallback for decks that have
no copy.json, and it loses to copy.json when both are present.

Exit 0 on success. Writes assemble_report.json with sizes + mode used.
"""

import argparse
import glob
import hashlib
import io
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[3]
MONO_FONT = REPO_ROOT / "assets" / "fonts" / "JetBrainsMono-Medium.ttf"


# A canvas drawn with partial alpha prints as a lossless Flate RGB image plus a
# Flate soft mask, 7 to 8.6 MB a page, and the old JPEG pass skipped anything
# with an SMask, so No.141 shipped a 39 MB carousel.pdf (2026-12-23, queue
# "pdf size"). The fix keeps the transparency exact: only the COLOUR stream is
# re-encoded (first-generation JPEG from a lossless source, q88 like the opaque
# pass, climbing to q92 and q95 when grain keeps it under the floor), the SMask
# object is not touched, and an image is left alone unless it is plain 8-bit
# 3-channel Flate with no predictor surprises,
# lands at or above ALPHA_PSNR_FLOOR in the error the page shows, and gets smaller.
ALPHA_JPEG_LADDER = (88, 92, 95)   # q88 first, the opaque pass's quality
ALPHA_MIN_BYTES = 400_000
ALPHA_PSNR_FLOOR = 40.0   # the slide WebP pass's floor; this is also first-generation


def _psnr_rgb(a, b) -> float:
    import math
    from PIL import ImageChops
    hist = ImageChops.difference(a, b).histogram()
    mse = n = 0
    for ch in range(3):
        for value, count in enumerate(hist[ch * 256:(ch + 1) * 256]):
            mse += count * value * value
            n += count
    if not n or mse == 0:
        return 100.0
    return 10 * math.log10(255 * 255 / (mse / n))


def jpeg_alpha_colour(writer) -> int:
    """Re-encode the colour stream of each large soft-masked image as JPEG. Returns the count."""
    from pypdf.generic import NameObject
    done, seen = 0, set()
    for pg in writer.pages:
        try:
            xobjs = pg["/Resources"]["/XObject"].get_object()
        except Exception:
            continue
        for key in list(xobjs.keys()):
            try:
                ref = xobjs.raw_get(key)
                x = ref.get_object()
                ident = getattr(ref, "idnum", id(x))
                if ident in seen:
                    continue
                seen.add(ident)
                if x.get("/Subtype") != "/Image" or "/SMask" not in x:
                    continue
                if x.get("/Filter") != "/FlateDecode" or x.get("/BitsPerComponent") != 8:
                    continue
                if len(x._data) < ALPHA_MIN_BYTES or "/Decode" in x or "/Mask" in x:
                    continue
                cs = x.get("/ColorSpace")
                cs = cs.get_object() if cs is not None else None
                if cs == "/DeviceRGB":
                    pass
                elif isinstance(cs, list) and len(cs) == 2 and cs[0] == "/ICCBased" \
                        and int(cs[1].get_object().get("/N", 0)) == 3:
                    pass
                else:
                    continue
                w, h = int(x["/Width"]), int(x["/Height"])
                raw = x.get_data()
                if len(raw) != w * h * 3:
                    continue
                src = Image.frombytes("RGB", (w, h), raw)
                # judge the error the PAGE shows: the page is a*C + (1-a)*B, so a colour
                # change dC moves it by a*dC, which is a composite of each over black
                # with the real mask (the backdrop B cancels and needn't be known)
                sm = x["/SMask"].get_object()
                alpha = None
                if int(sm.get("/Width", 0)) == w and int(sm.get("/Height", 0)) == h \
                        and sm.get("/BitsPerComponent") == 8:
                    adata = sm.get_data()
                    if len(adata) == w * h:
                        alpha = Image.frombytes("L", (w, h), adata)
                black = Image.new("RGB", (w, h)) if alpha is not None else None
                a_src = Image.composite(src, black, alpha) if alpha is not None else src
                jpg = None
                # grain-heavy art can miss the floor at q88; climb before giving up
                for q in ALPHA_JPEG_LADDER:
                    buf = io.BytesIO()
                    src.save(buf, "JPEG", quality=q, optimize=True)
                    cand = buf.getvalue()
                    if len(cand) >= len(x._data):
                        break
                    dec = Image.open(io.BytesIO(cand)).convert("RGB")
                    a_dec = Image.composite(dec, black, alpha) if alpha is not None else dec
                    if _psnr_rgb(a_src, a_dec) >= ALPHA_PSNR_FLOOR:
                        jpg = cand
                        break
                if jpg is None:
                    continue
                x._data = jpg
                x[NameObject("/Filter")] = NameObject("/DCTDecode")
                if "/DecodeParms" in x:
                    del x["/DecodeParms"]
                done += 1
            except Exception:
                continue
    return done


def vector_pdf(slides_dir: Path, out_pdf: Path, width: int, height: int, title: str,
               timeout_ms: int = 30000) -> bool:
    """Print each slide HTML to a single-page vector PDF via Chromium, merge with pypdf."""
    try:
        from playwright.sync_api import sync_playwright
        from pypdf import PdfReader, PdfWriter
    except ImportError as e:
        print(f"vector pdf unavailable ({e}); falling back to raster", file=sys.stderr)
        return False

    sys.path.insert(0, str(Path(__file__).parent))
    from render import launch_chromium, resolve_html  # reuse fallback + token logic

    slides = sorted(slides_dir.glob("slide-*.html"))
    if not slides:
        return False
    tmp = out_pdf.parent / ".pdf_pages"
    tmp.mkdir(parents=True, exist_ok=True)
    resolved_dir = out_pdf.parent / ".resolved_pdf"
    resolved_dir.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as p:
            browser = launch_chromium(p)
            for s in slides:
                resolved = resolve_html(s, resolved_dir)
                page = browser.new_page(viewport={"width": width, "height": height},
                                        device_scale_factor=2)
                page.set_default_timeout(timeout_ms + 15000)
                page.goto(resolved.as_uri(), wait_until="load", timeout=max(45000, timeout_ms))
                page.evaluate("() => document.fonts.ready.then(() => true)")
                if page.evaluate("() => typeof window.renderReady !== 'undefined'"):
                    # the same budget render.py was given: a raymarched slide can need far more than 30 s,
                    # and a timeout here silently drops the whole deck to a raster PDF (2026-11-09)
                    page.evaluate("(ms) => Promise.race([window.renderReady, "
                                  "new Promise((_, rej) => setTimeout(() => rej('timeout'), ms))])", timeout_ms)
                else:
                    page.wait_for_timeout(400)
                page.pdf(path=str(tmp / (s.stem + ".pdf")),
                         width=f"{width}px", height=f"{height}px",
                         print_background=True, page_ranges="1",
                         margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
                page.close()
            browser.close()

        writer = PdfWriter()
        for s in slides:
            reader = PdfReader(str(tmp / (s.stem + ".pdf")))
            writer.add_page(reader.pages[0])
        # large alpha images: JPEG the colour stream, keep the SMask lossless
        # (2026-12-23, see jpeg_alpha_colour)
        n_alpha = jpeg_alpha_colour(writer)
        if n_alpha:
            print(f"vector pdf: {n_alpha} alpha image(s) colour-recompressed, soft masks kept",
                  file=sys.stderr)
        # recompress large opaque bitmaps to JPEG; alpha (SMask) images are
        # left alone here so overlays keep their transparency
        for pg in writer.pages:
            try:
                for img in pg.images:
                    try:
                        xobj = img.indirect_reference.get_object()
                        if "/SMask" in xobj or len(img.data) < 400_000:
                            continue
                        if img.image.mode not in ("RGB", "L"):
                            continue
                        img.replace(img.image, quality=88)
                    except Exception:
                        continue
            except Exception:
                continue
        meta = {"/Title": title, "/Author": "Alaska.Ai", "/Creator": "Alaska.Ai carousel engine"}
        writer.add_metadata(meta)
        with open(out_pdf, "wb") as f:
            writer.write(f)
        return out_pdf.exists() and out_pdf.stat().st_size > 20_000
    except Exception as e:
        print(f"vector pdf failed ({e}); falling back to raster", file=sys.stderr)
        return False
    finally:
        # Cleanup must never decide the outcome. An exception raised in here
        # REPLACES the `return False` the except block just computed, so main()
        # never reaches raster_pdf() and the run ends with a traceback and no
        # PDF at all. resolve_html writing anything nested, or a leftover
        # directory from an interrupted run, is enough: unlink raises
        # IsADirectoryError, or rmdir raises OSError on a non-empty dir.
        # CLAUDE.md says images beat a broken PDF, and this path was yielding
        # neither.
        for d in (tmp, resolved_dir):
            shutil.rmtree(d, ignore_errors=True)


def raster_pdf(pngs, out_pdf: Path) -> bool:
    import img2pdf
    jpegs = []
    for p in pngs:
        im = Image.open(p).convert("RGB")
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=92)
        jpegs.append(buf.getvalue())
    out_pdf.write_bytes(img2pdf.convert(jpegs))
    return out_pdf.exists()


def contact_sheet(pngs, out_png: Path, col_w=300, per_row=5, gutter=14, label_h=34):
    font = ImageFont.truetype(str(MONO_FONT), 20) if MONO_FONT.exists() else ImageFont.load_default()
    cells = []
    for p in pngs:
        im = Image.open(p)
        h = int(im.height * col_w / im.width)
        cells.append(im.resize((col_w, h), Image.LANCZOS))
    if not cells:
        return
    cell_h = max(c.height for c in cells) + label_h
    rows = (len(cells) + per_row - 1) // per_row
    cols = min(per_row, len(cells))
    W = cols * col_w + (cols + 1) * gutter
    H = rows * cell_h + (rows + 1) * gutter
    sheet = Image.new("RGB", (W, H), (14, 16, 22))
    d = ImageDraw.Draw(sheet)
    for i, c in enumerate(cells):
        r, k = divmod(i, per_row)
        x = gutter + k * (col_w + gutter)
        y = gutter + r * (cell_h + gutter)
        sheet.paste(c, (x, y))
        d.text((x + 4, y + c.height + 6), f"{i + 1:02d}", fill=(255, 199, 44), font=font)
    sheet.save(out_png)


def thumbnails(pngs, thumbs_dir: Path, width=432):
    thumbs_dir.mkdir(parents=True, exist_ok=True)
    outs = []
    for p in pngs:
        im = Image.open(p)
        h = int(im.height * width / im.width)
        t = im.resize((width, h), Image.LANCZOS)
        out = thumbs_dir / (Path(p).stem + "-thumb.png")
        t.save(out)
        outs.append(str(out))
    return outs


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def source_record(pngs, slides_dir: Path):
    """WHAT THIS BUILD CONSUMED (2026-09-02).

    Run No.48 shipped slide 03's 432px thumb and its full-size PNG from two
    DIFFERENT builds: a fix round edited the slide, re-ran render.py, and never
    re-ran assemble.py. The thumbs, the contact sheet and the PDF therefore
    described the previous render while render/ described the current one, and
    a pixel critic found it by transcribing both. Every machine gate was green,
    because nothing anywhere recorded WHICH renders a build was made from.

    So assemble_report.json now carries the sha256 of every input it actually
    read: the slide-NN.png files that became the thumbs and the contact sheet,
    and the slide-NN.html files the vector PDF was printed from. Re-hash them
    later and any divergence is arithmetic, not a judgement call. gate_status's
    `assemble` row does exactly that and FAILs. mtimes are deliberately NOT the
    test: a git checkout or a file copy rewrites them and proves nothing.
    """
    out = {"render_pngs": [], "slide_html": []}
    for p in pngs:
        p = Path(p)
        out["render_pngs"].append(
            {"name": p.name, "sha256": sha256(p), "bytes": p.stat().st_size})
    for s in sorted(Path(slides_dir).glob("slide-*.html")):
        out["slide_html"].append(
            {"name": s.name, "sha256": sha256(s), "bytes": s.stat().st_size})
    return out


DEFAULT_TITLE = "Alaska.Ai — Weekly Carousel"


def resolve_title(arg_title, slides_dir: Path, copy_arg):
    """COPY.JSON OWNS THE DOCUMENT TITLE (2026-09-06, run No.52).

    The shipped PDF of run No.52 carried slide 07's headline as its document
    title, because `--title` is typed by hand at the console and the hand typed
    the wrong string. The scorer found it by opening the file. There was no
    gate to add here: copy.json has carried `document_title` since the day the
    copywriter started writing one, and it is the AUTHORITY -- the caption gate
    already runs its ordinal-date and contraction tables over that exact field,
    so it is the only title in a run that has been checked at all.

    So the title stops being an argument the console can get wrong. copy.json
    is found beside the slides dir (out/<date>/copy.json for out/<date>/slides)
    or named with --copy, and when it declares a document_title that title
    wins. A --title that disagrees is reported loudly and ignored rather than
    honoured: this path exists so the wrong string can't reach the file.

    Returns (title, source) where source is one of "copy.json", "--title",
    "default".
    """
    path = Path(copy_arg) if copy_arg else Path(slides_dir).parent / "copy.json"
    declared = None
    if path.exists():
        try:
            declared = (json.loads(path.read_text()).get("document_title")
                        or "").strip() or None
        except Exception as e:
            print("WARN: %s did not parse (%s); falling back to --title"
                  % (path, e), file=sys.stderr)
    if not declared:
        if copy_arg:
            print("WARN: %s declares no document_title; using --title" % path,
                  file=sys.stderr)
        return arg_title, ("--title" if arg_title != DEFAULT_TITLE else "default")
    if arg_title != DEFAULT_TITLE and arg_title != declared:
        print("WARN: --title %r does not match %s document_title %r. copy.json "
              "wins: it is the field the caption gate checks, and a title typed "
              "at the console is the one thing in this build nothing verifies."
              % (arg_title, path, declared), file=sys.stderr)
    return declared, "copy.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slides-dir", required=True, help="dir of slide-*.html (for vector pdf)")
    ap.add_argument("--render-dir", required=True, help="dir of rendered slide-*.png")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--copy", help="copy.json; defaults to one beside --slides-dir. "
                                   "Its document_title is the PDF's title.")
    ap.add_argument("--title", default=DEFAULT_TITLE,
                    help="fallback only; copy.json's document_title wins")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1350)
    ap.add_argument("--timeout", type=int, default=30000,
                    help="MILLISECONDS to wait for each slide's renderReady in the vector PDF pass "
                         "(default 30000); pass the render.py --timeout a slow slide needed")
    args = ap.parse_args()

    render_dir = Path(args.render_dir).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    # SKIP THE CANVAS LAYERS (2026-08-31). render.py started writing
    # slide-NN.canvas.png on 2026-08-30, the art layer alone with no DOM on top,
    # so qa.py can see canvas ink that the composited screenshot hides under
    # type. It is a diagnostic, not a frame. This glob was never taught the
    # difference, so the first deck rendered after that change assembled EIGHTEEN
    # pages: nine slides interleaved with nine debug layers, in the contact sheet
    # the flow critic reads, in the thumbs the pixel critics read, and in
    # assemble_report's slide count. The PDF itself was fine, which is why
    # nothing else caught it. Found by gate_status's assemble row on run No.46.
    pngs = sorted(p for p in glob.glob(str(render_dir / "slide-*.png"))
                  if not p.endswith(".canvas.png"))
    if not pngs:
        print("FAIL: no rendered slide-*.png found", file=sys.stderr)
        sys.exit(1)

    title, title_source = resolve_title(args.title,
                                        Path(args.slides_dir).resolve(),
                                        args.copy)

    pdf_path = out_dir / "carousel.pdf"
    mode = "vector"
    if not vector_pdf(Path(args.slides_dir).resolve(), pdf_path, args.width, args.height, title, args.timeout):
        mode = "raster-fallback"
        raster_pdf(pngs, pdf_path)

    sheet_path = out_dir / "contact_sheet.png"
    contact_sheet(pngs, sheet_path)
    thumbs = thumbnails(pngs, out_dir / "thumbs")

    report = {
        "pdf": str(pdf_path), "pdf_mode": mode,
        "pdf_bytes": pdf_path.stat().st_size,
        "pdf_mb": round(pdf_path.stat().st_size / 1e6, 2),
        "slides": len(pngs),
        "contact_sheet": str(sheet_path),
        "thumbs": thumbs,
        "title": title,
        "title_source": title_source,
        "sources": source_record(pngs, Path(args.slides_dir).resolve()),
    }
    (out_dir / "assemble_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    if report["pdf_mb"] > 90:
        print("WARN: pdf near LinkedIn's 100MB cap", file=sys.stderr)
    if mode != "vector":
        print("WARN: raster fallback used — text will not survive LinkedIn "
              "compression as well; investigate", file=sys.stderr)


if __name__ == "__main__":
    main()

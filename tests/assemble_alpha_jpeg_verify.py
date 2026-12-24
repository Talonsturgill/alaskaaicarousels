#!/usr/bin/env python3
"""assemble_alpha_jpeg_verify.py -- assemble.jpeg_alpha_colour shrinks soft-masked canvases
without touching the mask or the text (2026-12-23, weekly pass; queue item "pdf size").

THE DEFECT. Skia's PDF backend JPEG-encodes an image only when it is opaque
(SkPDFBitmap.cpp, serialize_image: `encodeJPEG && encodingQuality <= 100 &&
isOpaque`), so a canvas drawn with partial alpha prints as lossless Flate RGB plus
a Flate SMask, and assemble's JPEG pass skipped every SMask image. No.141 shipped
a 41 MB carousel.pdf (five 7 to 8.6 MB pages), over the 2 to 25 MB band.

THE FIXTURE is No.141's shipped carousel.pdf, read only; the result is written
to a temp dir and never beside it. It holds when:
  1. the five soft-masked images are re-encoded and the file lands under 25 MB
  2. every converted image is DCTDecode and still carries its SMask, and every
     SMask stream is byte-identical to the original
  3. the extracted text of every page is identical
  4. the page error a*dC on every converted image is at least ALPHA_PSNR_FLOOR

  python3 tests/assemble_alpha_jpeg_verify.py     # exit 0 = all hold
"""
import io
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "carousel-engine"))
import assemble  # noqa: E402
from PIL import Image  # noqa: E402
from pypdf import PdfReader, PdfWriter  # noqa: E402

FIXTURE = ROOT / "runs" / "2026-12-23" / "carousel.pdf"


def images(reader):
    out = []
    for i, pg in enumerate(reader.pages):
        xo = pg["/Resources"]["/XObject"].get_object()
        for k in xo:
            x = xo[k].get_object()
            if x.get("/Subtype") == "/Image":
                out.append((i, k, x))
    return out


def main():
    if not FIXTURE.exists():
        print("assemble_alpha_jpeg_verify: fixture missing, SKIP")
        return 0
    ok = True

    def hold(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        print("[%s] %s%s" % ("HOLD" if cond else "BROKE", name, "" if cond else "  " + str(extra)[:300]))

    src = PdfReader(str(FIXTURE))
    before = {(i, k): x for i, k, x in images(src)}
    masks_before = {(i, k): x["/SMask"].get_object().get_data() for (i, k), x in before.items() if "/SMask" in x}
    w = PdfWriter()
    for p in src.pages:
        w.add_page(p)
    n = assemble.jpeg_alpha_colour(w)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "after.pdf"
        w.write(str(out))
        size = out.stat().st_size
        after = PdfReader(str(out))
        hold("1. %d soft-masked images re-encoded, %.2f MB (was %.2f)" % (n, size / 1e6, FIXTURE.stat().st_size / 1e6),
             n == 5 and size < 25_000_000)
        conv = [(i, k, x) for i, k, x in images(after) if (i, k) in masks_before]
        hold("2. converted images are DCTDecode with their SMask, masks byte-identical",
             all(x.get("/Filter") == "/DCTDecode" and "/SMask" in x
                 and x["/SMask"].get_object().get_data() == masks_before[(i, k)] for i, k, x in conv))
        hold("3. text identical on every page",
             [p.extract_text() for p in src.pages] == [p.extract_text() for p in after.pages])
        worst = 100.0
        for i, k, x in conv:
            o = before[(i, k)]
            wd, ht = int(o["/Width"]), int(o["/Height"])
            a = Image.frombytes("L", (wd, ht), masks_before[(i, k)])
            black = Image.new("RGB", (wd, ht))
            c0 = Image.composite(Image.frombytes("RGB", (wd, ht), o.get_data()), black, a)
            c1 = Image.composite(Image.open(io.BytesIO(x._data)).convert("RGB"), black, a)
            worst = min(worst, assemble._psnr_rgb(c0, c1))
        hold("4. worst page error %.2f dB >= %.1f" % (worst, assemble.ALPHA_PSNR_FLOOR),
             worst >= assemble.ALPHA_PSNR_FLOOR)
    print("assemble_alpha_jpeg_verify: " + ("ALL HOLD" if ok else "BROKE"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

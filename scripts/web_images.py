#!/usr/bin/env python3
"""Web-weight images for the article pages, served from alaskaaihq.com itself.

SEO audit, December 6th, 2026 (owner, "We have to be on the first page of
Google"). Two findings, one cause.

  og:image was the portrait cover (1080x1350) from raw.githubusercontent.com,
  which caches for five minutes and is not this domain. Google Discover, Top
  Stories and every link card want a wide image of at least 1200 pixels, and
  a portrait one gets cropped to a strip through the middle of the headline.

  The gallery served each slide at its 2160x2700 ship resolution, 580 KB to
  1.2 MB apiece, into a box no wider than 430 CSS pixels.

So for every run this writes, beside the article page under docs/archive/<date>/,

  og.jpg          1200x675, the cover beside the headline, about 70 KB
  slide-NN.webp   864 pixels wide (430 CSS px at 2x), about 45 KB each

The full slides stay where they are in runs/ and the lightbox still opens them,
so nothing loses resolution where a reader can see it.

GENERATED ONCE, NOT ON EVERY BUILD. site_build.py builds on every collector
cron. A manifest beside the images records what each was made from (the source
file's size, and for the card the headline drawn on it), so a build regenerates
only a file whose source changed. A different Pillow on a CI runner therefore
never rewrites 1,300 unchanged images into a commit.

Only a build into the repo's own docs/ writes images. A build into any other
directory (site_fresh_check's temp tree, the ask suite's /tmp/site) reads what
docs/ already holds, so both builds emit identical HTML.

    python3 scripts/web_images.py            # backfill every run into docs/
"""
from __future__ import annotations

import hashlib
import json
import sys
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
FONTS = REPO / "assets" / "fonts"
OG_SIZE = (1200, 675)
SLIDE_W = 864
OG_Q = 80
SLIDE_Q = 60
MANIFEST = "web-images.json"

NIGHT = (2, 6, 15)
SNOW = (244, 248, 255)
MUTE = (141, 162, 190)
GOLD = (255, 199, 44)


def _sig(path, extra=""):
    st = path.stat()
    h = hashlib.sha1(extra.encode("utf-8")).hexdigest()[:10] if extra else ""
    return f"{st.st_size}:{h}"


def _font(name, size, weight=None):
    from PIL import ImageFont
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight is not None:
        # Fraunces axes are optical size, weight, softness, wonky. Display
        # optical size, the site's h1 weight, no softness, no wonky forms.
        try:
            f.set_variation_by_axes([min(144, max(9, size)), weight, 0, 0])
        except Exception:
            pass
    return f


def _wrap(draw, text, font, width, max_lines):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        return None
    return lines


def og_card(cover_path, title, date_label, dest):
    """The cover slide on the right, the headline on the left, on the site's
    night colour. Cropped nowhere: the whole cover fits the card's height."""
    from PIL import Image, ImageDraw
    W, H = OG_SIZE
    card = Image.new("RGB", (W, H), NIGHT)
    cover = Image.open(cover_path).convert("RGB")
    cw = round(cover.width * H / cover.height)
    cover = cover.resize((cw, H), Image.LANCZOS)
    card.paste(cover, (W - cw, 0))
    d = ImageDraw.Draw(card)
    # A hairline where the text panel meets the cover.
    d.line([(W - cw - 1, 0), (W - cw - 1, H)], fill=(28, 51, 80), width=2)
    pad, panel = 64, W - cw - 64 - 48
    mono = _font("JetBrainsMono-Medium.ttf", 22)
    d.text((pad, 64), "ALASKA AI", font=mono, fill=GOLD)
    lines, size = None, 64
    while size >= 34:
        head = _font("Fraunces-Var.ttf", size, weight=560)
        lines = _wrap(d, title, head, panel, 5)
        if lines:
            break
        size -= 4
    if not lines:
        head = _font("Fraunces-Var.ttf", 34, weight=560)
        lines = textwrap.wrap(title, 26)[:5]
    lh = round(size * 1.12)
    y = (H - lh * len(lines)) // 2 + 8
    for ln in lines:
        d.text((pad, y), ln, font=head, fill=SNOW)
        y += lh
    d.text((pad, H - 64 - 22), date_label.upper(), font=mono, fill=MUTE)
    dest.parent.mkdir(parents=True, exist_ok=True)
    card.save(dest, "JPEG", quality=OG_Q, optimize=True, progressive=True)


def web_slide(src, dest):
    from PIL import Image
    im = Image.open(src).convert("RGB")
    h = round(im.height * SLIDE_W / im.width)
    im = im.resize((SLIDE_W, h), Image.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    im.save(dest, "WEBP", quality=SLIDE_Q, method=6)


def load_manifest(out):
    try:
        return json.loads((out / "archive" / MANIFEST).read_text())
    except Exception:
        return {}


def ensure(out, runs, date_label, write=True):
    """Make sure every run's og card and web slides exist under
    out/archive/<date>/. Returns {date: {"og": bool, "slides": set(ints)}}
    naming what exists afterwards. With write False nothing is made and the
    answer is read off what is there, so a scratch build mirrors docs/."""
    man = load_manifest(out)
    have, changed = {}, False
    for r in runs:
        date, run = r["date"], REPO / "runs" / r["date"]
        adir = out / "archive" / date
        got = {"og": False, "slides": set()}
        # The signature covers the encode settings too, so changing one
        # remakes every file it governs and nothing else.
        jobs = [("og.jpg", run / "og.jpg",
                 f"{OG_SIZE}|{OG_Q}|{r['title']}|{date_label(date)}")]
        jobs += [(f"slide-{i:02d}.webp", run / f"slide-{i:02d}.webp", f"{SLIDE_W}|{SLIDE_Q}")
                 for i in range(1, int(r.get("slides") or 0) + 1)]
        for name, src, extra in jobs:
            dest, key = adir / name, f"{date}/{name}"
            ok = dest.exists()
            if write and src.exists():
                sig = _sig(src, extra)
                if not ok or man.get(key) != sig:
                    try:
                        if name == "og.jpg":
                            og_card(src, r["title"], date_label(date), dest)
                        else:
                            web_slide(src, dest)
                        man[key], changed, ok = sig, True, True
                    except Exception as e:  # never fail the build over a picture
                        print(f"warning: web image {key} not made ({e}), "
                              f"the page keeps the raw.githubusercontent copy",
                              file=sys.stderr)
            if ok and name == "og.jpg":
                got["og"] = True
            elif ok:
                got["slides"].add(int(name[6:8]))
        have[date] = got
    if write and changed:
        (out / "archive").mkdir(parents=True, exist_ok=True)
        (out / "archive" / MANIFEST).write_text(
            json.dumps(dict(sorted(man.items())), indent=0) + "\n")
    return have


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import site_build as sb
    runs = sb.load_runs()
    sb.THIS_YEAR = None
    have = ensure(REPO / "docs", runs, sb.pretty_date_year)
    print(f"web images: {sum(v['og'] for v in have.values())} og cards, "
          f"{sum(len(v['slides']) for v in have.values())} slides "
          f"across {len(have)} runs")

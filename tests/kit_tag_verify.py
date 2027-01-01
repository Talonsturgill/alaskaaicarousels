#!/usr/bin/env python3
"""The video kit's ILLUSTRATION tag clears the judge's T5 and T4 on its own (run of December 31st, 2026).

Until that night video-kit/src/PlanFilm.tsx drew the tag at 20 px letters (about 16 px caps), under
T5's 48 px floor, and velocity-2's first cut was hard-failed on it (73). It was raised to 48 px in the
run; this test holds it there. It reads the Tag component's numbers from the source, lays out the
default text the way the component does (JetBrains Mono advances 0.6 em plus the letter spacing, 16 px
of padding each side) and checks:

- T5: the tag's letters are 48 px or more;
- T4: the whole plate sits inside x 120 to 900, y 240 to 1248 on every frame (it never moves);
- knowledge/PRODUCER_KIT.md states the same box, so a producer keeps other text clear of it.

    python3 tests/kit_tag_verify.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "video-kit" / "src" / "PlanFilm.tsx"
KIT = REPO / "knowledge" / "PRODUCER_KIT.md"
T5_PX = 48
SAFE = (120, 240, 900, 1248)   # x0, y0, x1, y1


def tag_box(src: str, text: str = "ILLUSTRATION") -> dict:
    px = int(re.search(r"const TAG_PX = (\d+);", src).group(1))
    body = src[src.index("const Tag: React.FC"):]
    body = body[:body.index("};")]
    adv, pad = re.search(r"text\.length \* \(TAG_PX \* ([\d.]+) \+ ([\d.]+)\) \+ (\d+)", body).group(1, 3)
    spacing = float(re.search(r"letterSpacing=\{([\d.]+)\}", body).group(1))
    w = len(text) * (px * float(adv) + spacing) + int(pad)
    right = int(re.search(r"<rect x=\{(\d+) - w\}", body).group(1))
    y = int(re.search(r"<rect [^>]*y=\{(\d+)\}", body).group(1))
    h = int(re.search(r"<rect [^>]*height=\{(\d+)\}", body).group(1))
    default = re.search(r"film\.kit\.tag \|\| '([^']+)'", src)
    return {"px": px, "x0": right - w, "x1": right, "y0": y, "y1": y + h,
            "default": default.group(1) if default else None}


def main() -> int:
    fails = []

    def ok(cond, what):
        print(("PASS " if cond else "FAIL ") + what)
        if not cond:
            fails.append(what)

    src = SRC.read_text()
    b = tag_box(src)
    ok(b["default"] == "ILLUSTRATION", f"the default tag text is ILLUSTRATION ({b['default']})")
    ok(b["px"] >= T5_PX, f"T5: the tag's letters are {b['px']} px, at least {T5_PX}")
    x0, y0, x1, y1 = SAFE
    ok(b["x0"] >= x0 and b["x1"] <= x1 and b["y0"] >= y0 and b["y1"] <= y1,
       f"T4: the plate x {b['x0']:.0f} to {b['x1']}, y {b['y0']} to {b['y1']} sits inside x {x0} to {x1}, y {y0} to {y1}")
    # The 20 px tag of December 30th fails this same check.
    old = tag_box(src.replace(f"const TAG_PX = {b['px']};", "const TAG_PX = 20;"))
    ok(old["px"] < T5_PX, "a reconstruction of the 20 px tag fails T5")
    kit = KIT.read_text()
    stated = re.findall(r"tag chip[^\n]*?(\d+) px letters[^\n]*?x (\d+) to (\d+), y (\d+) to (\d+)", kit)
    ok(len(stated) >= 2, f"PRODUCER_KIT.md states the tag box in both its places ({len(stated)})")
    for s in stated:
        px, sx0, sx1, sy0, sy1 = map(int, s)
        ok(px == b["px"] and abs(sx0 - b["x0"]) <= 8 and sx1 == b["x1"] and sy0 == b["y0"] and sy1 == b["y1"],
           f"PRODUCER_KIT.md's tag box {s} matches the kit")
    print(f"{'FAILED' if fails else 'OK'} {len(fails)} failing")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

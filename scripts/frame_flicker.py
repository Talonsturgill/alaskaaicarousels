#!/usr/bin/env python3
"""Find stale frames that flicker: a render that leaves every other frame holding an old picture.

WHY THIS EXISTS (run of December 31st, 2026). velocity-1's cut was rendered from the shared engine
with two workers (`video_kit.py render --concurrency 2`). From frame 995 to the end every other
frame kept the last caption card, "License.", after it had ended, and s13 frames from 936 did the
same; the cut showed it as a ghost under the music credit. sound_check and motion_check both passed
it, because the film still moved and still sounded right. The same film rendered with one worker is
clean and matches its stills.

What it measures. Every frame, scaled to 270 x 480 in grey. A pixel flickers at frame n when it
jumps by more than 40 levels on each of the three steps n to n+1, n+1 to n+2 and n+2 to n+3, while
frames two apart agree within 12 (n and n+2, n+1 and n+3, n+2 and n+4): the picture goes A B A B A.
Real motion does not do that, a cut does it once, and a fast move does it for a frame or two. A
frame with more than 40 such pixels is a hit. On December 31st the two-worker render of velocity-1
carried 90 hits, the one-worker render 0, the posted velocity-2 film 0, and velocity-3's square cut
2 (frames 717 and 718, a stamp lifting away fast, checked by eye). So a film fails on more than
MAX_HITS hits, and the report names the frame ranges.

    python3 scripts/frame_flicker.py VIDEO [VIDEO ...]     exit 1 when any video fails
    python3 scripts/frame_flicker.py --self-test

scripts/motion_check.py is meant to call check() on every video (queued in knowledge/MACHINE_QUEUE.md
on December 31st, while that night's films were still rendering from it).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H = 270, 480
JUMP = 40          # levels a flickering pixel moves on each step
SAME = 12          # levels frames two apart may differ and still be the same picture
PIXELS = 40        # flickering pixels that make a frame a hit
MAX_HITS = 5       # hits a film may carry (a fast move makes one or two)


def frames(path: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={W}:{H}",
                          "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W)


def hits(a: np.ndarray) -> list[tuple[int, int]]:
    """(frame, flickering pixels) for every frame that starts an A B A B A run."""
    a = a.astype(np.int16)
    out = []
    for n in range(len(a) - 4):
        def d(x, y):
            return np.abs(a[n + x] - a[n + y])
        m = (d(0, 1) > JUMP) & (d(1, 2) > JUMP) & (d(2, 3) > JUMP) & (d(0, 2) < SAME) & (d(1, 3) < SAME) & (d(2, 4) < SAME)
        k = int(m.sum())
        if k > PIXELS:
            out.append((n, k))
    return out


def ranges(frame_ids: list[int]) -> list[list[int]]:
    rs: list[list[int]] = []
    for f in frame_ids:
        if rs and f - rs[-1][1] <= 2:
            rs[-1][1] = f
        else:
            rs.append([f, f])
    return rs


def judge(a: np.ndarray) -> dict:
    h = hits(a)
    return {"frames": int(len(a)), "hits": len(h), "ranges": ranges([f for f, _ in h]),
            "max_hits": MAX_HITS, "pass": len(h) <= MAX_HITS}


def check(path: Path) -> dict:
    return {"video": str(path), **judge(frames(path))}


def _film(n: int = 60, stale_from: int | None = None) -> np.ndarray:
    """A moving test film: a bright bar sweeps down a grey frame, a caption box shows for a while.
    With stale_from, every other frame from there keeps the caption after it ended."""
    a = np.full((n, H, W), 60, np.uint8)
    for i in range(n):
        y = 20 + i * 6 % (H - 60)
        a[i, y:y + 30, 20:250] = 200
        if i < 30:
            a[i, 380:430, 40:230] = 240
    if stale_from is not None:
        for i in range(stale_from, n, 2):
            a[i, 380:430, 40:230] = 240
    return a


def self_test() -> int:
    fails = []

    def ok(cond, what):
        print(("PASS " if cond else "FAIL ") + what)
        if not cond:
            fails.append(what)

    clean = judge(_film())
    ok(clean["pass"] and clean["hits"] == 0, f"a moving film with a caption that ends cleanly has no hits {clean['hits']}")
    bad = judge(_film(stale_from=31))
    ok(not bad["pass"] and bad["hits"] > MAX_HITS and bad["ranges"][0][0] >= 29,
       f"a stale caption on every other frame fails and is located {bad['hits']} {bad['ranges'][:2]}")
    cut = np.concatenate([_film(30), 255 - _film(30)])
    ok(judge(cut)["pass"], "one hard cut is not flicker")
    one = _film()
    one[40, 380:430, 40:230] = 240
    ok(judge(one)["pass"], "a single odd frame is not flicker")
    ok(ranges([3, 5, 7, 20, 22]) == [[3, 7], [20, 22]], "hit frames group into ranges")
    print(f"{'FAILED' if fails else 'OK'} {len(fails)} failing")
    return 1 if fails else 0


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--self-test":
        return self_test()
    bad = 0
    for v in argv:
        r = check(Path(v))
        bad += not r["pass"]
        print(json.dumps(r))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

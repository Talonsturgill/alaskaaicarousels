#!/usr/bin/env python3
"""A7 read-back on the rendered picture (judge look-2): for each effect, measure in VIDEO the frame its
picture event lands and compare it with the effect's frame in SFX. Per-frame change d(f) = mean |F(f) -
F(f-1)| inside the event's region. A landing (stamp, drop, date, mark) is the frame after which d falls most
sharply (the object's own motion ends; a slow push or a punch may carry on); the fluke's bite is the frame of least
change at the end of the drag (contact, the puff starts there); the drop is where its region comes to
rest (the anchor's fade-in ends early, so its sharpest fall is not the landing). Usage: a7_measure.py VIDEO SFX [OUT.json]"""
import json
import subprocess
import sys

import numpy as np

video, sfx_path = sys.argv[1], sys.argv[2]
sfx = json.load(open(sfx_path))
# (kind order as in final.sfx.json) region x0, y0, x1, y1 and the rule
REG = [((690, 580, 790, 690), "rest"),    # drop: the thirtieth anchor (index 29) at 314 degrees on the ring
       ((420, 680, 760, 900), "contact"),  # hit: the fluke at the seabed
       ((180, 650, 840, 930), "land"),     # stamp: OPEN FOR COMMENTS
       ((330, 720, 410, 805), "land"),     # tick: the steel platform mark on the closing ring
       ((300, 320, 780, 520), "land"),     # stamp: dashed PLANNED
       ((140, 360, 900, 505), "land")]     # chime: JANUARY 15TH, 5 P.M. EASTERN


def frames(a, b):
    cmd = ["ffmpeg", "-v", "error", "-i", video, "-vf", f"select='between(n\\,{a}\\,{b})'", "-vsync", "0",
           "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080).astype(np.int16)


out = []
for e, (reg, rule) in zip(sfx, REG):
    cue = round(e["at_s"] * 30)
    a, b = cue - 10, cue + 10
    F = frames(a, b)
    x0, y0, x1, y1 = reg
    d = [float(np.abs(F[i][y0:y1, x0:x1] - F[i - 1][y0:y1, x0:x1]).mean()) for i in range(1, len(F))]
    fr = list(range(a + 1, b + 1))
    if rule == "land":
        # the end of the object's own motion: the sharpest fall in change, d(f) - d(f+1), whatever slow
        # push or punch carries on after it
        drops = [(d[i] - d[i + 1], fr[i]) for i in range(len(d) - 1) if cue - 6 <= fr[i] <= cue + 6]
        peak = max(drops)[1]
    elif rule == "rest":
        # the anchor fades in while it falls (its fade ends 4 frames early), so its landing is where the
        # region comes to rest: the last frame above twice the settled level of cue+2 to cue+6
        base = float(np.median([v for f, v in zip(fr, d) if cue + 2 <= f <= cue + 6]))
        peak = [f for f, v in zip(fr, d) if v > 2 * base and f <= cue + 6][-1]
    else:
        win = [(v, f) for f, v in zip(fr, d) if cue - 4 <= f <= cue + 4]
        peak = min(win)[1]
    off = None if peak is None else peak - cue
    out.append({"kind": e["kind"], "sfx_frame": cue, "sfx_s": e["at_s"], "picture_frame": peak, "offset_frames": off,
                "rule": rule, "region": reg, "ok": off is not None and abs(off) <= 2})
    print(f"{e['kind']:6s} sfx {cue:4d}  picture {peak}  offset {off}  {'OK' if out[-1]['ok'] else 'OFF'}")
if len(sys.argv) > 3:
    json.dump({"video": video, "sfx": sfx_path, "events": out}, open(sys.argv[3], "w"), indent=1)
print("all within 2 frames:", all(o["ok"] for o in out))

#!/usr/bin/env python3
"""props_and_labels check (debate look-1): the text bounding box of every label at its settled frame, from
the components' own geometry (JetBrains Mono Bold: advance 0.6 em, cap height 0.73 em). No OCR exists in
this sandbox, so the boxes are computed, not read off the pixels; the stills index lists the frames.
Rules: inside x 140 to 880 and y 260 to 1230, cap height 40 px or more (56 px font floor), key numerals cap 90+."""
import json
from pathlib import Path
L = [  # shot, text, x, baseline, font px, anchor, key numeral
    ("s1-a", "UP TO", 150, 312, 56, "start", 0), ("s1-a", "30", 150, 420, 128, "start", 1), ("s1-a", "ANCHORS", 150, 490, 56, "start", 0),
    ("s1-a", "COOK INLET", 710, 318, 56, "middle", 0),
    ("s1-b", "COOK INLET", 710, 318, 56, "middle", 0),
    ("s1-c", "ABOUT", 150, 312, 56, "start", 0), ("s1-c", "250", 150, 420, 128, "start", 1), ("s1-c", "ACRES", 150, 490, 56, "start", 0),
    ("s1-c", "COOK INLET", 710, 318, 56, "middle", 0), ("s1-c", "LAYOUT SCHEMATIC", 540, 1124, 56, "middle", 0),
    ("s2-a", "FEDERAL ENERGY", 510, 340, 56, "middle", 0), ("s2-a", "REGULATORY COMMISSION", 510, 404, 56, "middle", 0),
    ("s2-a", "NOTICE OF SCOPING", 510, 500, 56, "middle", 0), ("s2-a", "COOK INLET, ALASKA", 510, 566, 56, "middle", 0),
    ("s2-a", "OPEN FOR", 500, 780, 64, "middle", 0), ("s2-a", "COMMENTS", 500, 852, 64, "middle", 0),
    ("s2-b", "COOK INLET LNG, LLC", 510, 360, 56, "middle", 0), ("s2-b", "DOCKET NO. PF26-11-000", 510, 426, 56, "middle", 0),
    ("s2-b", "PLANNED IMPORT PROJECT", 510, 492, 56, "middle", 0), ("s2-b", "DATED DECEMBER 16TH", 150, 560, 56, "start", 0),
    ("s3-a", "BUILT", 275, 335, 56, "middle", 0), ("s3-a", "PLANNED", 715, 565, 56, "middle", 0),
    ("s3-b", "WEST FORELAND", 222, 876, 56, "start", 0), ("s3-b", "ABOUT", 382, 694, 56, "start", 0), ("s3-b", "2 MI", 382, 812, 128, "start", 1),
    ("s4-a", "BUILT", 715, 849, 56, "middle", 0), ("s4-a", "THREE SUBSEA", 160, 330, 56, "start", 0), ("s4-a", "ABOUT", 160, 400, 56, "start", 0),
    ("s4-a", "2 MI", 160, 520, 128, "start", 1),
    ("s4-b", "THREE", 560, 330, 56, "start", 0), ("s4-b", "ONSHORE", 560, 396, 56, "start", 0), ("s4-b", "ABOUT", 560, 462, 56, "start", 0),
    ("s4-b", "1.7 MI", 560, 528, 56, "start", 0),
    ("s5-a", "7.7 MI", 160, 420, 128, "start", 1), ("s5-a", "NEW", 160, 500, 56, "start", 0),
    ("s5-b", "12", 530, 508, 128, "end", 1), ("s5-b", "IN", 550, 508, 56, "start", 0), ("s5-b", "PLANNED", 540, 438, 72, "middle", 0),
    ("s6-a", "PLANNED", 540, 970, 56, "middle", 0), ("s6-a", "LAYOUT SCHEMATIC", 540, 1124, 56, "middle", 0),
    ("s6-a", "COMMENTS CLOSE", 150, 340, 56, "start", 0), ("s6-a", "15TH", 150, 478, 152, "start", 1),
    ("s6-a", "JANUARY", 560, 400, 56, "start", 0), ("s6-a", "5 P.M.", 560, 464, 56, "start", 0), ("s6-a", "EASTERN", 560, 528, 56, "start", 0),
]
out, fails = [], []
for shot, text, x, base, fs, anchor, key in L:
    w = 0.6 * fs * len(text)
    x0 = x if anchor == "start" else x - w / 2 if anchor == "middle" else x - w
    cap = 0.73 * fs
    box = [round(x0), round(base - cap), round(x0 + w), base]
    ok = box[0] >= 140 and box[2] <= 880 and box[1] >= 260 and box[3] <= 1230 and cap >= 40 and (not key or cap >= 90)
    out.append({"shot": shot, "text": text, "box": box, "cap_px": round(cap, 1), "key": bool(key), "ok": ok})
    if not ok:
        fails.append(out[-1])
Path(__file__).with_name("text_boxes.json").write_text(json.dumps({"labels": out, "fails": fails}, indent=1))
print(len(out), "labels,", len(fails), "outside the rules:", json.dumps(fails))

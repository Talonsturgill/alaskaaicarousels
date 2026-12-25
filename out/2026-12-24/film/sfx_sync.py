#!/usr/bin/env python3
"""One clock for pictures and effects (judge look-2 A7). The custom shots key every action on film.json's
word times (prep's own alignment of the mixed takes), so the six effects are keyed on the same frames,
with the components' own formulas (frame = round(word_s * 30) + offset, JS Math.round), and gen_plan puts
each shot's matching visual event (action peak or label at_s) on the same second.

Writes sfx_sync.json (per shot: frame, at_s, the event it marks) and final.sfx.json (deck_reel --sfx).
Run after caption_override.py, before gen_plan.py."""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
f = json.loads((HERE / "film.json").read_text())
LINES = {l["line_id"]: l["words"] for l in f["timing"]["lines"]}


def R(x):  # JS Math.round
    return int(math.floor(x + 0.5))


def by_text(line, word):
    for w in LINES[line]:
        if w["w"].lower().strip(",.") == word.lower():
            return R(w["s"] * 30)
    raise SystemExit(f"no {word} in {line}")


def by_pos(line, i, end=False):
    w = LINES[line][i]
    return R((w["e"] if end else w["s"]) * 30)


# shot: (frame, kind, what the picture does on that frame, the plan event that carries it)
SYNC = {
    "s1-a": (by_text("l1", "thirty") + 3, "drop", "the thirtieth anchor lands, UP TO 30 lands (V143Mooring thirtyF)", None),
    "s1-b": (by_text("l1", "seafloor") + 3, "hit", "the fluke bites the seabed, the puff starts (V143Seabed hitF)", None),
    "s2-a": (by_text("l2", "scoping") + 6, "stamp", "OPEN FOR COMMENTS lands at scale 1, punch peak (V143Notice stampF)", None),
    "s3-b": (by_pos("l3", 11) + 9, "tick", "the 2 mile ring closes and the steel platform mark lands (V143Map ringF)", None),
    "s5-b": (by_pos("l5", 12) + 4, "stamp", "the dashed PLANNED stamp lands at scale 1 (V143NewPipe builtF)", "lbl-planned"),
    "s6-a": (by_text("l6", "close") + 3, "chime", "JANUARY 15TH, 5 P.M. EASTERN lands in gold (V143Mooring closeF)", "lbl-date"),
}

out = {k: {"frame": v[0], "at_s": round(v[0] / 30, 3), "kind": v[1], "picture": v[2], "label": v[3]} for k, v in SYNC.items()}
(HERE / "sfx_sync.json").write_text(json.dumps(out, indent=1) + "\n")
sfx = [{"at_s": v["at_s"], "what": v["kind"], "kind": v["kind"], "gain_db": -26} for v in out.values()]
(HERE / "final.sfx.json").write_text(json.dumps(sfx, indent=1) + "\n")
for k, v in out.items():
    print(k, v["kind"], "frame", v["frame"], "at", v["at_s"])

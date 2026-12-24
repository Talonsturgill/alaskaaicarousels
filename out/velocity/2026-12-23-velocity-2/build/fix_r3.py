"""Round 3 plan fixes for 2026-12-23-velocity-2: entrances say what the picture does (E1, the
character is already in place when the cut lands), framings name the lens the component really
uses, and music.edits_on_downbeats says what is true (9 of 11 cuts on beats, 2 on downbeats).
Timing, words and the beat grid are unchanged."""
import json
from pathlib import Path
P = Path("/home/user/velocity-worktree/out/velocity/2026-12-23-velocity-2/scene_plan.json")
plan = json.loads(P.read_text())
FRAMING = {"s1b": "medium wide", "s2a": "medium", "s3a": "medium wide", "s4a": "medium wide", "s5a": "medium wide"}
WHY = {
 "s1b": "E1: already standing under the State's notice when the cut lands; the present gesture comes on court",
 "s2a": "E1: already at her board under the question when the cut lands; the point comes on describe",
 "s3a": "E1: already at her desk with the client file open when the cut lands; the reach comes on protects",
 "s4a": "E1: already at the desk with the terms page when the cut lands; the look comes on Department",
 "s5a": "E1: already in the office when the cut lands; the walk to the reply desk starts on move",
}
for b in plan["beats"]:
    for l in b["lines"]:
        for s in l["shots"]:
            sid = s["shot_id"]
            if sid in FRAMING:
                s["framing"] = FRAMING[sid]
                for c in s.get("characters", []):
                    c["entrance"] = "E1"
                    c["entrance_why"] = WHY[sid]
m = plan["music"]
m["edits_on_downbeats"] = False
m["edits_note"] = ("Not on downbeats: 9 of 11 cuts sit on beats and 2 (9.21 s, 23.25 s) on downbeats. The cuts stay on "
                   "their words; the track starts two beats early (skip 206.28) so its real ending decays under the hold.")
plan["notes"] = plan["notes"] + (" Round 3: all text and the ILLUSTRATION tag now sit inside y 240 to 1248 (tag y 244 to 314, "
    "documents from y 340, captions keep y 1130 to 1234); entrances are E1 with framings that match the lens; the reply desk "
    "is waist high and the easel is off that set; the stamp block slides in level with the stamp line; "
    "edits_on_downbeats is false because only 2 of 11 cuts land on downbeats.")
P.write_text(json.dumps(plan, indent=1) + "\n")
print("plan fixed")

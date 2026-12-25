"""Rounds every shot start in scene_plan.json to a whole frame and re-tiles the durations (run after video_kit.py music)."""
import json, sys
p = sys.argv[1]
plan = json.load(open(p))
fps = plan["fps"]
shots = [s for b in plan["beats"] for l in b["lines"] for s in l["shots"]]
for s in shots:
    s["start_s"] = round(round(s["start_s"] * fps) / fps, 4)
ends = [s["start_s"] for s in shots[1:]] + [round(round(plan["length_s"] * fps) / fps, 4)]
for s, e in zip(shots, ends):
    s["duration_s"] = round(e - s["start_s"], 4)
json.dump(plan, open(p, "w"), indent=1)
print("aligned", len(shots))

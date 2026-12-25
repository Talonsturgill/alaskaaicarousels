"""Fix round: put the cut-1 plan's music-snapped shot starts back onto the regenerated plan (same cuts as the
room's plan), then key each J-cut ambience 0.3 s before its shot and move props timed at the raw start."""
import json, sys
new_p, old_p = sys.argv[1], sys.argv[2]
new, old = json.load(open(new_p)), json.load(open(old_p))
def shots(d):
    return [s for b in d["beats"] for l in b["lines"] for s in l["shots"]]
om = {s["shot_id"]: s for s in shots(old)}
for s in shots(new):
    o = om[s["shot_id"]]
    raw = s["start_s"]
    s["start_s"], s["duration_s"] = o["start_s"], o["duration_s"]
    for snd in s["sound"]:
        if snd["type"] == "ambience":
            snd["at_s"] = round(max(0.0, s["start_s"] - 0.3), 3)
    for p in s["props_and_labels"]:
        if "at_s" in p and abs(p["at_s"] - raw) < 0.002:
            p["at_s"] = s["start_s"]
json.dump(new, open(new_p, "w"), indent=1)
print("kept", len(om), "cuts")

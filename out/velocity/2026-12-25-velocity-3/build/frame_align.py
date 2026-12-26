import json, sys
p = sys.argv[1]; plan = json.load(open(p))
shots = [s for b in plan["beats"] for l in b["lines"] for s in l["shots"]]
st = [round(round(s["start_s"] * 30) / 30, 4) for s in shots]
for i, s in enumerate(shots):
    end = st[i + 1] if i + 1 < len(shots) else plan["length_s"]
    s["start_s"] = st[i]; s["duration_s"] = round(end - st[i], 4)
json.dump(plan, open(p, "w"), indent=1, ensure_ascii=False)
print([ (s["shot_id"], s["start_s"]) for s in shots])

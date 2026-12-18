"""Moves the snapped cuts that landed inside a word back to the word boundary (room 1 debate: no cut inside a word),
keeping the on-beat cuts that sit in a pause or within two frames of a boundary. Recomputes durations."""
import json, sys
p = 'out/2026-12-17/reel/scene_plan.json'
plan = json.load(open(p))
fix = json.loads(sys.argv[1])  # {"s4": 10.617, ...}
shots = [s for b in plan['beats'] for l in b['lines'] for s in l['shots']]
for s in shots:
    if s['shot_id'] in fix:
        s['start_s'] = fix[s['shot_id']]
for i, s in enumerate(shots):
    end = shots[i + 1]['start_s'] if i + 1 < len(shots) else plan['length_s']
    s['duration_s'] = round(end - s['start_s'], 3)
json.dump(plan, open(p, 'w'), indent=1)
open(p, 'a').write('\n')
for s in shots:
    print(s['shot_id'], s['start_s'], s['duration_s'])

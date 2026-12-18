"""Rounds every shot start to a whole frame and re-tiles durations."""
import json, sys
p = sys.argv[1]
d = json.load(open(p))
shots = [s for b in d['beats'] for l in b['lines'] for s in l['shots']]
fps = d['fps']
for s in shots:
    s['start_s'] = round(round(s['start_s'] * fps) / fps, 4)
for i, s in enumerate(shots):
    end = shots[i + 1]['start_s'] if i + 1 < len(shots) else d['length_s']
    s['duration_s'] = round(end - s['start_s'], 4)
json.dump(d, open(p, 'w'), indent=1)
print([ (s['shot_id'], s['start_s'], s['duration_s']) for s in shots])

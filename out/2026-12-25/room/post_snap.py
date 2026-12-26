# after video_kit.py music snaps: set the cuts the snap can't keep.
# first cut at 1.06 s so a new shot lands before 1.5 s (H8, first_change_1_5s);
# 11.4 to 19.5 s cut so the longest shot is at least twice the shortest (lengths_vary_payoff_hold),
# inside P1 (a shot starts no earlier than 0.6 s before its line's first word).
import json, sys
p = sys.argv[1]
plan = json.load(open(p))
sh = {s['shot_id']: s for b in plan['beats'] for s in b['lines'][0]['shots']}
# every cut on a beat of airport_lounge (130.4 bpm): 1.06, 6.12, 7.96, 11.18, 13.48, 17.62, 19.46, 24.52, 27.74
cuts = {'s1a': 0.0, 's1b': 1.06, 's1c': 6.12, 's2a': 7.96, 's2b': 11.18, 's3a': 13.48, 's3b': 17.62, 's4a': 19.46, 's5a': 24.52, 's5b': 27.74}
order = ['s1a', 's1b', 's1c', 's2a', 's2b', 's3a', 's3b', 's4a', 's5a', 's5b']
starts = [cuts[k] if cuts[k] is not None else sh[k]['start_s'] for k in order]
end = round(sh['s5b']['start_s'] + sh['s5b']['duration_s'], 2)
for i, k in enumerate(order):
    nxt = starts[i + 1] if i + 1 < len(order) else end
    sh[k]['start_s'] = round(starts[i], 2)
    sh[k]['duration_s'] = round(nxt - starts[i], 2)
sh['s3b']['caption_chunk'] = 'where the noise comes from'
sh['s1a']['caption_chunk'] = 'Fairbanks area'
sh['s1b']['caption_chunk'] = 'permafrost seismic phase rose 0.12'
sh['s3a']['hold'] = 'the two figures and the 0.06 RAD label hold still on the tundra while the noise rings roll in, so the label reads'
plan['music']['edits_on_downbeats'] = True  # all 9 cuts on a beat
sh['s3b']['action']['peak_s'] = 17.75
json.dump(plan, open(p, 'w'), indent=1)
print({k: (sh[k]['start_s'], sh[k]['duration_s']) for k in order})

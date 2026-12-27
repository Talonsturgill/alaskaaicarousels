"""Land the logged track's real ending on the last frame: skip into kuromaru so its end meets 36.6 s."""
import json, sys
p = sys.argv[1]; P = json.load(open(p))
K = json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'music_kuromaru_sections.json')))
sk = K['skip']; L = P['length_s']
sh = lambda xs: [round(b - sk, 3) for b in xs if sk - 0.01 <= b <= sk + L + 0.01]
m = P['music']
assert m['track_id'] == 'kuromaru_k_for_kool'
m.update(skip_s=sk, fade_s=0.12, real_ending=True, beats=sh(K['beats']), downbeats=sh(K['downbeats'] or []),
         ending="The track's real ending lands on the last frame.")
m.pop('drop_at_s', None)
json.dump(P, open(p, 'w'), indent=1, ensure_ascii=False)
print('music', sk, len(m['beats']), len(m['downbeats']))

"""Re-times film.json's words to the locked voice (voice_timing.json, whisper word times), shifted to where prep
lays each take (the plan line's start_s), after every prep. Each word runs to the next onset (no caption holes)."""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
fp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'film.json')
f = json.load(open(fp)); vt = json.load(open(os.path.join(R, 'voice_timing.json')))
for i, L in enumerate(f['timing']['lines']):
    vw = [w for w in vt['words'] if w['line'] == i]
    ws = L['words']
    assert len(vw) == len(ws), (L['line_id'], len(vw), len(ws))
    dt = L['start_s'] - vt['lines'][i]['start_s']
    for j, w in enumerate(ws):
        s = vw[j]['start_s'] + dt
        e = vw[j + 1]['start_s'] + dt if j + 1 < len(vw) else vw[j]['end_s'] + dt
        w['s'] = round(s, 3); w['e'] = round(max(s + 0.05, e), 3)
json.dump(f, open(fp, 'w'))
print('retimed', fp)

"""Re-times film.json's words to the heard onsets (faster-whisper word times in whisper_words.json), after every prep."""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
fp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'film.json')
f = json.load(open(fp)); ww = json.load(open(os.path.join(R, 'whisper_words.json')))
order = ['l1_v2.wav', 'l2.wav', 'l3_v2.wav', 'l4_v3.wav', 'l5.wav', 'l6_v3.wav']
for L, take in zip(f['timing']['lines'], order):
    hw = ww[take]; ws = L['words']
    assert len(hw) == len(ws), (L['line_id'], len(hw), len(ws))
    for i, w in enumerate(ws):
        s = float(hw[i][1]); dur = w['e'] - w['s']
        nxt = float(hw[i + 1][1]) if i + 1 < len(hw) else L['end_s']
        w['s'] = round(s, 3); w['e'] = round(max(s + 0.05, nxt if i + 1 < len(hw) else min(s + max(dur, 0.3), nxt)), 3)  # words run to the next onset: no caption holes
json.dump(f, open(fp, 'w'))
print('retimed', fp)

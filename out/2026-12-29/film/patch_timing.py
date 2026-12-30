"""After `video_kit.py prep`: replace film.json's word times with the whisper-aligned onsets of the real takes,
placed where prep put each take (the plan line's start_s plus the word's offset inside its take). prep's own
spread drifts up to 0.8 s from the audio (l1 "buyers" 3.26 s against a measured 2.87 s onset)."""
import json, sys
ROOM = '/home/user/alaskaaicarousels/out/2026-12-29/room'
film_p = sys.argv[1]
f = json.load(open(film_p))
v = json.load(open(f'{ROOM}/voice_timing.json'))
plan = f['plan']
pl = {l['line_id']: l for b in plan['beats'] for l in b['lines']}
for i, line in enumerate(f['timing']['lines']):
    lv = v['lines'][i]
    ws = [w for w in v['words'] if w['line'] == i]
    st = pl[line['line_id']]['start_s']
    sh = st - lv['start_s']
    assert len(ws) == len(line['words']), line['line_id']
    for a, w in zip(line['words'], ws):
        a['s'] = round(w['start_s'] + sh, 3)
        a['e'] = round(w['end_s'] + sh, 3)
    line['start_s'] = round(ws[0]['start_s'] + sh, 3)
    line['end_s'] = round(ws[-1]['end_s'] + sh, 3)
f['timing']['source'] = 'whisper-aligned real takes (patch_timing.py), placed at the plan line starts'
json.dump(f, open(film_p, 'w'))
print('patched', film_p)

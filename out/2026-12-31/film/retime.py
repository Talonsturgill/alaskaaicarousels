"""Re-times film.json words to the room's locked word times, placed at each plan line start."""
import json
B = '/home/user/alaskaaicarousels/out/2026-12-31'
f = json.load(open(B + '/film/film.json'))
v = json.load(open(B + '/room/voice_timing.json'))
mx = 0
for li, l in enumerate(f['timing']['lines']):
    rw = [w for w in v['words'] if w['line'] == li]
    off = f['starts'][li] - v['lines'][li]['start_s']
    assert len(rw) == len(l['words']), (li, len(rw), len(l['words']))
    for a, b in zip(l['words'], rw):
        mx = max(mx, abs(a['s'] - (b['start_s'] + off)))
        a['s'] = round(b['start_s'] + off, 3)
        a['e'] = round(b['end_s'] + off, 3)
json.dump(f, open(B + '/film/film.json', 'w'))
print('retimed, max drift was', round(mx, 3))

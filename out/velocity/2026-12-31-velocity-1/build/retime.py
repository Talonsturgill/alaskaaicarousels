"""Re-times film.json words to the room's locked (whisper) word times, placed at each plan line start."""
import json
E = '/home/user/velocity-worktree/out/velocity/2026-12-31-velocity-1'
f = json.load(open(E + '/build/film.json'))
v = json.load(open('/home/user/velocity-worktree/out/2026-12-31-velocity-1/room/voice_timing.json'))
mx = 0
for li, l in enumerate(f['timing']['lines']):
    rw = [w for w in v['words'] if w['line'] == li]
    off = f['starts'][li] - v['lines'][li]['start_s']
    assert len(rw) == len(l['words'])
    for a, b in zip(l['words'], rw):
        mx = max(mx, abs(a['s'] - (b['start_s'] + off)))
        a['s'] = round(b['start_s'] + off, 3)
        a['e'] = round(b['end_s'] + off, 3)
json.dump(f, open(E + '/build/film.json', 'w'))
print('retimed, max drift was', round(mx, 3))

"""Re-times build2/film.json words to faster-whisper word times of the locked takes, placed at each line start."""
import json
E = '/home/user/velocity-worktree/out/velocity/2026-12-31-velocity-3'
f = json.load(open(E + '/build2/film.json'))
ww = json.load(open(E + '/build2/whisper_words.json'))
mx = 0
for li, l in enumerate(f['timing']['lines']):
    w = [(a, float(b), float(c)) for a, b, c in ww[li]]
    if li == 0:  # whisper heard "69" ".7": split into sixty nine / point seven
        i = [x[0] for x in w].index('69')
        a, b, c = w[i]; m = (b + c) / 2
        a2, b2, c2 = w[i + 1]; m2 = (b2 + c2) / 2
        w = w[:i] + [('sixty', b, m), ('nine', m, c), ('point', b2, m2), ('seven', m2, c2)] + w[i + 2:]
    assert len(w) == len(l['words']), (li, len(w), len(l['words']))
    off = f['starts'][li]
    for a, b in zip(l['words'], w):
        mx = max(mx, abs(a['s'] - (b[1] + off)))
        a['s'] = round(b[1] + off, 3)
        a['e'] = round(b[2] + off, 3)
json.dump(f, open(E + '/build2/film.json', 'w'))
print('retimed, max drift was', round(mx, 3))

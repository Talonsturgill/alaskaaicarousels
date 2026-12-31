"""Re-times film.json's words to the locked voice (voice_timing.json, whisper word times), shifted to where prep
lays each take (the plan line's start_s), after every prep. Each word runs to the next onset (no caption holes).
Then T2: every kit caption card (tools/cards.py replicates the kit's chunker) is brought to 20 characters a second
or under by moving a card's first word at most 2 frames (0.066 s) and by holding each line's last word into the
silence after it (never past the next line's start). Run: python3 out/2026-12-30/room/retime_film.py"""
import json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(R, 'tools'))
from cards import cards  # noqa: E402
fp = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'film.json')
f = json.load(open(fp)); vt = json.load(open(os.path.join(R, 'voice_timing.json')))
LINES = f['timing']['lines']
for i, L in enumerate(LINES):
    vw = [w for w in vt['words'] if w['line'] == i]
    ws = L['words']
    assert len(vw) == len(ws), (L['line_id'], len(vw), len(ws))
    dt = L['start_s'] - vt['lines'][i]['start_s']
    for j, w in enumerate(ws):
        s = vw[j]['start_s'] + dt
        e = vw[j + 1]['start_s'] + dt if j + 1 < len(vw) else vw[j]['end_s'] + dt
        w['s'] = round(s, 3); w['e'] = round(max(s + 0.05, e), 3)
LEN = f['plan'].get('length_s', 37.0)
MAXN = 0.066
# hold each line's last word into the silence (caption only; the voice is untouched)
for i, L in enumerate(LINES):
    last = L['words'][-1]
    nxt = LINES[i + 1]['words'][0]['s'] if i + 1 < len(LINES) else LEN
    need = len(' '.join([last['w']])) / 20.0 + 0.08
    last['e'] = round(min(nxt - 0.02, max(last['e'], last['s'] + max(need, 0.7))), 3)
orig = {id(w): w['s'] for L in LINES for w in L['words']}
def find(card):
    for L in LINES:
        for j, w in enumerate(L['words']):
            if abs(w['s'] - card['t']) < 1e-6 and card['text'].startswith(w['w']):
                return L, j
def earlier(cs, k, depth=0):
    """Moves card k's first word 1/3 frame earlier if the card before it stays within 20 cps (recursing back)."""
    c = cs[k]
    L, j = find(c)
    w = L['words'][j]
    if orig[id(w)] - w['s'] >= MAXN - 1e-6:
        return False
    prev = cs[k - 1] if k > 0 else None
    ok = prev is None or prev['line'] != c['line'] or len(prev['text']) / max(1e-3, prev['d'] - 0.011) <= 20.0
    if not ok and depth < 4 and earlier(cs, k - 1, depth + 1):
        return True
    if not ok:
        return False
    w['s'] = round(w['s'] - 0.011, 3)
    if j > 0:
        L['words'][j - 1]['e'] = w['s']
    return True
def step(cs, k):
    c = cs[k]
    if earlier(cs, k):
        return True
    if k + 1 < len(cs) and cs[k + 1]['line'] == c['line']:
        L2, j2 = find(cs[k + 1])
        w2 = L2['words'][j2]
        if w2['s'] - orig[id(w2)] < MAXN - 1e-6:
            w2['s'] = round(w2['s'] + 0.011, 3); L2['words'][j2 - 1]['e'] = w2['s']; return True
    return False
for _ in range(200):
    cs = cards(LINES)
    bad = [k for k, c in enumerate(cs) if len(c['text']) / c['d'] > 20.0 + 1e-9]
    if not bad:
        break
    if not any(step(cards(LINES), k) for k in bad):
        print('T2 cannot clear', [cs[k]['text'] for k in bad]); break
json.dump(f, open(fp, 'w'))
print('retimed', fp)

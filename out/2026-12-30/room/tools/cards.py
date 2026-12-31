"""Replicates the kit's captionCards (maxChars 20) on film.json and prints each card's characters per second."""
import json, re, sys
TAIL = {'a','an','the','of','to','in','on','and','or','with','for','one','nine','by','under','is','from'}
bare = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
def cards(lines, mx=20):
    out = []
    for l in lines:
        cur = []
        def flush():
            nonlocal cur
            if cur: out.append({'t': cur[0]['s'], 'd': cur[-1]['e'] - cur[0]['s'], 'text': ' '.join(x['w'] for x in cur), 'line': l['line_id']})
            cur = []
        for w in l['words']:
            ln = len(' '.join(x['w'] for x in cur))
            if cur and ln + 1 + len(w['w']) > mx:
                carry = []
                while len(cur) > 1 and bare(cur[-1]['w']) in TAIL: carry.insert(0, cur.pop())
                flush(); cur = carry
            cur.append(w)
            if re.search(r'[.?!]$', w['w']): flush()
        flush()
    for i in range(len(out) - 1):
        if out[i+1]['t'] - (out[i]['t'] + out[i]['d']) < 0.6: out[i]['d'] = out[i+1]['t'] - out[i]['t']
    return out
if __name__ == '__main__':
    fp = sys.argv[1] if len(sys.argv) > 1 else 'film.json'
    f = json.load(open(fp))
    for c in cards(f['timing']['lines']):
        cps = len(c['text']) / c['d']
        print(f"{c['line']} {c['t']:6.2f} {c['d']:5.2f} {cps:5.1f} {'OVER' if cps > 20 else ''} {c['text']}")

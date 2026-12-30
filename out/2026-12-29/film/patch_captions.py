"""After patch_timing.py: hold the caption card "pending availability" (20 characters) for more than 1.0 s, so it
reads under 20 characters a second. The kit cuts caption cards from film.json's word times, and that card runs from
"pending" to the start of "of" (the kit shows a card from t + 0.03 to t + d + 0.15). "of" (l6) is moved to start
0.16 s before "staff" (0.16 s after the voice says it), so both cards read under 20 a second: "pending availability"
1.04 s on screen, "of staff resources." about 0.99 s. No event keys to "of"; the audio is not touched."""
import json, sys
p = sys.argv[1]
f = json.load(open(p))
l6 = next(l for l in f['timing']['lines'] if l['line_id'] == 'l6')
ws = l6['words']
i = next(k for k, w in enumerate(ws) if w['w'].lower() == 'of' and ws[k + 1]['w'].lower() == 'staff')
ws[i]['s'] = round(ws[i + 1]['s'] - 0.16, 3)
json.dump(f, open(p, 'w'))
print('of ->', ws[i]['s'])

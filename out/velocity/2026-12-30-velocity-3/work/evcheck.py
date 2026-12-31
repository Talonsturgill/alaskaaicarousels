import json,sys
f=json.load(open(sys.argv[1])); p=f['plan']
T={l['line_id']:l['words'] for l in f['timing']['lines']}
norm=lambda s:''.join(c for c in s.lower() if c.isalnum())
for b in p['beats']:
  for l in b['lines']:
    for s in l['shots']:
      w=s['action']['peak_word']; t=[x['s'] for x in T[l['line_id']] if norm(x['w'])==norm(w)]
      a=round(s['start_s']*30); e=a+round(s['duration_s']*30)
      ok=any(a<=x*30<e for x in t)
      print(('OK ' if ok else 'BAD'), s['shot_id'], a, e, w, [round(x*30,1) for x in t])

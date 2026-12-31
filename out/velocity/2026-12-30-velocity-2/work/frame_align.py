import json,sys
p=sys.argv[1]; plan=json.load(open(p))
shots=[s for b in plan['beats'] for l in b['lines'] for s in l['shots']]
L=plan['length_s']; fr=lambda t: round(round(t*30)/30,4)
st=[fr(s['start_s']) for s in shots]+[fr(L)]
for i,s in enumerate(shots):
    s['start_s']=st[i]; s['duration_s']=round(st[i+1]-st[i],4)
plan['length_s']=st[-1]
json.dump(plan,open(p,'w'),indent=1,ensure_ascii=False)
print([round(x*30,2) for x in st])

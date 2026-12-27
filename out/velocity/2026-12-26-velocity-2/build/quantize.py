import json,sys
p=sys.argv[1]; P=json.load(open(p))
sh=[s for b in P['beats'] for l in b['lines'] for s in l['shots']]
L=P['length_s']
for s in sh: s['start_s']=round(round(s['start_s']*30)/30,4)
for a,b in zip(sh,sh[1:]+[None]):
    end = b['start_s'] if b else L
    a['duration_s']=round(end-a['start_s'],4)
json.dump(P,open(p,'w'),indent=1,ensure_ascii=False)
print([ (s['shot_id'],s['start_s'],s['duration_s']) for s in sh])

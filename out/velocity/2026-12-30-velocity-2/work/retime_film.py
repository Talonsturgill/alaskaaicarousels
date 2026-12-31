import json
D='/home/user/velocity-worktree/out/velocity/2026-12-30-velocity-2'
f=json.load(open(D+'/film.json'))
T=json.load(open('/home/user/velocity-worktree/out/2026-12-30-velocity-2/room/voice_timing.json'))
mx=0
for li,ln in enumerate(f['timing']['lines']):
    lw=[w for w in T['words'] if w['line']==li]
    assert len(lw)==len(ln['words']), (li,len(lw),len(ln['words']))
    for a,b in zip(ln['words'],lw):
        mx=max(mx,abs(a['s']-b['start_s'])); a['s']=round(b['start_s'],3); a['e']=round(b['end_s'],3)
print('max drift fixed',round(mx,3))
json.dump(f,open(D+'/film.json','w'))
# end the last caption card before the drawn credit (credit starts about 0.06 s before the voiced end, 29.82 s)
f=json.load(open(D+'/film.json'))
lw=f['timing']['lines'][-1]['words'][-1]; lw['e']=29.52
if f['timing']['lines'][-1].get('end_s',0)>29.52: f['timing']['lines'][-1]['end_s']=29.52
json.dump(f,open(D+'/film.json','w'))
print('last word', lw)

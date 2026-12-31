import json
D='/home/user/velocity-worktree/out/velocity/2026-12-30-velocity-1'
f=json.load(open(D+'/film.json'))
T=json.load(open('/home/user/velocity-worktree/out/2026-12-30-velocity-1/room/voice_timing.json'))
mx=0
for li,ln in enumerate(f['timing']['lines']):
    lw=[w for w in T['words'] if w['line']==li]
    assert len(lw)==len(ln['words']), (li,len(lw),len(ln['words']))
    for a,b in zip(ln['words'],lw):
        mx=max(mx,abs(a['s']-b['start_s'])); a['s']=round(b['start_s'],3); a['e']=round(b['end_s'],3)
print('max drift fixed',round(mx,3))
json.dump(f,open(D+'/film.json','w'))

"""Save a finished scout's last-message JSON verbatim. usage: save_scout.py key=agentid ..."""
import json,sys,re,pathlib
T=pathlib.Path(sys.argv[1]); O=pathlib.Path('out/2026-12-26/scouts'); O.mkdir(exist_ok=True)
for a in sys.argv[2:]:
    k,i=a.split('='); best=None; tail=[]
    for l in open(T/f'{i}.output'):
        try: d=json.loads(l)
        except Exception: continue
        c=(d.get('message') or {}).get('content')
        if d.get('type')!='assistant' : continue
        for b in ([{'type':'text','text':c}] if isinstance(c,str) else c or []):
            if b.get('type')=='tool_use': tail.append(b['name'])
            s=[b.get('text','')] if b.get('type')=='text' else [v for v in (b.get('input') or {}).values() if isinstance(v,str)] if b.get('name')=='SubagentHandback' else []
            for t in s:
                m=re.search(r'\{.*\}|\[.*\]',t,re.S)
                if m:
                    try: j=json.loads(m.group(0)); best=m.group(0)
                    except Exception as e: err=e
    if best: (O/f'{k}.json').write_text(best); print(k,'saved',len(best))
    else: print(k,'none yet; last tools',tail[-2:])

"""Save a finished agent's final report verbatim. usage: save_last.py TASKDIR agentid outfile ; exit 1 if not finished"""
import json,sys,pathlib
T,i,o=sys.argv[1:4]; best=None
for l in open(pathlib.Path(T)/f'{i}.output'):
    try: d=json.loads(l)
    except Exception: continue
    if d.get('type')!='assistant': continue
    c=(d.get('message') or {}).get('content')
    for b in ([{'type':'text','text':c}] if isinstance(c,str) else c or []):
        if b.get('type')=='tool_use' and b['name']=='SubagentHandback':
            best=max((v for v in b['input'].values() if isinstance(v,str)),key=len,default=None)
if not best: sys.exit(1)
pathlib.Path(o).write_text(best); print(o,len(best))

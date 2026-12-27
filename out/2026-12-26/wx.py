# wx.py id ... : wait up to 40s until one agent has really called SubagentHandback
import sys,json,time
T='/tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks/'
def done(i):
    try: L=open(T+i+'.output').read().splitlines()[-6:]
    except OSError: return False
    for l in L:
        try: c=(json.loads(l).get('message') or {}).get('content')
        except ValueError: continue
        if isinstance(c,list) and any(b.get('type')=='tool_use' and b.get('name')=='SubagentHandback' for b in c): return True
    return False
e=time.time()+25
while time.time()<e:
    d=[i for i in sys.argv[1:] if done(i)]
    if d: break
    time.sleep(2)
print('done',d,time.strftime('%T'))

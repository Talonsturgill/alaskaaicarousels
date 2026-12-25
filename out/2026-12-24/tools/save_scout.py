"""Save a scout's final JSON report from its transcript to out/<date>/scouts/<beat>.json."""
import json, sys, pathlib
T = pathlib.Path('/tmp/claude-0/-home-user-alaskaaicarousels/a59cbfb1-11a1-5b33-95ba-712e979c2b2d/tasks')
OUT = pathlib.Path('/home/user/alaskaaicarousels/out/2026-12-24/scouts')
def main(agent, beat):
    dest = OUT / f'{beat}.json'
    if dest.exists():
        print('exists, not overwritten:', dest); return 1
    msg = None
    for line in open(T / f'{agent}.output'):
        if not line.strip(): continue
        c = json.loads(line).get('message', {}).get('content')
        if isinstance(c, list):
            for b in c:
                if b.get('type') == 'tool_use' and b.get('name') == 'SubagentHandback':
                    msg = b['input']['message']
    if msg is None:
        print('no handback found'); return 1
    s = msg[msg.index('{'): msg.rindex('}') + 1]
    data = json.loads(s)
    OUT.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print('saved', dest, 'stories:', len(data.get('stories', [])))
    return 0
sys.exit(main(sys.argv[1], sys.argv[2]))

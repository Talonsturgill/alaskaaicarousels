"""Save an agent's final handback text verbatim to a new file under out/2026-12-24/."""
import json, sys, pathlib
T = pathlib.Path('/tmp/claude-0/-home-user-alaskaaicarousels/a59cbfb1-11a1-5b33-95ba-712e979c2b2d/tasks')
ROOT = pathlib.Path('/home/user/alaskaaicarousels/out/2026-12-24').resolve()
def main(agent, dest):
    dest = pathlib.Path(dest).resolve()
    if ROOT not in dest.parents:
        print('refused: outside', ROOT); return 1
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
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(msg if msg.endswith('\n') else msg + '\n')
    print('saved', dest, len(msg), 'chars')
    return 0
sys.exit(main(sys.argv[1], sys.argv[2]))

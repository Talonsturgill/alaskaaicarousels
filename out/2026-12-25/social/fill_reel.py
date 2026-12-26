#!/usr/bin/env python3
"""Fill the one open field of the deck's social manifests: the released Reel files.
Usage: python3 out/2026-12-25/social/fill_reel.py <tall reel.mp4> <square reel_square.mp4>
Tall goes to facebook, instagram, tiktok, youtube, threads, bluesky; square to linkedin, x,
telegram (the 12-24 split, deck-format). Pinterest and x_seg1 keep their stills."""
import hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
tall, square = (os.path.abspath(p) for p in sys.argv[1:3])
for p in (tall, square):
    for side in ('.reel.json', '.checks.json'):
        if not os.path.exists(p + side):
            sys.exit('missing %s beside %s: pass the files deck_reel.py made' % (side, p))
sha = {p: hashlib.sha256(open(p, 'rb').read()).hexdigest() for p in (tall, square)}
for name in sorted(os.listdir(os.path.join(HERE, 'manifests'))):
    path = os.path.join(HERE, 'manifests', name)
    m = json.load(open(path))
    changed = False
    for item in m.get('media', []):
        if item.get('path') in ('REEL_TALL', tall):
            item.update(path=tall, sha256=sha[tall]); changed = True
        elif item.get('path') in ('REEL_SQUARE', square):
            item.update(path=square, sha256=sha[square]); changed = True
    if changed:
        json.dump(m, open(path, 'w'), indent=1)
        print('filled', name, m['media'][0]['path'], m['media'][0]['sha256'][:12])

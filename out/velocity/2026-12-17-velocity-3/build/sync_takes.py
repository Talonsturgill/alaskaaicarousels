"""Puts the room's locked takes (voicejob/takes) into the reel-voice cache so prep and the mix use the locked voice.
The earlier measure takes with the same digests are kept in build/old_cache."""
import shutil
from pathlib import Path
R = Path('/home/user/velocity-worktree')
src = R / 'out/velocity/2026-12-17-velocity-3/build/voicejob/takes'
cache = R / '.tmp/reel-voice'
old = R / 'out/velocity/2026-12-17-velocity-3/build/old_cache'
old.mkdir(exist_ok=True)
for f in sorted(src.iterdir()):
    dst = cache / f.name
    if dst.exists():
        shutil.copy2(dst, old / f.name)
    shutil.copy2(f, dst)
    print('synced', f.name)

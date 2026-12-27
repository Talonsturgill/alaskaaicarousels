#!/bin/bash
set -u
RUN=/home/user/alaskaaicarousels; VW=/home/user/velocity-worktree
cd "$RUN"
git fetch origin main
git worktree remove --force "$VW" 2>/dev/null
git worktree add --detach "$VW" origin/main
[ -d "$RUN/out/velocity" ] && mkdir -p "$VW/out" && cp -rn "$RUN/out/velocity" "$VW/out/"
cd "$VW" && git log --oneline -1

#!/bin/bash
# regenerate plan (snapped starts in starts.json, music kept), validate, preflight, install, prep film.json
set -e
cd /home/user/velocity-worktree
B=out/velocity/2026-12-26-velocity-3/build
V=out/2026-12-26-velocity-3/room/voice_timing.json
N=out/velocity/2026-12-26-velocity-3
python3 $B/make_plan.py
python3 scripts/scene_plan.py validate $B/scene_plan.json --voice $V | tail -6
python3 scripts/film_preflight.py --plan $B/scene_plan.json --timing $V --narration $N/narration.json --claims $N/claims.json | head -30
if [ "$1" = "prep" ]; then
  python3 scripts/video_kit.py install --engine out/velocity/engine-v1/video-engine --custom $B/custom >/dev/null
  python3 scripts/video_kit.py prep --plan $B/scene_plan.json --kit $B/kit.json --copy $N/copy.json --out $B/film.json | tail -3
fi

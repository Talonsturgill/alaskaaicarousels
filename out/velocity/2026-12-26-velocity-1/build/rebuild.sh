#!/bin/bash
# regenerate plan, snap to music, quantize to frames, validate, preflight, prep film.json
set -e
cd /home/user/velocity-worktree
B=out/velocity/2026-12-26-velocity-1/build
V=out/2026-12-26-velocity-1/room/voice_timing.json
python3 $B/make_plan.py
python3 $B/set_music.py $B/scene_plan.json
python3 scripts/scene_plan.py snap $B/scene_plan.json --voice $V --out $B/scene_plan.json | tail -1
python3 $B/quantize.py $B/scene_plan.json >/dev/null
python3 scripts/scene_plan.py validate $B/scene_plan.json --voice $V | tail -4
python3 scripts/film_preflight.py --plan $B/scene_plan.json --timing $V --narration out/velocity/2026-12-26-velocity-1/narration.json --claims out/velocity/2026-12-26-velocity-1/claims.json | head -5 | tr -d '\n'; echo
python3 scripts/video_kit.py install --engine out/velocity/engine-v1/video-engine --custom $B/custom >/dev/null
python3 scripts/video_kit.py prep --plan $B/scene_plan.json --kit $B/kit.json --copy out/velocity/2026-12-26-velocity-1/copy.json --out $B/film.json | tail -3

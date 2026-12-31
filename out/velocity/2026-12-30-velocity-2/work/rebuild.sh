#!/bin/bash
set -e
cd /home/user/velocity-worktree
E=out/velocity/2026-12-30-velocity-2; VT=out/2026-12-30-velocity-2/room/voice_timing.json
python3 $E/work/make_plan.py
python3 scripts/video_kit.py music --plan $E/scene_plan.json --lane velocity --edition 2026-12-30-velocity-2 --voice $VT --no-log | tail -1
python3 $E/work/frame_align.py $E/scene_plan.json
python3 scripts/scene_plan.py validate $E/scene_plan.json --voice $VT | tail -1
python3 scripts/film_preflight.py --plan $E/scene_plan.json --timing $VT --narration $E/narration.json --claims out/2026-12-30-velocity-2/room/brief.json | head -4 | tail -2
flock /tmp/alaska-velocity-engine.lock python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom $E/custom >/dev/null
python3 scripts/video_kit.py prep --plan $E/scene_plan.json --kit $E/kit.json --copy $E/copy.json --out $E/film.json | tail -1
python3 $E/work/retime_film.py

#!/bin/bash
# regenerate plan and kit, snap to music, frame-align, validate, preflight, prep (run from the worktree root)
set -e
E=out/velocity/2026-12-24-velocity-3; V=out/2026-12-24-velocity-3/room/voice_timing.json
python3 $E/gen_plan.py >/dev/null
python3 scripts/video_kit.py music --plan $E/scene_plan.json --edition 2026-12-24-velocity-3 --lane velocity --voice $V | tail -1
python3 $E/frame_align.py $E/scene_plan.json
python3 scripts/scene_plan.py validate $E/scene_plan.json --voice $V | tail -1
python3 scripts/film_preflight.py --plan $E/scene_plan.json --timing $V --narration $E/narration.json --claims $E/claims.json > /tmp/claude-0/pf.json; python3 -c "import json;d=json.load(open('/tmp/claude-0/pf.json'));print(d['estimate'],d['pass'],d['hard'])"
python3 scripts/video_kit.py prep --plan $E/scene_plan.json --kit $E/kit.json --copy $E/copy.json --out $E/film.json | tail -1

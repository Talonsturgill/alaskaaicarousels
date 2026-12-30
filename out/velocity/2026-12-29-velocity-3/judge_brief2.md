# Judge the finished cut, 2026-12-29-velocity-3 (lane velocity, one look)
All paths under /home/user/velocity-worktree/out/velocity/2026-12-29-velocity-3. Score section 8 of knowledge/VIDEO_PLAYBOOK.md (repo root /home/user/velocity-worktree) on cut2/film2.mp4,
and review THE AI TELLS (AI_TELLS, lines 71 to 93 of scripts/velocity.py, all ten names) on both cuts and the pin.
- Frames, full size: judge2/index.json (square: judge2/square/index.json) (never judge a size from a sheet). Sheets: cut2/film2.mp4.sheet.jpg, square_sheet2.jpg. Pin: pin.jpg
- Checks: cut2/film2.mp4.checks.json. Timing, heard words: cut2/film2.mp4.reel.json. Script: narration.json. Plan: scene_plan.json. Claims: claims.json
- Known: pace is 159 words a minute; the room locked the voice over budget. Score it as you see it.
Write cut_score.json (the shape in your agent file, for this cut) and film_review.json:
{"checks": {<every AI tell name>: "pass" or "fail"}, "rounds": 2, "notes": "..."}. Score honestly, name each failing item with its frame.
This is look 2, the rebuilt cut. Look 1's files are cut_score_look1.json and film_review_look1.json: read them only after you have scored this cut, to say which old faults are fixed.
video_sha256: f58d3e36f63c99ab6a82910830fd58efef57b94ad5867639a3308bdb3647851e. Line 1's voice was re-transcribed four ways and all heard "quakes put six" (handoff_fix.md).

# Judge the finished cut, 2026-12-29-velocity-1 (lane velocity, one look)
All paths under /home/user/velocity-worktree/out/velocity/2026-12-29-velocity-1. Score section 8 of knowledge/VIDEO_PLAYBOOK.md (repo root /home/user/velocity-worktree) on cut/film2.mp4,
and review THE AI TELLS (AI_TELLS, lines 71 to 93 of scripts/velocity.py, all ten names) on both cuts and the pin.
- Frames, full size: cut/judge2/index.json (square frames: cut/judge2/square/index.json) (never judge a size from a sheet). Sheets: cut/film2.mp4.sheet.jpg, cut/square_sheet2.jpg. Pin: pin-01.jpg
- Checks: cut/film2.mp4.checks.json. Timing, heard words: cut/film2.mp4.reel.json. Script: narration.json. Plan: build/scene_plan.json. Claims: claims.json
Write cut_score.json (the shape in your agent file, for this cut) and film_review.json:
{"checks": {<every AI tell name>: "pass" or "fail"}, "rounds": 2, "notes": "..."}. Score honestly, name each failing item with its frame.
This is look 2, the repaired cut. Look 1's scores are cut_score_look1.json and film_review_look1.json: read them only after you have scored this cut, to say which old faults are fixed.
video_sha256 is cc531cdae6beb2804edf9b266c3e7539fefedd9005118273e57485da4cef996e (hashed by the builder; the main session checks it).

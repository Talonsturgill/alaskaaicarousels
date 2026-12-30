# Judge the finished cut, 2026-12-29-velocity-1 (lane velocity, one look)
All paths under /home/user/velocity-worktree/out/velocity/2026-12-29-velocity-1. Score section 8 of knowledge/VIDEO_PLAYBOOK.md (repo root /home/user/velocity-worktree) on cut/film.mp4,
and review THE AI TELLS (AI_TELLS, lines 71 to 93 of scripts/velocity.py, all ten names) on both cuts and the pin.
- Frames, full size: cut/judge/index.json (never judge a size from a sheet). Sheets: cut/film.mp4.sheet.jpg, cut/square_sheet.jpg. Pin: pin-01.jpg
- Checks: cut/film.mp4.checks.json. Timing, heard words: cut/film.mp4.reel.json. Script: narration.json. Plan: build/scene_plan.json. Claims: claims.json
Write cut_score.json (the shape in your agent file, for this cut) and film_review.json:
{"checks": {<every AI tell name>: "pass" or "fail"}, "rounds": 1, "notes": "..."}. Score honestly, name each failing item with its frame.

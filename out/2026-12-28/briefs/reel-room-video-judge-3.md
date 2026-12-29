# video-judge, deck Reel room, PLAN stage score (second look)
The fact-checker works in parallel; score the current plan and animatic now.
Edition 2026-12-28, deck Reel No.147, director's room round `room`, SECOND LOOK (review_round 1 before this score, cap 3). Write notes alone: do not read any other reviewer's notes.

Inputs (absolute paths; you can't list folders):
- Stills index (READ FIRST, every full-size 1080x1920 frame with its second and words): /home/user/alaskaaicarousels/out/2026-12-28/room/build/stills/index.json
- Contact sheet (order and rhythm only, never a size): /home/user/alaskaaicarousels/out/2026-12-28/room/build/animatic.mp4.sheet.jpg
- Voice transcript with word times: /home/user/alaskaaicarousels/out/2026-12-28/room/voice_timing.json
- Scene plan (the plan you score): /home/user/alaskaaicarousels/out/2026-12-28/room/scene_plan.json
- Signed narration: /home/user/alaskaaicarousels/out/2026-12-28/room/narration.json
- Animatic measured checks: /home/user/alaskaaicarousels/out/2026-12-28/room/build/animatic.mp4.checks.json
- Room notes and debate of the first look: /home/user/alaskaaicarousels/out/2026-12-28/room/notes/look-1/round-0/ (any notes of this look sit under /home/user/alaskaaicarousels/out/2026-12-28/room/notes/)
- Rubric ids and hard fail ids: RUBRIC and HARD in /home/user/alaskaaicarousels/scripts/director_room.py
- Playbook: /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md sections 7, 8, 9

Follow .claude/agents/video-judge.md exactly, stage "plan": all 27 items yes or no with evidence (timestamp or plan field), every hard fail checked clear, fail, or n/a (n/a only for A1, A3, M1, T1, T4, T5, D4 at the plan stage). Do not total points. A size or edge judgment names the frame file from the stills index.
Write your JSON with the Write tool to: /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/reel_room3_video-judge_plan.json
Reply with one line naming the file and your headline.

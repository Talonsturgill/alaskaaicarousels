# Brief: video-judge, CUT look 1 (velocity), edition 2026-12-25-velocity-2 (Nome thaw ponds, deep learning)

Lane velocity, room round `cut`, review_round 1 of 3, AI tells `rounds: 1`. Worktree `/home/user/velocity-worktree` (every path below is absolute). This is the film's only first look: you score the cut AND review THE AI TELLS in the same look. No plan look, no panel.

## Read first
- Rubric: `/home/user/velocity-worktree/knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- AI tells: `/home/user/velocity-worktree/prompts/velocity_routine.md`, only `### THE AI TELLS` to the next `##` heading.
- Room handoff (locks, what is on screen, open notes): `/home/user/velocity-worktree/out/2026-12-25-velocity-2/room/handoff.md`.

## The file you judge
- Cut: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/reel.mp4`, sha256 `edc4c7a264aab449ef43b826c2fe9b8d329b34d67933e03317933e63ba4b55b3`, 34.87 s. Put this exact sha in `video_sha256`.
- Stills index (full frames, read it first, sizes only from these files): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/build/stills/index.json`
- Contact sheets (order and rhythm only): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/reel.mp4.sheet.jpg` and the LinkedIn square `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/reel_square.mp4.sheet.jpg`
- Pin: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/pin.jpg`
- Sound and motion checks (both pass, -16.0 LUFS): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/reel.mp4.checks.json` and `reel_square.mp4.checks.json` beside it; mix and credit `reel.mp4.reel.json`, effects `reel.mp4.sfx.json`.
- Word times on the locked voice: `/home/user/velocity-worktree/out/2026-12-25-velocity-2/room/voice_timing.json`.
- Scene plan: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/build/scene_plan.json`
- Signed words: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/narration.json`; facts `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/claims.json`.

## Check against the signed words and locks (required)
Every caption and label matches narration.json and claims.json. Whisper heard "ponds" as "palms"/"pawns" in early takes: check no caption carries a misheard word, and judge voice_natural. Locks: ponds never shown growing, multiplying or spreading; no pond count, area change or trend; no recall figure; 0.88 precision always with F1 0.70; no named Nome road, runway or building at risk; nothing on Fairbanks or seismic; no "Army"; never "near Nome". Map: labels against the declaration in the handoff. The voice reads at about 146 wpm, under the 160 floor, and locked only because the take budget ran out: score pace honestly. The track is Sankalpa Trailhead (Mylar Man) and has no real ending.

## Write exactly two files, nothing else
- Score: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/cut_score.json` (the JSON in your agent file: all 27 items, all hard ids, stage `cut`).
- AI tells: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/film_review.json`, `"reviewer": "video-judge", "rounds": 1`, all ten checks pass or fail, notes naming the second or file.
Reply with one short line naming both files and both headlines.

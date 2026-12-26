# Brief: video-judge, FINAL CUT look (velocity), edition 2026-12-25-velocity-1 (DMV at-home test, Amendment One UPDATE)

Lane velocity, room round `cut`, final look at the round cap, AI tells `rounds: 2`. Worktree `/home/user/velocity-worktree` (every path below is absolute). This is a fresh look at a re-made cut; earlier faults were H2, S2, P4, A9, T1, T5. Check each yourself in this file, don't take any note's word for it. You score the cut AND review THE AI TELLS in the same look. No plan look, no panel.

## Read first
- Rubric: `/home/user/velocity-worktree/knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- AI tells: `/home/user/velocity-worktree/prompts/velocity_routine.md`, only `### THE AI TELLS` to the next `##` heading.
- Room handoff (locks, what is on screen, open notes): `/home/user/velocity-worktree/out/2026-12-25-velocity-1/room/handoff.md`.

## The file you judge
- Cut: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/reel.mp4`, sha256 `452a7cd46e998a08711396c3358d0e6f3998281ed9ee355567204c8dee884310`, 34.43 s. Put this exact sha in `video_sha256`.
- Stills index (full frames, read it first, sizes only from these files): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/stills/index.json`
- Contact sheets (order and rhythm only): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/reel.mp4.sheet.jpg` and the LinkedIn square `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/reel_square.mp4.sheet.jpg`
- Pin: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/pin.jpg`
- Sound and motion checks (both pass, -16.0 LUFS): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/reel.mp4.checks.json` and `reel_square.mp4.checks.json` beside it; mix and credit `reel.mp4.reel.json`, effects `reel.mp4.sfx.json`.
- Transcript with word times (faster-whisper on the locked voice): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/build/words2.json`; voice timing `/home/user/velocity-worktree/out/2026-12-25-velocity-1/room/voice_timing.json`.
- Scene plan: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/build/scene_plan.json`
- Signed words: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/narration.json` (fact_check lines_sha256 bd04ba3a...); facts `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/claims.json`.

## Check against the signed words (required)
Whisper heard "failed" on line 1 (signed: "fail") and "why you are disqualified" on line 4 (signed: "why you were disqualified"). The room's transcript match is 0.98 and re-voices are spent (0 left), so any fix has to be made in the picture. Check that every on-screen caption and label matches the SIGNED words and claims.json, never the misheard ones (no "FAILED", no "ARE DISQUALIFIED" anywhere on screen), and judge whether the spoken slips change a fact (FACT, numbers_match, voice_natural). Name the frame file for each finding.
Also hold the locks: no face box, face matching or facial recognition drawn or written; the review loop reads as CAN review (dotted), never a review of every flag; 9,645 reads "in 2026", never "all of 2026"; no named official.

## Write exactly two files, nothing else
- Score: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/cut_score_final.json` (the JSON in your agent file: all 27 items, all hard ids, stage `cut`).
- AI tells: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/film_review.json` (overwrite), `"reviewer": "video-judge", "rounds": 2`, all ten checks pass or fail, notes naming the second or file.
Reply with one short line naming both files and both headlines.

Score honestly: this score decides whether the film posts, and which weaknesses the owner is told about. Say plainly which open fails are locked words and which are picture.

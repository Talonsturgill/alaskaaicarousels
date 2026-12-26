# Brief: video-judge, CUT look 1 (velocity), edition 2026-12-25-velocity-3 (White House memo citing an Alaska case, SOMBER)

Lane velocity, room round `cut`, review_round 1 of 3, AI tells `rounds: 1`. Worktree `/home/user/velocity-worktree` (every path below is absolute). This is the film's only first look: you score the cut AND review THE AI TELLS in the same look. No plan look, no panel.

## Read first
- Rubric: `/home/user/velocity-worktree/knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- AI tells: `/home/user/velocity-worktree/prompts/velocity_routine.md`, only `### THE AI TELLS` to the next `##` heading.
- Room handoff (locks, what is on screen, open notes): `/home/user/velocity-worktree/out/2026-12-25-velocity-3/room/handoff.md`.

## The file you judge
- Cut: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/reel.mp4`, sha256 `a0c7833d138293dcf966503621e13ba0ca386ae8a3bbfae230f6429ef98e76f4`, 33.7 s. Put this exact sha in `video_sha256`.
- Stills index (full frames, read it first, sizes only from these files): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/stills/index.json`
- Contact sheets (order and rhythm only): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/reel.mp4.sheet.jpg` and the LinkedIn square `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/reel_square.mp4.sheet.jpg`
- Pin: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/pin.jpg`
- Sound and motion checks (both pass, -16.0 LUFS): `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/reel.mp4.checks.json` and `reel_square.mp4.checks.json` beside it; mix and credit `reel.mp4.reel.json`, effects `reel.mp4.sfx.json`.
- Word times on the locked voice: `/home/user/velocity-worktree/out/2026-12-25-velocity-3/room/voice_timing.json`.
- Scene plan: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/scene_plan.json`
- Signed words: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/narration.json`; facts `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/claims.json`.

## Check against the signed words and locks (required)
Every caption and label matches narration.json and claims.json. Locks: somber, document only, no person, child or image; footnote text cropped after "soldier" or "CSAM;"; category 1 reads exactly "Harms children and families"; the C17 quote is exact; the memo prints no date (December 22nd is the press date); 15 to 20 years is never a sentence served; no claim that the memo names Alaska tribes or a state. Rule on whether the track ("Simple Hop", Broke For Free) is restrained enough for this subject: the producer doubts it, and an ill-fitting track is a fix, not a note. The voice reads at about 157 wpm, under the 160 floor, and locked only because the take budget ran out: score pace honestly.

## Write exactly two files, nothing else
- Score: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/cut_score.json` (the JSON in your agent file: all 27 items, all hard ids, stage `cut`).
- AI tells: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/film_review.json`, `"reviewer": "video-judge", "rounds": 1`, all ten checks pass or fail, notes naming the second or file.
Reply with one short line naming both files and both headlines.

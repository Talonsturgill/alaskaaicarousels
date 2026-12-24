# Director, deck Reel, REPLAN stage (scene_plan.json against the re-voiced lines). Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The room accepted your debate (`submit debate` passed: 22 accept, 5 counter, all 9 fact notes
accepted). The room then re-voiced lines 4, 5 and 6 for fact flags f1, f2 and f3 (this was the LAST
re-voice, 2 of 2). The new voice is LOCKED: Gemini Sulafat, 6 lines, 95 words, 37.46 s (was 35.22 s),
voice_sha dd09cef5... Lines 1 to 3 kept their cached takes, so their timing is unchanged (line 1
0.15 to 5.74 s, line 2 6.04 to 11.53, line 3 11.83 to 16.67). Lines 4 to 6 moved: line 4 16.97 to
23.60, line 5 23.90 to 29.42, line 6 30.12 to 37.46 (0.7 s pause before it). The lock note says the
takes read at 153 words a minute (A11 wants 160 to 185); no re-voice is left, so that miss stays in the
score. Do not plan around it by speeding anything up. The room is in round `plan`.

Your stage: revise the current scene plan to the new timing and to your own decision log, one stage,
then end. You do not render, voice or score anything.

Read:
- `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json` (the NEW word times; every motion lands on a word from this file, nothing on a timer).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json` (the locked lines as voiced).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json` (the plan you are revising, plan_sha b02a2574; keep its `music` block as it is, the runner re-fits the music to the new voice with `video_kit.py music --voice`).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/debate.json`, its `decision_log` and your `director` answers: every shot it KILLED (s3-b recoloured bank, s4-a agreement wash, s2-b sonar fan, s6-a protection ring, the end dissolve to frame 0, the repeated haze beat in f0805/f0845, the blue stripe and class-flip tiles in s4-c/s5-a) leaves the plan, every CHANGE it lists goes in (haze uneven on sand and rock from frame 0, labels ABOUT 94% PRECISE and ABOUT 78% PRECISE, frame 0 rebuilt as the payoff close so the loop is picture-made, tags at y 260 or lower and 48 px, ILLUSTRATION on both wheelhouse shots, s1-c tilt, line-4 reverse and s5-a matched framing, source line on the payoff), and everything it KEPT stays.
- `/home/user/alaskaaicarousels/out/2026-12-23/room/beats.json` and `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (claims C01 to C10, target_runtime_s 40; show nothing beyond them).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md` (the producer's built components in `out/2026-12-23/reel/custom/` and kit `out/2026-12-23/reel/kit.json`; plan what those components and the kit already render wherever you can, so the producer rebuilds as little as possible).
- `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 5 (the scene plan template), 7 (the slideshow detector) and 8 (the rubric the judge scores).
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` sections 1 (`scene_plan.py`) and 2 (`submit plan`).
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the round and the next step.

Rules that bind this stage:
- Every shot has a `purpose` and a `camera.angle`; every motion lands on a word; the picture adds what the words don't.
- First 3 seconds: frame 0 is a picture, never black, something moves inside the first second and keeps moving to second 3; the first shot is already acting at frame 0.
- No line over 3 s without a change. Lines 4 to 6 are each longer now (6.6, 5.5 and 7.3 s): plan the change inside each.
- The payoff frame (94 on the sand edge against 78 on the rock of one cell finer than 30 m, line 6 now says "each cell") is the image the film builds to. Gold only on the cell.
- Spoken and on-screen words carry no claim the fact flags refused: never "hides the error", never "all the error on the rock", never "the 30 meter cell" as a size the source gives (it gives only an upper bound, FINER THAN 30 M).
- Maps are geographically correct: every label from `assets/geo/ak-gazetteer.json`, a map is code.
- On-screen text follows house rules: no dashes, straight quotes, "can't", ordinal dates without the year, none of the banned words in `config/brand.yaml`, no brand claims.
- Review is AT CAP (`run_cost.py review-room` 12.3 percent, room round_cap 1): the judge's next score releases this plan to render, so this plan is the film. Get it right here.
- Run `python3 /home/user/alaskaaicarousels/scripts/scene_plan.py validate <scratch scene_plan.json> --voice /home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json` until it exits 0 (Bash is for validate only; write the scratch copy with a heredoc under `/tmp/claude-0/`).

Return ONLY the scene_plan.json object as your final message, then one line with the validate result.
The main session saves it to `/home/user/alaskaaicarousels/out/2026-12-23/reel/scene_plan_r2.json`
and the next phase runner validates it, re-fits the music (`video_kit.py music --voice`), runs
`director_room.py submit 2026-12-23 plan out/2026-12-23/reel/scene_plan_r2.json`, then briefs the
producer for the animatic and follows what `status` prints.

# Director, deck Reel, plan stage (scene_plan.json). Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The voice is LOCKED (`director_room.py submit 2026-12-23 voice` passed: Gemini Sulafat, 6 lines,
95 words, 35.22 s, voice_sha 72e21304...; every take heard at match 1.0). The room is in round `plan`.
Your stage: write scene_plan.json against the locked voice timing (your agent definition, item 3).
One stage, then end. You do not render, voice or score anything.

Read:
- `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json` (every word's start_s and end_s; plan every motion on a word, nothing on a timer).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json` (the locked lines; line 6 has a 0.7 s pause before it).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/beats.json` (the locked beats and payoff frame) and `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (claims C01 to C10, target_runtime_s 40; show nothing beyond them).
- `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 3, 5 (the scene plan template), 6, 7 (the slideshow detector) and 8 (the rubric the judge scores).
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` sections 1 (`scene_plan.py`) and 2 (`submit plan`).
- `/home/user/alaskaaicarousels/video-kit/README.md` sections Inputs, The rig, Props that act, Sets and angles, Camera, What can't be rendered (plan only what the kit renders).
- Picture reference, the deck the Reel is cut from: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 and `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-01.png` to `slide-09.png` (art source only; the Reel is a coded film, never the slides on a timer).
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the round and the next step.

Rules that bind this stage:
- Every shot has a `purpose` and a `camera.angle`; every motion lands on a word from voice_timing.json; the picture adds what the words don't (F2, never "say 12 percent, show 12 percent" alone).
- First 3 seconds: frame 0 is a picture, never black, something moves inside the first second and keeps moving to second 3; the first shot is already acting at frame 0.
- No line over 3 s without a change. The payoff frame (94 on the sand edge against 78 on the rock of one 30 meter cell) is the image the film builds to.
- Maps are geographically correct: every label from `assets/geo/ak-gazetteer.json` (Kodiak, Gulf of Alaska), a map is code.
- On-screen text follows house rules: no dashes, straight quotes, "can't", ordinal dates without the year, none of the banned words in `config/brand.yaml`, no follow line, no brand claims. Gold only on the 30 m cell, as in the deck.
- Run `python3 /home/user/alaskaaicarousels/scripts/scene_plan.py validate <scratch scene_plan.json> --voice /home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json` until it exits 0 (Bash is for validate only; write the scratch copy with a heredoc under `/tmp/claude-0/`).
- The deck Reel review cap is three rounds (THE COST OF A RUN); get it right in this plan.

Return ONLY the scene_plan.json object as your final message, then one line with the validate result.
The main session saves it to `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`
and the next phase runner validates it, runs `director_room.py submit 2026-12-23 plan
out/2026-12-23/room/scene_plan.json`, then follows the next step `status` prints.

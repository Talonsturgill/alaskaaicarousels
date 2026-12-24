# Producer, deck Reel, animatic stage. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

You are the film producer for tonight's deck Reel (the room's brief names "deck-reel-producer"; you are
that role). One stage, then end: build the approved-to-animatic plan into a cheap animatic with the real
locked voice, music and effects, and submit it. You never publish, commit, push, or edit slides/,
render/ or review/ (another runner is fixing the deck's pixels there). You never change the plan's
words or the voice.

Room state: voice LOCKED (Gemini Sulafat, 35.22 s, voice_sha 72e21304...). Plan submitted and
validated (plan_sha 50f5e90e...), round `animatic`. Music already written into the plan by
`video_kit.py music --voice`: topi_reta_flower_power, 100 bpm, real ending, 6 of 16 cuts on beat
(edits_on_downbeats false). Gemini budget: 6 of 18 paid takes used for 2026-12-23; the takes are cached,
so `prep` must not pay for new ones.

Read:
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` sections 1 (`video_kit.py`, `deck_reel.py`), 2 (`submit animatic`), 4 (film_preflight), 5 (scene_plan) and 6 (the kit for custom shots: kit.json, maps and geo_check). Never open the tools' source.
- `/home/user/alaskaaicarousels/video-kit/README.md` (Commands a run uses, Inputs, Outputs, The escape hatch, Sound).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json` (the plan; its `notes` field binds the custom components) and `/home/user/alaskaaicarousels/out/2026-12-23/room/director_plan_reply.md` ("Before render" section).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`, `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`, `/home/user/alaskaaicarousels/out/2026-12-23/room/takes_result.json`, `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`.
- Facts only from `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (C01 to C10) and `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`.
- Art reference only: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 and `/home/user/alaskaaicarousels/out/2026-12-23/aggregates.json` (point P, 151.95W 57.551N, -83 m). The Reel is a coded film, never the slides on a timer.
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the next step.

Do:
1. Build the custom components the plan names (V141GulfRelief, V141Plotter, V141CellGrid, V141Bank, V141Wheelhouse) through the kit's escape hatch, in a working folder under `/home/user/alaskaaicarousels/out/2026-12-23/reel/` (custom/, kit.json). GULF OF ALASKA placed with akProject from `assets/geo/ak-gazetteer.json` and declared so `geo_check` passes. Gold #FFC72C only on the 30 m cell, its point and ring. No number on screen the voice doesn't say. ILLUSTRATION, TO SCALE tag hidden on the real-map shots, as the notes say.
2. `video_kit.py install --custom`, `prep` (film.json), `still` a handful of frames (frame 0, each scene, the payoff, the last frame) into `out/2026-12-23/reel/stills/` and look at them before rendering; fix what reads wrong.
3. `render` the silent picture, then `video_kit.py voice --no-log` for the animatic mix with the stem. Run `film_preflight.py --plan ... --timing ... --narration ... --animatic <animatic.mp4>` once and note the result: 10 of its points are lost to the locked voice (line 2's "In return" link, line 6's three numbers, length over 35 s), so 92 is out of reach without a re-voice and the preflight is not a gate for the deck lane. Do fix any hard fail (M5, FACT, T1) and any plan-free fix it names that the render can make.
4. `python3 scripts/director_room.py submit 2026-12-23 animatic <animatic.mp4> --stem <voice stem>`. It refuses on a sound or motion check fail or a duration more than 0.5 s off `length_s` (35.7): fix the render and submit again.
5. Run `video_kit.py index --dir` on the stills if you made any another way, so `out/2026-12-23/reel/stills/index.json` lists every frame for the panel.

Write `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md`: what is done and locked with file names (animatic path, stem, film.json, engine path, custom folder, stills index), the preflight result, the next step `director_room.py status` prints, open notes, Gemini takes left. Then end with at most ten lines naming those files.

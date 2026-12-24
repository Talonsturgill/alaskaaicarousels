# Producer, deck Reel, animatic stage (replan r2). Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

You are the film producer for tonight's deck Reel (the room's "deck-reel-producer" role). One stage,
then end: build the replanned scene plan into an animatic with the real locked voice, music and
effects, at render quality, and submit it. The judge's first score at this stage releases the plan to
render (review AT CAP, room round_cap 1), so build it well enough that the final render is the same
picture. You never publish, commit, push, or touch anything outside `out/2026-12-23/reel/` and
`out/2026-12-23/room/` (another runner is merging PR #716). You never change the plan's words or the voice.

Room state: voice LOCKED after the debate's revoice (Gemini Sulafat, 37.46 s, voice_sha dd09cef5...,
lines 4 to 6 re-voiced). Plan r2 submitted and validated (plan_sha e6028c98..., 0 hard fails, 0
notes), round `animatic`. `out/2026-12-23/room/scene_plan.json` is that plan (same bytes as
`out/2026-12-23/reel/scene_plan_r2.json`), length_s 38.8. Music re-fit by `video_kit.py music --lane
deck --voice`: blue_feather, 115.4 bpm, no real ending (the bed plays to the last frame), 10 of 16 cuts
on beat, edits_on_downbeats true. (The old animatic's topi_reta_flower_power is gone: it had been
logged under lane velocity by mistake.) Gemini: 9 of 18 paid takes used for this post; every take is
cached, so nothing you run may pay for a new one.

Read:
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` sections 1, 2 (`submit animatic`), 4, 5 and 6. Never open the tools' source.
- `/home/user/alaskaaicarousels/video-kit/README.md` (Commands a run uses, Inputs, Outputs, The escape hatch, Sound).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md` (the last producer's handoff: engine, custom components, kit, map, the two mixer lessons). It is your starting point; overwrite it at the end.
- `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`, whole. Its `notes` field binds the components, text boxes, tags, gold and sfx gains, and the director's decisions: the deckhand stays at line 2's "you get", the ONE CELL tag lands at 10.532, the FIVE FREQUENCIES label may be cut if it crowds.
- `/home/user/alaskaaicarousels/out/2026-12-23/room/debate.json` (what the panel asked for and the director accepted) and `/home/user/alaskaaicarousels/out/2026-12-23/room/review/` (the four first-look notes on the old animatic: fix what the new plan keeps).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`, `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json` (same lines as `/home/user/alaskaaicarousels/out/2026-12-23/narration.json`, which deck_reel reads beside copy.json), `/home/user/alaskaaicarousels/out/2026-12-23/room/takes_result.json`, `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`.
- Facts only from `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` and `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`. Line 6 no longer says "the 30 meter cell": draw no size the voice and brief don't give.
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the next step.

Do:
1. Reuse the custom components in `/home/user/alaskaaicarousels/out/2026-12-23/reel/custom/` (V141Bank, V141GulfRelief, V141Wheelhouse, V141Plotter, V141CellGrid and helpers; generators in `reel/build/`) and `reel/kit.json`, `reel/map.json`. Change them only where the r2 plan's shots, cues and notes differ from what they draw. Engine: `/home/user/velocity-worktree/out/velocity/engine/video-engine` (`video_kit.py install --custom` again after any component edit). `geo_check` must still pass; gold #FFC72C only on the cell; no number on screen the voice doesn't say; tags as the notes say.
2. `prep` a new `reel/film_r2.json` from the r2 plan (never overwrite film.json or film_tail.json). `still` frame 0, each scene, the ONE CELL tag at 10.532, the payoff and the last frame into `out/2026-12-23/reel/stills_r2/`, look at them full size, fix what reads wrong.
3. `render` the silent picture to `reel/video/animatic_r2_silent.mp4`, then `video_kit.py voice --no-log --lane deck` to `reel/video/animatic_r2.mp4`. The two lessons from the last stage: every sfx at gain_db -26 (the plan already sets it) so the voice sits 21 to 26 dB over music and effects, and deck_reel's tail rule (each line needs start + seconds + 0.3 before the next start, the last line before video length minus 1.0; 38.8 against 37.46 clears it). Run `film_preflight.py --plan ... --timing ... --narration ... --animatic ...` once and note the result; it is not a gate for the deck lane, but fix any hard fail (M5, FACT, T1) and any plan-free fix the render can make.
4. `python3 scripts/director_room.py submit 2026-12-23 animatic out/2026-12-23/reel/video/animatic_r2.mp4 --stem <its .voice.flac>`. It refuses on a sound or motion fail or a duration more than 0.5 s off 38.8: fix the render and submit again.
5. `video_kit.py index --dir out/2026-12-23/reel/stills_r2` so `stills_r2/index.json` lists every frame for the fact-checker and the judge.

Write `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md`: done and locked with file names (animatic, stem, film_r2.json, engine, custom folder, stills index), the preflight result, the next step `director_room.py status` prints, open notes, Gemini takes left. Then end with at most ten lines naming those files.

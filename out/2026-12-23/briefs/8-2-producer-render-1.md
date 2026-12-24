# Producer, deck Reel, render and cut stage. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

You are the film producer for tonight's deck Reel (the room's "deck-reel-producer" role). One stage,
then end: render the approved plan as the final film with the real locked voice, music and effects,
fixing the judge's render-level list, plus its square cut, and leave both checked and ready for the
judge's cut score. You never publish, commit, push, or touch anything outside `out/2026-12-23/reel/`
and `out/2026-12-23/room/handoff.md` (another runner may be merging PR #716).

Room state: the judge scored the plan 62 with one hard fail (T5) and the room RELEASED it to render
at the cap (`out/2026-12-23/room/review/video-judge_plan_r2.json`, `released_at_cap`). Round `render`,
review_round 1, round_cap 1. `python3 scripts/director_room.py approved 2026-12-23` exits 0 now.
It stays 0 only while `room/scene_plan.json` (plan_sha e6028c98...) and the voice (voice_sha
dd09cef5..., 37.46 s) are unchanged: NEVER edit, resubmit or revoice anything in `room/`. Every fix
below is made in the film, the components and the mix, not in the plan. Gemini: 9 of 18 paid takes
used for this post and every line is cached; nothing you run may pay for a new take.

DO NOT RUN `director_room.py cut` in this stage. The cap is reached: any cut call, scored or not,
counts as the last review round and releases the best cut on record, and an unscored cut would
release with no judge verdict. The video-judge scores your final film next, and the next runner runs
`cut` once with that score and your square cut.

Read:
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` sections 1, 2 (`cut`, `approved`), 6 and 7. Never open the tools' source.
- `/home/user/alaskaaicarousels/video-kit/README.md` (Commands a run uses, Inputs, Outputs, The escape hatch, Sound).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md` (the animatic producer's handoff: engine, custom components, kit, the music command, open notes). Your starting point; overwrite it at the end.
- `/home/user/alaskaaicarousels/out/2026-12-23/room/review/video-judge_plan_r2.json`, whole: `hard_fails` and `fix_list` are your work order, with the frame paths it cites in `out/2026-12-23/reel/stills_r2/`.
- `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json` (its `notes` bind components, tags, gold, sfx gains), `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`, `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`, `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`.
- Facts only from `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` and `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`. No number on screen the voice does not say.

Fix (judge's list; the render-level items all bind):
1. T5 (the hard fail): every key figure at 90 px type or more, measured off a full frame: 95% AGREE (s3-a, ~14 s), ABOUT 94% PRECISE and ABOUT 78% PRECISE (s4-c ~21.5 s, s5-a ~25.3 s), and both payoff edge labels including BEDROCK, ABOUT 78% PRECISE (s6-b, s6-c, 33.46 s to 38.8 s). Keep each plate inside x 120 to 900 by splitting onto two lines; text stays between y 262 and 1110 and inside the square window y 70 to 1290.
2. Music (A9): mix with blue_feather exactly as the animatic did: deck_reel with the arguments `video_kit voice` builds plus `--track blue_feather --music-skip 224.151 --music-fade 0.12 --no-log` (the pick is already logged under lane deck; `video_kit voice` alone drops the plan's track). Real ending on the last frame. Record music, track_id, credit (MacLeod) from the output.
3. J cuts and ambience: the mixer skips ambience/bed entries, so the hum (5.84 s), water bed (16.87 s) and hum (29.6 s) are not in the mix. Get them really into the mix (an sfx kind such as rumble at a low gain, or the kit's escape hatch) while the voice still sits 21 to 26 dB over music and effects (sfx at gain_db -26 got 22.4 dB). Prove it: name each bed in the `.sfx.json` and say the level you measured.
4. Wheelhouse: remove the dark pill blob in the plotter centre (f0920.png at 30.667 s, and under the fingertip in f0215.png). In s6-a give the deckhand a visible lean and stop the fingertip short of the rock edge so ABOUT 78% PRECISE reads on it.
5. s2-c: split the gold snap and the ONE CELL tag by at least 6 frames, keeping ONE CELL at 10.532 s (move the snap, not the tag).
6. Keep the caption chunk "because sand and mud calls" and the SAND AND MUD label from 20.15 s / 21.48 s as they are (the take can be heard as "pours"). Lift or shorten the sand grid so the caption box no longer covers its bottom row at 21.0 s (f0630.png).
7. s1-c: make the tilt to oblique and the lattice drape over the shelf break visible (f0165.png).
8. Shot lengths: cut times are the approved plan's and stay. Where a 2.6 s shot in the run s4-c, s5-a, s6-a, s6-b can carry a change of composition inside it on a spoken word, do it; never move a cut. Say what you did or that nothing fit.

Do:
1. Edit the V141 components in `out/2026-12-23/reel/custom/` (generators in `reel/build/`) and `reel/kit_r2.json` as needed; engine `/home/user/velocity-worktree/out/velocity/engine/video-engine`, `video_kit.py install --custom` after every component edit. `geo_check` must still pass; gold #FFC72C only on the cell.
2. `prep` `reel/film_final.json` from `room/scene_plan.json` (never overwrite film.json, film_r2.json or film_tail.json). `still` frame 0, every shot, ONE CELL at 10.532 and the snap before it, 21.0 s, each T5 figure, the payoff and the last frame into `out/2026-12-23/reel/stills_final/`; look at each full size and measure the T5 cap heights (90 px type is about 65 px cap in these faces); fix and re-still until each reads.
3. `render` the silent picture to `reel/video/film_final_silent.mp4`, then mix to `reel/video/film_final.mp4` with the music command in Fix 2 plus `--square-out reel/video/film_final_square.mp4`. deck_reel runs sound and motion and writes `film_final.mp4.checks.json`, `.reel.json`, `.voice.flac`, `.sheet.jpg`; a fail means fix the render and mix again. Duration within 0.5 s of 38.8. Read the printed `heard` lines (line 4 "calls" at about 20.7 s).
4. Run `python3 scripts/sound_check.py` and `python3 scripts/motion_check.py` on `film_final_square.mp4` (sound full mix, motion film rules; within 0.3 s of the film's length) and keep its sheet. Fix and recut on any fail.
5. `video_kit.py index --dir out/2026-12-23/reel/stills_final` so `stills_final/index.json` lists every frame for the judge. Also sample the square cut's first frame, ~14 s, ~21.5 s and last frame into `stills_final/square/` and index it.
6. Publish prep: run `python3 scripts/upload_post_rest.py deck-format --edition 2026-12-23` (video on every feed platform, a pin on Pinterest) and confirm `film_final.mp4.reel.json` matches the file's sha256 and names the voice. Do not write any manifest and do not upload.

Write `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md`: done with file names and sha256 (film_final.mp4, its stem, checks, sheet, square cut and its checks/sheet, film_final.json, stills_final/index.json), each judge fix done or not and why, the measured T5 sizes, the bed levels and voice-over-music dB, LUFS and peak, music/credit lines, the exact `cut` command the next runner runs (`director_room.py cut 2026-12-23 out/2026-12-23/reel/video/film_final.mp4 --score <judge cut score> --stem <stem> --square <square>`), and Gemini takes left. Then end with at most ten lines naming those files.

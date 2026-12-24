# Handoff, No.141 deck Reel, animatic stage (2026-12-23)

## Blocked: the animatic is NOT submitted. The orchestrator has to decide.

Two gates clash, and the room won't take the one fix that works in round `animatic`:

1. `video_kit.py voice` (deck_reel build_film) refuses any mix at the plan's length (35.7 s):
   `deck_reel: re-time the film so every line fits its scene (run --measure for each line's length)
     line 6 needs 6.7s, its scene gives 5.8s`
   The rule (deck_reel.py line 614): each line needs `start + seconds + 0.3 <= next start` (for the last
   line, `video length - 1.0`), with 0.02 s slack. Line 6 starts at 28.86 and its locked take is 6.36 s,
   so the video has to be at least 36.50 s. The plan's `length_s` is 35.7, which leaves 0.48 s after the
   last word. That passes validate (L1 allows up to 2.0 s) but the mixer won't accept it.
2. `submit animatic` refuses a video more than 0.5 s off `plan.length_s`. The most it accepts is 36.2 s,
   which is still too short for item 1.
3. The fix is a plan with a longer tail. I tried it and the room refused it:
   `REFUSED  the room is at round 'animatic'; this step belongs to plan or room or render or cut`

The proposed plan is ready and validated: `out/2026-12-23/reel/scene_plan_tail.json`
(`scene_plan.py validate` PASS, 0 hard fails, 1 note A8). It changes two things and leaves every word
alone:
- s6-c is 0.85 s longer (payoff hold, ring closes on "rock" and holds), so `length_s` goes to 36.55.
- Every sfx gets `gain_db: -26`. At the default -18 dB, the sfx counted as music while the voice spoke
  and the sound check failed: `the voice sits 20.5 dB over the music while it speaks, want 21 to 26`.
  At -26 it passes at 22.4 dB.

The animatic for that plan is rendered, mixed and checked:
- `out/2026-12-23/reel/video/animatic_tail.mp4` (36.57 s, sound_check pass, motion_check pass: 11
  compositions, dominant share 0.12)
- stem `out/2026-12-23/reel/video/animatic_tail.mp4.voice.flac`, checks
  `animatic_tail.mp4.checks.json`, sheet `animatic_tail.mp4.sheet.jpg`

Once the room can take the plan (orchestrator's call: reopen round plan, or `revoice --to voice`,
which re-locks), the steps are:
`director_room.py submit 2026-12-23 plan out/2026-12-23/reel/scene_plan_tail.json`, then
`director_room.py submit 2026-12-23 animatic out/2026-12-23/reel/video/animatic_tail.mp4 --stem out/2026-12-23/reel/video/animatic_tail.mp4.voice.flac`.
Nothing needs re-rendering, because the picture was built from that plan (`film_tail.json`).

## Done and locked (files)
- Engine: /home/user/velocity-worktree/out/velocity/engine/video-engine. `video_kit.py install
  --custom` was run, and the other editions' V1 to V3 files were kept.
- Custom folder: `out/2026-12-23/reel/custom/`. It holds V141GulfRelief, V141Wheelhouse, V141Plotter,
  V141CellGrid and V141Bank, plus the helpers V141Common.tsx, V141Util.ts, V141Img.ts (real DEM relief,
  generated) and V141Bank_img.ts (procedural seabed, generated). The generators are in
  `out/2026-12-23/reel/build/` (gen_relief.py, gen_bank.py, gen_lattice.py, kit_gen.py, proj.py).
- kit: `out/2026-12-23/reel/kit.json`. It sets `tag ""`. Each component draws its own tag: none on the
  real map, "ILLUSTRATION" on the wheelhouse and plotter, "ILLUSTRATION, TO SCALE" on the grid and bank
  and on the second half of s2-c.
- film.json: `out/2026-12-23/reel/film_tail.json` is the one in use. `film.json` is the 35.7 s version
  and can't be mixed.
- Map: `out/2026-12-23/reel/map.json`, also copied as `stills/map.json`. `geo_check check` says OK.
  GULF OF ALASKA sits at map-local (2380, 1440), akProject w = 3580, inside the gazetteer area. Kodiak is
  drawn but not labelled.
- Stills (from film_tail): `out/2026-12-23/reel/stills/index.json`, 20 frames covering frame 0, every
  scene, the payoff (f1040, f1070) and the last frame (f1095).
- `out/2026-12-23/reel/video/animatic_silent.mp4` is the 35.7 s picture. It can't be voiced (item 1).

## Preflight
`film_preflight` on animatic_tail with scene_plan_tail: estimate 80 of 92, no hard fails (M5, FACT and
T1 clean). It failed on links_but_therefore, one_fact_per_sentence and length_l3, which come from the
locked voice as expected. It also failed on one_signal_per_word, moving_holds_one_focal and
downbeats_real_ending (6 of 16 cuts on the beat), which are plan data. The render fixed
loops_to_frame_0: the last 0.5 s settles into frame 0 (the Gulf, the gold point and ring).

## Next step `director_room.py status` prints
"`video_kit.py music` (track, beats, snapped cuts), `film_preflight.py` until 92, then render a cheap
animatic with the real voice, timing, music and effects; `submit EDITION animatic animatic.mp4 --stem
voice.wav`" (round animatic, attempt 1).

## Open notes
- Kit sheet corrections. Section 7 says the voice sits "15 to 24 dB" over the music. The gate wants
  21 to 26, and sfx count as music. The 1.3 s tail rule in deck_reel is not in the sheet either.
- Word times come from film.json, which is measured from the takes, not from voice_timing. "sonar" is at
  8.47 s, before s2-b opens at 8.535, so the kit event uses `offset_s: 0.25`.
- Captions draw "Fisheries'" from the kit.
- Track: topi_reta_flower_power ("Back to the Flower Power", CC0). The music log is off (--no-log).

## Gemini
No paid takes this stage. spent('2026-12-23') = (6, 6), so 12 takes are left for this post and 54 for
the run.

# Handoff, No.141 deck Reel, animatic r2 (2026-12-23)

## Done and locked
- Animatic submitted and measured: `out/2026-12-23/reel/video/animatic_r2.mp4` (38.8 s, sound_check pass,
  motion_check pass: 13 compositions, dominant share 0.205, voice 22.4 dB over music and effects,
  -15.9 LUFS, peak -2.8 dBTP). Stem `animatic_r2.mp4.voice.flac`, checks `animatic_r2.mp4.checks.json`,
  sheet `animatic_r2.mp4.sheet.jpg`, silent picture `animatic_r2_silent.mp4`. Room is now at round `room`.
- film: `out/2026-12-23/reel/film_r2.json`, prepped from `room/scene_plan.json` r2 and `reel/kit_r2.json`
  (generator `reel/build/kit_gen_r2.py`). `film.json`, `film_tail.json` and `kit.json` are untouched.
- `reel/film_r2_mix.json` is film_r2.json with only the music cue changed (see Music). It was the mix input.
- Engine: /home/user/velocity-worktree/out/velocity/engine/video-engine. `install --custom` was run after
  the last edit, and the other editions' V1 to V3 files were kept.
- Custom folder `out/2026-12-23/reel/custom/`: every V141 component was rebuilt for r2. V141Bank draws
  s1-a, s4-a (the reverse, rot 90), s5-c, s6-b and s6-c, with haze on a matched 30 m cell grid (6 in 100 sand,
  22 in 100 rock) and only the rock haze deepening in s5-c. s1-a and the settled s6-c share one framing
  (cell centre 520, 935). V141GulfRelief draws s1-b and s1-c with no haze. V141Plotter draws s2-b as a plan
  view with one ping and no fan. V141CellGrid draws s2-c to s5-b, hatching wrong calls in place with no flip,
  stripe or tilt. V141Wheelhouse draws s2-a and s6-a. Common Tag: top at y 262, 48 px. Every label is 48 px
  or more and its plate is clamped inside x 120 to 900. All text sits between y 262 and 1110.
- Stills: `out/2026-12-23/reel/stills_r2/index.json`, 36 frames: frame 0, every shot, ONE CELL (f0316,
  10.53 s), the payoff (f1061, f1075, f1100, f1140) and the last frame (f1163).
- Map: `reel/map.json` is unchanged (GULF OF ALASKA at map-local 2380, 1440). Only the s1-c camera changed,
  so the label is never clamped off its point.

## Music (A9)
`video_kit.py voice --no-log` ignores plan.music.track_id and picked covert_affair. I mixed by calling
`deck_reel.py` with the same arguments `video_kit voice` builds, plus `--track blue_feather --music-skip
224.151 --music-fade 0.12 --no-log`. The cue moves 416 beats (whole bars) on from the fitted 7.86 s, so
the beat grid and downbeats are unchanged. blue_feather is 278 s long, not too short: the final phrase
ends near 35.3 s, and the ring-out decays to -43 LUFS on the last frame. That is the track's real ending,
and the mix reports real_ending true. The drop at 28.08 is gone.
OPEN: `room/scene_plan.json` still says `real_ending: false`, skip 7.86, "too short for its real ending",
because the room refuses a plan in this round. At render: either submit the plan with music
`{skip_s: 224.151, fade_s: 0.12, real_ending: true, ending: "The track's real ending lands on the last
frame."}`, or mix with the same deck_reel command (with `--track blue_feather`, because video_kit voice
alone picks another track).

## Preflight (not a gate for deck)
Estimate 76 of 92. No hard fails: M5, FACT and T1 are clean. Six items fail, all from plan or voice data:
links_but_therefore, one_fact_per_sentence, one_signal_per_word, moving_holds_one_focal,
lengths_vary_payoff_hold, pace_pause and length_l3 (38.8 s). loops_to_frame_0 passes.

## Next step (`director_room.py status`)
First look. naive-viewer, critic-swipe, critic-craft and fact-checker write notes (`submit notes ROLE`),
the moderator merges them, the director answers (`submit debate`), then the video-judge scores
(`submit score`, round_cap 1).

## Open notes
- The mixer's transcript heard line 4 as "sand and mud pours are about 94% precise". The locked take may
  say "pours" for "calls". The fact-checker and judge should listen at about 20.7 s. Revoices are used up
  (2 of 2).
- Film word times (measured) run up to 0.4 s earlier than voice_timing in lines 2 and 6. The components
  key to the film times, and labels never type across a cut. BEDROCK, ABOUT 78% PRECISE is set 14 frames
  into s6-c, at 35.83 s (plan at_s 35.792), after the pull-out settles.
- In s6-a the fingertip reaches the cell rather than stopping short of the rock edge (the kit's tap targets
  the screen centre). s3-c shows three of the five rust-outlined cells, not one.
- Kit sheet corrections: section 1 doesn't say that `video_kit.py voice` drops plan.music.track_id. Section 7
  says 15 to 24 dB, but the gate wants 21 to 26.

## Gemini
No paid takes this stage. spent('2026-12-23') = (9, 9): 9 left for this post, 51 for the run.

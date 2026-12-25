# Brief: critic-craft, deck Reel room, first look, edition 2026-12-24 (lane deck)

You are `critic-craft` (`.claude/agents/critic-craft.md`). Checkout `/home/user/alaskaaicarousels`.
You work alone: you do not see the director's reasoning or the other reviewers. `strict` is false
(first look). Premortem first, then run every shot against the slideshow detector, the picture-to-words
rules and the character rules.

## Read, by path (never a folder)
1. Your rubric: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 6.3, 6.4, 6.5, 7,
   section 8 (ids below) and section 9's F1 to F10.
2. STILLS INDEX, read it first: `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`
   (16 full-size 1080x1920 frames, each with its second and words). Any type size, edge or detail names
   the frame file it was read off, never a contact sheet cell.
3. Contact sheet, order and rhythm only: `/home/user/alaskaaicarousels/out/2026-12-24/film/animatic.mp4.sheet.jpg`.
4. Scene plan: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json` (13 shots, 6 beats; every
   shot's `purpose`, `camera.angle`, motions keyed to words, `cast`, `protagonist`).
5. Voice timing (the transcript with word times): `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json`.
6. Measured checks: `/home/user/alaskaaicarousels/out/2026-12-24/room/animatic.json` (motion: live motion
   4.9 percent, 12 compositions, largest 22 percent; sound: voice 22.4 dB over music, -15.9 LUFS).
7. Map declaration (for true geography): `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json`
   (labels from the gazetteer, `geo_check.py` OK; the Osprey Platform is deliberately not plotted).

## Context the room has fixed
- Only 3 Gemini voice takes remain for the whole run, so the spoken words can't change. Still note a
  spoken-word problem: the room answers it in the picture. Heard on the mix: line 1 "in" can sound like
  "and", FERC said as one word, "Foreland" as "Forland".
- The animatic's bed is `blue_feather`; the plan's track (cuts snapped to it, 8 of 12 on beat) is
  `silent_partner_vhs`. The final render must lay the plan's track. Judge downbeats against the plan's
  `music` and `cuts`, and don't spend a note on the stand-in bed's identity.
- Every scene carries its own honesty line (STUDY MODEL, NOTICE RETYPED, LAYOUT SCHEMATIC...). The water-light
  floor below y 1150 is outside the LinkedIn square and inside the 9:16 frame.

## Write
Exactly the JSON your agent file gives (`agent`, `premortem`, `strict`: false, `notes` with `id`, `rubric`,
`where`, `evidence`, `note`), to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/critic-craft.json` with the Write tool.
`rubric` is ONE id, nothing else: a playbook id (C1, C2, C4, P2, P4, M1, T4, T5, A7...), DN for detector
item N, LAW<n>, HOUSE, or a section 8 key: hook_test, hook_concrete_noun, hook_answered, first_change_1_5s,
nothing_off_hook, links_but_therefore, stake_line, one_fact_per_sentence, three_metaphors,
adds_beyond_words, no_static_line_over_3s, one_signal_per_word, pairs_mean, sound_off_ease,
verb_objective_obstacle, entrances_fit, recurring_job, moving_holds_one_focal, lengths_vary_payoff_hold,
half_cuts_carry, ambient_quarter, j_l_cuts, effects_count_reason, downbeats_real_ending, pace_pause,
loops_to_frame_0, length_l3. Every note has a `where` (second, shot id or plan field) and both `evidence`
and `note`. Never suggest the fix. Write nothing else anywhere. Reply with one line: the file and the
note count.

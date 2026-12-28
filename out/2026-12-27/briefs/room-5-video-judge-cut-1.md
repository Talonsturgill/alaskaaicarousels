# Brief: video-judge, deck Reel FIRST CUT (2026-12-27)

You are the video-judge (never the director or the moderator). Score the FINAL CUT, item by item,
against the rubric in /home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md section 2 ("Rubric
(100 points)") and the BAR and THE AI TELLS sections of /home/user/alaskaaicarousels/prompts/velocity_routine.md.
Work alone. Honest scores: a no needs its timestamp or frame.

- Stills from the final cut (read first; open frames by their absolute `file` paths): /home/user/alaskaaicarousels/out/2026-12-27/reel/final/stills/index.json
- Cut: /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel.mp4, sha256 b667b487a9fb89b9c1d94412a31fa793b8ca4c5e979f82c09a80915a967c1e0c
  and its checks: /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel.mp4.checks.json and /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel.mp4.reel.json
- Contact sheet, order and rhythm only, never a size: /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel.mp4.sheet.jpg
- Square cut and Pinterest voice-only cut, sheets for a crop check: /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel_square.mp4.sheet.jpg,
  /home/user/alaskaaicarousels/out/2026-12-27/reel/final/reel_voice_only.mp4.sheet.jpg
- Transcript, real word times: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Plan: /home/user/alaskaaicarousels/out/2026-12-27/room/scene_plan.json. Narration (locked, signed): /home/user/alaskaaicarousels/out/2026-12-27/narration.json. Signed claims: /home/user/alaskaaicarousels/out/2026-12-27/claims.json
- Music credit evidence (it is burned in at the mix, 33.95 s to the end): /home/user/alaskaaicarousels/out/2026-12-27/room/credit_check.json
- Producer notes: /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md

Known facts, not verdicts. The film runs about 35.4 s. The kit rendered with captions off, so no
caption cards are burned in: judge T1 on that. The credit sits over the map during the loop move, so
the last frame differs from frame 0 by the credit band.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/cut_score_1.json

Schema (the total is computed by the room, do not write one, and add no other key):
{"judge": "video-judge",
 "video_sha256": "b667b487a9fb89b9c1d94412a31fa793b8ca4c5e979f82c09a80915a967c1e0c",
 "items": {"<rubric id>": {"pass": true|false, "evidence": "<frame file or seconds; required when false>"}, ...},
 "hard_checked": {"<HARD id>": "clear"|"fail", ...},
 "hard_fails": [{"id": "<HARD id>", "evidence": "..."}]}
- `items` must hold every one of these 27 ids: hook_test, hook_concrete_noun, hook_answered,
  first_change_1_5s, nothing_off_hook, links_but_therefore, stake_line, one_fact_per_sentence,
  three_metaphors, adds_beyond_words, no_static_line_over_3s, one_signal_per_word, pairs_mean,
  sound_off_ease, verb_objective_obstacle, entrances_fit, recurring_job, moving_holds_one_focal,
  lengths_vary_payoff_hold, half_cuts_carry, ambient_quarter, j_l_cuts, effects_count_reason,
  downbeats_real_ending, pace_pause, loops_to_frame_0, length_l3.
- `hard_checked` must hold every HARD id: H1 H2 H3 S2 P1 P2 P4 P7 C1 C2 C4 M1 A1 A2 A3 A5 A7 A9 T1 T2
  T4 T5 L1 D1 D2 D4 D9 FACT. "n/a" is not allowed at the cut: check every one.
- `hard_fails` lists each id marked "fail", with evidence (empty list when none).


Do not run any director_room.py command. Reply with one short line: the file and any hard fail.

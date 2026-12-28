# Brief: video-judge, deck Reel plan score, look after replan v2 (2026-12-27)

You are the video-judge (never the director or the moderator). Score the PLAN and its animatic,
item by item, against the rubric in /home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md
section 2 ("submit score", "Rubric (100 points)") and the BAR and THE AI TELLS sections of
/home/user/alaskaaicarousels/prompts/velocity_routine.md. Work alone. Honest scores: a no needs its
timestamp or plan field.

- Stills index (read first; open frames by their absolute `file` paths, 18 full-size 1080x1920
  frames, at least one per shot of 15, plus frame 0 and the last frame 1061):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Animatic (35.4 s, voice and music mixed, `--no-log`): /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4
  and its checks (sound pass, voice 21.1 dB over music; motion pass, live median 4.5 percent, opening
  9.2 percent, 16 cuts): /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.reel.json and
  /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.checks.json
- Contact sheet, order and rhythm only, never a size: /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.sheet.jpg
- Transcript, real word times of the locked voice: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Plan (15 shots, 6 beats BUT, BUT, THEREFORE, THEREFORE, BUT, END; validate PASS; plan_sha 88ac8250...bf51):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json (the room's copy: out/2026-12-27/room/scene_plan.json)
- Voice timing (syllable estimate, up to 0.6 s off the real take; the animatic animates to the real times):
  /home/user/alaskaaicarousels/out/2026-12-27/room/voice_timing.json
- Narration (locked, signed): /home/user/alaskaaicarousels/out/2026-12-27/narration.json
- What the room asked for: /home/user/alaskaaicarousels/out/2026-12-27/room/replan.md and debate.json
- Producer notes: /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md ("Open notes")

Context. film_preflight estimate 98 (only miss length_l3: 35.4 s; deck_reel refused 35.0 s with
"line 6 needs 7.3s, its scene gives 6.9s"). The three first-look FACT flags should be visibly fixed:
no "THE NOTICE NEVER NAMES ALASKA" anywhere; the clause label reads "2025 DRAFT, ALASKA SECTION"
with no section number (f0115); "UP TO 50 PERCENT UNLESS WAIVED" is one full row for all of s6-b
(f0905). Check them yourself on the frames.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/score_plan_3.json

Schema (`director_room.py submit 2026-12-27 score FILE` refuses anything else; the total is computed
by the room, do not write one):
{"judge": "video-judge",
 "items": {"<rubric id>": {"pass": true|false, "evidence": "<frame file, seconds or plan field; required when false>"}, ...},
 "hard_checked": {"<HARD id>": "clear"|"fail"|"n/a", ...},
 "hard_fails": [{"id": "<HARD id>", "evidence": "..."}]}
- `items` must hold every one of these 27 ids: hook_test, hook_concrete_noun, hook_answered,
  first_change_1_5s, nothing_off_hook, links_but_therefore, stake_line, one_fact_per_sentence,
  three_metaphors, adds_beyond_words, no_static_line_over_3s, one_signal_per_word, pairs_mean,
  sound_off_ease, verb_objective_obstacle, entrances_fit, recurring_job, moving_holds_one_focal,
  lengths_vary_payoff_hold, half_cuts_carry, ambient_quarter, j_l_cuts, effects_count_reason,
  downbeats_real_ending, pace_pause, loops_to_frame_0, length_l3.
- `hard_checked` must hold every HARD id: H1 H2 H3 S2 P1 P2 P4 P7 C1 C2 C4 M1 A1 A2 A3 A5 A7 A9 T1 T2
  T4 T5 L1 D1 D2 D4 D9 FACT. "n/a" is allowed only for A1 A3 M1 T1 T4 T5 D4 at this plan stage.
- `hard_fails` lists each id marked "fail", with evidence (empty list when none).

Do not run `submit score` yourself unless your caller says so. Reply with one short line: the file,
your total and any hard fail.

# Brief: video-judge, deck Reel PLAN look 1, edition 2026-12-24 (lane deck) -- SKELETON

RUNNER: fill the three FILL fields after `submit debate` lands (and after any `submit plan` + `submit
animatic` the debate forces), then start the judge. Run `python3 scripts/run_cost.py review-room` and
`python3 scripts/director_room.py status 2026-12-24` first; the room must say the judge scores next.

You are a fresh `video-judge` (`.claude/agents/video-judge.md`). Checkout `/home/user/alaskaaicarousels`.
You did not plan, make or debate this film. You score the PLAN and its ANIMATIC once (the gate to the final
render), write one file and end.

## Read, by path (never a folder)
1. Your rubric: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 8 (27 items, 28 hard fail
   ids, exactly as your agent file lists them), section 7 (the slideshow detector), section 9.
2. STILLS INDEX, read it first: FILL (default `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`,
   16 full-size frames; if the plan changed, the runner rebuilds it from the new animatic with
   `video_kit.py index --dir`). Every type size, edge or detail names the frame file it was read off.
3. Contact sheet, order and rhythm only: `/home/user/alaskaaicarousels/out/2026-12-24/film/animatic.mp4.sheet.jpg`.
4. Scene plan as scored: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json`, plan_sha FILL
   (look-1 plan: 25255fac5f2fb662d8fe76393ad52e3c0bdafeca61e30db061d2921974e4e73c).
5. Voice timing: `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json` (voice 9f41d094...,
   34.57 s, about 160 wpm, 0.6 s pause before the last line).
6. Measured animatic: `/home/user/alaskaaicarousels/out/2026-12-24/room/animatic.json` (sound, motion).
7. The debate: FILL (the panel's notes in `out/2026-12-24/room/notes/round-0/` and the submitted debate),
   read for what was accepted and what was rejected with a reason. You score what you see, not the debate.
8. Facts: `/home/user/alaskaaicarousels/out/2026-12-24/film/claims_film.json` and the map declaration
   `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json`.

## Known upstream, never rounded up
- The spoken words are locked: only 3 Gemini takes remain for the run, so no re-voice. Points lost only in
  the voice (pace_pause, one_fact_per_sentence on line 5 "seven point seven") are scored as heard.
- Length 35.9 s = 34.57 s of voice plus a 1.33 s tail deck_reel needs; score `length_l3` on 35.9 s.
- The animatic's bed is `blue_feather`; the plan's track is `silent_partner_vhs` (cuts snapped, 8 of 12 on
  beat). The final render must lay the plan's track. Score `downbeats_real_ending` on the plan's `music` and
  `cuts`; the plan's track has no real ending ("the bed plays to the last frame"), so judge that honestly.

## Score
Every one of the 27 items `{"pass": true|false, "evidence": "..."}`, each no with a second or a plan field.
Every hard fail id `clear`, `fail` or `n/a` (n/a only for A1 A3 M1 T1 T4 T5 D4 at this stage), each fail
also in `hard_fails` with where and evidence. When in doubt, no. Do not total.

## Write exactly one file (Write tool, nothing else anywhere)
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/plan_score.json`:
`{"judge": "video-judge", "stage": "plan", "items": {...27...}, "hard_checked": {...28...}, "hard_fails": [...]}`.
Reply with one line: the file, items failed, hard fails.

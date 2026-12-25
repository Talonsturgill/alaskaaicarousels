# Brief: video-judge, deck Reel PLAN score, look 2 (replanned film), edition 2026-12-24 (lane deck)

You are a fresh `video-judge` (`.claude/agents/video-judge.md`). Checkout `/home/user/alaskaaicarousels`.
You did not plan, make or debate this film. You score the PLAN and its ANIMATIC once (the gate to the final
render), write one file and end. Score honestly: what you see and hear, never rounded up, never down.

## Read, by path (never a folder)
1. Your rubric: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 8 (27 items, 28 hard fail
   ids, exactly as your agent file lists them), section 7 (the slideshow detector), section 9.
2. STILLS INDEX, read it first: `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`,
   23 full-size frames of the new animatic at 30 fps (f0000 f0028 f0045 f0074 f0148 f0194 f0226 f0330
   f0378 f0408 f0432 f0444 f0465 f0553 f0606 f0652 f0704 f0750 f0798 f0898 f0960 f0990 f1063). Every type size, edge
   or detail names the frame file it was read off.
3. Contact sheet, order and rhythm only:
   `/home/user/alaskaaicarousels/out/2026-12-24/film/animatic.mp4.sheet.jpg`.
4. Scene plan as scored: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json`,
   plan_sha c7bfaae8457dd27c2c87573fed2d1992c3167e8d56d783a206d5180214600591 (12 shots, 11 cuts).
5. Voice timing: `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json` (voice_sha
   1e6f9a1c8df515b67b406532d0646932fa6a672feb8790871a9a0961f24e77c3, 34.13 s, 92 words, 162.4 wpm,
   0.55 s locked pause before line 6, first voiced sample 0.20 s).
6. Measured animatic: `/home/user/alaskaaicarousels/out/2026-12-24/room/animatic.json` (animatic sha256
   b133394431699be23841544041ae6ad9140679e80828ba259b94e5d87b5b990c, 35.47 s; sound and motion verdicts).
7. The debate: `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/debate.json` (merged notes,
   accepted and rejected with reasons, the 17 item work order) and the producer's measured account of each
   work-order item, sections "APPLY-2" and "APPLY-3" (the fact-checker's look-2 fixes) of `/home/user/alaskaaicarousels/out/2026-12-24/room/handoff.md`
   (read it as claims to check against the frames, not as evidence). You score what you see.
8. Facts: `/home/user/alaskaaicarousels/out/2026-12-24/film/claims_film.json`, the map declarations
   `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json` and `film/map_last.json`, and the
   fact-checker's look-2 notes `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-2/fact-checker.json`.

## Known losses, stated upfront, scored as they are
- Length: the film is 35.46 s (34.13 s of voice plus the 1.33 s tail deck_reel needs) against the 35.0 s
  L3 cap. `length_l3` is scored on 35.46 s.
- The voice is locked (no paid re-voice left; the room's lock takes no lead or gap option). Points lost
  only in the voice (pace, pauses, one_fact_per_sentence on line 5 "seven point seven") are scored as heard.
- s3-b's map terrain image ends at about y 1300 and fades to the room's dark colour below it; the ground
  does not reach y 1920 in that shot (the other 11 shots reach it).
- Music is `silent_partner_vhs` (skip 69.64 s, the track's own end, real_ending true in the mix report).
  Its last 2 s are separate stutter hits falling away (peaks at -2.0, -1.25, -0.75 s from the end, silence
  between), not a held chord. Judge `downbeats_real_ending` on what that ending is.

## Score
Every one of the 27 items `{"pass": true|false, "evidence": "..."}`, each no with a second, a frame file or
a plan field. Every hard fail id `clear`, `fail` or `n/a` (n/a only for A1 A3 M1 T1 T4 T5 D4 at this
stage), each fail also in `hard_fails` with where and evidence. When in doubt, no. Do not total.

## Write exactly one file (Write tool, nothing else anywhere)
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-2/plan_score.json`:
`{"judge": "video-judge", "stage": "plan", "items": {...27...}, "hard_checked": {...28...}, "hard_fails": [...]}`.
Reply with one line: the file, items failed, hard fails.

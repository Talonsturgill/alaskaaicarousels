# Handoff, deck Reel No.148 (2026-12-29), DEBATE AND REPLAN stage, STOPPED before the video-judge

## Status
Room `out/2026-12-29/room`: round `room`, debate submitted (35 notes, accepted), changed plan submitted
(plan_sha 0a42ce4742891e724ef9fece4a5f5159e39912a0cb45b5eb388f87dd3313db18), new animatic submitted and measured.
`status` panel is now `fact-checker` only (later look), then the video-judge scores (`submit score`).

## Done and locked
- Debate: `room/panel1/debate.json` (moderator room-moderator, director velocity-producer). 16 groups: 13 accept,
  3 counter (stake gloss, per pound, label redundancy), 0 reject, 0 dropped. All five FACT flags accepted as written.
  The moderator's text says 36 notes; the panel files hold 35 (5 + 7 + 7 + 16) and the room counted 35.
- Plan: `film/scene_plan.json` built by `film/build_plan2.py` (v1 kept as `build_plan_v1.py`, `scene_plan_v1.json`,
  `kit_v1.json`, `custom_v1/`). 12 shots, cuts on the Covert Affair beat grid, length 34.85. Validate PASS (3 notes:
  T6 on two long true labels, P2 on l6 "pending"). Preflight 97 pass with the animatic (`film/preflight2.json`);
  the only fix is one_fact_per_sentence on signed line 2.
- Measured word times: `film/film_measured_timing.json` (prep's alignment of the real takes, checked against
  an energy scan of the takes and against `film/whisper_words.json`). voice_timing.json is a syllable estimate and
  is off by up to 0.64 s in l1 ("billed") and 0.44 s in l6 ("pending"). Picture events, peaks and sfx sit on the measured times.
- Kit: `film/kit.json`, captions ON (the kit sheet makes T1 a cut hard fail without them), tag off.
- Custom shots in `film/custom/`: V148Cover (frame 0, FindBar, CoverLayer), V148Dock, V148Scale, V148Tote, V148Lag,
  V148Invoice, V148Find, V148Chain, V148Plan, V148Rings, V148Fig (figures, fish, sea). Helper V148Kit.ts (+ swingLight).
  The old V148Notice, V148Price and V148Abbrev are unused but still installed, and so is a test V148Test in the engine clone.
- Plates: rows and columns 0 to 2 at the edges rewritten in `film/plates/*.png` and the engine's `public/v148/` (fixes the white sliver).
  `gen_plates.py` does not do this yet: a regen brings the sliver back.
- Map: one label, ALEUTIAN ISLANDS (C72), `film/map_chain.json`, geo_check OK. No ring, fill or outline. Unalaska,
  Port Moller and Kodiak labels removed.
- Animatic: `film/animatic2.mp4` (sha256 30656aca788f6bf9256796d55f12dd52e7a3c02deb78d66dab24734394d41d77),
  voice stem `animatic2.mp4.voice.flac`, frame sheet `film/animatic2.mp4.sheet.jpg`. Sound pass (-15.9 LUFS, voice
  22.5 dB over music); motion pass (11 compositions, dominant 14 percent, live motion median 10.9 percent). Stills: `film/stills4` to `stills6`.

## What changed in the picture
Frame 0 has a search bar (FEE NOTICE "AI" 1 MATCH) over 1.65 PERCENT with a gold sliver to scale on an EX-VESSEL VALUE
bar, with the unlabelled Aleutian chain underneath. The bar stays at the top until 17.2 s. Buyers act on a dusk dock,
at a lamp-lit scale, on a crate under a year line drawn to scale, and catch the invoice. The search runs on "AI" (footnote
"AI =" left blank) and the blank fills once on "Aleutian" over the same chain. A stamp says NOT IN THE NOTICE on "artificial";
the NMFS official carries in the plan; the project title is read in full ("AI tools" highlighted, "= EM", EM IN THE PLAN: USUALLY VIDEO).
Five rings; the payoff clause holds from "pending" through the last word, then dims out to frame 0.

## Takes
Gemini 11 of 18 used for this post (11 of 60 for the run): nothing was paid at this stage (every prep and voice was cached). Revoices 0 of 2.

## Commands the next stage needs
- Rebuild: `python3 out/2026-12-29/film/build_plan2.py x out/2026-12-29/film/music_src.json`, validate, then
  `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-29/film/custom`,
  `video_kit.py prep --plan out/2026-12-29/film/scene_plan.json --kit out/2026-12-29/film/kit.json --copy out/2026-12-29/copy.json --out out/2026-12-29/film/film.json`,
  `video_kit.py render --engine out/velocity/engine/video-engine --film out/2026-12-29/film/film.json --out <silent.mp4>`,
  `video_kit.py voice --film out/2026-12-29/film/film.json --silent <silent.mp4> --copy out/2026-12-29/copy.json --out <out.mp4> --lane deck --edition 2026-12-29 [--no-log]`.
  (`voice --film` takes film.json and `--silent` the rendered video; the sheet's table reads as if `--film` were the video.)
- Never re-run `video_kit.py music` (it logs a play). The final render's voice call runs without `--no-log` and with `--square-out`.

## Unresolved, for the judge and the next stage
- The work light (a soft glow swaying over the dock, scale, year line, search page and ring boards) is there to keep live
  motion in the holds. No lamp is drawn, so a judge could read the glow as unmotivated. Lower its opacity only with motion_check rerun.
- Figures are simple rim-lit silhouettes (no faces, rigid limbs). They read as people but are basic; the seated pose in s3-a is stiff.
- The music credit card that deck_reel draws from 33.34 s sits over the payoff's last second and the loop.
- Whisper still hears "fee notice" as "phenotes" (l4) and "billed" as "build" (l1). These are voice issues and can't be fixed in the picture.
- one_fact_per_sentence on l2 (signed line) and the P2 note on l6 "pending" (measured 0.44 s after the estimate) stand.
- Loop: the last frame equals frame 0. The move into it is a 0.3 s dim and a 0.36 s fade, not a hard match, and craft rule 12 asks for no crossfade.

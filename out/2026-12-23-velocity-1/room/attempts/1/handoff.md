# handoff: 2026-12-23-velocity-1, FIX round 2, part A (script) done, STOP for the fact-checker. Part B (build) starts from here.

## PICTURE FIX LIST FOR PART B (judge, cut round 1: cut_score.json + film_review.json)
1. T4 cut-off notice text: no lettering outside x 120. f0225 notice heading cropped to "LES"/"2nd"; f0262 rules notice heading and rows 01 to 04 start at x 42; f0410 guidelines notice at x 6 to 46 with the left pin cut off.
2. T5 rows at 22 px: every row the line depends on at least 48 px cap height (entry notice rows f0085, guideline rows f0410, the postmark ring "POSTMARKED" f0565). ILLUSTRATION chip is about 18 px.
3. Wrong "DEC 3" postmark (f0565): the stamp clips the "1" of DEC 31 and "POSTMARKED" crosses the ring. Keep DEC 31 whole and clear. Also f0085 the hand covers "04" and the "M" of "Mail or digital entry".
4. s2a unreadable notice (adds_beyond_words): the official points at a notice we can't read under "the rules". Show the readable line (the AI row) or drop the official point.
5. Entrances: s1b, s2a, s3a labelled E3 but are E1 holds ("already at the easel"); label truthfully or make them real cut-on-action close framings on a stressed word. s5a E2 "walks in" but the official already stands at the left edge beside an empty easel: do a real camera reveal on the word that names him (now "governor's pick" in line 5).
6. Obstacles that block (verb_objective_obstacle): the painter's obstacle must stand in her way (now: the postmark clock / culture ask), the official's obstacle must block his objective, not be his own rule.
7. Cuts that carry: 7 of 12 cuts carry nothing (s1a>s1b, s1b>s1c, s2b>s2c, s3a>s3b, s4b>s4c, s4c>s5a, s5a>s5b). Match action, eyeline, shape or a named topic turn on each.
8. The silent cut to an empty easel/corkboard at 23.71 s fell in the pause before the last line: J-cut it under voice or an effect, and never open on an empty frame.
9. Frozen end hold: f0900 to f0938 identical, the painting hand frozen in the same pose since 23.0 s. The payoff hold must move (one focal thing alive) and loop to frame 0.
10. Hook picture: frame 0 showed a blank calendar page with the 31 arriving at 0.8 s and no AI element until 7.5 s. Put "31" and an AI element (the GENERATED IMAGE print / NOT A VALID ENTRY) on screen inside 0 to 3 s.
11. three_metaphors: key_idea_metaphors must be three alternatives for ONE key idea, with "chosen" one of them and a written reason.
12. pin.jpg title used curly apostrophes; use straight quotes.

## NEW SCRIPT (part A, unsigned, needs the fact-checker)
- out/velocity/2026-12-23-velocity-1/narration.json (room copy identical). No fact_check block. Lint: "clean, 89 words" (18/18/18/18/17).
- lines_sha256 (scene_plan.sha_of(lines)) = 38165225c696698bfeaf047396e55bac717fd204d974e742c3f4ebad0b6d0d21
  1. December 31st, Alaska artists without AI art get their last day to enter the governor's 2027 holiday card. [V05 V03 V10 V09]
  2. That means AI art, even sent in on time, will not be considered a valid entry. [V03 V06]  (THEREFORE)
  3. Yet the guidelines ask for more, saying the art should speak to the culture and values of Alaska. [V12]  (BUT)
  4. Still, even that art must be postmarked before the close on December 31st if it goes by mail. [V07 V05]  (BUT)
  5. But just one entry, the governor's pick from statewide entrants, will go out to thousands of recipients. [V10 V08]  (BUT, pause_before 0.7)
- hook_who "Alaska artists", hook_stake "AI art" (both in the first 7 words, before about 3 s). The 11:59 time is no longer spoken (whisper writes "11.59pm", match 0.375); the clock can still show 11:59 P.M. in the picture. "Alaskan" is gone (line 3 ends "of Alaska").
- Beats: S2/D9 route to beats. New beats ready at out/velocity/2026-12-23-velocity-1/build/beats_r2.json (links THEREFORE, BUT, BUT, BUT). If the room asks, `revoice --to beats` then `submit beats` with it; otherwise `revoice --to voice`. Revoices left 2.
- Next for part B after the signature: revoice, voice once (`deck_reel.py --film ... --measure`), `submit voice`, re-plan on the new timing (the old cuts no longer fit), new animatic, render, voice, pin, `cut`.
- Gemini: 5 spent for this post (13 left); run total 37 of 60. A full re-voice is 5 takes.

---
## Previous stage (build, round 1), kept for reference
# handoff: 2026-12-23-velocity-1 (governor's holiday card competition bans AI art), BUILD stage done, STOP for the video-judge

## Done and locked
- Signature checked: lines_sha256 a15bb083...2fc2ec9 equals scene_plan.sha_of(lines). Nothing edited, no word changed.
- Voiced once (5 paid takes, all five lines passed the take checks). Whisper heard "11.59pm" on line 4 and "a lask in" on line 3; the takes still passed.
  takes: out/velocity/2026-12-23-velocity-1/takes_result.json. `submit voice` locked it at 29.88 s, pace about 163 wpm, voice_sha 943f7299...
- Plan: out/velocity/2026-12-23-velocity-1/scene_plan.json (room copy out/2026-12-23-velocity-1/room/scene_plan.json), 13 shots, length 31.30 s.
  The generator is build/gen.py (rerun with KEEP_CUTS=1 to keep the snapped cuts). Kit: kit.json from build/kit_gen.py.
  Custom shots: custom/V1Card.tsx (desk and card face), V1Reject.tsx (stamped generated print), V1Mail.tsx (envelope and postmark, clock).
  Installed into out/velocity/engine/video-engine/src/kit/custom. V2Stack was kept.
- validate clean, preflight 100 (also with --animatic), music romos_helios ("Helios" by Romos, CC BY 4.0), logged and real ending.
- Animatic: video/animatic.mp4 passed the sound and motion checks. The room moved to render and `approved` exits 0.
- Final: out/velocity/2026-12-23-velocity-1/video/film.mp4 (sha e3983b1c...), square video/film_square.mp4, voice stem film.mp4.voice.flac,
  contact sheet film.mp4.sheet.jpg. Sound and motion both pass, voice 23.0 dB over the music.
- `director_room.py cut` (no --score, with --square): no hard fails, transcript match 0.927. The only fix left is JUDGE (cut_round 1).
- Pinterest: pin_art.png (wordless, frame 500, cropped above the lettering), pin.jpg. Title "AI art can't enter the governor's 2027 holiday card", number 31.

## For the judge
- Cut: out/velocity/2026-12-23-velocity-1/video/film.mp4. Stills index: out/velocity/2026-12-23-velocity-1/stills/index.json (24 frames from 0 to 938).
- Map declaration: one map prop (s5a, "pick" scene), the Alaska outline drawn by the kit map prop at x 510, y 780, w 460. It has no pins, labels or place chips, so geo_check has no labels to check.

## Next step (status prints)
"fix what the last cut's notes name, render again and run `cut` until it passes": the video-judge scores film.mp4 first.

## Open notes (gate text that differs from the kit sheet)
- deck_reel `build_film` wants each line's take + 0.3 s to end by (film length - 1.0). The last line needs a 1.3 s tail, and the sheet does not say so.
  Refusal: "line 5 needs 6.0s, its scene gives 4.7s". Fix: plan.length_s = voice end + 1.42 (31.30), s5b holds to the end (L1 allows 2.0).
- sound_check now wants the voice 21 to 26 dB over the music (the sheet says 15 to 24), and the 5 sfx count as music. At -18 dB it read 20.6.
  Fix: sfx gain_db -27 (the plan's sound entries).
- Actors in the office set need "y": 1330 (the floor). Without it they float on the window ledge or shelf.
- `video_kit.py voice --film` takes film.json and `--silent` takes the muted mp4 (the sheet's table reads as if --film were the video).
- Never say or show: a first AI rule, the governor's AI promises, any AI definition or detection, an age or grade, a prize, a print count, "students can enter",
  "must fit". Generated-image art is labelled GENERATED IMAGE and the tag says ILLUSTRATION. The postmark "DEC 31" and the envelope are illustration.
  Captions must not claim the winner is chosen, or a date for that choice: the record gives no selection date.

## Gemini takes left
13 for this post (5 spent). Run total per reel_voice.spent: 37 of 60 (other editions spent in parallel). Revoices left: 2.

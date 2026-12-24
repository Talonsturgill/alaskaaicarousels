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

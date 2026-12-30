# Handoff, deck Reel No.148 (2026-12-29), attempt 2, VOICE, PLAN and ANIMATIC, STOPPED before the reviewers

## Status
Room round `room`, attempt 2, review_round 1, revoices 1 of 2. Voice locked, plan submitted (plan_sha
832186d26e7148a2e67077a01ddc07d29ec04660019a373d5144f2da92e260b3), animatic submitted and measured.
`status` next: the first look. naive-viewer, critic-swipe, critic-craft and fact-checker write notes alone,
then the moderator merges and the director answers in `submit debate`.

## Done and locked (files)
- `narration.json`: the fact_check from `room/factcheck_signoff3.json` (by fact-checker, lines_sha256 674f6e92...,
  open_flags []). Lint clean, 91 words.
- Voice: 3 paid takes (lines 1, 3, 4), lines 2, 5, 6 cached. Gemini 14 of 18 for this post, 14 of 60 for the run.
  Takes `room/takes_result_v3.json`. Words `room/words_v3.json` (prompted faster-whisper small on the real takes,
  one token per word, onsets checked against an energy scan). Locked voice_sha 6ff99a64..., length 34.09 s,
  160.9 wpm, last-line pause 0.6. The room wrote `room/voice_timing.json` (method whisper).
- Plan: `film/build_plan3.py` writes `film/scene_plan.json` and `film/kit.json`. Validate PASS (notes T6 x2, R7).
  12 shots, every cut on Covert Affair's beat grid, length 35.767 s (1073 frames).
- After every `video_kit.py prep`, run `python3 out/2026-12-29/film/patch_timing.py out/2026-12-29/film/film.json`.
  It writes the whisper word times into film.json. prep's own spread drifts up to 0.79 s from the audio (l1
  "buyers" 3.26 s against a measured 2.87 s onset), and the picture and captions follow film.json.
- Components in `film/custom/`: V148Cover, V148Dock, V148Lag, V148Invoice, V148Boat (new: s3-a observer, s3-b
  monitoring camera), V148Find, V148Chain, V148Plan, V148Rings, V148Fig (figures rewritten), V148Kit (adds
  `lamp()`). V148Scale, V148Tote, V148Notice, V148Price and V148Abbrev are unused but still installed.
- Animatic `film/animatic3.mp4`, voice stem `film/animatic3.mp4.voice.flac`, frame sheet
  `film/animatic3.mp4.sheet.jpg`. Sound pass: -15.9 LUFS, voice 22.4 dB over the music, peak -2.6 dBTP. Motion
  pass: 10 compositions, dominant 13.9 percent, live motion median 4.8 percent. Preflight 98 pass with the
  animatic (`film/preflight3.json`). The only miss is length_l3, because the voice alone runs 34.09 s. geo_check OK.
- Stills: `film/stills7/` (63 frames from the final build: every shot's start, middle and end, every event, the
  loop cut f1056 and the last frame f1072) plus `film/stills7_sheet.jpg`. `film/stills7_old/` holds a
  superseded pass.

## Line placement (refusal text, for the kit sheet)
prep refused with "line l1 runs 5.77s from 0.15s, past its end_s 5.73": a take runs past the whisper end of its
last word. Then deck_reel refused with "re-time the film so every line fits its scene ... line 2 needs 5.4s, its
scene gives 5.4s": it wants take + 0.30 s before the next line starts. Fix: plan line starts 0.052, 6.124, 11.566,
17.088, 22.73, 29.24. Each is under 0.10 s from the locked words, so validate passes, and every take gets 0.302 s.

## Music
Covert Affair, already logged for this post (`video_kit.py music` was not re-run). It is back-timed from the end
of the file: skip_s 155.835 (beat 131 of the 98.21 + 0.43988 k grid), fade_s 0, real_ending true. The last hit
lands at 29.5 s on the turn into line 6. The final chord rings under the payoff and dies at 35.75 s, the last
frame. Measured in the mix: 55 dB under the hold, 27 dB at 35.75. Note that deck_reel's sidecar still prints
`"real_ending": false`, its own flag. bed_offset_seconds 155.835 confirms the plan's skip is used.

## Judge items and fixes
- T5: every label is 48 px or more and the key dates (JANUARY 15TH / 2028, FEBRUARY 15TH / 2028) are 90 px, all
  inside x 124 to 896. Labels were shortened (INVOICED TO BUYERS / AND PROCESSORS) or dropped (JANUARY 1ST,
  PRICES START, FEES DUE on the year line, the price cards, ALASKA-WIDE).
- A9 / downbeats_real_ending: see Music.
- links_but_therefore: the caught invoice rides on as the 2027 FEE card, and its gold line runs to the observer
  ("pays") and the camera. On "Yet" the frame-0 search bar drops onto the fee's own notice.
- moving_holds_one_focal: s2-a has the watch check on "bill" and the band on "waits", 0.24 s apart, and the band
  finishes before the bill moves. s5-a has the official in place (E1), still under the stamp. s5-b's tilt ends
  0.6 s before "AI" (camera peak 25.37).
- entrances_fit: every character is E1 with an entrance_why.
- one_signal_per_word: s4-a goes "Yet" (bar drops), "only" (jump, 1 MEANING, IN FOOTNOTES), "AI" (only the
  footnote letters go gold), "Aleutian" (blank fills).
- Fact f6: 1 MEANING on every bar, including frame 0 and the loop. The s4-a verb is "jumps to the footnote". The
  hook_question is 'What does "AI" stand for in the fee notice?'. No count anywhere, and no TABLE 1.
- Fact f7: the gold AI ring is the fifth, rightmost ring in s6-a and s6-b and lands on "five".
- Loop: a hard match cut at f1056 (35.2 s, beat 80) to frame 0 itself, with no dim or crossfade. The last frames
  match frame 0.
- Glow: every glow comes from a drawn lamp on a cord. On paper the lamp's pool darkens the page around it
  (multiply).
- Figures: legs plant and the upper body leans from the hip, with hands, cap brim, hard hat and vest. The seated
  buyer leans forward, elbows on his knees, and lifts his wrist to check his watch.
- Line 3: s3-a shows an observer kneeling at a measuring board on a boat. s3-b shows a camera on the wheelhouse
  boom, which goes live over a deckhand at the sorting table. Nothing hints at AI, and no money line points
  toward AI.
- Map: one label, ALEUTIAN ISLANDS, gnis_id 1397822 and claim C72 in `film/map_chain.json`. No ring or shade.

## Open notes
- deck_reel draws the music credit card from 34.17 s, after the last word. It sits in the caption band below the
  clause, at about 30 px, and stays on through the 17 loop frames. Preflight still passes the loop. I found no
  plan control for it.
- one_fact_per_sentence on line 2 stands (a signed line).
- Whisper still hears "charged" as "charge" in line 1 (heard match 0.75). Captions carry the script's words.
- Before the cut, check T1/T4 on full-size frames of the final render, including the credit card.
- Gemini takes left: 4 for this post, 46 for the run.

## Commands for the next stage
`python3 out/2026-12-29/film/build_plan3.py`, validate, `video_kit.py install --engine out/velocity/engine/video-engine
--custom out/2026-12-29/film/custom`, `video_kit.py prep ... --out out/2026-12-29/film/film.json`,
`python3 out/2026-12-29/film/patch_timing.py out/2026-12-29/film/film.json`, `video_kit.py render ...`, then
`video_kit.py voice --film film.json --silent <silent> --copy out/2026-12-29/copy.json --out <out> --lane deck
--edition 2026-12-29` (add `--no-log` only for animatics; the final also takes `--square-out`).

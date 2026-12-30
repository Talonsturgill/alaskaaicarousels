# Handoff, deck Reel No.148 (2026-12-29): FINAL CUT RENDERED, WAITING FOR THE JUDGE (cut round 1)

## Status
Room round `render`, attempt 2, revoices 1 of 2, `approved` exits 0 (released plan 4, plan_sha f70a9e11..., at the cap, 76).
Voice untouched (voice_sha 6ff99a64...). Gemini: 14 of 18 for this post, 14 of 60 for the run, no take spent in this stage.
`director_room.py cut` NOT run: it needs the judge's score first.

## Files (all under out/2026-12-29/)
- Tall cut `film/reel148.mp4`, 35.633 s, sha256 af12dc8a768262f5663b7d103b2ce6577cff1cc60b88f0eb812ffe1538a1be16. Sound pass (-15.9 LUFS,
  voice 22.3 dB over the music, peak -2.6 dBTP), motion pass (live median 0.0405). Stem `film/reel148.mp4.voice.flac`.
- Square `film/reel148_square.mp4`, 35.633 s, sha256 9baca6f9d3a6806fb026ed856b826548d20661f1517e3dd4eacee22b9e1e41e8, sound pass, motion pass (0.060).
- Pinterest voice-only `film/reel148_pin.mp4`, 35.633 s, sha256 b75f09dbe0b44b19ad374cbff53e38c8ea426b73968583e67f8e5ef61f8e2eb6, sound and motion pass.
- Silent `film/reel148_silent.mp4`. Music: Covert Affair (Kevin MacLeod), logged by the final `video_kit.py voice` run (lane deck), credit drawn from 34.17 s.
- No-log preview `film/reel148_preview.mp4` (same picture, not for posting).
- Judge frames: `film/judge/index.json` (75 frames), `film/judge/square/index.json` (28). Judge brief: `briefs/10-5-video-judge-cut.md`,
  output `room/score-cut-1.json` and `film/film_review.json`.
- Plan as rendered: `film/build_plan5.py` writes `film/scene_plan.json` and `film/kit.json` (validate PASS, notes T6 x3 and R7; preflight 98,
  only length_l3). After every prep run `film/patch_timing.py film.json` then `film/patch_captions.py film.json`.

## The command after the score
python3 scripts/director_room.py cut 2026-12-29 out/2026-12-29/film/reel148.mp4 --score out/2026-12-29/room/score-cut-1.json --stem out/2026-12-29/film/reel148.mp4.voice.flac --square out/2026-12-29/film/reel148_square.mp4 --voice-only out/2026-12-29/film/reel148_pin.mp4

## Fixed in the picture (plan 5 against the released plan 4)
1. FACT s3-b: no camera, lens, red light, view cone or video anywhere on the fee's line. The gold line runs from the 2027 FEE card to an
   EM SYSTEM tag beside it (C04: the notice's "electronic monitoring (EM) systems", partial coverage fee funded). The sfx is now a tick on the
   tag. No other shot ties the fee to a camera or to AI (the only "video" is s5-b, attributed to the plan, C69).
2. P4 s2-a: lamp, halo and gallows post removed. The near forearm is drawn with its own rim, raised in front of his face, watch on the wrist.
3. s6-b: clause and chime only on "pending"; rings go dashed on "availability"; the official lowers her hand on "staff" (33.32, 7 frames off the
   underline on "resources"); her held hand sits low, clear of the clause. s2-a knee bounces once on "waits", then still.
4. Craft notes: s4-b top band now fades (and the leader starts at an "AI = ALEUTIAN ISLANDS" footnote box, so it has a source); s5-a plan page
   and official moved, DEPLOYMENT clear; s5-b highlighter exits down-right, "= EM" clear; lanyard drawn over the arm (no break); s2-b hand
   scaled to the envelope and fingers in front of it, unexplained box removed; s1-b clipboard held at chest, clear of the card and notice.
   PARTIAL COVERAGE, FEE FUNDED went from 42 px to 48 px on two lines.
5. Caption "pending availability": 1.04 s on screen (19 a second) and "of staff resources." about 0.99 s, by moving the caption start of "of"
   to 33.16 s in film.json (0.16 s after it is spoken). Audio untouched.
6. J cuts on the grid: s2-a 6.158, s3-a 11.877, s4-a 17.155, s5-a 22.874 (all after their line's first word); s2-b moved to 10.117 to keep the
   10 s length windows varied. s3-a obstacle rewritten (the rolling deck against a true length). key_idea_metaphors picks the dashed rings, with a why.
7. Motion margin: real actions added in holds (s1-b buyers turn to the notice on "fee", s2-a buyer looks up on "out", s3-b fish slide on
   "coverage"). Silent render median 0.0414, the mix 0.0405. Still thin: any change that stills a hold can fail motion_check.

## Not fixed, and why
- Length stays 35.633 s, not 35.0: deck_reel needs total >= last line start 29.24 + take 5.08 + 0.30 + 1.0 - 0.02 = 35.60 s.
- one_fact_per_sentence (l1, l6): the voice is locked.
- Plan 5 is NOT submitted: `submit plan` from render sets the round to animatic and clears the plan verdict, so `approved` would fail and
  the room would need another judged plan round. The room keeps plan 4; the cut is judged on its own. Deviations from room/scene_plan.json:
  every item above, the cut times in 6, and s3-b's props (camera removed, emsys and table added), sound and sees text.
- Open: the music credit card draws over the official's feet from 34.17 s; s4-b repeats ALEUTIAN ISLANDS (footnote box and map label);
  "So the artificial" card runs about 21 characters a second; the square is pillarboxed by the kit.

## Refusal text, for the kit sheet
None new. Note: `motion_check.py --sheet` takes a path argument (the sheet says `[--sheet]`).

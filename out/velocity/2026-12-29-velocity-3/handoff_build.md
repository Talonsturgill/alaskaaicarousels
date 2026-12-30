# handoff_build: 2026-12-29-velocity-3, BUILD stage STOPPED for the video-judge (cut round 1)

## Done and locked
- narration.json: fact_check.lines_sha256 = a14438806cae7a987f4ebb7a9bea261c6d7e39bcf459201a1e7bc3002e66b754 (the
  re-signed lines, unchanged). pause_before_s set to 0.6 on the last line. Lint clean, 83 words.
  `pronunciations` = {"gain": "gayn"}: this changes only line 4's Gemini prompt (the first take misheard "gain" as "game").
- Voice LOCKED by the room "over budget" at 31.47 s, 159 wpm. A11 was dropped as a soft error, with the room note
  "locked over budget: A11 ... 159 words a minute". voice_sha ebc57e38...a530c3.
  Takes used: 1 at 5.09 s (165 wpm), 2 at 6.44 (168, cached), 3 at 6.19 (165), 4 at 6.24 (173), 5 at 5.86 (164, cached).
  With the gaps, the spoken pace is 159, one under 160. New takes came from pronunciation hints (a new prompt is a new
  take, with the spoken words unchanged). Lines 1 and 3 were each re-voiced twice (5.57 and 5.15 s; 6.42 and 6.98 s).
  Those takes were slower, so the first takes were kept. Line 4 was re-voiced twice (6.24 s kept, 6.27 s).
- Music: cipher2 (Kevin MacLeod "Cipher2"), real ending, all 9 cuts on beats. The room's first pick
  (punch_deck_i_cant_stop) could not land a real ending, so the log was corrected with
  `music_log.py replace --lane velocity --edition 2026-12-29-velocity-3 --track cipher2` (one play logged).
- Plan: scene_plan.json (built by build_plan.py), kit.json, custom/V3*.tsx (engine copy out/velocity/engine-v3).
  validate PASS; preflight 97 (only pace_pause lost); plan and animatic accepted; approved.
  Film length is 32.8 s. deck_reel needs the last line + 0.3 s + 1.0 s of tail, so the plan runs 1.33 s past the last word.
- Render: reel.mp4 (32.8 s), reel_square.mp4, reel_voice_only.mp4 (Pinterest). Sound and motion pass on the reel and
  the voice-only cut. `director_room.py cut` (no score) found no hard fails and a transcript match of 0.988. It waits on JUDGE.
- Captions: captions/<platform>.txt for 10 platforms; velocity.py copy-check OK; caption_gate no blocks; style_lint clean.
- Pin: pin_art.png (wordless), pin.jpg composed.
- Map: an Alaska outline plus the test box and illustrative dots, with no place labelled. geo_check refuses a declaration
  with no labels ("a map that names no place needs no declaration"), so post.json `map` is null.

## Next step
`director_room.py status` prints "fix what the last cut's notes name, render again and run `cut` until it passes".
The video-judge scores reel.mp4 (contact sheet reel.mp4.sheet.jpg) and reviews THE AI TELLS.

## Open notes
- 159 wpm is one under the room bar (pace_pause -3 in preflight). Fixing it takes new words, signed again.
- The deck_reel credit card in the last 1.5 s uses type under 48 px. It is drawn by deck_reel, not one of the film's labels.
- `cut` does not record the square's sha (cut has no square flag). deck_reel wrote reel_square.mp4.reel.json.

## Gemini takes
14 of 18 spent on this post (4 left). Revoices 0 of 2 used.

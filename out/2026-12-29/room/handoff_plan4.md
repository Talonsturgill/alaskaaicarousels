# Handoff, deck Reel No.148 (2026-12-29), attempt 2, plan 4: DEBATE ANSWERED, PLAN and ANIMATIC SUBMITTED

## Status
Room round `room`, attempt 2, revoices 1 of 2. Debate submitted (`room/panel3/debate.json`: 16 accepted, 3 countered).
Plan submitted (plan_sha eab2cbc0653d9cd304906e663fbb5e21e4290a5b0b56c20bd1e36080ab30cd95), animatic measured.
`status` next: the fact-checker's look (panel: fact-checker), then the video-judge scores. Voice untouched
(voice_sha 6ff99a64..., narration lines_sha256 674f6e92...). Gemini: 14 of 18 for this post, 14 of 60 for the run (4 left), no image takes spent.

## Done and locked (files)
- `film/build_plan4.py` writes `film/scene_plan.json` and `film/kit.json`. Validate PASS (notes T6 x3, R7).
  Length 35.633 s (1069 frames), cuts on the Covert Affair grid as in plan 3, skip beat 131 (last hit 29.5 s).
- Narration claims_by_line reconciled with the plan (both `narration.json` and `room/narration.json`):
  l2 C06 C68, l4 C72 C01, l5 C65 C69 C72 C04. Lines unchanged.
- Components changed in `film/custom/`: V148Cover (new frame 0: IN THE FEE NOTICE, AI = ? at 210 px plus a magnifier
  sweep), V148Dock, V148Lag (watch drawn, knee bounce), V148Invoice (dock planks, flutter, 2028 postmark, no
  February), V148Boat (no deckhand, 1.1 overscan, roll, EM and partial coverage labels), V148Find (overhead desk, hand
  and pencil, no findbar), V148Chain (no strip), V148Plan (official at 39 percent, highlighter hand, no NMFS subhead),
  V148Rings (FIVE EM PROJECTS, no agency, s6-b official reacts, payoff on frame 0's dimmed chart, no loop tail),
  V148Fig (`watch` pose), V148Kit (`lamp()` draws a body only with `show`, slow 5 degree light drift elsewhere).
- Animatic `film/animatic4.mp4` (sha256 5248035c...), stem `film/animatic4.mp4.voice.flac`, sheet `film/animatic4.mp4.sheet.jpg`.
  Sound pass (-15.9 LUFS, voice 22.3 dB over the music). Motion pass, live median 4.04 percent (thin margin).
  Preflight 98 pass with the animatic (`film/preflight4.json`). The only miss is length_l3.
- Stills: `film/stills8/` (60 full-size frames, index `film/stills8/index.json`) and `film/stills8_sheet.jpg`.
- Run `python3 out/2026-12-29/film/patch_timing.py out/2026-12-29/film/film.json` after every prep, as before.

## Refusal text, for the kit sheet
deck_reel at 35.0 s: "re-time the film so every line fits its scene ... line 6 needs 5.4s, its scene gives 4.8s". The last
line's scene ends at total minus 1.0 s, so total >= line 6 start (29.24, which validate fixes within 0.10 s of its first word) +
take 5.08 + 0.30 + 1.0 = 35.62. The brief's 35.0 s ceiling can't be met with this voice. Plan 4 runs 35.633 s.
film_preflight FACT: a digit 5 on screen ("5 EM PROJECTS") failed even though "five" is spoken. Spelled out as FIVE.
motion_check: the median fell to 3.6 percent once the lamps stopped swinging. Real motion in the holds fixed it: the
reading pencil, the invoice flutter, the knee bounce, the deck roll, the turning dashes and the chart rake under the payoff.

## Open notes and what stays weak
- The motion median is 4.04 percent, just over 4. Any change that stills a shot can fail motion_check.
- deck_reel still draws the music credit from 34.17 s over the payoff hold, in the caption band.
- The music's last hit is at 29.5 s, not on "pending" (a counter in the debate).
- s2-b is still a forearm out of frame (now over dock planks, not the sea). s5-a: the official's hand overlaps the
  plan page's right edge while she sets it down (f0732). s4-b's leader starts at the top of frame with no source.
- New on-screen strings for the fact checker to clear: IN THE FEE NOTICE, AI = ?; OBSERVER FEE 2027; ELECTRONIC
  MONITORING (EM); PARTIAL COVERAGE, FEE PAID; EM PROJECTS, 2027; FIVE EM PROJECTS IN THE 2027 PLAN; 2028 postmark.
- Before the cut, check T1/T4 on full-size frames of the final render (the magnifier handle and caption band, credit card).

## Commands for the next stage
`python3 out/2026-12-29/film/build_plan4.py`, validate, `video_kit.py install --engine out/velocity/engine/video-engine
--custom out/2026-12-29/film/custom`, prep, patch_timing.py, `video_kit.py render ... --concurrency 4` (4 cores; 6 is refused),
then `video_kit.py voice --film film.json --silent <silent> --copy out/2026-12-29/copy.json --out <out> --lane deck
--edition 2026-12-29` (`--no-log` only for animatics; the final also takes `--square-out`).

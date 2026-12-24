# Brief: producer, FINAL RENDER of the released plan, deck Reel 2026-12-22 (No.142)

Agent type: velocity-producer, working the DECK lane (`--lane deck` everywhere, never `--lane velocity`).
Repo: /home/user/alaskaaicarousels. Work only under `out/2026-12-22/room/film/` (outputs under
`out/2026-12-22/room/film/final/`) and `out/2026-12-22/room/handoff.md`. You do NOT run `director_room.py
cut` (it needs the judge's score of your exact file first, see the end), publish, commit or push, and you
never touch a model setting or a cron-owned ledger.

## Where the room stands (read this)
`director_room.py submit 2026-12-22 score` answered: plan released at the cap (`released_at_cap: true`,
"review reached ten percent of the run's spend"), total 65 of bar 85, hard fails A9 and P4, review round
1 of round_cap 1. Round is now `render`; `python3 scripts/director_room.py approved 2026-12-22` exits 0.
The rule (prompts/rules/video.md): at the cap the best cut ships, never held. So you render it now, and
you fix the two hard fails in the build, because a hard fail still costs the cut its score and the cut is
the last review round: the first `cut` call ends the loop.

- DO NOT TOUCH `out/2026-12-22/room/scene_plan.json`, and never run `director_room.py submit plan` or
  `submit animatic` or `revoice`. A plan submit in round render sends the film back to `animatic` and
  voids the release (`approved` checks the plan_sha 68c4c20a...). So P4 is fixed by REMOVING the unnamed
  things from the picture, never by naming them in the plan.
- Voice locked (voice_sha 92a2a5c1...), every line cached. Gemini: 16 of 18 paid takes spent. Spend ZERO
  paid takes. If anything exits 5 or tries to voice a line fresh, stop and write it in handoff.md.

## Read (only what the fix needs)
- The judge's score: `out/2026-12-22/room/review/r1/score_plan.json` (hard_fails A9 and P4 with pixels;
  items one_signal_per_word and sound_off_ease).
- `out/2026-12-22/room/scene_plan.json`: every shot's `props_and_labels` and `what_the_viewer_sees`
  (for the P4 audit), s1a, s1b, s2a, s3a to s3c, s5b.
- `out/2026-12-22/room/handoff.md` (the r1 and r1b builds, word-time notes) and
  `knowledge/PRODUCER_KIT.md` sections 5 and 6 for tool calls. Never open the tools' source.
- Start from the r1b build: `film/custom/D142Film.tsx`, `film/kit.json`. Back up first as
  `film/D142Film_r1b.tsx.bak` and `film/kit_r1b.json.bak`.

## Fix 1 (hard, A9): the music ends on the track's own ending
Track stays `bathed_in_the_light` (Kevin MacLeod, CC BY 4.0). Never pass `--track`; the pick goes through
`scripts/music_log.py` inside `deck_reel.py` (log ON, no `--no-log`; it should say "kept", same post, same
track). The track is 166.06 s long, its ending (last moment within 30 dB of its median) is at 164.7 s,
and `deck_reel.ending_offset(bed, 31.39)` returns skip 133.01 s: the track's real ending lands on the last
frame. The old cut (skip 5.06, fade 3.0) faded a sustained section, which A9 forbids.
- Mix with `--music-skip 133.01 --music-fade 0.12` (fade at most 0.2 is what deck_reel records as a real
  ending). Measured: at 133.01 the film's downbeats fall at 2.55, 5.55 ... 29.55 s instead of 1.5, 4.5 ...
  28.5 (12 of 15 cuts were on a beat). A9 is hard and the downbeat item is soft, so the real ending wins.
  You may instead use 131.06 (downbeats exactly as the plan, track ends 2.25 s after the last frame) ONLY
  if you listen to/measure the track from 162.45 to 164.7 s and it is the tail of a final note that a
  0.12 s fade closes cleanly; if in doubt, 133.01. Write the choice and why in handoff.md.
- The plan's `music` block keeps saying 5.06; do not edit it (see above). Because `video_kit.py voice`
  reads skip and fade from film.json's plan copy, call `deck_reel.py` directly instead (Build step 5).
- MacLeod credit: the credit drawn in the film from 29.35 s stays exactly as it is (same track). Confirm
  it in a still of frame 941 and that `final/film.mp4.reel.json` names the track and its credit.

## Fix 2 (hard, P4): nothing on screen that its shot doesn't name
- s1a (frames 0 to 44): remove the snow drift and its long blue shadow at x 470 to 790, y 1180 to 1380 of
  f0000 and f0015. Keep the road, palette, drone, seal and camera exactly as they are, so the loop to
  frame 0 still reads (s5b keeps the drift, because s5b's plan names it; write in handoff.md that frame 0
  and frame 941 now differ by that drift only).
- s2a (frames from 6.75 s to 8.25 s, f0240): remove the parked white pickup at x 610 to 925, y 610 to 780.
  s2a names only the controller. Fill with the same background the shot already draws.
- Then audit EVERY shot: for each shot, list what you draw against its `props_and_labels` and
  `what_the_viewer_sees`. Anything drawn and unnamed (a vehicle, building, mound, sign, extra figure) is
  removed the same way. Write the audit in handoff.md, one line per shot.

## Cheap picture-only items (do them only if they cost no take and no plan field)
- sound_off_ease: on the week strip in s3a to s3c, put a day mark under each of the seven segments
  (M T W T F S S, ink, legible at 1080 wide, at least 40 px) and the word WEEKLY on the strip beside the
  NMFS mark once "kept" is said (C16: the Commission asked every three days, NMFS kept weekly). Same Label
  component and clamps (x 120 to 900, y 240 to 1248), no overlap with any caption or plate. No dashes,
  straight quotes, never "gap", "matters" or "pattern".
- one_signal_per_word: on "sixty" (word start about 1.45 to 1.53 s) three signals stack (60 M plate, the
  whoosh, the drone crossing the band floor). Stagger them at least 0.3 s apart: keep the 60 M plate on
  "sixty", move the drone's floor crossing to land at least 0.3 s later (before the 120 M plate), and move
  the whoosh onto the drone's crossing or drop it. The whoosh lives in the sfx list (Build step 5), not in
  the plan. Change nothing else in s1b.

Change nothing else: no other shot, label, colour, timing, camera move, sfx or kit event.

## Build
1. Edit `film/custom/D142Film.tsx` (and `kit.json` only if a fix needs it), then
   `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-22/room/film/custom`.
2. `python3 scripts/video_kit.py prep --plan out/2026-12-22/room/scene_plan.json --kit out/2026-12-22/room/film/kit.json --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/final/film.json`
   (from cache; zero takes).
3. Stills to check every fix: frames 0, 15, 30, 45, 50, 55, 60, 240, 450, 495, 520, 941 with
   `video_kit.py still ... --out out/2026-12-22/room/film/final/stills_check`. Look at each. Re-still until
   the drift is gone from 0 and 15, the pickup from 240, the day marks and WEEKLY read, and the three
   "sixty" signals are apart.
4. `python3 scripts/video_kit.py render --engine out/velocity/engine/video-engine --film out/2026-12-22/room/film/final/film.json --out out/2026-12-22/room/film/final/silent.mp4`
5. Write `out/2026-12-22/room/film/final/sfx.json`: the r1b list
   (`out/2026-12-22/room/film/r1b/animatic.mp4.sfx.json`) with only the whoosh moved or removed. Then
   `python3 scripts/deck_reel.py --film out/2026-12-22/room/film/final/silent.mp4 --starts 0.150,6.790,11.830,20.010,24.180 --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/final/film.mp4 --lane deck --edition 2026-12-22 --sfx out/2026-12-22/room/film/final/sfx.json --music-skip 133.01 --music-fade 0.12 --square-out out/2026-12-22/room/film/final/film_square.mp4`
   (use the `starts` that `final/film.json` prints if they differ). It runs sound and motion on the render
   and exits non-zero on a fail: a fail re-renders, never posts.
6. `python3 scripts/sound_check.py out/2026-12-22/room/film/final/film.mp4 --voice out/2026-12-22/room/film/final/film.mp4.voice.flac`
   and `python3 scripts/motion_check.py out/2026-12-22/room/film/final/film.mp4 --kind film --sheet out/2026-12-22/room/film/final/film.sheet.jpg`;
   the same two on `final/film_square.mp4` (motion with `--kind film`, its own sheet
   `final/film_square.sheet.jpg`). All must pass; both verdicts must sit in each file's `.checks.json`
   with its SHA-256. Check the last 2 s by ear or by level: the track's own ending, not a fade.
7. For the judge: full-size frames every 0.5 s (0, 15, 30, ... 930, 941) with
   `video_kit.py still ... --out out/2026-12-22/room/film/final/stills`, then
   `video_kit.py index --dir out/2026-12-22/room/film/final/stills --film out/2026-12-22/room/film/final/film.json`.
   Write `sha256sum` of `final/film.mp4` and `final/film_square.mp4` into handoff.md.

Do NOT run `director_room.py cut`: the room refuses a cut score whose `video_sha256` is not this file, and
a cut with no score still spends the last review round and releases the film unscored. The video-judge
scores `final/film.mp4`, then the runner runs `cut` once with that score and `--square`.

## Hard calls on screen (unchanged)
C05 "60 M" / "120 M" with no reference surface. C16 Commission asked every three days, NMFS kept weekly.
No box, tag or overlay on a seal. Never 65 or 69. "lair" on screen. The drone is never "required".
House: no dashes, no emojis, straight quotes, "can't", no "gap", "matters" or "pattern".

Report at most ten lines: `final/film.mp4` and `final/film_square.mp4` with their SHA-256, the skip chosen
and why, sound and motion results for both, the P4 audit result (what was removed, shot by shot), what
changed for sound_off_ease and one_signal_per_word (or why skipped), the stills index path, the sheet
path, music_log result, Gemini takes spent (must still be 16), and that handoff.md has a "final render"
section.

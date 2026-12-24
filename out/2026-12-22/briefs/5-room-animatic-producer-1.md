# Brief: producer, BUILD stage to the ANIMATIC only, deck Reel 2026-12-22 (No.142)

Agent type: velocity-producer, working the DECK lane (`--lane deck` everywhere, never `--lane velocity`).
Repo: /home/user/alaskaaicarousels. Your stage: from the submitted plan to a measured animatic
(`director_room.py submit 2026-12-22 animatic ...` accepted, room moves to `room`). Then write
`out/2026-12-22/room/handoff.md` and end. You do NOT render the final film, run `cut`, or make the pin:
the deck Reel has a full room panel on this animatic before the judge scores the plan.

## State (locked, do not change)
- `python3 scripts/director_room.py status 2026-12-22` says round `animatic`, review_round 0, cap 3.
- Voice LOCKED: `out/2026-12-22/room/voice_timing.json` (voice_sha 661ee62a..., 28.0 s, 5 lines),
  `out/2026-12-22/room/narration.json`. Never change the lines.
- Plan SUBMITTED: `out/2026-12-22/room/scene_plan.json` (plan_sha 24f5c539..., 14 shots, 28.9 s).
  `scene_plan.py validate` PASS (0 hard, 0 notes); `film_preflight.py` 92/92 pass (the two lost items,
  links_but_therefore and pace_pause, sit in the locked voice). Music already picked and LOGGED:
  track `bathed_in_the_light`, 80 bpm, beats and downbeats in `plan.music`.
- Gemini: 15 of 18 paid takes spent for this post. Every line is cached in `.tmp/reel-voice`, so prep and
  voice cost nothing. Spend ZERO paid takes. If anything exits 5 (GEMINI BUDGET SPENT) or tries to voice
  a line fresh, stop and say so in handoff.md.

## Read (only what the build needs)
- `knowledge/PRODUCER_KIT.md` sections 1 (video_kit.py, film_preflight.py), 2 (`submit animatic`), 5
  and 6 (the kit, custom shots, maps). Never open the tools' source (a hook refuses it).
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture", and THE AI TELLS in `prompts/velocity_routine.md`.
- `out/2026-12-22/room/scene_plan.json` (every shot's sees, action, characters, labels, camera, sound).
- `out/2026-12-22/storyboard.md` for the deck's world only (READ ONLY): light high-key daylight ground,
  snow and shadow blue, gold ONLY on the 50 m and 150 m rings and the marker stake top. The film shares
  that world; it is never the slides swiped on a timer.
- `out/2026-12-22/claims.json` (facts only from here).

## Build
1. Engine is cloned READ ONLY and `npm ci` is done: `out/velocity/engine/video-engine`. Never write into
   that clone except through `video_kit.py install`. Chromium is in /opt/pw-browsers.
2. Work folder `out/2026-12-22/room/film/`. Write `kit.json` there binding every plan `scene`
   (road-air, altitude-side, cab, week-strip, drift, ring-plan) to kit sets, cast and props, or to custom
   components in `out/2026-12-22/room/film/custom/` named `D142<Name>.tsx`. Install with
   `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-22/room/film/custom`.
3. `python3 scripts/video_kit.py prep --plan out/2026-12-22/room/scene_plan.json --kit out/2026-12-22/room/film/kit.json --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/film.json`
   (`room/copy.json` is a snapshot of the deck copy placed beside `room/narration.json` for this; never
   touch `out/2026-12-22/copy.json`, `storyboard.md`, `slides/` or `assets/js/`, other work is live there).
4. Stills of every shot's action peak: `video_kit.py still --engine ... --film .../film.json --frames ... --out out/2026-12-22/room/film/stills_check`.
   Look at each against the craft list and THE AI TELLS, fix, re-still. Maps only through the gazetteer
   (`BEAUFORT SEA` label, `scripts/geo_check.py`). Type at least 28 px on the 1080 x 1920 frame.
5. Render silent: `video_kit.py render --engine ... --film .../film.json --out out/2026-12-22/room/film/silent.mp4`.
6. Voice and mix: `python3 scripts/video_kit.py voice --film out/2026-12-22/room/film/film.json --silent out/2026-12-22/room/film/silent.mp4 --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/animatic.mp4 --lane deck --edition 2026-12-22`.
   Leave `--no-log` OFF here on purpose: with `--no-log` deck_reel skips the log and picks a different
   track than the one the plan's beat grid was cut to; without it the log returns this post's own track
   (`record` answers "kept", no new play). Write this note in handoff.md for the retro (the kit sheet says
   `--no-log` for animatics).
7. `python3 scripts/film_preflight.py --plan out/2026-12-22/room/scene_plan.json --timing out/2026-12-22/room/voice_timing.json --narration out/2026-12-22/room/narration.json --claims out/2026-12-22/claims.json --animatic out/2026-12-22/room/film/animatic.mp4`
   (fix M5 or loop issues in the picture), then
   `python3 scripts/director_room.py submit 2026-12-22 animatic out/2026-12-22/room/film/animatic.mp4 --stem out/2026-12-22/room/film/animatic.mp4.voice.flac`
   (use the stem path deck_reel actually wrote, suffix `.voice.flac`). A refusal is a fix list.
8. For the panel: `python3 scripts/motion_check.py out/2026-12-22/room/film/animatic.mp4 --kind film --sheet --no-record`
   (contact sheet `animatic.sheet.jpg`), and full-size frames every 0.5 s (frames 0,15,30,... to the last)
   with `video_kit.py still ... --out out/2026-12-22/room/film/stills` so that
   `out/2026-12-22/room/film/stills/index.json` exists. The panel briefs name exactly these two paths.

If a kit gate refuses the plan itself, change only what the gate names in `room/scene_plan.json`, keep
`scene_plan.py validate` clean and the preflight at 92, `submit 2026-12-22 plan` again, then the animatic.
Never alter spoken words, never add a fact not in claims.json.

## Hard calls on screen
- C05: altitude "60 M" / "120 M" with no reference surface; never "above the ice" or "above the seals".
- C16: the Commission asked for every three days, NMFS kept weekly; nothing says "impracticable".
- A trained operator flies, a dedicated observer watches. Never AI or software finding a seal, no box,
  tag or overlay on a seal. Never 69. Any on-screen word for the den is "lair". No drone shadow device.
- House: no dashes, no emojis, straight quotes, "can't", no "gap", "matters" or "pattern".

Never publish, commit, push, or touch any model setting or cron-owned ledger. Report at most ten lines:
the animatic path, the submit result, preflight estimate, the stills index path, the sheet path, Gemini
takes spent (must still be 15), and the handoff path.

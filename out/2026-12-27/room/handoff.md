# Handoff, 2026-12-27 deck Reel, BUILD stage stopped at `submit animatic` (velocity-producer, build)

## Done and locked
- Signed fix from room/signoff_script_2.json applied to out/2026-12-27/narration.json: line 0 is now
  "One hundred sixty five days in review, Alaska's clause from the draft drone rule is in limbo.", hook_options[0]
  matches, pause_before_s[5] = 0.6, fact_check.lines_sha256 = 5a374035f3a71908a908b220a22488d2dfb4c01982c29fe1ea41d86672ad6d59
  (scene_plan.sha_of). `reel_voice.py --lint --film` clean, 93 words.
- Re-voiced line 1 only (1 paid take; lines 2 to 6 cached). Whisper heard "draft drone rule is in limbo": RULE, not role.
  Take .tmp/reel-voice/d0c5df70ef05697bf298.wav, 5.30 s. reel/takes_result.json updated.
- VOICE LOCKED (`submit voice` accepted): length_s 34.10, 93 words, 164.4 wpm. voice_sha 6a58b318...7c782.
  room/voice_timing.json is the syllable estimate (no --words), so word times there run up to 0.6 s off the real
  take; the renderer animates to film.json's real word times, so every action lands on the heard word.
- PLAN: out/2026-12-27/reel/scene_plan.json, 6 beats (BUT, BUT, THEREFORE, THEREFORE, BUT, END), 13 shots, 8 compositions
  (ruler timeline, Alaska map under the lifted sheet with the gold dashed clause, OIRA review record with stamp,
  Federal Register page with blank box, reading lens, 2025 draft with the C10 sentence highlighted verbatim, air-route
  map from Anchorage, cross-section where the Alaska part of the sheet hinges, grant notice with eligibility checks,
  payoff = the dated ruler with the blank Federal Register box beside the grant clock at February 19th, 2027, held 3.6 s,
  loops to frame 0's ruler). `scene_plan.py validate` PASS (2 notes, R1). `film_preflight` 98 with the animatic
  (only miss: length_l3, see open notes). Plan submitted (plan_sha e6ee15f2...e2334).
- Custom shot: out/2026-12-27/reel/custom/V0Rule.tsx (one component draws every shot; kit.json scene "film" carries one
  chip cue event per shot; captions off). Installed into the engine; fonts Instrument Serif + Archivo copied into
  engine public/fonts (loaded by @font-face, no delayRender: delayRender timed out in the render).
  Rebuild: `python3 out/2026-12-27/reel/build_plan.py out/2026-12-27/reel/snapped.json` rewrites scene_plan.json and kit.json
  (keeps plan.music), then validate, `video_kit.py prep`, render.
- Track: lyvo_vice ("Vice" by Lyvo, CC BY 3.0), 127.7 bpm, real ending, picked and logged by `video_kit.py music`.
- ANIMATIC: out/2026-12-27/reel/animatic.mp4 (35.4 s, voice stem animatic.mp4.voice.flac, `--no-log`), sound_check pass
  (voice 21.2 dB over music; sfx at gain_db -26), motion_check pass (live motion median 5.4%, opening 7.9%).
  `submit animatic` ACCEPTED, room is at round `room`.
- Map declaration for geo_check: out/2026-12-27/reel/map.json (`geo_check.py check` OK; Anchorage, Bethel, Nome,
  Kotzebue, Fairbanks, Dillingham, Kodiak, all from the gazetteer via akProject, map at x 90, y 470, w 900).
- Stills for reviewers: out/2026-12-27/reel/stills/index.json (14 frames, one per shot plus frame 0 and the payoff),
  contact sheet out/2026-12-27/reel/animatic.mp4.sheet.jpg.

## Next (`director_room.py status 2026-12-27`)
Round `room`: first look. naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone
(`submit notes ROLE`), room-moderator merges, the director answers (`submit debate`), then the video-judge scores
(`submit score`). Nothing renders before `director_room.py approved` exits 0. Then the final render, `video_kit.py voice
... --edition 2026-12-27 --square-out ...` (no --no-log, no --lane velocity) and `director_room.py cut` without --score.

## Open notes
- Length: deck_reel's mixer needs the film to run 0.3 s breath plus a 1.0 s tail past the last line
  ("line 6 needs 7.3s, its scene gives 6.0s" at 34.1 s), so the film is 35.4 s while the locked voice is 34.10 s
  (under the 35.0 cap). film_preflight drops length_l3 (2 points) for it. If a gate refuses 35.4 s, that refusal text
  belongs here: the kit sheet says nothing about this tail.
- Line 1 "Alaska's clause ... draft drone rule" is the 2025 proposal's Alaska section (C09, C10); on screen "2025 DRAFT,
  SECTION 1205" and "Kept or cut, not known". Nothing describes what OIRA changed: the record shows CONSISTENT WITH
  CHANGE with "NO CHANGE DESCRIBED" (C02).
- Line 4 take is heard as "interest state" for intrastate (unchanged from the first voicing).
- Grants: on screen "Governments only", "Tribal governments eligible", "Federal share up to 50 percent / UNLESS WAIVED"
  (C20, C22) and "THE NOTICE NEVER NAMES ALASKA". The 75 percent request (C21) is not shown. A caption writer must not
  claim the grants name Alaska, that the rule is final law or in effect, or any jobs, money or power stake.
- Air routes on the map are labelled "ILLUSTRATIVE ROUTES, NOT FLIGHT DATA". The cross-section is schematic
  ("LIFT NOT TO SCALE"). Snow drifts over every frame for atmosphere.
- FAA read as F A A. Never touched out/2026-12-27/slides/.

## Gemini takes
7 of 18 spent for this post (7 of 60 for the run); 11 left.

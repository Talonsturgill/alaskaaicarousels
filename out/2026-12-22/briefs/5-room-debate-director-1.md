# Brief: director, room debate (first look answers), deck Reel 2026-12-22 (No.142)

Start this agent AFTER the room-moderator returns and the session has saved its JSON to
/home/user/alaskaaicarousels/out/2026-12-22/room/review/moderator_merge.json.

You are the director for tonight's deck Reel (lane `deck`, round cap three, review_round 0 of 3).
The room is at round `room`, debate_round 0. The full panel's notes are submitted (42 notes: naive-viewer
9, critic-swipe 11, critic-craft 19, fact-checker 3 FACT). Your job is step 4 of your agent file: answer
every merged item and hand back the revised plan.

Read (absolute paths):
- The moderator's merge: /home/user/alaskaaicarousels/out/2026-12-22/room/review/moderator_merge.json.
- The notes themselves: /home/user/alaskaaicarousels/out/2026-12-22/room/notes/round-0/{naive-viewer,critic-swipe,critic-craft,fact-checker}.json
  (critic-craft c19 is tagged HOUSE; its original tag is in `rubric_as_written`).
- THE PLAN TO REVISE: /home/user/alaskaaicarousels/out/2026-12-22/room/film/scene_plan_29p3.json
  (29.3 s). The animatic was built from this file, not from the room's
  /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json (plan_sha 24f5c539, 28.9 s). 29p3 is the
  room plan plus three producer fixes that must survive your revision: s5b `duration_s` 3.8 (was 3.4)
  with `length_s` 29.3 (deck_reel refused 28.9 s: "line 5 needs 5.6s, its scene gives 5.2s"),
  `gain_db: -26` on the four sfx (s1b, s4a, s4b, s5b; voice over music 22.3 dB), and the lighter, narrower
  s1a road and sky (loop diff about 22). Base your revised plan on 29p3, never on the 28.9 s file.
- The producer's open notes: /home/user/alaskaaicarousels/out/2026-12-22/room/handoff.md ("Open notes"
  1 to 7, incl. the caption seam on the last frames, which is the kit's caption layer).
- /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json, narration.json, brief.json (signed
  claims), beats.json; frames /home/user/alaskaaicarousels/out/2026-12-22/room/film/stills/index.json;
  `knowledge/VIDEO_PLAYBOOK.md` sections 4, 5 and 8.

Answer rules (`director_room.py submit debate` enforces them):
- Every merged item gets `response` `accept` (with `change`), `counter` (with `change`) or `reject` (with
  `reason`). Keep the moderator's `note_ids` and `dropped` exactly; every one of the 42 notes must stay
  answered or dropped. Keep `"moderator": "room-moderator"`, set `"director": "director"`, and write your
  own `decision_log` entries (what you killed, changed and kept) after the moderator's.
- A FACT flag is fixed, never rejected: fact-checker f1 (line 1 "meters over Hilcorp's ice roads" names a
  surface; say the band as altitude and match the caption chunk), f2 (the s1c locator pin reads as the
  roads' location; area label inside the gazetteer extent, or pin only a place claims and gazetteer both
  support, `scripts/geo_check.py`), f3 (the weekly pass drawn with a drone icon implies the drone is
  required; neutral sweep or "vehicle or drone").
- f1 changes SPOKEN WORDS (line 1). Say so explicitly: name the line(s) whose words change and the new
  line text, so the session can run `director_room.py revoice 2026-12-22 --to voice --lines <n> --why ...`
  (3 Gemini takes left of 18; one changed line costs about one take). If you counter f1 with a fix that
  keeps the locked words, the fix must still remove every surface reference from voice, caption and
  screen. Line 5's "lair" stays.
- Hard calls from the plan brief still hold: frame 0 moving, no drone shadow, gold only on the 50 m and
  150 m rings and the stake top (c19 names the grader cab dot and the amber ILLUSTRATION tag), C05
  altitude only, C16 (Commission asked every three days, NMFS kept weekly, no "impracticable" on screen),
  operator flies and observer watches, never AI detecting seals, 65 not 69, maps only from the gazetteer.

Validate your revised plan with
`python3 scripts/scene_plan.py validate <plan> --voice /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json`
and `python3 scripts/film_preflight.py --plan <plan> --timing /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json --narration /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json`
(a /tmp or scratch path is fine); fix every hard fail. If line 1 is revoiced, the timing changes and the
session revalidates after the new voice lock.

You can't write repo files. Return, in one final message: (1) the debate JSON (moderator merge with your
answers), (2) the revised scene_plan JSON (built on scene_plan_29p3.json), (3) one line each for
validate and preflight, (4) one line: REVOICE lines <n> "<new text>" or REVOICE none. The session saves
them to /home/user/alaskaaicarousels/out/2026-12-22/room/review/debate.json and
/home/user/alaskaaicarousels/out/2026-12-22/room/film/scene_plan_r1.json, runs `submit debate`, then (if
needed) `revoice`, and `submit plan` with the revised plan BEFORE any final render, then a new animatic
of that plan (`submit animatic`), then the video-judge.

House rules: no dashes, no colons or semicolons in reader-facing text, no emojis, straight quotes,
"can't", no banned words from `config/brand.yaml`, ordinal dates without the year. Don't voice, render,
post or touch git. Never score your own plan for the room; the video-judge does.

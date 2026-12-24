# Brief: room-moderator, director's room first look, deck Reel 2026-12-22 (No.142)

The four panel notes are SUBMITTED (round `room`, debate_round 0) and hold 42 notes: naive-viewer 9,
critic-swipe 11, critic-craft 19, fact-checker 3 (all three FACT). You are neutral and have no
creative vote.

Read (absolute paths):
- `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 4.
- The submitted notes (the room's own copies, the ones `submit debate` checks against):
  /home/user/alaskaaicarousels/out/2026-12-22/room/notes/round-0/naive-viewer.json,
  /home/user/alaskaaicarousels/out/2026-12-22/room/notes/round-0/critic-swipe.json,
  /home/user/alaskaaicarousels/out/2026-12-22/room/notes/round-0/critic-craft.json,
  /home/user/alaskaaicarousels/out/2026-12-22/room/notes/round-0/fact-checker.json.
  critic-craft note c19 was written with rubric "house craft (gold)"; the room only reads ids, so it
  was submitted as `HOUSE` (the original tag is kept in `rubric_as_written`). Treat it as HOUSE.
- For context on where each note points: the animatic was built from
  /home/user/alaskaaicarousels/out/2026-12-22/room/film/scene_plan_29p3.json (29.3 s; the room still
  holds /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json at 28.9 s, which differs only in
  s5b duration, length_s and sfx gain), the producer's notes in
  /home/user/alaskaaicarousels/out/2026-12-22/room/handoff.md ("Open notes"), and the frames in
  /home/user/alaskaaicarousels/out/2026-12-22/room/film/stills/index.json.

Do steps 1 to 3 and 5 of your agent file: merge notes that say the same thing (keep every `role:id`,
written exactly as `naive-viewer:n1`, `critic-swipe:<id>`, `critic-craft:c19`, `fact-checker:f1`), drop
only duplicates or notes citing no evidence (each drop as `{"note_id": "role:id", "why": "..."}` in
`dropped`), never drop, merge away or soften a FACT note (fact-checker f1, f2, f3 each stay a merged item;
other notes may join them). Every one of the 42 notes must appear in exactly one merged item or one drop,
or `submit debate` refuses ("unanswered notes"). Step 4 (collecting answers) is the director's next
stage: leave `response`, `change` and `reason` as empty strings in each merged item. Set
`"moderator": "room-moderator"`, `"director": "director"`, and a `decision_log` list of what you merged
or dropped and why.

You can't write files: return the debate JSON (the shape in your agent file: `moderator`, `director`,
`merged` [each with `note_ids`, a one-line `summary`, `response`, `change`, `reason`], `dropped`,
`decision_log`) as your final message, nothing else. The session saves it to
/home/user/alaskaaicarousels/out/2026-12-22/room/review/moderator_merge.json for the director.

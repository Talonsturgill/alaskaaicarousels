# Deck Reel, first look. Every reviewer reads alone and writes one file.
Edition 2026-12-29, lane deck, round room, debate look 1. Follow your agent file for what you may read and judge.
Files (all under /home/user/alaskaaicarousels/out/2026-12-29/):
- film/animatic.mp4.sheet.jpg and the frames in film/stills/ (index: film/stills/index.json; judge type sizes on full frames)
- narration.json (the locked words), room/voice_timing.json
- room/scene_plan.json, room/brief.json (naive-viewer does NOT read these two)
- claims.json (fact-checker only: check every on-screen string, map label and spoken word in the plan against signed claims and the killed list)
Known limits: the voice is locked and signed, so a note asking to change spoken words needs a strong reason. Whisper hears "fee notice" in line 4 as "phenotes".
Note rules and schema, from knowledge/PRODUCER_KIT.md:

Writes animatic.json, moves to room.

### notes (reviewers write them, for reference)

Each note has `premortem`, `agent`, rubric ids, `where` and `evidence`. The fact-checker writes FACT notes only. On the first look, if every reviewer returns zero notes, the critics rerun with `strict: true` (suspicious agreement).

### submit debate (you write it as director)

```json
{"moderator": "...", "director": "...",
 "merged": [{"note_ids": ["critic-craft:n1"], "response": "accept", "change": "..."},
            {"note_ids": ["naive-viewer:n2"], "response": "reject", "reason": "..."},
            {"note_ids": ["critic-swipe:n3"], "response": "counter", "change": "..."}],
 "dropped": [{"note_id": "role:id", "why": "..."}],
 "decision_log": "..."}
```

- moderator and director must differ. A later look with no notes needs only `director`.
- Every note is answered in `merged` or `dropped`. `reject` needs `reason`, `accept` and `counter` need `change`.
- FACT notes cannot be rejected or dropped. `decision_log` is required.
- When the debate says the plan changes (`needs_replan`), submit the changed plan, then its animatic, before the score.
- An accepted or countered note always needs a changed plan before `submit score` (2026-12-27): the room refuses the score with "the director accepted notes; resubmit the changed plan (submit plan) before the judge scores", an unchanged plan resubmitted does not clear it (same `plan_sha`), and `submit animatic` on an unchanged plan says the animatic is already measured. Write the accepted change into scene_plan.json (a shot, a plan note, the music credit text) so its sha moves, then `submit plan` and `submit animatic`.
Write your notes JSON to /home/user/alaskaaicarousels/out/2026-12-29/room/panel1/<your role>.json. Final message: at most three lines.

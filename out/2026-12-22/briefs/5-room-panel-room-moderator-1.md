# Brief: room-moderator, director's room first look, deck Reel 2026-12-22 (No.142)

Start this agent ONLY if the four panel notes, once submitted, hold at least one note
(`director_room.py` needs no moderator when nothing is flagged; zero notes from everyone means the
critics rerun with strict: true instead). You are neutral and have no creative vote.

Read (absolute paths):
- `knowledge/VIDEO_PLAYBOOK.md` section 4 (repo /home/user/alaskaaicarousels).
- The submitted notes: /home/user/alaskaaicarousels/out/2026-12-22/room/notes/naive-viewer.json, /home/user/alaskaaicarousels/out/2026-12-22/room/notes/critic-swipe.json,
  /home/user/alaskaaicarousels/out/2026-12-22/room/notes/critic-craft.json, /home/user/alaskaaicarousels/out/2026-12-22/room/notes/fact-checker.json (if a file is missing, use the same name under
  /home/user/alaskaaicarousels/out/2026-12-22/room/review/ and say so).
- For context on where each note points: /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json and /home/user/alaskaaicarousels/out/2026-12-22/room/film/stills/index.json.

Do steps 1 to 3 and 5 of your agent file: merge notes that say the same thing (keep every `role:id`),
drop only duplicates or notes citing no evidence (say which), never drop or soften a FACT note. Step 4
(collecting answers) is the director's next stage: leave `response`, `change` and `reason` empty
strings in each merged item. Set `"moderator": "room-moderator"`, `"director": "director"`, and a
`decision_log` list of what you merged or dropped and why.

You can't write files: return the debate JSON (the shape in your agent file) as your final message,
nothing else. The session saves it to /home/user/alaskaaicarousels/out/2026-12-22/room/review/moderator_merge.json for the director.

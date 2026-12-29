# room-moderator, deck Reel room, first look merge
Edition 2026-12-28, deck Reel No.147, director's room round `room`, FIRST LOOK (debate_round 0, cap 3). Owner, live: 'Hustle up and ship'. director_room.py REQUIRES a moderator on this look (full panel of four, `submit_debate` refuses without a named moderator distinct from the director).

Follow .claude/agents/room-moderator.md exactly. You have no creative vote.

Inputs (absolute paths), the four notes as accepted by `director_room.py submit notes` (37 notes in all):
- /home/user/alaskaaicarousels/out/2026-12-28/room/notes/round-0/naive-viewer.json (n1 to n9)
- /home/user/alaskaaicarousels/out/2026-12-28/room/notes/round-0/critic-swipe.json (s1 to s9)
- /home/user/alaskaaicarousels/out/2026-12-28/room/notes/round-0/critic-craft.json (c1 to c17)
- /home/user/alaskaaicarousels/out/2026-12-28/room/notes/round-0/fact-checker.json (f1, f2: both FACT flags, never dropped, never softened, each its own merged item)
- Playbook section 4: /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md

Do this:
1. Merge notes that say the same thing into one item. Ids are `role:id` (for example `critic-craft:c1`, `naive-viewer:n9`). Every one of the 37 ids must land in exactly one merged item or in `dropped` (only a duplicate or a note with no evidence; never a FACT note).
2. For each merged item give `note_ids`, a one-sentence `issue` and the rubric ids it cites. Leave `response`, `change` and `reason` as empty strings: the director fills them.
3. Output ONE JSON object in the room-moderator.md shape: {"moderator": "room-moderator", "director": "director", "merged": [...], "dropped": [...], "decision_log": []}. Straight quotes, no dashes.

You have Read only. Return the JSON as the whole of your reply (no prose around it); the main session saves it verbatim to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/reel_room1_merge.json.

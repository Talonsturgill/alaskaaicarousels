# Brief: room-moderator, deck Reel ROOM, first look (debate round 0), edition 2026-12-25

Repo `/home/user/alaskaaicarousels`, every path absolute. Lane deck (nightly deck Reel, No.144). You have no creative vote and you are never the director. You can only read; your reply IS your output.

## Read
- Your rules: `/home/user/alaskaaicarousels/.claude/agents/room-moderator.md` and `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 4.
- The four notes files the room accepted (these are the copies the script holds, ids are `role:id`):
  - `/home/user/alaskaaicarousels/out/2026-12-25/room/notes/round-0/naive-viewer.json` (9 notes, n1 to n9; n2, n4, n8 were re-cited by the runner from "hook", "who", "ending" to H3, P5, L1 so the script would take them; the wording is the viewer's own, `rubric_as_written` keeps the original)
  - `/home/user/alaskaaicarousels/out/2026-12-25/room/notes/round-0/critic-swipe.json` (12 notes, s1 to s12)
  - `/home/user/alaskaaicarousels/out/2026-12-25/room/notes/round-0/critic-craft.json` (16 notes, c1 to c16)
  - `/home/user/alaskaaicarousels/out/2026-12-25/room/notes/round-0/fact-checker.json` (2 FACT flags, f1 and f2)
- Only if a note's evidence leaves you unsure it exists: `/home/user/alaskaaicarousels/out/2026-12-25/room/render/stills/index.json`.

## Do
Merge notes that say the same thing into one item (keep every `role:id`), drop only true duplicates or notes with no evidence (say which and why), never drop or soften `fact-checker:f1` or `fact-checker:f2`. All 39 notes must land in exactly one merged item or one drop. Leave `response`, `change` and `reason` empty: the director answers them in the next step.

## Reply
Your whole final message is ONE JSON object and nothing else, no prose, no code fence:
`{"moderator": "room-moderator", "director": "velocity-producer", "merged": [{"item": "m1", "note_ids": [...], "summary": "<one line, the problem, never a fix>", "response": "", "change": "", "reason": ""}], "dropped": [{"note_id": "role:id", "why": "..."}], "decision_log": []}`
The orchestrator saves it verbatim to `/home/user/alaskaaicarousels/out/2026-12-25/reviews/room-look1-moderated.json` for the director.

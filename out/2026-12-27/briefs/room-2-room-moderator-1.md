# Brief: room-moderator, deck Reel room, first look (2026-12-27)

You merge, you never decide. Read `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` section 4
first. You have Read only: your FINAL MESSAGE is the output. Return the JSON below and nothing else
(no prose, no code fence). The main session saves it verbatim to
`/home/user/alaskaaicarousels/out/2026-12-27/room/moderator.json`, where the director reads it.

The four panel files, all accepted by `director_room.py submit notes` (41 notes):
- /home/user/alaskaaicarousels/out/2026-12-27/room/panel/naive-viewer.json (n1 to n11)
- /home/user/alaskaaicarousels/out/2026-12-27/room/panel/critic-swipe.json (s1 to s11)
- /home/user/alaskaaicarousels/out/2026-12-27/room/panel/critic-craft.json (c1 to c16; c2 and c14
  had invalid rubric ids, the runner mapped them to R4 and LAW3 and kept `rubric_original`)
- /home/user/alaskaaicarousels/out/2026-12-27/room/panel/fact-checker.json (f1 to f3)

Context only, to judge duplicates and evidence (never to add notes of your own):
- Scene plan: /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Stills index (open frames by their absolute `file` paths): /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json

Rules:
1. Merge notes that say the same thing into one item, keeping every `role:id`. Expect the three
   reviewers' shared finding to merge: it plays like a slideshow (one card layout repeated, one
   angle, empty lower frame), the hook has no stake, and the clause vanishes after the opening.
2. Drop a note only when it is a pure duplicate already carried in a merged item, or cites no
   evidence, and say which in `why`. Every one of the 41 note ids appears exactly once, in a
   `merged[].note_ids` list or in `dropped`.
3. FACT notes are never dropped, softened or merged into a non-FACT item: fact-checker:f1, f2, f3
   are binding, each its own item (f2 may share an item with naive-viewer:n5, which is also tagged
   FACT and points at the same "SECTION 1205" label; then the item is FACT).
4. Do not answer for the director. Each merged item carries `summary` (one sentence, what the notes
   say, with the seconds or shot ids) and empty `response`, `change`, `reason` for the director.
5. Order `merged` by weight: FACT items first, then hard-fail ids (H, S2, P1, P2, P4, P7, C1, C2,
   C4, T4, T5, D1, D2, D4, D9), then the rest.

Output shape:

{"moderator": "room-moderator", "director": "director",
 "merged": [{"note_ids": ["fact-checker:f1"], "fact": true, "summary": "...", "response": "", "change": "", "reason": ""}],
 "dropped": [{"note_id": "role:id", "why": "duplicate of critic-craft:c2"}],
 "decision_log": []}

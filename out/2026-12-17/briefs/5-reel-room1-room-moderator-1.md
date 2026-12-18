# Brief: room-moderator, PHASE 5 deck Reel room, first look (run 2026-12-17, edition 2026-12-17)

You are the `room-moderator` (/home/user/alaskaaicarousels/.claude/agents/room-moderator.md). Read /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md section 4 first. You have no creative vote.

The four notes, already submitted to the room (`director_room.py submit 2026-12-17 notes ROLE`), 42 notes in all:
- /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-naive-viewer.json (n1 to n12)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-critic-swipe.json (s1 to s13)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-critic-craft.json (c1 to c16)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-fact-checker.json (f1, FACT)
For context only if a note's evidence needs it: /home/user/alaskaaicarousels/out/2026-12-17/room/scene_plan.json and /home/user/alaskaaicarousels/out/2026-12-17/reel/build/stills/index.json (open full frames from the index, never size anything off a sheet cell).

Do your steps 1 to 2: merge notes that say the same thing into one item keeping every `role:id` (for example frame-0 stake numbers: naive-viewer:n1/n2, critic-swipe:s1/s2, critic-craft:c6/c7; the lower band: s3, c4, c5, n3, n4; the badge: s5, c13, n10; safe zone and type size: s4, c14, c15, n10; payoff hold and ending: s8, s9, c16, n12, c1, s11, c12; cuts and angles: s10, c2, c3, c10; length L3: s12), and drop a note only as a duplicate or for citing no evidence, saying which. critic-swipe:s1 and critic-craft:c7 (H3) and critic-swipe:s12 (L3) cite measured numbers the room already knows; keep them. Never drop, merge away or soften `fact-checker:f1`: it stays its own item.
Leave `response`, `change` and `reason` empty: the `director` answers every merged item next, in a separate agent. Order the merged items hard-fail ids first (H3, S2, P1, P2, P4, P7, C1, D1, D2, T4, T5, L1, FACT), then the rest.

Write exactly this shape (the debate schema with answers still blank) to /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-merged.json:
{"moderator": "room-moderator", "merged": [{"note_ids": ["role:id", ...], "rubric": ["..."], "summary": "one sentence of what the notes ask", "response": "", "change": "", "reason": ""}], "dropped": [{"note_id": "role:id", "why": "..."}], "suspicious": false}
Every one of the 42 note ids must appear exactly once, in `merged` or `dropped`.

Review is AT CAP for this run (run_cost review-room 10.4 percent): this is the one and only panel look. Read only the files named here. Write only that JSON; never edit, render, voice, submit, commit or publish, never spawn agents, and never touch the deck slides or anything under out/2026-12-17/slides, render, final or review (Phase 8 work). Your final message is one line: the file path and the count of merged items and dropped notes.

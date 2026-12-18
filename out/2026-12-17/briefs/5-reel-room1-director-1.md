# Brief: director, PHASE 5 deck Reel room, debate answers (run 2026-12-17, edition 2026-12-17)
# START ONLY AFTER room-moderator (5-reel-room1-room-moderator-1.md) and fact-checker (5-reel-room1-fact-checker-2.md) have both returned.

You are the `director` (/home/user/alaskaaicarousels/.claude/agents/director.md). Read /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md sections 3, 6, 7 and 8, and the debate rules in /home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md (`grep -n "submit debate"`, read that section only).

Inputs:
- Merged notes to answer: /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-merged.json (the four raw notes are in the same folder, room1-<role>.json, if an item needs its evidence).
- Fact fix ruling: /home/user/alaskaaicarousels/out/2026-12-17/reel/sign5.json.
- The film as it stands: /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md, /home/user/alaskaaicarousels/out/2026-12-17/room/scene_plan.json, /home/user/alaskaaicarousels/out/2026-12-17/room/voice_timing.json, /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json, /home/user/alaskaaicarousels/out/2026-12-17/reel/beats.json, stills index /home/user/alaskaaicarousels/out/2026-12-17/reel/build/stills/index.json (full frames, never sizes off a sheet cell).

Answer every merged item: `accept` with the change, `reject` with a reason, or `counter` with the change. fact-checker:f1 is fixed, never rejected: if sign5.json `current_words.verdict` is "signed", the change is "add C111 to claims.json and the brief's sheet, tag line 4 and shot s7 with C44, C45, C111; words and cards unchanged"; otherwise use the signed `fallback` words and cards exactly (one re-voice of line 4, `director_room.py revoice`).
Constraints that bind your answers:
- AT CAP: this is the only panel look. After your changes the producer builds one new plan and animatic, the video-judge scores once, and the room releases at that score. Make the first draft pass: fix every hard-fail item you accept inside the plan.
- Voice is LOCKED. No new spoken words except the f1 fallback if needed (Gemini: 5 takes left this post, 2 re-voices). Do not reword other lines; route a note that wants new words (L1 ending, S2 links, P5 stakes) to a picture change or reject it with the reason.
- No new beats. A beats.json edit that keeps each beat one sentence and only changes a link word is allowed, saying which.
- Do not add an outro or end card (L1). Never write "cable makers", "out to bid", "call for qualifications", a landfall town, a derived percent or a data center or AI link. Every on-screen number stays one from claims.json.
- The producer works from /home/user/alaskaaicarousels/out/2026-12-17/reel/build/make_plan.py, so write each `change` as a concrete plan edit (shot id, field, value, the word it starts on).

Write the debate JSON in the exact `submit debate` shape ({"moderator": "room-moderator", "director": "director", "merged": [...with note_ids, response, change or reason], "dropped": [copied from room1-merged.json], "decision_log": [...], "needs_replan": true|false}) to /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-debate.json. Bash only for `scene_plan.py validate` and `reel_voice.py --lint`. Never edit the plan, narration or claims, never voice, render, submit, commit or publish, never spawn agents, and never touch out/2026-12-17/slides, render, final or review (Phase 8 work). Your final message is one line per file written.

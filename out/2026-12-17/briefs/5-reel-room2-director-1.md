# Brief: director, PHASE 5 deck Reel room, look 2 debate (run 2026-12-17, edition 2026-12-17)

You are the `director` (/home/user/alaskaaicarousels/.claude/agents/director.md). Room round room, attempt 2, panel [fact-checker]: the fact-checker's notes are submitted (1 note). No moderator on this look (`director_room.py` needs none when only the fact-checker read): name only `"director": "director"`. Read the debate rules in /home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md (`grep -n "submit debate"`, that section only).

The one note to answer: /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room2-fact-checker.json, `fact-checker:f1` (FACT). In the close-ups s5, s8, s9 and s10 the gold SECURED box is drawn whole against the dashed $142.3 MILLION segment at 3.3 to 4.7 to 1, while C48 ($64.2 million secured) and C49 ($142.3 million remaining) make it 2.2 to 1; s1 and s11 are correct. A FACT flag is fixed, never rejected or dropped: answer `accept` or `counter` with the change.

The film as it stands (read only what you need):
- Claims: /home/user/alaskaaicarousels/out/2026-12-17/claims.json (C47, C48, C49)
- Plan source the producer edits: /home/user/alaskaaicarousels/out/2026-12-17/reel/build/make_plan.py (s5 at line 135, s8 at 169, s9 at 180, s10 at 189; s5 and s9 "sees" say "a gold sliver of secured money at its left")
- The four close-ups in custom code: /home/user/alaskaaicarousels/out/2026-12-17/reel/build/custom/V140Film.tsx, sections COURSE (s5, gold rect line 391, dashed 392 to 393), FIX (s8, 507 to 508), OPTIONS (s9 and s10, 533 to 534 and 557 to 558); the s1/s11 SHEET section (line 210 on, gold 257, dashed 258) is the correct scale.
- /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md ("The picture (shots)"), stills index /home/user/alaskaaicarousels/out/2026-12-17/reel/build/stills/index.json (frames 445, 705, 770, 870 are the flagged ones; full frames, never sizes off a sheet cell).
- The judge's plan score, already written and NOT yet submitted: /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room2-video-judge.json (plan 8c054967, animatic 0e8626b7). review-room is AT CAP (11.4 percent): there is no second judge, so this score is the one the room releases at.

What binds your answer:
- The bar fix is a render/custom-code change: the gold and dashed rect widths in V140Film.tsx for s5, s8, s9, s10. Either draw the gold at 64.2/142.3 (0.45) of the dashed length in each close-up, or run the gold off the left frame edge with no left outline so it reads as a cropped piece of the s1 bar. Pick one and give the exact rect x and width values per shot, keeping every label, $142.3 MILLION, the pencil, the course line, the fix and the leaders where they are, and every time, word, cut, camera move and string unchanged. That keeps the judge's score in room2-video-judge.json valid: nothing it scored moves.
- `director_room.py` sets needs_replan on any accept or counter and refuses the score until the plan's bytes change, then refuses it until the changed plan's animatic is measured. So the plan edit is text only: in make_plan.py replace "a gold sliver of secured money at its left" in s5 and s9 "sees" (and add the same phrase to s8 and s10 "sees" where the gold shows) with the words that describe your fix and the C48/C49 proportion. No other plan field changes: no times, cuts, labels, props, sounds, chars, links or captions.
- Voice LOCKED (no revoice), no new beats, no new on-screen number (no printed 0.45, 2.2 or percent; nothing beyond C47 to C49).
- Write the `change` as concrete edits a producer applies: (1) make_plan.py, shot id, field, old phrase, new phrase; (2) V140Film.tsx, section, line, old and new rect attributes.

Write the debate JSON in the exact `submit debate` shape ({"director": "director", "merged": [{"note_ids": ["fact-checker:f1"], "response": "accept" or "counter", "change": "..."}], "dropped": [], "decision_log": "...", "needs_replan": true}) with the Write tool to:
/home/user/alaskaaicarousels/out/2026-12-17/reel/review/room2-debate.json

Bash only for `scene_plan.py validate` if you need it. Never edit the plan, make_plan.py, custom code, narration or claims, never voice, render, submit, commit or publish, never spawn agents, and never touch out/2026-12-17/slides, render, final or review (deck work). Your final message is one line: the file path.

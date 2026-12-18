# Brief: fact-checker, PHASE 5 deck Reel room, look 2 on the rebuilt animatic (run 2026-12-17, edition 2026-12-17)

You are the `fact-checker` (/home/user/alaskaaicarousels/.claude/agents/fact-checker.md, section "In the director's room": FACT notes only, quote the source, no style notes). The room is round room, attempt 2: the full panel read the first film, so this look is the fact checker alone (`director_room.py status` panel = [fact-checker]). The room can't take the judge's score until your notes and the director's answer are in. You signed line 4 in sign5.json; this look checks what is ON SCREEN and in the rebuilt plan against the claims, plus the five lines as voiced.

Read (nothing else; do not re-fetch sources, the claims' verbatims suffice):
- Claims and the binding "killed" list: /home/user/alaskaaicarousels/out/2026-12-17/claims.json
- Source sheet: /home/user/alaskaaicarousels/out/2026-12-17/reel/brief.json
- Narration as locked and your last signing: /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json, /home/user/alaskaaicarousels/out/2026-12-17/reel/sign5.json
- Scene plan (11 shots, 34.36 s, plan_sha 8c054967...701b; every on-screen string, label and number): /home/user/alaskaaicarousels/out/2026-12-17/room/scene_plan.json
- Voice timing (what was actually heard): /home/user/alaskaaicarousels/out/2026-12-17/room/voice_timing.json
- Stills index (read it first, open full frames from it, never read a string off a sheet cell): /home/user/alaskaaicarousels/out/2026-12-17/reel/build/stills/index.json (16 frames, 0.0 s to the last frame, each with the words under it)
- Contact sheet (order only): /home/user/alaskaaicarousels/out/2026-12-17/reel/build/animatic.mp4.sheet.jpg
- Map declaration: /home/user/alaskaaicarousels/out/2026-12-17/reel/build/map.json
- The producer's narration as spoken and the strings a writer must not claim: the sections "Narration as spoken" and "A caption writer must not claim" of /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md

Check closely: every number on screen and spoken ($142.3 MILLION, FY2028, 2027, DECEMBER 22ND) against its claim (C49, C78 and C61, C51, C44 and C45); the bars FEDERAL, SECURED and STILL TO BE FOUND in proportion to C47, C48, C49 with no figure printed beyond C49; ENERGY AUTHORITY COST SHARE; FY2028 PROPOSED CAPITAL PROJECTS and the two ENERGY AUTHORITY rows and NONE FOR THE LINK (C61 only as the December 15th list's content); THE AUTHORITY'S AIM, CABLE PLANT CAPACITY and 2027 (C51 stays an intention: "says", "aims"); RESPONDENT and RESPONSE cards and line 4 "firms must turn in their answers by December 22nd to prequalify" (C44, C45; never C111, never "cable suppliers", "installer", "cable makers"); the open options list STATE MONEY, USDA AND DOE LOANS, ITS OWN BONDS, STATE BONDS ("include", C50, never "must"); the map labels ANCHORAGE, KENAI, Cook Inlet and SCHEMATIC ROUTE, NOT AS SURVEYED (no landfall town); the ILLUSTRATION tag. Killed and never allowed: any CIPLink link to data centers or AI, a "pair" of cables, a landfall town, a conference time, a derived percent, "out to bid", "call for qualifications", and every item in claims.json "killed".
Not yours (the judge already scored them): loudness, timing, labels missing from plan fields, style.

Write your JSON (the room schema exactly: "agent": "fact-checker", a "premortem", every note rubric FACT with where and quoted evidence; an empty notes list if everything holds) with the Write tool to:
/home/user/alaskaaicarousels/out/2026-12-17/reel/review/room2-fact-checker.json

Read only the files named here. Write only that JSON; never edit, render, voice, submit, commit or publish, never spawn agents, and never touch anything under /home/user/alaskaaicarousels/out/2026-12-17/slides, render, final or review (deck work). Your final message is one line: the file path and your headline.

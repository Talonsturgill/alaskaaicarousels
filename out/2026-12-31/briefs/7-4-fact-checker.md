# brief: fact-checker, second look at the deck Reel animatic (FACT notes only)
Edition 2026-12-31, deck Reel No.149, lane deck. Room /home/user/alaskaaicarousels/out/2026-12-31/room/ is at round `room`, second look. The director answered all 46 first-look notes in /home/user/alaskaaicarousels/out/2026-12-31/room/debate.json (accepted) and submitted a changed plan and a new animatic.

- Animatic: /home/user/alaskaaicarousels/out/2026-12-31/film/animatic_a2.mp4, sha256 2ec757dbabba65b8f468a2b7e28c1f0f5f10ba320af0820a4796126bd4adff51. 36.3 s, music Autumn Day, sound and motion pass. Contact sheet: /home/user/alaskaaicarousels/out/2026-12-31/film/animatic_a2.mp4.sheet.jpg.
- Stills index: /home/user/alaskaaicarousels/out/2026-12-31/film/stills_r2/index.json. 31 full-size frames, every shot covered. Overview: /home/user/alaskaaicarousels/out/2026-12-31/film/stills_r2_sheet.png, a thumbnail only and never evidence.
- Plan: /home/user/alaskaaicarousels/out/2026-12-31/film/scene_plan.json (also /home/user/alaskaaicarousels/out/2026-12-31/room/scene_plan.json), plan_sha b86df9b0..., 15 shots.
- Narration (signed, locked, unchanged): /home/user/alaskaaicarousels/out/2026-12-31/narration.json.
- Claims: /home/user/alaskaaicarousels/out/2026-12-31/room/brief.json (C35 C37 C41 C44 C48 C50 C23 C27) and /home/user/alaskaaicarousels/out/2026-12-31/claims.json.
- Merged first-look list: /home/user/alaskaaicarousels/out/2026-12-31/room/notes_in/merged.md.

Check every on-screen word and number in the stills against the signed claims. This is everything on screen now:
- s1 to s2: PROPOSED FAIRBANKS / DATA CENTER MORATORIUM; 23 OF 24 / WRITTEN COMMENTS from frame 0 to 3.6 s; the FAIRBANKS pin from the gazetteer.
- s3: 23 OF 24 WRITTEN COMMENTS only. C48 is never split, and no "backed the pause" or "supported the moratorium" appears on screen.
- s4: DATA CENTER MORATORIUM page, INTRODUCED stamp, REVISED tab (C35).
- s5: DEC 17TH over a 29-tile strip. Only the 17 tile is labelled. There are no weekday headers, no JAN 7TH and no JAN 14TH.
- s6: COMPREHENSIVE PLAN, LAST UPDATED (C50).
- s7 and s7b: 2005 on one ruler running to NOW; AI DEMAND / ILLUSTRATIVE, NOT DATA on a drawn curve.
- s8: PERMITS, LARGE DATA CENTERS. The "ONLY" is gone. Small cards pass under the bar, and that part is illustrative.
- s9: WOULD RUN THROUGH / JUNE 30TH, 2028. The volume starts at a post marked IF ADOPTED at the January 14th hearing (C44, C37).
- s10: RAVEN RADIO (KCAW) through the whole shot; the SITKA pin from the gazetteer.
- s11: SITKA / ONE YEAR BAN. The bar is dashed over all 12 equal months.
- s11b: overhead pages FAIRBANKS (red INTRODUCED stamp) and SITKA (dashed stamp FIRST READING DEC 29TH). This is the only date shown for Sitka (C23, C27).
- s12: FAIRBANKS, with the ordinance page riding an unlabelled January strip.
- s13: PUBLIC HEARING / JAN 14TH, with the ordinance page (not a cube) landing on the hearing tile (C37).
- plan.hook_question: "23 of 24 written comments backed it or opposed data centers, so what happens next to the Fairbanks pause?"
- Every shot carries the kit's ILLUSTRATION tag.

Check whether each first-look FACT flag (f1 to f5) is fixed. Flag anything that overreaches: whether IF ADOPTED is fair to C44 and C37, whether the s11b contrast implies Fairbanks is behind in any way the claims do not support, and whether the Dec 17th start and its solid-to-today run are right.

Every note carries "rubric": "FACT". Write your notes to /home/user/alaskaaicarousels/out/2026-12-31/room/notes_in/fact-checker.json as {"notes": [{"id", "premortem", "agent": "fact-checker", "rubric": "FACT", "where": "<shot id and seconds>", "evidence"}]}. Zero notes is {"notes": []}. Work alone. The orchestrator submits the file with `director_room.py submit 2026-12-31 notes fact-checker <file>`. End with at most ten lines.

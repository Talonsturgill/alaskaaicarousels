# Brief: fact-checker, deck Reel room, look after replan v2 (2026-12-27)

You are the room's fact checker (your agent file, "In the director's room"). This look's panel is you
alone. FACT notes only, no style notes. Check every number, name, date and on-screen string of the
replanned film against the sources, quoting them.

- Stills index (open frames by their absolute `file` paths, 18 full-size frames; read on-screen text off the full frames):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Plan (every on-screen string in props_and_labels): /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Narration (locked, unchanged): /home/user/alaskaaicarousels/out/2026-12-27/narration.json
- Real word times: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Signed claims: /home/user/alaskaaicarousels/out/2026-12-27/room/brief.json and /home/user/alaskaaicarousels/out/2026-12-27/claims.json
- Map declaration: /home/user/alaskaaicarousels/out/2026-12-27/reel/map.json (ANCHORAGE, BETHEL, NOME labels; Kotzebue pin, no label; geo_check OK)
- Your first-look flags and the director's answers: /home/user/alaskaaicarousels/out/2026-12-27/room/debate.json

Confirm your three first-look flags are fixed on the frames: f1 "THE NOTICE NEVER NAMES ALASKA" gone
(s6-a f0855, s6-b f0905, s6-c f1010/f1061); f2 the clause label reads "2025 DRAFT, ALASKA SECTION" with no
section number anywhere (s1-b f0115); f3 "UP TO 50 PERCENT UNLESS WAIVED" one full row the whole s6-b
insert (f0905). Then check the new strings: "WHITE HOUSE REVIEW" / "DONE" (s2-a f0210), the DECEMBER 22ND
stamp (s2-b f0275, the only place it appears), "FAA DRONE RULE" / "FINAL" on the sealed folder,
dashed empty PUBLISHED and IN EFFECT boxes, "AUGUST 7TH, 2025" at the head of the draft (s4-a f0535),
"STARTS AND ENDS IN ALASKA" with routes from Anchorage to Bethel, Nome and Kotzebue (s4-b f0620),
"NATIONAL RULE" and "SAME RULE IN ALASKA?" (s5-a f0685), "ALASKA'S OWN VERSION?" (s5-b f0770),
"USDOT DRONE GRANTS" (s6-a), "GOVERNMENTS ONLY", "TRIBAL GOVERNMENTS ELIGIBLE" (s6-b), "FEBRUARY 19TH"
and "2027, 5 P.M. EASTERN" (s6-c f1010, f1061).

Write your JSON with the Write tool to exactly (a new file; the first look's fact-checker.json stays as is):
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/fact-checker-3.json

Schema (director_room.py refuses anything else): `{"agent": "fact-checker", "premortem": "...",
"notes": [{"id": "f1", "rubric": "FACT", "where": "<line, seconds, frame file or plan field>",
"evidence": "<the source quote against what the film shows>", "note": "..."}]}`. Every note has all
of id, rubric, where, evidence, note, each non-empty. An empty `notes` list means no flag.

Reply with one short line naming the file and the number of FACT flags.

# Brief: fact-checker, deck Reel room, look 4, after the judge's plan fixes (2026-12-27)

You are the room's fact checker (your agent file, "In the director's room"). This look's panel is you
alone. FACT notes only, no style notes. Check every number, name, date and on-screen string of the
replanned film against the sources, quoting them.

- Stills index (open frames by their absolute `file` paths, 25 full-size frames; read on-screen text off the full frames):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Plan (every on-screen string in props_and_labels): /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Narration (locked, unchanged): /home/user/alaskaaicarousels/out/2026-12-27/narration.json
- Real word times: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Signed claims: /home/user/alaskaaicarousels/out/2026-12-27/room/brief.json and /home/user/alaskaaicarousels/out/2026-12-27/claims.json
- Map declaration: /home/user/alaskaaicarousels/out/2026-12-27/reel/map.json (ANCHORAGE, BETHEL, NOME labels; Kotzebue pin, no label; geo_check OK)
- Your first-look flags and the director's answers: /home/user/alaskaaicarousels/out/2026-12-27/room/debate.json

Your last look (room/panel/fact-checker-3.json) raised no flag. Since then only the picture moved, not a
string or a number: the cover's words fade out under the s3-c overlay (f0418, f0455); the open draft left
s4-b and s5-a (f0620, f0685); the gold page lifts off the map at the end of s5-b into s6-a (f0803, f0808);
the grant card sits lower in s6-a to s6-c (f0855, f0905, f1010); and a 0.6 s loop move at the end returns to
frame 0's picture, with 165 and the open ruler (f1040, f1050, f1061 against f0000). Re-read every on-screen
string on the frames against the signed claims, including the strings carried over from last look:
"DAYS IN REVIEW", "2025 DRAFT, ALASKA SECTION", "KEPT OR CUT?", "WHITE HOUSE REVIEW" / "DONE", the DECEMBER
22ND stamp, "FAA DRONE RULE" / "FINAL", dashed empty PUBLISHED and IN EFFECT boxes, "AUGUST 7TH, 2025",
"STARTS AND ENDS IN ALASKA", "NATIONAL RULE", "SAME RULE IN ALASKA?", "ALASKA'S OWN VERSION?", "USDOT DRONE
GRANTS", "GOVERNMENTS ONLY", "TRIBAL GOVERNMENTS ELIGIBLE", "UP TO 50 PERCENT UNLESS WAIVED", "FEBRUARY 19TH",
"2027, 5 P.M. EASTERN", and the burned-in music credit from 33.95 s.

Write your JSON with the Write tool to exactly (a new file; earlier looks' files stay as they are):
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/fact-checker-4.json

Schema (director_room.py refuses anything else): `{"agent": "fact-checker", "premortem": "...",
"notes": [{"id": "f1", "rubric": "FACT", "where": "<line, seconds, frame file or plan field>",
"evidence": "<the source quote against what the film shows>", "note": "..."}]}`. Every note has all
of id, rubric, where, evidence, note, each non-empty. An empty `notes` list means no flag.

Reply with one short line naming the file and the number of FACT flags.

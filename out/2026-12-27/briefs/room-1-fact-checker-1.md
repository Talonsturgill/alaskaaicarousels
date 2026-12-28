# Brief: fact-checker, director's room, deck Reel first look (2026-12-27)

You are the room's fact checker for a video (your agent file, section "In the director's room").
Check every claim, number, name and date in the narration, the on-screen text and the scene plan
against the brief's source sheet, quoting the source. No style notes. No web fetches are needed
unless a claim's quote is missing from the sheet; the claims below were fetched and verified tonight.

- Stills index (read first; open frames by their absolute `file` paths, 14 full-size 1080x1920
  frames; read the on-screen text off the full frames): /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Narration (locked, 6 lines, 93 words): /home/user/alaskaaicarousels/out/2026-12-27/narration.json
- Real word times of the voice: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Scene plan (every on-screen string and label): /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Room brief with its signed claims C01 to C15, C19 to C22: /home/user/alaskaaicarousels/out/2026-12-27/room/brief.json
- Tonight's verified claims with sources and verbatim quotes: /home/user/alaskaaicarousels/out/2026-12-27/claims.json
- Map declaration (place names from assets/geo/ak-gazetteer.json): /home/user/alaskaaicarousels/out/2026-12-27/reel/map.json
- Producer's notes on what the screen shows and claims it must not make: /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md
  (section "Open notes")

Check in particular: "one hundred sixty five days" and "December twenty second" (OIRA review),
"isn't published or in effect", the 2025 draft's Alaska text (C09, C10, SECTION 1205 on screen),
"CONSISTENT WITH CHANGE" / "NO CHANGE DESCRIBED" (C02), the grant eligibility and share strings
("Governments only", "Tribal governments eligible", "Federal share up to 50 percent / UNLESS
WAIVED", C20, C22), "THE NOTICE NEVER NAMES ALASKA", the date February 19th, 2027, and every map
label. The voice is heard as "interest state" for intrastate on line 4; flag it as FACT only if a
viewer would hear a wrong fact.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/fact-checker.json

Schema (director_room.py refuses anything else): `{"agent": "fact-checker", "premortem": "...",
"notes": [{"id": "f1", "rubric": "FACT", "where": "<line, seconds or plan field>",
"evidence": "<the source quote against what the film says>", "note": "..."}]}`. `premortem` is
non-empty. Every note's rubric is FACT, and every note has all of id, rubric, where, evidence,
note. Zero notes is valid when everything checks.

Reply with one short line naming the file and its headline.

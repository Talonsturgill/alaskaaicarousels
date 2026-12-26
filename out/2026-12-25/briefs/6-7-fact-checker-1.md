# Brief: fact-checker, deck Reel ROOM, first look (look 1 of 1), edition 2026-12-25

Repo `/home/user/alaskaaicarousels`, every path absolute. You are the room's fact checker for the nightly deck Reel (No.144), per `## In the director's room` in your agent file: FACT notes only, no style notes.

## Check every claim, number and name in the narration, the on-screen text and the scene plan
- Source sheet (claims C01 to C07 with verbatim quotes and URLs): `/home/user/alaskaaicarousels/out/2026-12-25/room/brief.json` and `/home/user/alaskaaicarousels/out/2026-12-25/claims.json`. Check against these verbatims; WebFetch only if a quote you need is missing there (one fetch per URL).
- Signed spoken words (fact_check block, lines_sha256 09397e66...): `/home/user/alaskaaicarousels/out/2026-12-25/narration.json`. Word times as voiced: `/home/user/alaskaaicarousels/out/2026-12-25/room/render/transcript_words.json`.
- Scene plan: `/home/user/alaskaaicarousels/out/2026-12-25/room/scene_plan.json`
- Every on-screen string is in the shot sources: `/home/user/alaskaaicarousels/out/2026-12-25/room/custom/` V144Map.tsx, V144Trace.tsx, V144Paper.tsx, V144Months.tsx, V144Sources.tsx, V144Ground.tsx, V144Timeline.tsx, V144Lib.ts.
- Stills index, READ FIRST for frames: `/home/user/alaskaaicarousels/out/2026-12-25/room/render/stills/index.json` (22 full frames). Name the frame file for every on-screen finding.
- Map declaration: `/home/user/alaskaaicarousels/out/2026-12-25/room/map.json`. `geo_check.py check` returns OK for the pin tip at Fairbanks (GNIS 1401958, local x 606.2, y 175.6). The text NEAR FAIRBANKS is drawn 130 px above the pin tip; judge whether the frame anywhere says or implies IN Fairbanks.
- Music credit on screen from 29.94 s: Airport Lounge by Kevin MacLeod, CC BY 4.0 (`/home/user/alaskaaicarousels/out/2026-12-25/room/render/animatic.mp4.reel.json`).

## Locks to confirm on screen and in the plan
0.06 is never drawn or said as a share of 0.12 (the paper compares it with 0.11 to 0.53 rad); the array is near Fairbanks, not in it; seasons are SPRING THAW and AUTUMN REFREEZE only (C03); no sensors, stations or hardware; no AI or machine learning (C07 unused); no cause implied for the September 2027 date; two UAF scientists, no likeness; ground cross section and bearing ring carry an illustration tag. Whisper hears "refreeze" as "rephrase" and "in where" as "and where": the signed words stand, check only that no screen text follows the mishearing.

## Write exactly one file
`/home/user/alaskaaicarousels/out/2026-12-25/reviews/room-look1-fact-checker.json`: `{"agent": "fact-checker", "premortem": ..., "notes": [...]}`, every note rubric FACT with `where`, `evidence` quoting the source, `note`; an empty notes list if everything holds. Reply with one short line naming the file and your headline.

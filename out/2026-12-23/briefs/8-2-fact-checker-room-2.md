# Fact-checker, room role, director's room second look, deck Reel. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The room is in round `room` (attempt 3): the animatic `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/animatic_r2.mp4` (38.8 s,
sound_check and motion_check pass) of the replanned plan `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json` (plan_sha e6028c98)
over the re-voiced, locked voice (lines 4 to 6 re-voiced after your first look) is measured. The full panel already read this film,
so this look is you alone, then the director answers, then the video-judge scores (THE COST OF A RUN item 3). Review spend is at the
owner's ten percent cap: room round cap 1, the judge's next score releases this plan to render. Revoices are used up (2 of 2), so a
spoken word can't be re-said; say so in the note when a flag needs one, and name the on-screen fix that would make it true. One stage, then end.

Read, in this order:
- Your first-look notes and the director's answers, to check each fix landed: `/home/user/alaskaaicarousels/out/2026-12-23/room/review/fact-checker.json`
  and `/home/user/alaskaaicarousels/out/2026-12-23/room/debate.json`.
- Stills index (full-size frames by absolute path, with second and words): `/home/user/alaskaaicarousels/out/2026-12-23/reel/stills_r2/index.json`
  (36 frames cut from this exact plan, `reel/film_r2.json`). Open every frame you judge from that list.
- Animatic contact sheet (order and rhythm only, never a size): `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/animatic_r2.mp4.sheet.jpg`.
- Locked voice transcript with word times: `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`; the locked lines:
  `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`; the takes and their heard text and heard_match:
  `/home/user/alaskaaicarousels/out/2026-12-23/reel/voice_result_r2.json`.
- What the mixer's transcriber heard in the finished animatic (`heard`): `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/animatic_r2.mp4.reel.json`.
  OPEN: it heard line 4 as "sand and mud pours are about 94% precise" around 20.7 s, where the line says "calls". Decide from the takes'
  heard text, the stem `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/animatic_r2.mp4.voice.flac` if you can listen, and the on-screen
  words at that second whether a viewer gets a wrong word; flag it as FACT only if the spoken claim reads false or different from C-ids.
- The scene plan (every on-screen string, label and number): `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`.
- The signed claims, with source_url and quote: `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json`, and
  `/home/user/alaskaaicarousels/out/2026-12-23/claims.json` for the full records.
- Producer's handoff (what was drawn, haze ratios on the 30 m cell grid, label times): `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md`.
- Map labels must come from `/home/user/alaskaaicarousels/assets/geo/ak-gazetteer.json` (map: `/home/user/alaskaaicarousels/out/2026-12-23/reel/map.json`).

Check every spoken and on-screen claim, number, place and label against its claim and source quote. FACT notes only, no style notes
(your agent definition, "In the director's room"): each note has `id`, `rubric: "FACT"`, `where` (second or plan field), `evidence`
and `note`, and the file has a `premortem`. Zero notes is a valid answer when everything is true. Write your JSON
(`"agent": "fact-checker"`) to `/home/user/alaskaaicarousels/out/2026-12-23/room/review/fact-checker_r2.json` with the Write tool and reply
with one line naming the file and its headline.

# Brief: video-judge, CUT stage score of the final film, deck Reel 2026-12-22 (No.142)

Start only after the producer's final render is done (brief
`out/2026-12-22/briefs/5-room-final-producer-render.md`, outputs under `out/2026-12-22/room/film/final/`).
You are a fresh judge: not the director, not the moderator, not the judge who wrote the plan score. Stage
is "cut". This is the gate to posting. The plan was released at the cap (review round 1 of round_cap 1)
with total 65 and hard fails A9 and P4; the cut is the last review round, and the script alone applies the
cap. Score what you see: when in doubt, no. Never total the points.

Read (absolute paths; repo /home/user/alaskaaicarousels):
- Your agent file's rules, and `knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- Stills index (read FIRST; full-size frames every 0.5 s with the words under each; every size or edge
  you cite names a frame file): /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/stills/index.json
- Contact sheet (order and rhythm only): /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/film.sheet.jpg
- The film you score: /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/film.mp4 . Run
  `sha256sum` on it yourself and put that value in `video_sha256`; if it differs from the SHA-256 in
  /home/user/alaskaaicarousels/out/2026-12-22/room/handoff.md "final render", stop and say so.
- Its measured checks (sound check, motion check, music cut, track, credit):
  /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/film.mp4.checks.json and
  /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/film.mp4.reel.json
- Word times (the transcript reference): /home/user/alaskaaicarousels/out/2026-12-22/room/film/final/film.json (`timing`)
  and the narration /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json
- Scene plan (released, plan_sha 68c4c20a..., 31.39 s): /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json
- Locked voice: /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json ; signed brief:
  /home/user/alaskaaicarousels/out/2026-12-22/room/brief.json
- The plan score you follow (what failed and why): /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/score_plan.json
- The producer's "final render" section of /home/user/alaskaaicarousels/out/2026-12-22/room/handoff.md
  (music skip chosen, the P4 audit, what changed on the week strip and on "sixty").

Look in particular at: A9, the last 2 s (29.4 s to 31.39 s) must hold the track's own ending, never a
fade of a sustained section (the mix was re-cut at a new skip; the plan's music block still reads 5.06 and
is not the cut you hear: judge the film). P4, every prop in every frame is named in its shot's
`props_and_labels` (frame 0 and 15 had an unnamed drift, frame 240 an unnamed pickup; the producer removed
them). A1, A3, M1, T1, T4, T5 and D4 are now checked on the render: n/a is not allowed at this stage.

Score all 27 rubric items exactly as named in your agent file, each `{pass, evidence}` with a timestamp
or frame file on every false; mark every HARD id clear or fail. `"judge": "video-judge"`, `"stage": "cut"`,
`"video_sha256"` as above.

Write the JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-22/room/review/final/cut_score.json and
reply with one short line naming the file, the count of failing items and the hard fails. Write nothing
else anywhere else.

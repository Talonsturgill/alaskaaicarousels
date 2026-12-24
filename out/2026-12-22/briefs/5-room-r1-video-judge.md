# Brief: video-judge, ROUND 1 PLAN stage score (revised plan and its animatic), deck Reel 2026-12-22 (No.142)

Start only after the round 1 look is debated (`director_room.py submit 2026-12-22 debate` accepted for
round 1, notes under out/2026-12-22/room/notes/round-0/ of attempt 2). You are a fresh judge: not the
director, not the moderator. This score is one review round (deck Reel cap three). Stage is "plan".

Read (absolute paths; repo /home/user/alaskaaicarousels):
- Your agent file's rules, and `knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- Stills index (read FIRST; full-size frames every 0.5 s with the words under each; every size or edge
  you cite names a frame file): /home/user/alaskaaicarousels/out/2026-12-22/room/film/r1/stills/index.json
- Contact sheet (order and rhythm only): /home/user/alaskaaicarousels/out/2026-12-22/room/film/r1/animatic.sheet.jpg
- Animatic measured checks (sound check, motion check, duration): /home/user/alaskaaicarousels/out/2026-12-22/room/animatic.json
  (it must name out/2026-12-22/room/film/r1/animatic.mp4; if it names the round 0 animatic, stop and say so)
- Revised scene plan (plan_sha 33236e03..., 16 shots, 31.39 s): /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json
- Locked voice (line 1 revoiced for fact flag f1, voice_sha 92a2a5c1...): /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json ;
  narration: /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json ; signed brief: /home/user/alaskaaicarousels/out/2026-12-22/room/brief.json
- Round 0 debate (31 answers the plan carries): /home/user/alaskaaicarousels/out/2026-12-22/room/review/debate.json
- Round 1 fact-checker notes: /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/fact-checker.json (and the round 1
  director answers at /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/debate.json if present)
- Preflight on this plan (measured points only, the viewer items are yours): run nothing; the runner
  measured 92 of 92 bar, lost links_but_therefore (inner lines open with no turn word) and pace_pause
  (159 words a minute, one under the band; the voice locked over budget), both inside the locked voice.
  12 of 15 cuts sit on a beat of `bathed_in_the_light` (skip 5.06 s, drop 10.5 s).

Score all 27 rubric items exactly as named in your agent file, each `{pass, evidence}` with a timestamp
or plan field on every false; mark every HARD id clear, fail or n/a (n/a only A1 A3 M1 T1 T4 T5 D4 at this
stage). `"judge": "video-judge"`, `"stage": "plan"`. When in doubt, no. Never total the points.

Write the JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/score_plan.json and reply with one short
line naming the file and the count of failing items and hard fails. Write nothing else anywhere else.

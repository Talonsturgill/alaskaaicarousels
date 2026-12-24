# Brief: video-judge, PLAN stage score (plan and animatic), deck Reel 2026-12-22 (No.142)

Start this agent only after `director_room.py submit 2026-12-22 debate` is accepted (or, with zero notes
after a strict rerun, after the notes are in). You are a fresh judge: not the director, not the moderator.
This score is one review round (deck Reel cap three). Stage is "plan".

Read (absolute paths; repo /home/user/alaskaaicarousels):
- Your agent file's rules, and `knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9.
- Stills index (read FIRST; full-size frames every 0.5 s with the words under each; every size or edge
  you cite names a frame file): /home/user/alaskaaicarousels/out/2026-12-22/room/film/stills/index.json
- Contact sheet (order and rhythm only): /home/user/alaskaaicarousels/out/2026-12-22/room/film/animatic.sheet.jpg
- Animatic measured checks (sound check, motion check, duration): /home/user/alaskaaicarousels/out/2026-12-22/room/animatic.json
- Scene plan: /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json ; voice timing (transcript with word times): /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json ;
  narration: /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json ; signed brief: /home/user/alaskaaicarousels/out/2026-12-22/room/brief.json
- The debate the room accepted: /home/user/alaskaaicarousels/out/2026-12-22/room/debate.json (if absent, the notes under /home/user/alaskaaicarousels/out/2026-12-22/room/notes/)
- Preflight on this plan (measured points only, the viewer items are yours): run nothing; the runner
  measured 92 of 92 bar, lost links_but_therefore (B3, B4, B5 inner lines open with no turn word) and
  pace_pause (pause before the last line 0.3 s), both inside the locked voice.

Score all 27 rubric items exactly as named in your agent file, each `{pass, evidence}` with a timestamp
or plan field on every false; mark every HARD id clear, fail or n/a (n/a only A1 A3 M1 T1 T4 T5 D4 at this
stage). `"judge": "video-judge"`, `"stage": "plan"`. When in doubt, no. Never total the points.

Write the JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-22/room/review/score_plan.json and reply with one short line naming the
file and the count of failing items and hard fails. Write nothing else anywhere else.

# video-judge, plan score on the animatic, deck Reel. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

You are the `video-judge`. Score the plan once, from its measured animatic, item by item against section 8 of the
playbook, then end. The room is in round `room`, attempt 3: the full panel read this film on its first look, the
fact-checker's second look found zero notes (no FACT flag), and the debate is logged with no notes to answer. Review
spend is at the owner's ten percent cap (round cap 1), so your score releases this plan to render whatever it is.
Score honestly: your failing items become the render's fix list. Revoices are used up (2 of 2), so the spoken words
are final. All paths are absolute.

Read
- Rubric: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 7, 8 and 9 (section 8 is the 100 points
  and the hard fails you check).
- Animatic: `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/animatic_r2.mp4` (38.8 s; sound_check and
  motion_check pass). Checks: `animatic_r2.mp4.checks.json`; mixer report with what the transcriber heard:
  `animatic_r2.mp4.reel.json`; contact sheet (order and rhythm only, never a size): `animatic_r2.mp4.sheet.jpg`;
  voice stem `animatic_r2.mp4.voice.flac`, all in `/home/user/alaskaaicarousels/out/2026-12-23/reel/video/`.
- Stills index (full-size frames by absolute path, with second and words; read every size off a full frame):
  `/home/user/alaskaaicarousels/out/2026-12-23/reel/stills_r2/index.json` (36 frames cut from this plan, `reel/film_r2.json`).
- The plan you score: `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json` (plan_sha e6028c98).
- Locked voice with word times: `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`; lines:
  `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`; beats: `/home/user/alaskaaicarousels/out/2026-12-23/room/beats.json`;
  signed claims: `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json`.
- This look's notes and debate: `/home/user/alaskaaicarousels/out/2026-12-23/room/review/fact-checker_r2.json` and
  `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/debate.json`. First-look panel notes and the director's
  answers, for what was asked to change: `/home/user/alaskaaicarousels/out/2026-12-23/room/review/{naive-viewer,critic-swipe,critic-craft,fact-checker}.json`
  and `/home/user/alaskaaicarousels/out/2026-12-23/room/attempts/2/debate.json`.
- Producer's handoff (what was drawn, label times, preflight estimate): `/home/user/alaskaaicarousels/out/2026-12-23/room/handoff.md`.

Two things to know
- Music: the animatic mix uses blue_feather with `--music-skip 224.151 --music-fade 0.12`, so the track's real ending
  lands on the last frame (the mix reports real_ending true; the drop at 28.08 s is gone). `room/scene_plan.json` still
  says skip 7.86 and "no real ending" only because the room refuses a plan change in this round; judge the music from
  the animatic, and the render will carry the same cue.
- Line 4 at about 20.9 s can be heard as "pours" for "calls" (the take, not the mix). The fact-checker cleared it: the
  burned-in caption reads "because sand and mud calls", SAND AND MUD is on screen from 20.15 s and ABOUT 94% PRECISE from
  21.48 s. Judge the sound-off and words items on what is on screen and heard.

Write (Write tool, this exact path, nothing else)
- `/home/user/alaskaaicarousels/out/2026-12-23/room/review/video-judge_plan_r2.json`: `"judge": "video-judge"`,
  `"stage": "plan"`, `"items"` with every section 8 rubric key as `{"pass": true|false, "evidence": "..."}` (every no
  names its second or plan field), `"hard_checked"` with every hard fail as clear, fail or n/a (n/a only for the
  render-only ones at the plan stage), `"hard_fails"` (each with evidence), and a short `"fix_list"` for the render.

Reply with one line naming the file, the total and any hard fail.

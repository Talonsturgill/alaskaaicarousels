# Brief: critic-swipe, deck Reel room, first look (2026-12-27)

strict: false. Work alone. Read `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 6.1,
6.2, 6.6 and 6.9 (and section 8 for rubric keys), then:

- Stills index (read first; open frames by their absolute `file` paths, 14 full-size 1080x1920 frames):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Scene plan (6 beats, 13 shots): /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Real word times of the locked voice: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
  (/home/user/alaskaaicarousels/out/2026-12-27/room/voice_timing.json is a syllable estimate that runs up to 0.6 s off; the animatic
  animates to the real times, so time your notes against transcript.json)
- Beats: /home/user/alaskaaicarousels/out/2026-12-27/room/beats.json
- Animatic checks (sound and motion measurements): /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.checks.json
- Contact sheet, order and rhythm only, never a size: /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.sheet.jpg

Length: the film runs 35.4 s against the 35.0 s cap; the locked voice is 34.10 s, and the mixer
adds a 0.3 s breath and a 1.0 s tail past the last line. Judge L3 on that, and judge whether the
payoff hold (about 3.6 s on the dated ruler with the blank Federal Register box beside the grant
clock at February 19th, 2027) earns its seconds and loops to frame 0.

Premortem first: nobody watched past second three, why? Never suggest a fix.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/critic-swipe.json

Schema (director_room.py refuses anything else): `{"agent": "critic-swipe", "strict": false,
"premortem": "...", "notes": [{"id": "s1", "rubric": "<id>", "where": "<seconds, shot or plan field>",
"evidence": "...", "note": "..."}]}`. Every note has all of id, rubric, where, evidence, note,
each non-empty. `rubric` is one id only: a playbook id (H2, S2, P4, C1, M1, A7, T4, L3), DN for
slideshow detector item N, FACT, HOUSE, or a section 8 rubric key (hook_test, hook_concrete_noun,
hook_answered, first_change_1_5s, nothing_off_hook, links_but_therefore, stake_line,
no_static_line_over_3s ...). Never a bare word like "hook". A size or detail note names the frame file.

Reply with one short line naming the file and its headline.

# Brief: critic-craft, deck Reel room, first look (2026-12-27)

strict: false. Work alone. Read `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 6.3,
6.4, 6.5, 7 (the slideshow detector) and 9 (F1 to F10), and section 8 for rubric keys, then:

- Stills index (read first; open frames by their absolute `file` paths, 14 full-size 1080x1920 frames):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
- Scene plan (13 shots, 8 compositions, every shot's purpose and camera.angle):
  /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json
- Real word times of the locked voice: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
  (/home/user/alaskaaicarousels/out/2026-12-27/room/voice_timing.json is a syllable estimate up to 0.6 s off; the animatic animates to
  the real times)
- Animatic checks (motion: live median 5.4 percent, opening 7.9 percent): /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.checks.json
- Map declaration (labels from the gazetteer): /home/user/alaskaaicarousels/out/2026-12-27/reel/map.json
- Contact sheet, order and rhythm only, never a size: /home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.sheet.jpg

Length for context: the film is 35.4 s against the 35.0 s cap (voice 34.10 s plus the mixer's
0.3 s breath and 1.0 s tail). The payoff holds about 3.6 s. Note it only where it costs craft.

Go shot by shot: P1, P2, P4, C1, C2, C4 and detector item 2, M1 and detector item 1, three shots in
a row on one angle, adjacent pairs, more than one in four shots ambient only. Premortem first: it
looked like a slideshow with a voice on it, why? Never suggest a fix.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/critic-craft.json

Schema (director_room.py refuses anything else): `{"agent": "critic-craft", "strict": false,
"premortem": "...", "notes": [{"id": "c1", "rubric": "<id>", "where": "<shot, seconds or plan field>",
"evidence": "...", "note": "..."}]}`. Every note has all of id, rubric, where, evidence, note,
each non-empty. `rubric` is one id only: a playbook id (P1, P4, C1, C4, M1, A7, T4, T5 ...), DN for
slideshow detector item N (D1, D2), FACT, HOUSE, or a section 8 rubric key (adds_beyond_words,
no_static_line_over_3s, one_signal_per_word ...). Never a bare word. A type size, edge or detail
note names the frame file it was read from.

Reply with one short line naming the file and its headline.

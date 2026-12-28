# Brief: naive-viewer, deck Reel room, first look (2026-12-27)

You have never heard of this story. Read only these two files, in this order, and nothing else:

1. Stills index (read it first; open frames by the absolute `file` paths it lists, 14 full-size
   1080x1920 frames with their second and the words under them):
   /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json
2. Voice transcript with real word times (seconds from frame 0):
   /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json

You may also open the contact sheet for order and rhythm only (never for a size):
/home/user/alaskaaicarousels/out/2026-12-27/reel/animatic.mp4.sheet.jpg

Do not read the brief, the beats, the scene plan, the claims, the handoff or anything else.

Watch it once in order. Mark by timestamp every moment you were confused and every moment you
stopped caring, then say in one sentence what the film was about (`understood`). Never suggest a fix.

Write your JSON with the Write tool to exactly:
/home/user/alaskaaicarousels/out/2026-12-27/room/panel/naive-viewer.json

Schema (director_room.py refuses anything else): `{"agent": "naive-viewer", "premortem": "...",
"understood": "...", "notes": [{"id": "n1", "rubric": "<id>", "where": "<seconds or frame>",
"evidence": "...", "note": "..."}]}`. `agent` is "naive-viewer". `premortem` is non-empty.
Every note has all of id, rubric, where, evidence, note, each non-empty. `rubric` is one id only:
a playbook id (letter and number, such as H2, S2, P2, P4, C1, M1, T4, L3), DN for slideshow
detector item N, FACT, HOUSE, or a section 8 rubric key (hook_test, first_change_1_5s,
nothing_off_hook, adds_beyond_words, no_static_line_over_3s, stake_line). Never a word like "hook"
or "clarity". A type size or detail note names the frame file it was read from.

Reply with one short line naming the file and its headline.

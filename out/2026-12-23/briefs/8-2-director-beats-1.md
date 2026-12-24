# Director, deck Reel, beats stage. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The room is open and the brief is signed (fact-checker signed C01 to C10, no open flags;
`director_room.py submit 2026-12-23 brief` accepted it). Your stage: write beats.json, the story
broken into five to eight BUT or THEREFORE beats worked backward from the payoff frame
(your agent definition, item 1). One stage, then end.

Read:
- `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s 40, claims C01 to C10 with quotes).
- `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 3, 5, 6, 7 and 8.
- The deck the Reel is cut from: `/home/user/alaskaaicarousels/out/2026-12-23/copy.json` (slide strings and claim_ids) and `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 (deck header, claims index, craft plan). Rendered slides for picture reference: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-01.png` to `slide-09.png`.
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the round and the next step.

Rules that bind this stage: every beat traces_to claim ids in the brief, nothing beyond them; no two
AND THEN links in a row; the deck Reel's review cap is three rounds (THE COST OF A RUN); house copy
rules (no dashes, no colons or semicolons in spoken lines, ordinal dates without the year, "can't",
none of the banned words in config/brand.yaml).

Return ONLY the beats.json object as your final message
(`{"payoff_frame": "...", "beats": [{"beat_id","summary","traces_to","link_to_next"}]}`).
The main session saves it to `/home/user/alaskaaicarousels/out/2026-12-23/room/beats.json` and the
next phase runner submits it with `director_room.py submit 2026-12-23 beats`.

# Brief: director, deck Reel room, first-look debate answers, edition 2026-12-24 (lane deck)

START ONLY AFTER the room-moderator (brief `6-room-room-moderator-1.md`) has returned and its reply is saved
to `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/moderated.json`.

You are `director` (`.claude/agents/director.md`). Checkout `/home/user/alaskaaicarousels`. This is step 4 of
your agent file: answer every merged item of debate round 0 with `accept` plus the change, `reject` plus a
reason, or `counter` plus the change. A fact flag is fixed, never rejected. Kill a shot or a beat when that is
the honest fix. You do not render, voice, post or touch git; Bash is for `scripts/scene_plan.py validate` and
`scripts/reel_voice.py --lint` only. A producer applies your changes after `submit debate`, so every `change`
must be concrete enough to build: shot id, plan field, word it lands on, what the frame shows.

## Read, by path (never a folder)
1. `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 3, 5, 6, 7, 8 (the judge's 27 items and
   hard fails; the judge scores the revised plan next, bar 85 with no hard fail).
2. The merged list: `/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/moderated.json`.
3. The notes behind it: `/home/user/alaskaaicarousels/out/2026-12-24/room/notes/round-0/naive-viewer.json`,
   `.../round-0/critic-swipe.json`, `.../round-0/critic-craft.json`, `.../round-0/fact-checker.json`.
4. The build's handoff (what each shot is, the track, the deck_reel tail rule, open refusals):
   `/home/user/alaskaaicarousels/out/2026-12-24/room/handoff.md`.
5. Plan and timing: `/home/user/alaskaaicarousels/out/2026-12-24/room/scene_plan.json` (plan_sha 25255fac...),
   `/home/user/alaskaaicarousels/out/2026-12-24/room/voice_timing.json` (34.57 s, 160.4 wpm),
   `/home/user/alaskaaicarousels/out/2026-12-24/room/narration.json` (signed, lines_sha256 6c59a0b9...).
6. Stills index (read sizes off full frames only): `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json`;
   contact sheet for order only: `/home/user/alaskaaicarousels/out/2026-12-24/film/animatic.mp4.sheet.jpg`;
   measured checks: `/home/user/alaskaaicarousels/out/2026-12-24/room/animatic.json`.
7. Track and cuts: `/home/user/alaskaaicarousels/out/2026-12-24/film/music.json`,
   `/home/user/alaskaaicarousels/out/2026-12-24/film/cuts.json`.
8. Facts and map: `/home/user/alaskaaicarousels/out/2026-12-24/film/claims_film.json`,
   `/home/user/alaskaaicarousels/out/2026-12-24/film/map.json`.
9. The plan generator, only to know what is buildable: `/home/user/alaskaaicarousels/out/2026-12-24/film/gen_plan.py`.

## Constraints (every answer holds them)
1. Only 3 Gemini voice takes remain for the whole run (57 of 60 spent). No spoken word changes unless a fact
   flag forces it, and none of the five flags does (all five are picture or plan strings). Answer spoken-word
   notes (FERC said as one word, "in" heard as "and", "Forland", the "But" and "So" links) in the picture.
   Never `revoice`.
2. The final render lays `silent_partner_vhs`, the track the cuts were snapped to, not the animatic's
   `blue_feather`. Say so in the work order so the producer's final mix is checked against `music.json`.
3. Protected fact fixes, all accepted: the line 5 caption chunk reads 7.7 miles for as long as "miles" shows
   (never a number split from its unit); the s3-b caption reads "about 2 miles" offshore; the pipelines read
   "would be reused" (planned, never past tense "REUSED"); proposition and hook_question read "up to thirty";
   the 2 mile ring is drawn in map units so it stays a true 2 mile radius through the push, checked with
   `scripts/geo_check.py`, and the voice's WEST Foreland is the one the ring and label name; the picture shows
   three subsea plus three onshore lines, six in all, so it never counts three against a voice counting six.
4. The film ends at or under the length cap: L3, 35.0 s. Today it is 35.9 s (34.57 s of voice plus the 1.33 s
   tail deck_reel's film mix needs: it ends lines at total minus 1.0 s and gives the last line seconds plus
   0.3). Name the route to 35.0 s or less that spends zero Gemini takes and keeps A11 (160 to 185 wpm) and
   pace_pause (the 0.6 s pause before the last line stays at 0.53 s or more), for example tightening silence
   inside the already-paid takes. Say exactly which seconds are cut and who re-measures them.
5. A9 is a hard fail to fix: the last 2 s must hold `silent_partner_vhs`'s real ending, never a fade of a
   running section (`music.real_ending` is false today, skip_s 17.16, fade_s 2.72). Name the change (for
   example the skip that lands the track's real end on the last frame) and that the cuts are re-snapped to
   the new grid, keeping edits on downbeats (A10 bar 70 percent).
6. House rules on every string you write into the plan: no dashes, no semicolons, no emojis, straight quotes,
   "can't" never "cannot", dates as "January 15th", none of the banned words in `config/brand.yaml`.

## Output
You have no Write tool. Your final reply is two parts and nothing else:
PART 1, the debate JSON (no code fence), which the main session saves byte for byte to
`/home/user/alaskaaicarousels/out/2026-12-24/room/panel/look-1/debate.json` and submits with
`python3 scripts/director_room.py submit 2026-12-24 debate out/2026-12-24/room/panel/look-1/debate.json`:

{"moderator": "room-moderator", "director": "director",
 "merged": [{"note_ids": ["role:id", ...], "response": "accept|reject|counter", "change": "...", "reason": "..."}],
 "dropped": [ ...the moderator's dropped list, unchanged... ],
 "decision_log": ["killed ...", "changed ...", "kept ..."],
 "work_order": [{"shot": "s5-a", "field": "caption_chunk", "do": "...", "check": "..."}],
 "length_route": "...", "music_route": "..."}

Every one of the 51 ids appears exactly once across `merged` and `dropped`, spelled `role:id` as in the notes
files. `change` is filled for every accept and counter, `reason` for every reject.
PART 2, one line per file the producer must change (gen_plan.py, a custom V143 shot, music.json, cuts.json,
voice timing), saying what changes.

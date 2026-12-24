# Brief: producer, ROUND 1 ANIMATIC rebuild, deck Reel 2026-12-22 (No.142)

Agent type: velocity-producer, working the DECK lane (`--lane deck` everywhere, never `--lane velocity`).
Repo: /home/user/alaskaaicarousels. Your stage: rebuild the animatic from the room's REVISED plan and get
`director_room.py submit 2026-12-22 animatic ...` accepted (room moves from `animatic` to `room`). Then
update `out/2026-12-22/room/handoff.md` and end. You do NOT render the final film, run `cut`, make the
pin, publish, commit or push.

## State (locked, do not change)
- `python3 scripts/director_room.py status 2026-12-22` says round `animatic`, attempt 2, revoices 1.
- Voice RE-LOCKED after the f1 fact fix: `out/2026-12-22/room/voice_timing.json` (voice_sha 92a2a5c1...,
  29.5 s to the end of line 5, pause 0.6 s before line 5), `out/2026-12-22/room/narration.json`,
  takes `out/2026-12-22/room/takes_result.json`. New line 1 (take 6.34 s, cached
  `.tmp/reel-voice/15a2100e8d0e529284dc.wav`): "Seal survey drones fly sixty to one hundred twenty
  meters up, helping Hilcorp's ice road crews avoid seals." Lines 2 to 5 unchanged. Never change a line.
- Plan SUBMITTED: `out/2026-12-22/room/scene_plan.json` (plan_sha 33236e03..., 16 shots, length 31.39 s),
  the director's round 1 plan re-snapped to the real voice. `scene_plan.py validate` PASS 0 hard 0 notes;
  `film_preflight.py` 92/92 pass (lost only links_but_therefore and pace_pause, both the locked voice).
  Music LOGGED and re-cut for 31.39 s: `bathed_in_the_light`, 80 bpm, skip_s 5.06, drop 10.5 s, beats and
  downbeats in `plan.music`; 12 of 15 cuts on a beat. Do not re-run `video_kit.py music` or `snap`.
- Gemini: 16 of 18 paid takes spent for this post. Every line is cached, so voice costs nothing. Spend
  ZERO paid takes. If anything exits 5 or tries to voice a line fresh, stop and say so in handoff.md.

## Read (only what the build needs)
- `knowledge/PRODUCER_KIT.md` sections 1, 2, 5 and 6. Never open the tools' source (a hook refuses it).
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture", and THE AI TELLS in `prompts/velocity_routine.md`.
- `out/2026-12-22/room/scene_plan.json`, every shot (sees, action, characters, pose_swaps, labels,
  camera, sound). Timings are final: render them as written.
- `out/2026-12-22/room/review/debate.json` (the 31 answers; each accept and counter names its change).
- `out/2026-12-22/room/handoff.md` (your round 0 build: kit.json, custom `D142Film.tsx`, map.json,
  the length note) and `out/2026-12-22/claims.json` (facts only from here).
- `out/2026-12-22/storyboard.md` for the deck's world only, READ ONLY.

## Every fix debate.json names must be in the picture (check each in the stills)
1. NO MAP INSET anywhere: no Alaska outline, pin or BEAUFORT SEA label (f2, s9, c14, c16). Remove it from
   kit.json and D142Film.tsx; `room/film/map.json` no longer applies.
2. Survey passes in s3a to s3c are PLAIN shadow blue bands of light, no vehicle and NO DRONE ICON (f3).
3. Gold ONLY on the 50 m ring, the 150 m ring and the marker stake top. Grader cab is ink and steel,
   the ILLUSTRATION tag is ink on a white plate (c19).
4. Key numbers 60 M, 120 M, 50 M and 150 M drawn with 96 px digits; ILLUSTRATION tag 48 px, top left
   inside the safe zone (c17). 60 M lands on "sixty", 120 M on "one" of "one hundred twenty" (n2).
5. Every label (COMMISSION ASKED, EVERY 3 DAYS, NMFS FEDERAL RULE, NMFS SAID NO, SUSPECTED LAIR, 60 M,
   120 M, 50 M, 150 M) inside x 120 to 900 and y 240 to 1248. KEPT WEEKLY is cut (c16).
6. Every acting subject between y 280 and 980; the caption band y 1000 to 1240 stays clear (s3, c18).
7. Every sfx at gain_db -26 (plan `sound` entries); keep the plan's sfx timings.
8. The rest, shot by shot as the plan writes it: frame 0 steep high angle in the payoff palette with the
   drone, seal by its hole and crew pickup (s11, s1, s2); s2a drone upper right y 320, operator head snap
   and thumbs (c1); s2c observer lean in and finger lift on "watches" (c2); new s2d pov feed with the
   fingertip (c3); week strip overhead, low oblique at ice height, overhead (c6, c8); s3a sweeps draw on
   "called" (c4); s3c day four and seven sweeps go out on "weekly" (c5, s7); s3d high key drift cutaway
   with the curled seal and NMFS SAID NO on "turned" (c15, n5); cast cards: observer red beanie, pale grey
   parka, no ruff; operator dark blue parka with fur ruff (c13); s4b grader approach, ring on "50", brake
   on "away" (c12); s5a real crane from ice height, stake and lair visible from its first frame, grader
   swings on "rerouted" (c9, c10, n7, c11); s5b payoff held 4.2 s, last frame loops to frame 0 (s10, s11);
   vehicles at true scale against the rings (n6). No drone shadow. Never AI or software finding a seal.

## Build (work folder `out/2026-12-22/room/film/`, round 1 outputs under `out/2026-12-22/room/film/r1/`)
1. Engine READ ONLY at `out/velocity/engine/video-engine` (npm ci done). Update `kit.json` and
   `custom/D142Film.tsx`, then `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-22/room/film/custom`.
2. `python3 scripts/video_kit.py prep --plan out/2026-12-22/room/scene_plan.json --kit out/2026-12-22/room/film/kit.json --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/r1/film.json`
3. Stills of every shot's action peak with `video_kit.py still ... --out out/2026-12-22/room/film/r1/stills_check`;
   check each against the list above, the craft list and THE AI TELLS; fix and re-still. Type at least
   28 px on 1080 x 1920.
4. `video_kit.py render --engine ... --film out/2026-12-22/room/film/r1/film.json --out out/2026-12-22/room/film/r1/silent.mp4`
5. `python3 scripts/video_kit.py voice --film out/2026-12-22/room/film/r1/film.json --silent out/2026-12-22/room/film/r1/silent.mp4 --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/r1/animatic.mp4 --lane deck --edition 2026-12-22`
   with `--no-log` OFF on purpose (with it deck_reel picks a different track than the plan's grid;
   without it the log answers "kept").
6. `python3 scripts/film_preflight.py --plan out/2026-12-22/room/scene_plan.json --timing out/2026-12-22/room/voice_timing.json --narration out/2026-12-22/room/narration.json --claims out/2026-12-22/claims.json --animatic out/2026-12-22/room/film/r1/animatic.mp4`
   (must stay at 92 with no hard fail; fix picture issues), then
   `python3 scripts/director_room.py submit 2026-12-22 animatic out/2026-12-22/room/film/r1/animatic.mp4 --stem out/2026-12-22/room/film/r1/animatic.mp4.voice.flac`
   (use the stem deck_reel actually wrote). A refusal is a fix list.
7. For the reviewers: `python3 scripts/motion_check.py out/2026-12-22/room/film/r1/animatic.mp4 --kind film --sheet out/2026-12-22/room/film/r1/animatic.sheet.jpg --no-record`
   (`--sheet` takes a path argument), and full-size frames every 0.5 s (frames 0, 15, 30, ... to the
   last) with `video_kit.py still ... --out out/2026-12-22/room/film/r1/stills` so that
   `out/2026-12-22/room/film/r1/stills/index.json` exists with the words under each frame. The next
   briefs name exactly these paths.

If a kit gate refuses the plan itself, change only what the gate names in `room/scene_plan.json`, keep
`scene_plan.py validate` clean and the preflight at 92, and report it (the room is at round `animatic`,
so `submit plan` is refused there: write the change into handoff.md for the next runner). Never alter
spoken words, never add a fact not in claims.json.

## Hard calls on screen
- C05: "60 M" / "120 M" with no reference surface; never "above the ice" or "above the seals".
- C16: the Commission asked for every three days, NMFS kept weekly; nothing says "impracticable".
- A trained operator flies, a dedicated observer watches. No box, tag or overlay on a seal. Never 69.
  The den is "lair" on screen. The drone is an option, never "required".
- House: no dashes, no emojis, straight quotes, "can't", no "gap", "matters" or "pattern".

Never publish, commit, push, or touch any model setting or cron-owned ledger. Report at most ten lines:
the animatic path, the submit result, preflight estimate, the stills index path, the sheet path, Gemini
takes spent (must still be 16), and the handoff path.

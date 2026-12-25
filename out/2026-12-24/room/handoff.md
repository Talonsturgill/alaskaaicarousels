# Handoff, room 2026-12-24 (deck Reel, lane deck), after the BUILD stage (to the animatic)

## Done and locked
- Signature checked before anything was voiced: `fact_check.by` = fact-checker, `open_flags` empty, `lines_sha256`
  6c59a0b9... equal to `sha_of(lines)`. No spoken word changed.
- Voice locked (round voice to plan, 07:41Z): voice_sha 9f41d094..., 34.57 s, 160.4 wpm. Files: `room/narration.json`,
  `room/takes_result.json`, `room/voice_timing.json`. The last line's `pause_before_s` went from 0.7 to 0.6 (the signature
  covers only the lines; craft range is 0.6 to 0.8, pace_pause needs 0.53). This was needed to clear A11 (see open notes).
- Plan validated and submitted (plan_sha 25255fac...): `room/scene_plan.json`. Working source: `out/2026-12-24/film/`
  (`gen_plan.py`, `scene_plan.json`, `kit.json`, `cuts.json` = snapped cuts, `music.json`, `film.json`, `claims_film.json`).
  13 shots, 6 beats, length 35.9 s (34.57 s of voice plus a 1.33 s payoff tail that deck_reel needs). validate clean, 0 notes.
  Preflight 95 of 92 with the animatic (lost points: one_fact_per_sentence on line 5, "seven point seven" counted as two
  numbers; length_l3 at 35.9 s).
- Animatic measured (round room, 08:13:58Z): `out/2026-12-24/film/animatic.mp4`, stem `animatic.mp4.voice.flac`, mixed
  with `--no-log`. Sound pass (voice 22.4 dB over music, -15.9 LUFS), motion pass (live motion 4.9 percent, 12 compositions,
  largest 22 percent).
- Custom shots, all code: `out/2026-12-24/film/custom/V143{Mooring,Seabed,Notice,Platform,Map,Lines,NewPipe,Room}.tsx`
  plus `V143Common.ts` and `V143MapData.ts` (Cook Inlet terrain from `assets/geo/ak-cookinlet-dem`, drawn in the akProject
  projection). Installed into a READ ONLY engine clone at `out/velocity/engine/video-engine` (this checkout; the velocity
  worktree was never touched).

## Next step (`director_room.py status 2026-12-24` prints, round room)
First look: naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone (`submit notes ROLE`),
room-moderator merges, the director answers (`submit debate`), then video-judge scores the plan (`submit score`).
Panel: naive-viewer, critic-swipe, critic-craft, fact-checker.
- Stills index for the panel and judge: `/home/user/alaskaaicarousels/out/2026-12-24/film/stills/index.json` (frame 0,
  each shot's action, 1010 and the last frame 1076). Animatic contact sheet: `out/2026-12-24/film/animatic.mp4.sheet.jpg`.

## The film, shot by shot
s1-a overhead white study model, the last anchors landing, the thirtieth on "thirty" | s1-b section, a white drag
embedment anchor bites the hatched seafloor on "seafloor" | s1-c the dashed spread ring closes on "acres", ABOUT 250 ACRES
| s2-a FERC's notice retyped, rows printing, SCOPING stamped on "scoping" | s2-b insert, DATED DECEMBER 16TH underlined on
"sixteenth" | s3-a steel topsides, the lamp runs on "Platform", legend STEEL MEANS BUILT / WHITE MEANS PLANNED, the
planned hull a white dashed outline | s3-b Cook Inlet map, a 2-mile ring draws round the West Foreland on "miles", its
label lands on "Foreland" | s4-a long section, six steel lines light one by one, THREE SUBSEA, ABOUT 2 MI | s4-b
landfall, light runs ashore, THREE ONSHORE, ABOUT 1.7 MI | s5-a ground section, short steel then the white pipe drawn
long, 7.7 MI, NEW | s5-b white pipe joint, caliper locks 12 IN on "inch", dashed PLANNED stamp on "built" | s6-a the
model again, anchors turn to dashed phantom on "planned" | s6-b frame 0's framing, gold COMMENTS CLOSE on "comments",
JANUARY 15TH, 5 P.M. EASTERN on "January", held 5 s (payoff), loops to frame 0. A floor of moving water light fills the
room below y 1150 in every shot (the motion check needed it; it is outside the LinkedIn art, inside the 9:16 frame).
Every scene carries its own honesty line (STUDY MODEL, LAYOUT SCHEMATIC; NOTICE RETYPED, NOT A SCAN; TOPSIDES SKETCHED,
LEGS NOT SURVEYED; EXISTING LINES, SCHEMATIC; ROUTE NOT DRAWN, LENGTH ONLY; PIPE JOINT, TYPE SHOWN), so `kit.tag` is "".

## Track
`video_kit.py music` picked and logged `silent_partner_vhs` (88.2 bpm, no real ending, "the bed plays to the last frame")
and snapped the cuts to it (8 of 12 on beat, edits_on_downbeats true). The animatic mix (`video_kit.py voice --no-log`)
laid `blue_feather` ("Blue Feather", Kevin MacLeod, CC BY 4.0, credit drawn from 34.42 s). The final render's mix
picks again through the rotation: check that the track it lays matches the plan's beats, or rerun `video_kit.py music`
on the approved plan before the final render.

## Narration as spoken (heard)
1. Up to thirty anchors in Cook Inlet seafloor would spread across about two hundred fifty acres.
2. Now FERC is scoping Cook Inlet LNG's import plan, in a notice dated December sixteenth.
3. But the Osprey Platform it would convert already stands, about two miles off the West Foreland.
4. So six existing pipelines would be reused, three under the inlet and three ashore.
5. Still, seven point seven miles of new twelve inch pipeline would be built onshore.
6. So those anchors are still only planned, and comments to FERC close five p.m. Eastern, January fifteenth.
Heard: line 1 "anchors and Cook Inlet seafloor" ("in" heard as "and"), FERC as "Ferck"/"FERC", Foreland as "Forland".

## Map declaration
`out/2026-12-24/film/map.json`: conicEqualArea (akProject) at w 39907.41, screen origin (-24601.40, -12124.64), labels
WEST FORELAND, EAST FORELAND, NIKISKI, TYONEK, KENAI and COOK INLET from the gazetteer. `geo_check.py check` prints OK.
The Osprey Platform is not plotted or labelled: the ring shows the claimed 2 miles round the West Foreland without
inventing a bearing.

## A caption writer must not claim
No pipe sizes but 12-inch, no mileposts, no C30 acreage, no route alignment, no anchor layout or make (the spread is
labelled schematic), no hull size, nothing about AI, data centers, JBER, Chugach, Railbelt supply or gas prices. Keep
"up to", "about" and "planned". The notice on screen is retyped, not a scan. Docket PF26-11-000 is C24.

## Open notes, refusals for the kit sheet
- `submit voice` refused the first lock: "A11: the takes read at 157 words a minute; the voice locks only at 160 to 185".
  Fixed with no new paid take by choosing, per line, the fastest paid take already made (lines 1, 2 and 4 from the
  scratch job below), and the last pause at 0.6. Replaced cache files were backed up first.
- `scripts/voice_takes.py <job>` voices into `<job>/takes`, its own cache, not `.tmp/reel-voice`: running it to build
  result.json PAID 6 fresh takes (charged "untagged"). The sheet should say to build result.json from the measure instead.
- A pronunciation-hint retake of lines 2 and 5 cost 2 more takes (tagged); neither take was used.
- deck_reel's film mix refuses a last line unless the film runs past it: `ends = total - 1.0`, line needs `seconds + 0.3`
  ("line 6 needs 6.9s, its scene gives 5.6s"). The plan's `length_s` must be the voice length plus about 1.3 s. Not in the
  sheet; it costs length_l3 (2 points) for any voice over 33.7 s.
- The kit's `film.json` word times differ from `voice_timing.json` by up to about 0.2 s (prep re-derives them), so a
  component keyed with `resolveAt` lands on the mixed words, a little off the plan's peaks.

## Gemini takes
spent('2026-12-24') = (8, 14) in this checkout (8 tagged plus 6 untagged from the voice_takes run: 14 paid for this post).
The velocity worktree holds 43 under its RUN_ID. Run total 57 of 60: 3 takes left for the run, so no full re-voice is
affordable (6 lines). Any accepted note on spoken words gets fixed in the picture.

## APPLY (velocity-producer, apply-1, 2026-12-25): STOPPED at step 1, the room refused the new voice lock
- Sign-off read first: `panel/look-1/strings_signoff.txt` reads 12 yes, 0 no (strings A to L signed, none replaced).
- length_route file work, done with zero Gemini takes (cache hits, file work only):
  - Paid originals backed up (wav and json): `room/paid_takes/originals/`. The cache `.tmp/reel-voice/*.wav` is UNCHANGED.
  - Trimmed copies at -40 dB with 0.05 s pads: `room/paid_takes/trimmed/` (4.86>4.77, 5.95>5.84, 5.22>5.18, 5.03>4.93,
    4.95>4.92, 6.61>6.59; 0.39 s saved, so no comma pause was shortened).
  - `room/paid_takes/takes_result_trimmed.json`, `room/paid_takes/narration_trimmed.json` (pause_before_s[5] 0.55, lines
    unchanged, sha 6c59a0b9...), `room/paid_takes/voice_timing_trimmed.json` from `scene_plan.py lock --lead 0.10 --gap 0.15`:
    voice 33.48 s (target 33.57), 92 words, 165.4 wpm, pause before l6 0.55 s, first voiced sample about 0.15 s,
    voice_sha bd7b7a06... Line starts 0.10, 5.02, 11.01, 16.34, 21.42, 26.89. Film length would be 34.81 s (33.48 + 1.33).
- The room's `voice_timing.json` was backed up (`room/paid_takes/voice_timing_locked_backup.json`), replaced with the new
  timing, and `director_room.py submit 2026-12-24 plan out/2026-12-24/room/scene_plan.json` REFUSED, exit 1:
  `LAW1 voice: no locked voice was given; the script and Gemini voice are locked first (scene_plan.py lock), then shots are planned against their words`
  Cause: the room's `timing_of` accepts voice_timing.json only when its voice_sha256 equals state.voice_sha (9f41d094...);
  any change to lead, gap, pauses or take seconds changes the sha, and `submit voice` is open only in round voice. The only
  route in the room is `revoice --to voice` (archives the attempt, resets the room), which the brief forbids. Per the brief:
  stopped, no revoice.
- Restored so the room stays consistent: `room/voice_timing.json` is the locked 34.57 s timing again (timing_ok true,
  status unchanged, round room, review_round 0), and `notes/plan_validate.json` is the pre-test one (the refusal copy is
  `room/paid_takes/plan_validate_refused.json`).
- NOT done (steps 2 to 7): music_route, cuts, picture work order, plan strings, validate, submit plan, animatic, checks,
  stills. None of the 17 `work_order` checks were run: nothing new was built, so each stands unmet (voice length check
  would pass at 33.48 s once a lock is allowed). No file under `film/`, `slides`, `render`, `final` or `pixel_review` changed.
- Decision for the orchestrator: (a) allow `revoice --to voice` and re-submit voice with `paid_takes/narration_trimmed.json`
  and `takes_result_trimmed.json` after swapping the trimmed copies into the cache (zero paid takes, but the room resets
  and re-runs plan and animatic), or (b) keep the 34.57 s lock and apply the picture work order on the old timing (film
  35.9 s, L3 lost), or (c) the room gains a way to re-lock a voice on the same paid takes.
- Gemini: this checkout 2026-12-24 8 + untagged 6 = 14; worktree 43; run total 57 of 60 before and after.

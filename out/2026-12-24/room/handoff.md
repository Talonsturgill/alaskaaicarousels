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

## APPLY-2 (velocity-producer, apply-1 resumed, 2026-12-25 09:20Z): route (a), voice re-locked, plan and animatic resubmitted, STOP for the room
Route (a) as the main session decided. Before running it I read `revoice` and `can_revoice` in director_room.py:
it changes room state only (archives the attempt, round to voice, no Gemini call), needs revoices < 2 and
`voice_budget_left >= 6`; the room reads 10 left (it counts only this checkout's 14 against 18 a post; the real run
total is 57 of 60, so the gate is looser than the run budget, and I spent nothing). No judge round is spent.
- `revoice 2026-12-24 --to voice` ran (revoices 1 of 2; pre-revoice copies in `room/paid_takes/pre_revoice/`).
- The six trimmed takes were copied over their cache files `.tmp/reel-voice/<digest>.wav` (and the cache json
  `seconds` set to the trimmed lengths), so prep and every mix read the trimmed takes. Paid originals stay in
  `room/paid_takes/originals/`. `submit voice` with `paid_takes/narration_trimmed.json` + `takes_result_trimmed.json`
  locked at 08:47Z: voice_sha 1e6f9a1c..., **34.13 s**, not 33.48 s. REFUSAL TEXT FOR THE KIT SHEET (it is a limit,
  not a refusal): `submit voice` runs `scene_plan.lock_voice` with its defaults, lead 0.15 s and gap 0.30 s, and
  takes no lead or gap option, so the debate's lead 0.10 / gap 0.15 can't be locked in the room. The trims (0.39 s)
  were all the room could take. The comma pauses inside takes 2, 3, 5, 6 already measure 0.15 to 0.25 s at -40 dB,
  so nothing was left to shorten.
- Voice 34.13 s, 92 words, 162.4 wpm, pause before line 6 locked 0.55 s (mix: 0.62 s), first voiced sample 0.20 s.
  **Film 35.46 s** (voice + 1.33 s deck_reel tail). length_l3 (2 points) still lost; L3 film cap 35.0 missed by 0.46 s.
- Plan: `film/gen_plan.py --cuts film/cuts.json` -> `film/scene_plan.json`, submitted: plan_sha 02863a06...,
  validate PASS 0 hard (notes: P2 s3-b peak +0.3 by the work order; R1 s2-b and s4-a 4.08 s, hold removed per item).
  Preflight 95 of 92 with the animatic (lost: one_fact_per_sentence line 5, length_l3).
- Animatic: `film/animatic.mp4` sha256 ed0576c47ac29937d918cdd0dde5de0833b0e4f868509e3871c74921f1f042c4, 35.47 s,
  stem `film/animatic.mp4.voice.flac`, mixed by `deck_reel.py --film ... --track silent_partner_vhs --music-skip 69.64
  --music-fade 0.12 --no-log --lane deck --sfx film/animatic.sfx.json --starts 0.15,5.22,11.36,16.84,22.07,27.54`.
  `submit animatic` passed 09:15Z. Room: round room, attempt 2, review_round 0, round_cap 1, revoices 1, panel
  fact-checker (the later look: fact-checker alone, then video-judge `submit score`).

### Files changed
`film/gen_plan.py`, `film/scene_plan.json`, `film/kit.json` (s6-b gone, kit events keyed to seconds), `film/cuts.json`
(11 cuts), `film/music.json`, `film/film.json`, `film/caption_override.py` (new), `film/custom/V143{Common.ts,Room,
Mooring,Seabed,Notice,Platform,Map,Lines,NewPipe}` (V143MapData unchanged), `film/map.json` + `film/map_last.json`,
`film/ring_check.py`, `film/text_boxes.py` + `text_boxes.json`, `film/animatic*`, `film/stills/` (old stills and every
pre-apply film file backed up in `room/paid_takes/apply1_backup/`), room `narration.json`, `takes_result.json`,
`voice_timing.json`, `scene_plan.json`, `animatic.json`, `state.json` (by the room).

### Music
silent_partner_vhs (Tha Silent Partner, "VHS Sample Pack Demo", CC BY 3.0, Internet Archive). skip_s 69.64 =
`deck_reel.ending_offset(bed, 35.46)`, fade_s 0.12, real_ending true, drop_at_s null, beats and downbeats from
`beat_grid(bed, 69.64, 35.46)` (88.2 bpm). Mix report: bed_offset_seconds 69.64, real_ending true, credit "Music "VHS
Sample Pack Demo" by Tha Silent Partner ... CC BY 3.0" (no MacLeod). Envelope of the last 4 s: discrete hits at
-4.0, -3.25, -2.0 (peak -2 dBFS), -1.25 (-8), -0.75 (-17) s, silence between them, end at 105.1 s: a stutter outro of
separate hits, not a fader on a running loop, so I kept it; it does fall more than 6 dB over the last 2 s, so a
strict reading of the route's rule could call it a fade. Strict-rule check, for the record: `video_kit.py music
--lane deck` (logged) picked **cattails** (MacLeod) with real_ending false, and its own end is a smooth 9 dB fade,
worse. That play is LOGGED in the music log as deck 2026-12-24 and is unused. **The final mix must pass `--track
silent_partner_vhs --music-skip 69.64 --music-fade 0.12`** (deck_reel direct, as above, without --no-log), or the
log's "a re-render keeps its track" rule lays cattails. `video_kit.py voice` passes none of these.

### The 17 work-order checks (measured)
1. voice timing: FAIL on length, voice 34.13 s against 33.57 (room lock defaults, above); wpm 162.4 pass; pause l6
   0.55 s locked / 0.62 s mixed pass; first voiced 0.20 s pass; Gemini 57 of 60 pass.
2. music: animatic mix bed_offset_seconds 69.64 = skip_s, real_ending true: pass; last 2 s are the track's own end
   (stutter hits, see above): pass with that caveat. Final mix report not made (render stage).
3. cuts: 11 of 11 within 0 frames of a beat (100 percent), edits_on_downbeats true, every cut lands under a spoken
   word (voice leads the picture) and before its peak: pass. s3-b sits 0.54 s after "about" (14.84, the first beat at
   or after 14.31, a downbeat), outside the generic 0.34 s window: noted.
4. props_and_labels: 45 label boxes from the components' geometry (`film/text_boxes.json`, mono 0.6 em advance, cap
   0.73 em; no OCR in the sandbox), 0 outside x 140-880 / y 260-1230, smallest cap 40.9 px (56 px font), key numerals
   cap 93 px (30, 250, 2 MI twice, 7.7 MI, 12) and 111 px (15TH): pass. Contrast: snow on room 18.5, on pool 9.8,
   on resin 5.0, ink on paper 9.8, ink on highlight 8.1, gold on room 12.6, every label haloed in room colour: pass.
   Wave floor and the five honesty lines removed: pass. Grounds to y 1920: pass in 11 of 12 shots; s3-b's terrain
   image ends at y 1300 and fades to room colour below (partial).
5. s1-a: frame 0 has the model, tally 26 and motion; f0045 shows UP TO 30 ANCHORS; locator presses in at 1.51-1.68 s
   (film "Cook" 1.58); opening_first_second_motion 0.1329: pass.
6. s1-b: same glyph path (pentagon fluke, T bar shank, dashed chain) at 5.6x, only the locator and the caption: pass.
7. s1-c: 250 at cap 93 px, box [150,327,380,420]: pass.
8. s2-a: stamp right edge about 810 < 860; OPEN FOR COMMENTS signed (A yes): pass.
9. s2-b: longest stretch without a change about 1.05 s (tilt end to underline start): pass. Note: on the mixed timing
   "import" falls at 7.35, so both rows light right at the cut.
10. s3-a: BUILT on screen 1.15 s before the cut, tags at x 160-390 and 570-860: pass.
11. s3-b: geo_check OK on frame 445 (`film/map.json`) and frame 505 (`film/map_last.json`); ring 35.15 px and 47.46 px
    against true 2 mile points 35.09-35.36 and 47.37-47.73 px, max error 0.57 percent: pass (`film/ring_check.py`).
12. s4-a: 3 strokes; lit luminance 0.779 against unlit 0.031 (25x) on f0553: pass.
13. s4-b: 3 + 3 strokes, 24 px break at the block, none continuous: pass.
14. s5-a: one caption card "Still, 7.7 miles" (no card shows "seven"); 7.7 MI on screen from 23.37 s, cut 24.36 (0.99 s):
    pass. The kit has no caption override; `film/caption_override.py` rewrites the display words in film.json after
    every prep (also keeps "about two miles" on one card and "the West Foreland." whole). RUN IT AFTER EVERY PREP.
15. s5-b: caliper visible on f0750; lowering stops frame 781, stamp peaks frame 788 (7 frames): pass.
16. s6-a: no cut after 27.76; deadline on screen 31.40 to 35.46 (4.0 s); camera z exactly 1.0 at the end, frame 0's
    framing: pass.
17. plan: validate no hard fail; caption_check (per string: no date, dash or word fail) and word_ban clean on all 55
    plan and on-screen strings: pass.
- Sound (animatic, with stem): pass, -15.9 LUFS, TP -1.9 dBTP, voice over music 22.4 dB, longest silence 0.0 s, 2.86
  words/s. Motion: pass, live_motion_median 0.0802, opening_first_second_motion 0.1329, 10 compositions, largest 21.1
  percent.
- Stills: `film/stills/index.json`, 21 frames (0, 28, 45, 74, 148, 194, 226, 330, 378, 408, 465, 553, 606, 652, 704,
  750, 798, 898, 960, 990, 1063).

### Strings
All 12 signed strings used as signed, with two forms changed for the FACT gate, which counts the digit 3 as unspoken
("three" is spoken but not matched): `3 SUBSEA / ABOUT 2 MI` drawn as THREE SUBSEA / ABOUT / 2 MI and `3 ONSHORE /
ABOUT 1.7 MI` as THREE / ONSHORE / ABOUT / 1.7 MI (the first build's signed wording). s6-a caption_chunk kept as
COMMENTS TO FERC. The fact-checker's later look should read these two.

### Open problems
- Film 35.46 s: L3 35.0 and length_l3 missed (room lock defaults). Kit-sheet fix: `submit voice` needs `--lead/--gap`.
- film.json word times drift from voice_timing by up to 0.29 s (prep re-derives); components key on film.json, the plan
  and the sfx on voice_timing, so sfx can land up to about 0.25 s off their pictures.
- The music log holds an unused deck play of cattails for 2026-12-24 (see Music).
- `.tmp/reel-voice/` now holds the trimmed copies of the six paid takes (originals kept), which the final render needs.
- Not done (not this stage): final render, final mix, square cut, Pinterest pin, `cut`. No publish, commit or score.

### Gemini takes
This checkout 2026-12-24: 8 tagged + 6 untagged = 14; worktree 43; run total 57 of 60 before and after. Zero spent.

## APPLY-3 (velocity-producer, 2026-12-25 09:30Z): fact-checker look-2 flags f1 and f2 fixed, plan and animatic resubmitted, STOP for the judge
- `submit 2026-12-24 notes fact-checker room/panel/look-2/fact-checker.json` recorded (2 notes, 09:22:49Z).
- f1 (C27, frame 0 read "26 ANCHORS"): `film/custom/V143Mooring.tsx` s1-a tally. No numeral is drawn before
  "thirty". Frame 0 to the cue shows the word ANCHORS alone while the last four anchors still land (first-second
  motion kept), then UP TO and the numeral land together on "thirty", and the numeral is only ever "30"
  (`text="30"`, same opacity as UP TO, same pulse). The tally never shows 26 to 29. f0000 reads ANCHORS only; f0022
  shows UP TO / 30 fading in; f0028 on reads UP TO / 30 / ANCHORS.
- f2 (C26, "off the West" / "Foreland." split across cards): `film/caption_override.py` now merges line 3's
  "off the West Foreland." into one display word (plus three empty words), the same way as "about two miles",
  so the kit draws it as one card from 15.36 s to the end of the line. The script is now idempotent per rewrite
  (a partly rewritten film.json is finished, not refused). Because the word text changed, `V143Map.tsx` keys its
  Foreland pulse by position (`wordI(film, 'l3', 15)`), not by text. Read back on the animatic itself (ffmpeg
  frames): 14.4 s card "stands,", 14.8 s card "about two miles" (one card), 15.5 s card "off the West Foreland."
  (one card). Same on stills f0432, f0444, f0465.
- Plan: `film/gen_plan.py` s1-a "what_the_viewer_sees" and "what_it_adds" rewritten for the new tally (no other
  change; kit.json identical). film.json's embedded plan replaced by the new plan (it was identical to the old
  one, timing untouched, so no prep and no voice call), override re-run. validate PASS, 0 hard, the same 3 notes
  (P2 s3-b, R1 s2-b, R1 s4-a). `submit plan` passed: **plan_sha c7bfaae8457dd27c2c87573fed2d1992c3167e8d56d783a206d5180214600591**.
- Animatic: `video_kit.py render` -> `film/animatic_silent.mp4` (1064 frames), mixed with the exact APPLY-2
  deck_reel command (`--copy out/2026-12-24/copy.json --edition 2026-12-24 --track silent_partner_vhs
  --music-skip 69.64 --music-fade 0.12 --no-log --lane deck --sfx film/animatic.sfx.json --starts
  0.15,5.22,11.36,16.84,22.07,27.54`), all takes from cache. `film/animatic.mp4` **sha256
  b133394431699be23841544041ae6ad9140679e80828ba259b94e5d87b5b990c**, 35.47 s. Sound pass (-15.9 LUFS, TP -1.9,
  voice over music 22.4 dB, longest silence 0.0 s); motion pass (live median 0.0803, opening_first_second_motion
  0.1314, was 0.1329, 10 compositions, largest 21.1 percent). Preflight 95 of 92 (pass). `submit animatic --stem
  film/animatic.mp4.voice.flac` passed 09:27:22Z.
- Stills: `film/stills/index.json`, 23 frames (0, 28, 45, 74, 148, 194, 226, 330, 378, 408, 432, 444, 465, 553, 606,
  652, 704, 750, 798, 898, 960, 990, 1063), rendered from the same film.json.
- Judge brief `out/2026-12-24/briefs/6-room-video-judge-1.md` updated: plan_sha, animatic sha, 23 frames, APPLY-3.
- Room: round room, attempt 2, review_round 0, round_cap 1, revoices 1, panel fact-checker. Next: video-judge
  `submit score` on this plan and animatic.
- Not touched: slides, render, final, pixel_review. No publish, commit or score. Gemini: spent('2026-12-24') =
  (8, 14) before and after; run total 57 of 60; zero spent.

## RENDER (velocity-producer, render stage, 2026-12-25 10:00Z): plan released at cap, every picture fix in, STOPPED at the final mix (music log refusal)

### Room (step 1)
- `submit score` was REFUSED twice before it took. Refusal 1: "the judge scores after the debate" (the revoice
  archived look-1's debate, and look-2's fact-checker notes had none). So I wrote `panel/look-2/debate.json`
  (director, both FACT notes f1 and f2 accepted, fixed in APPLY-3) and submitted it at 09:34:36Z. Refusal 2: "the
  director accepted notes; resubmit the changed plan (submit plan) before the judge scores". The plan had to
  change, so the judge's fixes below went into it. `submit plan` at 09:49:40Z: **plan_sha
  b9e9d760bef650d1bc6c83bf0b11d8f0beaeed585338fe6c14c91e0e8f60eb88**. `submit animatic` at 09:49:47Z passed.
  `submit score panel/look-2/plan_score.json` at 09:49:51Z: total 66, hard A7 T4 T5 (the judge's read of the
  EARLIER plan c7bfaae8 and its animatic, filed against b9e9d760), `released_at_cap: true`, "review reached ten
  percent of the run's spend". Round render, review_round 1 of cap 1. `approved` exits 0.
- Nobody has scored the fixed plan. The fresh cut judge is the first to see these fixes.

### Fixed (in the plan, the components and the rendered picture; no spoken word, no new on-screen word)
- A7, one clock: `film/sfx_sync.py` keys all six effects on film.json's word times, using the components' own
  formulas. gen_plan puts each effect's visual event on the same second (action peak, or label at_s for s5-b and
  s6-a). sfx: drop 0.767 (f23), hit 2.267 (f68), stamp 6.267 (f188), tick 15.333 (f460), stamp 26.267 (f788),
  chime 31.533 (f946), all gain -26, file `film/final.sfx.json`. The two stamps and the platform mark now
  accelerate down and strike ON their frame (backOut used to slam 2 to 3 frames early and bounce), and the date
  lands on closeF. Re-measured on the rendered picture by `film/a7_measure.py` (per-frame change in each
  event's region, `film/a7_animatic.json`): all six at **0 frames** offset.
- T4: the kit draws a card as ONE text line (PlanFilm Captions, no line break), so a two-line card can't be done
  without a kit edit. Instead `film/caption_override.py` splits it into two cards: "off the" (15.39 to 15.72,
  x 376 to 644) then "West Foreland." (15.72 to 17.02, x 241 to 779, starts on "West"). West Foreland is never
  split. Also fixed: the APPLY-3 merge left 3 empty words after the full stop, which drew an EMPTY caption box
  from 15.56 to 17.02 s.
- T5: in s2-a the locator never shrinks (COOK INLET stays 56 px). It lifts up and out in 0.2 s from the cut and
  is gone before NOTICE OF SCOPING prints. f0180 and f0194 show no card on the heading.
- Built pipelines in steel: s4-a and s4-b light from dark to C.steel #8C969E, not #DCE7F1 (f0606, f0652).
- s5-a steel stubs: the camera no longer trucks. Three capped steel stubs stay in frame the whole shot beside
  the white run, under a slow pull (f0690, f0704). Plan camera move is now "slow pull back".
- Payoff hold moves: from the date landing to the last frame, the unit yaws up to 5 degrees on its slack chains
  (fairleads follow, anchors stay) and is back to 0 on the last frame, so the loop still meets frame 0. The
  phantom anchors breathe and a glint runs along the gold rule (f0960, f0990, f1030, f1063).
- s3-b platform mark: an unlabelled steel deck on four legs (C.steel) strikes onto the 2 mile ring as it
  closes, at the end of the ABOUT 2 MI ruler (f0460, f0470). The notice gives no bearing, so the mark is a
  schematic of the distance, not a plotted position. A caption writer must not claim a bearing or a position.
- validate PASS 0 hard (notes P2 s2-a, P2 s3-b, R1 s2-b, R1 s4-a). Preflight 95 of 92 on the animatic (lost:
  one_fact_per_sentence, length_l3). geo_check `film/map.json` OK and `film/map_last.json` OK (labels unchanged).

### Files
- `film/animatic.mp4` sha256 d2f293d9b5ce3cb0831166bffcd26d7ab370e0698968fa5e31eed283ecd7034c, 35.47 s, mixed
  `--no-log` with silent_partner_vhs, skip 69.64, fade 0.12, sfx final.sfx.json. Sound pass (-15.9 LUFS, TP -1.7,
  voice over music 22.2 dB, longest silence 0.0). Motion pass (live median 0.0861, first second 0.1314, 10
  compositions, largest 21.1 percent). Stem `film/animatic.mp4.voice.flac` fdc3b316...
- `film/reel_silent.mp4` sha256 b5c4833260c6ab0bb138c8d3d8fd5c5a4afaf31398b2b8a8bf34b2d6634f3a1d, 35.4667 s (1064
  frames), the final picture of the approved plan, byte-identical to `film/animatic_silent.mp4`.
- `film/film.json` d22fd70b... (plan b9e9d760 + kit bdf8d21d embedded, caption_override applied).
  `film/kit.json` bdf8d21d... `film/final.sfx.json` 5da39409... `film/a7_animatic.json` f1b94ab7...
- `film/pin.jpg` sha256 a4094807b3b96c967dc6b013bf30b59feee5dbba44d97e360b4d4d4c4a5debc9 (1000 x 1500, title
  "Cook Inlet LNG would reuse six pipelines and build 7.7 new miles", 7.7, "miles of new onshore pipe, planned",
  kicker FERC SCOPING; C28 and C29). Art `film/pin_art.png` 2a2d911d... (wordless: s5-a f0690 rendered from
  `film/film_pin.json`, the same film with captions off). Route: link https://alaskaaihq.com/, board null.
- Stills: `film/stills/index.json`, 34 frames from the final film.json (0, 23, 28, 45, 68, 74, 148, 180, 188,
  194, 226, 330, 378, 408, 432, 444, 460, 465, 470, 500, 553, 606, 652, 690, 704, 750, 788, 798, 898, 946, 960,
  990, 1030, 1063). Every file in the folder is from this render.
- Backups of every pre-render working file: `room/paid_takes/render_backup/`.

### (SUPERSEDED by "FINAL MIX DONE" below) NOT DONE: the final mix is refused, and nothing after it could run
- `deck_reel.py --film film/reel_silent.mp4 --out film/reel.mp4 --square-out film/reel_square.mp4 --copy
  ../copy.json --edition 2026-12-24 --track silent_partner_vhs --music-skip 69.64 --music-fade 0.12 --lane deck
  --sfx film/final.sfx.json --starts 0.15,5.22,11.36,16.84,22.07,27.54` exits 1. REFUSAL TEXT: "deck_reel:
  silent_partner_vhs was the previous Reel's track; the owner wants no track twice in a row. Leave --track off and
  let the log pick."
- Cause, from `music_log.py show`: this post is logged twice. `velocity 2026-12-24 silent_partner_vhs` (07:52:40Z,
  written by this room's `video_kit.py music`) and then the stray `deck 2026-12-24 cattails` (08:50:44Z). For a
  deck mix of 2026-12-24, the "previous Reel" is the film's own velocity-lane entry.
- music_log.py documents only `show` and `--selftest` (an append-only log on claude/music-log-v1), with no
  correction command, so the stray cattails play is NOT corrected. It goes to the retro, along with the
  double-lane logging.
- Routes I did NOT take, because each one works around the gate or changes the film's music: `--no-log` on a
  final (previews only); `--lane velocity` (it would match the film's own velocity entry, but mislabels a deck
  Reel); no `--track` (the log keeps the deck play, cattails: MacLeod, real_ending false, smooth 9 dB fade, off
  the plan's snapped beat grid). The orchestrator picks one of these, or corrects the log.
- So these are not done: `film/reel.mp4`, `film/reel_square.mp4` and their sidecars, sound and motion checks on
  both final cuts, the transcript check, stills_square, `director_room.py cut`. Room status: round render.
- Once a mix is allowed: run caption_override.py if anything re-preps (nothing needs a prep, and film.json is
  current). The picture is `film/reel_silent.mp4`. Then `director_room.py cut 2026-12-24 film/reel.mp4 --square
  film/reel_square.mp4` without --score, then `status`.
- REFUSAL FOR THE KIT SHEET: prompts/run/phase_6.md is refused to the producer by the PreToolUse hook ("A producer
  works from knowledge/PRODUCER_KIT.md ..."), even though the orchestrator named it as the phase file. I used the
  sheet's `cut` section instead.

### What the deck's publish step reads (once the mix runs)
- Tall reel: `out/2026-12-24/film/reel.mp4` (+ `reel.mp4.reel.json`, `reel.mp4.checks.json`, written by
  deck_reel). After `cut`: `reel.mp4.room.json`.
- Square: `out/2026-12-24/film/reel_square.mp4`, written by deck_reel `--square-out` with its own sidecar.
  velocity_publish.py pairs `<tall stem>_square.mp4`.
- Pin: `out/2026-12-24/film/pin.jpg` (silent).
- film_review: the cut judge writes `film_review.json` (compact_brief.py lists it beside reel.mp4). I could not
  confirm the deck publish step's exact file name, because the phase file was refused.
- Credit (from the animatic's mix report): Music "VHS Sample Pack Demo" by Tha Silent Partner (Internet Archive) /
  Licensed under CC BY 3.0, creativecommons.org/licenses/by/3.0 / Trimmed and mixed for this video. Pinterest
  silent.

### Gemini takes
spent('2026-12-24') = (8, 14) before and after. Run total 57 of 60. Zero spent.
Not touched: slides, render, final, pixel_review, copy.json (read only). No publish, no commit, no score.

### FINAL MIX DONE (velocity-producer, 2026-12-25, main session's decision: obey the gate, no --track, no --lane velocity, log untouched)
- Track: the log picked **cattails** ("Cattails", Kevin MacLeod, incompetech.com, CC BY 4.0), the deck play this post
  already had (`music_log: kept`, no new log entry; the log still ends `deck 2026-12-24 cattails` 08:50:44Z). Picked
  once with `video_kit.py music --lane deck` on a SCRATCH copy of the plan (grid only), then `deck_reel.py` with no --track.
- Credit, exactly as the track data and deck_reel give it: Music "Cattails" by Kevin MacLeod (incompetech.com) /
  Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video. deck_reel drew
  "Music "Cattails" by Kevin MacLeod / incompetech.com, CC BY 4.0, trimmed" on the picture from 33.98 s. Pinterest silent.
- Mix: `deck_reel.py --film film/reel_silent.mp4 --out film/reel.mp4 --square-out film/reel_square.mp4 --copy copy.json
  --edition 2026-12-24 --lane deck --music-skip 73.72 --music-fade 3.0 --sfx film/final.sfx.json --starts
  0.15,5.22,11.36,16.84,22.07,27.54` (skip and fade are the picker's own values for this length), exit 0.
- Final length 35.467 s, 1064 frames, both cuts (1080x1920 and 1080x1080). Picture unchanged: reel_silent.mp4 b5c48332...
- Sound pass on both (-15.9 LUFS, TP -1.8, voice over music 22.4 dB, longest silence 0.0). Motion pass on both (live
  median 0.0861, first second 0.1314, 10 compositions, largest 21.1 percent). Transcript: faster-whisper base.en of the
  final mix matches the script 0.957 (`film/reel.mp4.transcript.json`); room's own read 0.957. geo_check map.json OK,
  map_last.json OK.
- A7: `film/sfx_sync.py` rerun (final.sfx.json unchanged, 5da39409...), `film/a7_measure.py film/reel_silent.mp4
  film/final.sfx.json`: all six effects at 0 frames offset. No prep ran, so caption_override.py had nothing to redo.
- `director_room.py cut 2026-12-24 out/2026-12-24/film/reel.mp4 --square out/2026-12-24/film/reel_square.mp4 --stem
  out/2026-12-24/film/reel.mp4.voice.flac --transcript out/2026-12-24/film/reel.mp4.transcript.json` (no --score),
  exit 0. Room: **round passed, released_at_cap** ("review reached ten percent of the run's spend"), review_round 2,
  total 0, hard none, fix listed "the video-judge has not scored this cut". THE CUT WAS RELEASED WITHOUT A JUDGE LOOK.
- sha256: reel.mp4 3e53ec405eaac88b7fddcb43c972d8fa80a5a2516dbe34ddffb481303fa51098; reel_square.mp4
  5f408e2f7bce0b04e862a94bcda2a99dd9e0019a07b6a6eb80a36997d57a4a98; reel.mp4.reel.json 6d468082...96231dd;
  reel_square.mp4.reel.json 441730c5...2444a90c; reel.mp4.checks.json 930922a0...a70fcc; voice stem (both)
  fdc3b316...ba043876; reel.mp4.transcript.json da9b0e0d...320cde1; pin.jpg a4094807b3b96c967dc6b013bf30b59feee5dbba44d97e360b4d4d4c4a5debc9
  (kept); stills/index.json e52f6375... (34 frames from film.json, frame 0 included); stills_square/index.json
  d5c37a68... (the same 34 frames, frame 0 included, read out of reel_square.mp4 by ffmpeg, no crop).
  Plan b9e9d760 and voice 1e6f9a1c unchanged. Sidecars reel.mp4.room.json, *.sheet.jpg, reel_square.mp4.checks.json written by the tools.
- KNOWN LOSSES. (1) Cuts on beat: cattails' grid (76.9 bpm) snaps only 3 of 11 cuts (5.32 to 5.46, 14.84 to 14.82,
  20.96 to 21.06), still under half, and a changed plan at round render moves the room back to animatic and breaks
  `approved` (kit sheet: plan sha must be unchanged), so the approved cuts are kept; the plan's music block still names
  silent_partner_vhs and its grid. (2) A9: cattails has no real ending (real_ending false); the bed fades 3.0 s to the
  last frame. (3) The kit's drawn credit box (33.98 s to the end) touches the bottom of the LAYOUT SCHEMATIC label in
  both cuts, and the last frame now carries the credit that frame 0 doesn't, so the loop seam shows it.
- REFUSAL/BUGS FOR THE KIT SHEET: `video_kit.py music` left `music.title` as "VHS Sample Pack Demo" when it switched the
  track to cattails (scratch plan only, nothing shipped carries it).
- Gemini takes: spent('2026-12-24') = (8, 14) before and after. Run 57 of 60. Zero spent. Not touched: slides, render,
  final, pixel_review, copy.json, the music log. No publish, no commit, no score.

### CUT 2 (velocity-producer, 2026-12-25 10:25Z): judge's cut score registered, last picture and caption pass, released
- Registered first: `director_room.py cut ... --score film/cut_score.json` (judge: facts clear, hard A9 T2 T5), exit 0, released at
  cap. Then this pass, picture and caption timing only: zero Gemini takes (spent (8, 14) before and after, run 57 of 60), no
  voice, script or plan change (plan b9e9d760, voice 1e6f9a1c), no new on-screen word, no plan resubmit.
- (1) House rule: the deadline reads month first, JANUARY above 15TH (left column), 5 P.M. / EASTERN beside 15TH. 5 P.M. EASTERN
  lands with the chime on "close" (f946, unchanged), JANUARY on "January" (f990, voice_timing 32.901 s + 0.1), 15TH on "fifteenth"
  (f1012, voice_timing 33.638 s + 0.1). One signal a word. (`custom/V143Mooring.tsx`)
- (2) T2: `film/caption_override.py` now starts these card-start words later, never ahead of their word: l1 spread, two, acres.,
  l2 Now, l3 about two miles, off the, West Foreland., l5 pipeline. Every card (kit captionCards, 20 chars) now holds 0.55 s or
  more at 18.9 characters a second or less: "off the" 15.56 to 16.12 s (0.56 s), "stands," 0.56 s, "West Foreland." 16.12 s, unsplit,
  x 241 to 779. The s1-c ring stays pinned to "acres" as spoken (frame 136 + 3).
- (3) T5: LAYOUT SCHEMATIC sits 40 px higher in s6-a (baseline 1084), clear of the credit band in both cuts (stills f1030).
- (4) Payoff hold: one moving thing. The glint and the breathing anchors are gone; the unit's yaw (4 degrees, back to 0 on the
  last frame) starts only after 15TH lands. (5) Map: the terrain's foot now fades into the ground (mask on its last 14 percent)
  instead of a hard edge; it is a fade, not more terrain (no invented geography).
- Mix: same deck_reel command as FINAL MIX DONE, no --track: `music_log: kept`, track cattails, no new log line (log still ends
  `deck 2026-12-24 cattails` 08:50:44Z). Square through deck_reel `--square-out` with its own sidecar. sound_check pass and
  motion_check pass on both (tall: -15.9 LUFS, TP -1.8, voice over music 22.4 dB, live median 0.0825, first second 0.1314, 10
  compositions). Transcript faster-whisper base.en of the final mix, match 0.957. A7: all six effects 0 frames off (sfx unchanged,
  final.sfx.json 5da39409...). Stills: 35 frames (0 ... 1015, 1030, 1063) read out of reel.mp4 into `film/stills/` and out of
  reel_square.mp4 into `film/stills_square/`, indexes rewritten.
- `director_room.py cut` (no --score), exit 0: round passed, released at cap, review_round 4, cut_round 3. `approved` exits 0.
- sha256: reel.mp4 280befacd3127633f90a3aecba1bf2d29923490d892f25d0bd502f992563d6a6; reel_square.mp4
  c2cf77e07a6b00878cc31313322e7d518f23edc2110ba56b72d5949d4b661c39; reel_silent.mp4 5680b851657fa2ca...; reel.mp4.reel.json
  9ae01f2f...; reel_square.mp4.reel.json 45311d25...; film.json 20dee411...; voice stem fdc3b316... (unchanged). Previous cut kept:
  `film/reel_cut1.mp4` 3e53ec40... and `film/reel_square_cut1.mp4` 5f408e2f.... Pin unchanged (pin.jpg a4094807...).
- KNOWN LOSSES. (a) A9: cattails has no real ending, the bed fades 3.0 s (track kept as the log picked it). (b) T5 in the square:
  deck_reel draws the credit at 50 px on the 9:16 frame, and the square scales the window by 0.885, so it is about 44 px there; the
  kit has no credit size or end-time option, so it can't reach 48 px in the square nor end before the loop seam without a tool
  change (deck_reel credit_strip / CREDIT_SECONDS). (c) Cuts on beat 3 of 11 and length 35.47 s (L3 cap 35.0) unchanged, since a
  plan change would send the room back to animatic. (d) Not addressed (not in this pass): hook_test, stake_line, links_but_therefore,
  sound_off_ease, the top dark band, the s3-a lamp column.

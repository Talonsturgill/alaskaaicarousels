# Handoff: deck Reel 2026-12-22 (No.142), round 1 animatic done

Stage: round 1 animatic rebuild from the room's revised plan (brief
`out/2026-12-22/briefs/5-room-r1-producer-animatic.md`). Nothing published, committed or pushed. No model
setting touched. No line changed, no fact added.

## Done and locked
- Animatic: `out/2026-12-22/room/film/r1/animatic.mp4` (31.4 s, 1080x1920; the plan is 31.39 s). Stem
  `out/2026-12-22/room/film/r1/animatic.mp4.voice.flac`. Facts `animatic.mp4.reel.json`, checks
  `animatic.mp4.checks.json`. Silent render `r1/silent.mp4`, film `r1/film.json`.
- `director_room.py submit 2026-12-22 animatic ...` ACCEPTED: event "animatic measured", round now `room`
  (plan_sha 33236e03..., unchanged).
- `film_preflight.py --animatic`: estimate 92, bar 92, pass true, hard []. Lost only the locked voice's
  two items.
- Sound pass: -16.0 LUFS, true peak -3.3 dBTP, voice over music 22.3 dB, 4 sfx at -26 dB. Motion pass:
  12 compositions, 13 cuts, dominant 30.2 percent, live motion median 4.6 percent.
- Track `bathed_in_the_light` (Kevin MacLeod), music_log "kept" (no new play), `--no-log` left off on
  purpose. Credit drawn from 29.35 s.
- Gemini: 16 of 18 paid takes for this post, unchanged. No paid takes spent here; every line came from the cache.
- Panel files: contact sheet `out/2026-12-22/room/film/r1/animatic.sheet.jpg`; frames every 0.5 s
  (0, 15, ... 930, 941) in `out/2026-12-22/room/film/r1/stills/` with `stills/index.json` (words under each
  frame, via `video_kit.py index --film`).
- Kit `out/2026-12-22/room/film/kit.json` (new scene `seal-ice` for s1d, s2d bound in `cab`, `tag: ""`),
  custom `out/2026-12-22/room/film/custom/D142Film.tsx` (installed). Round 0 versions kept as
  `film/kit_r0.json.bak` and `film/D142Film_r0.tsx.bak`. `room/film/map.json` no longer applies: there's no
  map in the film.

## debate.json fixes, all in the picture
1. No map inset, pin or place label anywhere (removed from code).
2. s3a to s3c passes are plain shadow blue bands, with no vehicle and no drone icon.
3. Gold only on the 50 m ring, the 150 m ring and the stake top. Grader is ink and steel (its amber beacon is
   gone too). The kit tag is hidden and ILLUSTRATION is drawn in the component, 48 px ink on a white plate,
   top left at x 120, y 252.
4. 60 M, 120 M, 50 M and 150 M are 96 px. The Label component clamps every plate inside x 120 to 900 and
   y 240 to 1248. KEPT WEEKLY is cut.
5. Acting subjects sit at y 280 to 980. The payoff framing (k 1.42) holds both rings at y 324 to 977.
6. Cast cards: observer has a red beanie and a pale grey parka with no ruff. Operator has a dark blue parka
   with a fur ruff.
7. s5a is a real crane: it starts at ice height looking up the road (converging road, grader beyond, seal
   with its flattened 50 m ring, the drift in the s3d silhouette and scale with the gold topped stake), then
   rises to straight overhead. s5b holds and its last frame matches frame 0 (same road and palette).
8. Grader at true scale (8.5 m) against the rings. Only the seal is enlarged.

## Open notes (read these)
1. WORD TIMES. Every action is keyed to the film's word times (`film.json` timing, from the takes), not to
   `voice_timing.json`. The two disagree by up to 0.6 s. The voice lock is a `syllable_estimate`, and
   silence detection on the line 3 take matches the film's times: NMFS starts at 15.73 s, not 16.34 s, and
   "It" at 17.83 s. So NMFS is said during s3b, and the NMFS FEDERAL RULE stamp lands on s3c's first
   frames (16.27 s) with "kept". "sixty" (1.45 s) falls just before s1b (1.5 s), so 60 M is on screen from
   s1b's first frame. "feed" (11.19 s) falls just before s2d. Two kit events were moved for this: s1b is keyed to
   "one", and s2d to "feed" +0.15 s. The plan wasn't touched, because `submit plan` would need a new animatic. If
   the director wants exact sync on NMFS, re-snap the plan to the film's word times in round room.
2. The kit sheet says `video_kit.py still` writes `index.json`, but that index has no words. `video_kit.py
   index --dir ... --film ...` adds `line_id` and `words` per frame.
3. Gemini `heard` still reads "suspected layer" for "lair" on line 5 (locked take). Captions and the screen say
   lair.
4. Known soft spots for the panel: the grader is small at true scale (about 42 px in s4b, 12 px in s5b).
   s1a's tilt up on "fly" is subtle because no sky enters frame. In s5a's low angle the road is drawn as a
   converging billboard that fades into the plan road as the crane rises.

## Next (what `director_room.py status` prints)
Round `room`: naive-viewer, critic-swipe, critic-craft and fact-checker write notes alone (`submit notes
ROLE`), room-moderator merges, director answers (`submit debate`). If notes are accepted, resubmit the plan and
its animatic, then the video-judge scores (`submit score`).

## Gemini takes left
2 for this post (16 of 18 spent). None spent at this stage.

## Round 1 fact fix (phase runner, 2026-12-24)
- Director's answers copied to `room/review/r1/debate_r1.json` (full) and `room/review/r1/debate.json` (the
  submitted debate object); plan to `room/review/r1/scene_plan_r1fix.json` (copies in `room/film/`).
- `submit debate` ACCEPTED (f1, f2 accept, picture only). `scene_plan.py validate` PASS 0 hard 0 notes;
  `submit plan` ACCEPTED, plan_sha 68c4c20a... Round stays `room`; the judge now needs the new plan's animatic.
- Re-measure of voice_timing.json skipped: no documented no-take command (`scene_plan.py lock --words` needs
  faster-whisper word times nobody has made), and the plan was not re-snapped (director: ship as returned).
- No fact-checker re-look owed by the room before the judge. Status shows round_cap 1: the next judge score
  ends the plan loop. Next: producer brief `briefs/5-room-r1b-producer-animatic.md` (outputs `film/r1b/`), then
  `briefs/5-room-r1-video-judge.md` (now pointed at r1b).

## r1b producer animatic (2026-12-24)
- Done: f1 and f2 only, in `film/custom/D142Film.tsx` (backups `film/D142Film_r1.tsx.bak`, `film/kit_r1.json.bak`;
  kit.json unchanged). New route now branches 32 m north of the stop point (`BRANCHY = STOPY - 32`) and the
  route solver clears the lair by 175 m to the CENTERLINE (`LAIR_CLEAR`), i.e. 150 m ring + ink keyline + road
  half width + an ice strip of about 0.7 road widths. s5a/s5b grader rides the new curve from BRANCHY. Nothing
  else moved: stills 0 to 705 are pixel identical to r1; s4b untouched; ring radius, labels, timings unchanged.
- f1 pixels (payoff, row y 764 through the ring centre): ring-150 left edge x 333 / road inner edge x 301 /
  ice 31 px at 840 (ring still finishing its grow); 324 / 301 / 22 px at 870, 900 and 941. Radial closest
  approach 20.6 px minimum over 840 to 941; road 27 px wide (a third is 9 px). Growing ring 810 to 839 never
  reaches the road (max radius is the final one).
- f2 pixels (grader dark pixels to nearest gold): 709 51.2, 720 50.6, 735 49.8, 750 49.5 px (side view, blade
  about 26 px); 765 125, 780 233, 795 165, 809 169, 810 25.5 (lower bound, tag border in the box), 825 46.9,
  840 85.7, 870 149, 941 176 px (plan view at k 1.42, blade 4.1 m = 5.9 px). Minimum 709 to 941: 25.5 px.
  World check: grader centre never under 75 m from the seal (ring at 50 m).
- Not changed, for the judge's eye: the old straight line stays as a faded dashed trace through both rings
  (as in r1, the abandoned route); the route's branch point now sits just under the ILLUSTRATION tag's bottom
  edge in s5b; in the low-angle part of s5a the grader drives onto bare ice because the plan road is hidden
  below th 0.3 (as in r1).
- Files: `film/r1b/film.json`, `film/r1b/silent.mp4`, `film/r1b/animatic.mp4` (+ `.voice.flac`, `.checks.json`),
  sheet `film/r1b/animatic.sheet.jpg`, checks stills `film/r1b/stills_check/`, judge stills
  `film/r1b/stills/` (frames 0 to 930 step 15 plus 941) with `film/r1b/stills/index.json`.
- Checks: video_kit voice sound pass / motion pass; sound_check.py pass; motion_check.py pass; track
  bathed_in_the_light, music_log kept. `submit animatic` ACCEPTED (event "animatic measured").
- Next (`status`): video-judge scores (`submit score`), brief `briefs/5-room-r1-video-judge.md`. round_cap 1.
- Gemini: 16 of 18 spent, zero spent at this stage (all cached).

## Plan score submitted (phase runner, 2026-12-24)
- `submit score review/r1/score_plan.json`: total 65/85, hard A9 P4, review_round 1, `released_at_cap: true`
  ("review reached ten percent of the run's spend"). Round `render`; `approved 2026-12-22` exits 0.
- No plan touch from here: `submit plan` in round render resets to `animatic` and voids the release, so P4 is
  fixed by removing the drift (s1a) and pickup (s2a) from the picture. A9: music re-cut through deck_reel.py
  `--music-skip 133.01 --music-fade 0.12` (ending_offset; track end 164.7 s of 166.06), same track, log on.
- Voice items (hook_test, links, one_fact, pace) and shot lengths are locked: no revoice (2 takes left, 1 of 2 used).
- Next: producer `briefs/5-room-final-producer-render.md` (outputs `film/final/`), then video-judge
  `briefs/5-room-final-video-judge-cut.md` (writes `review/final/cut_score.json`), then ONE `cut` call:
  `director_room.py cut 2026-12-22 out/2026-12-22/room/film/final/film.mp4 --score out/2026-12-22/room/review/final/cut_score.json --stem out/2026-12-22/room/film/final/film.mp4.voice.flac --square out/2026-12-22/room/film/final/film_square.mp4`.
  That call is review round 2 >= cap 1: it passes or releases the best cut; never run it without the score.

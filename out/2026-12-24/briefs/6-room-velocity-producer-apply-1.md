# Brief: velocity-producer as the deck Reel producer, APPLY the room's debate, edition 2026-12-24 (lane deck)

You are the `velocity-producer` (`.claude/agents/velocity-producer.md`), applying the director's answers to
the first look. Work in the run checkout `/home/user/alaskaaicarousels`. The velocity worktree
`/home/user/velocity-worktree` is another lane's: read its `out/paid/voice_budget.json`, touch nothing else.
Never touch `out/2026-12-24/slides`, `render`, `final` or `pixel_review` (the carousel's own art).

## State
- `director_room.py submit 2026-12-24 debate` passed: 51 notes, 27 merged items, all accepted or countered,
  nothing dropped, `accepted: true`. Room round `room`, review_round 0, status shows `round_cap: 1`: the next
  judge score is likely the last review round for this film, so get every item of the work order right.
- The debate: `out/2026-12-24/room/panel/look-1/debate.json`. Apply ALL of `work_order` (17 items),
  `length_route` and `music_route`. The director's file-by-file change list is PART 2 of
  `out/2026-12-24/room/panel/look-1/director_reply.txt` (after the line `PART 2`).
- Fact-checker sign-off on the new on-screen strings: the main session saves the reply to brief
  `out/2026-12-24/briefs/6-room-fact-checker-3.md` at `out/2026-12-24/room/panel/look-1/strings_signoff.txt`.
  Read it first. Any `no` line gives the replacement string: use it exactly. If the file is missing, build
  anyway but write in the handoff that the strings are unsigned, and the room must not render.
- Read before building: `out/2026-12-24/room/handoff.md` (build stage: the A11 lock trick, the voice_takes.py
  trap, the `length_s` = voice + about 1.3 s rule, film.json vs voice_timing drift), sections 1 to 6 of
  `knowledge/PRODUCER_KIT.md`, and `prompts/rules/video.md` (sound, motion, music, maps). Never open the
  tools' source; run `--help`.

## Budget, hard
ZERO Gemini takes. 57 of 60 are spent for the run (14 here, 43 in the worktree). Every voice step is cache
hits and file work on the six paid takes. Paid originals are backed up and kept (trim into copies). Before
and after, read both checkouts' `out/paid/voice_budget.json` and report the run total: it must still be 57.
No `atempo`, no new take, no spoken word changed, no `voice_takes.py` run.

## Do, in order
1. length_route: trimmed take copies with 0.05 s pads, lead_s 0.10, 0.15 s between lines 1 to 5, 0.55 s
   before line 6 (comma pauses in takes 2, 3, 5, 6 down to no less than 0.25 s only if the trims yield under
   0.30 s). Re-derive `out/2026-12-24/room/voice_timing.json` (back up the old one). Voice at or under
   33.57 s. Then `submit plan` validates against the new timing. If the room refuses because the voice lock
   no longer matches, do NOT run `revoice` (it archives the attempt and resets the room): stop, write the
   exact refusal in the handoff and report it.
2. music_route: `silent_partner_vhs` (Tha Silent Partner, VHS Sample Pack Demo, CC BY 3.0) on its real
   ending: skip_s = `deck_reel.ending_offset(bed, final length)` for the MEASURED final length, fade_s 0.12,
   real_ending true, drop_at_s null, beats and downbeats rebuilt with `beat_grid`. Read the envelope of the
   track's last 4 s first; if its end is a long fade of a running loop, take the next track in rotation per
   the route and log the play. The credit names Tha Silent Partner, never MacLeod, never blue_feather.
3. cuts.json: s6-b removed, 11 cuts re-snapped by the work order's word rules.
4. Picture: every shot item in `work_order` (s1-a to s6-a), the props_and_labels sweep (56 px floor, key
   numerals cap 90 or more, text inside x 140 to 880 and y 260 to 1230, captions at or above y 1240,
   contrast 4.5 to 1, grounds to y 1920, wave floor and five honesty lines gone), kit.json caption override
   `Still, 7.7 miles`, and the plan strings via `out/2026-12-24/film/gen_plan.py`. Map labels only from
   `assets/geo/ak-gazetteer.json`; the map is code.
5. `scene_plan.py validate scene_plan.json --voice voice_timing.json` (no hard fail), `caption_check` and
   `word_ban` clean on every new string, then `director_room.py submit 2026-12-24 plan ...`, render the new
   animatic with the real voice and the real track, and `director_room.py submit 2026-12-24 animatic ...`.
6. Checks on the new animatic: `scripts/geo_check.py` on the s3-b map shot (first and last frames; ring
   radius 2 miles within 3 percent at both zooms), `scripts/sound_check.py`, `scripts/motion_check.py`
   (opening_first_second_motion over 0.0733, live_motion_median at or over 0.04, first 3 s rules), length
   at or under 35.0 s, wpm 160 to 185, pause before line 6 at or over 0.53 s, first voiced sample at or under
   0.3 s, longest silence under 1.2 s, mix report bed_offset_seconds = skip_s and real_ending true.
7. New stills with `scripts/video_kit.py still` (frame 0 included, every shot's peak plus 0.3 s, f0045, the
   payoff hold and the last frame), index at `out/2026-12-24/film/stills/index.json`; run the text bounding
   box measure from the props_and_labels check on every still.

Run EVERY `check` field in `work_order` (17 items) and report each as pass or fail with its measured value.

## Stop and hand off
STOP after `submit animatic` succeeds. Never publish, commit, push, run the final `deck_reel.py --film
--copy` mix, or write a note, score or film_review.json. Write `out/2026-12-24/room/handoff.md` (append an
APPLY section: files changed, voice length, final length, skip_s, the 17 checks one line each, geo, sound and
motion results, stills index path and frame count, animatic SHA-256, plan_sha, Gemini run total, open
problems). End with a report of at most ten lines.

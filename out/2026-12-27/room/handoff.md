# Handoff, 2026-12-27 deck Reel, SCORE, RENDER, FIRST CUT stopped before `cut` (velocity-producer)

## This stage (2026-12-28)
- `submit notes fact-checker room/panel/fact-checker-4.json` as written (1 FACT flag, f1: credit not on the stills, wording not in the plan).
- f1 checked on the mixed animatic (frames at 33.85, 33.95, 34.05, 34.2, 34.8, 35.2 s and the last frame): the credit reads
  'Music "Vice" by Lyvo' / 'Lyvo, CC BY 3.0, trimmed' from 33.95 s to the last frame, on a dark plate x 120 to 900, y 1136 to 1248,
  about 44 px, legible. It matches lyvo_vice in assets/reel/music/tracks.json (title Vice, artist Lyvo, source Lyvo, CC BY 3.0) and the
  music_log play (2026-12-28T07:55:06Z, lyvo_vice). It covers no string; it sits over the map and gold page through the loop move.
  The stills missed it because `video_kit.py still` renders the silent picture; the mixer burns the credit in.
  Evidence: room/credit_check.json, reel/stills/credit/ (mix_34.2.png, mix_35.2.png, strip_33.85_to_last.png).
- Answered through the room: `submit debate room/debate_4_director_only.json` (director only, accept, no moderator needed: ACCEPTED).
  REFUSAL (for the kit sheet): `submit score` then said "the director accepted notes; resubmit the changed plan (submit plan) before
  the judge scores", and resubmitting the unchanged plan did not clear it; `submit animatic` on an unchanged plan says "this plan's
  animatic is already measured; a new animatic follows a changed plan (submit plan)". So an accepted note needs a plan whose sha changes.
  Done: scene_plan.json gained `music.title` "Vice", `music.credit` (the drawn text) and a plan note with the credit wording, which is
  also what f1 asked for. validate PASS 0 notes, preflight 98. `submit plan` (plan_sha 50ffe429f070a93c24ba35dab5be5d923963f66f4d3a5cd4db8cd139d2895f0f),
  `submit animatic --stem` with the same animatic (picture unchanged): "animatic measured".
- `submit score room/score_plan_4.json` as written: total 98, pass, review_round 2. `approved` exits 0. Room round: render.
- Re-prepped reel/film.json (cached takes, none paid), rendered at concurrency 2:
  - reel/final/film_silent.mp4 (silent picture)
  - reel/final/reel.mp4, sha256 b667b487a9fb89b9c1d94412a31fa793b8ca4c5e979f82c09a80915a967c1e0c (voice, lyvo_vice, 5 sfx, credit)
  - reel/final/reel_square.mp4, sha256 465eb546aeeac4a5dc67daf9a4f2fc1920ae19cd929d8b0d5986457038a13c48
  - reel/final/reel_voice_only.mp4, sha256 6fc26a88d081f39051566794a9baab6690335158fd85b0ba38eab46e1b0fb01f (Pinterest: silent picture
    muxed with reel.mp4.voice.flac by ffmpeg, no music, no sfx, no credit; it has no reel.json of its own)
  - sound_check pass on all three (full: -16.0 LUFS, -1.5 dBTP, voice 21.1 dB over music); motion_check film v3 pass on all three
    (live median 4.6 percent, opening 9.2 percent, 17 cuts); geo_check OK on reel/map.json.
  - Full-size frames of the final: reel/final/stills/index.json (22 frames) plus sq_f0621.png, sq_f1026.png. Map labels ANCHORAGE,
    BETHEL, NOME clean (f0621); credit legible in the vertical and square cuts; no caption cards (kit.json `captions: false`).

## BLOCKED: the cut brief
Writing briefs/room-5-video-judge-cut-1.md was refused by the PreToolUse hook: "Only the video-judge writes a score or
film_review.json, and only the orchestrator starts it. A producer never writes or edits a judge's file. If no judge has scored this
cut, run `director_room.py cut` without --score ...". The orchestrator writes the brief; `cut` was NOT run (the caller said not to
without the judge's score). Brief contents for it: the stills index above, the three cut paths and sha256s, the plan score schema
plus `video_sha256` (reel.mp4's), no "n/a" at the cut, all 27 items and 28 HARD ids, output file chosen by the orchestrator.
Then: `director_room.py cut 2026-12-27 out/2026-12-27/reel/final/reel.mp4 --score <judge file> --stem
out/2026-12-27/reel/final/reel.mp4.voice.flac --voice-only out/2026-12-27/reel/final/reel_voice_only.mp4 --square
out/2026-12-27/reel/final/reel_square.mp4`.

## MY ERROR: a wrong music_log play
Trying `deck_reel.py --film ... --voice-only-out` for the Pinterest cut (that flag writes nothing in --film mode), deck_reel refused
`--track lyvo_vice` ("was the previous Reel's track"); without --track it picked and RECORDED a play on claude/music-log-v1:
2026-12-28T10:44:38Z deck 2026-12-27 cool_hard_facts. The shipped film uses lyvo_vice (logged 07:55:06Z under lane velocity).
The log is append-only and the hook keeps producers out of music_log.py, so it is not corrected. Any re-mix of this edition must
check which track deck_reel picks (it may now keep cool_hard_facts), and the next Reel's rotation sees cool_hard_facts as previous.
The stray scratch mix is in the session scratchpad only.

## Open notes
- The burned-in credit runs over the 0.6 s loop move, so the last frame differs from frame 0 by the credit band.
- length_s 35.4 (length_l3 miss, 2 points), locked voice.
- Line 4 is still heard as "interest state" for intrastate.
- Full mixer credit text for captions: 'Music "Vice" by Lyvo (Lyvo) / Licensed under CC BY 3.0, creativecommons.org/licenses/by/3.0 /
  Trimmed and mixed for this video'.
- A caption writer must not claim the grants name Alaska or that the notice never names Alaska, that the rule is final law, published
  or in effect, what OIRA changed, or any jobs, money or power stake. Routes are illustrative.
- Never touched out/2026-12-27/slides/.

## Gemini takes
7 of 18 spent for this post (7 of 60 for the run); 11 left. None spent in this stage.

---
(previous stage's handoff, still valid where not superseded)

# Handoff, 2026-12-27 deck Reel, PLAN SCORE AND FIX stopped after the second `submit animatic` (velocity-producer)

## This stage (2026-12-28, look 4)
- Submitted: `submit notes fact-checker room/panel/fact-checker-3.json` (0 flags), then `submit score room/score_plan_3.json`
  as written: 92, hard fail T5, "plan below the bar", review_round 1 of 3. `approved` exits 1, so no final render.
- Fixed in out/2026-12-27/reel/custom/V0Rule.tsx (backup of the old file in the session scratchpad only):
  - T5 s3-c: Folder takes `labelOp`; the cover's words fade out (gone by 0.12 s) while the 72 percent overlay ramps in over 0.3 s. f0418, f0455: no text under the dark.
  - entrances_fit: the empty-hole Draft removed from s4-b and s5-a; s5-b's last 0.68 s lifts the gold page off the map on an
    arc to screen (680, 1440) w 380, the exact s6-a spot (f0807 against f0808 match).
  - loops_to_frame_0: s6-c holds to 34.8 s, then a 0.6 s move back to s1-a's frame 0 (card off the top, rule to its corner,
    page onto the map, draft slides in, ruler rewinds to scan 0.34, 165 fades in). f1061 matches f0000 apart from the snow.
  - Chip: s6-b camera 70 px lower, s6-c 60 px lower, s6-a grant card 64 px lower; the chip clears the due box and card.
  - Plan text updated to match (s3-c, s4-b, s5-a, s5-b, s6-a entrance_why, s6-c, ending.loops_to_frame_0).
- validate PASS 0 notes; film_preflight 98 (only miss length_l3, 35.4 s, untouched: locked voice, no new takes).
- `submit plan` accepted, plan_sha 44b05e4292d82a46cbb53d4072702e1f7b9303617bf7d1e39df59ca4bf790ea6.
- Animatic re-rendered (concurrency 2): reel/animatic.mp4 (35.4 s, `--no-log`), sound pass (voice 21.1 dB over music),
  motion pass (live median 4.6 percent, opening 9.2 percent, 17 cuts). `submit animatic --stem` ACCEPTED ("animatic measured").
- Stills: reel/stills/index.json, 25 frames (old 18 plus f0418, f0795, f0803, f0807, f0808, f1040, f1050).
- Briefs written: briefs/room-4-video-judge-plan-2.md (writes room/score_plan_4.json) and
  briefs/room-4-fact-checker-1.md (writes room/panel/fact-checker-4.json).

## Next
`submit notes 2026-12-27 fact-checker room/panel/fact-checker-4.json`, then `submit score 2026-12-27 room/score_plan_4.json`.
If `approved` exits 0: final render, `video_kit.py voice --film reel/film.json --silent <silent> --copy copy.json --out <film>
--edition 2026-12-27 --square-out <square>` (no --no-log), the Pinterest voice-only cut, then `director_room.py cut` without --score.

## Open notes (new)
- The burned-in music credit draws from 33.95 s, so it runs over the 0.6 s loop move.
- Mid-loop frames (f1050) have the grant card passing under the chip for about 0.2 s.
- The ruler's gold cap rises off the top during the rewind (by design of Ruler `cap`).

---
(previous stage's handoff, still valid where not superseded)

# Handoff, 2026-12-27 deck Reel, REPLAN BUILD stopped after `submit animatic` (velocity-producer, build)

## Done and locked
- `submit debate` (room/debate.json) ACCEPTED, 41 notes answered. Status panel for this look: fact-checker alone.
- VOICE unchanged and locked (voice_sha 6a58b318...7c782), no takes paid this stage.
- PLAN: out/2026-12-27/reel/scene_plan.json, built from the director's room/scene_plan_v2.json. 15 shots, 6 beats.
  Changes from v2, all mechanical: shot starts snapped to whole frames (each moved 0.02 s at most, peaks unchanged);
  s6-c and length_s run to 35.4 s (see refusal below); "WHITE HOUSE REVIEW: DONE" is now "WHITE HOUSE REVIEW DONE"
  (no colon, house rule) and s1-c's folder reads "FAA DRONE RULE, FINAL" like s2-b; the at_s was dropped from the
  labels that are the action itself (dec22 ink, ask card, NOME pin) and KEPT OR CUT? and DONE land 0.15 s after their
  action, so one_signal_per_word passes. validate PASS, 0 notes. film_preflight 98 (only miss length_l3).
  `submit plan` accepted, plan_sha 88ac8250982f1fb0bfa5a0c42bd93db46ef7449ea767a344931be29bfc06bf51.
- Custom shot: out/2026-12-27/reel/custom/V0Rule.tsx rewritten as one space (a navy desk with Alaska's map, the open
  2025 draft and the sealed final rule); the gold Alaska page is the one character and breathes on holds; dashed box =
  date nobody has, solid gold box = the grant date only; one ILLUSTRATION chip 48 px top right (kit tag ""); entrances
  ease (0.05, 0.7, 0.1, 1), moves (0.2, 0, 0, 1), two-axis moves on arcs; every cue keyed to film.json's real word
  times. kit.json: one cue event per shot, 15 shots on V0Rule. Installed into the engine.
  Rebuild: validate, `video_kit.py prep --plan reel/scene_plan.json --kit reel/kit.json --copy copy.json --out reel/film.json`, render.
- All three FACT flags fixed on screen: no "THE NOTICE NEVER NAMES ALASKA" anywhere; s1-b label "2025 DRAFT, ALASKA SECTION"
  (f0115), no section number in the film; "UP TO 50 PERCENT UNLESS WAIVED" one full 56 px row all of s6-b (f0905).
  DECEMBER 22ND appears only in s2-b (the stamp is drawn nowhere else).
- Map: out/2026-12-27/reel/map.json (routes map at x -160, y 700, w 1300; ANCHORAGE, BETHEL, NOME labels at their pins,
  Kotzebue pin without label; Fairbanks, Dillingham, Kodiak removed). `geo_check.py check` OK.
- Track: lyvo_vice ("Vice" by Lyvo, CC BY 3.0), unchanged.
- ANIMATIC: out/2026-12-27/reel/animatic.mp4 (35.4 s, stem animatic.mp4.voice.flac, `--no-log`), sound pass (voice 21.1 dB
  over music), motion pass (live median 4.5%, opening 9.2%). `submit animatic --stem` ACCEPTED ("animatic measured").
- Stills: out/2026-12-27/reel/stills/index.json (18 frames: 0,45,115,155,210,275,362,400,455,535,620,685,770,855,905,960,1010,1061).
  The first look's stills are no longer in the repo folder.
- Briefs: out/2026-12-27/briefs/room-3-video-judge-1.md (writes room/score_plan_3.json) and
  out/2026-12-27/briefs/room-3-fact-checker-1.md (writes room/panel/fact-checker-3.json, a new file).

## Next (`director_room.py status 2026-12-27`)
This look: fact-checker alone (`submit notes fact-checker room/panel/fact-checker-3.json`); no moderator when there is
no flag; then the video-judge scores (`submit score 2026-12-27 room/score_plan_3.json`). After `approved` exits 0:
final render, `video_kit.py voice --film reel/film.json --silent <silent> ... --edition 2026-12-27 --square-out ...`
(no --no-log, no --lane velocity), then `director_room.py cut` without --score.

## Open notes
- REFUSAL (for the kit sheet): at 35.0 s deck_reel said "deck_reel: re-time the film so every line fits its scene
  (run --measure for each line's length) / line 6 needs 7.3s, its scene gives 6.9s". The film runs 35.4 s again
  (locked voice 34.10 s); film_preflight drops length_l3 (2 points).
- Loop: the last frame holds the closed ruler at y 680 like frame 0, but the gold page ends at the folder's slot
  (y about 1100 to 1380), not on the map where frame 0 has it. Only the ruler matches exactly.
- The s1-b page is about 39 percent of frame height (746 px). s3-c lens frosts with nothing to read inside it; the
  folder text outside the lens is dimmed under a 72 percent dark overlay.
- s6-a draws the grant rows as check boxes with grey bars (unreadable); they become readable in the s6-b insert.
- The ILLUSTRATION chip touches the top edge of the grant card in s6-c (not the gold box or any text).
- Line 4 is still heard as "interest state" for intrastate.
- A caption writer must not claim the grants name Alaska or that the notice never names Alaska, that the rule is final
  law, published or in effect, what OIRA changed, or any jobs, money or power stake. Routes are illustrative (the
  ILLUSTRATION chip covers it; the old "NOT FLIGHT DATA" label is gone, as the replan asked).
- Never touched out/2026-12-27/slides/.

## Gemini takes
7 of 18 spent for this post (7 of 60 for the run); 11 left. None spent in this stage.

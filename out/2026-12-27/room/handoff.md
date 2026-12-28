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

# Brief: producer, ROUND 1 FACT-FIX animatic (r1b), deck Reel 2026-12-22 (No.142)

Agent type: velocity-producer, working the DECK lane (`--lane deck` everywhere, never `--lane velocity`).
Repo: /home/user/alaskaaicarousels. Your stage: apply the round 1 fact checker's two picture fixes (f1,
f2) to the round 1 build, rebuild the animatic from cache, and get
`director_room.py submit 2026-12-22 animatic ...` accepted. Then add a short r1b section to
`out/2026-12-22/room/handoff.md` and end. You do NOT render the final film, run `cut`, publish, commit
or push. Work only under `out/2026-12-22/room/film/` (outputs under `out/2026-12-22/room/film/r1b/`) and
`out/2026-12-22/room/handoff.md`.

## Round count (read this)
This is round `room`, attempt 2, review round 0 so far. The next video-judge score is review round 1, and
`director_room.py status` shows `round_cap: 1` right now, so that score ends the plan loop whether it
passes or is released at the cap. This is the LAST animatic rebuild inside the deck Reel's three-round
cap. Get it right the first time: change only f1 and f2.

## State (locked, do not change)
- Plan SUBMITTED and validated: `out/2026-12-22/room/scene_plan.json` (plan_sha 68c4c20a..., 31.39 s,
  frames 0 to 941). It is the round 1 plan with only picture text changed (payoff_frame, s5a and s5b
  sees, s5a obstacle, s5b purpose, adds and verb). Every time, word, label time, caption and sound cue is
  identical to the plan your r1 build rendered (33236e03...). Do not re-run `video_kit.py music` or `snap`.
- Voice locked (voice_sha 92a2a5c1...), `out/2026-12-22/room/voice_timing.json`, narration and takes
  unchanged. Gemini: 16 of 18 paid takes spent. Every line is cached. Spend ZERO paid takes. If anything
  exits 5 or tries to voice a line fresh, stop and say so in handoff.md.
- Track `bathed_in_the_light`, music_log "kept". Keep `--no-log` OFF, as in r1.

## Read (only what the fix needs)
- The two notes: `out/2026-12-22/room/review/r1/fact-checker.json` (f1, f2, with pixel evidence).
- The director's answers: `out/2026-12-22/room/review/r1/debate.json` (each accept names the change).
- `out/2026-12-22/room/scene_plan.json` shots s4b (frames 652 to 708), s5a (709 to 809), s5b (810 to 941).
- `out/2026-12-22/room/handoff.md` (your r1 build) and `knowledge/PRODUCER_KIT.md` sections 5 and 6 if
  you need the tool calls. Never open the tools' source.

## The two fixes, exactly as the director wrote them (and nothing else)
f1 (C11, 150 m): in s5b, in EVERY frame from 840 to 941, the rerouted road's INNER edge sits wholly
outside the 150 m gold ring, with a visible strip of bare white ice between the gold line and the road's
inner edge at least a third of the road's width, all along the bend. No road surface, shoulder or road
shadow on or inside the ring. In r1 frame 941 the ring's left edge is at about x 324 and the road band
runs x 313 to 340. Either move the road bend outward in `custom/D142Film.tsx` (the route solver near
`minDist(mid) < 150` measures to the centerline: measure to the inner edge plus the ice strip instead),
or keep the road and cap the ring radius, so long as the inner road edge clears the gold line with ice
showing in frame 941 and the 150 M label, drift and SUSPECTED LAIR stay as the plan writes them. Check
frames 810 to 839 too: the growing ring must never overlap the road at any radius it draws through.
f2 (C10, 50 m): in s5a (709 to 809) AND s5b (810 to 941) the grader, body and blade, stays wholly outside
the seal's 50 m ring with at least one blade width of bare ice to the gold line in every frame, as s4b
ends (frame 705, `STOPY`). In r1 frames 720 to 750 it sits on the rim where the road crosses the ring.
Start s5a's grader from s4b's stopped position or farther out, and keep its new curve on the far side of
the drift from the seal. The seal's ring stays across the road, outside the bend.

Change nothing else: no other shot, label, colour, timing, camera move, sfx or kit event. Keep `kit.json`
as it is unless a fix truly needs it. Back up first: `film/D142Film_r1.tsx.bak` and `film/kit_r1.json.bak`.

## Build
1. Edit `out/2026-12-22/room/film/custom/D142Film.tsx` (and `kit.json` only if needed), then
   `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-22/room/film/custom`.
2. `python3 scripts/video_kit.py prep --plan out/2026-12-22/room/scene_plan.json --kit out/2026-12-22/room/film/kit.json --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/r1b/film.json`
3. Stills of frames 705, 709, 720, 735, 750, 765, 780, 795, 809, 810, 825, 840, 870, 900, 941 with
   `video_kit.py still ... --out out/2026-12-22/room/film/r1b/stills_check`. In each, MEASURE (pixels):
   the ring-150 left edge x and the road's inner edge x at the ring's horizontal diameter and at the
   closest point of approach (the ice strip in px), and the grader's nearest point to the 50 m ring's
   gold line (gap in px against the blade width in px). Fix and re-still until every frame passes.
4. `python3 scripts/video_kit.py render --engine out/velocity/engine/video-engine --film out/2026-12-22/room/film/r1b/film.json --out out/2026-12-22/room/film/r1b/silent.mp4`
5. `python3 scripts/video_kit.py voice --film out/2026-12-22/room/film/r1b/film.json --silent out/2026-12-22/room/film/r1b/silent.mp4 --copy out/2026-12-22/room/copy.json --out out/2026-12-22/room/film/r1b/animatic.mp4 --lane deck --edition 2026-12-22`
   (from cache; no Gemini take).
6. `python3 scripts/sound_check.py out/2026-12-22/room/film/r1b/animatic.mp4 --voice <the stem deck_reel wrote, e.g. out/2026-12-22/room/film/r1b/animatic.mp4.voice.flac>`
   and `python3 scripts/motion_check.py out/2026-12-22/room/film/r1b/animatic.mp4 --kind film --sheet out/2026-12-22/room/film/r1b/animatic.sheet.jpg`
   (`--sheet` takes a path). Both must pass. Optionally `film_preflight.py` as in r1 (it was 92/92).
7. `python3 scripts/director_room.py submit 2026-12-22 animatic out/2026-12-22/room/film/r1b/animatic.mp4 --stem out/2026-12-22/room/film/r1b/animatic.mp4.voice.flac`
   A refusal is a fix list; fix the picture and resubmit. Never edit a gate or the plan.
8. For the judge: full-size frames every 0.5 s (0, 15, 30, ... 930, 941) with
   `video_kit.py still ... --out out/2026-12-22/room/film/r1b/stills`, then
   `video_kit.py index --dir out/2026-12-22/room/film/r1b/stills --film out/2026-12-22/room/film/r1b/film.json`
   so `out/2026-12-22/room/film/r1b/stills/index.json` carries the words under each frame. The judge brief
   names exactly these paths.

## Hard calls on screen (unchanged)
C05 "60 M" / "120 M" with no reference surface. C16 Commission asked every three days, NMFS kept weekly.
No box, tag or overlay on a seal. Never 65 or 69. "lair" on screen. The drone is never "required".
House: no dashes, no emojis, straight quotes, "can't", no "gap", "matters" or "pattern".

Never publish, commit, push, or touch any model setting or cron-owned ledger. Report at most ten lines:
the animatic path, the submit result, sound and motion check results, for f1 the ring edge x, the road
inner edge x and the ice strip in px at frames 840, 870 and 941 (and the minimum over 840 to 941), for f2
the grader gap and blade width in px at frames 720, 735, 750 and 941 (and the minimum over 709 to 941),
the stills index path, the sheet path, Gemini takes spent (must still be 16), and the handoff path.

# Brief: director, deck Reel room, first-look debate (2026-12-27)

Edition 2026-12-27, lane deck, round `room`, debate_round 0. You answer the panel and, if your
answers change the film, write the changed plan. You write your files yourself with Bash or Write.
You never submit, render, voice, post or touch git, and you never touch
`/home/user/alaskaaicarousels/out/2026-12-27/slides/` or `/home/user/alaskaaicarousels/out/2026-12-27/render/`
(another runner is repairing the deck there).

Read first: `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 3, 5, 6, 7 and 8, and
the `submit debate` and `submit plan` parts of `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md`.

Inputs (all absolute):
- Moderator's merged list: /home/user/alaskaaicarousels/out/2026-12-27/room/moderator.json (written
  by the room-moderator just before you; every note id is in a merged item or in `dropped`)
- Panel notes it merged: /home/user/alaskaaicarousels/out/2026-12-27/room/panel/{naive-viewer,critic-swipe,critic-craft,fact-checker}.json
- Room record: /home/user/alaskaaicarousels/out/2026-12-27/room/brief.json, beats.json, narration.json
  (locked voice, 93 words, 34.10 s), voice_timing.json (syllable estimate, up to 0.6 s off), and the
  real word times in /home/user/alaskaaicarousels/out/2026-12-27/room/panel/transcript.json
- Current plan: /home/user/alaskaaicarousels/out/2026-12-27/reel/scene_plan.json (13 shots, 8
  compositions; the room's copy is room/scene_plan.json, same content), built by
  /home/user/alaskaaicarousels/out/2026-12-27/reel/build_plan.py from reel/snapped.json; every shot
  is drawn by /home/user/alaskaaicarousels/out/2026-12-27/reel/custom/V0Rule.tsx
- Stills: /home/user/alaskaaicarousels/out/2026-12-27/reel/stills/index.json (open frames by their
  absolute `file` paths); producer's notes: /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md
- Signed claims and the locked caption limits: room/brief.json claims, and the "LOCKED for room/copy"
  line in /home/user/alaskaaicarousels/out/2026-12-27/HANDOFF.md (rule unpublished and not in effect,
  OIRA changes unknown, 1,320 lb and 400 ft are proposal figures, no jobs, money or power stake, and
  per fact-checker:f1 nothing on screen may say the grant notice never names Alaska)

## What the room found

Three reviewers say the same thing: it plays like a slideshow (five of thirteen shots are one pale
card, centred, same header and chip, one angle and scale, lower 40 percent only snow), the hook has
no stake (frame 0 is a thin ruler, "165 days in review" is an abstraction, nobody in Alaska gains or
loses), and the clause vanishes (named at 2 s, unexplained until about 18.7 s, gone by the grants).

## Binding

- fact-checker:f1, f2, f3 are FACT flags: fix each exactly, never reject or counter them away. f1 cut
  "THE NOTICE NEVER NAMES ALASKA" (cleanest) or reword to what a source supports. f2 the label
  "2025 DRAFT, SECTION 1205" and the plan sentence behind it are wrong: fix both. f3 "unless waived"
  goes on the 50 percent row itself, legible before the shot cuts.
- naive-viewer:n5 is also tagged FACT (same 1205 label), so it can't be rejected either: answer it
  with accept or counter.
- Every merged item gets `accept` with `change`, `counter` with `change`, or `reject` with
  `reason`. `decision_log` names what you killed, changed and kept.

## Your room to move

A rebreak or a replan is open to you. Make this plan good enough to pass on its own, because the
room's own cap is tighter than three tonight: `director_room.py status` reads `round_cap: 1`
(review spend is at the cap less the flow critic's reserve), so the next judge score is likely the
one that releases the plan to render. Fix it now, not over rounds.
- Replan (shots only, voice kept): preferred. Break the one-card template: new angles inside a scene
  (R4), the lower frame used, the clause kept on screen as the recurring object from the hook to the
  payoff, a frame 0 that already shows the Alaska stake. Write it as the template in section 5,
  every shot with `line`, `words`, `purpose`, `camera.angle`, motion on a word.
- Rebreak or new words: allowed. A changed line needs the fact-checker's new signature and a paid
  re-voice (`revoice`, at most 2, 0 used; 11 of 18 Gemini takes left for this post). Keep line 1's
  number in its first six words and the pace 160 to 185 wpm, length at most 35 s. A rebreak that
  changes beats sends the film back to the panel, which the cap can't afford: prefer lines over beats.

## Write exactly these files

1. `/home/user/alaskaaicarousels/out/2026-12-27/room/debate.json` in the `submit debate` shape:
   moderator "room-moderator", director "director", the moderator's merged and dropped lists with
   your answers filled in (keep every note id where the moderator put it), decision_log.
2. If any answer is accept or counter (a replan is owed):
   `/home/user/alaskaaicarousels/out/2026-12-27/room/scene_plan_v2.json`, the full changed plan,
   validated by you until no hard fail:
   `python3 /home/user/alaskaaicarousels/scripts/scene_plan.py validate /home/user/alaskaaicarousels/out/2026-12-27/room/scene_plan_v2.json --voice /home/user/alaskaaicarousels/out/2026-12-27/room/voice_timing.json`
   plus `/home/user/alaskaaicarousels/out/2026-12-27/room/self_score.json` (every hard fail and all
   27 items yes or no, the plan field behind each no) and
   `/home/user/alaskaaicarousels/out/2026-12-27/room/replan.md`: shot by shot, what changes in
   V0Rule.tsx for the producer who builds it (what is drawn, where in the frame, what moves on which
   word, which shots are killed or new). A producer builds and renders the animatic from it.
3. Only if you change spoken words: `/home/user/alaskaaicarousels/out/2026-12-27/room/narration_proposed.json`
   (narration.json shape, three hook_options, line 0 one of them, fact_check left for the
   fact-checker) and the lines changed with the claim behind each in replan.md.

Your last message: at most ten lines, one per file written and what changed, plus `REPLAN: yes|no`
and `REVOICE: yes|no`.

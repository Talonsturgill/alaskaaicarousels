# Brief: deck Reel BUILD producer (velocity-producer, build stage), edition 2026-12-27

You are the BUILD producer for the nightly deck Reel of run 2026-12-27 (lane `deck`, not velocity).
Checkout: /home/user/alaskaaicarousels. Use absolute paths.

## Read first, in this order, and only these
1. /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md (the script stage's handoff: locked lines, open notes).
2. /home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md sections 1, 2 (submit voice, plan, animatic), 3, 5, 6, 7
   (`grep -n '^#'` lists them). Never open the tools' source; run any script with `--help`.
3. /home/user/alaskaaicarousels/knowledge/VELOCITY_FILM_CRAFT.md "The picture", and the BAR and THE AI TELLS
   sections of /home/user/alaskaaicarousels/prompts/velocity_routine.md.
4. /home/user/alaskaaicarousels/prompts/rules/video.md only if a rule above is unclear.
5. Facts come ONLY from /home/user/alaskaaicarousels/out/2026-12-27/room/brief.json (19 signed claims, mandatories)
   and /home/user/alaskaaicarousels/out/2026-12-27/claims.json. Beats: out/2026-12-27/room/beats.json (if the room
   wrote it under another name, `director_room.py status 2026-12-27` and room/state.json say).

## Where the room stands (done by the phase runner)
- Signed: narration.json at /home/user/alaskaaicarousels/out/2026-12-27/narration.json (fact-checker fixes applied,
  `fact_check {by: fact-checker, lines_sha256, open_flags: []}`, `reel_voice.py --lint --film` clean, 94 words,
  18/13/16/17/13/17). copy.json sits beside it: /home/user/alaskaaicarousels/out/2026-12-27/copy.json.
- Brief and beats submitted; the room is at round `voice`. Do not change a spoken line: a changed line needs a new
  fact-checker signature, and you can't get one (see the pace rule below).

## Your stage: steps 3 and 4 of your agent file, then STOP
This is the DECK lane, which is not panel-free or room-free: after `submit animatic` the room moves to round
`room`, where the full panel (naive-viewer, critic-swipe, critic-craft, fact-checker) reads the animatic, you (a
later producer) answer as director, and the video-judge scores the plan. `director_room.py approved` exits 0 only
after that, and nothing renders before it ("Render only what passed"). So this stage ends when `submit animatic`
is accepted. The final render, `video_kit.py voice ... --square-out` (the square version) and `director_room.py cut`
are the NEXT producer's stage after the plan passes. The deck's Pinterest pin is made from the slides by a later
phase, not by you.

1. VOICE. Paid Gemini takes for this post: 18 (0 spent; check with
   `python3 -c "import sys; sys.path.insert(0,'scripts'); import reel_voice; print(reel_voice.spent('2026-12-27'), reel_voice.spent('reel'))"`).
   Carried takes from 2026-12-12 sit in out/paid/carried/; reel_voice.py reuses any cached or carried take before it
   pays, so never delete or re-roll a take by hand. Voice ONCE:
   `python3 scripts/deck_reel.py --film x --measure --copy out/2026-12-27/copy.json --out <scratch>/x.mp4`.
   Build the takes result.json (kit sheet "The takes result.json") from the measured takes.
2. PACE, against the 35 s cap. Compute length_s and `wpm = 60 * 94 / (length_s - 0.15)` before you submit.
   It must land 160 to 185 wpm and length_s at most 35.0 (94 words leaves little room at 160 wpm: about 35.4 s).
   If it fits: `python3 scripts/director_room.py submit 2026-12-27 voice out/2026-12-27/narration.json <result.json>`.
   If it runs long or slow: never time-stretch, never re-voice, never edit the lines. Write the measured seconds per
   line and one proposed trim per long line into room/handoff.md (the script stage offered cutting "final" from
   line 3, "Still, the final text isn't published..."; any trim must keep "Alaska's" and "clause" in line 1's
   first 9 words and keep the number first), and STOP: the orchestrator's fact-checker re-signs first.
   If the room itself refuses the voice, the refusal text is the fix list; record it in handoff.md.
3. PLAN against room/voice_timing.json by "The picture": a different composition per beat, every action on its
   word, the protagonist acting, exact numbers from the claims, J cuts, a payoff hold on the payoff_frame (the rule's
   dated timeline with the Federal Register publication box still blank beside the grant clock reading February
   19th, 2027), a loop. The first shot is already acting at frame 0 and keeps moving to second 3. Then
   `scene_plan.py validate` clean, `video_kit.py music --plan ... --edition 2026-12-27 --voice room/voice_timing.json`
   (no `--lane velocity`; it picks and logs the track), validate again.
4. `python3 scripts/film_preflight.py --plan ... --timing ... --narration out/2026-12-27/narration.json --claims out/2026-12-27/claims.json`
   until it passes (92). Stills of every shot (`video_kit.py still`, which writes stills/index.json); look at each,
   one at a time, against the craft list and THE AI TELLS, fix. Then the animatic (`video_kit.py render`, then
   `video_kit.py voice ... --edition 2026-12-27 --no-log`), `submit plan`, `submit animatic` with `--stem`.

## The film stands on its own coded shots
It does NOT need the finished slides. The art runner is building /home/user/alaskaaicarousels/out/2026-12-27/slides
right now: never read, write, wait on or render from that folder. You may match the deck's look from
out/2026-12-27/storyboard.md (gold only on accents, Instrument Serif + Archivo + JetBrains Mono, the sheet over the
land) and use the same terrain sources (assets/geo, DEMs named there). Every map label comes from
assets/geo/ak-gazetteer.json and passes `geo_check.py`; a map is code.

## Engine and machine (shared with a running art build)
- Engine: /home/user/velocity-worktree/out/velocity/engine/video-engine (npm ci done, browsers present; the velocity
  lane has no films tonight). Install with `video_kit.py install --engine <that> --custom <your dir>`; it keeps
  other editions' files. Name your components `V0<Name>.tsx` (velocity editions use 1 to 3).
- Work folder: /home/user/alaskaaicarousels/out/2026-12-27/reel/ (scene_plan.json, kit.json, custom/, stills/,
  animatic). Not the velocity worktree's out/velocity/.
- The box has 4 cores and 15 GB, and the slide build renders at the same time. Render with `--concurrency 2`, one
  render at a time, stills in small frame batches, and keep your processes under about 6 GB. Check `uptime` and
  `free -g` before a render; if load is over 3, wait for it with one blocking `sleep` sized to the art build, never a
  loop of short ones. Never kill a process you did not start.

## Locked facts you must not break (from brief.json mandatories)
The rule is not published and not in effect; "Consistent with Change" is a label with no change described; the
Alaska clause is 2025 draft language and its survival is unknown; 1,320 lb and 400 ft, if shown, are the draft's
figures; the December 7th deadline, if shown, is DRONELIFE's; 165 days is derived (July 10th to December 22nd); the
grants never mention Alaska (eligibility only, federal share up to 50 percent unless waived, request up to 75
percent); no jobs, money or power stake; Petersburg is not in the film. House rules on every on-screen string: no
dashes, no colons or semicolons in prose, ordinal dates month first with this year dropped, "can't", never "gap",
"matters" or "pattern".

## Review budget
The deck's flow review is not yet written, so the room's film rounds stop three points under the review cap
(START.md, THE COST OF A RUN item 10). Write the first draft to pass on its own.

## At the STOP
Write /home/user/alaskaaicarousels/out/2026-12-27/room/handoff.md (replace the script stage's content with yours,
keeping its open notes that still hold): done and locked with file names, the next step `director_room.py status
2026-12-27` prints, the panel it names, open notes, the track picked, the stills index path for the reviewers, and
Gemini takes left. End with a report of at most ten lines. Never publish, commit or push.

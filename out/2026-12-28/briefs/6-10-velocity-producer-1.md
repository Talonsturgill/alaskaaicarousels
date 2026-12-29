# Brief: deck Reel producer, BUILD stage (No.147, 2026-12-28)

You are a NEW `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-28`), stage BUILD
(your agent file's step 3 onward). Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-ybgeoi.
Never touch `/home/user/velocity-worktree`. Never publish, commit or push. A Phase 7 art runner works in
parallel: never write in `out/2026-12-28/slides/`, `out/2026-12-28/slides_src/`, `out/2026-12-28/render/` or
`assets/js/` (you may READ finished slide art in `out/2026-12-28/slides/` to draw on it).

## Read first (paths only)
- `out/2026-12-28/room/handoff.md` (the script stage's handoff) and `.claude/agents/velocity-producer.md` steps 3 to 5, 7
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture"; `knowledge/PRODUCER_KIT.md` sections 1, 2 (voice, plan, animatic,
  the render-only hard fails), 5 to 7 (`grep -n '^#'` it); THE AI TELLS in `prompts/velocity_routine.md`
- Facts ONLY from `out/2026-12-28/room/brief.json` (13 signed claims) and `out/2026-12-28/claims.json` C86 to C110
- `out/2026-12-28/copy.json`, `out/2026-12-28/storyboard.md` (deck header, claims index, CRAFT PLAN for the look)

## The signed script (do not change a word)
`out/2026-12-28/narration.json` is SIGNED by fact-checker-2: `fact_check.lines_sha256`
56d446e4775503902f593195fad8326554b11a6aaf8c27555894b2f3581c1dc0 is the sha of the five lines as the checker worded
them. Lint `python3 scripts/reel_voice.py --lint out/2026-12-28/narration.json --film` prints clean, 87 words.
Any changed line voids the signature: if a gate forces a word change, STOP and say so in handoff.md, never re-sign it.
hook_stake is "Alaska transmission" (the checker's line 1 puts "lines" at token 10, past the 3 s hook window).

## Steps
1. Voice once: `python3 scripts/deck_reel.py --film <x> --measure --copy out/2026-12-28/copy.json --out <x>`
   (nothing is written), build the takes result.json, `python3 scripts/director_room.py submit 2026-12-28 voice
   out/2026-12-28/narration.json <result.json>`. Pace lock 160 to 185 wpm, length at most target_runtime_s 32 x 1.3.
   Gemini takes: 0 spent of 18 for this post (check `reel_voice.spent('2026-12-28')`). Pace refusal: say so in
   handoff.md and stop; the words are signed.
2. Plan against `out/2026-12-28/room/voice_timing.json` per "The picture", `scene_plan.py validate` clean,
   `video_kit.py music --plan ... --lane deck --edition 2026-12-28 --voice ...` (lane deck, never velocity), validate again.
3. `film_preflight.py --plan ... --timing ... --narration out/2026-12-28/narration.json --claims out/2026-12-28/room/brief.json`
   until it passes, stills of every shot checked against the craft list and THE AI TELLS, then the animatic
   (`video_kit.py render` + `video_kit.py voice --lane deck --no-log`), `submit plan`, `submit animatic`.
4. STOP when the room moves to `room` (the deck lane's full panel reads the animatic first): write
   `out/2026-12-28/room/handoff.md` (done and locked with file names, the stills index path
   `.../stills/index.json`, the next step `director_room.py status` prints, open notes, Gemini takes left) and end
   with at most ten lines. Never write a score, notes for a reviewer or film_review.json.

## Locks (break none, on screen or spoken)
- PROPOSED rule, a draft, never final or in effect. Every SI picture or caption string is preamble language
  ("DOE says in the proposal"); SI is "Super Intelligence", never glossed as AI. SI "may qualify, with conditions",
  never "covered". The definitions list never defines SI (C96).
- Comments "60 days after publication", no calendar deadline, no FR page, docket number or RIN. Webinar January 27th.
- AEA says the 170-mile Willow to Healy Intertie "operates at 138 kV" (C108, C109); never "built for" or "designed for"
  345 kV. Clearing the 69 kV bar is not review of its equipment. No route, towers, substations or right-of-way drawn.
- EO 14421 "does not name" Alaska. Nothing says existing gear must be removed; no affected equipment list, no utility
  reaction, no cost, no penalties (C106 out of every string). Maps only from `assets/geo/ak-gazetteer.json` and
  `scripts/geo_check.py`, drawn in code.
- House rules: no dashes, no colons or semicolons on screen, ordinal dates without the year, "can't" never "cannot",
  banned words gap/matters/pattern, no emojis, straight quotes.

## UPDATE (lead, supersedes anything above that conflicts)
- The first voicing was refused at 142 wpm. narration.json now holds five NEW shorter lines (80 words or fewer), signed by fact-checker-3 (briefs/results/deck_reel_script_sign_2.json). Voice them once, submit voice, then do the rest of the BUILD stage. 13 paid takes were left before this voicing.
- Line 2 speaks "one thirty-eight" with no unit: the screen under it must show "138 kV" and "AEA".
- Align room/beats.json summaries with the new lines where the plan validator reads them.
- If the voice is refused again on pace, do not change words; report the measured seconds per line.
- The video engine is already cloned and installed at out/velocity/engine/video-engine.

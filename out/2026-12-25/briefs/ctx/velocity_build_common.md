# Common rules for the three velocity BUILD producers (2026-12-25 run, editions land Sat Dec 26)

You are a NEW `velocity-producer`, BUILD stage only (agent file steps 3 to 5 and the pin, step 7).
Work ONLY in the velocity worktree `/home/user/velocity-worktree` (detached main). Never touch
`/home/user/alaskaaicarousels` (the deck's art build runs there). Never publish, commit or push. Never write
or edit a score or film_review.json. Absolute paths; cwd resets between Bash calls.

## Read first (paths only, in this order)
1. Your room's `handoff.md` (path in your brief), whole. The section "Fact-check applied" is the latest
   state and its signed lines supersede anything above it.
2. `.claude/agents/velocity-producer.md` steps 3 to 7.
3. `knowledge/VELOCITY_FILM_CRAFT.md` "The picture"; `knowledge/PRODUCER_KIT.md` sections 1 (commands you
   run), 2 (submit voice, plan, animatic, approved, cut), 4 and 5 to 7 (`grep -n '^#'`, read by line range).
   Never read the tools' source beyond a 40-line look at one function (agent_guard refuses it).
4. THE AI TELLS in `prompts/velocity_routine.md` (grep the heading).
5. Your edition's `out/velocity/<edition>/claims.json` (each claim's `notes` binds; `killed` stays out of
   every frame) and `narration.json` / `copy.json` beside it.

## The signed script is locked
`out/velocity/<edition>/narration.json` carries `fact_check {by: fact-checker, lines_sha256}`. Do not change
a word of `lines`: a changed line voids the signature and the room refuses it. On-screen text uses only
numbers and words in the lines or in signed claims.

## Steps
- Voice once: `python3 scripts/deck_reel.py --film x --measure --copy out/velocity/<edition>/copy.json --out x`
  (cached takes reused later), then `director_room.py submit <edition> voice ...` per the kit sheet. If the
  voice lock is refused on pace, the kit sheet says what a revoice may change; never stretch audio.
- Plan `scene_plan.json` against `voice_timing.json`, `scene_plan.py validate`, `video_kit.py music --plan
  ... --edition <edition> --voice ...`, validate again, `film_preflight.py` to 92, stills of every shot
  (look at each against the craft list and THE AI TELLS), animatic, `submit plan`, `submit animatic`.
- Once `director_room.py approved <edition>` exits 0: render (kit `video-kit/README.md`; engine clone and
  node_modules already at `/home/user/velocity-worktree/out/velocity/engine`, reuse it, no new clone),
  `video_kit.py voice ... --lane velocity --edition <edition> --square-out ...`, keep action and captions
  inside y 90 to 1270.
- Pin: wordless `out/velocity/<edition>/pin_art.png`, `scripts/pinterest_pins.py compose` (title Alaska
  first, at most 70 characters), route from `python3 scripts/pinterest_route.py <edition>`.
- `director_room.py cut <edition> out/velocity/<edition>/reel.mp4 --stem <voice stem> --square
  out/velocity/<edition>/reel_square.mp4` WITHOUT `--score` (sound, motion, transcript checks). Fix what it
  routes back before you stop.

## Budget and clock
Gemini 18 paid takes for this post, 60 for the run (0 spent on all three editions so far; three builds run
in parallel, so spend only the one voicing). Room deadline 2026-12-26T10:10:30Z (three hours from init).
A render that breaks: `velocity.py ladder --event render_failed`. Never a photo post for a gate refusal.

## STOP
After `cut` without `--score` runs clean (or its routed fixes are done): append to the room's `handoff.md`
(done and locked with file names, the next step `director_room.py status` prints, the cut's path and SHA,
the track, the stills index path `.../stills/index.json` for the judge, open notes for the caption writer,
Gemini takes left) and end with at most ten lines. The video-judge scores the cut next.

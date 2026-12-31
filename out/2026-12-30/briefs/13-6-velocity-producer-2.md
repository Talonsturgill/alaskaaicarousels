# Brief: velocity producer, SCRIPT stage, edition 2026-12-30-velocity-2 (run No.149, 2026-12-30, Phase 13.6 backstop)

You are the `velocity-producer` for edition `2026-12-30-velocity-2`, lane `velocity`, stage SCRIPT only.
Work ONLY in the velocity worktree `/home/user/velocity-worktree` (detached on origin/main); never touch the run
checkout's branch. Never publish, commit or push.

## Read (paths only)
- `/home/user/alaskaaicarousels/.claude/agents/velocity-producer.md` (steps 1 and 2 are yours)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Story and stakes: `out/velocity/2026-12-30-velocity-2/pick.md`, the LAST section only ("PHASE 13.6 backstop
  sweep"). Everything above it is the dead DOT mobile data center story: never use it.
- Facts ONLY from `out/velocity/2026-12-30-velocity-2/claims.json` (C01 to C19, claims_check PASS) and its `killed`.
  A fact-checker re-verifies it in parallel (briefs/13-6-fact-checker-2.md); if an id you used dies, the orchestrator
  sends the fix to the build stage.
- View tie-break only: `/home/user/alaskaaicarousels/out/2026-12-30/view_scorecard.txt`

## Room
`python3 scripts/director_room.py init 2026-12-30-velocity-2 --lane velocity` (if a room from the dead story exists,
`status` it first and start this story's brief fresh), then brief.json (claims with source_url and quote) and
`submit brief`, beats (five to eight, BUT/THEREFORE) and `submit beats`. Narration at
`out/velocity/2026-12-30-velocity-2/narration.json` plus `copy.json` (`document_title`, `deck_summary_line`):
written for 160 to 185 words a minute with a 35 s cap, so 95 words at most, lines 13 to 18 words. A number in the
first six words said the way a person says it ("About one point seven million dollars" or "One point six nine
million dollars"), who and stake said by 3.0 s (`hook_who`, `hook_stake`: Alaska, its treasury, its teens and
parents), `hook_options`, `pause_before_s` 0.6 to 0.8 on the last line. Lint `python3 scripts/reel_voice.py --lint
out/velocity/2026-12-30-velocity-2/narration.json --film` until clean. voice_mode is FALSE (standard voice).
Spend no Gemini take and no paid voice in this stage: nothing is voiced before the fact-checker signs.

## Locks (break none)
- Alaska's number is $1,690,455.26 total (C03), paid in eight annual installments (C05) to the Department of Law and
  deposited in the state treasury (C06). Initial $208,622.25 (C04). Never the $337 million or $350 million totals
  (killed: two figures). Never say what Alaska will spend it on; C19 is Snap's list for states in general, attributed
  to Snap.
- 38 attorneys general (C02); Snap's release says 39 because it counts Nevada. Alaska signed December 30th (C07);
  name Angie Kemp only as Acting Attorney General on the signature block. Her quote is killed.
- The AI element in the agreement's own words: "age prediction models" (C11), a predicted age that controls (C10),
  "facial age estimation technology" named as one commercial method (C12, not chosen: never say Snap will scan
  Alaskan teens' faces), on-device nudity detection within 18 months (C14) with "a significant false positive rate"
  (C15), and My AI left out of the released claims (C13). Never say the agreement says "AI" about age checks, never
  call My AI a chatbot unless the fact-checker adds a primary that does, and never say any state is suing over My AI.
- Dates ahead: effective February 1st, 2027 (C08), framework within one year of that (C09), court approval in each
  state still needed (C18). Teen night mode 12 a.m. to 6 a.m. device local time (C16); "Alaska time" is framing.
- Stake is money: say only what the claims carry; the who sentence in pick.md is framing, not a claim.
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates without the year when it is this
  year ("December 29th"), the year only for 2027, "can't" never "cannot", never gap, matters or pattern.

## STOP
After the lint is clean, write `out/velocity/2026-12-30-velocity-2/room/handoff.md` (or the room folder `status`
names: done and locked with file names, the next step `director_room.py status` prints, open notes, Gemini takes
left) and end with at most ten lines. The orchestrator's fact-checker signs narration.json next; a NEW build
producer does steps 3 onward. The engine clone is ready at `out/velocity/engine/video-engine` (npm ci done); v1 and
v3 share it under flock /tmp/alaska-velocity-engine.lock.

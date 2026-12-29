# Brief: deck Reel producer, SCRIPT stage (No.147, 2026-12-28)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-28`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-ybgeoi. Never touch `/home/user/velocity-worktree`.
Never publish, commit or push. A Phase 7 art runner works in parallel: never touch `out/2026-12-28/slides/`,
`out/2026-12-28/slides_src/`, `out/2026-12-28/render/` or `assets/js/`.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (your steps 1 and 2 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Facts ONLY from `out/2026-12-28/claims.json`, claims C86 to C110 (this story; C01 to C85 are other stories, never use them)
- Released copy `out/2026-12-28/copy.json` (caption, first comment, slides with the four corrections applied) and the
  deck plan `out/2026-12-28/storyboard.md` (deck header, claims index, the "Honesty" line)
- `out/2026-12-28/HANDOFF.md`, the section "Phase 4 reopened for the DOE bulk-power rule" and the LOCKS line under "Selection locked, Phase 5 start"

## Room
Already open: `python3 scripts/director_room.py status 2026-12-28` (room `out/2026-12-28/room`, round cap 3).
Next step it prints: write `brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s,
claims with source_url and quote) and `submit 2026-12-28 brief brief.json`; then beats (five to eight, BUT/THEREFORE)
and `submit beats`. Then narration at `out/2026-12-28/narration.json` (beside copy.json, deck_reel.py reads it there),
number first in the first six words, said the way a person says it ("Sixty-nine kilovolts" style, check the opener
lint), lines 13 to 18 words, `hook_options`, `hook_who`, `hook_stake`, `pause_before_s` 0.6 to 0.8 on the last line.
Lint with `python3 scripts/reel_voice.py --lint out/2026-12-28 --film` until clean.
voice_mode for this edition is FALSE (house voice). Gemini takes: 0 spent of 18 for this post; spend none in this stage.

## Locks (from claims, selection and the storyboard; break none)
- It is a PROPOSED rule, a draft, never final or in effect. Say "proposed" or "draft" early.
- Every SI or LLM sentence is preamble language and opens "DOE says in the proposal" (or "it adds"). SI is
  "Super Intelligence" as DOE spells it; never gloss SI as AI or as the rule's AI. DOE doesn't define it (C96).
- Comments are due "60 days after publication". Never a calendar deadline date. No Federal Register page cite,
  no docket number, no RIN in spoken or on-screen copy. Webinar January 27th, 2027 at 2 p.m. Eastern (C101).
- AEA says its 170-mile Intertie between Willow and Healy "operates at 138 kV" (C108, C109). Never "built for" or
  "designed for" 345 kV. No route, structures, towers, substations or right-of-way described or shown.
- EO 14421 (August 26th) "did not name" Alaska; never "left out" or "excluded" (C91, C92).
- Covered transactions start after August 26th; DOE sets no requirements for gear acquired or installed before
  then (C93, C94). Never say existing Railbelt gear must be removed, and never list affected Alaska equipment.
- No Alaska utility reaction, no ratepayer cost, no penalties (C106 stays out of every reader-facing string).
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates without the year ("August 26th"),
  "can't" never "cannot", banned words gap/matters/pattern, no question hook, no "it's not X, it's Y".

## STOP
After the lint is clean: write `out/2026-12-28/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes, Gemini takes left) and end with at most ten lines. The orchestrator's
fact-checker signs narration.json next (`fact_check: {by, lines_sha256}`); a NEW build producer does steps 3 onward.
The build stage may draw on the deck's finished slide art in `out/2026-12-28/slides/` once Phase 7 renders it.

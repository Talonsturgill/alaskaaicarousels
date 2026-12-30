# Brief: deck Reel producer, SCRIPT stage (No.148, 2026-12-29)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-29`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-737gtq. Never touch `/home/user/velocity-worktree`.
Never publish, commit or push. A Phase 7 art runner works in parallel: never touch `out/2026-12-29/slides/`,
`out/2026-12-29/slides_src/`, `out/2026-12-29/render/` or `assets/js/`.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (your steps 1 and 2 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Facts ONLY from `out/2026-12-29/claims.json`, claims C01 to C18, C65 to C72, C76 and C77 (this story; C19 to C64
  and C73 to C75 are other stories, never use them). Read its `killed` list too.
- Released copy `out/2026-12-29/copy.json` (caption, first comment, slides with the three corrections applied) and the
  deck plan `out/2026-12-29/storyboard.md` (Deck header, its "Geography rule" and "Honesty" lines, Claims index)

## Room
Already open: `python3 scripts/director_room.py status 2026-12-29` (room `out/2026-12-29/room`, round cap 3).
Next step it prints: write `brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s,
claims with source_url and quote) and `submit 2026-12-29 brief brief.json`; then beats (five to eight, BUT/THEREFORE)
and `submit beats`. Then narration at `out/2026-12-29/narration.json` (beside copy.json, deck_reel.py reads it there),
number first in the first six words, said the way a person says it ("One point six five percent" style, check the
opener lint), lines 13 to 18 words, `hook_options`, `hook_who`, `hook_stake`, `pause_before_s` 0.6 to 0.8 on the last
line, and `claims_by_line`. Lint with `python3 scripts/reel_voice.py --lint out/2026-12-29 --film` until clean.
voice_mode for this edition is FALSE (house voice). Gemini takes: 0 spent of 18 for this post; spend none in this stage.

## Locks (from claims, selection, the storyboard and the copywriter; break none)
- The notice (FR Doc. 2026-26456) sets the 2027 standard ex-vessel prices behind the 1.65 percent fee. Its only "AI"
  is the Aleutian Islands subarea (C72) and it never mentions artificial intelligence. Say the turn plainly.
- The fee funds "observers and electronic monitoring systems in partial coverage" (C04); that is the only thing the
  film says the fee pays for. "Video" is always the plan's word (C69), never the notice's.
- The AI project ("Scaling AI tools" for EM videos, C65) is one of five EM projects NMFS "intends to support" in 2027,
  all behind "Pending availability of staff resources" (C66, C67). Never "funded", "started", "paid by the fee", and
  never AI reviewing anything now. Never set the invoice against the AI project as if one pays for the other. No ADP
  budget figure and no day for the plan (date_is_placeholder: never say November 17th or any plan date).
- Dates: prices take effect January 1st, 2027; invoices by January 15th, 2028; fees due by February 15th, 2028
  (C05 to C07). These keep their years because they are not this year. The bill for 2027 landings comes in 2028.
- Prices are Alaska-wide: no price belongs to a port, no place is the fee's boundary. Halibut $9.05 headed and gutted
  weight, sablefish $2.33 round weight, never "per pound" for either. Groundfish "per pound, round weight" (C70).
  Any per-pound fee line carries "round weight" and keeps "under" (C76 pollock under a fifth of a cent, C77 Pacific
  cod under two thirds of a cent), never rounded up. Never "every landing" (say "landings subject to the fee"),
  never "34 species", never "cameras".
- Places only from `assets/geo/ak-gazetteer.json` (the storyboard's list); no Alaska Peninsula, Shelikof, Chignik,
  Akutan or Chugach.
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates, "can't" never "cannot", banned words
  gap/gaps/matters/pattern/patterns, no question hook, no "it's not X, it's Y", no first person, no brand claims.

## STOP
After the lint is clean: write `out/2026-12-29/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes for the fact-checker, Gemini takes left) and end with at most ten lines.
The orchestrator's fact-checker signs brief.json and narration.json next (`fact_check: {by, lines_sha256}`); a NEW
build producer does steps 3 onward. The build stage may draw on the deck's finished slide art in
`out/2026-12-29/slides/` once Phase 7 renders it.

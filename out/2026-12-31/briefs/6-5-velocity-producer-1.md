# Brief: deck Reel producer, SCRIPT stage (No.149, 2026-12-31)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-31`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-ufosnd. Never touch `/home/user/velocity-worktree`
(other agents own it). Never publish, commit or push. The copy chamber works in parallel and will write
`out/2026-12-31/copy.json` and `caption.txt`: never write either. Never touch `out/2026-12-31/slides/`,
`out/2026-12-31/slides_src/`, `out/2026-12-31/render/` or `assets/js/`.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (your steps 1 and 2 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Facts ONLY from `out/2026-12-31/claims.json`, claims C35 to C37, C40 to C50 (Fairbanks), C23, C26, C27, C28, C30
  (Sitka), C87, C88 (Petersburg) and C92 (the governor). Read its `killed` list too. C01 to C22 and C51 to C86
  are other stories: never use them. Never use C38 (the agenda's 7 to 0 is not a vote on the moratorium).
- The deck plan `out/2026-12-31/storyboard.md`: Deck header (Thesis, Arc, UPDATE framing, Honesty, Geography rule),
  the Claims index, and each slide's field 2 COPY. The film tells the deck's story; it is not the deck's slides.

## Room
Already open: `python3 scripts/director_room.py status 2026-12-31` (room `out/2026-12-31/room`, round cap 3).
Next step it prints: write `brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s,
claims with source_url and quote) and `submit 2026-12-31 brief brief.json`; then beats (five to eight, BUT/THEREFORE)
and `submit beats`. Then narration at `out/2026-12-31/narration.json` (beside where copy.json will be; deck_reel.py
reads it there), number first in the first six words, said the way a person says it ("January fourteenth" or
"Twenty-three of twenty-four" style, check the opener lint), lines 13 to 18 words, `hook_options`, `hook_who`,
`hook_stake`, `pause_before_s` 0.6 to 0.8 on the last line, and `claims_by_line`. Lint with
`python3 scripts/reel_voice.py --lint out/2026-12-31 --film` until clean.
voice_mode for this edition is FALSE (house voice). Gemini takes: 0 spent of 18 for this post; spend none in this
stage. Paid takes carried from the missed 2026-12-30 run sit in out/paid/carried/ and reel_voice.py reuses them
first; never delete them.

## Locks (from claims, selection.md and the storyboard; break none)
- This is an UPDATE of No.125 (November 26th). The news: Ordinance 2026-42 was introduced in revised form
  December 17th (C35), the January 7th Committee of the Whole packet was posted December 31st with the ordinance as
  item 4c and six attachments (C40, C41), and the public hearing is January 14th (C37). Staff counted 24 written
  public comments, 23 supporting the moratorium or opposing data centers, one opposing it (C48): keep the OR whole.
  The thresholds (5 MW, more than 40,000 square feet gross), the June 30th, 2028 end, December 31st, 2027 in the first
  draft and the ten-month study (C42 to C46) are recap: one beat at most.
- The borough's own AI sentence (C50) may be quoted verbatim: "prior to growing demand from artificial intelligence
  creating a need for physical infrastructure", about a plan last updated in 2005.
- Fairbanks 2026-42 is introduced and set for hearing: never "passed", "adopted" or voted at the Assembly. Never
  "five amendments", never Hall's argument, never 50,000 square feet, never "most asked for a ban", never the 100 to
  300 homes per megawatt figure.
- Sitka gets ONE beat (story_guard: REPEAT on LinkedIn): KCAW reports the Assembly passed it unanimously on first
  reading December 29th, a year with an optional six month extension, final approval still owed. Never "final",
  never a tally. Petersburg, if used, is one attributed line: adopted 5 to 2, per KFSK, expires September 30th, 2027.
  The governor (C92), if used, is one line attributed to Alaska Public Media, "no specifics yet".
- Places only from `assets/geo/ak-gazetteer.json`: Fairbanks, Sitka, Petersburg (and Eielson Air Force Base or North
  Pole only if a claim names them, which none does tonight).
- Dates: "January fourteenth" and "December seventeenth" drop the year; "June thirtieth, 2028" and "September
  thirtieth, 2027" keep theirs. Numbers said as a person says them ("five megawatts", "forty thousand square feet").
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates, "can't" never "cannot", banned words
  gap/gaps/matters/pattern/patterns, no question hook, no "it's not X, it's Y", no first person, no brand claims.

## STOP
After the lint is clean: write `out/2026-12-31/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes for the fact-checker, Gemini takes left) and end with at most ten lines.
The orchestrator's fact-checker signs brief.json and narration.json next (`fact_check: {by, lines_sha256}`); a NEW
build producer does steps 3 onward. The build stage may draw on the deck's finished slide art in
`out/2026-12-31/slides/` once Phase 7 renders it.

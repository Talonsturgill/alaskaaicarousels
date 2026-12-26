# Common rules for the three velocity SCRIPT producers (2026-12-25 run, editions land Sat Dec 26)

Work ONLY in the velocity worktree `/home/user/velocity-worktree` (detached fresh main). Never touch
`/home/user/alaskaaicarousels` (the deck's checkout, art build running there). Never publish, commit or push.
Use absolute paths; cwd resets between Bash calls (`cd /home/user/velocity-worktree && ...`).

## Read (paths only, in this order, nothing else first)
- `.claude/agents/velocity-producer.md` (you are the SCRIPT producer: steps 1 and 2 only)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script" (and your budget)
- `knowledge/PRODUCER_KIT.md` sections 2 (init, submit brief, submit beats) and 3 (narration.json, lint,
  opener_problems, film_problems, limits at the voice lock). `grep -n '^#'` it, read by line range.
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Your edition's `out/velocity/<edition>/pick.md` and `out/velocity/<edition>/claims.json`. Facts ONLY from
  claims.json, and each claim's `notes` field is binding (softening, wording, what not to say). Everything in
  its `killed` list stays out of every line, beat and the brief.

## Room (already open, initialised 2026-12-26T07:10:30Z; the three-hour room deadline runs from then)
`python3 scripts/director_room.py status <edition>` prints the next step (round `brief`). Room files live in
`out/<edition>/room/`. Narration and copy live in `out/velocity/<edition>/` (narration.json, copy.json).

1. brief.json: proposition (exactly one sentence), viewer, payoff_frame, mandatories, target_runtime_s
   (aim 30), claims `{id, text, source_url, quote}` copied from claims.json (`claim`, `source_url`,
   `verbatim`) for every claim the film uses, and `fact_check {"by": "fact-checker", "signed": [those ids],
   "open_flags": []}`: the run's fact-checker agent wrote and signed claims.json and claims_check.py PASSED
   it. `producer` must differ from fact_check.by. `submit <edition> brief <path>`.
2. Beats: five to eight, each one sentence, `traces_to` claim ids, BUT/THEREFORE links (never two AND THEN
   in a row), payoff_frame. `submit <edition> beats <path>`.
3. narration.json by "The script": number first in the first six words said the way a person says it,
   `hook_who` and `hook_stake` spoken inside the first ~9 words, one fact a sentence, four to six lines of
   13 to 18 words, 95 words at most, `pause_before_s` 0.6 to 0.8 on the last line, `hook_options` (3+,
   lines[0] among them), voice Sulafat, `pronunciations` for any Alaska or proper name Gemini may miss.
   Leave `fact_check` with `"by": ""` and `"lines_sha256": ""`: the orchestrator's fact-checker signs it.
   Also `out/velocity/<edition>/copy.json` with `document_title` and `deck_summary_line`.
   Lint: `python3 scripts/reel_voice.py --lint out/velocity/<edition>/narration.json --film` until clean.
   Spend NO Gemini takes in this stage (0 of 18 spent for each edition, 0 of 60 for the run).

## House rules on every spoken and written word
No em or en dashes, no colons or semicolons, no spaced hyphen. Ordinal dates, month first, year dropped
when it is this year ("December 23rd"; "January 4th, 2027" keeps its year). "can't", never "cannot".
Never "gap", "gaps", "matters", "pattern", "patterns". No "it's not X, it's Y". No question opener, no
follow or subscribe line. No brand claims. Never say or hint how the newsroom works (no AI agents, bots,
small team). Narration is the standard house voice on all three (voice mode applies only to captions).

## STOP
After the lint is clean: write `out/<edition>/room/handoff.md` (done and locked with file names, the
next step `director_room.py status` prints, open notes for the build producer and the caption writer,
Gemini takes left) and end with at most ten lines. Next, the orchestrator's fact-checker signs
narration.json (`fact_check: {by, lines_sha256}`) and a NEW build producer does steps 3 onward with the
night's engine install at `/home/user/velocity-worktree/out/velocity/engine`.

# Brief: deck Reel producer, SCRIPT stage (No.146, 2026-12-27)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-27`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-rrakdm. Never touch `/home/user/velocity-worktree`
and never touch `out/2026-12-27/slides/` (the art runner is building it). Never publish, commit or push.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (steps 1 and 2 apply; the lane is `deck`, the room is already open)
- `knowledge/VELOCITY_FILM_CRAFT.md` "## The script"; `knowledge/PRODUCER_KIT.md` sections 2 and 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (lines about 145, 181, 212)
- Facts ONLY from `out/2026-12-27/claims.json`, claims C01 to C25 (S13 the Part 108 rule, S14 the USDOT grants)
- Released copy `out/2026-12-27/copy.json` (post_copy, slides[]) and the deck plan `out/2026-12-27/storyboard.md`
  (deck header, claims index, the nine slides' COPY and reader takeaways)
- `out/2026-12-27/selection.md` "## Locked notes for the room and copy" (lines 39 to 50)

## Room
Open: `python3 scripts/director_room.py status 2026-12-27` (room `out/2026-12-27/room`, round `brief`, cap 3, full panel).
The brief round needs the fact-checker's signature, and you are not the fact-checker. So in this stage you DRAFT,
you do not submit:
1. `out/2026-12-27/room/brief_draft.json`: `producer` "velocity-producer", `proposition` (exactly one sentence),
   `viewer`, `payoff_frame`, `mandatories`, `target_runtime_s` (30 to 35), `claims` (each `{id, text, source_url,
   quote}`, the quote copied VERBATIM from that claim's `verbatim` field in claims.json, the id the claims.json id),
   and `fact_check: {"by": "", "signed": [], "open_flags": []}` left empty for the signer.
2. `out/2026-12-27/room/beats_draft.json`: five to eight beats, each a one-sentence `summary`, `traces_to`
   (claim ids), `link_to_next` BUT, THEREFORE or AND THEN on all but the last (never two AND THEN in a row,
   AND THEN at most half), plus `payoff_frame`. Kit section 2 "submit beats" has the rules.
3. `out/2026-12-27/narration.json` (beside copy.json, deck_reel.py reads it there) by "The script": line 1 a
   hard number in its first six words said the way a person says it ("One hundred sixty five days ..."),
   never a question; `hook_who` and `hook_stake` both spoken in the first 3 seconds (the stake is Alaska's
   clause in the federal drone rule); one fact a sentence; lines of 13 to 18 words; 80 to 95 words in all
   (over 95 fails L3); `pause_before_s` 0.6 to 0.8 on the last line; `hook_options` (3, lines[0] one of them);
   `claims_per_line` (claim ids for each line); `pronunciations` for any name a narrator could miss (OIRA,
   BVLOS if said; prefer "White House review" and "beyond visual line of sight" to acronyms a listener
   can't parse). Leave `fact_check` out; the signer's result is applied by the next runner.
   Lint: `python3 scripts/reel_voice.py --lint out/2026-12-27/narration.json --film` until clean.
voice_mode for this edition is FALSE (house voice). Gemini takes: 0 of 18 spent for this post; spend NONE here
(no `--measure`, no `deck_reel.py`, no `video_kit.py prep`).

## Locks (from claims and selection.md; break none)
- The rule is NOT published and NOT in effect (C06). Never say final law, never say it takes effect.
- Nobody says what OIRA changed (C02). "Consistent with Change" is the label only; describe no change.
- 1,320 pounds and 400 feet are the 2025 PROPOSAL's figures (C12, C13: "primarily below 400 feet"), said as the
  draft's. The final may differ.
- The missed December 7th statutory deadline is DRONELIFE's (C07); if said, say "DRONELIFE reports".
- The Alaska clause is 2025 proposal language (C09 to C11). Whether the final keeps an Alaska distinction is unknown.
- 165 days is derived from the two OIRA dates (C03, C01, C04); say it as the review's length, never as a quote.
- The grants (S14, C14 to C25) never mention Alaska. The Alaska stake there is eligibility only, in C22's words
  (only governments can apply, Tribal governments among them) and the up to 75 percent request (C21). The
  federal share is UP TO 50 percent unless waived (C20), never a flat 50. Never say the grant is Alaska's.
- No jobs, money or power stake is claimed for S13. Petersburg is not in this film.
- House rules: no dashes, colons or semicolons in spoken copy; dates as ordinals ("December 22nd"), the year
  only when it is not this year ("February 19th, 2027", "the 2025 draft"); "can't" never "cannot"; banned words
  gap, matters, pattern; no "it's not X, it's Y"; no follow or subscribe line.

## STOP
After the lint is clean: write `out/2026-12-27/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes, Gemini takes left) and end with at most ten lines. The fact-checker
signs brief_draft.json and narration.json next; a runner then submits the brief and beats, and a NEW build
producer does steps 3 onward. The build stage may draw on the deck's slide art in `out/2026-12-27/slides/` once
it renders.

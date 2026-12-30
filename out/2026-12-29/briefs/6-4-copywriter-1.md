# Copywriter brief, run 2026-12-29 (carousel No.148), Phase 6 step 4

You are `copywriter`. You run right after the caption-critic. Read, in this order:

1. The critic's verdict: `out/2026-12-29/caption_candidates/verdict.json`. "A" is `out/2026-12-29/caption_candidates/director-1.json`, "B" is `out/2026-12-29/caption_candidates/director-2.json`.
   - If `winner` is "neither", do nothing else: return only `{"stopped": "verdict neither", "if_neither": <the critic's if_neither, verbatim>}`.
   - Otherwise take the winner's `caption` and apply the critic's `one_fix` exactly as its before and after strings say, and nothing else. That result is `post_copy`, byte for byte, hashtag line included. If the fix is empty, `post_copy` is the winner's caption unchanged. Write the applied before and after in `notes`. If you think the caption has a factual error, flag it in `notes`; never edit it.
2. `out/2026-12-29/storyboard.md` (the deck header, every slide's field 2 COPY, the Honesty block and the claim map).
3. `out/2026-12-29/claims.json` (C01 to C77) and its `killed` list. `config/brand.yaml`. `knowledge/CAROUSEL_CRAFT.md`, the post copy section. The top 5 of `ledger/instincts.json`.
4. For shape only, `runs/2026-12-28/copy.json` (the keys last night's copy.json carried). Don't copy its words.

COPY BINDS (claims.json killed list and the storyboard's Honesty block), on every string you write:
- The fee funds observers and electronic monitoring systems in partial coverage (C04), nothing else. Never that the fee pays for AI, that AI reviews footage now, or that the notice mentions AI. "Video" is the plan's word (C69), never "cameras". The AI project is one of five, "Pending availability of staff resources" (C65 to C67), never "funded", "started" or "launched".
- PER-POUND FEE LINES (C76, C77, now signed). Every per-pound fee line carries "round weight" beside it, never rounded up ("under a fifth of a cent", "under two thirds of a cent", never "a fifth of a cent" or "about a tenth"), and never for halibut or sablefish. Storyboard 08's card fee line as drafted, `At 1.65 percent, the fee on a pound of pollock is under a fifth of a cent. On a pound of Pacific cod, it's under two thirds of a cent.`, drops "round weight": return a `slide_copy_corrections` entry for slide 08 with the fact-checker's wording, for example `At 1.65 percent of ex-vessel value, the fee on a round-weight pound of pollock comes to under a fifth of a cent. On a round-weight pound of Pacific cod, it comes to under two thirds of a cent.` (fit it to 08's word budget, keep both "round-weight" and both "under"). Never say who pays the fee beyond C06.
- "Landings subject to the fee", never "every landing". No "34 species", no ADP budget figure, never a day for the plan ("the final 2027 plan").
- House: no colons in prose, no semicolons, em or en dashes; straight quotes; no emojis; "can't", never "cannot"; never gap, gaps, matters, pattern, patterns; dates ordinal, month first ("December 29th"), the year kept only for 2027 and 2028 dates that need it, ISO only in a citation stamp; no brand claims.

PRODUCE, per your agent file, plus the keys copy.json needs:
- `post_copy`, `hook_chars`, `total_chars`, `hashtags` (the caption's three).
- `caption_meta`: the winner's `opening_move`, `structure` and `closing_move` verbatim from its candidate file, plus `hook_type` (a few words).
- `deck_summary_line`: the critic's `deck_summary`, verbatim, which must appear in `post_copy` verbatim.
- `first_comment`: "Sources, primary first", then one line per source with its full raw URL (FR Doc. 2026-26456 on GovInfo, the final 2027 plan, and any other source the claims you used cite), one light alaskaaihq.com line, one line inviting context. Every date there is a citation and may carry its year. No colon in prose.
- `document_title`: at most 60 characters, from the storyboard's PDF title (`NMFS Prices the 2027 Observer Fee, AI Waits on Staff`) unless a rule breaks it.
- `search_title`: 35 to 58 characters, Title Case, place and the named thing first (NMFS, the observer fee, 2027 prices), no colon, semicolon or dash, no wordplay, and not any title already in `config/search_titles.json` or an earlier `runs/*/copy.json`.
- `search_description`: one or two plain sentences, 100 to 155 characters, who did what.
- `instagram_caption`: at most 55 words before the hashtags, number in the first six words, the one fact a reader would repeat, house voice, ending with the same three hashtags.
- `voice`: false. `media_credits`: null (the deck Reel's music credit is added when the Reel is made).
- `slide_copy_corrections` (corrections only, each with slide, field, was, now, why, claim ids kept), `aftercare` as a LIST of 4 strings, `claims_used`, `notes`, `editor_notes_for_email` as a list of strings.
- `slides`: the storyboard's final reader-facing strings per slide (n, beat, kicker, headline, body, labels) with your corrections applied, so the caption gate's `--copy` pass reads every slide string.

Your final message is the JSON only. The main session saves it verbatim to `out/2026-12-29/copywriter.json`; the next phase runner writes caption.txt and copy.json from it and runs the Phase 6 step 5 gates.

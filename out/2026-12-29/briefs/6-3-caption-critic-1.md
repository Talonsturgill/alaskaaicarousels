# Caption-critic brief, run 2026-12-29 (carousel No.148), Phase 6 step 3 THE JUDGE

You are `caption-critic`. Judge the caption room's two candidates and pick the winner, per your agent file. Read, in this order:

1. `knowledge/CAPTION_CRAFT.md` and `config/brand.yaml` (banned furniture, banned_words, banned_phrases).
2. Candidate A: `out/2026-12-29/caption_candidates/director-1.json` (DEFINITION SUBVERSION, PUNCH THEN PROOF, FORK close).
3. Candidate B: `out/2026-12-29/caption_candidates/director-2.json` (MAP MOVE, COLD OPEN WARM CLOSE, PREDICTION close).
4. The machine lint of each: `out/2026-12-29/caption_candidates/lint-director-1.txt` and `lint-director-2.txt`. Both PASS `caption_check.py` with the ledger and their own deck summary. A machine PASS is not taste; you judge the five bars.
5. `out/2026-12-29/caption_burns.txt` (the burn list) and the last 12 entries of `ledger/captions.json`.
6. `out/2026-12-29/claims.json` (signed claims C01 to C77) and its `killed` list. `out/2026-12-29/storyboard.md`, the deck header and its Honesty block only.

STORY BINDS every fact must hold to (bar 4):
- The news is the 2027 prices of the 1.65 percent observer fee (C01, C05, C09 to C16), published December 29th, billed in 2028. The fee funds observers and electronic monitoring systems in partial coverage (C04), nothing else. Never that the fee pays for AI, that AI reviews footage now, or that the notice mentions AI. The notice's only "AI" is the Aleutian Islands (C72).
- The AI project is one of five EM projects in the final 2027 plan, "Pending availability of staff resources" (C65 to C67): context, never "funded", "started" or "launched". "Video" is the plan's word (C69), never "cameras".
- "Per pound" only for groundfish and always with "round weight" beside it (C70). Halibut is by headed and gutted weight, sablefish by round weight (C71), never "per pound". C76 and C77 (the fee on a round-weight pound of pollock is under a fifth of a cent, of Pacific cod under two thirds of a cent) are now signed: allowed only with "round weight" beside them, never rounded up, never for halibut or sablefish. Neither candidate uses them; don't ask the winner to add them.
- "Landings subject to the fee", never "every landing". No "34 species", no ADP budget figure, never a day for the plan.
- Check B's place names against the claims (Unalaska, Kodiak, Homer, Cordova, Dutch Harbor) and that its "Invoices go to processors and registered buyers by January 15th, 2028" matches C06 or the claim it cites. Check A's line order reads as PUNCH THEN PROOF and its close is a real FORK, not the bolted question.
- House: no colons, semicolons, em or en dashes; straight quotes; "can't"; never gap, gaps, matters, pattern, patterns; dates ordinal, month first, year dropped only for 2026 dates; under 6.2 commas per 100 words; exactly 3 hashtags as the last line; number in the first six words.

VOICE MODE: `voice: false`, house voice.

Pick the winner with at most ONE concrete fix. Name the fix as an exact before and after string inside the caption, so it can be applied mechanically without rewriting anything else. Return the winner's `deck_summary` (its own line, verbatim as it stands after the fix) as a separate field.

Return ONLY the JSON your agent file specifies, plus `deck_summary`. Use "A" for director-1 and "B" for director-2. The main session saves it verbatim to `out/2026-12-29/caption_candidates/verdict.json`, and the copywriter starts from it right after you.

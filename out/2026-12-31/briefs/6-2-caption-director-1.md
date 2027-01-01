# Caption-director brief 1 of 2, run 2026-12-31 (carousel No.149), Phase 6 COPY CHAMBER

You are `caption-director` 1. Write ONE complete LinkedIn caption candidate for tonight's deck. Read, in this order:

1. `knowledge/CAPTION_CRAFT.md` and `config/brand.yaml` (voice, banned furniture, banned_words, banned_phrases).
2. `out/2026-12-31/caption_burns.txt`: the burn list. It binds absolutely.
3. `out/2026-12-31/storyboard.md`: the deck header (thesis, arc, UPDATE framing, Honesty line) and every slide's field 2 COPY. The caption tells the story the deck tells.
4. `out/2026-12-31/claims.json`: the signed claims (the deck uses C23 to C50, C87, C88, C92) and its `killed` list.
5. `out/2026-12-31/selection.md` (the Decision and Gates sections) and `out/2026-12-31/story_guard.json`.
6. `ledger/captions.json`: read only the last 8 entries (the variety you must diverge from), and `runs/2026-11-26/copy.json` post_copy (No.125, the deck this updates: don't echo its opening or close).

YOUR ASSIGNMENT
Opening move SCENE: put the reader somewhere physical at a time, the borough Assembly chambers at the January 14th public hearing (never the No.125 "In the Mona Lisa Drexler Assembly Chambers" opener; name the date first so the number lands in the first six words).
Structure INVERTED PYRAMID: hardest new fact first (the hearing is set, the calendar to it), context widening beneath it (23 of 24, then the recap line, then one Sitka line).
Closing kind: a FORK question on where the line should sit (5 MW and 40,000 square feet, or somewhere else), never a WHO DECIDES.

THE OTHER DIRECTOR has a different assignment (SECOND PERSON STAKE / COLD OPEN, WARM CLOSE); don't converge on theirs.

VOICE MODE (`voice_mode.py pick --edition 2026-12-31`, verbatim): `{"edition": "2026-12-31", "voice": false, "platforms": [], "loosest": null, "never": ["linkedin", "pinterest"], "reason": "standard voice"}`. House voice everywhere; no fourth-wall voice tonight.

NUMBER FIRST (owner, December 6th, 2026, verbatim rule): the caption's first line carries a hard number from the claims in its first six words (a dollar amount, count, percent, date or measurement, digits or spelled out), never a question and never who, what, why, how, where or which. Any opening move still works if the number lands inside those six words. caption_check.py fails a caption that doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. No caption calls Alaska AI the best, the only, number one or the most trusted.

STORY GUARD (out/2026-12-31/story_guard.json): Sitka is a REPEAT on LinkedIn (the December 30th LinkedIn post on Sitka's draft). So this LinkedIn caption LEADS WITH FAIRBANKS and carries Sitka in AT MOST ONE LINE, framed on the December 29th first-reading vote, attributed to KCAW. Petersburg, if used, is one attributed line (KFSK).

COPY BINDS FOR THIS STORY (claims.json killed list, selection.md and the storyboard's Honesty line):
- The news is the January 14th public hearing (C37), the December 17th revised introduction (C35), the January 7th Committee of the Whole packet posted December 31st with the ordinance as item 4c and six attachments (C40, C41), and the 23 of 24 written comments (C48). This is an UPDATE of No.125 (November 26th); the thresholds, the June 30th, 2028 end and the ten-month study (C42 to C46) are recap, never the news.
- C48 keeps its OR whole: 23 "supported the moratorium or opposed data centers". Never "23 to 1 for the moratorium", never "most asked for a ban". One opposed the moratorium. Never quote the staff slide's typos.
- Fairbanks 2026-42 is introduced and set for hearing: never "passed", "adopted" or an Assembly vote on it (no 7 to 0). Never "five amendments", never Hall's argument, never 50,000 square feet, never the 100 to 300 homes per megawatt figure.
- Sitka: KCAW reports it passed unanimously on first reading December 29th, one year with an optional six month extension, final approval still owed (C23, C26 to C28, C30). Never "final", never a tally.
- Governor Kreiss-Tomkins has called for a moratorium until the state sets regulations, no specifics yet, per Alaska Public Media (C92): allowed as one attributed line, never more.
- "Moratorium" is the ordinance's word; you may say "pause" in the caption, never "ban" for Fairbanks.
- Dates ordinal, month first; drop the year for 2026 dates and for January 2027 dates that read plainly ("January 14th"), keep it for 2027 and 2028 dates that do work ("June 30th, 2028", "September 30th, 2027"). Under 6.2 commas per 100 words. No colons, semicolons, em or en dashes. Straight quotes. "can't", never "cannot". Never gap, gaps, matters, pattern or patterns. No "it's not X, it's Y". No links, sources or credits in the caption. Exactly 3 niche hashtags as the final line (the deck's recent FNSB tags were #FNSB #DataCenterPolicy #AlaskaAI; you may keep or vary them).

DECK SUMMARY LINE: mandatory, its own line, never the hook or the close, naming what the deck contains (the set calendar, the recap of the line and the clock, the borough's own AI sentence, the 23 of 24 count, Petersburg and Sitka on one ruler, the one-sheet summary). Return it as `deck_summary` too.

TOP INSTINCTS (out/2026-12-31/briefs/inputs/top_instincts.txt): read it; it binds every brief.

BURN LIST (`caption_check.py --burns ledger/captions.json`, in `out/2026-12-31/caption_burns.txt`): read the file. It binds absolutely. NOTE: the ledger runs through 2026-12-28 and does not yet hold No.148 (2026-12-29), which shipped DEFINITION SUBVERSION / COUNTDOWN / WHO DECIDES (who should have to put a date on the AI line). Treat those three as burned too: no DEFINITION SUBVERSION opening, no COUNTDOWN structure, and the close must not be a WHO DECIDES. A close named NEW: must be new; every name in the burn table is spent.

Return ONLY the JSON your agent file specifies (opening_move, structure, closing_move, caption, hook_chars, total_chars, claim_ids_used, rationale) plus `deck_summary`. The main session saves it verbatim to `out/2026-12-31/caption_candidates/director-1.json`.

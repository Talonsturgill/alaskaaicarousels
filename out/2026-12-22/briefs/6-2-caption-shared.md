# Phase 6 caption room, shared brief (run 2026-12-22, No.142)

Read these files yourself (paths, nothing pasted):
- knowledge/CAPTION_CRAFT.md (menus, banned furniture, enforced rules)
- config/brand.yaml (voice, banned_words, banned_phrases, hashtags)
- out/2026-12-22/claims.json (verified claims; use claim text and values exactly)
- out/2026-12-22/storyboard.md (what the deck argues; deck header and claims index first)
- out/2026-12-22/selection.md (the lead and the killed claims that stay out of copy)
- out/2026-12-22/briefs/_shared/caption_burns.txt (output of `caption_check.py --burns ledger/captions.json`, verbatim, read it before writing)
- ledger/captions.json, last 6 entries only

## The story
NMFS final rule, FR Doc. 2026-26056, in force December 22nd: Hilcorp's Beaufort Sea ice road work may take ringed seals under listed conditions, and the weekly seal survey may now be flown with drones. Lead only, no secondary story.

## Burns the ledger file misses (two shipped runs are not in ledger/captions.json yet)
- 2026-12-23 shipped opening CONTRADICTION, structure INVERTED PYRAMID, close STAKE, first words "NOAA's seabed AI gets about".
- 2026-12-17 shipped opening MAP MOVE, structure BRAID, close PRICE, first words "35 miles of subsea cable".
So today: opening not CONTRADICTION, MAP MOVE, DEFINITION SUBVERSION, COLD NUMBER, THE DEADLINE, THE SHARE, LINE ITEM, LETTER FRAME. Structure not INVERTED PYRAMID, BRAID, PUNCH THEN PROOF, COLD OPEN WARM CLOSE. Close not STAKE and not FORK. First four words differ from every listed opener.

## VOICE MODE
`python3 scripts/voice_mode.py pick --edition 2026-12-22` answered:
`{"edition": "2026-12-22", "voice": false, "platforms": [], "loosest": null, "never": ["linkedin", "pinterest"], "reason": "standard voice"}`
So the caption is in the house voice. No fourth-wall voice anywhere.

## NUMBER FIRST (owner, December 6th, 2026)
The caption's first line carries a hard number from the claims in its first six words (a dollar amount, count, percent, date or measurement, digits or spelled out), never a question and never who, what, why, how, where or which. Any opening move still works if the number lands inside those six words. caption_check.py fails a caption that doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. A bill, section or FR number is a label, not a number, and a bare year is not a number. No caption calls Alaska AI the best, the only, number one or the most trusted.

## CLAIM CAUTIONS (hard, a breach kills the candidate)
- C16: say only that the Marine Mammal Commission asked for surveys at least once every three days and the final rule keeps them weekly. NEVER say or imply NMFS called every third day impracticable ("logistically impracticable" is Hilcorp's response as reported, not NMFS's words).
- C05: altitude only. "60 to 120 meters up" or "an altitude of 60 to 120 meters". Never "above the ice", "above the road" or any reference surface.
- Never print 69, and never add the 65 Level B takes (C13) to the four M/SI takes (C14). A take is a legal count of harassment, not seals killed; if takes appear, say so plainly.
- C07: a trained operator flies and a dedicated observer watches the imagery. Never imply software finds or detects seals.
- C22: no "co-management" language.
- Every fact carries a claim-id in your claim_ids_used; nothing from a claim's notes only.

## HOUSE RULES (CLAUDE.md, all hard)
- Dates month first with the ordinal, and no year when it is this year: "December 22nd". A different year keeps it: "December 22nd, 2031".
- No em or en dashes, no colons (clock times excepted), no semicolons, straight quotes, no emojis, no links, no sources or credits in the caption.
- Under 6.2 commas per 100 words of caption body. Split at the comma, never a run-on.
- Never the words "gap", "gaps", "matters", "pattern", "patterns". Write "can't", never "cannot".
- Hook under 140 chars, 300 to 900 chars total, close on a real debatable question, exactly 3 niche hashtags as the final line (from brand.yaml).
- DECK SUMMARY LINE is mandatory: its own line in the caption, naming the deck's CONTENTS (not pointing at "the deck"/"slides"), not the hook and not the closing question. Return it verbatim as `deck_summary_line`.

## Return
ONLY the JSON your agent file specifies, plus one extra key `"deck_summary_line"` holding that line verbatim. You can't write files; your final message is the result.

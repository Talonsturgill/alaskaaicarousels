# handoff: 2026-12-17-velocity-3, SCRIPT stage done (velocity-producer, December 18th run of 2026-12-17)

## Done and locked
- Room initialized (lane velocity): out/2026-12-17-velocity-3/room/
- brief.json submitted and signed (claims C01 C02 C04 C05 C06 C12 C13 C14 C19), beats.json submitted (5 beats: BUT, THEREFORE, BUT, THEREFORE). Room round is now `voice`.
- narration.json written, lint `--film` clean, 81 words, 5 lines (17/16/16/17/15 words), last line pause_before_s 0.7.
  hook_who "Alaska's state IT office", hook_stake "forty six million dollars", both in the first 9 tokens.
- copy.json written (document_title, deck_summary_line).

## Lines as written (unsigned)
1. Forty six million dollars pays Alaska's state IT office for servers and licenses in the new budget. (C06; 45,958.1 thousand rounded, C06 notes "about $46.0 million")
2. But every new dollar on that line goes to state worker salaries and their health care. (C13, C14, C18)
3. So across the IT office's four budget parts, not one new change names AI or automation. (C12, scoped to FY2028 change records)
4. Still, this plan isn't final, and Alaska lawmakers open the session that takes it up January nineteenth. (C05)
5. So the next dated step comes February seventeenth, when the governor's amended budget is due. (C02, C04)

## Next step
- Orchestrator's fact-checker signs narration.json: `fact_check: {by, lines_sha256, open_flags: []}`.
- Then the build producer: `deck_reel.py --film x --measure --copy out/velocity/2026-12-17-velocity-3/copy.json --out x`, then `submit 2026-12-17-velocity-3 voice narration.json result.json`.
- `director_room.py status 2026-12-17-velocity-3` next: "write narration.json ... fact-checker signs the exact lines first ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`".

## Open notes
- No AI position is attributed to the governor (killed). No IRIS outage, no House AI list.
- Line 1 says "forty six million" without "about"; if the fact-checker wants the hedge, hook_options[2] uses "Nearly", but adding a word may push "office" past the 3.0 s window (check H3).
- "isn't final" in line 4 rests on C05's note that the Legislature sets the final budget.
- Picture idea (pick.md): four OIT component bars with thin salary slivers (291.1 of 45,958.1, about 0.6 percent, C13), an empty AI row, January 19th and February 17th marked ahead.
- Caption writers must not claim: AI spending is absent from the whole state budget (C12 is one RDU only), that the vacancy deletions (C16, C17) are AI-driven, or a total budget figure.

## Gemini takes left
- 18 for this post (spent: 0 post, 0 run per reel_voice.spent). No take was paid in this stage.

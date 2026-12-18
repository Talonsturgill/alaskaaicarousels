# handoff: 2026-12-17-velocity-2 (AG review of AIDEA's data center subsidiary)

Stage done: SCRIPT (steps 1 and 2). Next stage: fact-checker signs narration.json, then the BUILD producer.

## Done and locked
- Room: `out/2026-12-17-velocity-2/room/` initialised, lane velocity. Brief signed (9 claims), beats accepted. Room round is now `voice`.
- `brief.json` (claims C12, C01, C02, C03, C05, C13, C15, C10, C11; fact_check by fact-checker, no open flags).
- `beats.json` (6 beats, BUT / THEREFORE / THEREFORE / BUT / THEREFORE).
- `narration.json` (6 lines, 91 words, lint `--film` clean, last line pause_before_s 0.7, hook_who "Alaska", hook_stake "state money", 3 hook_options). NOT yet signed: `fact_check` is absent.
- `copy.json` (document_title, deck_summary_line).

## Narration as written (claim ids)
1. Two hundred million dollars of Alaska state money, committed by AIDEA's board since October, Governor Kreiss-Tomkins says. (C12)
2. But four days in, AIDEA director Becky Windt Pearson is looking at how decisions were made. (C01, C02)
3. So she told KTUU she is working with the Attorney General's Office on that review. (C02)
4. Which means AIDEA's Alaska Data Corporation subsidiary and its data center investments are under review. (C03)
5. Yet it reaches beyond data centers, to thirty square miles of state land in Houston. (C05)
6. So while it reviews, AIDEA has pledged to pause all discretionary agency action. (C15, payoff; pledge dated December 9th, background)

## Next step (`director_room.py status 2026-12-17-velocity-2` prints)
Fact-checker signs the exact lines (`narration.json` `fact_check {by, lines_sha256, open_flags: []}`), then voice ONCE with Gemini Sulafat at 160 to 185 wpm and `submit EDITION voice narration.json result.json`.

## Open notes for the fact-checker and build
- "Alaska state money" in line 1 is a gloss on C12's "financial commitments" by AIDEA's board (a state authority). If refused, swap to hook_options alternative and keep hook_who / hook_stake tokens in the first 9 words (the H3 tokenizer did not match "Alaskans'" with an apostrophe).
- "four days in" is KTUU's count (C01; appointment effective December 10th per C14); line 3 carries the KTUU attribution.
- Line 6 says "pledged to pause" because C15 reads "will pause"; do not render it as a completed pause.
- Killed, never on screen or in voice: AI compute / "AI data centers", Houston parcel's data center link, seismic program status, Plural, any date ahead, any Department of Law release. Houston appears only as state land under review.
- Pronunciation: AIDEA is in the house table ("eye-DEE-uh"); check Windt Pearson and Kreiss-Tomkins in `heard` at measure.
- Picture idea from pick.md: the subsidiary as a folder on a review table, items pulled out one by one; a calendar of the last 14 days.

## Gemini takes left
0 spent: 18 for this post (run total 0 of 60 for this tag). No take was made in this stage.

# Handoff: 2026-12-23-velocity-2 (SCRIPT stage done, awaiting fact-checker signature)

## Done and locked
- Room initialized (lane velocity). Brief signed and submitted: out/2026-12-23-velocity-2/room/brief.json
  (source copy out/velocity/2026-12-23-velocity-2/brief.json; claims V01-V08, V11, V12, V17, V18; fact_check.by fact-checker-4.6-2-2).
- Beats submitted (5, BUT / THEREFORE / BUT / THEREFORE): out/2026-12-23-velocity-2/room/beats.json.
- Room round now: voice.
- out/velocity/2026-12-23-velocity-2/narration.json written, `reel_voice.py --lint --film` clean, 86 words (18/17/17/16/18),
  pause_before_s 0.7 on line 5, hook_who "Alaska", hook_stake "defending in court". NOT YET SIGNED (no fact_check block).
- out/velocity/2026-12-23-velocity-2/copy.json (document_title, deck_summary_line).

## Narration (for the fact-checker to sign)
1. Twenty pages to pitch defending Alaska in court, that is the cap on each outside law firm's reply. (V08, V11)
2. But one question asks each firm to describe its technology, from matter management systems to generative AI. (V03)
3. Which means each firm is also asked how it protects client confidentiality and privilege with those tools. (V04)
4. Still, the Department of Law says the request does not commit it to award any contract. (V12)
5. So the next move is the firms', with written responses due January twelfth at two PM Alaska time. (V05, V06)

sha_of(lines) = d4b8332449edcfcdb99e2424672866e043127e12f43ca00e8971cdd60106fde9
The fact-checker adds `"fact_check": {"by": "<agent>", "lines_sha256": "<that sha>", "open_flags": []}`. Any line change needs a new sha.

## Next step (status prints)
Fact-checker signs narration.json; then the build producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`)
and runs `director_room.py submit 2026-12-23-velocity-2 voice narration.json result.json`.

## Open notes
- "two PM" written without periods: the room's sentence splitter treated "p.m." as a sentence end in a beat (S1 refusal), so
  keep "PM" in voice; on screen use "2:00 p.m. AKST" as V05/V06 word it.
- Line 1 "pitch defending Alaska" renders V11 (firms interested in serving as outside counsel for the defense) plus V08 (20 page cap). If the checker wants it tighter, alt hooks are in hook_options.
- Claim only the questions asked (V03/V04); never say the State will or won't hire AI-using firms; no new-policy framing (V17, form "Revised February 2024"); V04 privilege clause covers all technology named, hence "those tools".
- Unused but available for picture: January 7th questions date (V07), three representative matters (V09), three client references (V10), procurement officer Jedediah Smith (V16). Keep V13/V14 (AO 352) and V15 off story.
- Payoff frame: the January 12th, 2027, 2:00 p.m. AKST line landing on a calendar beside a twenty page stack, held.

## Gemini takes left
18 for this post (spent 0/0 for the post and the run as read by reel_voice.spent).

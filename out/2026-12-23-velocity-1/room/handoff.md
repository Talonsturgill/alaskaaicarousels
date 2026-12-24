# handoff: 2026-12-23-velocity-1 (governor's holiday card competition bans AI art), SCRIPT stage done, STOP for signature

## Done and locked
- Room: `director_room.py init 2026-12-23-velocity-1 --lane velocity` (room at out/2026-12-23-velocity-1/room/).
- Brief signed (16 claims V01 to V16, fact_check by fact-checker, no open flags): out/2026-12-23-velocity-1/room/brief.json.
  First try refused "the proposition is one sentence" (the "p.m." periods read as sentence ends), so the proposition says "the last minute of December 31st".
- Beats broken (5, BUT / THEREFORE / BUT / THEREFORE): out/2026-12-23-velocity-1/room/beats.json.
  First try refused "S1 b4: a beat is one sentence of cause" (again "p.m."), fixed by writing "11:59 that night".
- Room round is now `voice`.
- Script, lint clean (`reel_voice.py --lint ... --film`: clean, 81 words), NOT YET SIGNED:
  out/velocity/2026-12-23-velocity-1/narration.json
  1. December 31st is the last day Alaska artists can enter art for the governor's 2027 holiday card. (V05 V10 V09 V01)
  2. But the rules say AI art is prohibited and will not be considered a valid entry. (V03)
  3. So the guidelines say the art itself should speak to Alaskan culture and values. (V12)
  4. Still, mailed entries must be postmarked before the close, eleven fifty nine p.m. on December 31st. (V07 V06 V05)
  5. So the governor will select the winner from statewide entrants, for a card sent to thousands of recipients. (V10 V08), pause_before_s 0.7
  hook_who "Alaska artists", hook_stake "last day" (both inside the first 8 words). Three hook_options.
  lines_sha256 (scene_plan.sha_of(lines)): a15bb08374974c3c943bb4f58fa0d689d14685eb2b3b6a1e609c4f167fbc2ec9
- copy.json: out/velocity/2026-12-23-velocity-1/copy.json (document_title, deck_summary_line).

## Next step (status prints)
Fact-checker adds `fact_check {by, lines_sha256, open_flags: []}` to narration.json. Then the build producer voices it ONCE
(`deck_reel.py --film x --measure --copy out/velocity/2026-12-23-velocity-1/copy.json --out x`), `submit voice`, then the picture.

## Open notes
- ASR match: dates are written as digits ("December 31st", "2027") because whisper writes digits and the matcher has no
  number normalization (velocity-3 lost its voice on "one hundred twenty five"). The time is spelled ("eleven fifty nine p.m.")
  because lint bans ":"; expect whisper "11:59 p.m." to cost about 3 tokens on line 4 (line still about 0.8, whole film above 0.9).
- Pace: 81 words, 5 lines. Estimate about 31 to 33 s. If A11 reads under 160 wpm, the fix is denser wording (needs a new signature).
- Never said or shown: first AI rule or policy, the governor's AI promises, any AI definition or detection, age or grade, prize,
  print count, "students can enter", "must fit" (V11 is "should"), and the killed email address. Address on screen is the P.O. Box only.
- V16 is unused. The 5 by 7 size (V11) is not spoken, so show the card's 5 to 7 shape without a printed "5x7" (numbers_match).
- Alert: deadline 2026-12-31, close 11:59 p.m. December 31st. Voice mode OFF.
- Look (brief): hand drawn card being made, brush and paper, the closing clock; a rejected generated image, if shown, drawn as an obvious illustration.

## Gemini takes left
18 for this post (0 spent), 39 for the run (21 spent).

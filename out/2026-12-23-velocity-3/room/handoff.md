# handoff: 2026-12-23-velocity-3 (CLEAR at Anchorage airport), BUILD stage STOPPED at the voice (needs a new signature)

## Done
- Signed narration.json hash checked: lines_sha256 2ed81fbc...e7e5 matches sha_of(lines). No change made to it.
- Voiced once: `deck_reel.py --film x --measure --copy copy.json --out x` exited with
  `NO VOICE (Gemini TTS failed after 3 paid tries (gemini-2.5-pro-preview-tts take heard as 69% of the words))`.
  Spent 7 paid takes (post 7 of 18, run 15 of 60). Room still in round `voice`, nothing submitted.

## Why it failed (this can't be fixed by retrying, so the words must change)
- Line 5: whisper writes "$125 a year", so "one hundred twenty five dollars" (5 tokens) never matches.
  11/16 = 0.6875, under ASR_MIN 0.70 every time. The 3 tries all failed this way.
- Line 1: the cached take (611321fe33da72a54e63) read its second sentence twice (9.83 s). It passed the
  checks but can't be used. Moved to `.tmp/reel-voice/rejected/` so the next voicing pays for one new take.
- The cut gate needs a whole-film transcript match of at least 0.9 with the same matcher. With the signed text the film
  loses about 12 of 89 tokens (219, 21st, "ClearSight" for "CLEAR's site", 125), so about 0.87. That would fail at the cut too.
- Good cached takes: line 2 (5.62 s, heard "December 21st"), line 3 (6.21 s, 1.00), line 4 (4.55 s, heard "ClearSight").

## Proposed revision (needs the fact-checker's signature; the build producer does not sign)
File: /home/user/velocity-worktree/out/velocity/2026-12-23-velocity-3/proposed/narration.json (lint clean, 84 words)
1. Two hundred nineteen dollars a year. Anchorage travelers can pay CLEAR's listed price for its airport lane. (unchanged, retake)
2. Now, on December 21st, the airport announced CLEAR's launch, the company's first Alaska location. (digits for the date)
3. So members verify their identity at dedicated South Terminal lanes before going on to TSA screening. (unchanged, cached)
4. But CLEAR says that identity check runs on its face first technology. (drops "'s site", which was misheard as "ClearSight". Still attributed to CLEAR)
5. Still, CLEAR says service members and government employees pay $125 a year. ($125 as digits, Gemini says the dollars)
6. Yet the airport's concession also lets travelers enroll in TSA PreCheck through CLEAR. (unchanged, never voiced yet)
New lines_sha256: 65dfea4302a99290c7382620b1d972c4c79c05f9f95d0c6a5bc2039f1e972f9b
To apply: copy the proposed lines into narration.json and have the fact-checker add `fact_check {by, lines_sha256, open_flags: []}`.
Cost: 5 paid takes (lines 1, 2, 4, 5, 6), which leaves 6.

## Open risk: A11 pace (160 to 185 wpm)
The cached takes ran 155 to 171 wpm. With six lines the gaps add 1.9 s. Estimate: about 84 words over about 33 s, so about 150 to 158 wpm.
That could be refused as too slow. Velocity-2 passed at 170 with five lines and faster takes. If the room refuses A11, the script
fix is fewer lines (merge two lines, which saves a 0.3 s gap) or denser wording. Keeping "dollars" in line 1 spelled keeps
the word count up. Each option needs another signature. The 35 s cap is not at risk (estimate 33 to 34 s).

## Next step (status prints)
After the new signature: `deck_reel.py --film x --measure --copy out/velocity/2026-12-23-velocity-3/copy.json --out x`, then build
result.json with `python3 scripts/voice_takes.py <jobdir>` (jobdir holding narration.json; cached takes are free), then
`director_room.py submit 2026-12-23-velocity-3 voice narration.json result.json`, then the picture.

## Notes kept from the script stage
Prices and the face wording are attributed to CLEAR, never to the airport. South Terminal only, and no eGate at ANC.
V13 (5.5 million) would be a 2024 figure, labelled 2024. No date ahead and no alert.

## Gemini takes left
11 for this post (7 spent), 45 for the run (15 spent).

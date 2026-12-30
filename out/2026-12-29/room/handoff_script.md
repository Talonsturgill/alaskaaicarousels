# Handoff, deck Reel No.148 (edition 2026-12-29, lane deck), SCRIPT stage done

## Done and locked (pending the fact-checker's signature)
- `out/2026-12-29/narration.json`: six lines, 91 words, `reel_voice.py --lint out/2026-12-29/narration.json --film` clean.
  lines_sha256 = a0145bcf7cd70a312b4d12e9c7b3373342d4dca9ab5aa95d5ffae4380c25add6
  hook_who "Alaska buyers", hook_stake "billed", pause_before_s 0.7 on line 6, claims_by_line per line, voice Sulafat.
  1 One point six five percent, billed to Alaska buyers, gets its twenty twenty seven prices.
  2 So halibut is set at nine oh five headed and gutted, sablefish at two thirty three.
  3 But the bill waits, with invoices going out by January fifteenth, twenty twenty eight.
  4 Yet the fee notice never mentions artificial intelligence, and its only AI is the Aleutian Islands.
  5 So the artificial kind is a deployment plan project, scaling AI tools for monitoring video.
  6 But it's one of five projects waiting on one clause, pending availability of staff resources.
- `out/2026-12-29/room/brief.json`: written, NOT submitted. `fact_check` is a placeholder (by empty, signed empty,
  one UNSIGNED open flag); the fact-checker fills `by`, `signed` (C01 C03 C04 C05 C06 C07 C09 C10 C65 C66 C67 C68 C69 C71 C72)
  and empties `open_flags`, then `python3 scripts/director_room.py submit 2026-12-29 brief out/2026-12-29/room/brief.json`.
- `out/2026-12-29/room/beats_draft.json`: six beats, THEREFORE BUT BUT THEREFORE BUT. After the brief passes:
  `python3 scripts/director_room.py submit 2026-12-29 beats out/2026-12-29/room/beats_draft.json`.

## Next step `director_room.py status` prints
Room is still at round `brief`: "producer writes brief.json ...; fact-checker signs every claim. `submit EDITION brief brief.json`".
Order: fact-checker signs brief.json and narration.json (`fact_check: {by, lines_sha256, open_flags: []}`), submit brief,
submit beats, then the build producer voices (step 3, `deck_reel.py --film x --measure --copy out/2026-12-29/copy.json --out x`).

## Open notes for the fact-checker
- Line 1 "billed to Alaska buyers": C06 says invoices go to "processors and registered buyers subject to the fee". Check it.
- Line 1 "gets its 2027 prices": the prices are the standard ex-vessel prices the 1.65 percent fee is computed on (C03, C05).
- Line 2 "nine oh five" and "two thirty three" are $9.05 and $2.33; halibut carries "headed and gutted" (C71), no "per pound".
  Sablefish's "round weight" was dropped from the voice for length; on screen it should carry it.
- Line 3 "the bill waits": the 2027 landings are billed by January 15th, 2028 (C06, C68). No January 1st said in the voice.
- Line 5 "monitoring video" and "scaling AI tools" are the plan's words (C65, C69), attributed to the deployment plan.
- Line 6: C66 verbatim clause, C67 count of five (a bullet count). No date, no "funded", nothing reviewing anything now.
- Nothing says what the fee pays for except via the brief's C04 mandatory; the voice never ties the fee to the AI project.

## Notes for the build producer
- H3 timing risk: "buyers" is the 9th spoken word; it must start by 3.15 s. If the measure misses, the cheap fix is one
  re-take of line 1 only (e.g. "One point six five percent, billed to Alaska buyers," faster read) or hook_who "Alaska".
- Pace: 91 words, aim 32 to 34 s; locked range 160 to 185 wpm, length at most 35 s and target_runtime_s 33 x 1.3.
- Payoff frame: the five hollow rings under the quoted clause, loop back to the 1.65 percent waterline. Places only from the
  storyboard's Geography rule list. On-screen sablefish carries "round weight"; no "AI" string on the price card.

## Gemini takes
0 spent of 18 for this post (none spent in this stage).

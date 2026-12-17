# Handoff, 2026-12-16-velocity-1 (velocity), after STAGE 1

## Done and locked
- Room opened: `python3 scripts/director_room.py init 2026-12-16-velocity-1 --lane velocity` (room in out/2026-12-16-velocity-1/room/).
- brief.json submitted and accepted (10 claims: C01-C09, C11; fact_check.by "fact-checker (orchestrator, claims.json 2026-12-16)", the research fact-checker that wrote claims.json and its killed list). If the orchestrator wants its fact-checker named differently, re-sign is not possible after the round moved; note only.
- beats.json submitted and accepted (5 beats, BUT, THEREFORE, THEREFORE, THEREFORE).
- narration.json and copy.json written in this folder. Lint: `reel_voice.py --lint ... --film` prints `clean, 86 words`. opener_problems: none. Words per line 17, 17, 17, 17, 18. pause_before_s 0.7 on the last line. voice_mode pick: voice false, standard voice (never on LinkedIn or Pinterest anyway).

## Narration (unsigned, NOT voiced, zero paid takes)
1. Two lawmakers say the price Alaska shoppers pay should not be set by their own personal data. [C01 C02 C06]
2. But like many Alaskans, they write, they see both promise and cause for concern in artificial intelligence. [C11]
3. So they call it by its name, surveillance pricing, and say other communities are already tackling it. [C09]
4. That's why they want no business using your browsing, location, purchases or a guess at your urgency. [C06]
5. So in the coming session, Representatives Galvin and Hall say they will push legislation on two distinct concerns. [C04 C05]

hook_who "Alaska shoppers", hook_stake "the price shoppers pay" (all tokens inside the first 8 words).
lines_sha256 to sign: 05f62dff37aa7db8f992a930a401e5be19ab6ec2759f9c721c72f0dab8107825

Points for the fact-checker to weigh:
- Line 1 "set by their own personal data": C06 verbatim stops before the object of "use"; the "to set prices" reading is the page summary and the orchestrator's brief. Line 4 "using" keeps the same reading.
- Line 4 "a guess at your urgency" paraphrases C06 "a guess about how urgently you need something"; no AI word in it.
- Line 5 "push legislation" follows C04's note ("say they will push for"); nothing says filed. "two distinct concerns" is C05; the second one (C08, emergency prices on essentials) is for the picture only.
- No city, no party, no named other community.

## Next step (status prints it)
1. Orchestrator's fact-checker signs narration.json: add `"fact_check": {"by": "<fact-checker>", "lines_sha256": "05f62dff...825", "open_flags": []}`. Any line change needs a new sha and signature.
2. Next producer (stage 2): voice once, `python3 scripts/deck_reel.py --film x --measure --copy out/velocity/2026-12-16-velocity-1/copy.json --out x`, build the takes result.json (scripts/voice_takes.py shape), `director_room.py submit 2026-12-16-velocity-1 voice narration.json result.json`. Needs 160 to 185 wpm and length_s <= 35.

## Open notes
- `init` status printed `round_cap: 1` (sheet says velocity cap 3, and the sheet says the cap drops to the current review round past the deadline). Worth a look by the orchestrator if it still reads 1 at the room.
- narration.json carries two extra keys, `voice_mode` and `claim_ids` (per-line claim trace); lint accepted them.
- Picture ideas for the plan: C07 (sale price without handing over personal information), C08 (essentials, families with nowhere else to go), C10 (Article I, Section 22) and the District 14 and 16 labels are on-screen material, not spoken.

## Gemini takes left
Post 18 of 18, run 60 of 60 (`reel_voice.spent` = (0, 0)).

## A caption writer must not claim
A bill was filed, introduced or prefiled; that they are Anchorage legislators or of any party; "price gouging" as their word; which other communities; that AI appears in the C06 sentence; grocery, fuel or shipping figures.

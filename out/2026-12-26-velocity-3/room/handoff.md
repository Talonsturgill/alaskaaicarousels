# Handoff: 2026-12-26-velocity-3, SCRIPT stage done

## Done and locked
- brief.json submitted and signed (16 claims: C01, C03 to C17; C02 left out as a label only). `out/2026-12-26-velocity-3/room/brief.json`
- beats.json submitted (6 beats, BUT, THEREFORE, BUT, THEREFORE, THEREFORE). `out/2026-12-26-velocity-3/room/beats.json`
- narration.json written, lint `--film` clean, 91 words, 6 lines (17/15/18/13/14/14), last line pause 0.7. NOT yet signed. `out/velocity/2026-12-26-velocity-3/narration.json`
- copy.json (document_title, deck_summary_line). `out/velocity/2026-12-26-velocity-3/copy.json`

## Narration (as written)
1. Up to twenty five thousand dollars for credit union technology, cybersecurity and AI became available December 22nd.
2. But NCUA's notice says "Super Intelligence", which is the federal government's official term for AI.
3. So the examples it lists include a chatbot, voice response, and analyzing large data sets for red flags.
4. But the round is open only to credit unions with NCUA's low-income designation.
5. So three Alaska credit unions flagged low-income designated in NCUA's September data can apply.
6. Now NCUA takes applications until February 26th, 2027, at eleven fifty nine p.m. Eastern.
hook_who "credit union", hook_stake "twenty five thousand dollars".

## Next step (director_room.py status)
Round voice: the fact-checker signs the exact lines (narration.json fact_check {by, lines_sha256}); then the
build producer voices ONCE (deck_reel.py --film --measure --copy copy.json --out ...) and `submit voice`.

## Open notes
- Who/stake window: "union" is the 9th token of line 1. Lint passes on tokens; check the measured 3.15 s window at
  the voice lock. If it misses, hook_options[1] (Alaska-first) or [2] are the fallbacks (needs a re-sign).
- The names Global (Anchorage), Matanuska Valley (Palmer) and Tongass (Ketchikan) are not spoken: they go on screen
  with gazetteer pins (C14 to C16). Picture must never draw a real Alaska chatbot or project (C10, C11 are examples).
- About $3.47 million (C05) is not spoken, it fits on screen only as "about $3.47 million nationwide, expected".
- Pronunciations added: NCUA as letters, Ketchikan.
- Never on screen or in captions: "of eight", "only three", awarded/won/applied, NCUA citing EO 14434, Upward Bound.

## Gemini takes
0 of 18 spent for this post.

## Fact-check stage (phase runner, after narration_check.json verdict "fix")
- Applied word for word: line 1, line 5, hooks 1 to 3, copy.json document_title and deck_summary_line.
- Lint L3 refused 96 words: line 2 trimmed by "which is" (now: But NCUA's notice says "Super Intelligence", the federal government's official term for AI.). 94 words, `--film` clean. hook_who/hook_stake unchanged.
- SIGNED narration.json fact_check {fact-checker, lines_sha256 3c79d2e171deef32bbf81d4b1878aac53e55d4cf02c99d1f1043ace669352cfe, open_flags []}.
- beats.json (payoff, beats 1 and 5) and brief.json (proposition, payoff, mandatories 1 and 5) synced: "can apply" is out. Say "clear the first bar" or "hold the required designation"; $25,000 is always per grant.
- Line 5 now opens "Three Alaska credit unions..." (no "So"); line 1 who "credit union" is now the 9th to 10th token after "per": check the measured 3.0 s window at the voice lock.
- Next: a NEW build producer voices once and `submit voice`.

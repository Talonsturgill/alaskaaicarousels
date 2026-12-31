# handoff: 2026-12-30-velocity-3, SCRIPT stage done (velocity-producer-3)

Worktree: /home/user/velocity-worktree (nothing committed or pushed).

## Done and locked
- Room init (lane velocity), `submit brief` passed: out/velocity/2026-12-30-velocity-3/brief.json (C01 to C17, signed by fact-checker, no open flags).
- `submit beats` passed: out/velocity/2026-12-30-velocity-3/beats.json (6 beats, THEREFORE, BUT, THEREFORE, BUT, BUT). Room round is now `voice`.
- out/velocity/2026-12-30-velocity-3/narration.json, lint `--film` clean, 92 words, 6 lines (16 13 15 18 14 16 words), pause_before_s 0.7 on line 6, hook_who "Alaskans", hook_stake "subzero derates" (words 1, 3 and 4 of line 1, so H3 is safe inside 3.0 s). Number run "two hundred" is word 6.
- out/velocity/2026-12-30-velocity-3/copy.json (document_title, deck_summary_line).
- lines_sha256 to sign: 6edd42958b3925998231b656b931e3ef5ffc1da3efe9912d30cb62ecd8a7299c

## Narration (claim per line)
1. Alaskans fear subzero derates, and two hundred milligrams is the limit in EPA's new diesel rule. (C10, C13)
2. So some commenters wanted it above two hundred, for extreme conditions like Alaska. (C11)
3. But EPA kept two hundred, since makers already certify every engine at or below it. (C13, C14)
4. So a maker at that limit would pay seven thousand seven hundred twenty two dollars per heavy engine. (C16)
5. Yet EPA says an approved Super Intelligence chat tool helped draft some comment summaries. (C06)
6. Still, EPA says people verified it all. The rule takes effect March first, twenty twenty seven. (C08, C04)

## Next step (`director_room.py status`)
Fact-checker signs narration.json `fact_check {by, lines_sha256, open_flags: []}`. Then the BUILD producer: voice once (`deck_reel.py --film x --measure --copy out/velocity/2026-12-30-velocity-3/copy.json --out x`), `submit voice`, then steps 3 to 7.

## Open notes for the fact-checker and build
- "Alaskans fear" stands for C10's "Commenters from Alaska described concerns". If the checker wants it narrower, keep "Alaskans" as word 1 so H3 holds (e.g. "Alaskans warned" pushes the number to word 7 and fails hook_concrete_noun).
- Line 4 "would pay" is C16's nonconforming-manufacturer NCP at the 200 limit for a MY 2027 Heavy HDE; on screen write $7,722 PER HEAVY ENGINE (MY 2027) and never as a fine on truckers.
- 200 is the NCP upper limit, never "the MY 2027 standard" (C13 note). On screen: 200 mg/hp-hr NOx UPPER LIMIT.
- The tool: "EPA-approved Super Intelligence (SI) chat tool", no product, no vendor, never "AI wrote or decided the rule"; the rule text does not say "artificial intelligence". Frozen DEF (C12) is not used and is never Alaskans'. "Remote" is killed.
- Pace risk: 92 words over 6 lines. If the measured lock reads under 160 wpm or over 35 s, the shortest fix is cutting "for extreme conditions like Alaska" handling in line 2 or dropping "approved" in line 5, which needs a new signature.
- Map: none planned (Alaska named in voice only); if the build adds a map it must come from the gazetteer.
- Caption writers must not claim: AI wrote the rule, AI decided anything, a named AI product, Alaskans said DEF freezes, remote operation, 200 as the new standard, proposed figures ($4,330, $6,781) as final.

## Gemini takes left
0 spent: 18 for this post (run total per reel_voice.spent shows 0 for this tag).

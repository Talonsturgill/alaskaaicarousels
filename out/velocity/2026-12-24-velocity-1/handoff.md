# handoff: 2026-12-24-velocity-1, SCRIPT stage done (velocity-producer)

## Done and locked
- Room: out/2026-12-24-velocity-1/room/ (init 2026-12-25T07:17Z, lane velocity, deadline 3 h from init).
- brief.json (out/velocity/2026-12-24-velocity-1/brief.json): submitted and signed, claims C15 C16 C17 C19 C20 C23, fact_check.by "fact-checker".
- beats.json: six beats, links BUT, THEREFORE, BUT, BUT, BUT; submitted, room now at round `voice`.
- narration.json: six lines, 89 words, lint `--film` clean, opener_problems clean, H3 clean (hook_who "Alaska riders", hook_stake "seventy million acres", both inside the first 6 words). pause_before_s 0.7 on the last line. `line_claims` maps each line to its claim ids.
- copy.json: document_title, deck_summary_line.

## Lines as written (unsigned)
1. Alaska riders on seventy million acres of BLM land face a new proposed federal vehicle rule. (C23)
2. But the definition BLM filed December twenty third covers any manned and unmanned motorized vehicle. (C15, C16)
3. That means unmanned and self-driving vehicles are among the machines the proposal addresses. (C17, softened as instructed)
4. Yet the definition lists seven exclusions, from emergency vehicles in use to powered wheelchairs. (C18)
5. Now BLM says it will email about two hundred Alaska Native Corporations to offer consultation. (C19)
6. Still, any Alaskan who rides, flies or works this land can comment until February twenty sixth. (C20)

lines_sha256 of these lines: 1f2ff6030cac18d41398735f42553aad79a863ed791c4f2a58a32ec41d0e02e8

## Next
- Fact-checker signs narration.json: set `fact_check.by` (not empty, not director/producer) and `fact_check.lines_sha256` to the sha above, `open_flags` empty. A changed line needs a new sha.
- Then build producer: `deck_reel.py --film x --measure --copy out/velocity/2026-12-24-velocity-1/copy.json --out x`, then `submit 2026-12-24-velocity-1 voice ...`.
- `director_room.py status 2026-12-24-velocity-1` next text: write narration.json ... fact-checker signs the exact lines first ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`.

## Open notes for the fact-checker and caption writer
- Line 1 pairs "Alaska riders" with C23 (BLM's own count of what it manages); it doesn't say the rule gives the acreage or reaches more of Alaska than any state.
- C18 is not in brief.json's signed claim list (claims.json has it, claims_check PASS); line 4 uses it. If the room wants it in the brief, it can't be added now without a new brief; the fact-checker signs line 4 against claims.json C18.
- Line 4 "emergency vehicles in use" condenses C18's "in emergency use"; the checker may prefer "in emergency use" (15 words, still in range).
- Line 6 "any Alaskan ... can comment" rests on C20 (a public comment period); no claim that BLM must change the rule.
- Never claim the rule changes ANILCA access. Federal Register publication date is December 28th; the filing is December 23rd.
- Pace target 160 to 185 wpm; 89 words should measure about 30 to 33 s.

## Gemini takes left
reel_voice.spent('2026-12-24-velocity-1') = (0, 0): 18 for this post (run total read 0 in the worktree; check the run's out/paid/RUN_ID). No take spent.

## Fact-check signature
- Signed on content, hash pending: every number, name and date in all six lines matches C15 to C20 and C23 verbatim (filed 12-23, comments by February 26th, about 200 ANCs, 70 million acres as BLM's own count, C17 framed as what the proposal addresses, no ANILCA claim); `fact_check.by` is "fact-checker" but `lines_sha256` is empty and one open flag stands.
- Line 4 changed (C18 overstated): now "Yet the definition lists seven exclusions, including emergency vehicles in emergency use and powered wheelchairs." (15 words, C18's own wording; "from ... to" also implied emergency vehicles were the first exclusion, they are item 2 of 7). Lines 1, 2, 3, 5, 6 unchanged.
- sha: the old 1f2ff603... no longer applies; the new lines_sha256 was not computed and `reel_voice.py --lint --film` was not re-run because this session had no shell. Next step: recompute the sha with the room helper, run the lint, write the sha and clear `open_flags`. No Gemini take spent.
- Hash written (phase runner, 07:3x UTC Dec 25): lines_sha256 374c69595816fe392c1b201ee088cb09a53d5bd649419a0016da07a86a283527 (scene_plan.sha_of of the six lines with the fact-checker's line 4), open_flags cleared, `reel_voice.py --lint --film` clean, 90 words. Line 4 checked against C18's claim text (seven exclusions incl. emergency vehicles in emergency use, powered wheelchairs). SIGNED. Build stage may start (steps 3 to 7).

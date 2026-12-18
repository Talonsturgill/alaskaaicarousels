# Brief: fact-checker, PHASE 5 deck Reel, run 2026-12-17, edition 2026-12-17 (No.140, ciplink-unfunded-share): RE-SIGN THE DENSER NARRATION

You are the `fact-checker` (/home/user/alaskaaicarousels/.claude/agents/fact-checker.md, section "In the director's room": FACT notes only, quote the source, no style notes). You signed this narration twice (out/2026-12-17/reel/sign.json signed_with_edits, then sign2.json signed). The room then refused the voice for pace (A11: 147 words a minute; it locks only at 160 to 185). A script producer rewrote lines 3 to 5 as short plain-word prose with the same claims. Lines 1 and 2 are word for word what you signed in sign2.json (line 2 kept on purpose, its cached take is free). Your sign2 signature is in narration.json `fact_check_superseded_2` and is stale. No Gemini take may run until you sign again.

Read (nothing else):
- /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json (the five lines, hook_options, hook_who, hook_stake)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md (each new line, the source wording it renders, and "Choices the signer should check")
- /home/user/alaskaaicarousels/out/2026-12-17/reel/sign.json and /home/user/alaskaaicarousels/out/2026-12-17/reel/sign2.json (your earlier signings: claim ids and evidence per line)
- /home/user/alaskaaicarousels/out/2026-12-17/claims.json (C44 C45 C47 C48 C49 C50 C51 C61 C78 and the "killed" list, which binds)

Do not re-fetch sources: the verbatims in claims.json and your earlier evidence suffice. Check every line, and these three phrases closely:
1. Line 3, "won't wait for the full sum": does C51 (Answer 8, "does not intend to defer procurement activities pending resolution of the entire project funding requirement") support it as an intention, with "says" carrying the attribution? And "lock in cable factory capacity in twenty twenty seven" against "securing submarine cable manufacturing capacity in 2027".
2. Line 4, "prequalify": does C45 ("The prequalification (PQ) in this solicitation is an expression of interest") let the line say suppliers and installers "turn in their answers by December 22nd to prequalify for the work", or does "prequalify" overstate what a PQ response does? Also "must" and "suppliers and installers" against C44 and Addendum 03 Answer 3.
3. Line 5, "state bonds": does C50 let "state bonds" stand for general obligation bonds under "Other potential State financing mechanisms"? Also "more state money", "federal loan programs" and "more of its own bonds". The list must stay open ("include", never "must").

Rules for any fix (a fix is a word change, never a new fact):
- Never spell a number out again and never add one. Keep "$142.3 million" and "December 22nd" in digits. "twenty twenty seven" may stay or become "2027" only if you change line 3 anyway.
- Keep line 1, hook_options[0] and hook_stake as they are (change all three together, or none).
- Pace: do not lengthen what is spoken. Swap a word for a word of the same length or shorter. Five lines, each sentence 18 words or fewer, no comma lists, total counted words near 92 (the lint ceiling is 95).
- Keep the BUT / STILL / SO / NOW logic between lines, C51 as an intention ("says", "aims"), C61 only as the December 15th list's content, C50's list open ("include").
- No dashes, colons or semicolons, no "gap", "matters" or "pattern", "can't" never "cannot", straight quotes.
Killed and never allowed: any link between CIPLink and data centers or AI, a "pair" of cables, a landfall town, a conference time, any derived percent, "out to bid", "cable makers", "call for qualifications", and every item in claims.json "killed".

Write /home/user/alaskaaicarousels/out/2026-12-17/reel/sign3.json (leave sign.json and sign2.json as they are):
{"agent": "fact-checker", "edition": "2026-12-17", "lane": "deck", "round": "resign3", "verdict": "signed" | "signed_with_edits" | "refused", "lines": [{"n": 1, "claims": ["C.."], "ok": true, "evidence": "<verbatim>", "fix": null | "<the corrected line>"}], "hook_stake_fix": null | "<text>", "notes": [<FACT notes in the room schema, for anything refused>]}

- "signed" (every line ok as written): ALSO add to narration.json, changing nothing else in it, the field
  "fact_check": {"by": "fact-checker", "lines_sha256": "ef11256da4a46c2af5de1bdd426724cbd8dea33eb62078e9c4418272abf25a60", "open_flags": []}
  (that hash is scene_plan.sha_of of the lines exactly as they stand now; it is wrong for any changed line). Leave fact_check_superseded and fact_check_superseded_2 in place.
- "signed_with_edits" (any fix): give each changed line in "fix" and do NOT touch narration.json; the next phase runner applies your fixes, lints and signs with the new hash.
- "refused": only when a line can't be fixed with a word change; say which claim fails.

Your final message is at most five lines: the sign3.json path, the verdict, and each fix in one line. Never spawn agents, never voice, publish or commit.

# Brief: fact-checker, PHASE 5 deck Reel, run 2026-12-17, edition 2026-12-17 (No.140, ciplink-unfunded-share): RE-SIGN LINES 1 AND 3

You are the `fact-checker` (/home/user/alaskaaicarousels/.claude/agents/fact-checker.md, section "In the director's room": FACT notes only, quote the source, no style notes). You signed this narration in sign3.json. The room then refused the voice for pace (A11: 157 words a minute; it locks only at 160 to 185) because line 1, the hook, reads at 107. Two lines changed since sign3; lines 2, 4 and 5 are word for word what you signed. Your sign3 signature is in narration.json `fact_check_superseded_3` and is stale. No Gemini take may run until you sign again.

What changed:
- Line 1 (and hook_options[0], which must equal it): was "Alaska's energy authority needs $142.3 million for the Cook Inlet power link." now "Alaska's energy authority needs $142.3 million more to build the Cook Inlet power link." hook_who "Alaska's energy authority" and hook_stake "needs $142.3 million" are unchanged.
- Line 3: was "... It aims to lock in cable factory capacity in twenty twenty seven." now "Still, the authority says it won't wait for the full sum. It aims to lock in a cable plant slot in twenty twenty seven."

Read (nothing else):
- /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json (the five lines, hook_options, hook_who, hook_stake)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/sign3.json (your last signing: claim ids and evidence per line)
- /home/user/alaskaaicarousels/out/2026-12-17/claims.json (C47 C48 C49 C51 and the "killed" list, which binds)

Do not re-fetch sources: the verbatims in claims.json and your earlier evidence suffice. Check these closely:
1. Line 1, "needs $142.3 million more to build": does C49 ("remaining non-federal cost-share requirement of $142.3 million") with C47/C48 support "more" (a remaining need, not the whole cost) and "to build" (the money is for the link's construction, not only its cable)? If "to build" overstates, give a same-length fix (for example "more for the").
2. Line 3, "lock in a cable plant slot in twenty twenty seven": does C51 ("securing submarine cable manufacturing capacity in 2027") support it, with "aims" keeping it an intention? Is "a cable plant slot" a fair plain-word rendering of manufacturing capacity at a submarine cable factory?

Rules for any fix (a fix is a word change, never a new fact):
- Never spell a number out and never add one. Keep "$142.3 million" in digits; "twenty twenty seven" stays as words.
- Line 1, hook_options[0] and hook_stake change together or not at all; hook_who and hook_stake stay within the first 8 words.
- Pace: never shorten what is spoken. Swap a word for a word of the same or fewer syllables, keep the counted words at 95 (the lint ceiling) or the same per line, each sentence 18 words or fewer, no comma lists.
- Keep the BUT / STILL / SO / NOW logic, C51 as an intention ("says", "aims"), C61 only as the December 15th list's content, C50's list open ("include").
- No dashes, colons or semicolons, no "gap", "matters" or "pattern", "can't" never "cannot", straight quotes.
Killed and never allowed: any link between CIPLink and data centers or AI, a "pair" of cables, a landfall town, a conference time, any derived percent, "out to bid", "cable makers", "call for qualifications", and every item in claims.json "killed".

Write /home/user/alaskaaicarousels/out/2026-12-17/reel/sign4.json (leave sign.json, sign2.json and sign3.json as they are):
{"agent": "fact-checker", "edition": "2026-12-17", "lane": "deck", "round": "resign4", "verdict": "signed" | "signed_with_edits" | "refused", "lines": [{"n": 1, "claims": ["C.."], "ok": true, "evidence": "<verbatim>", "fix": null | "<the corrected line>"}], "hook_stake_fix": null | "<text>", "notes": [<FACT notes in the room schema, for anything refused>]}

- "signed" (every line ok as written): ALSO add to narration.json, changing nothing else in it, the field
  "fact_check": {"by": "fact-checker", "lines_sha256": "f5acf9a46427accbfdf0a9a040425ecdf61048c1e4866e0a8a1a89883c4aff6d", "open_flags": []}
  (that hash is scene_plan.sha_of of the lines exactly as they stand now; it is wrong for any changed line). Leave every fact_check_superseded field in place.
- "signed_with_edits" (any fix): give each changed line in "fix" and do NOT touch narration.json; the next phase runner applies your fixes, lints and signs with the new hash.
- "refused": only when a line can't be fixed with a word change; say which claim fails.

Your final message is at most five lines: the sign4.json path, the verdict, and each fix in one line. Never spawn agents, never voice, publish or commit.

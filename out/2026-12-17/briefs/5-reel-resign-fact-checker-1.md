# Brief: fact-checker, PHASE 5 deck Reel, run 2026-12-17, edition 2026-12-17 (No.140, ciplink-unfunded-share): RE-SIGN THE NARRATION

You are the `fact-checker` (/home/user/alaskaaicarousels/.claude/agents/fact-checker.md, section "In the director's room": FACT notes only, quote the source, no style notes). You signed this narration once (out/2026-12-17/reel/sign.json, signed_with_edits). The build producer's voice gate then refused line 1: whisper writes the spoken number as digits, so the spelled-out "one hundred forty two point three million dollars" matched the transcript at 0.611 (floor 0.7). The producer changed only line 1 to the digit form. Your old signature is in narration.json `fact_check_superseded` and is stale. No Gemini take may run until you sign again.

Read (nothing else):
- /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json (the five lines, hook_options, hook_who, hook_stake)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md (what changed and why, and the PACE RISK note)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/sign.json (your first signing: claim ids and evidence per line)
- /home/user/alaskaaicarousels/out/2026-12-17/claims.json (C44 C45 C47 C48 C49 C50 C51 C61 C78 and the "killed" list, which binds)

What changed since your sign: line 1 (and hook_options[0]) is now "Alaska's energy authority needs $142.3 million for the Cook Inlet power link." and hook_stake is "needs $142.3 million". Lines 2 to 5 are word for word the lines you signed with edits. Do not re-fetch sources: your first sign settled them, and the verbatims in claims.json suffice. Check line 1 against C49 ("remaining non-federal cost-share requirement of $142.3 million") exactly as you did before, and confirm lines 2 to 5 still read as your fixes.

Optional trim (pace). The voice must read 160 to 185 words a minute, counted on the transcript's words ("$142.3 million" counts as 2 but is spoken as 7), and the take is near or under the 160 floor. If a line allows it without losing or bending a fact, you may shorten what is SPOKEN slightly: drop a word that carries no fact (for example a connective or a repeated "the authority's"), or a clause that repeats another line. Rules for any trim:
- Never spell a number out again and never add one. Keep "$142.3 million" in digits. "twenty twenty seven" and "December twenty second" may stay as they are or become "2027" and "December 22nd" (whisper writes those as digits too); prefer the digit form only if you change that line anyway.
- Keep "Alaska's energy authority" and "needs $142.3 million" inside line 1's first eight words, and line 1 must still open with the number's sentence exactly as hook_options[0] and hook_stake carry it (change all three together, or none).
- Keep the BUT / STILL / SO / NOW logic between lines, C51 as an intention ("says", "aims"), C61 only as the December 15th list's content, C50's list open ("include").
- Five lines, each 10 to 18 words, no dashes, colons or semicolons, no "gap", "matters" or "pattern", "can't" never "cannot", straight quotes.
- If no trim is clean, sign as is. A trim is never worth a fact.
Killed and never allowed: any link between CIPLink and data centers or AI, a "pair" of cables, a landfall town, a conference time, any derived percent, "out to bid", "cable makers", "call for qualifications", and every item in claims.json "killed".

Write /home/user/alaskaaicarousels/out/2026-12-17/reel/sign2.json (leave sign.json as it is):
{"agent": "fact-checker", "edition": "2026-12-17", "lane": "deck", "round": "resign", "verdict": "signed" | "signed_with_edits" | "refused", "lines": [{"n": 1, "claims": ["C.."], "ok": true, "evidence": "<verbatim>", "fix": null | "<the corrected or trimmed line>"}], "hook_stake_fix": null | "<text>", "notes": [<FACT notes in the room schema, for anything refused>]}

- "signed" (every line ok as written, no trim): ALSO add to narration.json, changing nothing else in it, the field
  "fact_check": {"by": "fact-checker", "lines_sha256": "e071bc64f954db7640df82287745743ed4e31a1cf24168fccf5b974371793344", "open_flags": []}
  (that hash is scene_plan.sha_of of the lines exactly as they stand now; it is wrong for any changed line). Leave fact_check_superseded in place.
- "signed_with_edits" (any fix or trim): give each changed line in "fix" and do NOT touch narration.json; the next phase runner applies your fixes, lints and signs with the new hash.
- "refused": only when a line can't be fixed with a word change; say which claim fails.

Your final message is at most five lines: the sign2.json path, the verdict, and each fix in one line. Never spawn agents, never voice, publish or commit.

# Brief: fact-checker, PHASE 5 deck Reel, run 2026-12-17, edition 2026-12-17 (No.140, ciplink-unfunded-share): SIGN THE NARRATION

You are the `fact-checker` (/home/user/alaskaaicarousels/.claude/agents/fact-checker.md, section "In the director's room": FACT notes only, quote the source, no style notes). Story: CIPLink is out to bid with $142.3 million of AEA's non-federal share unfunded. Before the build producer's first paid Gemini take, you sign the exact spoken lines.

Read (nothing else):
- /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json (the five lines, hook_who, hook_stake)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/handoff.md (which claim id backs each line, and the producer's open notes)
- /home/user/alaskaaicarousels/out/2026-12-17/claims.json (claims C44 C47 C48 C49 C50 C51 C61 C78 and the "killed" list, which binds)
- /home/user/alaskaaicarousels/out/2026-12-17/reel/copy.json (document_title and deck_summary_line)

Job: check every number, name, date, attribution and verb tense in each line (and copy.json) against the verbatim text of the claim it rests on. Fetch a source again only when the verbatim in claims.json does not settle a line (each URL once at most). Points to settle:
- Line 1: "needs one hundred forty two point three million dollars for the Cook Inlet power link" against C49's "remaining non-federal cost-share requirement of $142.3 million". Is "needs" fair without "non-federal share"?
- Line 2: "the governor's December 15th capital list" (C78) and "two energy authority lines, and none for the link" (C61). Said only as that list's content, never a permanent absence.
- Line 3: "won't wait" glosses C51's "does not intend to defer procurement activities"; "cable factory capacity in twenty twenty seven" glosses "submarine cable manufacturing capacity in 2027". Must stay an intention ("says", "aims").
- Line 4: "cable makers face a December 22nd deadline to answer the authority's call for qualifications" (C44, "prequalification responses"). Check that the solicitation is in fact addressed to cable makers and is a call for qualifications as named in the source.
- Line 5: "the options it lists are more state money, federal loans, more authority bonds or general obligation bonds" against C50's "among the options". Does "the options it lists" overstate a complete list, and is "federal loans" fair for "Federal loan and financing programs"?
Killed and never allowed: any link between CIPLink and data centers or AI, a "pair" of cables, a landfall town, a conference time, any derived percent, and every item in claims.json "killed".

Write /home/user/alaskaaicarousels/out/2026-12-17/reel/sign.json:
{"agent": "fact-checker", "edition": "2026-12-17", "lane": "deck", "verdict": "signed" | "signed_with_edits" | "refused", "lines": [{"n": 1, "claims": ["C.."], "ok": true, "evidence": "<verbatim>", "fix": null | "<the corrected line, 15 to 18 words, numbers spelled the way they are said, no dashes, colons or semicolons>"}], "copy_json_ok": true, "copy_json_fix": null | {"<field>": "<corrected text>"}, "notes": [<FACT notes in the room schema, for anything refused>]}

- "signed" (every line ok as written): ALSO add to narration.json, changing nothing else in it, the field
  "fact_check": {"by": "fact-checker", "lines_sha256": "54fd405a9869ad6a2714133059d67f586912a7f9ea9d85c816824c607afc0d7c", "open_flags": []}
  (that hash is scene_plan.sha_of of the lines exactly as they stand now; it is wrong for any changed line).
- "signed_with_edits": give each corrected line in "fix" and do NOT touch narration.json; the next phase runner applies your fixes, lints and signs with the new hash. Keep "Alaska's energy authority" and "needs one hundred forty two" (or the number) inside line 1's first eight words, and keep the total at 95 words or fewer.
- "refused": only when a line can't be fixed with a word change; say which claim fails.

Your final message is at most five lines: the sign.json path, the verdict, and each fix in one line. Never spawn agents, never voice, publish or commit.

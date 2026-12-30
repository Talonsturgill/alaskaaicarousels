# Sign brief: narration.json and brief.json, 2026-12-29-velocity-2 (Sitka Ordinance 2026-32)

You are the orchestrator's fact-checker (not the producer). Folder: /home/user/velocity-worktree/out/velocity/2026-12-29-velocity-2
Facts only from claims.json (look 2, 17 primary claims) and the local PDFs in sources/ (memo.pdf, pc.pdf, agenda.pdf).
Do NOT request sitka.legistar.com, webapi.legistar.com or kcaw.org. Spend no Gemini takes.

## What to sign
1. brief.json is already submitted to the room with fact_check {by: "fact-checker (4.6-5-fact-checker-2, signed claims.json look 2)", signed C01 to C17}. Confirm its claims block matches claims.json (text = claim, quote = verbatim). If it does not, say so; do not edit the room.
2. narration.json `lines` (sha_of = 446525e1d756ed069b2896bcfa59f965be8807e0560a5d1dec57dc5b9bad1d47), read each word against its claims_by_line:
   - L0 "One hundred to three hundred homes can run on one megawatt, Sitka's draft law finds." (C09, C01). Drops "conservatively" and "high-demand"; "draft law" for the ordinance. Judge whether that understates or overstates.
   - L1 "But AI and machine learning set off a rush to build data centers, the draft says." (C06, "spurred rapid growth and expansion in the data center construction sector"). Is "a rush to build" fair for that?
   - L2 "So on Sitka's grid, an island run all on hydro, one data center could take what homes need." (C07, C09 "a single data center could use capacity needed for existing customers"). No Sitka data center is proposed; "could" must carry it.
   - L3 "That's why it would pause each data center permit, even a request for power, for twelve months." (C10 "any application, permit, or other approval ... an electric service request"; C05 12 months). "would", not in effect.
   - L4 "Now the Assembly has the last word, and its final reading is set for January twelfth." (C03 "2nd and final reading: 01/12/27"; C02). January 12th is 2027; spoken without the year. "has the last word" = the Assembly adopts or rejects at final reading: confirm the documents support it.
   Locks: never "took up", "passed", "voted", "approved", "enacted", "ban"; no colons, semicolons or dashes; no gap/matters/pattern; "can't" never "cannot".
3. If every line holds, add to narration.json exactly:
   "fact_check": {"by": "fact-checker (4.6-5-fact-checker-2)", "lines_sha256": "<sha above, recomputed>", "open_flags": []}
   Recompute: python3 -c "import json,sys;sys.path.insert(0,'scripts');import scene_plan;print(scene_plan.sha_of(json.load(open('out/velocity/2026-12-29-velocity-2/narration.json'))['lines']))" (run from /home/user/velocity-worktree)
   If a line fails, do not sign: write the exact replacement words (13 to 18 words, same link word first) in open_flags and the orchestrator reruns the script stage for that line. Any changed line needs `python3 scripts/reel_voice.py --lint out/velocity/2026-12-29-velocity-2/narration.json --film` clean and a new sha.
4. Also check beats.json picture notes: on-screen figures only C09 (1 MW, 100 to 300), C05 (12 months), C02 (Dec. 29 first reading), C03 (Jan. 12 final reading). 11 of 16 and 4 to 0 (C13, C14) are NOT spoken, so keep them off screen (numbers_match) and leave them for captions.
Final message: at most five lines: signed or not, the sha, any flag.

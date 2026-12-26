# Caption room machine checks (Phase 6 step 3, before the critic), 2026-12-25

Candidate A = caption_room/director-1.md (QUOTE FIRST / Q AND A / PREDICTION). Text extracted to candidate-A.txt, deck summary candidate-A.summary, Instagram instagram-A.txt.
Candidate B = caption_room/director-2.md (THE ABSURD DETAIL / COLD OPEN, WARM CLOSE / WHO DECIDES). Same file names with -B.

- caption_check.py --ledger ledger/captions.json --deck-summary: A PASS (887 chars, hook 137), B PASS (880 chars, hook 119). Reports caption_report-A.json, caption_report-B.json (0 fails each).
- caption_gate.review (linkedin, facebook on caption; instagram on Instagram caption): 0 blocks both. Only auto-fix on LinkedIn: joins the opening lines into one first paragraph (both).
- Instagram words before hashtags: A 43, B 49 (cap 55). Both open on "0.12 radians."
- Burns: neither opening, structure or close is in the forbidden windows (caption_burns.txt). Ledger lacks No.143 (2026-12-24: LEDGER TALLY / PUNCH THEN PROOF / FORK), treated as forbidden: no clash.
- Close history: prediction family last used 2026-12-22 (A), WHO DECIDES family last 2026-12-10 (B).
- Machine cannot judge: A capitalizes the first letter of C03's verbatim ("increased" in the source) inside straight quotes; both directors invented their hashtag sets (brand.yaml lists none); A says "the AI line" in the deck summary, B says "the machine learning line".

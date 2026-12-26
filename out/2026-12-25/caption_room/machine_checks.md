# Caption room machine checks (Phase 6 step 3, before the critic), 2026-12-25

Candidate A = caption_room/director-1.md (QUOTE FIRST / Q AND A / PREDICTION). Text extracted to candidate-A.txt, deck summary candidate-A.summary, Instagram instagram-A.txt.
Candidate B = caption_room/director-2.md (THE ABSURD DETAIL / COLD OPEN, WARM CLOSE / WHO DECIDES). Same file names with -B.

- caption_check.py --ledger ledger/captions.json --deck-summary: A PASS (887 chars, hook 137), B PASS (880 chars, hook 119). Reports caption_report-A.json, caption_report-B.json (0 fails each).
- caption_gate.review (linkedin, facebook on caption; instagram on Instagram caption): 0 blocks both. Only auto-fix on LinkedIn: joins the opening lines into one first paragraph (both).
- Instagram words before hashtags: A 43, B 49 (cap 55). Both open on "0.12 radians."
- Burns: neither opening, structure or close is in the forbidden windows (caption_burns.txt). Ledger lacks No.143 (2026-12-24: LEDGER TALLY / PUNCH THEN PROOF / FORK), treated as forbidden: no clash.
- Close history: prediction family last used 2026-12-22 (A), WHO DECIDES family last 2026-12-10 (B).
- Machine cannot judge: A capitalizes the first letter of C03's verbatim ("increased" in the source) inside straight quotes; both directors invented their hashtag sets (brand.yaml lists none); A says "the AI line" in the deck summary, B says "the machine learning line".

## Rerun, candidate C (caption_room/director-3.md, TIMELINE COLLAPSE / NEW: THE FIELD YEAR / SUFFICIENCY TEST), runner 11
- Extracted candidate-C.txt, candidate-C.summary (appears verbatim in the caption), instagram-C.txt.
- caption_check --ledger --deck-summary: PASS 877 chars, hook 134, 5 commas (0.6 of budget), 0 fails 0 warns (caption_report-C.json).
- caption_gate.review rewrite=False: linkedin, facebook, threads (caption) and instagram (IG caption) 0 blocks. Only fix: LinkedIn joins the opening lines (as A and B).
- Instagram 40 words before hashtags (cap 55), number first ("0.12 radians").
- Brief's hard rules: "radians" in full, no degrees or definitions, no 0.06/0.12 comparison or subtraction words, AI line in first dark tied to December 20th, C07 unused, summer beat timeless (C06 only), C05 phrased as a plan, close is evidence sufficiency (not PREDICTION/FORK/STAKE/WHO DECIDES), Whitney and Huettmann of UAF's EWHALE Lab named. Meets the critic's if_neither.
- VERDICT (phase_6 step 3, the capped extra round): C ships as the winner, byte for byte. caption.txt = candidate-C.txt, caption_check PASS.
- Recorded demerits for the ledger note: C04's attribution sits in the freeze-up beat though it covers the seasonal signal as a whole (stated as attribution, not as an autumn event); TIMELINE COLLAPSE is its 13th use (last 2026-12-03); refreeze is said twice (hook and freeze-up).

# caption-critic brief, Phase 6 step 3, run 2026-12-25 (Carousel No.144)

Judge the caption room's two candidates under your agent definition and return ONLY its JSON (winner, verdicts, one_fix, if_neither, plus `deck_summary` for the winner verbatim).

Read, by path (repo /home/user/alaskaaicarousels):
- Candidate A: out/2026-12-25/caption_room/director-1.md
- Candidate B: out/2026-12-25/caption_room/director-2.md
- Machine checks already run on both (both PASS the linter and gate): out/2026-12-25/caption_room/machine_checks.md
- The room's common brief and laws: out/2026-12-25/briefs/ctx/caption_room_common.md
- Burn list (what the ledger forbids today): out/2026-12-25/caption_burns.txt. Note No.143 (2026-12-24, LEDGER TALLY / PUNCH THEN PROOF / FORK) is missing from the ledger and counts as shipped.
- Ledger: ledger/captions.json (read the last 12 entries for the anti-template bar)
- Claims: out/2026-12-25/claims.json (C01 to C07; the Dec 20th paper itself has no AI, C07 is a non peer reviewed preprint, no local stake claim exists)
- Storyboard: out/2026-12-25/storyboard.md
- knowledge/CAPTION_CRAFT.md

Judge the points no machine can: whether capitalizing C03's verbatim inside straight quotes is acceptable, whether each close is a real question the claims support, and whether the AI correction lands honestly. No colon, dash or semicolon in any fix you write. Write "can't", never "cannot".

The main session saves your JSON verbatim to out/2026-12-25/caption_room/critic.json.

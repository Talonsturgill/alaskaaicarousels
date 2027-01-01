# phase-runner: run 2026-12-31, finish phase_10.md, then phase_11.md up to the social delivery
The fresh scorer's card is saved at out/2026-12-31/score_report.json: 8.39, art 8 (7 before the craft cycle), no hard fails. The craft cycle's version is the better one, so it ships.
1. Add the craft_cycle record, run ship_gate and gate_status --sync. The rubric's own threshold binds. If the card's `threshold` field differs from config/scoring_rubric.yaml, correct that one field from the file and log it. Don't touch a score.
2. Phase 11: archive to runs/2026-12-31/, ledgers, docs rebuild with site_build, social_feedback.json as []. Check whether ledger/captions.json is missing No.148 (December 29th) and add it from its shipped run only if it is. Copy.json's C40 cite for the final-approval hedge is C30: fix that note.
3. Branch tsturg/amazing-newton-ufosnd: commit, push, open the PR READY, not a draft (CLAUDE.md's merge policy). Nothing in the commit or PR may name a model. Merge is Phase 12 step 5, not now.
4. Social delivery waits. The deck Reel's final cut is still being judged. Do every step that doesn't need the Reel: write each platform's caption and manifest and dry run what can be dry run. LinkedIn leads with Fairbanks and gives Sitka one line (story_guard REPEAT there). Never say Fairbanks passed or voted on it, never split the 23 of 24, never "pause starts at the hearing". Publish nothing.
5. Don't touch ledger files that cron writes. Don't touch film files.
Return NEXT with the exact step that needs the Reel and the Reel paths it expects. HANDOFF, checkpoint.

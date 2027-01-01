# phase-runner: run 2026-12-31, phase_11.md step 3 on: the deck's social delivery, then the owed alert and prune
Read out/2026-12-31/HANDOFF.md (last blocks) and prompts/run/daily_social_delivery_owner.md.
The deck Reel the room released is named in out/2026-12-31/room/ (the release or pass record) and by `director_room.py status 2026-12-31`. Expected: film/reel_final.mp4, film/reel_final_square.mp4, film/reel_final_voiceonly.mp4 for Pinterest. Publish exactly the released bytes. If the helper wants another file name, hard-link it, never re-encode.
1. Build the manifests with out/2026-12-31/social/deck_manifests.py, dry run all 13, Telegram first. Look at each caption once more: Fairbanks leads, Sitka is one line on LinkedIn only, nothing says Fairbanks passed or voted on it, the 23 of 24 stays whole, no "pause starts at the hearing", and the music credit is on every platform with music.
2. Publish through scripts/upload_post_rest.py in the windows it gives. If a gate refuses copy, fix the copy. If it refuses the film, stop and report the exact words. Never edit a review, verdict or gate.
3. Read every platform back. Check platform_coverage for this edition.
4. Copy the Reel, narration.json and the verdict into runs/2026-12-31/reel/ as the phase says. Run docket_alerts.py --dry-run first and read the composed message: only real docket events, at most one email. Then run it as the phase says. Then prune_runs.py, looking at what it would delete first.
5. Commit, push to tsturg/amazing-newton-ufosnd (PR #757). Don't merge. HANDOFF, checkpoint.
Another runner may be committing Phase 12 work on the same checkout: commit only your own files.
Reply with the STATUS line, each platform's result and time, the alert's result, and anything refused.

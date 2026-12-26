# Brief: phase-runner, publish ONE velocity edition: 2026-12-25-velocity-1 (DMV amendment update)
Worktree /home/user/velocity-worktree. Read the Phase 4 publish part of `prompts/velocity_routine.md` there and only the v1 lines of `/home/user/alaskaaicarousels/out/2026-12-25/HANDOFF.md`.
- Files: `reel_r3.mp4` (sha cb85cf4a...) and `reel_r3_square.mp4` (sha 581752ea...) in out/velocity/2026-12-25-velocity-1/. Check both shas first. Never the older reel.mp4 or its square. If `publish` has no --video/--square option, use manifests/send/readback, which do.
- Confirm the story_guard override from pick.md is recorded in ledger/story_guard.json; if not, run the exact command in pick.md.
- Command shape: `python3 scripts/velocity_publish.py publish --edition 2026-12-25-velocity-1 --alert deadline:2027-01-04 --reserve carousel` with the right video files. Dry run first. X slot noted earlier: 14:15Z December 26th.
- Every gate is binding: never bypass, edit or skip one. A refused platform: fix it only in the caption files, within the signed facts, else report the exact refusal. Never send a platform twice: on an unclear result, check history or status before any retry.
- After sending: read-back every caption, then record the edition in ledger/velocity.json by the routine's own command (made_by one agent per post, film_review path; the shipped file is unscored, so quote no score for it).
- Never put a personal name, email or project detail in a request. No comments or messages beyond what the publish script itself does.
- Don't commit yet (the Wrap commits); don't touch editions 2 or 3.
Write per-platform results (status, post id or schedule time, read-back) to `/home/user/alaskaaicarousels/out/2026-12-25/briefs/results/publish_v1.md`. Reply in ten lines or fewer.

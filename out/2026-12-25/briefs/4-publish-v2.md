# Brief: phase-runner, publish ONE velocity edition: 2026-12-25-velocity-2 (deep learning maps Nome thaw ponds)
Worktree /home/user/velocity-worktree. Read the Phase 4 publish part of `prompts/velocity_routine.md` there and only the v2 lines of `/home/user/alaskaaicarousels/out/2026-12-25/HANDOFF.md`.
- Files: `reel_r4.mp4` (sha dd209c72...) and `reel_r4_square.mp4` (sha a241d163...) in out/velocity/2026-12-25-velocity-2/. Check both shas first. Never the older reel.mp4 or its square. If `publish` has no --video/--square option, use manifests/send/readback, which do.
- pick.md says story_guard is clear with no override owed. Confirm with story_guard check.
- Command shape: `python3 scripts/velocity_publish.py publish --edition 2026-12-25-velocity-2 --reserve carousel` with the right video files. Dry run first. Take the X slot the tool gives; no alert flag.
- Every gate is binding: never bypass, edit or skip one. A refused platform: fix it only in the caption files, within the signed facts, else report the exact refusal. Never send a platform twice: on an unclear result, check history or status before any retry.
- After sending: read-back every caption, then record the edition in ledger/velocity.json by the routine's own command (made_by one agent per post, film_review path; the shipped file is unscored, so quote no score for it).
- Never put a personal name, email or project detail in a request. No comments or messages beyond what the publish script itself does.
- Don't commit yet (the Wrap commits); don't touch editions 1 or 3, both already published, or the deck.
Write per-platform results (status, post id or schedule time, read-back) to `/home/user/alaskaaicarousels/out/2026-12-25/briefs/results/publish_v2.md`. Reply in ten lines or fewer.

## v2 notes
- Never ship reel.mp4 or reel_r3.mp4. film_review.json (rounds 2) judged reel_r3; the fixes landed after it in reel_r4, which has no score. Record its fails honestly as open items: voice_natural and the 146 wpm pace stand; the lettering, square, pin and card faults were fixed after that review and not re-judged.
- Run `velocity.py copy-check` first. The credit must match reel_r4.mp4.reel.json.
- For the Alaska day pass --now inside December 25th where a command needs it. After recording, run `python3 scripts/velocity.py owed` with that --now and report it.
- Then do the velocity Wrap (the routine's Wrap section): verify the music log holds the right track for all three editions (v1 Funk City, v2 Sankalpa Trailhead, v3 Calmant); commit the velocity work and ledgers on the worktree's own branch as the routine says, and land it on main by the routine's documented path. Rules: PR ready, never a force push, never rewrite main, no model identifier in any commit or PR text. The deck's run branch belongs to other agents: if landing needs that branch, stop after the commit and report NEXT with exactly what is left.

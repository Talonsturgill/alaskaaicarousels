# Brief: phase-runner, publish ONE velocity edition: 2026-12-25-velocity-3 (White House memo cites an Alaska case, SOMBER)
Worktree /home/user/velocity-worktree. Read the Phase 4 publish part of `prompts/velocity_routine.md` there and only the v3 lines of `/home/user/alaskaaicarousels/out/2026-12-25/HANDOFF.md`.
- Files: `reel_r3.mp4` (sha f0dbc921...) and `reel_r3_square.mp4` (sha 7634d903...) in out/velocity/2026-12-25-velocity-3/. Check both shas first. Never the older reel.mp4 or its square. If `publish` has no --video/--square option, use manifests/send/readback, which do.
- Confirm the story_guard override from pick.md is recorded in ledger/story_guard.json; if not, run the exact command in pick.md.
- Command shape: `python3 scripts/velocity_publish.py publish --edition 2026-12-25-velocity-3 --reserve carousel` with the right video files. Dry run first. Take the X slot the tool gives; no alert flag on this one.
- Every gate is binding: never bypass, edit or skip one. A refused platform: fix it only in the caption files, within the signed facts, else report the exact refusal. Never send a platform twice: on an unclear result, check history or status before any retry.
- After sending: read-back every caption, then record the edition in ledger/velocity.json by the routine's own command (made_by one agent per post, film_review path; the shipped file is unscored, so quote no score for it).
- Never put a personal name, email or project detail in a request. No comments or messages beyond what the publish script itself does.
- Don't commit yet (the Wrap commits); don't touch edition 2 or the deck.
Write per-platform results (status, post id or schedule time, read-back) to `/home/user/alaskaaicarousels/out/2026-12-25/briefs/results/publish_v3.md`. Reply in ten lines or fewer.

## Before publishing v3
1. Captions never say what the plea was for, so "a guilty plea by an Army soldier who used AI tools" can read as if using AI was the offence. In linkedin, facebook, telegram and youtube only, name it once in plain words from C14 (attempted production and trafficking of child sexual abuse material). No other detail, no defendant or victim name, no adjectives. Add C14 to copy_claims.json for those files. If a signed lock in the v3 room handoff or the routine's SOMBER rule forbids naming it in captions, leave the captions alone and say so. Then rerun `velocity.py copy-check` and the caption gate; if a gate refuses the words, restore the current text.
2. The recorded story_guard override calls the case "its example" and "the model". The memo only cites it. Re-record it with `story_guard.py override` using "cites the District of Alaska Herrera case in footnote 7" and why "A new federal directive to all agencies now cites the Alaska case and says DOJ will coordinate with state, local and tribal partners".
3. Never say the memo is dated December 22nd. "Reported December 22nd" is right.
4. v1 is already out: leave its posts and records alone. For the Alaska day, pass --now inside December 25th where a command needs it.

# Brief: upgrade-engineer, weekly machine pass, run 2026-12-23 (No.141)

Checkout: /home/user/alaskaaicarousels, branch `claude/carousel-2026-12-23` (PR #716, open, ready).
`scripts/machine_due.py --date 2026-12-23` exit 0: last pass 2026-12-15, 8 days, 133 items queued.

Read, in this order:
1. `prompts/machine_weekly.md`: your brief. It wins where your agent file disagrees.
2. `out/2026-12-23/week_digest.md`: the week's recurring themes (covers 2 shipped runs, 12-17 and
   12-23; nothing shipped December 18th to 22nd).
3. `out/2026-12-23/automation_retro.md`: today's deviations with evidence, and the trend_check
   standing offender (Artwork craft, 3 of 10, STALE since 2026-11-11; Legibility 2 of 10, never worked).
4. `knowledge/MACHINE_QUEUE.md` (Open section; today's 8 new items are at its top, and the 2026-12-23
   repeats were raised on the voice_takes, velocity length and director_room route-back items).
5. `out/2026-12-23/run_state.json` and `runs/2026-12-23/cost.json` (review share 12 percent, by_agent).
6. Phase 12 of the runbook: `prompts/run/phase_12.md` (hard rules for steps 1 to 3).

Incident notes from the showrunner: review spend hit the 10 percent cap mid-run (flow critic skipped,
pixel review stopped at 2 rounds, velocity cuts released without judge passes); 11 untagged Gemini
takes and 51 of 60 run takes used; kit sheet errors (voice 21 to 26 dB in code vs 15 to 24 in
PRODUCER_KIT.md and START.md, the 1.3 s mixer tail the deck Reel plan length must cover, sfx default
gain); the deck_reel.py credit_strip change (#715) and the velocity_publish.py filename fix (#714) were
in-run fixes already on main; PDF 39 MB from partial-alpha canvases; ask payload 649 bytes headroom;
checkpoint prune 403.

Do: the frontier scan (about 8 searches, a focus not in the last 3 `scan_log` entries of
`ledger/upgrades.json`, append a scan_log entry either way), then at most five bounded, verified
changes, the week's recurring themes and the standing offender first, each logged in
`ledger/upgrades.json`; mark shipped queue items `[x] ... | shipped 2026-12-23 upgrade(2026-12-23)`.
Append your upgrades and the offender answer (worked on, or deferred with why) to
`out/2026-12-23/automation_retro.md`.

Hard limits:
- Do NOT commit or push. The phase runner makes the `upgrade(2026-12-23):` commit and the SHA follow-up.
- Never touch `out/2026-12-23/room/`, `out/2026-12-23/reel/`, `runs/` slides or PDF, or the velocity
  worktree: the deck Reel is still in its room in parallel.
- Never weaken a gate or threshold. Never change a model setting (`model:` lines, `.claude/settings.json`
  model keys or effortLevel). Never write the cron ledgers or gas watch collectors and model
  (non-negotiable 19). No new runtime dependencies.
- An edit to `prompts/routine_instructions.md` is followed by `python3 scripts/runbook_split.py`;
  an edit to a film tool's source is followed by regenerating `knowledge/PRODUCER_KIT.md` with its
  generator, if one exists.
- Verify every script change (self-tests, `python3 tests/test_owner_rules.py`, and for engine changes
  render.py + qa.py on this run's slides and examples/demo-deck). No verification, no upgrade.
- No em or en dashes, no emojis, and none of the banned words in config/brand.yaml in any text you write.

Return at most ten lines: the changes made (file names), the queue items shipped, the offender answer,
and any change you could not verify.

# Brief: upgrade-engineer, Phase 12 weekly machine pass, run 2026-12-24 (No.143)

Repo /home/user/alaskaaicarousels, branch tsturg/amazing-newton-rlf2lo (PR #725, ready, not merged).
`python3 scripts/machine_due.py --date 2026-12-24` exited 0: "weekly machine pass DUE: 4 repeat
offender(s) queued, last pass 2026-12-23".

Your brief is `prompts/machine_weekly.md`. Read it whole and follow it exactly, including its hard
rules and its strict JSON return. Inputs, by path:

- Week digest: `out/2026-12-24/week_digest.md`
- Queue: `knowledge/MACHINE_QUEUE.md` (this run queued 11 items dated 2026-12-24 and raised 7)
- Run state: `out/2026-12-24/run_state.json`
- Incident notes: `out/2026-12-24/automation_retro.md` (deviation walk, cost and review cap) and
  `out/2026-12-24/HANDOFF.md` (read by `grep` or `tail`, it is long)
- Cost record: `runs/2026-12-24/cost.json` (`by_agent`, `review_share`)
- Phase 12 rules: `prompts/run/phase_12.md` steps 1 to 3 (frontier scan on a weekly day, at most
  five bounded changes, every change verified, logged in `ledger/upgrades.json`)

Trend check's top repeat offender is Artwork craft and genuine detail (weakest 4 of 10, STALE since
November 11th). The retro answered WORK ON IT: take it first, or state in your return exactly why
it is deferred again and what would have to be true to tackle it.

Hard limits for this run: never weaken a gate, threshold, hard-fail rule or score; never write
`ledger/gaswatch.jsonl`, `ledger/gaswatch_eia.json`, `ledger/power*.json`, `ledger/watch.json`,
`ledger/agency_watch.json`, `config/gaswatch_*`, or `docs/videos/`; never change a model setting
(agent `model:` lines, `.claude/settings.json` model or effort keys); do not commit, push or merge
(the showrunner commits your work as `upgrade(2026-12-24):`); no model or assistant name in any
text you write for a commit; spawn no agents. Write `config/machine_pass.json` as the brief says.

Return the strict JSON from `prompts/machine_weekly.md` and nothing else. The next phase runner
reads it from the path the main session saves it to:
`out/2026-12-24/upgrade_engineer_result.json`.

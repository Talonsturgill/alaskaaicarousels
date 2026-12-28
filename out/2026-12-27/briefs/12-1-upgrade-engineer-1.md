# Brief: upgrade-engineer, weekly machine pass, run 2026-12-27 (No.146)

Repo: /home/user/alaskaaicarousels, run branch tsturg/amazing-newton-rrakdm (PR #744, not merged). Work in
this checkout. Do not commit, push or merge: the showrunner commits your changes as the run's
`upgrade(2026-12-27):` commit and reruns every `verify` command you return.

Your brief is `prompts/machine_weekly.md`. Read it whole and follow it exactly, including its return
format (strict JSON) and `config/machine_pass.json`.

Why the pass is due today: `python3 scripts/machine_due.py --date 2026-12-27` exits 0 ("2 repeat
offender(s) queued, last pass 2026-12-24"). Tonight's Phase 12 raised two open items in
`knowledge/MACHINE_QUEUE.md` to `repeat: 2`: "deck_reel square" (its voice-only part was already fixed
tonight in commit 2c5c4b0a7; the square window flag and the music fade 0 read stay open) and "video_kit
music" (stray music plays, no music_log correction command).

Inputs:
- Week digest: out/2026-12-27/week_digest.md
- Run state: out/2026-12-27/run_state.json
- Tonight's incident notes and retro: out/2026-12-27/automation_retro.md (deviations, what was already
  fixed in-run, what was queued). Also out/2026-12-27/room/handoff.md and out/2026-12-27/room/cut_score_1.json
  for the deck Reel's release at the cap with T1 and T4 hard fails.
- trend_check --window 10: top repeat offender is "Artwork craft and genuine detail" (weakest 3 of 10,
  mean 7.44, last worked 2026-11-11, STALE). Work it or defer it in plain words.

Already done tonight, do not redo: commit 2c5c4b0a7 (deck_reel --film --voice-only-out, video_kit voice
passthrough, PRODUCER_KIT "Before the first cut" checklist for T1/T4, cut brief and accepted-note routes).

Hard limits: at most five changes; never weaken a gate, threshold, hard-fail rule, review cap or ship bar;
never change a model setting (CLAUDE.md model lock); Gas Watch collectors, model config and cron-written
ledgers are off limits; never write ledger/gaswatch*.json*, ledger/power*.json, ledger/watch.json,
ledger/agency_watch.json, config/gaswatch_*.json or docs/videos/. Leaf worker: spawn no agents.
House rules on any text you write: no em or en dashes, straight quotes, "can't" not "cannot", never the
words "gap", "matters" or "pattern" (or their plurals).

Return your strict JSON as your final message. The main session saves it verbatim to
out/2026-12-27/upgrade_engineer.json.

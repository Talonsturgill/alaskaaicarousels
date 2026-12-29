## Phase 0 (0.6 to 7), Phase 1, Phase 2 briefs (runner 1, 2026-12-28)
- P0 done: restore fresh run; prune failed (proxy 403, harmless); bootstrap ok (paid Gemini takes from 2026-12-12 restored to out/paid/carried/, reuse first). carousel_no 147. Weekly machine pass not due.
- Locked: out/2026-12-28/plan.md (instincts, variety constraints, dials 3/3/4, seasonal notes, trend block, standing weakness = LEGIBILITY AND PLATFORM FITNESS, never worked on), out/2026-12-28/run_state.json (wake, craft_refresh done).
- P1 done: 2 WebSearch calls, nothing new, FIELD_NOTES unchanged. Session searches used so far: 2.
- P2: run_cost phase 2 marked. Six scout briefs at out/2026-12-28/briefs/2-1-scout-{1..6}.md (1 maritime, 2 science, then 3 power, 4 policy, 5 field, 6 community); inputs _already_covered.txt, _recent_posts.txt, _feeds_<beat>.txt, _coverage_leads.txt beside them. agency_watch candidates: 0 tonight.
- Scouts cannot write files: each scout's JSON must be saved verbatim to out/2026-12-28/scouts/<beat key>.json (maritime, science, power, policy, field, community) before the next runner.
- Next runner starts at Phase 2 "Persist each scout's JSON ... then run freshness_gate.py scouts" (THIN re-brief once, else record in automation_retro.md).
- No tracked files changed (out/ is gitignored); nothing to commit yet.
## Phase 3.7 and 3.6 (runner 2, run while scouts were out; scouts/ untouched)
- 3.7 done: run_cost phase 3.7; view_tracker collect (80 live reads, 26 new posts) + score; block saved at out/2026-12-28/view_scorecard.txt. EXPLOIT day; follows lead: energy_data_centers 2.14x, film format, number hook. Ledger/views + docs/views.json committed (8eaae2f).
- OPEN for Phase 4: write runs/2026-12-28/view_choices.json (mode exploit) once the story/beat/hook is picked; carry the block into the Gmail draft (Phase 13) and Phase 14.
- 3.6 done: cron_health FAIL and gaswatch_health FAIL, both the upstream CINGSA "0]" Available Capacity cell (posting still 12/27 16:00, no Dec 28th reading yet). Incidents written: out/2026-12-28/cron_incidents.json, gaswatch_incident.json (blocker upstream). Re-run both audits and refresh audit_checked_utc in both incident files if they are re-run before ship (36 hour CI limit).
- Fixed: scripts/gaswatch_pagecheck.py used the UTC date, so it went red every Alaska evening; it now uses the Alaska date (7d9175698). Sign-off PASS 371 pages/18 checks; pagecheck PASS; screenshots at desktop and phone width in out/2026-12-28/site_look/ look clean.
- Lines for the draft: out/2026-12-28/site_signoff.txt.
- DEPENDS ON 3.5: 3.6 step 1/3 (site_build --date 2026-12-28 --out docs, then site_signoff and gaswatch_pagecheck, and browser_suites if the docket changed) must run again after the docket update.
## Phase 2 (persist + gate) and Phase 3 brief (runner 3)
- Scout gate: FAIL exit 1, no scout THIN (3 FULL, 3 EMPTY_DECLARED), so no re-brief; cause "no lead can pass" (0 lead-eligible, cutoff 2026-12-23). Scout JSON untouched.
- Fallback sweep done by runner (0 WebSearch, 10 WebFetch): out/2026-12-28/fallback_sweep.json. Maritime/science feeds had no AI item dated Dec 23+. Lead found in docket queue: DMV Knowledge Testing ITB 2027-0200-0183 Amendment One, Dec 23 (AI-assisted monitoring accepted, photo every 25 to 30 s), NOT COVERED, freshness judge ok age 5 (last eligible day). Verified against the PDF.
- Merged findings: out/2026-12-28/findings_merged.json, S1 (lead, DMV) + S2..S11 scouts' stories deduped (Petersburg x4 -> S8, Fairbanks x2 -> S7, Chena x2 -> S6). Petersburg KTOO Dec 28 only reports the Dec 14 vote.
- run_cost phase 3 marked; run_state research done. Fact-checker brief: out/2026-12-28/briefs/3-1-fact-checker-1.md, writes out/2026-12-28/claims.json.
- NEXT: Phase 3 "Then run claims_check.py --date 2026-12-28" (and save checkpoint); then Phase 3.5. automation_retro.md should note the scouts' zero-lead night and that the lead came from the docket queue.
## Phase 3 tail, Phase 4, Phase 4.6 start (runner 4)
- P3: claims_check PASS (85/85 usable, 67 primary); run_state claims done; checkpoint saved.
- P4: candidates.json (8 finalists), freshness.json, story_guard.json, selection.md written. S1 DMV is a REPEAT: velocity 2026-12-25-velocity-1 told Amendment One on all 10 platforms Dec 26 (guard only matched 3). Fallback ladder rerun (about 10 WebSearch, about 15 WebFetch) found nothing fresh. NO LEAD: out/2026-12-28/NO_DECK.md proposed (BLOCKER line), revocable if a 4th fresh story turns up.
- runs/2026-12-28/view_choices.json written (mode exploit, levers go to velocity). UNTRACKED/UNCOMMITTED, for the git-owning runner: runs/2026-12-28/view_choices.json. Copy candidates.json and freshness.json into runs/ at ship.
- P4.6: run_cost phase 4.6 marked; velocity.py owed 3. Worktree /home/user/velocity-worktree (detached origin/main 52d821652); Phase 0 done there (plan, connected.json, told.json, told_deck.txt, recent_posts.txt). No queue entry for 12-28.
- Velocity also needs primary events on/after 2026-12-23; none known untold. Two sweep scout briefs: out/2026-12-28/briefs/4_6-1-scout-{1,2}.md; save each JSON verbatim to /home/user/velocity-worktree/out/velocity/scouts/sweep-{1,2}.json.
- NEXT: velocity_routine.md Phase 1 from "Rank by" with the sweep results (candidates.json, beat_weight --velocity, checks, pick.md), deck lead reconsidered if 4+ fresh. coverage key for DMV: record:dmv-knowledge-test-ai-monitoring.
- automation_retro.md owes: scouts' zero-lead night; fallback runner missed the velocity ledger when calling S1 "NOT COVERED" (coverage.py does not read ledger/velocity.json); story_guard matched the Dec 26 DMV post on only 3 of 10 platforms.

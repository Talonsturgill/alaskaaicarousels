# HANDOFF 2026-12-17 (Carousel No. 140)

## phase 0 (wake), steps MODEL LOCK to 7: DONE
- model_guard: nothing moved (exit 0). No prompts/NEXT_RUN.md. run_guard: UTC 2026-12-18 CLEAR, Anchorage 2026-12-17 CLEAR, so run date 2026-12-17.
- run_cost phase 0 marked; checkpoint restore: fresh run; prune: 0. bootstrap OK (paid Gemini takes from 2026-12-12 in out/paid/carried/, reuse before paying).
- Wrote out/2026-12-17/run_state.json (carousel_no 140, effort medium, wake done) and out/2026-12-17/plan.md (top 5 instincts, variety bans, dials 4/3/4, seasonal context, trend block).
- Standing weakness attacked: artwork craft via busy art under text (quiet text field named in every dossier). Last three palettes all dark night grounds: prefer light or warm ground.
- Nothing to commit (out/ is gitignored, guard changed nothing). Checkpoint saved after wake.

## phase 1 (craft refresh): DONE; phase 2 (research sweep) to step "spawn scouts": DONE
- Phase 1: 4 searches (LinkedIn carousel/algorithm Dec 2026, warm-ground riso craft), nothing new vs Dec 15th scan, so no FIELD_NOTES entry (phase rule). run_state craft_refresh done; checkpoint saved.
- run_cost phase 1 and phase 2 marked. Scout inputs generated verbatim in out/2026-12-17/briefs/p2/ (already_covered.txt, recent_posts.txt, feeds_<beat>.txt, coverage_leads.txt). dedupe_check.py must run from repo root (relative ledger path).
- ledger/agency_watch.json candidates: EMPTY tonight; Beat D brief says so.
- Briefs: out/2026-12-17/briefs/2-sweep-scout-1..6.md = A maritime, B science, C power, D policy, E field, F community. Send 1 and 2 in one message, then 3 to 6.
- Next runner (phase 2 after scouts): main session saves each scout JSON verbatim to out/2026-12-17/scouts/<beat key>.json, then run freshness_gate.py scouts; re-brief a THIN scout once; research stays pending in run_state.

## phase 2 step "freshness_gate.py scouts": SPAWN re-briefs (phase rule: a THIN scout is re-briefed ONCE)
- Gate (out/2026-12-17/scouts_pass1/gate_pass1.txt): maritime FULL 5/4; science, policy, field EMPTY_DECLARED; power THIN 2/3; community THIN 2/3. Exit 1 for THIN only; leads exist (maritime, policy, field, power, community each lead-eligible), so no showrunner fallback ladder needed.
- First passes kept at out/2026-12-17/scouts_pass1/{power,community}.json. Re-briefs: out/2026-12-17/briefs/2-rebrief-scout-power-1.md (3 searches left), 2-rebrief-scout-community-1.md (0 searches, WebFetch only).
- Next runner: main session saves each re-brief JSON verbatim over out/2026-12-17/scouts/<beat>.json; rerun freshness_gate.py scouts; a scout still THIN goes in automation_retro.md with the gate's line and the run goes on. Then mark research done, checkpoint, run_cost phase 3, merge scouts, write fact-checker brief (phase_3.md + SOURCE FETCH SCOPE).

## phase 2 step "freshness_gate.py scouts" pass 2: DONE; phase 3 (claims): SPAWN fact-checker
- Gate pass 2 (out/2026-12-17/scouts/gate_pass2.txt): community still THIN 2/3 (re-brief had 0 searches, nothing_new under 12 queries), power now EMPTY_DECLARED 2/3. Recorded in out/2026-12-17/automation_retro.md; run goes on.
- research marked done in run_state.json; checkpoint saved; run_cost phase 3 marked.
- Merged all six scout JSONs verbatim into out/2026-12-17/merged_findings.json.
- Fact-checker brief: out/2026-12-17/briefs/3-claims-fact-checker-1.md (writes out/2026-12-17/claims.json itself, short report).
- Next runner (phase 3 after fact-checker): confirm claims.json exists (else main persists the agent's JSON), run `python scripts/claims_check.py --date 2026-12-17`, apply phase_3.md survival rules (<2 stories surviving => rerun fallback ladder once), mark claims done, checkpoint, go on to phase 3.5.

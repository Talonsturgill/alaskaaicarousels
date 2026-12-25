# Automation retro, run 2026-12-24 (No.143)

## Weekly pass

`python3 scripts/machine_due.py --date 2026-12-24` exits 0: "weekly machine pass DUE: 4 repeat
offender(s) queued, last pass 2026-12-23". The pass runs today, before the merge, so it rides PR #725.
The upgrade engineer's brief is `out/2026-12-24/briefs/12-1-upgrade-engineer-1.md`, the digest
`out/2026-12-24/week_digest.md`. This run queued 11 new items and raised 7 open ones in
`knowledge/MACHINE_QUEUE.md`. It made four upgrades, listed below.

## Top repeat offender (trend_check --window 10)

Artwork craft and genuine detail, weakest on 4 of 10 runs, mean 7.24, last worked on November 11th
(marked STALE). This run's art scored 6, then 7 after the craft cycle, and stayed 7 at round 3.
Answer: WORK ON IT. It goes to the weekly pass as the first theme, ahead of the frontier scan. The
next two (legibility and platform fitness 2 of 10, never worked; story arc 2 of 10) follow if slots
remain. The defect classes that keep shipping are top-loaded composition (5 runs) and ragged display
line (3 runs).

## Cost and the review cap

`run_cost.py report`: $191.18 in transcripts up to Phase 12 (phase 7 $106.12, phase 10 $32.95,
phase 6 $14.12), main context peak 303K with 2 compactions. Review took $23.27, 12 percent, OVER the
owner's 10 percent cap. By agent: video-judge $14.23 (velocity cuts and the deck Reel), pixel-critic
$3.42, scorer $2.18, critic-craft $1.14, critic-swipe $0.86. The cap was reached after pixel round 1,
so no flow critic ran and no pixel critic re-reviewed the round 1 to 3 fixes. 161 calls ran on an
unpriced model and read $0.00, so the total understates the run.

## Deviations, phase by phase, with evidence

- Phase 0 wake: checkpoint prune push refused with 403 (queued, repeat 2).
- Phase 3: `run_cost.py phase 3` never marked (phase_marks go 0, 1, 2, 3.5), so phase 3 spend books
  to phase 2 (queued).
- Phase 3.6: news.yml failed at 19:23 UTC December 24th and passed on re-run; the Gas Watch
  collector ran late and passed on re-run (gaswatch item now repeat 18; news.yml queued).
- Phase 3.7: Upload-Post returned 429 (view collection item, repeat 1).
- Phase 4: the lead (ferc-cook-inlet-lng, C24 to C30) carries no AI tie by claim, and no gate asks
  for one (queued).
- Model lock: one general-purpose agent ran on another model early in the run (161 calls), and the
  main session runs on the trigger's own model setting, which the run can't change. The owner is
  to be told in the email (queued).
- Phase 4.6 velocity: three films judged 59, 66 and 71 and released at the review cap. `velocity.py
  owed` with no --now read the next Alaska date after midnight UTC (queued). Captions passed the
  standalone caption_gate and were refused at publish, by "2 p.m." read as a sentence end and by the
  publish-time number-first hook check that the CLI lacks (queued). Squares failed publish on a stale
  sidecar and were rebuilt through `video_kit.py voice --square-out`; the kit has no true-crop square
  mode and draws the square credit at about 44 px, under the 48 px rule (queued). The pin font drew a
  straight apostrophe as curly mid-line (queued). film_review.json has no sha binding, so round 2 was
  copied over round 1 by hand (queued). The take budget sits in two ledgers and voice_takes.py
  wasted 6 takes (voice_takes item, repeat 2).
- Phase 6 deck Reel: `director_room.py submit voice` has no lead-in or pause options; a hook refused
  prompts/run/phase_6.md to producers (agent_guard item, repeat 1); `video_kit.py music --lane deck`
  logged a stray cattails play and left music.title stale (queued). The cut ran 35.47 s against a
  35.0 s cap, cattails has no ending and 3 of 11 cuts land on the beat, judged about 69 (queued).
- Phase 7 to 10: the copy record lacked a per-slide `slides` block until Phase 6 repair; the
  aggregate detector read "3.7 miles" and "7.7 miles" as two "7 miles" and was fixed in-run
  (adf2c9cfd, tests/aggregate_decimal_verify.py). Deck scored 7.92, 8.08, 8.08 and shipped at the
  3-round threshold of 8.0; 08's tonal spike was never fixed.

## Upgrades

The weekly pass made four changes (ledger/upgrades.json, run_date 2026-12-24), artwork first:

1. qa.py: the coplanar z-fight finding is a FAIL, not a WARN (it shipped on three frames of No.142 and
   the scorer charged the z-fights to art). tests/akthree_coplanar_verify.py ALL HOLD.
2. AKT.contactShadow in akthree.js, a soft ground cast rendered from below, for the scorer's floats
   theme (No.142 06 and 08, No.143 04). tests/akthree_contact_shadow_verify.py ALL HOLD; this run's
   GPU frames re-render pixel-identical.
3. run_cost and director_room hold a 3-point reserve inside the 10 percent review cap for the deck's
   flow critic until flow_review.json exists (queue repeat 2, three runs). The cap never moves.
4. director_room accepts `submit plan` in round animatic (queue repeat 2).

Escalated: checkpoint prune by API (owner's call on remote deletes), voice_takes reuse (a redesign).
Deferred: legibility and story arc (art filled the slots).

Committed as upgrade(2026-12-24) 389491ef5 on the run branch, SHA written back to ledger/upgrades.json
in a follow-up commit. The showrunner re-ran every verify command before the commit: both akthree
reconstructions ALL HOLD, run_cost and director_room self-tests pass, tests/test_owner_rules.py 37
passed, runbook_split current, model_guard clean. render.py and qa.py re-run on this run's slides and
on examples/demo-deck: 0 fails on each. The diff read found no model setting, gate threshold or cap
value moved (REVIEW_CAP stays 0.10; the reserve only tightens other rounds) and no cron-owned file
touched.

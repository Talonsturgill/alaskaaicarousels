# Automation retro, 2026-12-03 (No.131)

Weekly machine pass: NOT DUE (`machine_due.py --date 2026-12-03` exit 1, last pass 2026-11-27, six days ago, due at seven). No upgrades this run. Items are queued for the pass, which falls on the next run.

## Trend check (window 10)
The top repeat offender is Artwork craft and genuine detail: weakest in 7 of 10 runs, mean 7.21, last worked 2026-11-11, marked STALE. It is queued for tomorrow's weekly pass rather than worked today, because the pass is where cross-run themes are worked and it is one day away. This run is fresh evidence for it: art scored 7.0 at round 3 and 7.5 after the craft cycle, held down by flat largest objects (07 reel, 08 tape, 09 card) and a uniform hatch on 03. The most common shipped defect class is "busy art under text" (7 runs), queued with a request to measure it across the seven decks.

## Deviations, phase by phase
- Wake: run_state recorded effort `medium` while settings carry `high`. Repeat count raised on the queued item.
- Gas watch / cron: the upstream CINGSA `0]` injection cell made the collector exit 5 again; storage was verified and recorded. GitHub's scheduler missed the gaswatch-eia and news slots; both were dispatched by hand and succeeded (runs 47279009035, 47279012175), Pages 47279417413 succeeded. Documented in `gaswatch_incident.json` and `cron_incidents.json`. WARN, not PASS.
- Art build and pixel review: two pixel rounds (round 1 all nine revise at 5.2 to 7.0, round 2 one ship), then a flow-critic round (7.2 revise: weakest junction 06 to 07, five dense frames 03 to 07, 08 tape seams, tonal plateau), then the craft cycle. Four rounds of five.
- QA: two contact FAILs were stale declarations after a frame swap and a tape rework; both cleared by pasting contact_probe proposals. Queued as an automatic proposal under the FAIL.
- 08: the macro tape needed hand-written seam maths to meet the shared spine. Queued as an AKTAPE helper.
- Scoring: 8.46 at round 3 (threshold 8.0), art 7.0, so one craft cycle ran on 03, 07, 08 and 09; re-scored 8.54, art 7.5. The craft floor is closed by the cycle.
- Ship: main's crons rebuilt docs/ after midnight UTC, so the site was built and checked at 2026-12-04 per the rule that never builds earlier than main. site_fresh is exact. The agency cover record changed a page after the first build, so the site was rebuilt and re-checked.

## Queued to knowledge/MACHINE_QUEUE.md
Three new items: the AKTAPE macro-seam helper, a measured look at busy art under text, and qa printing the contact_probe proposal under a contact FAIL. One repeat count raised: effort medium.

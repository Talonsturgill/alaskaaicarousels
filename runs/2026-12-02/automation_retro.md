# Automation retro, 2026-12-02 (No.130)

Weekly machine pass: NOT DUE (`machine_due.py` exit 1, last pass 2026-11-27, five days ago). No upgrades this run. Items are queued for the pass.

## Trend check (window 10)
The top repeat offender is Story arc and swipe momentum. Its mean is 7.4, it is the weakest in 1 of 10 runs and it is marked STALE. It is queued for the weekly pass, not worked today, because the pass is the scheduled place for cross-run themes. This deck showed the same pattern: the tally sat on three opening frames and the flow critic predicted the bail at 03. Tackling it needs the weekly pass to read the flow critics' junction notes across the week. The most common shipped defect class is "busy art under text" (6 runs). It is a WARN on 08 here.

## Deviations, phase by phase
- Wake: run_state recorded effort `medium` while settings carry `high`. Queued.
- Gas watch / cron: the upstream CINGSA cell `0]` exits 5, and GitHub's scheduler missed the docket-watch and news slots. Both were dispatched and are documented in `gaswatch_incident.json` and `cron_incidents.json`. WARN, not PASS.
- Phase 3.6: a curl to rca.alaska.gov was refused by the environment's classifier. The claim it would have supported was dropped.
- Art build and pixel review: five rounds, the cap. The causes were:
  - 02 depth of field: hand-rolled, four rounds. Queued as an akthree helper.
  - 05 quantised tone segments printing patches, on the rings and then on the akengrave lathe. Queued.
  - 08 a zoomed map on the coarse state DEM, with two tile seams. The queue item's repeat count was raised.
  - Deck-wide fixture contrast. The queue item's repeat count was raised.
  - The grain tile lattice. Queued.
- Scoring: 8.305 against the round-5 threshold of 7.7. Art 7.0, and the craft floor stands down at the cap. After scoring, two accuracy corrections went in: "5:53 PM Eastern" on 06 and "224(d)" casing on 04. Both were re-rendered, re-gated and copy-synced.
- Ship: main's crons had rebuilt docs/ after midnight UTC, so the site was built at 2026-12-03 (the builder pins Anchorage's 2026-12-02). site_fresh is exact.

## Queued to knowledge/MACHINE_QUEUE.md
Four new items: akengrave quantised tone, an akthree depth-of-field helper, the grain lattice, and effort medium. Two repeat counts raised: site fixture contrast and the dossier DEM coverage check.

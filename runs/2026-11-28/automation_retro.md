# Automation retro, run 2026-11-28 (No.127)

## Weekly pass
Not due. `machine_due.py` exits 1: the last pass was 2026-11-27, and 84 items are queued with no repeat offender at 2. This run made no upgrades. It queued one new item and raised the repeat count on two open ones.

## Top repeat offender (trend_check --window 10)
Artwork craft and genuine detail was the weakest criterion on 8 of 10 runs (mean 7.08, 7.0 this run). Queued for the next weekly pass, due December 4th, and deferred here because a daily run may only fix what broke in it. This run's evidence for that pass:
- The largest regions of two frames (06's near sea, 08's unsounded side) were repaired with post passes, not modelling, and the scorer held art at 7 through the craft cycle.
- Both regions carry no data to model: Terrarium reads 0 to minus 4 m across the Bering shelf north of False Pass, and the unsounded side is meant to be empty.
- The pass should consider whether the CRAFT PLAN should refuse a frame whose largest region has no data behind it.

## Deviations, phase by phase
- Wake. `$CLAUDE_EFFORT` read medium, not the high the repo settings carry (noted in plan.md). Upload-Post `read users` returned 502 twice, then OK on retry.
- Art build. akglass.js shipped with a box-blur padding bug that drifted smoothed depths toward zero and washed out the water on every map frame. Round 1 found it and it was fixed once in the helper. No gate could see it, because every frame still rendered without errors.
- Pixel review. Three critics in two rounds named DEM-window edges on 01, 02 and 08, and no machine check saw any of them. Queued as a qa item (2026-11-28 in MACHINE_QUEUE).
- Flow and craft. The flow critic predicted art at 6.6; the scorer gave 7 before and after the craft cycle. The 06 albedo pass first aliased into horizontal streaks, because I divided frequency by distance, and then into vertex-noise streaks on the foreshortened mesh. Both were reverted the same round and logged as an instinct.
- Ship.
  - ship_images escalated 01, 02 and 05 to 5 to 6 MB each (deck 22.2 MB, 3.0x), and shrink_pdfs left the 13 MB PDF unchanged. The run dir is 36 MB. Raised the repeat on the 2026-11-06 ship_images item.
  - Main had moved (gas watch collections and a page rebuild). The merge conflicted on two generated files, docs/ask-corpus.json and docs/ask-pack.json; I resolved them by taking main's and rebuilding, and site_fresh then passed.
  - docket_alerts sent one Buttondown email (Petersburg data center pause, vote in two days), deduped in ledger/alerts.json.
  - prune_runs removed review apparatus from runs/2026-10-29.
- Geodata. Two more DEMs were hand-fetched (ak-npacific-dem, ak-unimak-dem). Raised the repeat on the 2026-11-25 geodata item.

## Upgrades
No upgrades. The weekly pass is due December 4th.

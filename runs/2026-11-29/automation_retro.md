# Automation retro, 2026-11-29 (No.128)

## Trend check, top repeat offender
`trend_check --window 10`: Artwork craft and genuine detail was the weakest criterion in 8 of the last 10 runs (mean 7.03; this run 6.5), last worked 2026-11-11. Decision: QUEUED FOR THE WEEKLY PASS, not worked today. `machine_due.py` exits 1 (the last pass was 2026-11-27, two days ago, so the next is due in seven). The craft cycle produced fresh evidence for that pass: one parameter change on each of five frames left art at 6.5, and the re-score named the same frames for the same causes. To tackle it the pass needs material or composition helpers for the "default 3D" look, such as varied card stock, a real lee face and a line contact for upright objects. More gate prose won't do it.

## Deviations, phase by phase
- **Wake**: effort env reads `medium` although settings carry `effortLevel: high`. Recorded in run_state and disclosed in the email.
- **Research**: a very thin Thanksgiving week. Six scouts ran and only Scout F found a lead (STAT, November 24th). The story is framed as an UPDATE of No.110.
- **Docket / Gas Watch (3.5, 3.6)**: docket-watch failed on BASIS HTTP 526 (upstream, Cloudflare origin TLS). A re-dispatch still returned 526, so it is recorded in `cron_incidents.json` and cron_health is WARN. Gas Watch went WARN late_post, then a dispatch, then deploy_pending, then PASS.
- **Art build / pixel review**: `render.py --only-exact` misuse (the flag is `--only N`). Slide 01's AKPOST.grade covered a quarter of the frame because the transform wasn't reset; fixed with `setTransform(2,0,0,2,0,0)`. Slide 05's vessel coordinates were mangled by a regex transform and fixed by hand. Slide 09's contactAO decals printed as stains (queued). Slide 03's DEM clipped into the sea and the Yukon, fixed with a land mask from the state polygon.
- **Aggregate / dossier**: "ALL SIX" needed subset declaration route B in aggregates.json. "6 OF 6" had no claim, so the copy changed.
- **Scoring**: cycle 1 hit a hard fail. Slide 05's body contrast measured 4.0 because a warm wall radial gradient peaked behind the body, so the raw 8.28 was capped at 6.9. qa.py's contrast estimate did not catch it, because it samples the body box against a wider background than the gradient's peak. Fixed in round 4 (4.91:1, measured on the canvas layer). Not queued as a qa defect yet: one occurrence, and the instinct is logged.
- **Ship**: the first ledger append re-serialised four ledgers with indent 1 (an 11,000-line diff). It was reverted and re-appended with indent 2 and `ensure_ascii=False`, matching the files byte for byte.
- **GitHub**: the built-in GitHub MCP is retired for this org, so the PR was opened through `gh api` REST.

## Queued today (knowledge/MACHINE_QUEUE.md)
- akthree contactAO under upright thin objects prints a decal.
- qa exempts data-decorative footers drawn over hero art.

87 items are queued in total. The machine pass is weekly; the next one is due 2026-12-04.

## Upgrades
No upgrades today (the weekly pass isn't due).

# Automation retro, 2026-12-01 (No.129)

## Standing weakness (trend_check --window 10)
Artwork craft was the weakest criterion in 8 of the last 10 runs. This run worked on it in-plan rather than at repair: a CRAFT PLAN with eight different mark-making systems (PBR, height-field relief, white-line intaglio, lathe ring engraving, cabinet crosshatch, graphite frottage, mezzotint, PBR), the masterful depth frame built first, contacts measured with contact_probe on every grounded object, and one flow-critic craft work order applied to the weakest frame (08). The machine-side work on the offender is queued for the weekly pass (due 2026-12-04); no machine change ships today.

## Deviations, phase by phase (with evidence)
- Wake. CLAUDE_EFFORT read `medium` although .claude/settings.json carries `effortLevel: high`. Recorded in plan.md and the draft.
- Wake. The UTC date 2026-12-02 was CLEAR; run_guard's NOTE pointed to the Anchorage date 2026-12-01, which was also CLEAR. The run date is 2026-12-01.
- Research. Beat D could not reach data.alaska.gov; the showrunner verified the DEED Checkbook row through stateofalaska.data.socrata.com and saved the API row as evidence. Queued.
- Research. Five of six beats were thin in the Thanksgiving window; the deck's story came from our own agency sweep, which is what that sweep exists for.
- Phase 3.55. The showrunner first misread bill_summaries.json's shape (entries live under `bills`) and drafted fifteen summaries; it caught the error before commit, reverted, and wrote the ten that were actually missing.
- Phase 3.6. cron_health FAIL on three rows: gaswatch.yml exits 5 on CINGSA's malformed '0]' capacity cell (upstream, recurring, queued for an owner decision), docket-watch.yml's 14:20 UTC schedule never fired (GitHub; a manual production dispatch succeeded), and bill-tracker.yml had no production run yet (a manual dispatch succeeded and the row cleared). gaswatch_health also diagnosed a late post; a dispatched collection recorded it and Pages redeployed. Incidents filed for what remains.
- Phase 7. bespoke_check failed 01/09 at 99 percent similarity because 09 was cloned from 01; 09 was rebuilt with its own construction (lathe blank, instanced beads, spot-lit floor).
- Phase 7. akengrave surface() with letter relief in `form` traced the letters into knotted loops; the lettering was struck separately. The azimuth convention differs between surface() and lathe(). Queued.
- Phase 8. contact_probe proposed the die's own lit face as ground on 08. Queued.
- Phase 8. Round 1 letter reserves on 03 printed as dark slabs (the known "blurred box" default); replaced by AKPOST.reserve for the footer only.

## Fact-checker fetch counts
7 WebFetch calls over 5 distinct URLs; one justified repeat (aireadyskills.com returned an empty body twice, claim killed). Four primary documents were read from local evidence files the showrunner extracted (Socrata API row, three PDFs).

## Machine changes
No upgrades. The weekly pass is not due (last 2026-11-27). Four items queued in knowledge/MACHINE_QUEUE.md; one existing item's repeat raised (qa metal warning on an instanced mesh).

# Automation retro, 2026-12-04 (No.132)

## What broke in this run and was fixed in it
- Slide 05 painted a 27 px black strip for two critic rounds: the plan view ran west of the Cook Inlet DEM (-152.85 vs -152.8) and NaN heights fell through to black. Fixed by moving the view onto the DEM. Queued: a qa or AKDAY.plan warning when a view leaves the DEM bounds.
- Slide 06's 900-light self-assertion failed after lattice snapping pushed four marks off the canvas. Fixed in slide code (in-frame guard); the assertion did its job.
- Fixture site line on the one light frame was weak; AKDAY light ink darkened to #1C2C3C.

## What slowed the run
- The run woke on the Alaska date and finished past UTC midnight, so the series slots and some posting windows for 2026-12-04 have passed; the helper decides that.
- Two pixel rounds with every slide on revise, and art still closed at 6.8. Scanline reflections (01, 09) and flat largest objects (01 bluff, 06 range) were the repeat themes.

## Queued for the weekly pass
- AKDAY.plan / qa: warn when a projection window leaves the DEM's bounds (bitten once, No.132 05).
- Tonal arc for open-air geography decks: eight of nine frames inside 11 L* at first render; plan step values in the CRAFT PLAN.

# Brief: flow-critic, run 2026-12-25, phase 8 step 4 (round 1 of max 2)

Repo /home/user/alaskaaicarousels. Your contract is .claude/agents/flow-critic.md; follow it exactly.

Read (paths, not pasted):
- out/2026-12-25/final/contact_sheet.png (assembled 09:03Z after pixel round 2 fixes)
- out/2026-12-25/render/crops/slide-01-thumb.png ... slide-07-thumb.png (432 px)
- out/2026-12-25/render/slide-01.png ... slide-07.png (full renders)
- out/2026-12-25/storyboard.md lines 1-63 (header, CRAFT PLAN, Tonal arc line) and its BUILD RECONCILIATION table
- the `reuse` block of out/2026-12-25/render/machine_qa.json (REUSE census, a record, never a gate)
- TONAL CENSUS: run `python3 scripts/tonal_arc_check.py --run-dir out/2026-12-25` (last result PASS: peak 03 at 76.6 L*, darkest 07 at 11.9, span 64.7)

Revision rounds used so far: 2 of THE FIVE ROUND CAP (pixel round 1 and round 2 fixes; the pre-critic craft pass was not a review round). Pixel review is closed at the review cost cap, so you are the deck's next and likely last outside reader. Every slide changed in the last round: shared FY.farBand (assets/js/akfieldyear.js) is now a hazy tree silhouette with no lower edge; slide 06 lost its moose trail (snow domes only).

Return `craft` with `weakest_frames` and `cross_frame` as the work order (fix the cause once, never one shared parameter retuned). Write your JSON verbatim to out/2026-12-25/flow_review.json.

# Phase 8 step 4, flow-critic 1, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Follow your agent file's procedure.
Phase 8 step 4 runs this AFTER the pixel round (steps 2 and 3) and a re-assemble. If the pixel round
changed slides, the main session re-runs assemble.py first and the paths below then hold the new frames.

## Inputs (read the paths)
- Contact sheet: /home/user/alaskaaicarousels/out/2026-12-29/final/contact_sheet.png
- Feed thumbs: /home/user/alaskaaicarousels/out/2026-12-29/final/thumbs/
- Full renders: /home/user/alaskaaicarousels/out/2026-12-29/render/slide-01.png to slide-09.png (native crops in /home/user/alaskaaicarousels/out/2026-12-29/render/crops/)
- Storyboard header and the CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN`; build changes in `## BUILD RECONCILIATION`.
- Tonal census (scripts/tonal_arc_check.py, verdict WARN plateau): /home/user/alaskaaicarousels/out/2026-12-29/briefs/inputs/p8/tonal_arc.txt
- Reuse census (the `reuse` block of render/machine_qa.json): /home/user/alaskaaicarousels/out/2026-12-29/briefs/inputs/p8/reuse.json
- Showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md
- Pixel-round verdicts, once written: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/

## Revision rounds used so far
1 of the five-round cap (the showrunner art pass, applied before this review). The pixel round in
step 2 and 3 adds to it; the main session tells you the count if it moved. Below the cap, an art
shortfall asks for a revise.

## What you return
The flow verdict JSON your agent file defines, including `craft` with `weakest_frames` and
`cross_frame`. Write it to /home/user/alaskaaicarousels/out/2026-12-29/flow_review.json and return the same JSON as your final message.
No em or en dashes and no emojis in any copy fix you propose.

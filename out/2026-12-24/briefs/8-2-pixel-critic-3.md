# Phase 8 step 2, pixel-critic 3, run 2026-12-24 (No.143), round 1

Agent type: pixel-critic. Slides assigned: 05, 06. Return a JSON ARRAY with one object per assigned slide; a slide with no object counts as unreviewed.

Read, for each slide:

- Slide 05: full render /home/user/alaskaaicarousels/out/2026-12-24/render/slide-05.png ; feed thumb /home/user/alaskaaicarousels/out/2026-12-24/render/crops/slide-05-thumb.png ; slide source /home/user/alaskaaicarousels/out/2026-12-24/slides/slide-05.html
  - dossier: /home/user/alaskaaicarousels/out/2026-12-24/storyboard.md, section `## SLIDE 05` (starts near line 188), all 14 fields
  - craft lines and native crops (read every tile for cause d): /home/user/alaskaaicarousels/out/2026-12-24/briefs/critic_lines/slide-05.txt
- Slide 06: full render /home/user/alaskaaicarousels/out/2026-12-24/render/slide-06.png ; feed thumb /home/user/alaskaaicarousels/out/2026-12-24/render/crops/slide-06-thumb.png ; slide source /home/user/alaskaaicarousels/out/2026-12-24/slides/slide-06.html
  - dossier: /home/user/alaskaaicarousels/out/2026-12-24/storyboard.md, section `## SLIDE 06` (starts near line 219), all 14 fields
  - craft lines and native crops (read every tile for cause d): /home/user/alaskaaicarousels/out/2026-12-24/briefs/critic_lines/slide-06.txt

Also read:
- /home/user/alaskaaicarousels/out/2026-12-24/storyboard.md, sections `## Deck header`, `## CRAFT PLAN` and `## BUILD RECONCILIATION` (the build's changes to dossier numbers; judge against the reconciled numbers, not the superseded ones)
- /home/user/alaskaaicarousels/out/2026-12-24/render/machine_qa.json for the slide's machine warnings (qa.py exits 0, 0 fails)
- Doctrine: /home/user/alaskaaicarousels/CLAUDE.md `House rules that never bend` (dates, no dashes, straight quotes, banned words, can't)

Quote-mark census: scripts/copy_sync_check.py could not run this round (copy.json carries no per-slide `slides` object), so transcribe quotes and apostrophes yourself from the render; the slide sources use straight marks only.

Round budget: this is pixel round 1 of the five-round cap. Report genuine defects with the fix, ranked; do not pad the list.
Write your JSON array to /home/user/alaskaaicarousels/out/2026-12-24/pixel_review/round1-critic-3.json and return the same array.

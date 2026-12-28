# Phase 8 step 2, pixel-critic 3 of 5, round 1 (run 2026-12-27, carousel No.146)

You are the `pixel-critic` agent. Review slide(s) 05, 06 and nothing else.
Write your JSON with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-27/pixel/critic-3.json` and reply with one short line naming the file and its headline verdicts.
Two slides: write a JSON ARRAY, one complete object per slide, in the order 05, 06. A slide you could not judge is still an entry with verdict revise.
Do not edit any slide, render or other file. Never spawn agents.

## Read these (paths, read each yourself)
- Deck header, claims index and CRAFT PLAN: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 1 to 86
- BUILD RECONCILIATION (what the build changed from the dossiers; judge the render against these numbers, not the superseded ones): `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` from line 402 to the end
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` (sections 2 Typography, 3 Color, 4 Depth, 5 Genuine detail, 8 The feed test)
- Shipped copy record: `/home/user/alaskaaicarousels/out/2026-12-27/copy.json` (`slides[]`, by `n`)
- Machine QA record: `/home/user/alaskaaicarousels/out/2026-12-27/render/machine_qa.json`

## Slide 05

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-05.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 229 to 264
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-05.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S5  U+0022 x2 in instrument serif; U+0027 x3 in jetbrains mono`
- Notes for this slide: Pre-critic fix this round: the King Salmon label moved to offset [-205, -34] with a deeper halo (was worst-point contrast 4.1 and past the safe margin; qa no longer warns). Machine QA keeps the akthree 'milk shell' warn (pale sheet body at opacity 0.10, by design per the storyboard recipe): judge whether it washes the land. The tonal census says 05, the declared brightest frame, measures 4th of 9 (L* 24.0) and 07 measures brightest (L* 43.8).

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR render in low oblique perspective (akthree)
  largest object, and how the plan models it: Bristol Bay's fog and coast under the lifted sheet, layered exp2 fog with lit tops, the sheet's specular lip and its cast on the fog, thin-lens depth of field
  lower third (field 4a): The bottom band carries the nearest exp2 fog bank over Bristol Bay, defocused by the thin lens (circle of confusion rising to 16 px at the bottom edge), its top lit #4F7184 by the northwest key and its body falling to #2C4C5E, with dark water #0B2033 showing through its breaks and the sheet's soft cast shadow lying across it, so the lowest third is a modelled, lit foreground plane that runs off the left, right and bottom edges as repoussoir.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-05-thumb.png
```

## Slide 06

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-06.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 265 to 295
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-06.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S6  U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- Notes for this slide: No machine QA warns beyond the counter's safe-zone note (shared by every frame, by design).

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: Tanaka illuminated contours (#144)
  largest object, and how the plan models it: the Arctic coastal plain and the North Slope, lit contour strokes facing the key and dark strokes in lee, ice-grey fog graded over the Chukchi
  lower third (field 4a): BREATHER: the deck needs one rest after the clause frames and before the money turns the story practical, so this frame drops to its darkest key with the fewest words. The bottom band still carries modelled tone: the North Slope's Tanaka contours rising toward the foothills, pale lit strokes on slopes that face the northwest key and near-black strokes in lee, over a snow film graded from the coast, with ice-grey fog lying along the coast, running off the left, right and bottom edges. `data-breather` set on the body.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-06-thumb.png
```


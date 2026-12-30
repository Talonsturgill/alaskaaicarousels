# Phase 8 step 2, pixel-critic 2: slides 03 and 04, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Review ONLY the slides named here, at full size AND at the 432 px thumb.
Read your agent file's procedure and follow it. Default to revise unless genuinely excellent.

## Shared inputs (read these paths; nothing is pasted)
- Deck header and doctrine: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN` (house rules in /home/user/alaskaaicarousels/CLAUDE.md, art doctrine in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md).
- What the build changed from the plan, and why: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, section `## BUILD RECONCILIATION` (the knockout mask is drawn on an OffscreenCanvas; it only subtracts, disclosed there).
- The showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md. Check each note on your slide is resolved in the pixels.
- Machine QA warns for this render: /home/user/alaskaaicarousels/out/2026-12-29/render/machine_qa.json (warns are context, not verdicts).

## Slide 03
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-03.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 173 to 207, heading `## SLIDE 03`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 03.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S3  U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 03 (from the storyboard; answer frame_causes against these)
  primary mark-making: stippled bathymetry, dot density by depth from the DEM
  largest object, and how the plan models it: the Pacific shelf and slope south of Port Moller, stipple graded from sparse on the shallow shelf to dense ink on the slope, the Peninsula land plate above it in hillshade relief with lee
  lower third (field 4a): The bottom band carries the stippled Pacific shelf and slope south of the Peninsula: dot density read from the DEM's depth, sparse silver on the shallow shelf and dense ink-dark texture down the slope toward the trench, graded across the band to the left, right and bottom edges, with the gold timeline track and its month ticks laid across it on a knockout channel and the Peninsula's hillshaded land plate with lee above it.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-03-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Slide 04
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-04.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 208 to 243, heading `## SLIDE 04 TURN`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 04.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S4  U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: contour waterlines at chain scale, the isolines of every island merging
  largest object, and how the plan models it: the waterline field around the whole Aleutian chain, grooves lit toward the key with alpha falling seaward so the field reads as depth, the islands as small lit relief stones
  lower third (field 4a): The bottom band carries the whole Aleutian chain wrapped in its merged waterline field: a hundred engraved grooves per island at 6 px pitch that meet along the medial lines between islands and nest into one envelope around the chain, lit lips toward the key and alpha falling seaward, so the band reads as stones dropped into still water; the islands are small hillshaded relief plates with lee, and the field runs off the left, right and bottom edges with the Peninsula cut at right.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-04-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Output
- Write one JSON object per slide to: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-03.json, /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-04.json.
- You were given two slides: your final message returns a JSON ARRAY with one object per slide, each carrying its `slide` number. A slide with no object of its own counts as unreviewed.
- No em or en dashes and no emojis in any fix text you propose for reader-facing copy.

# Phase 8 round 1, pixel-critic 4: slides 07, 08

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 1 of the five-round cap (this is the first review after the first render). You review ONLY slides 07, 08.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 07: lines 280 to 310
  - slide 08: lines 311 to 341
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. It records what was actually built: the drone-shadow device is DROPPED on every frame (any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence), and several layouts and coordinates moved. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.

## Slide 07

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-07.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-07.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture: none.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: snow strip with pressed marks and planted stakes
  largest object, and how the plan models it: the wind-packed snow strip, relief lit by the raking sun, stakes casting shadows and dog prints pressed in with shaded hollows
  lower third (field 4a): The bottom band carries wind-packed snow in relief under the raking sun, the four planted stakes throwing long blue shadows down across it, the row of empty post holes each with a lit far rim and a shadowed near wall, and a trail of dog prints pressed into the crust that fades out before reaching the strip, so the band is modelled snow with cast shadows.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 280 to 310); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 08

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-08.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-08.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture: none.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: pressed-hollow tally relief from akiceroad.js
  largest object, and how the plan models it: the tally field, 65 thumb-sized hollows pressed in snow with lit far rims and shadowed near walls, and four filled with ink
  lower third (field 4a): The bottom band carries the lower rows of pressed hollows in snow relief, each a thumb-deep bowl with a lit far rim and a blue shadowed near wall under the raking sun, and below them the four marks pressed deeper and filled with ink-dark meltwater that holds a small specular glint, on wind-packed snow grading rougher toward the edge, so the band is modelled relief.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 311 to 341); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-4.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

# Phase 8 round 1, pixel-critic 2: slides 03, 04

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 1 of the five-round cap (this is the first review after the first render). You review ONLY slides 03, 04.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 03: lines 152 to 182
  - slide 04: lines 183 to 216
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. It records what was actually built: the drone-shadow device is DROPPED on every frame (any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence), and several layouts and coordinates moved. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.

## Slide 03

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-03.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-03.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture:
  - top-loaded composition: the bottom third carries 69% of this slide's own average craft density (top 76% / mid 21% / bottom 28% of cells carrying craft) -- the dead lower zone. Extend the anchor, run the annotation furniture down, or move the mass; do not answer it with a bigger quiet zone
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 03 (from the storyboard; answer frame_causes against these)
  primary mark-making: carved snow plan from akiceroad.js seen straight down
  largest object, and how the plan models it: the snow surface with sastrugi and the scraped road, lit by the raking sun so every ridge casts a blue shadow
  lower third (field 4a): The bottom band carries wind-carved snow from AKICE.grid and AKICE.shade, sastrugi ridges running with the wind and raked by the low sun so each casts a soft blue shadow, growing bolder toward the bottom edge where a pressure crack with a shadowed wall runs off the frame, so the band is lit relief rather than a blank.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-03-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 152 to 182); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 04

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-04.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-04.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S4  U+0027 x1 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture:
  - ragged display line: line 1 of 2 in 'The band is 60 to 120 meters.' ends 'is' -- an article, conjunction or preposition left hanging at the line end. It reads at 73.5px, so the break is the first thing a feed sees. Author the break with <br> before '60' (AK.fitText honours an authored <br> and soft-wraps everything else), or shorten the line
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: orthographic section with graded air and water
  largest object, and how the plan models it: the air column over the ice, graded from horizon haze to zenith blue, with the ice sheet lit on top and translucent green below
  lower third (field 4a): The bottom band carries the ice sheet in section, a lit snow cap over translucent blue-green ice with trapped bubble strings and a brine-dark underside, sea water graded from #1F3A52 to near black beneath it, and the seal resting on the surface casting a long cast shadow, so the lower third is the heaviest, most modelled part of the frame.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-04-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 183 to 216); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-2.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

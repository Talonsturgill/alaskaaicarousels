# Phase 8 round 2, pixel-critic 4: slides 07, 08

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 2 of the five-round cap (the re-review after the showrunner applied the round 1 fixes and re-rendered). You are a FRESH critic: you did not review round 1 and you owe it no loyalty. You review ONLY slides 07, 08.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 07: lines 280 to 310
  - slide 08: lines 311 to 341
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. Each per-slide line there now starts "REVISED AFTER PIXEL ROUND 1." and records what the round 1 fix pass actually built: those lines GOVERN wherever they differ from the original dossier (camera, coordinates, sizes, label positions, dropped or added elements). Your slide's line:
  - slide 07: line 46
  - slide 08: line 47
  The drone-shadow device is DROPPED on every frame: any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.
- Scoring: score honestly on the SAME 0 to 10 scale as round 1 (`score_0_10`). A fix that landed earns credit; a fix that missed, or broke something that was working, costs it. Do not inflate because this is a later round, and do not mark down for an issue the reconciliation line legitimately changed.

## Slide 07

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-07.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-07-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-07.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture: none.
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 4, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-4.json, the object with slide 7) gave verdict `revise`, score 6.0, encoding_reads starting "yes: at 432 px four sparse gold-topped stakes over eight ...". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] x 0-1080, y 620-1050, the snow strip (frame cause b): The largest object is unmodelled: the AKICE.quiet rect [80,700,920,200] and the rect [60,130,940,470] above it multiply sastrugi to near zero across the whole strip, so the stakes and holes sit on flat fill.
  2. [major] y 858 row, the eight holes: The holes are flat ellipse fills (#5D7891 then #3D566E) with a 1.2 px ink stroke painted over the height stamp.
  3. [major] reserve edges at y ~650 (x 560-1080), y ~1025 (x 540-605 and 1040-1080), x ~65 (y 690-900): Hard straight seams where the quiet mask cuts the sastrugi texture off.
  4. [major] sastrugi streaks, r1c2 (x 700-1000, y 0-110), r3c1 (x 200-540, y 960-1250), r3c2 (x 540-800, y 1220-1350): Streak edges show zipper stair-step aliasing, and the streaks read as smeared brush scratches running in one direction rather than packed drifts with lit and lee faces.
  5. [major] lower band, x 540-1080, y 1150-1350 (frame cause c): About 200 px of streak texture and two out-of-focus blue gradient blobs (x 740-900, y 1240-1350; x 0-80, y 1250-1350) with no event.
  6. [polish] paw trail x 90-515, y 1080-1160: The prints are about 10 px, far under the specified 26 px four-toed pads.
  7. [polish] headline and body, y 150-540: The text mass is centred about y 345, in the top third.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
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
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 280 to 310); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 08

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-08.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-08-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-08.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture: none.
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 4, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-4.json, the object with slide 8) gave verdict `revise`, score 5.5, encoding_reads starting "yes: at 432 px five even rows of light rings and, set apart ...". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] tally field x 230-1000, y 585-890 (frame cause b): The hollows carry contradictory light: an ink keyline circle plus an exterior blue crescent offset to the NE, which is a raised-object drop shadow, so the field reads as 65 outlined buttons and not as pressed snow.
  2. [major] four filled marks x 120-310, y 1020-1060 (lower third, cause c): Flat ink discs with a blurred blue disc offset to the upper right: they read as raised pucks casting shadows.
  3. [major] reserve edges at y ~545 (x 640-1010), x ~1010 (y 545-900), rounded corner at y ~920 (x 540-725): The quiet mask cuts the sastrugi texture off with straight and rounded-rect edges, visible as panels in tiles r2c2 and r3c2.
  4. [major] sastrugi streaks, r1c1/r1c2 top band, r3c1 and r3c2 lower band: Zipper stair-step aliasing on the streak edges, and the streaks read as smeared scratch marks, not wind-packed relief.
  5. [major] lower band x 0-860, y 1080-1350 (cause c): About 270 px of streak texture and soft gradient blobs with no event.
  6. [polish] body and field tag 1, y 470-560: The body breaks to a one-word last line 'stock.', and 'A take is a legal count...' sits only about 30 px above '65 BY HARASSMENT, 13 A YEAR', which crowds the tag against the paragraph.
  7. [polish] headline and body, y 150-500: The text mass is centred about y 325, in the top third, against the deck legibility rule of centre y 450 or lower.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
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
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 311 to 341); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break, plus the `r1_followup` array above. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r2-critic-4.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

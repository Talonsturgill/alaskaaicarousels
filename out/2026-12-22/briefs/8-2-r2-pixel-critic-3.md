# Phase 8 round 2, pixel-critic 3: slides 05, 06

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 2 of the five-round cap (the re-review after the showrunner applied the round 1 fixes and re-rendered). You are a FRESH critic: you did not review round 1 and you owe it no loyalty. You review ONLY slides 05, 06.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 05: lines 217 to 252
  - slide 06: lines 253 to 279
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. Each per-slide line there now starts "REVISED AFTER PIXEL ROUND 1." and records what the round 1 fix pass actually built: those lines GOVERN wherever they differ from the original dossier (camera, coordinates, sizes, label positions, dropped or added elements). Your slide's line:
  - slide 05: line 44
  - slide 06: line 45
  The drone-shadow device is DROPPED on every frame: any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.
- Scoring: score honestly on the SAME 0 to 10 scale as round 1 (`score_0_10`). A fix that landed earns credit; a fix that missed, or broke something that was working, costs it. Do not inflate because this is a later round, and do not mark down for an issue the reconciliation line legitimately changed.

## Slide 05

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-05.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-05.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S5  U+0027 x2 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture: none.
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 3, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-3.json, the object with slide 5) gave verdict `revise`, score 6.2, encoding_reads starting "yes.". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] road berm shading, x 345-380 y 550-750 and x 805-830 y 1050-1350: The road's blue lee wash flips sides between the upper and lower north-south runs, which breaks the one-sun rule.
  2. [major] road surface, full length: The ruts are evenly spaced parallel pinstripes the whole way down, so the road reads as a ribbon cable, not scraped ice.
  3. [major] snow texture across the frame (r1c2 x 640-1080 y 0-200, r2c1 x 0-200 y 600-825, r2c2): The streaks carry beaded, dotted fringes (aliased shadow-march sampling) and read as horizontal scratch lay, not wind-carved sastrugi.
  4. [major] texture mask edges, r1c2 x 640-850 y 0-75 and r2c2 x 860-890 y 700-810: Hard reserve edges where the relief stops against the smooth masked field.
  5. [major] bottom-right corner x 880-1080 y 1120-1350 and left field x 60-340 y 470-880: Two eventless soft blobs, each over 150 px.
  6. [major] label 'MARKER, WITHIN 15 M' at about x 493-803, y 585-612: The label sits inside the 150 m ring, about 140 px from the stake it names, with no leader.
  7. [major] label '150 M' at about x 592-675, y 265-290: The dotted radius leader runs straight through the '1' and '5' glyphs.
  8. [major] old-route ghost, x 787-835, y 900-1200: The dashed ghost runs on top of the live road for about 300 px and stops mid-channel, so the split between old and new route is muddy.
  9. [polish] counter '05 / 09' at x 905-1000, y 75-100, and ghost dashes at x 880-900: The old-route dash line passes about 8 px from the '0' of the counter, and the counter sits on streak texture.
  10. [polish] honesty tag 'SEAL AND MARKER ENLARGED', end at about x 415, y 175: The final 'D' sits about 10 px from the road's left berm highlight.
  11. [polish] lair at (730, 430): The lair drift is a 25 px dashed ellipse with a smear.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: carved snow plan at true scale with inked survey rings
  largest object, and how the plan models it: the bent ice road, a scraped channel with shadowed berms curving round the lair drift, lit by the raking sun
  lower third (field 4a): The bottom band carries the road's eastern run as a scraped channel in carved snow, its berms lit on the sun side and blue in the lee, with tyre ruts and drift tails streaming downwind from the berm, and smooth wind-packed snow under the text grading to rougher sastrugi at the bottom corners, so the band is lit relief.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-05-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 217 to 252); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 06

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-06.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-06.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture:
  - the ground ends inside the picture: mesh 44 (footprint [1394, 5240]) runs out under 69 of 180 sample rays, the most visible at frame x 0.04, y 0.97 with 1 of its surface still through the fog, so the background shows where ground should be (No.116 08's 'lighter trapezoid' and 'curved mesh boundary', the flow critic's cause d at ship). Size the ground past the frustum, or close the fog (THREE.Fog far, or FogExp2 density) before its edge; if the edge is meant to show, set userData.edgeShown = true on the mesh
  - coplanar faces z-fight: mesh 74 (BoxGeometry #4a5e70) and mesh 76 (BoxGeometry #4a5e70) both have a flat face on the same -y plane over 0.04 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
  - coplanar faces z-fight: mesh 78 (BoxGeometry #aeb9c2) and mesh 81 (BoxGeometry #aeb9c2) both have a flat face on the same -z plane over 0.14 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 3, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-3.json, the object with slide 6) gave verdict `revise`, score 4.0, encoding_reads starting "no.". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] pickup at about x 385-495, y 615-670: The pickup is three flat boxes with two slab doors on two legs, with no cab glass, no bed, no wheels and no shading.
  2. [major] near road, x 0-830, y 900-1350: There is no specular run, no stud or grader texture, no berm shadow and no stake shadow across the road.
  3. [major] right snow apron, x 690-1080, y 900-1350: Clipped pure white, flat and eventless: ungraded highlights.
  4. [major] road texture seam, x 15-400, y 1200: A hard horizontal line where the streak texture tile ends; streaks stop and restart.
  5. [major] ground mesh edge, x 0-15, y 1200-1350: The ground mesh ends inside the frame, as machine QA flagged: a lighter strip at the bottom-left edge.
  6. [major] road and apron hue, whole lower half: The road renders saturated cyan (about #CDEFFF), off the palette's road ice #BCCDD4 and shadow blue #8FA9C4, and the shadows read cyan-white, not blue.
  7. [polish] speed sign at about x 803-1000, y 455-595: The plate is a flat DOM box with a heavy 4 px ink frame, tinted light blue rather than white, with no thickness or shading.
  8. [polish] pickup cast shadow, x 540-600, y 650-680: The shadow kinks up the berm in an angular, broken hook.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: three.js PBR sea ice road, long lens, deep focus
  largest object, and how the plan models it: the road and its line of stakes receding, PBR ice with tyre texture, each stake casting a long shadow across the berm
  lower third (field 4a): The bottom band carries the near road in three.js PBR at full glare, polished ice with a hard specular run toward the sun, tyre studs and grader chatter in the normal map, the right berm's long blue shadow thrown across it, and the nearest stake's shadow crossing the full width, so the band holds the frame's strongest light and form.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-06-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 253 to 279); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break, plus the `r1_followup` array above. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r2-critic-3.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

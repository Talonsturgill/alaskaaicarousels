# Phase 8 round 2, pixel-critic 1: slides 01, 02

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 2 of the five-round cap (the re-review after the showrunner applied the round 1 fixes and re-rendered). You are a FRESH critic: you did not review round 1 and you owe it no loyalty. You review ONLY slides 01, 02.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 01: lines 92 to 119
  - slide 02: lines 120 to 151
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. Each per-slide line there now starts "REVISED AFTER PIXEL ROUND 1." and records what the round 1 fix pass actually built: those lines GOVERN wherever they differ from the original dossier (camera, coordinates, sizes, label positions, dropped or added elements). Your slide's line:
  - slide 01: line 40
  - slide 02: line 41
  The drone-shadow device is DROPPED on every frame: any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.
- Scoring: score honestly on the SAME 0 to 10 scale as round 1 (`score_0_10`). A fix that landed earns credit; a fix that missed, or broke something that was working, costs it. Do not inflate because this is a later round, and do not mark down for an issue the reconciliation line legitimately changed.

## Slide 01

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-01.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-01.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S1  U+0027 x1 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture:
  - the ground ends inside the picture: mesh 44 (footprint [1394, 5240]) runs out under 13 of 180 sample rays, the most visible at frame x 0.96, y 0.7 with 1 of its surface still through the fog, so the background shows where ground should be (No.116 08's 'lighter trapezoid' and 'curved mesh boundary', the flow critic's cause d at ship). Size the ground past the frustum, or close the fog (THREE.Fog far, or FogExp2 density) before its edge; if the edge is meant to show, set userData.edgeShown = true on the mesh
  - coplanar faces z-fight: mesh 71 (ExtrudeGeometry #ffffff) and mesh 87 (ExtrudeGeometry #ffffff) both have a flat face on the same -z plane over 0.05 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
  - coplanar faces z-fight: mesh 158 (TubeGeometry #101214) and mesh 159 (TubeGeometry #101214) both have a flat face on the same -y plane over 0.95 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
  - top-loaded composition: the bottom third carries 62% of this slide's own average craft density (top 16% / mid 53% / bottom 18% of cells carrying craft) -- the dead lower zone. Extend the anchor, run the annotation furniture down, or move the mass; do not answer it with a bigger quiet zone
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 1, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-1.json, the object with slide 1) gave verdict `revise`, score 5.5, encoding_reads starting "yes, with a caveat.". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] whole scene; stake x 940-1000, y 910-1290; seal x 160-200, y 450-465: No object casts a shadow.
  2. [major] snow field x 0-560, y 600-1350 (r2c1, r3c1): The sastrugi render as concentric contour rings (moire).
  3. [major] berm crest x 600-900, y 600-1350; road surface x 700-1080, y 402-1350: The berm crest clips to pure white with no form, and the road shows no specular streak and no tyre texture.
  4. [major] x 960-1080, y 900-1180 (r3c2), qa.py ground-runs-out at frame x 0.96, y 0.7: A smooth, lighter, textureless wedge right of the road's diagonal edge, consistent with the ground mesh ending inside the frustum.
  5. [major] berm crest edge x 760-840, y 500-900 (r2c2): The crest silhouette is a sawtooth fringe: stair-step aliasing on the berm edge.
  6. [polish] sky x 0-1080, y 0-400: The sky is 30 percent of the frame and empty apart from the drone, with faint horizontal streak striation in r1c1.
  7. [polish] stake top x 940-1000, y 910-960: The gold top is an axis-aligned fillRect over the screenBox of a yawed stake.
  8. [polish] drone x 820-1000, y 115-160: The motor bands and antenna tip render orange, which is outside the palette and competes with the single gold law.
  9. [polish] seal x 160-200, y 450-465: The seal is about 40 px and has no breathing hole (dossier 11).
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: three.js PBR sea ice road at eye level with thin-lens focus
  largest object, and how the plan models it: the ice road running to the horizon, scraped PBR ice between snow berms lit by a raking low sun with long cast shadows and aerial haze
  lower third (field 4a): The bottom band carries the near road and its left snow berm in three.js PBR, the scraped ice catching the low sun with a long specular streak and tyre texture, the berm's shadowed lee face in blue, and the blurred foreground stake with its gold top crossing the band on the right, so the lower third holds the closest, heaviest modelled forms in the frame.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 92 to 119); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 02

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-02.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-02.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S2  U+0027 x2 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture: none.
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 1, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-1.json, the object with slide 2) gave verdict `revise`, score 6.2, encoding_reads starting "yes.". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] PRUDHOE BAY label x 214-414, y 885-910 and the coastline at x 405-420, y 870-910: The coastline runs into the 'Y' of 'PRUDHOE BAY', so a drawn edge meets a label glyph.
  2. [major] coastline, all of it, y 790-980: The coast is stair-stepped at DEM cell resolution, a pixel staircase in 1.5 px ink.
  3. [major] left frame edge x 0-2, y 900-1350: The zero contour runs down the canvas border as a thin dark line.
  4. [major] land relief x 0-1080, y 950-1350: The hillshade is binary: hard flat #8FA9C4 cast-shadow stencils on white with aliased edges, and almost no midtone.
  5. [polish] PRUDHOE BAY and DEADHORSE labels: These two labels are set in ink #15212D, bolder than BEAUFORT SEA in #4A5E70.
  6. [polish] site-list stake glyphs x 88-98, y 668-780: The gold tops are about 8 px and the ink keyline makes them read as tiny battery icons at thumb.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: hillshaded DEM relief map of the Prudhoe coast
  largest object, and how the plan models it: the coastal plain and foothills, relief shaded by the deck sun and graded to snow where the sea ice begins
  lower third (field 4a): The bottom band carries the coastal plain and the first foothills of the DEM as hillshaded relief under the deck sun, thaw lakes and river braids reading as shaded low relief, graded from lit snow at the coast to deeper shadow blue at the bottom edge, so the lower third is the frame's modelled mass under a quiet sea.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 120 to 151); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break, plus the `r1_followup` array above. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r2-critic-1.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

# Phase 8 round 1, pixel-critic 1: slides 01, 02

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 1 of the five-round cap (this is the first review after the first render). You review ONLY slides 01, 02.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 01: lines 92 to 119
  - slide 02: lines 120 to 151
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. It records what was actually built: the drone-shadow device is DROPPED on every frame (any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence), and several layouts and coordinates moved. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.

## Slide 01

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-01.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-01-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-01.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S1  U+0027 x1 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture:
  - the ground ends inside the picture: mesh 44 (footprint [1394, 5214]) runs out under 12 of 180 sample rays, the most visible at frame x 0.96, y 0.7 with 1 of its surface still through the fog, so the background shows where ground should be (No.116 08's 'lighter trapezoid' and 'curved mesh boundary', the flow critic's cause d at ship). Size the ground past the frustum, or close the fog (THREE.Fog fa
  - coplanar faces z-fight: mesh 63 (ExtrudeGeometry #ffffff) and mesh 79 (ExtrudeGeometry #ffffff) both have a flat face on the same -z plane over 0.05 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or 
  - coplanar faces z-fight: mesh 150 (TubeGeometry #101214) and mesh 151 (TubeGeometry #101214) both have a flat face on the same -y plane over 0.95 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give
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
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 92 to 119); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Slide 02

- Full-size render (1080 x 1350 design px, 2x backing): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-02.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-02-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-02.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): S2  U+0027 x2 in space grotesk (drawn slanted). Space Grotesk draws the neutral mark slanted, so it LOOKS curly and is not; do not report it as a curly quote.
- Machine QA (qa.py) warnings on this slide, for your judgement of whether they read in the picture: none.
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
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 120 to 151); where the reconciliation restates it (slide 03) or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break. With two slides, return a JSON ARRAY with ONE OBJECT PER SLIDE, each carrying its own `slide` number; neither slide may be left out.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-1.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

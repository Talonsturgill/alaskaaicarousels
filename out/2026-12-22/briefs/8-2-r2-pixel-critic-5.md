# Phase 8 round 2, pixel-critic 5: slide 09

Run 2026-12-22 (No.142), Alaska.Ai LinkedIn carousel. Lead story: NMFS final rule FR Doc. 2026-26056 (December 22nd), Hilcorp's Beaufort Sea ice roads, ringed seal surveys that may now use drones. Revision round: 2 of the five-round cap (the re-review after the showrunner applied the round 1 fixes and re-rendered). You are a FRESH critic: you did not review round 1 and you owe it no loyalty. You review ONLY slide 09.

## Read first

- Storyboard: /home/user/alaskaaicarousels/out/2026-12-22/storyboard.md. Read lines 1 to 50 (deck header and the BUILD RECONCILIATION section), lines 75 to 91 (CRAFT PLAN), and your slide's dossier:
  - slide 09: lines 342 to 371
- THE BUILD RECONCILIATION SECTION (lines 36 to 50) OVERRIDES THE DOSSIERS wherever they disagree. Each per-slide line there now starts "REVISED AFTER PIXEL ROUND 1." and records what the round 1 fix pass actually built: those lines GOVERN wherever they differ from the original dossier (camera, coordinates, sizes, label positions, dropped or added elements). Your slide's line:
  - slide 09: line 48
  The drone-shadow device is DROPPED on every frame: any dossier line, depth plan, continuity row or wordless claim that mentions a drone shadow is void, never a defect for its absence. Judge the render against the reconciled numbers, never the superseded ones.
- Facts: every claim comes only from /home/user/alaskaaicarousels/out/2026-12-22/claims.json (claim ids C01 to C20). Check each number and statement on your slide against the claim ids listed for it in /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides[n-1].claim_ids`). Do not use outside knowledge to call a fact wrong; flag only what claims.json does not support.
- Authored copy: /home/user/alaskaaicarousels/out/2026-12-22/copy.json (`slides`), final and caption-gated. Transcribe what the render shows and compare it to copy.json.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (section 3, the AI-slop ban list, and section 4, the rendered ladder) and house rules in /home/user/alaskaaicarousels/CLAUDE.md (House rules: ordinal dates month first, year dropped when it is this year, no em or en dashes, straight quotes, no banned words gap/matters/pattern, "can't" never "cannot"). Type floor this run: 28 px at design scale, map labels included; text mass belongs in the middle or lower two thirds; check the thumb read.
- Scoring: score honestly on the SAME 0 to 10 scale as round 1 (`score_0_10`). A fix that landed earns credit; a fix that missed, or broke something that was working, costs it. Do not inflate because this is a later round, and do not mark down for an issue the reconciliation line legitimately changed.

## Slide 09

- Full-size render (1080 x 1350 design px, 2x backing, re-rendered after round 1): /home/user/alaskaaicarousels/out/2026-12-22/render/slide-09.png
- Feed thumb, 432 px wide: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-thumb.png (use this for the thumb test; do not point at final/thumbs)
- Slide source, read only if you need to name the code cause of a fix: /home/user/alaskaaicarousels/out/2026-12-22/slides/slide-09.html
- Quote-mark census (copy_sync_check, codepoints, not glyph shapes): no quote marks on this slide.
- Machine QA (qa.py, current render) warnings on this slide, for your judgement of whether they read in the picture:
  - the ground ends inside the picture: mesh 44 (footprint [1394, 5240]) runs out under 4 of 180 sample rays, the most visible at frame x 0.96, y 0.5 with 1 of its surface still through the fog, so the background shows where ground should be (No.116 08's 'lighter trapezoid' and 'curved mesh boundary', the flow critic's cause d at ship). Size the ground past the frustum, or close the fog (THREE.Fog far, or FogExp2 density) before its edge; if the edge is meant to show, set userData.edgeShown = true on the mesh
  - coplanar faces z-fight: mesh 58 (ExtrudeGeometry #ffffff) and mesh 78 (ExtrudeGeometry #ffffff) both have a flat face on the same -z plane over 0.05 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
  - coplanar faces z-fight: mesh 161 (TubeGeometry #101214) and mesh 162 (TubeGeometry #101214) both have a flat face on the same -y plane over 0.95 of the smaller face, so the depth test dithers the two colours into streaks or speckle that critics read as texture (No.126 08's stripe 'dithers into streaks'). Move one face off the plane by about 0.5 percent of the object (outboard for a decal), or give the decal's material polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1; if the flush faces are meant, set userData.coplanar = true on one mesh
  - ragged display line: line 1 of 2 in 'In force through December 22nd, 2031.' ends 'through' -- an article, conjunction or preposition left hanging at the line end. It reads at 75.5px, so the break is the first thing a feed sees. Author the break with <br> before 'December' (AK.fitText honours an authored <br> and soft-wraps everything else), or shorten the line
- ROUND 1 FIXES TO CONFIRM OR REOPEN. Round 1 (pixel-critic 5, /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r1-critic-5.json, the object with slide 9) gave verdict `revise`, score 5.0, encoding_reads starting "no.". Read that object's full `issues` and `frame_causes` for the exact fix text. For EACH issue below, say in your verdict JSON (add an array `r1_followup`, one entry per issue: `{"r1_issue": k, "status": "fixed" | "partly" | "not fixed" | "void by reconciliation", "evidence": "where you looked and what you saw"}`) whether the current render resolves it. An unresolved major is reopened as an issue of your own. Round 1 issues:
  1. [major] stake, x 1021-1050, y 723-1225 (design px): The hero stake is a 30 px wide untextured tan box jammed 30 px from the right edge.
  2. [major] whole frame, slide-09.html line 44: R.scene.traverse(m => { if (m.isMesh) m.castShadow = false; }) kills every shadow.
  3. [major] drone, about x 870-940, y 655-675: The drone has no contact shadow and sits at drone.position y 0.2, so it reads as hovering over the road, not landed.
  4. [major] snow field x 0-1080, y 525-1350 (crops r2c1, r3c1, r3c2): The snow normal or bump texture renders as concentric wood-grain whorls and moire ripples.
  5. [major] road surface x 700-1080, y 525-1000 (crop r2c2): Regular longitudinal pale stripes run the length of the road.
  6. [major] whole frame tone: This doesn't read as blue hour or as the deck's darkest frame.
  7. [major] headline and ask over snow x 80-780, y 600-900: Ink #0F1924 on snow of about #86A6D4 estimates near 6:1.
  8. [polish] ask line break, x 80-720, y 800-900: The ask wraps as 'Weekly, or every third day.
  9. [polish] counter and site fixture: Both are inline-coloured #22313F, but the deck fixture spec is #4A5E70.
  10. [polish] far right horizon x 1040-1080, y 525-560: qa.py reports the ground mesh ending inside the frustum at x 0.96, y 0.7.
  Also re-answer frame_causes b, c, d and encoding_reads from scratch; round 1 answered b no on this slide.
- CRAFT LINES and native crops (answer `frame_causes` b, c, d from these; Read every tile before answering d):
```
CRAFT LINES, slide 09 (from the storyboard; answer frame_causes against these)
  primary mark-making: three.js PBR sea ice road at blue hour
  largest object, and how the plan models it: the road at dusk, ice holding the last cold sky light with a warm horizon band, the stake near and sharp
  lower third (field 4a): The bottom band carries the near road at blue hour in three.js PBR, the ice holding a cold sky reflection with a warm streak from the horizon band, the stake's base planted in a small drift with a soft long cast shadow and rime on its windward face, and the landed drone on the shoulder with its own faint shadow, so the band holds modelled forms in low light.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-22/render/crops/slide-09-thumb.png
```
- Field 11a, the WORDLESS CLAIM, is in the dossier (search '11a.' inside lines 342 to 371); where the reconciliation restates it or voids a part of it (any drone shadow), use the reconciled version. Answer `encoding_reads` yes or no for it.

## Return

Follow your agent instructions for the verdict JSON exactly: transcribe every visible word, check the dossier acceptance checklist (as reconciled) and the global standards, answer `frame_causes` and `encoding_reads`, list concrete fixes and the strengths not to break, plus the `r1_followup` array above. Return one JSON object carrying `slide`: 9.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-22/pixel_review/r2-critic-5.json with the Write tool and reply with one short line naming the file and the verdict per slide. Write nothing else, anywhere else. Do not edit any slide, render or record. Do not spawn agents.

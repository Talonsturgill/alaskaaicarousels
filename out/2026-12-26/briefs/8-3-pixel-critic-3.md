# Pixel critic 3, run 2026-12-26 (carousel No.145, "The Annunciator Ledger"), ROUND 2

Assigned slides: 04, 06. Return ONE JSON object per assigned slide, in an array, each with its own "slide" number. A slide with no object is unreviewed, so cover every one.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-26/reviews/pixel-r2-critic-3.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it). Same JSON schema as round 1.
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 1-69. The BUILD RECONCILIATION section at the end of the same file (grep '## BUILD RECONCILIATION'), including its "pixel round 1 fix" lines: judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read: /home/user/alaskaaicarousels/out/2026-12-26/claims.json. Copy record (the strings on the slides): /home/user/alaskaaicarousels/out/2026-12-26/copy.json.
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-26/render/machine_qa.json (WARN, 0 fails, 28 warns; read the warns for your slides, including the reuse census).

Context: an Interior (BSEE) proposed rule would put offshore operational technology under a cybersecurity risk assessment; its own text says 27% of active drilling rigs had a SEMS audit in three years and 50% were never audited. The deck's one device is an annunciator panel whose windows are shares; gold means audited or an audit clause, oxide means never audited.

This is ROUND 2 of the pixel loop. Round 1 critics marked every slide revise; the builders fixed the slides and every PNG and tile below is a fresh render (all seven re-rendered after the last module change, qa.py 0 fails). For each slide below you get what round 1 asked for. Check each ask against the new render: say in your issues which were fixed, which were not, and whether any fix broke something that was a strength (a regression is a major issue). Then judge the frame fresh, as round 1 did: real modelled hardware for the largest object, no text over geometry, the lower third rendering what field 4a promised, no texture artifacts (read every tile for cause d). Rounds share a cap of five with the flow rounds and the craft cycle, so name only genuine defects; a polish note that would buy a tenth is not worth a round. No dossier states field 11a, so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year (February 22nd, 2027 keeps its year), no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 04
- What was built: four mini annunciators drawn in 2D by the slide's own bench04 (it no longer loads akannunciator.js). Round 1 fix: 24 px mitred bezels with lit and lee faces, grain running with each face, two-part #05090D cast, cool lens recess, snow lenses with bloom, authored title break, B label two lines.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-04.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 160-192
- Quote-mark census line (codepoints as rendered; Manrope and Unbounded draw a straight mark slanted, so do not report curly quotes the source never held): S4  U+0027 x2 in manrope (drawn slanted); U+0027 x1 in unbounded
- What round 1 asked for (check each against the new render):
  - [major]  Asked: In the slide 04 panel2d call, raise the tight cast from 4 px at 0.55 to 5 px at 0.75, and the wide cast from 28 px at 0.22 to 36 px at 0.42, offset 10 px down-right in #05090D. Widen the bezel to 24 to 26 px. Draw...
  - [major]  Asked: Clip the ground grain and streak layer out of each panel rect (ctx.save, then an evenodd clip with the panel rects as holes), or draw the bezel after the grain. Give the left and right bezel faces their own grain...
  - [major]  Asked: Set D's lens recess or inner shadow colour to a cool #0E171F at 0.5, not the warm or spill tint. Make sure the gold or oxide emissive spill pass runs only on lit lenses of that colour (skip state 'snow'), and snap...
  - [polish]  Asked: Move each letter to the bezel top-left (inset 8 px, Manrope 650, 20 px, #8C99A3) or log the move in BUILD RECONCILIATION. Inline is readable and can stay if reconciled.
  - [polish]  Asked: Widen the B line box from 232 to 260 px (move the start x to 750 if needed) so it sets in two lines, and clamp the knockout's right edge to x 980.
  - [polish]  Asked: Author 'Four numbers<br>from Interior's own rule' if it fits 920 at 52 to 60 px, otherwise keep the current break.
  - [polish]  Asked: Deepen D's inner gradient (centre #F4F8FF to edge #BFCBD8) and add a soft 6 px snow bloom at 0.12 outside each lens.

```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: beveled gradient-solid lens grids in small multiples
  largest object, and how the plan models it: four mini annunciators, each bezel beveled with lit and lee faces, an inner gradient in every lens and a two-part cast shadow onto graded steel
  lower third (field 4a): The bottom band carries panels C and D at full modelling, each bezel beveled with a lit upper-left face and a lee, every lens with an inner gradient, C's 15 gold lenses and D's 64 snow-lit lenses glowing, each panel's two-part cast shadow (tight contact plus wide ambient) falling down-right onto a graded steel ground that runs off the left, right and bottom edges, with their labels on hatch knockouts, so the lowest third is the card's densest modelled mass.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-04-thumb.png
```

## Slide 06
- What was built: copy column, an 8 x 8 panel (shared AKANN.panel2d) with one lit ARCTIC OCS module, and an engraved Alaska north coast in the lower third. Round 1 fix: slide-local contour engraving (streamlines on smoothed contours, weight from hillshade), smooth true coastline with islets dropped, ruled sea, rounded site reserve, stronger module cast, authored headline break.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-06.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 224-256
- Quote-mark census line (codepoints as rendered; Manrope and Unbounded draw a straight mark slanted, so do not report curly quotes the source never held): S6  U+0027 x1 in manrope (drawn slanted); U+0027 x1 in unbounded
- What round 1 asked for (check each against the new render):
  - [major]  Asked: In the akengrave call, drop the southward ramp from the tone field and keep it only for lay direction. Drive line width from the az 315 el 35 hillshade (eng.surface: 0.4 px on lit faces, 2.2 px in lee) so the Brooks...
  - [major]  Asked: Clip the lay with the coast as a smoothed vector path (simplify about 1.5 px, then antialiased canvas clip) rather than a raster mask, drop any islet under 40 px of area, and stroke the shoreline once at 1.2 px #C9D3DC.
  - [major]  Asked: Clamp the lay's minimum alpha to 0.7 and its minimum width to 0.6 px over land, and keep line spacing at 3.5 px down to the frame edge.
  - [major]  Asked: Author 'Where Alaska is in this rule,<br>and where it isn't' and let AK.fitText settle in the 52-56 px range, max width 920.
  - [polish]  Asked: Use eng.reserve with a rounded rect (x 72-280, y 1272-1310, radius 6) and a 6 px feather, so line ends stop cleanly at the reserve.
  - [polish]  Asked: Strengthen the two-part cast: a 3 px core at 0.8 opacity plus a (10, 12) px soft cast at 0.55.
  - [polish]  Asked: Replace the dot with a soft 6 x 3 px elliptical highlight at 0.35 alpha, angled toward the key.
  - [polish]  Asked: Start the headline at y 116, or let the authored break shorten line 1 so its right edge clears x 860.

```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: akengrave white-line intaglio of the Arctic coast
  largest object, and how the plan models it: the north coast strip, engraved lay swelling with DEM relief, land lit from the northwest and shaded in lee, the sea a calm ruled field
  lower third (field 4a): The bottom band carries the engraved north coast strip, white-line intaglio swelling with the DEM's relief so the coastal plain and the foothills of the Brooks Range rise in modelled tone, lit from the northwest and shaded in lee, the sea above the shoreline a calm ruled field, the gold module's cast shadow falling onto the steel just above it, running off three edges, so the lowest third is a modelled relief, not a plate.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-06-thumb.png
```

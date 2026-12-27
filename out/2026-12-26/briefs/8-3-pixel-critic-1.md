# Pixel critic 1, run 2026-12-26 (carousel No.145, "The Annunciator Ledger"), ROUND 2

Assigned slides: 01, 02, 07. Return ONE JSON object per assigned slide, in an array, each with its own "slide" number. A slide with no object is unreviewed, so cover every one.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-26/reviews/pixel-r2-critic-1.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it). Same JSON schema as round 1.
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 1-69. The BUILD RECONCILIATION section at the end of the same file (grep '## BUILD RECONCILIATION'), including its "pixel round 1 fix" lines: judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read: /home/user/alaskaaicarousels/out/2026-12-26/claims.json. Copy record (the strings on the slides): /home/user/alaskaaicarousels/out/2026-12-26/copy.json.
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-26/render/machine_qa.json (WARN, 0 fails, 28 warns; read the warns for your slides, including the reuse census).

Context: an Interior (BSEE) proposed rule would put offshore operational technology under a cybersecurity risk assessment; its own text says 27% of active drilling rigs had a SEMS audit in three years and 50% were never audited. The deck's one device is an annunciator panel whose windows are shares; gold means audited or an audit clause, oxide means never audited.

This is ROUND 2 of the pixel loop. Round 1 critics marked every slide revise; the builders fixed the slides and every PNG and tile below is a fresh render (all seven re-rendered after the last module change, qa.py 0 fails). For each slide below you get what round 1 asked for. Check each ask against the new render: say in your issues which were fixed, which were not, and whether any fix broke something that was a strength (a regression is a major issue). Then judge the frame fresh, as round 1 did: real modelled hardware for the largest object, no text over geometry, the lower third rendering what field 4a promised, no texture artifacts (read every tile for cause d). Rounds share a cap of five with the flow rounds and the craft cycle, so name only genuine defects; a polish note that would buy a tenth is not worth a round. No dossier states field 11a, so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year (February 22nd, 2027 keeps its year), no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 01
- What was built: akthree orthographic front elevation of the annunciator (shared module assets/js/akannunciator.js), 27 of 100 windows gold, row-major; PROPOSED tag wired to the TEST button. Round 1 fix: lensLit lenses, mitred brushedFrame bezel, V.plate access cover with louvres at left, desk contact pool, point-light spill replaced by a 2D pool, site knockout dropped.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-01.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 70-100
- Quote-mark census line (codepoints as rendered; Manrope and Unbounded draw a straight mark slanted, so do not report curly quotes the source never held): S1 no quote marks
- What round 1 asked for (check each against the new render):
  - [major]  Asked: In akannunciator.js, clip the post-grade gold re-stamp to the lens aperture the unlit lenses use (inset to the same 44 px design square, keeping the 3 px dark recess ring around it). Draw it as a radial emissive...
  - [major]  Asked: Give the desk plane a vertical gradient from #4A5864 at its lit lip (y 1262) to #1B2731 at y 1350, with a soft key pool at upper left. Add AKT.contactShadow along the console foot and under the button strip onto the...
  - [major]  Asked: Model the console face. Grade it from the overhead-left key (#22303B at upper left to #121C25 toward the bottom), add a vertical panel seam at x 296 (a 2 px groove with a lit right lip) with two screw heads at y 720...
  - [major]  Asked: Replace the box with a 6 px Gaussian-feathered elliptical knockout at alpha 0.25 or less, or drop the knockout: #46545F on the desk already reads as a decorative fixture.
  - [major]  Asked: In akannunciator.js, build the bezel as four mitred members, each with its own UV rotation, so the brushed map's lay runs along each member's length (rotate the stile texture 90 deg), and miter the corners at 45 deg.
  - [major]  Asked: Find the point light or bloom sprite at that position in the scene (most likely an emissive spill light placed at the block centroid, rendered visible or reflected in the face) and remove it, or set its sprite...
  - [polish]  Asked: Author the break: 'of active offshore drilling rigs had a SEMS audit<br>in three years, Interior says' (fits two lines at 37.5 px).
  - [polish]  Asked: Desaturate the bezel base colour to #4A5864, or cool the environment map's blue cast on the bezel material, so the lenses stay the only saturated light (ISA-101 night shift).

```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR render through an orthographic camera (akthree)
  largest object, and how the plan models it: the annunciator panel, brushed-steel bezel lit on its upper-left face with a lee on the lower right, 100 recessed glass lenses with 27 emissive gold blooms, contact shadow where the bezel lip meets the sloped desk
  lower third (field 4a): The bottom band carries the lower four rows of unlit glass lenses with their specular dots and bezel occlusion rings, the brushed-steel bezel's lit lower lip, the perforated horn grille and the three round pushbuttons on lit collars with the manila PROPOSED tag hanging from TEST, and the sloped console desk below, graded from lit #4A5864 to lee #1B2731, carrying the bezel's contact shadow and running off three edges, so the lowest third is the frame's most modelled hardware.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-01-thumb.png
```

## Slide 02
- What was built: the same akthree panel with 27 gold and 50 oxide windows; short knee leaders to the 27% and 50% labels. Round 1 fix: lensLit gold and oxide lenses, 2D oxide pool on rail, desk and stiles, point-light glints removed, seamless brushed streaks, legend plate with seam and screws at left, body width 850, caps 24 px.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-02.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 101-130
- Quote-mark census line (codepoints as rendered; Manrope and Unbounded draw a straight mark slanted, so do not report curly quotes the source never held): S2  U+0027 x1 in manrope (drawn slanted)
- What round 1 asked for (check each against the new render):
  - [major]  Asked: Add the planned per-row RectAreaLight (colour #D9542A, intensity scaled by each row's lit count, 540 mm wide, facing +z and tilted 30 deg down) so it lights the bezel's lower rail and the desk. Alternatively, after...
  - [major]  Asked: Use the same clipped radial gold re-stamp inside the unlit lens aperture as on 01, with the recess ring kept. Add a white specular crescent at alpha 0.3, upper left, on every lit lens (gold and oxide) after the...
  - [major]  Asked: Remove the extra highlight source. Most likely two area or point lights sit at the block centre line and are reflected in the lens glass, or the bloom stamp is drawn twice with an x offset. Keep one specular per...
  - [major]  Asked: Size the console brushed texture plane or canvas past the frame (x -40 to 1120) and feather any AKPOST.reserve rect by 24 px or more, so no texture boundary falls inside the frame.
  - [major]  Asked: Grade the console face from the key as on 01. Add a vertical panel seam at x 360 with screw heads at y 640 and y 1200, and let the oxide spill reach the console face's lower right (x 300-380, y 1000-1225). Optionally...
  - [polish]  Asked: Clip the tag's back face or shadow copy so only its soft cast shows (dark, alpha 0.35, no manila). Feather the site knockout as on 01 or drop it.
  - [polish]  Asked: Set the body max width to 920 px, or the size to 31 px, so the fifth line carries at least 'platform equipment.'. Recheck the five-line maximum after fonts.ready.
  - [polish]  Asked: Raise the label caps to 24 px at +6% tracking (two lines still fit in 270 px).

```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR render, the same orthographic scene (akthree)
  largest object, and how the plan models it: the same annunciator panel, 50 oxide emissive lenses throwing warm spill onto the bezel and desk, glass specular on every lens, contact shadow at the bezel lip
  lower third (field 4a): The bottom band carries the five lit oxide rows, the frame's brightest and warmest mass, their emissive spill warming the bezel's lower lip and the desk, the oxide label's tick leader running into the block, the three pushbuttons with the PROPOSED tag, and the sloped console desk graded lit to lee with the bezel's contact shadow, running off three edges, so the lowest third is lit modelled hardware carrying the slide's number.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-02-thumb.png
```

## Slide 07
- What was built: halftone-screened akthree annunciator on a dark wall with the gold ACK button and PROPOSED tag on the desk. Round 1 fix: no fade inside the panel box, tone curve in the panel, dot floor 1.15 px, lit nosing row on the desk edge, desk lit-to-lee ramp, wordmark reserve dropped (6 px site knockout only), filled ACK specular crescent.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-07.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 257-286
- Quote-mark census line (codepoints as rendered; Manrope and Unbounded draw a straight mark slanted, so do not report curly quotes the source never held): S7 no quote marks
- What round 1 asked for (check each against the new render):
  - [major]  Asked: In slide-07's halftone pass, apply a tone curve to the offscreen akthree luminance before computing dot radius: gamma about 0.7, then remap so the bezel's top and left faces (normal facing az 315 / el 35) land at dot...
  - [major]  Asked: Make the desk's darkest field part of the lee grade rather than a reserve. Feed a radial luminance falloff centred near (260, 1260), radius about 420, into the halftone source so the dots shrink smoothly toward it....
  - [major]  Asked: Model the edge in the halftone source. Add a 6 to 8 px lit nosing strip (luminance about 0.55, lit from above) at y 1076-1084 with a 10 px soft shadow below it, so the screen makes a row of large dots over a row of...
  - [polish]  Asked: Add a linear luminance ramp to the desk source, 0.38 at its top-left (0, 1084) to 0.14 at bottom-right (1080, 1350), before screening. It agrees with the az 315 key and folds into the lee field from the reserve fix.
  - [polish]  Asked: Replace the stroked arc with a filled crescent: a radial gradient centred (770, 1160), r 38, #FFFFFF at 0.85 falling to 0 by 60 percent, clipped to the cap circle minus a circle offset (+10, +10). Add a faint warm...

```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: 35 deg halftone plate
  largest object, and how the plan models it: the dark annunciator panel, halftone dots modelling its bezel lit face and lee, the gold ACK button gradient-solid with a contact shadow on its collar
  lower third (field 4a): The bottom band carries the gold ACK pushbutton, gradient-solid with a lit crown, a darker skirt and a contact shadow on its steel collar inside a guard ring, the PROPOSED tag hanging from the ring with a blank line under the word, the console desk in the same 35 deg halftone graded from lit to lee and running off three edges, and the Polaris and wordmark at left on the desk's darkest field, so the lowest third holds the deck's one lit object.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-26/render/crops/slide-07-thumb.png
```

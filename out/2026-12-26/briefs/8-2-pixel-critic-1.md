# Pixel critic 1, run 2026-12-26 (carousel No.145, "The Annunciator Ledger"), round 1

Assigned slides: 01, 02. Return ONE JSON object per slide (an array if two), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-26/reviews/pixel-r1-critic-1.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 1-69. The BUILD RECONCILIATION section at the end of the same file (grep '## BUILD RECONCILIATION'): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (the visual standard) and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (the 2026-12-26 craft refresh).
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-26/claims.json. Reader-facing copy record (released by the caption room, the strings on the slides): /home/user/alaskaaicarousels/out/2026-12-26/copy.json.
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-26/render/machine_qa.json (PASS with warns, 0 fails; read the warns for your slides).

Context: an Interior (BSEE) proposed rule would put offshore operational technology under a cybersecurity risk assessment; its own text says 27% of active drilling rigs had a SEMS audit in three years and 50% were never audited. The deck's one device is an annunciator panel whose windows are shares; gold means audited or an audit clause, oxide means never audited. This is round 1 of the pixel loop (rounds share a cap of 5 with the flow rounds and the craft cycle). Artwork craft is the standing weakness of this machine: judge hard whether the largest object is real modelled hardware (not a box), whether any text sits over geometry, and whether the lower third renders what field 4a promised. No dossier states field 11a (wordless claim), so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year (February 22nd, 2027 keeps its year), no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 01
- What was built: akthree orthographic front elevation of the annunciator (shared module assets/js/akannunciator.js), 27 of 100 windows gold, row-major; PROPOSED tag wired to the TEST button.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-01.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 70-100
- Quote-mark census line (codepoints as rendered; Manrope draws a straight mark slanted, so do not report curly quotes the source never held): S1 no quote marks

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
- What was built: the same akthree panel at 66/54 scale with 27 gold and 50 oxide windows; short knee leaders to the 27% and 50% labels.
- Full render: /home/user/alaskaaicarousels/out/2026-12-26/render/slide-02.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-26/storyboard.md lines 101-130
- Quote-mark census line (codepoints as rendered; Manrope draws a straight mark slanted, so do not report curly quotes the source never held): S2  U+0027 x1 in manrope (drawn slanted)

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

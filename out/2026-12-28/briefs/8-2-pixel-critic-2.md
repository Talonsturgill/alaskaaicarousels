# Pixel critic 2, round 1, run 2026-12-28 (No.147), slide(s) 02 03

You are a pixel-critic. Follow .claude/agents/pixel-critic.md exactly. Review slide(s) 02 03 of tonight's deck "The Line Across the Short Day".
You have two slides: return a JSON ARRAY with one complete object per slide, in the order 02 03.

OUTPUT: write your JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s02-03.json and reply with one short line naming the file and its headline. Write nothing else, anywhere else.

## Inputs (read, never pasted)
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 1 to 94
- Slide 02 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 131-165
- Slide 02 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-02.png
- Slide 03 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 166-202
- Slide 03 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-03.png
- BUILD RECONCILIATION (what the build shipped where it differs from the dossier; judge the render against this, not the superseded dossier number): /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 414 to 434
- Copy record: /home/user/alaskaaicarousels/out/2026-12-28/copy.json (slides[]). Labels WILLOW END (01) and HEALY END (09) are deliberate, not a diff.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md sections 2 to 5 and 8; failure list in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (recent entries).
- Machine QA for context, not as a verdict: /home/user/alaskaaicarousels/out/2026-12-28/render/machine_qa.json

## Slide 02

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S2  U+0022 x2 in fraunces; U+0027 x2 in jetbrains mono; U+0027 x2 in space grotesk (drawn slanted)
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved white-line intaglio (akengrave surface) of the Willow ground in plan
  largest object, and how the plan models it: the Willow lowland and the Susitna River bottom from the cookinlet DEM, swelled burin lay lit from the low southern sun and dense in lee, reserved flat under every line box
  lower third (field 4a): The bottom band carries the Willow ground in plan from the committed cookinlet DEM (lon -150.35 to -149.73, lat 61.66 to 61.83 [design window], north up), engraved in white-line intaglio: a swelled burin lay that thickens on the slopes facing the low southern sun and thins to near nothing in lee, the Susitna River bottom as a dense flat lay, the Willow gazetteer point as a 10 px snow dot, with the lay reserved flat under both labels, so the lowest third is the deck's real ground at Willow, lit and modelled, running off the left, right and bottom edges.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-02-thumb.png
```

## Slide 03

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S3  U+0027 x2 in jetbrains mono; U+0027 x2 in space grotesk (drawn slanted)
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 03 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR terrain render through akthree, low aerial perspective
  largest object, and how the plan models it: the Susitna lowland north of Willow running to the range, low-sun snow with long cast shadows north, height fog lit in the river bottoms, black spruce instanced on the flats, thin-lens depth of field with a defocused near plane
  lower third (field 4a): The bottom band carries the defocused near plane of the lowland south of Willow, black spruce and open snow 1.8 to 4 km below the camera, lit by the low southern sun on the snow and dark in the spruce, thin-lens blur growing to 12 device px at the bottom edge as repoussoir, with the locator inset (Alaska outline in graded tone, Willow, Healy and Denali at gazetteer points, no line between them) on a feathered plate at lower left, so the lowest third is the frame's nearest modelled ground running off the left, right and bottom edges.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-03-thumb.png
```


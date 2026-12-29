# Pixel critic 2, round 3, run 2026-12-28 (No.147), slide(s) 01 03 06

You are a pixel-critic. Follow .claude/agents/pixel-critic.md exactly. Review slide(s) 01 03 06 of tonight's deck "The Line Across the Short Day".
You have 3 slides: return a JSON ARRAY with one complete object per slide, in the order 01 03 06.

OUTPUT: write your JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r3_s01-03-06.json and reply with one short line naming the file and its headline. Write nothing else, anywhere else.

Owner, live tonight: "Hustle up and ship." Diagnose real defects only; a finding that costs a round and moves the score a tenth is not worth the round. This is a re-review after a fix round: for each earlier finding say FIXED, PARTLY FIXED or NOT FIXED, and say whether the fix broke a named strength.

## Inputs (read, never pasted)
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 1 to 94
- Slide 01 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 95-130
- Slide 01 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-01.png
- Slide 01 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s01.json, /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r2_s01-03.json
- Slide 01 what changed since: fix round 2: range albedo and key mask, stars removed, normals averaged, sky dithered
- Slide 03 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 166-202
- Slide 03 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-03.png
- Slide 03 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s02-03.json, /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r2_s01-03.json
- Slide 03 what changed since: fix round 2: warm key, row blur dropped, ragged stand edges, ground haze at the range foot, whole-state inset in one feathered plate
- Slide 06 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 271-301
- Slide 06 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-06.png
- Slide 06 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s06-07.json, /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r2_s06.json
- Slide 06 what changed since: fix round 2: key masked to the ridges, flats in shadow, normals averaged, flats graded at the bottom edge
- BUILD RECONCILIATION (judge the render against this, not a superseded dossier number): /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 414 to 445
- Copy record: /home/user/alaskaaicarousels/out/2026-12-28/copy.json (slides[]). Labels WILLOW END (01) and HEALY END (09) are deliberate, not a diff.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md sections 2 to 5 and 8; failure list in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (recent entries).
- Machine QA for context, not as a verdict: /home/user/alaskaaicarousels/out/2026-12-28/render/machine_qa.json

## Slide 01

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S1  U+0027 x1 in fraunces; U+0027 x2 in jetbrains mono
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR terrain render through akthree, telephoto
  largest object, and how the plan models it: the Alaska Range and Denali massif from the committed DEM, snow PBR with twilight sky fill, the summit lit rose by first light and the lowland in cool lee, aerial haze over 155 km, near wind-carved snow relief in the foreground
  lower third (field 4a): The bottom band carries the frozen lowland snow at Willow running toward the lens from the far shore's spruce: wind-carved snow relief (fbm sastrugi displacement in the PBR terrain mesh within 400 m of the camera) lit by the cool twilight sky with soft lee in every drift, graded from blue-hour snow #2B4066 at the far shore to snow shadow #1B2C4C at the bottom edge, the near drifts defocused by the thin-lens pass, so the lowest third is a modelled ground that runs off the left, right and bottom edges and carries the WILLOW label on a knockout at the line's entry.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-01-thumb.png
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

## Slide 06

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S6  U+0027 x2 in jetbrains mono
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR terrain render through akthree, contre-jour
  largest object, and how the plan models it: the range south of Healy from the denali DEM, backlit snow ridges with rim light on the crests and deep lee faces toward the lens, the lit southern sky glowing behind, haze between ridge planes
  lower third (field 4a): BREATHER, because after the densest frame (05) the reader needs one image and one line before two keepables, and the deck's argument is not advanced here. The band still carries modelled ground: the flats and benches north of the range in blue shadow from the committed denali DEM, lit only by the bright southern sky, graded from #2B4066 at the ridge foot to #1B2C4C at the bottom edge, with haze between the ridge planes and soft lee in every gully, running off the left, right and bottom edges. The slide body sets `data-breather`.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-06-thumb.png
```


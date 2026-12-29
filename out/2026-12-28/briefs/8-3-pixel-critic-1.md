# Pixel critic 1, round 2, run 2026-12-28 (No.147), slide(s) 04 07 08 09

You are a pixel-critic. Follow .claude/agents/pixel-critic.md exactly. Review slide(s) 04 07 08 09 of tonight's deck "The Line Across the Short Day".
You have 4 slides: return a JSON ARRAY with one complete object per slide, in the order 04 07 08 09.

OUTPUT: write your JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r2_s04-07-08-09.json and reply with one short line naming the file and its headline. Write nothing else, anywhere else.

Owner, live tonight: "Hustle up and ship." Diagnose real defects only; a finding that costs a round and moves the score a tenth is not worth the round. This is a re-review after a fix round: for each earlier finding say FIXED, PARTLY FIXED or NOT FIXED, and say whether the fix broke a named strength.

## Inputs (read, never pasted)
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 1 to 94
- Slide 04 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 203-236
- Slide 04 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-04.png
- Slide 04 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s04-05.json, /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r2_s02-04-05.json
- Slide 04 what changed since: fold and occlusion teeth on y 885 to 1060 softened by one edge-weighted resolve pass; far plain y 1050 to 1125 resolved to tone; no spruce spires under 4 px
- Slide 07 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 302-339
- Slide 07 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-07.png
- Slide 07 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s06-07.json
- Slide 07 what changed since: contour step on the faces 48 m (was 22) so the faces read less slat-like; a wider lee shade under the OUT list so its rows read
- Slide 08 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 340-379
- Slide 08 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-08.png
- Slide 08 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s08-09.json
- Slide 08 what changed since: a lee shade and a soft plate settle under the FORM BP-1 block so it reads at 432 px over the massif
- Slide 09 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 380-413
- Slide 09 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-09.png
- Slide 09 earlier verdicts (judge whether each finding is fixed): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s08-09.json
- Slide 09 what changed since: the skyline is drawn off a near-level base through the Healy end with DEM relief at 2.4x, so the horizon reads as an irregular ridge, not a bowl
- BUILD RECONCILIATION (judge the render against this, not a superseded dossier number): /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 414 to 445
- Copy record: /home/user/alaskaaicarousels/out/2026-12-28/copy.json (slides[]). Labels WILLOW END (01) and HEALY END (09) are deliberate, not a diff.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md sections 2 to 5 and 8; failure list in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (recent entries).
- Machine QA for context, not as a verdict: /home/user/alaskaaicarousels/out/2026-12-28/render/machine_qa.json

## Slide 04

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S4  U+0027 x2 in jetbrains mono
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: vector chart on the line, with engraved relief below
  largest object, and how the plan models it: the Willow lowland seen from 01's camera, engraved white-line relief with lit south faces and lee, under a straight time axis and one August 26th tick
  lower third (field 4a): The bottom band carries the Willow lowland seen from 01's camera (the near snow, the far-shore spruce, the range foot) engraved in white-line intaglio on a rendered height raster, its lay swelling on slopes lit from the south and thinning in lee, the plumb from the August 26th tick falling into it as phantom furniture, reserved flat under the two axis labels, so the lowest third is modelled ground that runs off the left, right and bottom edges under a chart.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-04-thumb.png
```

## Slide 07

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S7  U+0027 x2 in fraunces; U+0027 x2 in jetbrains mono
```

No field 11a on this slide: encoding_reads is n/a. Round 1 still named the IN/OUT divider reading as a sky line; say whether the moved rows fixed it.

```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved perspective relief (akengrave on a rendered height raster)
  largest object, and how the plan models it: the range south of Healy seen from 06's camera, engraved lay that swells on lit crests and thins in lee, flat plate tone reserved under each OUT row
  lower third (field 4a): The bottom band carries the range south of Healy seen from 06's camera, engraved in white-line intaglio on a rendered height raster: the lay swells on rim-lit crests and thins on the shadowed faces toward the lens, ridge planes recede with tighter, dimmer lay, and every OUT row and the foot sit on reserved plate tone that feathers into the engraving, so the lowest third is modelled terrain under a list, running off the left, right and bottom edges.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-07-thumb.png
```

## Slide 08

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S8  U+0027 x2 in jetbrains mono; U+0027 x1 in space grotesk (drawn slanted)
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: vector chart calendar on the line, with engraved relief below
  largest object, and how the plan models it: the Denali massif seen from Willow, engraved white-line relief lit by the dusk sky with lee shading, under the calendar axis and the phantom-capped window bar
  lower third (field 4a): The bottom band carries the Denali massif seen from Willow (01's camera, narrowed to vfov 10 degrees [design]) engraved in white-line intaglio on a rendered height raster, lit by the dusk sky so the lay swells on west and south faces and thins in lee, the lowland below it in a dense flat lay, reserved flat under the window label and the Form BP-1 block, so the lowest third is modelled terrain that runs off the left, right and bottom edges and brings the deck back to Willow's horizon.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-08-thumb.png
```

## Slide 09

Quote-mark census (codepoints as rendered; trust this over glyph shape):
```
  S9  U+0027 x1 in fraunces; U+0027 x2 in jetbrains mono
```

No field 11a wordless claim on this slide: encoding_reads is n/a.

```
CRAFT LINES, slide 09 (from the storyboard; answer frame_causes against these)
  primary mark-making: computed star point field (real J2000 positions)
  largest object, and how the plan models it: the night sky north of Healy, Polaris and the Dipper in gold with a dashed phantom Dipper, star magnitudes as lit disc size, the DEM skyline north of Healy as a graded silhouette with faint snow light on its foot
  lower third (field 4a): The bottom band carries the skyline north of Healy as a DEM horizon profile (per-bearing maximum elevation angle from `RB.heightAt` over 340 to 20 degrees azimuth) filled as a graded silhouette from #0B1B3A at the crest to #050B1A at the bottom edge, with faint snow light #2B4066 on its near benches and the line descending onto the HEALY point at the horizon, so the lowest third is a modelled dark ground with a lit foot that runs off the left, right and bottom edges, the darkest frame's one landform.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-28/render/crops/slide-09-thumb.png
```


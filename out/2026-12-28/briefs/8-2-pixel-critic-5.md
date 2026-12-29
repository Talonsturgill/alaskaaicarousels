# Pixel critic 5, round 1, run 2026-12-28 (No.147), slide(s) 08 09

You are a pixel-critic. Follow .claude/agents/pixel-critic.md exactly. Review slide(s) 08 09 of tonight's deck "The Line Across the Short Day".
You have two slides: return a JSON ARRAY with one complete object per slide, in the order 08 09.

OUTPUT: write your JSON with the Write tool to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/pixel_r1_s08-09.json and reply with one short line naming the file and its headline. Write nothing else, anywhere else.

## Inputs (read, never pasted)
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 1 to 94
- Slide 08 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 340-379
- Slide 08 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-08.png
- Slide 09 dossier: /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 380-413
- Slide 09 full render: /home/user/alaskaaicarousels/out/2026-12-28/render/slide-09.png
- BUILD RECONCILIATION (what the build shipped where it differs from the dossier; judge the render against this, not the superseded dossier number): /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md lines 414 to 434
- Copy record: /home/user/alaskaaicarousels/out/2026-12-28/copy.json (slides[]). Labels WILLOW END (01) and HEALY END (09) are deliberate, not a diff.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md sections 2 to 5 and 8; failure list in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (recent entries).
- Machine QA for context, not as a verdict: /home/user/alaskaaicarousels/out/2026-12-28/render/machine_qa.json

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


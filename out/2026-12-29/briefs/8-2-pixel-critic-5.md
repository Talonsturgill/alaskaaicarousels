# Phase 8 step 2, pixel-critic 5: slides 08 and 09, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Review ONLY the slides named here, at full size AND at the 432 px thumb.
Read your agent file's procedure and follow it. Default to revise unless genuinely excellent.

## Shared inputs (read these paths; nothing is pasted)
- Deck header and doctrine: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN` (house rules in /home/user/alaskaaicarousels/CLAUDE.md, art doctrine in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md).
- What the build changed from the plan, and why: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, section `## BUILD RECONCILIATION` (the knockout mask is drawn on an OffscreenCanvas; it only subtracts, disclosed there).
- The showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md. Check each note on your slide is resolved in the pixels.
- Machine QA warns for this render: /home/user/alaskaaicarousels/out/2026-12-29/render/machine_qa.json (warns are context, not verdicts).

## Slide 08
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-08.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 346 to 388, heading `## SLIDE 08 KEEPABLE`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 08.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S8  U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: terraced paper-cut sheets of the Kachemak shore (`AKS.terrace`)
  largest object, and how the plan models it: the stepped Kenai shore at Homer and Seldovia, each terrace one waterline band, lit by a heightfield shadow march from azimuth 315 with dark risers and ambient-occluded pit floors
  lower third (field 4a): The bottom band carries the Kachemak shore as terraced paper-cut sheets from the z12 DEM: Homer Spit and the south shore at Seldovia stepped down into the bay, each terrace one waterline band of 6 px, lit by a heightfield shadow march from azimuth 315 so every riser has a lit lip and a dark lee and the pit floors carry ambient occlusion, the sheets running off the left, right and bottom edges under the card's foot, with HOMER and SELDOVIA labelled on knockouts.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-08-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Slide 09
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-09.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 389 to 418, heading `## SLIDE 09 CLOSE`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 09.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S9  U+0027 x2 in jetbrains mono`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 09 (from the storyboard; answer frame_causes against these)
  primary mark-making: hachure field of the mountains above Cordova (`akhachure`, slope and aspect)
  largest object, and how the plan models it: the mountain front behind Cordova from the DEM, hachures dense and dark in lee and sparse on lit slopes, graded into the night chart, the gold Polaris above
  lower third (field 4a): The bottom band carries the night chart at Cordova: the coast's waterline grooves at their lowest key running off the left, right and bottom edges, Cordova's isoline closing and fading, and above them the hachure field of the mountain front graded from dense dark lee hachures to sparse lit ones, its foot dissolving into the waterline field, so the lowest third is lit line-work with modelled tone at the deck's darkest value.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-09-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Output
- Write one JSON object per slide to: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-08.json, /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-09.json.
- You were given two slides: your final message returns a JSON ARRAY with one object per slide, each carrying its `slide` number. A slide with no object of its own counts as unreviewed.
- No em or en dashes and no emojis in any fix text you propose for reader-facing copy.

# Phase 8 step 2, pixel-critic 3: slides 05 and 06, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Review ONLY the slides named here, at full size AND at the 432 px thumb.
Read your agent file's procedure and follow it. Default to revise unless genuinely excellent.

## Shared inputs (read these paths; nothing is pasted)
- Deck header and doctrine: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN` (house rules in /home/user/alaskaaicarousels/CLAUDE.md, art doctrine in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md).
- What the build changed from the plan, and why: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, section `## BUILD RECONCILIATION` (the knockout mask is drawn on an OffscreenCanvas; it only subtracts, disclosed there).
- The showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md. Check each note on your slide is resolved in the pixels.
- Machine QA warns for this render: /home/user/alaskaaicarousels/out/2026-12-29/render/machine_qa.json (warns are context, not verdicts).

## Slide 05
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-05.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 244 to 277, heading `## SLIDE 05`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 05.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S5  U+0027 x2 in jetbrains mono; U+0027 x2 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved white-line intaglio of the Alaska Peninsula volcano front
  largest object, and how the plan models it: the Peninsula's mountain spine between Port Moller and Kodiak, burin lay swelling on lit northwest slopes and thinning in lee, the Pacific coast's gold segment beside it
  lower third (field 4a): The bottom band carries the Alaska Peninsula's mountain spine as engraved white-line intaglio: burin lay following the DEM's contours, swelling on lit northwest slopes and thinning in lee, raised on its drop shadow above the waterline grooves on both coasts, the gold isoline tracing the Pacific coast as a segment that runs off the right edge toward Kodiak Island's cut west coast, the field running off the left, right and bottom edges.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-05-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Slide 06
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-06.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 278 to 311, heading `## SLIDE 06 BREATHER`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 06.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S6  U+0022 x2 in manrope; U+0027 x2 in jetbrains mono`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: contour waterlines thinning to open Gulf water (BREATHER)
  largest object, and how the plan models it: the waterline field south of Kodiak Island, grooves lit toward the key, alpha falling to 0.04 at line 100 so the sea goes quiet, Kodiak's land plate in hillshade at the top left
  lower third (field 4a): BREATHER, the deck needs a rest after three dense frames and before the verdict on 07: the bottom band is the open Gulf's waterline field at its quietest, grooves 60 to 100 off Kodiak's coast with lit lips at alpha 0.12 falling to 0.04, so the band is lit line-work with real tone, carrying the five hollow rings of the legend strip; `data-breather` is set on the slide body.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-06-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Output
- Write one JSON object per slide to: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-05.json, /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-06.json.
- You were given two slides: your final message returns a JSON ARRAY with one object per slide, each carrying its `slide` number. A slide with no object of its own counts as unreviewed.
- No em or en dashes and no emojis in any fix text you propose for reader-facing copy.

# Phase 8 step 2, pixel-critic 1: slides 01 and 02, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Review ONLY the slides named here, at full size AND at the 432 px thumb.
Read your agent file's procedure and follow it. Default to revise unless genuinely excellent.

## Shared inputs (read these paths; nothing is pasted)
- Deck header and doctrine: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN` (house rules in /home/user/alaskaaicarousels/CLAUDE.md, art doctrine in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md).
- What the build changed from the plan, and why: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, section `## BUILD RECONCILIATION` (the knockout mask is drawn on an OffscreenCanvas; it only subtracts, disclosed there).
- The showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md. Check each note on your slide is resolved in the pixels.
- Machine QA warns for this render: /home/user/alaskaaicarousels/out/2026-12-29/render/machine_qa.json (warns are context, not verdicts).

## Slide 01
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-01.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 103 to 137, heading `## SLIDE 01 COVER`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 01.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S1  U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: contour waterlines, 100 exact-distance isolines engraved as grooves
  largest object, and how the plan models it: Unalaska Island, a raised land plate with DEM hillshade lit from azimuth 315 and lee on the southeast faces, lifted off the sea plate by a drop shadow and a wide ambient
  lower third (field 4a): The bottom band carries Unalaska Island's raised land plate and the full waterline field around it: the DEM hillshade lit from azimuth 315 with lee on the southeast faces, the island lifted off the sea by its drop shadow and ambient, and the hundred engraved grooves running from the coast to the frame's left, right and bottom edges with alpha falling seaward, so the lowest third is modelled relief and lit line-work, with the gold 1.65 isoline closed around the island and Unimak's waterlines cut at the right edge.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-01-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Slide 02
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-02.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 138 to 172, heading `## SLIDE 02`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 02.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S2  U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved white-line intaglio of Unimak Island (`akengrave` on the DEM)
  largest object, and how the plan models it: Unimak Island and Shishaldin's cone, burin lay that swells on the lit northwest faces and thins in lee, the summit catching the key, relief over the waterline sea
  lower third (field 4a): The bottom band carries Unimak Island as an engraved white-line intaglio: the burin lay follows the DEM's slope, swells into lit lines on the northwest faces of Shishaldin and the island's ridges and thins to near-solid plate in lee, the island lifted on its drop shadow above the waterline grooves, which run on to the left, right and bottom edges with alpha falling seaward; the Alaska Peninsula's west tip and the open gold isoline are cut by the right edge.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-02-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Output
- Write one JSON object per slide to: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-01.json, /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-02.json.
- You were given two slides: your final message returns a JSON ARRAY with one object per slide, each carrying its `slide` number. A slide with no object of its own counts as unreviewed.
- No em or en dashes and no emojis in any fix text you propose for reader-facing copy.

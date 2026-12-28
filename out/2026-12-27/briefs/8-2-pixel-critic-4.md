# Phase 8 step 2, pixel-critic 4 of 5, round 1 (run 2026-12-27, carousel No.146)

You are the `pixel-critic` agent. Review slide(s) 07, 08 and nothing else.
Write your JSON with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-27/pixel/critic-4.json` and reply with one short line naming the file and its headline verdicts.
Two slides: write a JSON ARRAY, one complete object per slide, in the order 07, 08. A slide you could not judge is still an entry with verdict revise.
Do not edit any slide, render or other file. Never spawn agents.

## Read these (paths, read each yourself)
- Deck header, claims index and CRAFT PLAN: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 1 to 86
- BUILD RECONCILIATION (what the build changed from the dossiers; judge the render against these numbers, not the superseded ones): `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` from line 402 to the end
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` (sections 2 Typography, 3 Color, 4 Depth, 5 Genuine detail, 8 The feed test)
- Shipped copy record: `/home/user/alaskaaicarousels/out/2026-12-27/copy.json` (`slides[]`, by `n`)
- Machine QA record: `/home/user/alaskaaicarousels/out/2026-12-27/render/machine_qa.json`

## Slide 07

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-07.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 296 to 330
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-07.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S7  U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- Notes for this slide: Machine QA WARNs on 07: the headline 'The rule's Alaska answer has no date. $9 mil...' ends line 1 on 'no' and its box runs to the 80 px margin. The copy chamber's three corrections (strip label UP TO 50 PERCENT, body first sentence cut) are applied.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: multi-material plan relief (akbench #111)
  largest object, and how the plan models it: the cost strip, a bevelled clear strip with lit edge and lee, two-part cast shadow onto snow relief of the Interior
  lower third (field 4a): The bottom band carries the clear cost strip's lower bevel and its two-part cast shadow on the snow relief of the Interior (a tight contact seam where the strip's edge rests, a soft offset cast toward the southeast), with the Yukon River engraved across lit uplands below and the relief running off the left, right and bottom edges, so the data frame stands on modelled ground and never on a void.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-07-thumb.png
```

## Slide 08

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-08.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 331 to 369
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-08.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S8  U+0027 x2 in jetbrains mono`
- Notes for this slide: Pre-critic fix this round: the undated Federal Register row moved from row 6 (between December 22nd and February 19th, 2027, where it read as dated between them) to row 8, last; dated rows are 1 to 7 in date order and the scale keys read 1, 2, 3, '4 5', 6, 7. Judge whether the grey phantom dash under 'Not yet published' reads as the legend's GOLD DASH swatch or contradicts it.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved cartouche with struck relief accent
  largest object, and how the plan models it: the legend cartouche pressed into the sheet margin, struck relief with a lit rim and lee, contact seam onto engraved Southeast relief
  lower third (field 4a): The bottom band carries the cartouche's struck foot with the time scale bar engraved into it (lit upper rim, lee lower rim) and its contact seam onto the engraved Southeast relief below, a swelled white-line lay over the coastal mountains and fjords lit from the northwest and dense in lee, running off the left, right and bottom edges, so the keepable frame sits on a modelled surround and never on a void.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-08-thumb.png
```


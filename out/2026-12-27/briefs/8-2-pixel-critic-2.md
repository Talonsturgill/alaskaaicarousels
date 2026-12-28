# Phase 8 step 2, pixel-critic 2 of 5, round 1 (run 2026-12-27, carousel No.146)

You are the `pixel-critic` agent. Review slide(s) 03, 04 and nothing else.
Write your JSON with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-27/pixel/critic-2.json` and reply with one short line naming the file and its headline verdicts.
Two slides: write a JSON ARRAY, one complete object per slide, in the order 03, 04. A slide you could not judge is still an entry with verdict revise.
Do not edit any slide, render or other file. Never spawn agents.

## Read these (paths, read each yourself)
- Deck header, claims index and CRAFT PLAN: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 1 to 86
- BUILD RECONCILIATION (what the build changed from the dossiers; judge the render against these numbers, not the superseded ones): `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` from line 402 to the end
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` (sections 2 Typography, 3 Color, 4 Depth, 5 Genuine detail, 8 The feed test)
- Shipped copy record: `/home/user/alaskaaicarousels/out/2026-12-27/copy.json` (`slides[]`, by `n`)
- Machine QA record: `/home/user/alaskaaicarousels/out/2026-12-27/render/machine_qa.json`

## Slide 03

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-03.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 156 to 191
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-03.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S3  U+0022 x2 in instrument serif; U+0027 x1 in archivo; U+0027 x2 in jetbrains mono`
- Notes for this slide: Machine QA WARNs on 03: the quote '"the extent to which Alaska is not served by...' declares 2 lines and renders 3, with line 1 ending on 'not'; busy art under Bethel, McGrath, Galena, Kuskokwim River labels. Judge legibility at the crops.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 03 (from the storyboard; answer frame_causes against these)
  primary mark-making: ranked hachure (AK.rankHachure) on the westcoast DEM
  largest object, and how the plan models it: the Kuskokwim lowland and Kilbuck uplands, lit and lee strokes ranked by slope, engraved river casings, sea-smoke graded over the Bering side
  lower third (field 4a): The bottom band carries the Yukon-Kuskokwim delta lowland in ranked hachure, the quietest strokes on the flats and the densest lee strokes on the Kilbuck uplands to the east, with the braided Kuskokwim River cased as an engraved river (7 px dark bed, 2.6 px white line) running off the bottom edge past Bethel, sea-smoke graded over the Kuskokwim Bay shore and the gold scribe on the coastline, so the lowest third is modelled terrain and water, never a plate.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-03-thumb.png
```

## Slide 04

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-04.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 192 to 228
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-04.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S4  U+0027 x1 in archivo; U+0027 x1 in instrument serif; U+0027 x3 in jetbrains mono`
- Notes for this slide: Machine QA WARNs on 04: 'Bethel' at x 24 and 'Anchorage' at x 819 to 1056 sit outside the 80 px safe zone; busy art under Anchorage.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved section, white-line intaglio (akengrave)
  largest object, and how the plan models it: the cut face of Alaska from Bethel to Anchorage, swelled engraved lay lit on the northwest and dense in lee, a lit hairline sheet at true offset
  lower third (field 4a): The bottom band carries the engraved cut face of Alaska's relief below the ground line, a swelled white-line lay that thickens with depth and turns dense in lee under the Alaska Range, with an engraved bedrock grain and a lit upper lip along the cut, the deepest-toned mass on the frame, running off the left, right and bottom edges, so the lowest third is a modelled solid and never a band of flat colour.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-04-thumb.png
```


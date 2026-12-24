# Pixel critic 4, Phase 8 round 2, run 2026-12-23 (No.141)

You review slide(s) 07, 08. Return one JSON object per slide as an ARRAY, in the schema of your agent definition.
Write the JSON to `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r2-07-08.json` with the Write tool and reply with one short line naming the file and its verdicts.

## Read (paths, read the line ranges you need)
- Deck header and craft plan: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 (deck header, claims index, CRAFT PLAN).
- BUILD RECONCILIATION (the build's real numbers; judge against these, not superseded dossier numbers): `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 348 to 372; the "Pixel round 1" bullet (line 363 on) lists every round 1 fix as built.
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 2 (typography, lines 41 to 70), 3 (color and the AI-slop ban list, 71 to 151), 4 (depth, 152 to 194), 5 (genuine detail, 195 to 212) and 8 (feed test, 263 on).
- Machine QA for context (not a verdict): `/home/user/alaskaaicarousels/out/2026-12-23/render/machine_qa.json`, your slide entries.
- Copy of record: `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`, your slides' strings and claim_ids; claims at `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`.

## Slide 07
- Round 1 findings for this slide (check each was fixed, then judge the frame fresh): `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r1-07-08.json`, the entry for slide 07.
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 256 to 290. Verify its acceptance checklist item by item.
- Full render: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-07.png` (2160 x 2700, 2x of 1080 x 1350 design px).
- Quote-mark census: no quote marks rendered on this slide.
- Craft lines, native crops and feed thumb (answer `frame_causes` b, c, d from these; read every tile before cause d; the THUMB TEST uses the thumb path below):
```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: typographic legend card with material specimen tiles
  largest object, and how the plan models it: the legend card, a lifted plate with a lit top edge and specimen tiles in akbench relief lit by the deck key
  lower third (field 4a): The bottom band carries the card's lower rows, the twenty compute pips and the gold cell swatch, and beneath the card's bottom edge the faint lit shelf relief of F1 graded into abyss with the card's soft cast below it, so the band is modelled tone around a lifted plate rather than flat furniture.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-07-thumb.png
```

## Slide 08
- Round 1 findings for this slide (check each was fixed, then judge the frame fresh): `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r1-07-08.json`, the entry for slide 08.
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 291 to 319. Verify its acceptance checklist item by item.
- Full render: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-08.png` (2160 x 2700, 2x of 1080 x 1350 design px).
- Quote-mark census: no quote marks rendered on this slide.
- Craft lines, native crops and feed thumb (answer `frame_causes` b, c, d from these; read every tile before cause d; the THUMB TEST uses the thumb path below):
```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: plan-oblique bathymetric relief with nested survey neatlines
  largest object, and how the plan models it: the Gulf shelf and abyss, relief lit by the key and graded into abyss, the nested boxes glowing ice over it
  lower third (field 4a): The bottom band carries the Gulf's abyssal plain in plan-oblique relief from the real npacific DEM, graded by the pool falloff into abyss and defocused, with the shelf-break wall's lit face reaching down from the pool, the same ground as the cover so the deck closes its loop on modelled tone.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-08-thumb.png
```

Revision rounds used so far: 1 of the five-round cap (round 1 fixes applied to all nine slides and re-rendered). Default to revise unless genuinely excellent, and name concrete, code-level fixes.

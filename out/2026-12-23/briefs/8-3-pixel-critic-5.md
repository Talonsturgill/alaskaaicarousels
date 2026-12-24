# Pixel critic 5, Phase 8 round 2, run 2026-12-23 (No.141)

You review slide(s) 09. Return one JSON object per slide, in the schema of your agent definition.
Write the JSON to `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r2-09.json` with the Write tool and reply with one short line naming the file and its verdicts.

## Read (paths, read the line ranges you need)
- Deck header and craft plan: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 (deck header, claims index, CRAFT PLAN).
- BUILD RECONCILIATION (the build's real numbers; judge against these, not superseded dossier numbers): `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 348 to 372; the "Pixel round 1" bullet (line 363 on) lists every round 1 fix as built.
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 2 (typography, lines 41 to 70), 3 (color and the AI-slop ban list, 71 to 151), 4 (depth, 152 to 194), 5 (genuine detail, 195 to 212) and 8 (feed test, 263 on).
- Machine QA for context (not a verdict): `/home/user/alaskaaicarousels/out/2026-12-23/render/machine_qa.json`, your slide entries.
- Copy of record: `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`, your slides' strings and claim_ids; claims at `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`.

## Slide 09
- Round 1 findings for this slide (check each was fixed, then judge the frame fresh): `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r1-09.json`, the entry for slide 09.
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 320 to 347. Verify its acceptance checklist item by item.
- Full render: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-09.png` (2160 x 2700, 2x of 1080 x 1350 design px).
- Quote-mark census: no quote marks rendered on this slide.
- Craft lines, native crops and feed thumb (answer `frame_causes` b, c, d from these; read every tile before cause d; the THUMB TEST uses the thumb path below):
```
CRAFT LINES, slide 09 (from the storyboard; answer frame_causes against these)
  primary mark-making: particle drift of marine snow over the abyssal plain
  largest object, and how the plan models it: the abyssal plain, a low relief ground lit only by the gold Polaris's own pool, with bokeh discs graded by depth
  lower third (field 4a): The bottom band carries the abyssal plain as a low relief ground lit only by the gold Polaris's own small pool, with marine snow particles graded by depth into soft bokeh discs drifting through it, so the band holds modelled tone and the star's light.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-09-thumb.png
```

Revision rounds used so far: 1 of the five-round cap (round 1 fixes applied to all nine slides and re-rendered). Default to revise unless genuinely excellent, and name concrete, code-level fixes.

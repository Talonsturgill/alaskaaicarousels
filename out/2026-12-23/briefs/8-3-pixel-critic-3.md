# Pixel critic 3, Phase 8 round 2, run 2026-12-23 (No.141)

You review slide(s) 05, 06. Return one JSON object per slide as an ARRAY, in the schema of your agent definition.
Write the JSON to `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r2-05-06.json` with the Write tool and reply with one short line naming the file and its verdicts.

## Read (paths, read the line ranges you need)
- Deck header and craft plan: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 1 to 66 (deck header, claims index, CRAFT PLAN).
- BUILD RECONCILIATION (the build's real numbers; judge against these, not superseded dossier numbers): `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 348 to 372; the "Pixel round 1" bullet (line 363 on) lists every round 1 fix as built.
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 2 (typography, lines 41 to 70), 3 (color and the AI-slop ban list, 71 to 151), 4 (depth, 152 to 194), 5 (genuine detail, 195 to 212) and 8 (feed test, 263 on).
- Machine QA for context (not a verdict): `/home/user/alaskaaicarousels/out/2026-12-23/render/machine_qa.json`, your slide entries.
- Copy of record: `/home/user/alaskaaicarousels/out/2026-12-23/copy.json`, your slides' strings and claim_ids; claims at `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`.

## Slide 05
- Round 1 findings for this slide (check each was fixed, then judge the frame fresh): `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r1-05-06.json`, the entry for slide 05.
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 194 to 224. Verify its acceptance checklist item by item.
- Full render: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-05.png` (2160 x 2700, 2x of 1080 x 1350 design px).
- Quote-mark census: S5  U+0027 x1 in archivo (straight apostrophe; not curly).
- Field 11a WORDLESS CLAIM, answer `encoding_reads` (yes or no with evidence): Two lit strips carry the record: lit 38 kHz [196,823,804,64] against muted 70 kHz [196,917,804,64]. Declared as data-encodes; machine_qa.json reports the measured separation.
- Craft lines, native crops and feed thumb (answer `frame_causes` b, c, d from these; read every tile before cause d; the THUMB TEST uses the thumb path below):
```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: echogram backscatter speckle raster
  largest object, and how the plan models it: the five channel strips, seeded speckle and a rust bottom return graded through the backscatter ramp with a faint second echo
  lower third (field 4a): The bottom band carries the five echogram strips themselves, seeded backscatter speckle in the water column over a rust bottom return graded through the backscatter ramp with a faint second echo below, two strips lit in full ramp and three dropped to slate phantoms, with a soft upward spill of their light on the console.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-05-thumb.png
```

## Slide 06
- Round 1 findings for this slide (check each was fixed, then judge the frame fresh): `/home/user/alaskaaicarousels/out/2026-12-23/review/pixel-r1-05-06.json`, the entry for slide 06.
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-23/storyboard.md` lines 225 to 255. Verify its acceptance checklist item by item.
- Full render: `/home/user/alaskaaicarousels/out/2026-12-23/render/slide-06.png` (2160 x 2700, 2x of 1080 x 1350 design px).
- Quote-mark census: no quote marks rendered on this slide.
- Craft lines, native crops and feed thumb (answer `frame_causes` b, c, d from these; read every tile before cause d; the THUMB TEST uses the thumb path below):
```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: three.js PBR macro seabed with depth-pass focus pull
  largest object, and how the plan models it: the sand ripple field meeting a fractured bedrock outcrop, PBR with raking key, shadowed ripple troughs and thin-lens focus fall-off
  lower third (field 4a): BREATHER, the deck rests on the single largest object before the legend; the bottom band still carries the near seabed in three.js PBR, a soft foreground sand ridge blurred by the focus pull bleeding off the lower edge, so the band is modelled tone, not a void. `data-breather` set on the slide body.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-23/render/crops/slide-06-thumb.png
```

Revision rounds used so far: 1 of the five-round cap (round 1 fixes applied to all nine slides and re-rendered). Default to revise unless genuinely excellent, and name concrete, code-level fixes.

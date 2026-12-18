# Pixel critic brief, round 1, slides 03 and 04 (run 2026-12-17, deck No.140 "The Corrected Chart", CIPLink)

You are the pixel-critic (.claude/agents/pixel-critic.md). Follow its protocol exactly. Read every file named here with the Read tool; you cannot list folders.

Return a JSON ARRAY with one complete object per slide, in the order 03 then 04. Write it with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-17/review/pixel-r1-03-04.json` and reply with one short line naming the file and each slide verdict. Write nothing else anywhere.

Deck-wide reading (paths, read the parts you need):
- Storyboard deck header: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 1 to 31; CRAFT PLAN lines 56 to 72.
- BUILD RECONCILIATION: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` from line 340 (the table). Where it disagrees with a dossier, the reconciliation is current: measure the render against the shipped numbers, never the superseded ones.
- Locked copy: `/home/user/alaskaaicarousels/out/2026-12-17/copy.json` (the slides' strings; copy.json wins over a dossier COPY line, e.g. slide 06 body has no Addendum sentence and slide 08 has 4 spec items).
- Machine QA: `/home/user/alaskaaicarousels/out/2026-12-17/render/machine_qa.json` (0 fails, 9 warns; it informs you, it never decides).
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 1 to 5 and 8 (grid, type, colour and gold budget, depth, genuine detail, feed test).
- House rules: no em or en dashes, no emojis, straight quotes, dates as "December 22nd" (ordinal, month first, no year when it is this year), never the words "gap", "matters" or "pattern", "can't" never "cannot".

## Slide 03

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-03.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 135 to 162.
- Open qa.py warns for this slide: top-loaded composition (bottom third 74% of the slide average craft density); busy art under the chart note.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S3  U+0027 x2 in bricolage grotesque; U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 03 (from the storyboard; answer frame_causes against these)
  primary mark-making: streamline flow field over tinted water
  largest object, and how the plan models it: the mid-crossing water body, graded depth tint bands with feathered current arrows and a lit relief shoreline
  lower third (field 4a): The bottom band carries the inlet's west-shore lit relief and the graded water tint bands deepening toward the channel, with a streamline field drawn over the water and the cable symbol crossing it, so the lower third is the densest modelled tone on the frame.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-03-thumb.png
```

## Slide 04

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-04.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 163 to 189.
- Open qa.py warns for this slide: busy art under TYONEK (hachures).
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S4  U+0027 x1 in bricolage grotesque; U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: hachure relief of Mount Susitna
  largest object, and how the plan models it: the Mount Susitna massif, hachured relief from the DEM with lit face and lee toned #F3E8C6 to #B89F6E
  lower third (field 4a): The bottom band carries the Beluga shore and the upper inlet's water tints with the unhatched project area around the cable, lit relief on the west-shore lowland, and the dollar scale below the neatline, so the modelled chart runs the full height of the window.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-04-thumb.png
```


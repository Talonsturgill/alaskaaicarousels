# Pixel critic brief, round 1, slides 01 and 02 (run 2026-12-17, deck No.140 "The Corrected Chart", CIPLink)

You are the pixel-critic (.claude/agents/pixel-critic.md). Follow its protocol exactly. Read every file named here with the Read tool; you cannot list folders.

Return a JSON ARRAY with one complete object per slide, in the order 01 then 02. Write it with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-17/review/pixel-r1-01-02.json` and reply with one short line naming the file and each slide verdict. Write nothing else anywhere.

Deck-wide reading (paths, read the parts you need):
- Storyboard deck header: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 1 to 31; CRAFT PLAN lines 56 to 72.
- BUILD RECONCILIATION: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` from line 340 (the table). Where it disagrees with a dossier, the reconciliation is current: measure the render against the shipped numbers, never the superseded ones.
- Locked copy: `/home/user/alaskaaicarousels/out/2026-12-17/copy.json` (the slides' strings; copy.json wins over a dossier COPY line, e.g. slide 06 body has no Addendum sentence and slide 08 has 4 spec items).
- Machine QA: `/home/user/alaskaaicarousels/out/2026-12-17/render/machine_qa.json` (0 fails, 9 warns; it informs you, it never decides).
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 1 to 5 and 8 (grid, type, colour and gold budget, depth, genuine detail, feed test).
- House rules: no em or en dashes, no emojis, straight quotes, dates as "December 22nd" (ordinal, month first, no year when it is this year), never the words "gap", "matters" or "pattern", "can't" never "cannot".

## Slide 01

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-01.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 73 to 103.
- Open qa.py warns for this slide: none.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S1  U+0027 x2 in jetbrains mono`
- Rendered 3D (akthree brass dividers): judge protocol step 8 against `/home/user/alaskaaicarousels/knowledge/TECHNIQUE_LIBRARY.md` lines 189 to 230 (#87) and #99 thin-lens focus at line 932.
- WORDLESS CLAIM (field 11a): The line is fully drawn, the money is not all found: cable `[120,640,900,420]` against the phantom segment `[670,1176,290,32]`. Answer `encoding_reads` yes or no; a no is a revise.

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: PBR render of brass dividers with chart relief beneath
  largest object, and how the plan models it: the open brass dividers, akthree PBR brass with a lit hinge, steel points and a two-part contact shadow on the paper
  lower third (field 4a): The bottom band carries the modelled mass of the frame: the Kenai lowland plan-oblique relief with Lambert shading under the chart, the rendered brass dividers standing on their points across the dollar scale with a two-part contact shadow on lit paper, and the scale's phantom segment as an empty paper trough beside the gold.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-01-thumb.png
```

## Slide 02

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-02.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 104 to 134.
- Open qa.py warns for this slide: busy art under text beneath SCHEMATIC ROUTE, NOT AS SURVEYED and the converter station callouts (verify legibility).
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S2  U+0027 x1 in bricolage grotesque; U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: engraved chart linework with contour accents
  largest object, and how the plan models it: the upper inlet chart window, plan-oblique relief with Lambert shading and 100 m contours in the land buff
  lower third (field 4a): The bottom band carries the pulled-back chart: the Beluga shore and Kenai lowland plan-oblique relief with Lambert shading and contours, the whole magenta cable crossing the tinted water, and the two converter station symbols with leader lines to their callouts, all modelled in tone, not a flat band.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-02-thumb.png
```


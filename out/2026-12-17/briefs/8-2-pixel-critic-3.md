# Pixel critic brief, round 1, slides 05 and 06 (run 2026-12-17, deck No.140 "The Corrected Chart", CIPLink)

You are the pixel-critic (.claude/agents/pixel-critic.md). Follow its protocol exactly. Read every file named here with the Read tool; you cannot list folders.

Return a JSON ARRAY with one complete object per slide, in the order 05 then 06. Write it with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-17/review/pixel-r1-05-06.json` and reply with one short line naming the file and each slide verdict. Write nothing else anywhere.

Deck-wide reading (paths, read the parts you need):
- Storyboard deck header: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 1 to 31; CRAFT PLAN lines 56 to 72.
- BUILD RECONCILIATION: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` from line 340 (the table). Where it disagrees with a dossier, the reconciliation is current: measure the render against the shipped numbers, never the superseded ones.
- Locked copy: `/home/user/alaskaaicarousels/out/2026-12-17/copy.json` (the slides' strings; copy.json wins over a dossier COPY line, e.g. slide 06 body has no Addendum sentence and slide 08 has 4 spec items).
- Machine QA: `/home/user/alaskaaicarousels/out/2026-12-17/render/machine_qa.json` (0 fails, 9 warns; it informs you, it never decides).
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 1 to 5 and 8 (grid, type, colour and gold budget, depth, genuine detail, feed test).
- House rules: no em or en dashes, no emojis, straight quotes, dates as "December 22nd" (ordinal, month first, no year when it is this year), never the words "gap", "matters" or "pattern", "can't" never "cannot".

## Slide 05

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-05.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 190 to 220.
- Open qa.py warns for this slide: none.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S5  U+0027 x1 in bricolage grotesque; U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: paste-up paper collage with revision cloud
  largest object, and how the plan models it: the correction slip, deckle paper with a lifted corner, two-part cast shadow and paper tooth texture
  lower third (field 4a): The bottom band carries the pasted correction slip's lower half with its lifted deckle corner, its two-part cast shadow on the chart, the sepia revision cloud, and the chart's relief and cable continuing under and around it in shaded tone.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-05-thumb.png
```

## Slide 06

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-06.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 221 to 252.
- Open qa.py warns for this slide: canvas mark near reserved text: "AROUND APRIL 2027, CABLE BID REQUEST EXP..." line 1 crosses canvas ink (coastline), plus busy art under a note.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S6  U+0027 x1 in instrument serif; U+0027 x3 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: drafted course plot over chart
  largest object, and how the plan models it: the course line and its fixes, inked plot over relief with a soft contact shadow under the parallel rule
  lower third (field 4a): The bottom band carries the course plot itself over the lower inlet's lit relief and graded water: inked course line with fix circles and dead-reckoning half circles on their leaders, a rendered parallel rule lying along the course with a soft contact shadow, and Kalgin Island's relief.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-06-thumb.png
```


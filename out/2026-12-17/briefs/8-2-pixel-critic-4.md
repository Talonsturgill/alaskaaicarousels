# Pixel critic brief, round 1, slides 07 and 08 (run 2026-12-17, deck No.140 "The Corrected Chart", CIPLink)

You are the pixel-critic (.claude/agents/pixel-critic.md). Follow its protocol exactly. Read every file named here with the Read tool; you cannot list folders.

Return a JSON ARRAY with one complete object per slide, in the order 07 then 08. Write it with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-17/review/pixel-r1-07-08.json` and reply with one short line naming the file and each slide verdict. Write nothing else anywhere.

Deck-wide reading (paths, read the parts you need):
- Storyboard deck header: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 1 to 31; CRAFT PLAN lines 56 to 72.
- BUILD RECONCILIATION: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` from line 340 (the table). Where it disagrees with a dossier, the reconciliation is current: measure the render against the shipped numbers, never the superseded ones.
- Locked copy: `/home/user/alaskaaicarousels/out/2026-12-17/copy.json` (the slides' strings; copy.json wins over a dossier COPY line, e.g. slide 06 body has no Addendum sentence and slide 08 has 4 spec items).
- Machine QA: `/home/user/alaskaaicarousels/out/2026-12-17/render/machine_qa.json` (0 fails, 9 warns; it informs you, it never decides).
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 1 to 5 and 8 (grid, type, colour and gold budget, depth, genuine detail, feed test).
- House rules: no em or en dashes, no emojis, straight quotes, dates as "December 22nd" (ordinal, month first, no year when it is this year), never the words "gap", "matters" or "pattern", "can't" never "cannot".

## Slide 07

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-07.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 253 to 276.
- Open qa.py warns for this slide: none.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S7  U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: hillshade terrain with aerial haze
  largest object, and how the plan models it: the Chigmit foothills and Kenai lowlands, DEM hillshade with aerial haze fading the far shore
  lower third (field 4a): BREATHER, the deck needs one quiet frame after the dense course plot and before the keepable cartouche; the bottom band still carries the Kenai lowlands hillshade relief with aerial haze and the small magenta cable, so it rests without going dead.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-07-thumb.png
```

## Slide 08

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-08.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 277 to 312.
- Open qa.py warns for this slide: none.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S8  U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: typographic cartouche with an engraved fibre section
  largest object, and how the plan models it: the cartouche card, paper plate with a contact shadow and a graded seam where it sits into the chart
  lower third (field 4a): The bottom band carries the card's lower edge with its contact shadow and graded seam into the muted chart, the chart's relief and water tints around it, and a rendered brass divider point entering from the right with its own cast.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-08-thumb.png
```


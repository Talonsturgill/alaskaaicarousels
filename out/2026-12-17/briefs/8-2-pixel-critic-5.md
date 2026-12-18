# Pixel critic brief, round 1, slides 09 (run 2026-12-17, deck No.140 "The Corrected Chart", CIPLink)

You are the pixel-critic (.claude/agents/pixel-critic.md). Follow its protocol exactly. Read every file named here with the Read tool; you cannot list folders.

Return one JSON object for slide 09. Write it with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-17/review/pixel-r1-09.json` and reply with one short line naming the file and each slide verdict. Write nothing else anywhere.

Deck-wide reading (paths, read the parts you need):
- Storyboard deck header: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 1 to 31; CRAFT PLAN lines 56 to 72.
- BUILD RECONCILIATION: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` from line 340 (the table). Where it disagrees with a dossier, the reconciliation is current: measure the render against the shipped numbers, never the superseded ones.
- Locked copy: `/home/user/alaskaaicarousels/out/2026-12-17/copy.json` (the slides' strings; copy.json wins over a dossier COPY line, e.g. slide 06 body has no Addendum sentence and slide 08 has 4 spec items).
- Machine QA: `/home/user/alaskaaicarousels/out/2026-12-17/render/machine_qa.json` (0 fails, 9 warns; it informs you, it never decides).
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` sections 1 to 5 and 8 (grid, type, colour and gold budget, depth, genuine detail, feed test).
- House rules: no em or en dashes, no emojis, straight quotes, dates as "December 22nd" (ordinal, month first, no year when it is this year), never the words "gap", "matters" or "pattern", "can't" never "cannot".

## Slide 09

- Full render: `/home/user/alaskaaicarousels/out/2026-12-17/render/slide-09.png` (2160 x 2700 device px; design px are half).
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-17/storyboard.md` lines 313 to 339.
- Open qa.py warns for this slide: contact shadow of the closed dividers dL 6.6 at 432 px, under the 8.0 comfort band (reads, barely).
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S9  U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- Rendered 3D (akthree brass dividers): judge protocol step 8 against `/home/user/alaskaaicarousels/knowledge/TECHNIQUE_LIBRARY.md` lines 189 to 230 (#87) and #99 thin-lens focus at line 932.
- No field 11a on this dossier: `encoding_reads` is "n/a".

CRAFT LINES, native crops and feed thumb (scripts/critic_brief.py, printed after the final render; read every tile before cause d, and judge the thumb test on the feed thumb named here):

```
CRAFT LINES, slide 09 (from the storyboard; answer frame_causes against these)
  primary mark-making: PBR render of closed dividers over chart
  largest object, and how the plan models it: the closed brass dividers, akthree PBR brass lying on the phantom segment with a contact shadow
  lower third (field 4a): The bottom band carries the bookend chart's lit relief and whole cable, and the closed brass dividers lying along the dollar scale's phantom segment with a two-part contact shadow on the paper, the compass rose's gold Polaris beside them.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-17/render/crops/slide-09-thumb.png
```


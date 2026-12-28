# Phase 8 step 2, pixel-critic 1 of 5, round 1 (run 2026-12-27, carousel No.146)

You are the `pixel-critic` agent. Review slide(s) 01, 02 and nothing else.
Write your JSON with the Write tool to `/home/user/alaskaaicarousels/out/2026-12-27/pixel/critic-1.json` and reply with one short line naming the file and its headline verdicts.
Two slides: write a JSON ARRAY, one complete object per slide, in the order 01, 02. A slide you could not judge is still an entry with verdict revise.
Do not edit any slide, render or other file. Never spawn agents.

## Read these (paths, read each yourself)
- Deck header, claims index and CRAFT PLAN: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 1 to 86
- BUILD RECONCILIATION (what the build changed from the dossiers; judge the render against these numbers, not the superseded ones): `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` from line 402 to the end
- Doctrine: `/home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md` (sections 2 Typography, 3 Color, 4 Depth, 5 Genuine detail, 8 The feed test)
- Shipped copy record: `/home/user/alaskaaicarousels/out/2026-12-27/copy.json` (`slides[]`, by `n`)
- Machine QA record: `/home/user/alaskaaicarousels/out/2026-12-27/render/machine_qa.json`

## Slide 01

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-01.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 87 to 119
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-01.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S1  U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- Notes for this slide: Machine QA keeps the akthree 'milk shell' warn on 01 (pale sheet body at opacity 0.12, by design per the storyboard recipe): judge whether it washes the land under it.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit PBR render in real perspective (akthree)
  largest object, and how the plan models it: the clear sheet over Southcentral relief, transmission and clearcoat with a specular streak, a lit bevelled flange, its offset cast shadow on lit snow relief and sea-smoke
  lower third (field 4a): The bottom band carries Kodiak Island's snow relief in the defocused foreground (lit northwest ridges at #E6ECEF falling to cool lee #39444D, thin-lens blur growing toward the bottom edge), the sheet's bevelled flange above it as a lit clear lip with a specular line and the flange's offset cast shadow lying on the snow relief two planes down, and sea-smoke with lit tops threading the Kodiak bays, so the lowest third is the frame's nearest and most modelled terrain and it runs off the left, right and bottom edges.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-01-thumb.png
```

## Slide 02

- Full render (2160x2700): `/home/user/alaskaaicarousels/out/2026-12-27/render/slide-02.png`
- Dossier: `/home/user/alaskaaicarousels/out/2026-12-27/storyboard.md` lines 120 to 155
- Slide source (for the script tags and the declared data only): `/home/user/alaskaaicarousels/out/2026-12-27/slides/slide-02.html`
- Field 11a (wordless claim): not stated in this dossier, so `encoding_reads` is n/a.
- Quote-mark census (copy_sync_check.py, by codepoint; trust it over glyph shapes): `S2  U+0027 x2 in archivo; U+0027 x1 in instrument serif; U+0027 x2 in jetbrains mono`
- Notes for this slide: Machine QA WARN for the 02 day ruler: 24 of 60 declared marks carry no more ink than the band texture (4 px pitch at 432 aliasing per the build). Verify at the native crops whether the ticks sit where data-scale declares, and whether ONE TICK, ONE DAY is honest.

CRAFT LINES and native crops (scripts/critic_brief.py, cut from the current render):
```
CRAFT LINES, slide 02 (from the storyboard; answer frame_causes against these)
  primary mark-making: plan oblique relief (#150) of the state DEM
  largest object, and how the plan models it: the whole state's snow relief, lifted ridges lit on the northwest faces with lee to the southeast, the lifted sheet's ruler edge casting a two-part shadow across the relief
  lower third (field 4a): The bottom band carries the sheet's lifted south edge as an engraved clear ruler with 165 day ticks, lit on its top bevel and dark on its lee face, and its two-part cast shadow falling across the plan oblique snow relief of the Alaska Peninsula and Kodiak Island below (contact-tight under the ruler's low corner, soft and offset to the southeast elsewhere), with Gulf sea-smoke graded under it, so the lowest third is the frame's most modelled object and its shadow, running off the right and bottom edges.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-27/render/crops/slide-02-thumb.png
```


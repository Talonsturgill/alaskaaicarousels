# Phase 8 step 2, pixel-critic 4: slide 07, round 1

Run 2026-12-29, No.148. Repo /home/user/alaskaaicarousels. Review ONLY the slides named here, at full size AND at the 432 px thumb.
Read your agent file's procedure and follow it. Default to revise unless genuinely excellent.

## Shared inputs (read these paths; nothing is pasted)
- Deck header and doctrine: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, sections `## Deck header` and `## CRAFT PLAN` (house rules in /home/user/alaskaaicarousels/CLAUDE.md, art doctrine in /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md).
- What the build changed from the plan, and why: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md, section `## BUILD RECONCILIATION` (the knockout mask is drawn on an OffscreenCanvas; it only subtracts, disclosed there).
- The showrunner art notes this build answered: /home/user/alaskaaicarousels/out/2026-12-29/showrunner_notes_art.md. Check each note on your slide is resolved in the pixels.
- Machine QA warns for this render: /home/user/alaskaaicarousels/out/2026-12-29/render/machine_qa.json (warns are context, not verdicts).

## Slide 07
- Render PNG (full size): /home/user/alaskaaicarousels/out/2026-12-29/render/slide-07.png
- Feed thumb (432 px, use this for the thumb test, never a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-thumb.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-29/storyboard.md lines 312 to 345, heading `## SLIDE 07`.
- Copy source of truth: /home/user/alaskaaicarousels/out/2026-12-29/copy.json, slide 07.
- Quote-mark census line (codepoints as rendered; judge these, not the glyph shape): `S7  U+0022 x2 in manrope; U+0027 x2 in jetbrains mono; U+0027 x1 in manrope (drawn slanted)`
- Field 11a (WORDLESS CLAIM): this dossier states none, so `encoding_reads` is not owed; say `n/a` if your schema asks.
- CRAFT LINES and NATIVE CROPS from `scripts/critic_brief.py` (pasted whole; Read every tile before answering cause d):
```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: lit GPU relief render through akthree, a physical chart model
  largest object, and how the plan models it: Kodiak Island from `ak-kodiak-dem` at 6x vertical exaggeration, matte plaster material lit by a raking key at elevation 22 with shadow-mapped lee valleys, aerial fog over the far sea, the near coast defocused
  lower third (field 4a): The bottom band carries the near half of the Kodiak Island relief model rendered in akthree: matte plaster terrain from the z10 DEM at 6x vertical exaggeration lit by a raking key from azimuth 315 at elevation 22, shadow-mapped lee valleys and lit ridge faces, the near coast and its sea-plate waterline grooves defocused by depth of field as they run off the left, right and bottom edges, the gold isoline projected around the coast.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-29/render/crops/slide-07-thumb.png
```
- You must answer `frame_causes` b (largest object best modelled), c (lower third renders what 4a promised) and d (no texture artifacts) for this slide.

## Output
- Write one JSON object per slide to: /home/user/alaskaaicarousels/out/2026-12-29/pixel_review/round1-slide-07.json.
- Your final message returns the JSON object for the slide.
- No em or en dashes and no emojis in any fix text you propose for reader-facing copy.

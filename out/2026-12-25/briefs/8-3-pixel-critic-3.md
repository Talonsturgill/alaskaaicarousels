# Pixel critic 3, run 2026-12-25 (carousel No.144, "The Field Year"), round 2

Assigned slides: 05 06. Return ONE JSON object per slide (an array if two), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-25/reviews/pixel-r2-critic-3.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-25/storyboard.md lines 1-63. The BUILD RECONCILIATION section at the end of the same file (grep '## BUILD RECONCILIATION'): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (the visual standard) and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (2026-12-25 craft refresh: the 160 px silhouette test).
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-25/claims.json. Reader-facing copy record: /home/user/alaskaaicarousels/out/2026-12-25/copy.json.
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-25/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).
- Your round 1 review of these slides: /home/user/alaskaaicarousels/out/2026-12-25/reviews/pixel-r1-critic-3.json. Check every issue you raised there against the new render and say which are fixed and which are not.

Context: this deck is a field year in Fairbanks muskeg, winter to aurora, one panorama across 7 frames. This is round 2 of the pixel loop (rounds share a cap of 5 with the flow rounds and the craft cycle). Between rounds the shared furniture in assets/js/akfieldyear.js was rebuilt at the root, not tweaked: snow mounds, tussocks and hummocks are now per-pixel modelled masses lit by the frame's light (FY.dome, FY.cushion), tree wells are filled hollows (FY.treeWell), the far treeline is one filled silhouette (FY.farBand), and label knockout plates gave way to text halos. Protect what round 1 praised: wedge geometry, headlines, the feed thumbs. No field 11a (wordless claim) is stated in any dossier, so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 05
- What changed since round 1: far band FY.farBand; mid spruces in filled tree wells with skirts; the ice crack is two offset tapered strokes with no glow; hoarfrost stipple falls off from the shore with crystal clusters.
- Full render: /home/user/alaskaaicarousels/out/2026-12-25/render/slide-05.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-25/storyboard.md lines 185-213
- Quote-mark census line (codepoints as rendered; Space Grotesk, Manrope and Bricolage can draw a straight mark slanted, so do not report curly quotes the source never held): S5  U+0027 x1 in bricolage grotesque; U+0027 x1 in fraunces

```
CRAFT LINES, slide 05 (from the storyboard; answer frame_causes against these)
  primary mark-making: transmitted light through new black ice
  largest object, and how the plan models it: the skim-iced muskeg pool, dark transmission graded by depth with trapped bubbles, a radial crack, rimed stems and occlusion rings
  lower third (field 4a): BREATHER, the deck rests here after the doubt and before the card: the bottom band carries the skim-iced muskeg pool, clear black ice with dark transmitted depth, trapped bubbles, a radial crack, rimed sedge stems piercing the ice with occlusion rings and small reflections, a hoarfrosted margin, and the gold hairline lying on the ice, so the rest beat is still a modelled surface. Slide body carries `data-breather`.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-05-thumb.png
```

## Slide 06
- What changed since round 1: card rows lose their knockout plates (text-shadow halos instead, faint fixture reserve only); far band FY.farBand; snow mounds halved, kept off the card, now per-pixel modelled domes (FY.dome) in place of pancakes; postholes rebuilt with varied rotation and aspect, lumpy rims, a lit far lip and soft spoil, toe marks removed. The copy 'forests' is a deliberate trim, not a fault.
- Full render: /home/user/alaskaaicarousels/out/2026-12-25/render/slide-06.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-25/storyboard.md lines 214-248
- Quote-mark census line (codepoints as rendered; Space Grotesk, Manrope and Bricolage can draw a straight mark slanted, so do not report curly quotes the source never held): S6  U+0027 x1 in bricolage grotesque

```
CRAFT LINES, slide 06 (from the storyboard; answer frame_causes against these)
  primary mark-making: carved snow surface with a receding moose trail
  largest object, and how the plan models it: the snowpack and moose trail, postholes with lilac lee shadow inside each, drag marks, the trail receding in perspective over the mid plane
  lower third (field 4a): The bottom band carries the dusk taiga snowpack with the moose trail receding diagonally over the mid plane, deep oval postholes with lilac lee shadow inside each, cloven prints at their bottoms and drag marks between them, snow hummocks overlapping the trail edge and spruce feet in tree wells, so the lowest third is modelled snow carrying depth under the card.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-06-thumb.png
```

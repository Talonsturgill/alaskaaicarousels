# Pixel critic 4, run 2026-12-25 (carousel No.144, "The Field Year"), round 2

Assigned slides: 07. Return ONE JSON object per slide (an array if two), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-25/reviews/pixel-r2-critic-4.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-25/storyboard.md lines 1-63. The BUILD RECONCILIATION section at the end of the same file (grep '## BUILD RECONCILIATION'): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (the visual standard) and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md (2026-12-25 craft refresh: the 160 px silhouette test).
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-25/claims.json. Reader-facing copy record: /home/user/alaskaaicarousels/out/2026-12-25/copy.json.
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-25/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).
- Your round 1 review of these slides: /home/user/alaskaaicarousels/out/2026-12-25/reviews/pixel-r1-critic-4.json. Check every issue you raised there against the new render and say which are fixed and which are not.

Context: this deck is a field year in Fairbanks muskeg, winter to aurora, one panorama across 7 frames. This is round 2 of the pixel loop (rounds share a cap of 5 with the flow rounds and the craft cycle). Between rounds the shared furniture in assets/js/akfieldyear.js was rebuilt at the root, not tweaked: snow mounds, tussocks and hummocks are now per-pixel modelled masses lit by the frame's light (FY.dome, FY.cushion), tree wells are filled hollows (FY.treeWell), the far treeline is one filled silhouette (FY.farBand), and label knockout plates gave way to text halos. Protect what round 1 praised: wedge geometry, headlines, the feed thumbs. No field 11a (wordless claim) is stated in any dossier, so encoding_reads does not apply. House rules: no em or en dashes, straight quotes, ordinal dates, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 07
- What changed since round 1: left tree of the pair shortened to clear the 'p' descender; far band FY.farBand; the pair stand in filled tree wells with a faint green pool; spruce rime is now a thin windward hoar band on bough upper edges (the blurred smear removed); mounds are modelled domes with an aurora rim; hummock crest broken into segments with at most 3 glints; trail lowered under the wedge ray. Wedge untouched.
- Full render: /home/user/alaskaaicarousels/out/2026-12-25/render/slide-07.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-25/storyboard.md lines 249-275
- Quote-mark census line (codepoints as rendered; Space Grotesk, Manrope and Bricolage can draw a straight mark slanted, so do not report curly quotes the source never held): S7 no quote marks

```
CRAFT LINES, slide 07 (from the storyboard; answer frame_causes against these)
  primary mark-making: aurora veil glow with rim-lit silhouettes
  largest object, and how the plan models it: the hoarfrosted spruce pair, silhouettes edged green by the aurora, rime lit from above, tree-well contact shadows on aurora-lit snow
  lower third (field 4a): The bottom band carries aurora-lit taiga snow, hummocks lit faintly green on their upper faces with lilac-black lee, the spruce pair's tree-well hollows with contact shadows, the moose trail arriving from 06 and ending at x 260, and the phantom wedge laid over the snow, so the lowest third is a modelled night ground.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-25/render/crops/slide-07-thumb.png
```

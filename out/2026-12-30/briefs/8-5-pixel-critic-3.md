# Pixel critic 3, run 2026-12-30 (carousel No.149, "The Chain of Custody"), round 2 RE-REVIEW

Assigned slides: 08. Return ONE JSON object per slide (an array of one), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-30/reviews/pixel-r2-critic-3.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header, claims index and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 1-125. Then the BUILD RECONCILIATION section at the end of the same file (line 433 on, updated this round): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Your slide's round 1 review, for the findings this round must verify: /home/user/alaskaaicarousels/out/2026-12-30/reviews/pixel-r1-critic-*.json (find your slide numbers in them).
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-30/claims.json. Copy record: /home/user/alaskaaicarousels/out/2026-12-30/copy.json (shipped strings also in /home/user/alaskaaicarousels/out/2026-12-30/slides/_shared/COPY_FINAL.md).
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-30/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).

Context: two worlds joined by one twine, the silty Cook Inlet water (01, 04, 05, 08, 09) and the state's oil and gas desk (02, 03, 06, 07). This is pixel round 2, a re-review of a fresh full-deck render after the round 1 fixes; rounds share a cap of 5 with the flow rounds and the craft cycle, and review spend is near the owner's ten percent, so this is likely the last pixel round: mark only genuine defects major, and say plainly which round 1 majors are now fixed. No dossier states field 11a, so encoding_reads does not apply. Fact limit: nothing in copy or art says or draws DNR weighing, judging, rejecting or reviewing the beluga paper itself. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 08
- Notes: Synthesis, pulled wide in the water: watch the next finding; the declared darkest frame (water world).
- Round 1 majors and what the fix runner CLAIMS fixed: (a) visible AKPOST.reserve field behind the text -> type reserve painted from the ground; (b) floor goes fog to full contrast in 25 px -> seamless horizon, silt crests across the view, depth-aware mask; (c) near floor upscale blur -> faster, sharper floor textures; (d) dark gold halo disc behind the float -> clearcoat float with a glaze (verify the disc is gone); (e) ghost beluga illegible -> moved to (830, 712), 10.5 m out; (f) darkest-frame doubt -> mean L* 24.1, measured darkest of nine. Body trimmed to 34 words (the 'among them' clause cut, claim S01-C10 dropped from 08), last line 'be reviewed.'.
- Full render: /home/user/alaskaaicarousels/out/2026-12-30/render/slide-08.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 369-399
- Quote-mark census line (codepoints as rendered; Bricolage, Instrument Serif and JetBrains Mono can draw a straight mark slanted, so do not report curly quotes the source never held): S8  U+0027 x2 in jetbrains mono

```
CRAFT LINES, slide 08 (from the storyboard; answer frame_causes against these)
  primary mark-making: raymarched SDF floor ripples in deep silt fog
  largest object, and how the plan models it: the rippled silt floor running to the right, SDF ripples lit from above with their lee troughs in shade, fading to the fog by 12 m, the mooring small and silhouetted at 48 percent contrast on the left third
  lower third (field 4a): The bottom band carries the rippled silt floor at full modelled depth, SDF ripples lit from above with their crests #8A7D68 and lee troughs #4B4237 near the camera, receding into exp2 fog, the twine running along the silt from the left edge to the anchor and off right at y 1120.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-08-thumb.png
```

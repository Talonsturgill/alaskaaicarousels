# Pixel critic 1, run 2026-12-30 (carousel No.149, "The Chain of Custody"), round 2 RE-REVIEW

Assigned slides: 01 04. Return ONE JSON object per slide (an array of two), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-30/reviews/pixel-r2-critic-1.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header, claims index and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 1-125. Then the BUILD RECONCILIATION section at the end of the same file (line 433 on, updated this round): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Your slide's round 1 review, for the findings this round must verify: /home/user/alaskaaicarousels/out/2026-12-30/reviews/pixel-r1-critic-*.json (find your slide numbers in them).
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-30/claims.json. Copy record: /home/user/alaskaaicarousels/out/2026-12-30/copy.json (shipped strings also in /home/user/alaskaaicarousels/out/2026-12-30/slides/_shared/COPY_FINAL.md).
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-30/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).

Context: two worlds joined by one twine, the silty Cook Inlet water (01, 04, 05, 08, 09) and the state's oil and gas desk (02, 03, 06, 07). This is pixel round 2, a re-review of a fresh full-deck render after the round 1 fixes; rounds share a cap of 5 with the flow rounds and the craft cycle, and review spend is near the owner's ten percent, so this is likely the last pixel round: mark only genuine defects major, and say plainly which round 1 majors are now fixed. No dossier states field 11a, so encoding_reads does not apply. Fact limit: nothing in copy or art says or draws DNR weighing, judging, rejecting or reviewing the beluga paper itself. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 01
- Notes: Cover, hero, the masterful depth frame (water world, assets/js/akchain.js).
- Round 1 majors and what the fix runner CLAIMS fixed (verify each against the pixels, do not take it on trust): (a) beluga depth cue lost -> beluga moved to 7.2 m at x 1.2, yaw 0.38, roll 1.0, belugaLive AA, fog #39322A; (b) flukes not cut by the right edge -> now cut by the right edge, mooring crosses the tail stock; (c) anchor had no contact pool -> bedded with an AO pool and a silted cap; (d) ripple floor full strength to the footer -> floor shaded 0.64 with a far fade into the measured fog colour, silt crests across the view, eight stones and shells; (e) twine across the tag lettering -> tag at 0.40 m on the chain with the twine behind it, exit right at y 1080; (f) kicker worst-point contrast 3.9 -> not claimed; check machine_qa. Mean L* 26.7.
- Full render: /home/user/alaskaaicarousels/out/2026-12-30/render/slide-01.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 126-160
- Quote-mark census line (codepoints as rendered; Bricolage, Instrument Serif and JetBrains Mono can draw a straight mark slanted, so do not report curly quotes the source never held): S1  U+0027 x2 in jetbrains mono

```
CRAFT LINES, slide 01 (from the storyboard; answer frame_causes against these)
  primary mark-making: raymarched SDF beluga in exp2 silt fog, with a PBR mooring
  largest object, and how the plan models it: the hydrophone mooring standing full height on the right third, PBR stainless and anodised parts with a lit upper-left face, a lee on the right, the clump anchor bedded in rippled silt with a contact pool, the beluga behind it at 35 percent contrast in the turbid falloff
  lower third (field 4a): The bottom band carries the rippled silt floor in modelled light, graded from lit #8A7D68 crests to #4B4237 troughs near the camera and swallowed by exp2 fog toward y 886, with the clump anchor half bedded at the mooring's foot casting a contact pool, the chain's lit links rising from it, the manila tag tied to the chain and the twine leaving right at y 1080.
  masterful depth frame: YES, the deck's depth is earned here
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-01-thumb.png
```

## Slide 04
- Notes: The turn: card six describes deep learning built to hear belugas (water world, macro).
- Round 1 majors and what the fix runner CLAIMS fixed: (a) flat mustard float -> glazed gold with clearcoat and a warm bounce on the collar; (b) bars read as olive paint -> strip-lit environment for brushed stainless; (c) dead-straight twine -> sag to the knot plus a two-turn wrap, and since round 2 it enters at y 1136 to meet slide 03's exit (03 leaves at 1136); (d) tag covering the shackle -> tag hung right of the axis inside a clip box, about x 798 to 1080, y 1075 to 1245; (e) illustration note on light floor -> footer band with the tag cut out; (f) faint horizon seam behind the body -> depth-aware mask and silt crests. Still open by the runner's own note: mean L* 29.2 (target 28), tag legends sit outside the 80 px safe zone (warn), collar screen-light warn at y 87. Ripple floor is on 01, 04 and 08 only.
- Full render: /home/user/alaskaaicarousels/out/2026-12-30/render/slide-04.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 230-265
- Quote-mark census line (codepoints as rendered; Bricolage, Instrument Serif and JetBrains Mono can draw a straight mark slanted, so do not report curly quotes the source never held): S4  U+0027 x1 in bricolage grotesque; U+0027 x2 in jetbrains mono

```
CRAFT LINES, slide 04 (from the storyboard; answer frame_causes against these)
  primary mark-making: PBR macro of the hydrophone cage
  largest object, and how the plan models it: the stainless cage and potted sensor at 60 percent of frame height, brushed steel bars with specular streaks on the lit side and a dark lee, the cable gland and shackle in sharp detail, the float's gold cap catching the upper light
  lower third (field 4a): The bottom band carries the cage's lower bars and hoop, the lit stainless shackle and swivel, the anodised release's top cap with its specular rim, and the manila citation tag with its author ticks hanging in the fog, all PBR at full detail, with the twine under tension on the line below the shackle.
  masterful depth frame: no
  native crops, 100 percent (Read every tile before answering cause d; regions in design px):
    x 0 to 540, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r1c1.png
    x 540 to 1080, y 0 to 450: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r1c2.png
    x 0 to 540, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r2c1.png
    x 540 to 1080, y 450 to 900: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r2c2.png
    x 0 to 540, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r3c1.png
    x 540 to 1080, y 900 to 1350: /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-r3c2.png
  feed thumb, 432 x 540 px, the size a reader scrolls past (Read it for the THUMB TEST; never judge the feed read from a downscale): /home/user/alaskaaicarousels/out/2026-12-30/render/crops/slide-04-thumb.png
```

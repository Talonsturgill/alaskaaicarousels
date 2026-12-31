# Pixel critic 1, run 2026-12-30 (carousel No.149, "The Chain of Custody"), round 1

Assigned slides: 01 04. Return ONE JSON object per slide (an array of two), each with its own "slide" number.
Write your JSON to /home/user/alaskaaicarousels/out/2026-12-30/reviews/pixel-r1-critic-1.json with the Write tool, then reply with one short line naming the file and each slide's verdict.

Read, in this order:
- Your contract: /home/user/alaskaaicarousels/.claude/agents/pixel-critic.md (you already run under it).
- Deck header, claims index and CRAFT PLAN: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 1-124. Then the BUILD RECONCILIATION section at the end of the same file (line 431 on): judge the render against the reconciled numbers, never against superseded dossier numbers.
- Doctrine: /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md (the visual standard) and the newest entries of /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md.
- Claims, for any number or name you read on a slide: /home/user/alaskaaicarousels/out/2026-12-30/claims.json. Reader-facing copy record: /home/user/alaskaaicarousels/out/2026-12-30/copy.json (slides[] strings; the shipped strings are also in /home/user/alaskaaicarousels/out/2026-12-30/slides/_shared/COPY_FINAL.md).
- Machine QA for this render: /home/user/alaskaaicarousels/out/2026-12-30/render/machine_qa.json (WARN, 0 fails; read the warns for your slides).

Context: two worlds joined by one twine, the silty Cook Inlet water (01, 04, 05, 08, 09, shared module assets/js/akchain.js) and the state's oil and gas desk (02, 03, 06, 07, assets/js/akcustody.js). This is round 1 of the pixel loop (rounds share a cap of 5 with the flow rounds and the craft cycle). No dossier states field 11a (wordless claim), so encoding_reads does not apply. Fact limit from the storyboard: nothing in copy or art says or draws DNR weighing, judging, rejecting or reviewing the beluga paper itself. House rules: no em or en dashes, straight quotes, ordinal dates with the year dropped when it is this year, no 'gap', 'matters' or 'pattern', 'can't' never 'cannot'.

## Slide 01
- Notes: Cover, hero, the masterful depth frame. Build notes: belugaLive() shader (eye, mouth line, blowhole, caustics, silt bounce, exp2 fog), recorder with anodised housing, end caps, bolts and label band. The builders named as still weak: the flukes read as a thin blade (edge-on), the anchor's top face is plain. Machine warn: kicker worst-point contrast 3.9.
- Full render: /home/user/alaskaaicarousels/out/2026-12-30/render/slide-01.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 125-159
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
- Notes: The turn: card six describes deep learning. Potted sensor was a dark blob in the first build; label moved clear of the tag; note breaks after "MOORING," with an authored <br>. Machine warn: floor edge on a hidden pass.
- Full render: /home/user/alaskaaicarousels/out/2026-12-30/render/slide-04.png
- Dossier: /home/user/alaskaaicarousels/out/2026-12-30/storyboard.md lines 229-264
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

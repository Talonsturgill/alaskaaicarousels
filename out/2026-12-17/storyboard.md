# STORYBOARD, No.140, 2026-12-17. "The Corrected Chart"

## Deck header

- **Thesis.** CIPLink's 35-mile Cook Inlet cable is specified and its prequalification answers are due December 22nd, while $142.3 million of AEA's matching share has no source and the governor's December 15th capital list carries no line for it.
- **PDF title (56 chars).** `CIPLink is out to bid with $142.3 million still unfunded`
- **Arc.** 01 hook, the number and the empty list line, over a chart whose cable is whole and whose dollar scale is not. 02 pays: the $413 million budget at hero scale, federal, secured, to be found. 03 the water (3 to 6 knots, survey data due around April 2027). 04 the rule on the water (Susitna shutdown north of the project, none in the project area), so the sea allows the work. 05 the correction slip: December 15th list, two AEA lines, no CIPLink line; temperature turns. 06 the turn: AEA won't wait, the course is plotted anyway (December 17th, December 22nd, 2027). 07 breather on the widest chart. 08 keepable cartouche. 09 single ask, which money carries $142.3 million. Temperature: calm and factual 01 to 04, tightens on 05, drives on 06, rests 07, closes on a choice.
- **Slide count rationale.** 9. One dataset (five numbers) and one place; 02 pays the money at once, three frames give the place its real constraints, two frames carry the new development (list and procurement), one rest, one keepable, one ask. A tenth frame would repeat the chart without a new fact.
- **Continuity system.** Two devices. (1) CAMERA over one chart: same Mercator projection, same light (north-window key, az 315, el 50), same seed 20261217, same cable geometry on every frame; a 120 x 96 px locator inset (aklocator.js) in the upper-right margin shows each viewport's box on the full chart. (2) EDGE-TEASE: one true chart feature is cut by the right edge on 01 to 08 and is the next frame's subject. Fixed reference, not a motif: the DOLLAR SCALE in the lower margin, identical geometry on 01, 03 to 07 and 09, hero size on 02 and 08. Nothing changes state.

| slide | viewport | centre | scale (px per statute mile) [design] | window | edge-tease out |
|---|---|---|---|---|---|
| 01 | A | 60.90N 151.20W | 13 | x 0 to 1080, y 600 to 1160 | flood arrow cut at right edge, y 840 |
| 02 | B | 60.85N 151.15W | 10 | x 0 to 1080, y 760 to 1160 | flood arrow, larger, right edge |
| 03 | C | 60.92N 151.22W | 30 | bleeds off left edge, x 0 to 1080, y 520 to 1160 | soft Susitna hatch enters top-right |
| 04 | D | 61.22N 150.85W | 14 | x 420 to 1080, y 96 to 1160 (side column) | paper slip corner pokes in right edge, y 1000 |
| 05 | B | 60.85N 151.15W | 10 | x 0 to 1080, y 560 to 1160, slip pasted on it | black course line leaves right edge, y 920 |
| 06 | E | 60.70N 151.35W | 12 | x 0 to 1080, y 520 to 1160 | course line runs off right edge into open water |
| 07 | F | 60.85N 151.00W | 6 | full bleed, x 0 to 1080, y 0 to 1350 | cartouche card corner enters bottom-right |
| 08 | B muted | 60.85N 151.15W | 10 | x 0 to 1080, y 0 to 1350 under the card | brass divider point enters right edge, y 1180 |
| 09 | A | 60.90N 151.20W | 13 | x 0 to 1080, y 600 to 1160 | none, the deck ends |

- **Variety ledger check (ledger/artwork.json).** Hero structure last 4: No.136 one-take pull back from an EM camera dome, No.137 solstice rake letterpress relief, No.138 the lifted parcel (DEM specimen slab), No.139 the suspended leaf (vellum over black glass). This deck: NEW "The Corrected Chart", a printed NOAA-style nautical chart sheet drawn in code with a pasted correction slip and rendered brass dividers, on a light chart-buff ground. No.138's DEM was a lifted 3D slab on night; here the DEM is flat plan-oblique chart relief on paper. Atmosphere last 3: solstice rake, sky-model twilight, cold transmitted light; this deck: NEW chart-table daylight, a high soft north-window key with paper bounce. Continuity last 2: survey lath in changing states, the leaf's lift in changing states; this deck: camera over one chart plus edge-tease, no object changes state. Hook last 3: the open window, the shrink to zero, the sentence and its raw material; this deck: "the measured hole", a big number laid against its own scale. Palette last 3: solstice slate, muskeg twilight to polar night, night vellum (all dark night grounds); this deck: NEW "four plates on chart buff", light and warm. Type last 2: Archivo wdth 75 + Archivo + JBM 500; Fraunces opsz 144 + Manrope + JBM 400; this deck: Instrument Serif + Bricolage Grotesque (variable axes) + JetBrains Mono 400.
- **Light deck allowance.** brand.yaml: a light deck is a deliberate variance-dial-5 move, at most once per 8 runs. No.132 to No.139 (the last 8 entries) are all dark grounds, and no light ground since at least No.128. Allowance open, taken.
- **Variance dials.** design_variance 5 (the light ground and a printed chart sheet are the furthest move from the dark-arctic house centre in 12 runs), visual_density 3 (a chart is busy by nature, so every frame keeps a measured paper margin for type), type_temperature 4 (a warm serif with a characterful humanist grotesque, after four runs at 2).
- **Palette.** Margin paper #F4EFE3; deep water #FBF9F3; mid water tint #DDEDF3; shoal tint #C4E0EC; land buff #EADBB0; relief lit #F3E8C6; relief lee #B89F6E; contours #9C7A4E; chart magenta #A81F7D (the cable and its symbols only); ink #1C2531; pencil phantom #8A8D91; sepia markup #7A5A3A (the revision cloud only); fixture grey #8B8577; flag gold #FFC72C, always cased 2 px #1C2531, drawn after AKPOST.grade or held with AKPOST.holdInk, never text. Gold means "on paper and certain": the secured segment of the dollar scale, the Polaris at the north of the compass rose, the two AEA lines on 05, the December 22nd fix on 06. Nowhere else.
- **Type system.** Display Instrument Serif 400, tracking -2%. Support Bricolage Grotesque variable: body opsz 14 wdth 100 wght 400 34 px leading 1.34; toponyms caps opsz 12 wdth 75 wght 600 20 to 22 px tracking +8%. Water names only in Instrument Serif Italic (hydrography is set in italic). JetBrains Mono 400 for counter, chart notes, scale labels, fixes, coordinates and the site fixture. Three sizes a slide at most.
- **Fixtures on every frame.** `alaskaaihq.com` JetBrains Mono 18 px #8B8577 at x 80, baseline 1296, data-decorative; counter `NN / 09` mono 18 px #8B8577 right-aligned to x 1000, baseline 1296; coordinates footer from gazetteer Beluga via geo_check (mono 16 px #8B8577, centred, baseline 1296); the gold Polaris on the compass rose. The close prints no source note.
- **THE DOLLAR SCALE (fixed reference).** A straight horizontal bar printed in the chart's lower margin like a graphic scale, never on water and never along the cable. Standard: x 120 to 960 (840 px = $413 million, 2.034 px per $1 million [design]), y 1184 to 1200, ink outline 1.25 px. Federal 420 px solid ink #1C2531 (x 120 to 540); secured 130.6 px gold #FFC72C cased (x 540 to 670.6); to be found 289.4 px phantom: paper interior, outline in #8A8D91 dash `30 5 6 5 6 5` [design] (x 670.6 to 960). Hero size on 02 and 08: x 80 to 1000 (920 px, 2.228 px per $1 million [design]): 460 / 143 / 317 px, height 44 px. Legend tag left of the bar, mono 14 px caps `DOLLAR SCALE`.
- **Route honesty.** The cable is one smooth schematic polyline between an unnamed west-shore point near Beluga and an unnamed Kenai-shore point, bowed so its arc length at each viewport's Mercator scale is 35.0 statute miles (`data-scale`). Drawn whole on every frame as the Chart No.1 submarine cable symbol (magenta wavy line, 2.5 px, wavelength 18 px, amplitude 3 px). Chart note `SCHEMATIC ROUTE, NOT AS SURVEYED` mono 14 px on 01, 02, 03, 06, 09. No landfall town is printed. No "pair": claims say HVDC cables with no count.

## Claims index

| claim | slides |
|---|---|
| C43 Addendum 04, December 17th | 06 |
| C44 answers due December 22nd, 2 p.m. | 02, 06 |
| C45 later RFP only to qualified offerors | 06 |
| C46 budget about $413 million | 02, 08 |
| C47 $206.5 million GRIP award and equal non-federal share | 02, 08 |
| C48 $64.2 million secured | 02, 08 |
| C49 $142.3 million to be found | 01, 02, 08, 09 |
| C50 the four options AEA lists | 05, 09 |
| C51 won't defer procurement, factory capacity 2027 | 06 |
| C52 tides 3 to 6 knots | 03, 07 |
| C53 Susitna zone shutdown April 15th to November 15th, none in project area | 04 |
| C54 48-fiber cable beside the HVDC cables | 08 |
| C55 three procurement packages | 08 |
| C56 survey data with cable bids around April 2027 | 03, 06 |
| C57 converter design proposals due January 28th, 2027 | 08 |
| C58 100 MW, designed for 200 MW | 08 |
| C59 35-mile cable, converter stations near Beluga and Soldotna | 02, 07, 08 |
| C60 in service June 2032 scheduled | 06 |
| C61 December 15th capital list, two AEA lines, no CIPLink line | 01, 05 |

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | PBR render of brass dividers with chart relief beneath | the open brass dividers, akthree PBR brass with a lit hinge, steel points and a two-part contact shadow on the paper |
| 02 | engraved chart linework with contour accents | the upper inlet chart window, plan-oblique relief with Lambert shading and 100 m contours in the land buff |
| 03 | streamline flow field over tinted water | the mid-crossing water body, graded depth tint bands with feathered current arrows and a lit relief shoreline |
| 04 | hachure relief of Mount Susitna | the Mount Susitna massif, hachured relief from the DEM with lit face and lee toned #F3E8C6 to #B89F6E |
| 05 | paste-up paper collage with revision cloud | the correction slip, deckle paper with a lifted corner, two-part cast shadow and paper tooth texture |
| 06 | drafted course plot over chart | the course line and its fixes, inked plot over relief with a soft contact shadow under the parallel rule |
| 07 | hillshade terrain with aerial haze | the Chigmit foothills and Kenai lowlands, DEM hillshade with aerial haze fading the far shore |
| 08 | typographic cartouche with an engraved fibre section | the cartouche card, paper plate with a contact shadow and a graded seam where it sits into the chart |
| 09 | PBR render of closed dividers over chart | the closed brass dividers, akthree PBR brass lying on the phantom segment with a contact shadow |

Masterful depth frame: 01, rendered PBR brass dividers standing on their points over plan-oblique chart relief, with a two-part contact shadow on lit paper and thin-lens focus fall-off at the hinge, so three planes (relief, paper, instrument) read in true depth.
Tonal arc: light throughout as a chart sheet, values deepen to the darkest frame on 04 (the Susitna massif in lee and the restricted hatch), lift through 05 and 06, the brightest highest key on 08 (the white cartouche card), and settle mid-light on 09.

## SLIDE 01 COVER

1. **Beat.** Hook. Plants the loop: a whole cable on the chart, but a third of the dollar scale is empty. What is missing, and why?
2. **COPY**
- display `$142.3 million unfunded.` (C49), 24 chars, broken `$142.3 million` / `unfunded.`
- sub `The December 15th capital list carries no CIPLink line.` (C61), 55 chars
- chart note `SCHEMATIC ROUTE, NOT AS SURVEYED`
- scale legend `DOLLAR SCALE`
- counter `01 / 09`, fixture `alaskaaihq.com`
- Cover word count 12 (display 3, sub 9).
3. **Reader takeaway.** CIPLink is $142.3 million short and the new capital list doesn't fund it.
4. **Layout map.** Paper margin columns 1 to 11, rows 1 to 5 (y 96 to 560) holds the type: display rows 1 to 3, sub row 4. Chart window full width, y 600 to 1160. Focal point the gold-to-phantom junction of the dollar scale at (670, 1192), reached by the dividers' open points. Eye path display, then dividers, then phantom segment. Quiet text field x 80 to 1000, y 96 to 560, L* std 1.2 or less, grain tile only. No grid violation.
4a. **Lower-third treatment.** The bottom band carries the modelled mass of the frame: the Kenai lowland plan-oblique relief with Lambert shading under the chart, the rendered brass dividers standing on their points across the dollar scale with a two-part contact shadow on lit paper, and the scale's phantom segment as an empty paper trough beside the gold.
5. **Depth plan.** Paper ground with grain tile, chart water tints, land relief (plan-oblique, akrelief.js, light az 315 el 50), contours, cable symbol, dollar scale, dividers (akthree on an alpha canvas with a shadow catcher), type, grain. Cues: occlusion (dividers over scale), cast and contact shadow, scale (dividers near, chart far), thin-lens DOF at the hinge, relief shading. Camera for the dividers: perspective fov 28, position (0, 7.2, 8.4) looking at (0, 0, 0.2); hinge at world (0, 0.9, 0) projects to screen y about 1010; points at world (-2.1, 0, 0) and (1.05, 0, 0) land on x 540 and x 670 at y 1192 (computed by projection after load, asserted with __akAssert within 4 px).
6. **Continuity device state.** Viewport A. Locator box on the upper inlet. Dollar scale at standard size. Edge-tease: a feathered flood arrow cut by the right edge at y 840.
7. **Technique stack.** akgeo Mercator, akrelief plan-oblique relief from ak-cookinlet-dem (sampleCubic, vertical exaggeration 1.6 [design], Lambert multiply over #EADBB0), contours every 100 m [design] in #9C7A4E 0.6 px; water tint bands by DEM depth, unlabelled, no soundings; cable symbol as above; akthree dividers (lathe hinge 24 segments, tapered extruded legs, steel points, MeshPhysicalMaterial brass #B08D57 metalness 1 roughness 0.32, key az 315 el 50 plus hemisphere fill), shadow catcher opacity 0.35; AKPOST.grade light preset (pivot 0.45, lift #2A2620 4%, gain #F2EEE6), IGN dither on, grain tile strength 40; gold drawn after the grade. Seed 20261217.
8. **Data-in-art mapping.** Dollar scale segments 420 / 130.6 / 289.4 px for $206.5 / $64.2 / $142.3 million of $413 million (C46 to C49). Divider points span exactly the funded part, $0 to the secured end. Cable arc length 35 statute miles at 13 px a mile (C59).
9. **Palette.** Ink #1C2531 on #F4EFE3, about 14:1; sub same; gold cased on the scale and the Polaris only; magenta on the cable only.
10. **Type spec.** Display Instrument Serif 400, fit-to-box binary search 120 to 156 px in 920 x 300, leading 0.96, tracking -2%. Sub Bricolage Grotesque opsz 14 wdth 100 wght 450, 40 px, leading 1.25, max width 900 px, 2 lines. Mono notes 14 px caps tracking +8%.
11. **Iconography/anchor spec.** The chart (Mercator, centre 60.90N 151.20W), labels from the gazetteer only: Beluga, Tyonek, Nikiski, Kenai, Kalgin Island, Cook Inlet (italic). Compass rose 120 px at (930, 700) with the gold Polaris. Dividers about 520 px long.
11a. **Wordless claim.** The line is fully drawn, the money is not all found: cable `[120,640,900,420]` against the phantom segment `[670,1176,290,32]`.
12. **Reference intent.** A NOAA chart on a navigator's table, Swiss editorial poster type.
13. **Risk flags.** Gold invisible on buff (cased, after grade). Dividers reading as a toy (PBR, real contact). Chart busy under type (type in the margin only). Display width (fit-to-box).
14. **Acceptance checklist.**
- [ ] cable drawn whole, uniform magenta, no partition and no phantom on it
- [ ] the phantom appears only on the dollar scale
- [ ] divider points land on the scale's start and the gold-to-phantom junction
- [ ] contact shadow under both points reads at 432 px
- [ ] quiet field std 1.2 or less, no chart ink within 24 px of type
- [ ] gold only on the secured segment and the Polaris

## SLIDE 02

1. **Beat.** Pays the hook: the whole budget, who pays what. Inherits "what is missing", plants "the money is one problem, what is the water".
2. **COPY**
- headline `CIPLink's budget is about $413 million.` (C46)
- body `A $206.5 million DOE grant needs an equal match. AEA has secured $64.2 million of it through state appropriations and AEA bonds. The other $142.3 million is still to be found. Cable makers answer AEA by December 22nd.` (C47, C48, C49, C44)
- scale call 1 `$206.5 MILLION DOE GRIP AWARD` (C47)
- scale call 2 `$64.2 MILLION SECURED` (C48)
- scale call 3 `$142.3 MILLION TO BE FOUND` (C49)
- station callouts `CONVERTER STATION NEAR BELUGA`, `CONVERTER STATION NEAR SOLDOTNA` (C59)
- chart note `SCHEMATIC ROUTE, NOT AS SURVEYED`
- counter `02 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** $413 million, half federal, $64.2 million found, $142.3 million not.
4. **Layout map.** Headline columns 1 to 10 rows 1 to 2 (y 96 to 260). Body columns 1 to 10 rows 3 to 5 (y 290 to 520). Hero dollar scale x 80 to 1000 at y 600 to 644 with calls above and below (y 560 to 720). Chart window y 760 to 1160. Focal point the phantom segment at (842, 622). Quiet text field x 80 to 1000, y 96 to 520, std 1.2 or less.
4a. **Lower-third treatment.** The bottom band carries the pulled-back chart: the Beluga shore and Kenai lowland plan-oblique relief with Lambert shading and contours, the whole magenta cable crossing the tinted water, and the two converter station symbols with leader lines to their callouts, all modelled in tone, not a flat band.
5. **Depth plan.** Paper, water tints, relief, contours, cable, station symbols, dollar scale printed on the margin, type. Cues: relief shading, overlap of the scale over the chart neatline, aerial lightening of the far relief (mix 12% toward #F4EFE3 by distance from the frame centre [design]), cased shadows on the scale (1 px offset).
6. **Continuity device state.** Viewport B. Hero dollar scale. Edge-tease: a larger flood arrow cut by the right edge at y 900.
7. **Technique stack.** As 01 for chart layers; no dividers. Dimension calls (#73) with 3:1 filled arrowheads, extension lines 0.8 px ink; leaders (#72) end on the station symbols. Seed 20261217.
8. **Data-in-art mapping.** Hero scale 460 / 143 / 317 px (C46 to C49). Cable 35 miles at 10 px a mile (C59).
9. **Palette.** Ink on paper 14:1; scale call 3 in ink, never gold; magenta cable and station symbols.
10. **Type spec.** Headline Instrument Serif 400, 76 px, leading 1.02, width 920, 1 to 2 lines. Body Bricolage Grotesque 34 px, leading 1.34, width 920, 5 lines max (check line count against y 520 after fonts.ready). Calls JetBrains Mono 16 px caps.
11. **Iconography/anchor spec.** Chart Mercator centre 60.85N 151.15W; labels Beluga, Tyonek, Nikiski, Kenai, Soldotna, Cook Inlet. Station symbols 14 px squares in magenta outline.
12. **Reference intent.** A survey sheet's title margin, FT graphics desk restraint.
13. **Risk flags.** Body length against the scale (5 lines at 46 px = 230 px, ends by y 520). Calls collide with the scale (calls 1 and 2 above, call 3 below).
14. **Acceptance checklist.**
- [ ] three scale calls legible at thumb, none overlapping
- [ ] cable whole, the money only on the scale
- [ ] body ends above y 520
- [ ] station callouts carry "near", no landfall town printed
- [ ] right-edge flood arrow cut cleanly

## SLIDE 03

1. **Beat.** The water: the physical constraint every bidder designs for. Inherits "what is the water", plants "where can't crews work".
2. **COPY**
- headline `The tide here runs 3 to 6 knots.` (C52)
- body `That's AEA's figure for the project area, with higher local peaks possible. AEA expects to release its marine survey data with the cable supply bid request around April 2027.` (C52, C56)
- arrow labels `3 TO 6 KN` (C52)
- chart note `SCHEMATIC ROUTE, NOT AS SURVEYED`
- counter `03 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** The cable crosses a 3 to 6 knot tide.
4. **Layout map.** Headline columns 1 to 10 rows 1 to 2, body rows 2 to 4 (y 96 to 500). Window bleeds off the left edge (the slide's single grid violation, art only), y 520 to 1160. Focal point the strongest flood arrow at (700, 820). Quiet text field x 80 to 1000, y 96 to 500, std 1.2 or less.
4a. **Lower-third treatment.** The bottom band carries the inlet's west-shore lit relief and the graded water tint bands deepening toward the channel, with a streamline field drawn over the water and the cable symbol crossing it, so the lower third is the densest modelled tone on the frame.
5. **Depth plan.** Paper, graded water bands, streamlines (alpha 0.55), current arrows, cable, relief shore, type. Cues: overlap (arrows over streamlines over tint), graded tint as depth, relief shading on the shore, streamline alpha falling off with distance from the arrows.
6. **Continuity device state.** Viewport C, 30 px a mile, mid-crossing. Edge-tease: the soft Susitna restricted hatch enters at the top-right of the window.
7. **Technique stack.** Streamline flow field (one stroke() a line, #126): 420 lines [design], seeded 20261217 + 3, step 2 px, curl of a low fbm (2 octaves, freq 0.004) biased up-inlet, 1 px #1C2531 at alpha 0.5; punched out of every label box (AKENGRAVE.punchReserves). NOAA Chart No.1 arrows: flood feathered pointing up-inlet, ebb plain pointing down-inlet, 3 each. Relief as 01.
8. **Data-in-art mapping.** Streamline trail length 12 px a knot [design], each line's speed bounded to 3 to 6 knots, so trails 36 to 72 px (C52). Arrangement illustrative and seeded, stated in aggregates.json. Arrows carry the range only.
9. **Palette.** Water #FBF9F3 to #DDEDF3 to #C4E0EC; streamlines ink at alpha 0.5; text ink on paper 14:1.
10. **Type spec.** Headline Instrument Serif 84 px, 1 line, width 920. Body Bricolage 34 px leading 1.34, width 900, 4 lines. Arrow labels mono 16 px caps.
11. **Iconography/anchor spec.** Labels Tyonek, Nikiski, East Foreland, Cook Inlet (italic). Arrows 64 px long.
12. **Reference intent.** NOAA tidal current chart, Bernhard Jenny flow maps.
13. **Risk flags.** Streamlines busy under labels (punched reserves). Bleed edge reading as an error (the relief runs off cleanly, no neatline on the left).
14. **Acceptance checklist.**
- [ ] flood feathered, ebb plain, directions up and down the inlet
- [ ] no streamline inside any label box or the text field
- [ ] trails visibly vary in length within the 36 to 72 px band
- [ ] cable whole and magenta
- [ ] hatch tease at top-right

## SLIDE 04

1. **Beat.** The rule on the water: north of the project a shutdown, in the project area none. Inherits "where can't crews work", plants "so the sea allows the work, does the money".
2. **COPY**
- headline `Up-inlet, the Susitna zone shuts down April 15th to November 15th.` (C53)
- body `AEA says the cable's own project area has no known exclusion window. So the water allows the work. The money is the open question.` (C53)
- hatch callout `SUSITNA EXCLUSION ZONE, NORTH OF THE PROJECT AREA` (C53)
- counter `04 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** Seasons close water north of the cable, not the cable's own area.
4. **Layout map.** Text in a left margin column x 80 to 400, y 96 to 1180 (the one frame not bottom-weighted). Window x 420 to 1080, y 96 to 1160. Focal point the Mount Susitna massif at (760, 420). Quiet text field x 80 to 400, y 96 to 1180, std 1.5 or less.
4a. **Lower-third treatment.** The bottom band carries the Beluga shore and the upper inlet's water tints with the unhatched project area around the cable, lit relief on the west-shore lowland, and the dollar scale below the neatline, so the modelled chart runs the full height of the window.
5. **Depth plan.** Paper, water tints, hachured massif (akhachure), restricted hatch (feathered, no hard boundary), cable, labels, text column. Cues: hachure density as slope, lit face and lee tone, hatch alpha fading at its south edge, overlap of the callout leader over the hatch.
6. **Continuity device state.** Viewport D north. Edge-tease: the deckle corner of a paper slip pokes in from the right edge at y 1000.
7. **Technique stack.** akhachure ranks from the DEM height function (rank spacing 6 px [design], length by slope), toned by Lambert light az 315 el 50 from #F3E8C6 to #B89F6E. Restricted-area hatch #A81F7D 0.8 px at 45 degrees, 10 px pitch [design], feathered over 60 px at the south edge. Leader callout, not a toponym (marked annotation for geo_check).
8. **Data-in-art mapping.** Hatch only north of the crossing, the project area left unhatched, both halves of C53 drawn.
9. **Palette.** Darkest frame of the deck (lee #B89F6E, hatch magenta); ink on paper 14:1.
10. **Type spec.** Headline Instrument Serif 64 px, leading 1.04, width 320, 5 lines. Body Bricolage 30 px, leading 1.36, width 320. Callout mono 14 px caps.
11. **Iconography/anchor spec.** Labels Mount Susitna, Susitna River, Beluga, Tyonek, Cook Inlet (italic).
12. **Reference intent.** A restricted-area panel on a NOAA chart, a mountain plate from a Swiss atlas.
13. **Risk flags.** Narrow column headline wraps to 6 lines (fit test at 64 px, fall to 58 px). Hatch read as a mapped boundary (feathered, callout says north of the project area).
14. **Acceptance checklist.**
- [ ] hatch feathered, no hard edge line
- [ ] project area around the cable unhatched
- [ ] Mount Susitna reads as relief at thumb
- [ ] column text clear of the window by 20 px
- [ ] slip corner tease at right

## SLIDE 05

1. **Beat.** The new development arrives as a chart correction: the December 15th list. Temperature turns. Inherits "does the money", plants "with a third of the share missing, what does AEA do".
2. **COPY**
- headline `December 15th. The governor's capital list carries two AEA lines.` (C61)
- slip line 1 `FY2028 CAPITAL LIST` (C61)
- slip line 2 `ALASKA ENERGY AUTHORITY` (C61)
- slip line 3 `BULK FUEL UPGRADES` (C61)
- slip line 4 `ROUND 19 RENEWABLE ENERGY PROJECT GRANTS` (C61)
- slip line 5 `NO CIPLINK LINE` (C61), ringed by the revision cloud
- body `Neither is CIPLink. AEA's own list of ways to close the shortfall starts with more state capital money.` (C61, C50)
- counter `05 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** The new capital list has two AEA lines and neither is CIPLink.
4. **Layout map.** Headline and body columns 1 to 11, y 96 to 470. Chart window y 560 to 1160 with the slip pasted at x 180 to 900, y 620 to 1080, rotated -1.2 degrees [design]. Focal point the revision cloud at (520, 1000). Quiet text field x 80 to 1000, y 96 to 470, std 1.2 or less; the slip face is its own quiet field, std 1.0 or less.
4a. **Lower-third treatment.** The bottom band carries the pasted correction slip's lower half with its lifted deckle corner, its two-part cast shadow on the chart, the sepia revision cloud, and the chart's relief and cable continuing under and around it in shaded tone.
5. **Depth plan.** Chart (as 02, muted 15% toward paper), slip (akstack paste-up: deckle edge, tooth texture), lifted corner (curl 18 px at bottom-right [design]), two-part contact shadow (tight 3 px plus ambient 22 px, cast down-right), revision cloud on the slip, type. Cues: occlusion, contact and cast shadow, lifted corner highlight, paper tooth.
6. **Continuity device state.** Viewport B, the chart under the slip. Edge-tease: a black course line leaves the right edge at y 920.
7. **Technique stack.** akstack paste-up slip #FBF9F3, deckle via fbm (freq 0.08, amp 3 px), shadow two-part as above. Revision cloud NEW: scalloped arcs radius 14 to 18 px, double-stroked by hand (two passes, 0.6 px offset jitter, seed 20261217 + 5), sepia #7A5A3A 1.6 px. Gold highlighter strips multiply under slip lines 3 and 4 only, after the grade. Slip text DOM vector JetBrains Mono 22 px caps.
8. **Data-in-art mapping.** The slip prints only the two lines C61 names and no amount (the Round 19 line has none verified).
9. **Palette.** Slip ink #1C2531 on #FBF9F3; gold highlighter on lines 3 and 4; sepia cloud.
10. **Type spec.** Headline Instrument Serif 72 px, leading 1.02, width 920, 2 lines. Body Bricolage 34 px, width 920, 2 to 3 lines. Slip mono 22 px caps, leading 1.6.
11. **Iconography/anchor spec.** The slip 720 x 460 px. Delta tag on a leader from the cloud, no number.
12. **Reference intent.** A Notice to Mariners correction pasted onto a working chart.
13. **Risk flags.** Gold under ink text (ink on gold about 10:1, fine). The cloud colliding with slip line 4 (cloud rings line 5 only, 24 px clear).
14. **Acceptance checklist.**
- [ ] slip has visible lifted corner and contact shadow at 432 px
- [ ] revision cloud rings only NO CIPLINK LINE
- [ ] gold only on the two AEA lines
- [ ] no dollar amount on the slip except none
- [ ] course line tease at right

## SLIDE 06

1. **Beat.** The turn: AEA plots the course anyway. Inherits "what does AEA do", plants "what exactly is on the state's tab".
2. **COPY**
- headline `AEA says it won't wait for full funding.` (C51)
- body `It aims to secure submarine cable factory capacity in 2027. Addendum 04, issued December 17th, keeps prequalification answers due December 22nd at 2 p.m. Only firms found qualified get the later RFP.` (C51, C43, C44, C45)
- fix 1 `DECEMBER 17TH, ADDENDUM 04` (C43)
- fix 2 `DECEMBER 22ND, 2 P.M., ANSWERS DUE` (C44)
- reckoning 1 `AROUND APRIL 2027, CABLE BIDS EXPECTED` (C56)
- reckoning 2 `2027, FACTORY CAPACITY, AEA'S AIM` (C51)
- reckoning 3 `JUNE 2032, IN SERVICE, SCHEDULED` (C60)
- chart note `SCHEMATIC ROUTE, NOT AS SURVEYED`
- counter `06 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** Procurement moves now, the money question waits for 2027.
4. **Layout map.** Headline and body columns 1 to 11, y 96 to 500. Window y 520 to 1160, the course line from (120, 1080) down-inlet to off the right edge at (1080, 760). Focal point the gold December 22nd fix at (420, 960). Quiet text field x 80 to 1000, y 96 to 500, std 1.2 or less.
4a. **Lower-third treatment.** The bottom band carries the course plot itself over the lower inlet's lit relief and graded water: inked course line with fix circles and dead-reckoning half circles on their leaders, a rendered parallel rule lying along the course with a soft contact shadow, and Kalgin Island's relief.
5. **Depth plan.** Chart (viewport E), course line, symbols, labels, parallel rule (2D gradient solid, #43, bevel 2 px, contact shadow 2 part), type. Cues: occlusion of the rule over the chart, contact shadow, relief, line weight hierarchy.
6. **Continuity device state.** Viewport E toward Kalgin Island. Edge-tease: the course runs off the right edge into open water.
7. **Technique stack.** Course line ink 2.2 px butt caps, one 45-degree tick terminal; fixes as circle 14 px with dot (Chart No.1); dead-reckoning as half circle 14 px; labels mono 15 px caps on leaders ending on the symbol's own coordinates (window.__akLeaders). Gold ring on fix 2 only, cased. Parallel rule acrylic #E9EEF0 alpha 0.6 with engraved ticks.
8. **Data-in-art mapping.** Fix versus dead-reckoning encodes firm dated documents (C43, C44) versus plans (C56, C51, C60). Symbols spaced in order, not to a time scale [design], stated in aggregates.json.
9. **Palette.** Course ink; gold on the December 22nd fix only; magenta cable stays whole beside the course.
10. **Type spec.** Headline Instrument Serif 76 px, 1 line, width 920. Body Bricolage 34 px leading 1.34, width 920, 5 lines (check against y 500). Labels mono 15 px.
11. **Iconography/anchor spec.** Labels Kalgin Island, East Foreland, West Foreland, Cook Inlet (italic).
12. **Reference intent.** A navigator's plotting sheet with dead reckoning, Edward Tufte's annotated tracks.
13. **Risk flags.** Five labels plus body is dense (labels 15 px mono, alternated above and below the course). Body line count against y 500.
14. **Acceptance checklist.**
- [ ] two filled fixes and three half circles, distinct at thumb
- [ ] gold only on the December 22nd fix and the Polaris
- [ ] every leader ends on its symbol
- [ ] body ends above y 500
- [ ] parallel rule casts a contact shadow

## SLIDE 07 BREATHER

1. **Beat.** Rest on the widest view of the place. Inherits the plotted course, plants "keep the numbers".
2. **COPY**
- line `35 miles of cable under a tide that runs 3 to 6 knots.` (C59, C52), 12 words
- counter `07 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** It is a long cable through hard water.
4. **Layout map.** Full bleed chart, no margin. Line set in the chart's open mid-inlet water, x 360 to 1000, y 380 to 640. Focal point the line. Quiet text field x 360 to 1000, y 380 to 640, L* std 2.0 or less, streamlines punched out.
4a. **Lower-third treatment.** BREATHER, the deck needs one quiet frame after the dense course plot and before the keepable cartouche; the bottom band still carries the Kenai lowlands hillshade relief with aerial haze and the small magenta cable, so it rests without going dead.
5. **Depth plan.** Water tints, faint streamlines (alpha 0.25), hillshade relief left (Chigmit foothills) and bottom-right (Kenai lowlands), aerial haze lerp 0 to 30% toward #F4EFE3 with distance from the camera's near edge [design], small cable, line of type. Cues: aerial perspective, relief, scale (small cable), overlap.
6. **Continuity device state.** Viewport F, 6 px a mile, widest. Edge-tease: the cartouche card's corner enters at the bottom-right.
7. **Technique stack.** Hillshade from the DEM (az 315 el 50, multiply over #EADBB0), haze as a vertical-and-radial gradient wash, streamlines as 03 at 160 lines [design] alpha 0.25, punched from the type box. `data-breather` on the body.
8. **Data-in-art mapping.** Cable 35 miles at 6 px a mile, 210 px of arc (C59).
9. **Palette.** Ink on #FBF9F3 water about 15:1.
10. **Type spec.** Instrument Serif 64 px, leading 1.08, width 620, 3 lines.
11. **Iconography/anchor spec.** Labels Kalgin Island, Kenai Peninsula, Anchorage, Knik Arm, Turnagain Arm (italic), Fire Island. Compass rose.
12. **Reference intent.** A whole chart sheet pinned on a wall.
13. **Risk flags.** Labels colliding with the line (type box reserved, labels outside it).
14. **Acceptance checklist.**
- [ ] line legible at thumb on open water
- [ ] no streamline or label inside the type box
- [ ] haze reads, far shore lighter
- [ ] card corner tease at bottom-right

## SLIDE 08 KEEPABLE

1. **Beat.** The save: every number and the plan, per AEA. Inherits "keep the numbers", plants "who carries the last of it".
2. **COPY**
- headline `Keep this. CIPLink's money and plan, per AEA.`
- row 1 `Total budget` `about $413 million` (C46)
- row 2 `DOE GRIP award` `$206.5 million` (C47)
- row 3 `Non-federal share required` `$206.5 million` (C47)
- row 4 `Secured, state appropriations and AEA bonds` `$64.2 million` (C48)
- row 5 `Still to be found` `$142.3 million` (C49)
- spec 1 `35-mile subsea cable, converter stations near Beluga and Soldotna` (C59)
- spec 2 `100 MW at start, designed for 200 MW` (C58)
- spec 3 `48-fiber cable beside the HVDC cables` (C54)
- spec 4 `Three procurement packages, converter design proposals due January 28th, 2027` (C55, C57)
- spec 5 `Answers due December 22nd, in service June 2032 scheduled` (C44, C60)
- cartouche title `CIPLINK CAPITAL STACK, ADDENDUM 03` (C46)
- counter `08 / 09`, fixture `alaskaaihq.com`
3. **Reader takeaway.** The five numbers and the plan on one card.
4. **Layout map.** Headline y 96 to 200. Card x 80 to 1000, y 230 to 1150, set into the chart's water. Table rows y 300 to 640, hero dollar scale y 680 to 724, spec strip y 760 to 1040 with the fibre section icon at (900, 860). Focal point row 5 at (540, 600). Quiet text field the card face x 100 to 980, y 250 to 1130, std 0.8 or less.
4a. **Lower-third treatment.** The bottom band carries the card's lower edge with its contact shadow and graded seam into the muted chart, the chart's relief and water tints around it, and a rendered brass divider point entering from the right with its own cast.
5. **Depth plan.** Chart (viewport B muted 30% toward paper), card (#FBF9F3 plate with paper tooth), contact shadow (2 part, tight 2 px plus ambient 16 px), graded seam, type, divider tip. Cues: occlusion, contact shadow, overlap, muted far chart.
6. **Continuity device state.** Viewport B muted under the card. Hero dollar scale on the card. Edge-tease: a brass divider point enters the right edge at y 1180.
7. **Technique stack.** Card plate, tabular lining figures (JetBrains Mono tnum), hairline rules 0.6 px ink. Engraved fibre section: a cable cross-section 120 px wide with exactly 48 fibre dots in a 6 x 8 hexagonal pack, asserted with __akAssert, armour wires as engraved hairlines.
8. **Data-in-art mapping.** 48 fibre dots (C54). Hero scale 460 / 143 / 317 px (C46 to C49).
9. **Palette.** Ink on #FBF9F3 about 15:1; gold on row 4's marker and the scale's secured segment; row 5 figure in ink, never gold.
10. **Type spec.** Headline Instrument Serif 64 px, 1 line. Row labels Bricolage 28 px; figures JetBrains Mono 30 px tnum right-aligned at x 960. Spec strip Bricolage 24 px leading 1.4. Title mono 16 px caps.
11. **Iconography/anchor spec.** Fibre section, dollar scale, small compass rose.
12. **Reference intent.** A chart cartouche, a Bloomberg fact box.
13. **Risk flags.** Density (spec strip falls to 4 items if a critic flags it, spec 5 first). Row label 4 width (wraps to 2 lines at 28 px, row height 72 px).
14. **Acceptance checklist.**
- [ ] all five figures legible at thumb
- [ ] 48 fibre dots exactly
- [ ] card contact shadow reads
- [ ] gold only on row 4 marker, the secured segment and the Polaris
- [ ] no figure without its claim

## SLIDE 09 CLOSE

1. **Beat.** Single ask: which money carries the $142.3 million. Inherits "who carries it", closes the deck.
2. **COPY**
- ask `State capital money, federal loans, more AEA bonds or a general obligation bond. Which should carry CIPLink's $142.3 million?` (C50, C49)
- wordmark `ALASKA.AI`
- chart note `SCHEMATIC ROUTE, NOT AS SURVEYED`
- counter `09 / 09`, fixture `alaskaaihq.com`
- No source note.
3. **Reader takeaway.** Four ways to pay, pick one.
4. **Layout map.** Ask columns 1 to 11, y 96 to 520. Wordmark at y 560. Chart window y 600 to 1160 (viewport A, bookend). Focal point the closed dividers on the phantom segment at (815, 1180). Quiet text field x 80 to 1000, y 96 to 520, std 1.2 or less.
4a. **Lower-third treatment.** The bottom band carries the bookend chart's lit relief and whole cable, and the closed brass dividers lying along the dollar scale's phantom segment with a two-part contact shadow on the paper, the compass rose's gold Polaris beside them.
5. **Depth plan.** As 01 with the dividers closed and lying flat (camera fov 28, position (0, 9.5, 4.2), target (0, 0, 0)), contact shadow along the full leg length. Cues: occlusion, contact shadow, relief, DOF on the hinge.
6. **Continuity device state.** Viewport A, the bookend. No edge-tease.
7. **Technique stack.** As 01, dividers closed (leg angle 2 degrees [design]) laid on x 670 to 960 at y 1192.
8. **Data-in-art mapping.** Dividers span exactly the phantom $142.3 million segment (C49).
9. **Palette.** Ink on paper 14:1; gold on the secured segment and the Polaris.
10. **Type spec.** Ask Instrument Serif 68 px, leading 1.06, width 920, 4 to 5 lines; wordmark JetBrains Mono 22 px tracking +20%.
11. **Iconography/anchor spec.** Same chart and labels as 01, compass rose 120 px.
12. **Reference intent.** The same chart, the instrument put down.
13. **Risk flags.** Ask runs 6 lines (fit-to-box 60 to 72 px in 920 x 420).
14. **Acceptance checklist.**
- [ ] one question only, no source note
- [ ] closed dividers lie on the phantom segment, contact shadow visible
- [ ] site fixture present, small, low contrast
- [ ] bookend matches 01's viewport

## BUILD RECONCILIATION

Every dossier number the Phase 7 build changed, measured against the shipped slide code and render (2026-12-18). Critics measure against this section where it disagrees with a dossier above.

| slide | dossier said | build ships | why |
|---|---|---|---|
| all | akgeo Mercator chart (items 7 and 11) | AKGeo conic, zoomed per slide; locator is CH.locator in assets/js/akchart.js | geo_check needs the gazetteer projection |
| all | mono notes and calls 14 to 16 px caps | mono notes and calls 24 px caps (counter and fixture 18 px) | legibility at the 432 px thumb |
| 01 | divider points on x 540 and x 670 at y 1192; camera fixed at (0, 7.2, 8.4) | points on $0 (x 120) and the secured end (x 670.6), scale tick foot, scale band y 1203 to 1211; fov 28 kept, camera distance solved so the projected tips span the funded scale | item 8 (points span $0 to the secured end) wins over item 4 |
| 01 | display fit-to-box 120 to 156 px | display 150 px | fit result |
| 02 | chart 10 px a mile | 8 px a mile; hero scale 460 / 143 / 317 px as planned | window fit |
| 04 | text column x 80 to 400, headline 64 px in 320 px, 5 lines | headline full width (x 80, w 920), authored 2 lines at 58 to 64 px; body 30 px in a left column beside a 610 px map window; chart 14 px a mile | the 3-line headline rule (Phase 6 flag) |
| 05 | slip 720 x 460 at y 620 to 1080, mono 22 px | slip 720 x 360 at y 640, mono 24 px; chart re-centred so the cable shows left of the slip, 9 px a mile | fit and legibility |
| 06 | labels mono 15 px; body with the Addendum sentence | labels mono 24 px; view 11 px a mile; body is copy.json's (no Addendum sentence) | copy lock and legibility |
| 07 | line set in the inlet's open mid water x 360 to 1000 | the line sits on the wall above a pinned whole-DEM sheet | inlet water at 6 px a mile is too narrow for a 620 px type box |
| 08 | spec strip 5 items, hero scale y 680 to 724 | spec strip 4 items (spec 5 dropped, copy.json); hero scale on the card at y 640, band 687 to 699, secured end x 683.04 | copywriter correction, density |
| 09 | closed dividers laid on x 670 to 960 at y 1192 | knurl end on x 670.6 ($270.7 million), points on x 960 ($413 million), lying just above the phantom segment, axis y 1168 | contact read; dL 6.6, under the 8.0 comfort band (qa warn) |
| all (r2) | hillshade per DEM, NIKISKI printed at the landfall | akchart.js: views fitted inside the DEM (CH.fit) on 02, 05, 06, lowland Lambert gain, no shoal tint on land, no relief past the DEM edge, label halos, ink rose, phantom hatch under 30 px bars; NIKISKI dropped on 01, 02, 09 (route honesty: no landfall town) | pixel round 1 shared causes |
| 01 (r2) | leg length 520 px | about 380 px; PCF shadows radius 7, bevelled brass head and boss | solved camera fit; shortfall kept |
| 03 to 06 (r2) | no rose | ink rose with gold Polaris: 03 at (862,1082), 04 in the text column (230,820), 05 (992,1092), 06 (984,1078) | pixel round 1 |
| 04 (r2) | 610 px window, Susitna River named, AKS.relief | 580 px window ending at x 1000; Susitna River label dropped; scribed relief; hatch is the water north of the cable's north end and west of 150.15 W, Knik Arm left clear (C53); depth stripes remain | C53 extent, label collisions |
| 05 (r2) | 9 px a mile | 11 px a mile, fitted to the DEM | fill the window with relief |
| 06 (r2) | straight course | a five-leg course through open water (landHits 0), parallel rule 330 px on the last leg, contacts computed at runtime | course crossed Kalgin Island |
| 07 (r2) | no peninsula name | KENAI PENINSULA label at (596,924), haze 0.42 | pixel round 1 item 11 |
| 08 (r2) | hero scale x 80 to 1000, secured end x 683.04; magenta cable promised | hero scale on the card text measure x 104 to 975, federal end 539.5, secured end 674.9; magenta dropped from data-ink (the cable lies wholly under the card); 8 x 6 fibre hex, armour wires, graded card shadow and seam | qa ink law, card measure |
| 09 (r2) | dividers above the phantom segment, axis y 1168 | dividers lie on the bar's top edge (ds.y - 3); contact probe moved to the cast past the steel tip (962,1182) | qa contact read |
| 04 (craft) | lit buff sheet like the rest, depth stripes, blank slip tease, dead left column | the deck's dark frame: ground graded #E2D7BD to #CDBD9B, CH.paint dark 0.6 (land toward lee, water toward slate) and bandSoft 6 (graded 10 m and 20 m tints), measured L* 78.1 (darkest of 9); slide 05's deckle slip with tooth and two-part shadow as the tease at (968,930); a 12-month year strip at (80,660) 288 x 56 hatched April 15th to November 15th (C53, asserted to 0.5 px) under the label CLOSED, SUSITNA ZONE; rose to (230,884) | scorer craft cycle, frame 1 |
| 08 (craft) | card 968 x 940 to y 1146, rose at (900,1062) | card 968 x 834, ending at y 1040 under the last spec line; the muted chart and the brass point tease run across the exposed band; rose on the chart at (120,1150); contact shadow [527,1042] / ground [527,1096] | scorer craft cycle, frame 2 |
| 06 (craft) | opaque grey rule, hinge blocks, L1 at x 24 | translucent acrylic (cool body under 0.32 alpha, diagonal sheen, lit bevel, polished far edge, engraved ticks with white lips, caustic), two turned steel knobs, a wider contact pool, slid 40 px up its leg clear of AEA'S AIM; labels clamped inside x 80; contact declared [589,548] / [618,584] | scorer craft cycle, frame 3 |
| 01 (craft) | leg about 380 px, chart window from y 600 | divider opening narrowed (a 2.85 of L 6.0) so the legs run about 470 px on the same tip span and the hinge rises into the chart; window from y 560 (the dead band closed), locator at y 580; route note set in two lines at right, top 1074 | scorer craft cycle, frame 4; 520 px put the hinge over TYONEK |
| 02 (craft) | hero scale y 600, band 647 to 659, chart window from y 760 | hero scale and its calls up 50 px (y 550, band 597 to 609), chart window from y 710 (450 px tall) | scorer craft cycle, frame 5 |
| all (craft) | n/a | akchart.js CH.paint gains opt-in `dark` and `bandSoft`, off by default; 03, 05, 07, 09 re-rendered unchanged (same L*) | shared helper |

Contacts declared and verified with contact_probe --verify: 01 two tips, 05 slip, 06 parallel rule, 08 card, 09 dividers.
Nothing in the slides says "out to bid". The PDF title comes from copy.json document_title.

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-17. Do not hand-write these lines.
[WARN] render         9/9 slides OK, 0 page errors, 1 overflow warnings
[WARN] qa.py          WARN, 0 fails, 8 warns
[PASS] dossier_check  PASS, 9 dossiers, 0 fails, 0 warns
[PASS] reconciled     BUILD RECONCILIATION present, 26 table row(s), 6286 chars
[PASS] caption_check  PASS, 900 chars, hook 100, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-17 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 64 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 6 aggregate assertion(s) detected, 6 declared -> out/2026-12-17/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 19 claims indexed, 0 declared counts checked, 5 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[WARN] tonal_arc      plateau: 8 of 9 frames (01, 02, 03, 05, 06, 07, 08, 09) sit inside L* 86.2 to 89.8, one tone with 04 standing out. Move at least 2 of them c
[PASS] bespoke        bespoke_check: WARN -- 9 slides, median pairwise art similarity 0.151 (fail at 0.60), max pair 0.581, drawn share 59% (87 drawn vs 61 blocky
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] freshness      lead ciplink-unfunded-share, primary event 2 day(s) old; 0 rejected
[PASS] docket_dates   docket dates clean at 2026-12-17: 437 assertions over 6 fixtures and 47 ledger items
[PASS] gas_watch      135 day(s) on record, 121 verified, no gaps, latest 2026-12-17, EIA through 202609 over 132 months, model misses by 6.82%
[WARN] gas_watch_live UNRESOLVED upstream: CINGSA's public dashboard still prints the injection Available Capacity cell as "0]" (read directly at https://cingsa.com/operations/PublicDashBoard.html, last updated 12/17/2026 16:00, with Injection Compressor B down for maintenance). The collector correctly refuses a malformed value and keeps those two fields unavailable rather than inferring a number, so every collection since December 16th exits 5 after verifying storage independently. Inventory is verified and published.
[WARN] cron_health    UNRESOLVED external blockers: gaswatch.yml:completion, gaswatch.yml:steps
[FAIL] site_fresh     FAIL: docs/ is not what site_build.py builds from the committed data at --date 2026-12-17.
[PASS] assemble       9 slides, pdf vector 5.77 MB, 9 thumbs, sources verified
[PASS] score          9.16 / 10 vs threshold 8.3, scorer says passes=True
[PASS] ship_gate      scored 9.16 against a threshold of 8.30; craft floor met, artwork craft 8.5
[PASS] artifacts      every named artifact present, JSON parses, 9 slides valid
>> 1 FAIL row(s). Fix the artifact, not the sentence.
```


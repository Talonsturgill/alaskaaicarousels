# STORYBOARD, No.148, 2026-12-29. "The Hundred Waterlines"

## Deck header

- **Thesis.** NMFS has priced the 1.65 percent North Pacific observer fee for 2027 to the cent and bills it a year later, while the one AI project the same program lists for its EM video still sits behind "Pending availability of staff resources", so the money side of Alaska's monitoring is settled and the AI side is not. The deck never says or suggests the fee pays for AI, never says AI reviews video now, and says plainly the fee notice never mentions artificial intelligence.
- **PDF title (52 chars).** `NMFS Prices the 2027 Observer Fee, AI Waits on Staff` (the copywriter reconciles it into copy.json `document_title`).
- **UPDATE framing.** An UPDATE of No.127 (November 28th, the final 2027 deployment plan) and No.115 (the draft plan). The cover kicker says UPDATE and the cover names the new dated action, the 2027 prices. No.127's look is not repeated anywhere: no trip rings, no sea glass, no transmitted light, no teal, no glass tank, no GPU dusk view of Unimak. The AI project is context with its staff caveat (06, 07), never news.
- **Arc.** 01 hook, the rate on a new base (1.65 percent, the 2027 prices are set). 02 pays at once with the two prices people know, halibut $9.05 and sablefish $2.33, and their weight basis, and plants "the bill doesn't" start January 1st. 03 the lag: the bill for 2027 landings comes in 2028, and the plan says partial coverage runs mainly on the prior year's fees. 04 THE TURN: the money question gets an answer nobody expected, the fee notice's only AI is the Aleutian Islands, and the notice never mentions artificial intelligence. 05 what EM means in the plan's words, video reviewed after the fact. 06 the breather, the AI project's own title, one of five. 07 the verdict in the plan's own clause, "Pending availability of staff resources". 08 the keepable price card, led by the cod gear spread no earlier frame printed. 09 one ask, save the card. Temperature: cool and factual 01 to 03, it turns sharp on 04, curious on 05 and 06, cold on 07 (the deck's brightest, most physical frame), practical on 08, quiet on 09.
- **Links (BUT or THEREFORE, the open loop in words).** 01 THEREFORE 02 (the rate needs its prices). 02 BUT 03 ("They take effect January 1st, 2027. The bill doesn't."). 03 BUT 04, the turn ("So what does that fee pay for?" is answered on 04, and the answer turns the deck from money to AI). 04 THEREFORE 05 ("The artificial kind is in a different NMFS document."). 05 THEREFORE 06 ("The same plan lists an AI project for that video."). 06 BUT 07 ("Read the clause in front of the list."). 07 THEREFORE 08 ("What is set fits on one card."). 08 THEREFORE 09 (the card's foot leads into the ask). Every frame pays one new fact, named in its field 1; no frame recaps an earlier one; 08 opens on the cod gear spread, a fact no earlier frame printed.
- **Slide count rationale.** 9. One primary notice (FR Doc. 2026-26456, C01 to C18, C70 to C72) and one primary plan (final 2027 ADP, C65 to C69), 25 usable claims. Each frame carries its own claim family: rate and new prices (01), the two IFQ prices and their units (02), the billing lag (03), what the fee funds and the notice's only "AI" (04), what EM means (05), the AI project (06), the staff clause (07), the groundfish price set and its sources (08). An eighth frame would fold the staff clause into the title and lose the deck's verdict beat; a tenth would recap.
- **Synthesis.** Winner treatment 1 (cartographer), THE HUNDRED WATERLINES, because it is the only lens that puts modelled art on the text frames (the known weak spot) without a new world module, and its core marks are proven engine work (the Felzenszwalb distance transform in `akstack.js`, d3.contours, akengrave intaglio, akthree DEM relief). Cut from it: the oblique panorama (the deck's biggest render and geo_check risk; Adak is outside every committed DEM), the derived fee lines on 03 as a headline (moved to a pending card line on 08, sent to the fact-checker), and "says AI once" (C72 says "only", not "once"). Organs from treatment 2 (cinematographer): the billing lag as its own frame and its thesis line, the price card's honest unit separation (halibut and sablefish boxed apart, no shared bars), and the masterful depth frame as one real akthree scene. From treatment 3 (editorial essayist): the 02 to 03 loop "They take effect January 1st, 2027. The bill doesn't.", the cent bars on a shared baseline, 07's verdict as the plan's own quoted clause. Cut from 2 and 3: nine seamless akthree tiles (too much render risk), the dock props, the leader-dot paper deck (a text deck), the debate close (it leans on the juxtaposition the critic flagged). Reasoning in selection.md, Phase 5 synthesis.
- **Hero structure (NEW).** THE HUNDRED WATERLINES. Admiralty waterlining computed exactly: a land mask from the committed DEM, an exact Euclidean distance transform, and 100 isolines of that field at a fixed 6 px pitch, so every coast is echoed out to sea in engraved grooves. Nine windows on one chart of one coast, Unalaska east to Cordova, at one scale (270 px per 100 km [design]) except the turn, which pulls back to the whole chain. The waterlines are the shared ground; each frame's primary mark is its own (CRAFT PLAN).
- **Atmosphere (NEW).** RAKING LIGHT ON AN ENGRAVED PLATE. One key light for the deck, azimuth 315, elevation 35 (07: elevation 22 on the relief model), on a copperplate sea in plate black. Every waterline is a groove with a lit lip toward the key; land is a raised plate with relief; line alpha falls with index so open water goes quiet the way deep water does.
- **Hook archetype (NEW).** THE RATE ON A NEW BASE: a standing rate as the cover numeral and the one new thing that changes what it is charged on.
- **Continuity system.** Three devices, none on the forbidden list (no camera, no palette-arc).
  1. MOTIF EVOLUTION, THE GOLD WATERLINE (lead). Gold #FFC72C means one thing, the fee: the isoline at 1.65 times the pitch (9.9 px) off the coast, C03 drawn. It changes shape on every frame, never brightness alone.
  2. EDGE-TEASE, in art and words. Every right edge cuts the next frame's coast or ring, and every frame's last line asks what the next frame answers.
  3. THE NORTH NEEDLE. A chart needle on every frame turned to the projection's local north at the window centre (it turns as the coast turns) and on 09 it becomes the gold Polaris.

| slide | window (gazetteer labels) | gold waterline state | needle | edge-tease (art) |
|---|---|---|---|---|
| 01 | Unalaska, Dutch Harbor | closed 2 px gold isoline around Unalaska Island, the band coast to 9.9 px filled gold at 35 percent | local north | Unimak Island's waterlines cut by the right edge |
| 02 | Unimak Island, Shishaldin Volcano | gold isoline around Unimak, OPEN where the right edge cuts it | local north | the Alaska Peninsula's west tip cut at right |
| 03 | Port Moller, Bristol Bay | gold leaves Port Moller's coast and straightens into the timeline track across the Pacific band, 14 month ticks, gold terminal at February 15th, 2028 | local north | the track runs off the right edge |
| 04 | the whole chain, Aleutian Islands | pulled back: gold only on the 1.65 isoline around Unalaska Island, where 01 began; the AI legend leader stays silver | local north | the Peninsula runs off right |
| 05 | Alaska Peninsula, Port Moller to Kodiak | gold traces the Peninsula's Pacific coast only, a segment running off the right edge | local north | Kodiak Island's west coast cut at right |
| 06 | Kodiak Island, open Gulf (BREATHER) | gold reduced to a 1 px hairline isoline around Kodiak Island; five hollow silver rings in the legend strip | local north | Kodiak's waterlines run off right |
| 07 | Kodiak Island, Kodiak (3D relief model) | gold 1.65 isoline around Kodiak Island projected from the model; a dashed silver ring at the 40th waterline [design] means pending | projected north | the model's sea runs off right into fog |
| 08 | Kachemak Bay, Homer, Seldovia | gold only on the card's `1.65 PERCENT` header rule and (if C76 signs) its fee line | local north | the terraces of the Kenai shore run off right |
| 09 | Cordova, Prince William Sound | the Cordova isoline closes and fades to 30 percent | the needle becomes the gold Polaris | none, the deck ends |

- **Variety ledger check (plan.md, ledger/artwork.json).** Hero structures, last 4: THE FIELD YEAR TIME-SLICE (144), THE ANNUNCIATOR LEDGER (145), THE SHEET OVER THE LAND (146), THE LINE ACROSS THE SHORT DAY (147). This deck: THE HUNDRED WATERLINES, a computed engraved chart of one coast in plan view. Divergence from 147 stated explicitly: 147 stood on the ground at Willow and Healy under one short day's moving sun, cobalt and rose, with one cased line in one band; 148 looks straight down on the sea from Unalaska to Cordova, monochrome silver on plate black under one fixed raking key, and its line is a hundred lines. Divergence from 127 (the deck this updates): no transmitted light, no sea glass, no trip rings, no teal. Atmospheres last 3 (ISA-101 grey, sea-smoke, short day): this is a raking light on an engraved plate, no fog except the 07 model's far sea. Continuity devices last 2 (camera, palette-arc): neither is used; 07's 3D camera is one frame's view, not a deck device. Hooks last 3 (share of a whole, named question, word written in): the rate on a new base. Palettes last 3 (HMI grey and oxide, sea-smoke navy, blue hour cobalt): engraver's silver on plate black, one gold waterline, no blue hue beyond the plate's cool black. Type pairings last 2 (Instrument Serif + Archivo; Fraunces + Space Grotesk): Manrope variable + JetBrains Mono.
- **Variance dials.** design_variance 2 (one disciplined chart system, house-near), visual_density 5 (100 lines a frame, chart furniture, a full price card), type_temperature 2 (cool grotesk, no serif). As plan.md set them.
- **Palette (NEW: ENGRAVER'S SILVER ON PLATE BLACK, ONE GOLD WATERLINE).** plate black base #03070C; sea plate #07101A; land plate #0B1520; hillshade light #2B3B48; hillshade shade #04080D; land drop shadow #020509 at 0.6; waterline silver #B4C3CC; groove lip #DCE6EC; coastline snow #F4F8FF; pending dashed silver #7E8E98; chart furniture #8A99A3; text primary #F4F8FF; text secondary #A7B4BC; site fixture #46545F; flag gold #FFC72C. No teal, no oxide, no cobalt.
- **Gold budget (#FFC72C, drawn in SVG after `AKPOST.grade`, or held with `AKPOST.holdInk` as the last art op where it sits in a canvas).** One meaning, the fee: the gold waterline states in the table above, the 03 timeline track, 08's 1.65 header rule and fee line, and the 09 Polaris. Never on a price, a date label, the AI legend, the word AI, the counter or the wordmark.
- **Type system.** Display Manrope variable wght 560, tracking -2 percent, leading 1.02, every headline set by hand at the breaks in field 2 and fitted with `AK.fitText` (maxLines as stated) so a fit never re-breaks a line. Cover numeral Manrope wght 600, 230 px, lining tabular figures. Body Manrope 400, 34 px, leading 47 px, measure 760 px. Water and area names Manrope 300 caps tracked +12 percent, 26 px (chart convention for hydrography, never italic). Land names Manrope 500 caps +6 percent, 26 px. Quote (06) Manrope 300, 46 px, leading 1.22, straight double quotes. JetBrains Mono 400 and 500 for kickers (26 px caps +8 percent), the counter `ALASKA.AI NN / 09` (22 px, top right), the price card figures (tabular, 32 px), chart ticks and the coordinates footer (20 px, decorative) and `alaskaaihq.com` (20 px, #46545F, bottom left, baseline 1300). No italics anywhere.
- **Legibility law (binding on every dossier).**
  1. Text column x 96 to 984. Kicker cap-top y 120; headlines start at y 150 or lower.
  2. THE CARTOGRAPHIC KNOCKOUT: every waterline, hachure, stipple and burin stroke stops 28 px short of every text rect (a mask built from `AK.textRects`, feathered 6 px), the way chart lines break around lettering. No scrim, no blur box. Under each text rect the ground is flat sea plate #07101A with grain tile only.
  3. Display lines set by hand, each pair within 20 percent in length, no orphan word.
  4. Smallest reader-facing size 26 px; body never under 32 px. Fixtures (counter, coordinates, site) are decorative at 20 to 22 px.
  5. Thumb test before any critic round: every headline at 432 px; at 160 px only 01's numeral, 04's headline, 07's quote and 08's card title are expected to read.
- **Shared chart recipe (no new world module; each slide owns its composition).** Projection: `AKGeo.alaskaProjection` (conic equal area, parallels 55/65, rotate 154) fitted to the full state, then `AKGeo.zoomTo` so the window centre lands at the stated screen point, zoom solved so 100 km at the window centre measures 270 px [design] (04: 90 px per 100 km [design]). DEM: `AKCOR.loadDEM(assets, 'ak-npacific-dem')` (z7, 0.025 by 0.0125 degree cells, bathymetry included, Steffen monotone cubic) for every 2D frame; 07 adds `ak-kodiak-dem` (z10), 08 adds `ak-kachemak-dem` (z12). Waterlines: land mask at device resolution (2x) where height > 0 m, islands under 2 square km dropped, a 1.5 px Gaussian, then `AKS.edt` (the exact Felzenszwalb transform in `akstack.js`) on a 1/3-resolution copy (720 by 900) for speed, then `d3.contours` at thresholds 1 to 100 times 6 px (converted to the 1/3 grid), two Chaikin passes, stroked 0.75 px #B4C3CC with a 0.5 px #DCE6EC lip offset 0.5 px toward azimuth 315, alpha 0.55 at line 1 falling linearly to 0.04 at line 100. Coast 1.25 px #F4F8FF. Land: hillshade from the same DEM (az 315, el 35, z-factor 3), #04080D to #2B3B48, the plate lifted by a drop shadow offset 4 px toward 135 degrees, blur 10 px, #020509 at 0.6, plus a wide 28 px ambient at 0.25. Seed 20261229 for any jitter (grain, stipple, burin). A frame renders only its own window plus a 640 px pad so waterlines from land outside the frame still arrive.
- **Chart furniture on every frame (density 5).** A double-rule neatline at a 56 px inset (0.75 px and 0.5 px, 4 px apart, #8A99A3 at 0.5), longitude ticks every 30 minutes on the top and bottom neatline, a km scale bar (`100 KM`, [design]) at the lower right above the fixture band, the north needle (a 64 px drafting needle, 1 px #B4C3CC, its angle the projection's local north at the window centre, from projecting a 0.1 degree northward step), and the coordinates footer.
- **Geography rule.** Every label comes from `assets/geo/ak-gazetteer.json` through `AKGeo.place` and passes `scripts/geo_check.py`: Unalaska (-166.537, 53.874), Dutch Harbor (-166.542, 53.890), Unimak Island (-164.187, 54.768), Shishaldin Volcano (-163.970, 54.756), Aleutian Islands (-173.501, 52.097), Port Moller (-160.577, 55.989), Bristol Bay (-160.631, 55.994), Kodiak Island (-153.483, 57.396), Kodiak (-152.407, 57.790), Kachemak Bay (-151.348, 59.609), Homer (-151.548, 59.643), Seldovia (-151.711, 59.438), Cordova (-145.758, 60.543), Prince William Sound (-146.396, 60.669). No label prints for a feature the gazetteer lacks (no Alaska Peninsula, Shelikof Strait, Chignik, Akutan or Chugach label). No price is drawn at a place: every price is Alaska-wide, and no copy says a price belongs to a port.
- **Honesty (binding on every frame and the Reel).** "The fee funds observers and electronic monitoring systems in partial coverage" (C04) is the only thing the deck says the fee pays for. "Video" is always attributed to the plan (C69), never to the notice. Nothing says or draws AI reviewing anything; no screen, box, detection or camera is drawn anywhere. The AI project is "one of five EM projects NMFS intends to support in 2027" and "pending availability of staff resources", never "funded", "started" or "paid by the fee". "Per pound" only on groundfish, always "per pound, round weight" (C70); halibut and sablefish carry their weight basis and no "per pound" (killed). Never "every landing", never "34 species", never "cameras", no ADP budget figure, no ADP day (date_is_placeholder: never print November 17th or any day for the plan). On the price card no Aleutian Islands row prints, so no "AI" string appears on 08.
- **Pending claims.** C76 and C77 (the fee on a pound of pollock and of Pacific cod, derived from C03 and C11 to C16) are sent to the fact-checker (out/2026-12-29/briefs/5-2-fact-checker-1.md, result out/2026-12-29/claims_topup2.json). They appear on ONE line of 08 and nowhere else. If either is killed, its sentence is cut and the card foot closes on the sources line; nothing else moves.
- **Feedback experiment.** None this week (read_social_feedback.py returned []). runs/2026-12-29/social_feedback.json is `[]` at archive.

## Claims index

| claim | slides |
|---|---|
| C01 2027 prices published December 29th | 01, 02 |
| C02 91 FR 86974 to 86982 | not printed (first comment) |
| C03 1.65 percent of ex-vessel value | 01, 08 (cover numeral, card header) |
| C04 fee funds observers and EM in partial coverage | 04 |
| C05 prices take effect January 1st, 2027 | 01, 02, 03, 08, 09 (the date on 02 and 03; "2027 prices" context on 01, 08, 09) |
| C06 invoices by January 15th, 2028 | 03 |
| C07 fees due February 15th, 2028 | 03 |
| C08 signed December 22nd, Kelly Denit | not printed (first comment) |
| C09 halibut $9.05 | 02, 07, 08 (07 "set to the cent" context) |
| C10 sablefish $2.33 | 02, 07, 08 |
| C11 pollock pelagic trawl $0.11 | 07, 08 |
| C12 pollock non-pelagic trawl $0.10 | 07, 08 |
| C13 pollock hook-and-line, pot or jig $0.12 | 07, 08 |
| C14 cod pelagic trawl $0.31 | 07, 08 |
| C15 cod hook-and-line, pot or jig $0.37 | 07, 08 |
| C16 cod non-pelagic trawl $0.38 | 07, 08 |
| C17 CFEC gross revenue 2023 to 2025 | 08 |
| C18 2026 IFQ Buyer Report | 08 |
| C65 the AI project's title | 04, 05, 06, 07 (04 "a different NMFS document", 05 loop, 06 quote, 07 "the AI one") |
| C66 "Pending availability of staff resources" | 06, 07 |
| C67 five projects | 06, 07 |
| C68 partial coverage funded mainly by prior year's fee | 03 |
| C69 EM usually means video imagery and sensors, after video review | 05 |
| C70 groundfish per pound, round weight | 08 |
| C71 halibut headed and gutted, sablefish round weight | 02, 08 |
| C72 the notice's only "AI" is the Aleutian Islands | 04 |
| C76 SIGNED, fee on a round-weight pound of pollock under a fifth of a cent | 08 |
| C77 SIGNED, fee on a round-weight pound of Pacific cod under two thirds of a cent | 08 |

Index reconciled to copy.json claim_ids in Phase 8 (2026-12-29): the build is right, the plan was stale. C03 is not printed on 07 (the gold isoline is art, the copy does not print the rate there); C01, C05, C09 to C16, C65 and C66 added where the shipped copy prints them.

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | contour waterlines, 100 exact-distance isolines engraved as grooves | Unalaska Island, a raised land plate with DEM hillshade lit from azimuth 315 and lee on the southeast faces, lifted off the sea plate by a drop shadow and a wide ambient |
| 02 | engraved white-line intaglio of Unimak Island (`akengrave` on the DEM) | Unimak Island and Shishaldin's cone, burin lay that swells on the lit northwest faces and thins in lee, the summit catching the key, relief over the waterline sea |
| 03 | stippled bathymetry, dot density by depth from the DEM | the Pacific shelf and slope south of Port Moller, stipple graded from sparse on the shallow shelf to dense ink on the slope, the Peninsula land plate above it in hillshade relief with lee |
| 04 | contour waterlines at chain scale, the isolines of every island merging | the waterline field around the whole Aleutian chain, grooves lit toward the key with alpha falling seaward so the field reads as depth, the islands as small lit relief stones |
| 05 | engraved white-line intaglio of the Alaska Peninsula volcano front | the Peninsula's mountain spine between Port Moller and Kodiak, burin lay swelling on lit northwest slopes and thinning in lee, the Pacific coast's gold segment beside it |
| 06 | contour waterlines thinning to open Gulf water (BREATHER) | the waterline field south of Kodiak Island, grooves lit toward the key, alpha falling to 0.04 at line 100 so the sea goes quiet, Kodiak's land plate in hillshade at the top left |
| 07 | lit GPU relief render through akthree, a physical chart model | Kodiak Island from `ak-kodiak-dem` at 6x vertical exaggeration, matte plaster material lit by a raking key at elevation 22 with shadow-mapped lee valleys, aerial fog over the far sea, the near coast defocused |
| 08 | terraced paper-cut sheets of the Kachemak shore (`AKS.terrace`) | the stepped Kenai shore at Homer and Seldovia, each terrace one waterline band, lit by a heightfield shadow march from azimuth 315 with dark risers and ambient-occluded pit floors |
| 09 | hachure field of the mountains above Cordova (`akhachure`, slope and aspect) | the mountain front behind Cordova from the DEM, hachures dense and dark in lee and sparse on lit slopes, graded into the night chart, the gold Polaris above |

Masterful depth frame: 07, real perspective through akthree: a low oblique camera 150 km southwest of Kodiak Island at 54.6 km height, fov 40, the island modelled as a lit plaster relief with shadow-mapped lee, the near coast defocused off the bottom edge, exp2 aerial fog grading the far sea to plate black behind the quote, occlusion of ridge over ridge. Built first.
Tonal arc: dark plate on 01 and 02, it lifts on 03 as the stippled slope and the gold track fill the band, a mid key on 04 where the merged waterline field covers the frame, mid on 05, it falls to a quiet dark breather on 06, the brightest frame is 07 (the raking light on the plaster relief fills the lower half, the lit peak on 07), a mid key on 08 from the lit terraces, and the darkest frame is 09, the night close under the Polaris.
Per-frame craft checks: the largest land or sea object runs off at least two edges on every frame; the land silhouette is read flat black at 160 px before any shading; waterlines are never the only thing on a frame (each frame's primary mark above is its own); a craft cycle, if owed, spends itself deep on the flattest frame (06 or 08 first), never light on five.

## SLIDE 01 COVER

1. **Beat.** Hook, the rate on a new base. New fact: the 1.65 percent fee (C03) now has 2027 prices (C01, C05). Inherits nothing. Plants: what are the prices? (Unimak's rings cut by the right edge; no price shows.) Link out THEREFORE.
2. **COPY**
- kicker `UPDATE` (6 chars)
- numeral `1.65 percent.` (C03), 13 chars, line 1 `1.65`, line 2 `percent.`
- subline `NMFS just set the 2027 prices it's charged on.` (C01, C05, C03), 46 chars, two lines `NMFS just set the 2027` / `prices it's charged on.`
- place labels `UNALASKA`, `DUTCH HARBOR` (gazetteer)
- wordmark `ALASKA.AI`
- counter `01 / 09`
- coordinates footer `53°52'N 166°32'W` (Unalaska, gazetteer, minutes rounded)
- site fixture `alaskaaihq.com`
- Cover word count 12 (kicker 1, numeral 2, subline 9). Labels, wordmark, counter, coordinates and site are fixtures.
3. **Reader takeaway.** The observer fee is still 1.65 percent, and NMFS has just set the 2027 prices it is charged on.
4. **Layout map.** Twelfths on a 74 px column grid inside x 96 to 984. Wordmark columns 1 to 3, baseline 104; counter right-aligned at x 984, baseline 104. Kicker columns 1 to 4, cap-top y 120. Numeral columns 1 to 8 (x 96 to 760), y 150 to 520, two lines (`1.65` 230 px, `percent.` 120 px). Subline columns 1 to 9 (x 96 to 860), y 548 to 650, two lines at 44 px. Chart below: Unalaska Island centre (-166.75, 53.85) at screen (430, 930); Dutch Harbor at about (560, 900). Focal point: the gold ring around Unalaska Island, lower-left third intersection (360, 900). Eye path: numeral, subline, gold ring, Unimak's cut rings at the right edge. Quiet zone: the flat sea plate under the type, x 80 to 900, y 110 to 670 (knockout). Grid violation: the numeral's `1.65` runs to column 8.
4a. **Lower-third treatment.** The bottom band carries Unalaska Island's raised land plate and the full waterline field around it: the DEM hillshade lit from azimuth 315 with lee on the southeast faces, the island lifted off the sea by its drop shadow and ambient, and the hundred engraved grooves running from the coast to the frame's left, right and bottom edges with alpha falling seaward, so the lowest third is modelled relief and lit line-work, with the gold 1.65 isoline closed around the island and Unimak's waterlines cut at the right edge.
5. **Depth plan.** Layers: plate black base; sea plate with grain tile; waterline grooves (silver stroke plus lit lip, alpha by index); the land plate's ambient and drop shadow; the land plate with hillshade; the coastline 1.25 px; the gold isoline and band (SVG after grade); labels on knockouts; DOM type; grain. Cues: occlusion (land plate over grooves), shadow (drop shadow off the plate toward 135 degrees), relief (hillshade light and lee), atmosphere (groove alpha falling with index, deep water quiet), micro-emboss (each groove's lit lip). Focal plane: the island's coast. 2D only.
6. **Continuity device state.** Gold: the closed 2 px isoline at 9.9 px off Unalaska Island's coast, the band between coast and isoline filled gold at 35 percent. Needle: local north at (-166.75, 53.85), about 8 to 9 degrees clockwise of screen up (the conic's convergence west of 154; computed, not typed). Tease: Unimak Island's coast enters at x 1040 to 1080 and its waterlines are cut by the right edge; 02 opens on Unimak.
7. **Technique stack.** Rendering mode: 2D canvas at 2x plus SVG overlay. Projection per the shared chart recipe, `AKGeo.zoomTo` putting (-166.75, 53.85) at (430, 930), zoom for 270 px per 100 km [design]. DEM `AKCOR.loadDEM(assets, 'ak-npacific-dem')`. Mask: height > 0 m, connected components under 2 square km dropped. `AKS.edt` (akstack.js) on the 720 by 900 copy, 1.5 px Gaussian first; `d3.contours` thresholds k times 2 px on the third-resolution grid for k = 1 to 100 (6 px at full); two Chaikin passes; stroke 0.75 px #B4C3CC, lip 0.5 px #DCE6EC offset (-0.35, -0.35), alpha 0.55 - 0.51 (k - 1)/99. Hillshade az 315 el 35 z-factor 3 over the land, ramp #04080D to #2B3B48. Drop shadow 4 px toward 135, blur 10 px, #020509 at 0.6; ambient 28 px at 0.25. Knockout mask from `AK.textRects` dilated 28 px, feathered 6 px. Grain `AK.grainTile` as a repeating CSS background on a DOM div at 0.07. `AKPOST.grade` then gold in SVG.
8. **Data-in-art mapping.** C03: 100 waterlines at 6 px pitch stand for 100 percent of ex-vessel value; the gold isoline sits at 1.65 times the pitch, 9.9 px [design, the drawing's scale for C03]. The cover numeral prints the same value.
9. **Palette.** Sea plate #07101A; grooves #B4C3CC and #DCE6EC; land #04080D to #2B3B48; coast #F4F8FF; gold #FFC72C on the isoline and band only. Text #F4F8FF on #07101A about 17:1; subline #F4F8FF; labels #A7B4BC on #07101A about 9:1; kicker #A7B4BC. Gold: the isoline and band only.
10. **Type spec.** Kicker JetBrains Mono 500 26 px caps +8 percent #A7B4BC, left x 96, cap-top 120. Numeral Manrope wght 600, `1.65` 230 px leading 0.92 tracking -3 percent, `percent.` 120 px, #F4F8FF, `AK.fitText` 210 to 240 in 660 by 240 (maxLines 1 per line), left. Subline Manrope 500, 44 px, leading 1.15, #F4F8FF, max width 760 px, `AK.fitText` 40 to 46, maxLines 2 at the given break. Labels Manrope 500 caps +6 percent 26 px #A7B4BC, on knockouts. Counter and wordmark JetBrains Mono 500 22 px #A7B4BC. Footer and site JetBrains Mono 400 20 px #46545F.
11. **Iconography/anchor spec.** Anchor: Unalaska Island from the npacific DEM, conic equal area at 270 px per 100 km [design], island about 260 px across. Dutch Harbor a 6 px snow point with a 1 px leader to its label. Furniture: neatline, 30 minute longitude ticks, needle at (930, 1180), scale bar `100 KM` 270 px at (680, 1236) [design], coordinates footer at baseline 1300 right.
12. **Reference intent.** A nineteenth century Admiralty chart plate, re-engraved by a machine that knows the exact distance to shore.
13. **Risk flags.** The 1.65 band at 9.9 px could vanish at 432 px (stroke the isoline 2 px and fill the band at 35 percent; check at thumb). Stair-stepped contours at 1/3 resolution (Chaikin twice, then check the 2x render at 100 percent). The numeral's foot could collide with the island's northern waterlines (knockout dilated 28 px; the island's north coast sits below y 760). Small islets clutter the field (drop under 2 square km). Gold drifting toward lemon (SVG after the grade).
14. **Acceptance checklist.**
- [ ] numeral and subline sit on flat sea plate; no groove inside 28 px of any text rect
- [ ] the gold isoline is closed around Unalaska Island and reads at 432 px
- [ ] Unimak's waterlines are cut by the right edge
- [ ] Unalaska Island's hillshade shows lit northwest faces and lee
- [ ] groove alpha visibly falls from coast to open sea
- [ ] cover word count 12; subline in exactly two lines at the given break
- [ ] gold appears only on the isoline and band
- [ ] `UNALASKA` and `DUTCH HARBOR` labels clear of coast and waterlines

## SLIDE 02

1. **Beat.** Payoff. Inherits: what are the prices? Answers with the two prices people know. New fact: halibut $9.05 (C09) and sablefish $2.33 (C10), with their weight basis (C71), effective January 1st (C05). Plants: the bill doesn't start then. Link out BUT.
2. **COPY**
- kicker `2027 STANDARD PRICES` (C01), 20 chars
- headline line 1 `Halibut $9.05.` (C09), 14 chars
- headline line 2 `Sablefish $2.33.` (C10), 16 chars
- body `Those are the 2027 Alaska-wide standard prices for the observer fee. Halibut is priced by headed and gutted weight, sablefish by round weight.` (C09, C10, C71, C01), 141 chars, 24 words
- open loop, last line `They take effect January 1st, 2027. The bill doesn't.` (C05), 53 chars, 9 words (copywriter correction, Phase 6: year kept to match the caption; at 34 px it should hold one line, if it wraps drop the loop to 32 px and keep the year)
- place labels `UNIMAK ISLAND`, `SHISHALDIN VOLCANO` (gazetteer)
- counter `02 / 09`
- coordinates footer `54°46'N 164°11'W` (Unimak Island)
- site fixture `alaskaaihq.com`
- Body plus loop 32 words.
3. **Reader takeaway.** 2027's halibut price is $9.05 and sablefish $2.33, each on its own weight basis, from January 1st.
4. **Layout map.** Kicker columns 1 to 5, cap-top 120. Headline columns 1 to 8 (x 96 to 760), y 150 to 370, two lines at 96 px. Body columns 1 to 9 (x 96 to 860), y 400 to 545, 34 px. Loop line columns 1 to 9, y 566 to 612, Manrope 500 34 px #F4F8FF. Chart: Unimak Island centre (-164.2, 54.77) at (480, 920), Shishaldin at about (540, 930). Focal point: Shishaldin's lit cone at the lower-centre (540, 930). Eye path: headline, loop line, the cone, the open gold isoline at the right edge. Quiet zone: flat sea plate under the type, y 110 to 630. No grid violation.
4a. **Lower-third treatment.** The bottom band carries Unimak Island as an engraved white-line intaglio: the burin lay follows the DEM's slope, swells into lit lines on the northwest faces of Shishaldin and the island's ridges and thins to near-solid plate in lee, the island lifted on its drop shadow above the waterline grooves, which run on to the left, right and bottom edges with alpha falling seaward; the Alaska Peninsula's west tip and the open gold isoline are cut by the right edge.
5. **Depth plan.** Layers: plate black; sea plate with grain; waterline grooves; the land drop shadow and ambient; the engraved land surface (akengrave white-line on the DEM height raster); coast; gold isoline (SVG); labels; DOM type; grain. Cues: occlusion (land over grooves), shadow (drop shadow), relief (the burin lay's swell and thinning by light), atmosphere (groove alpha falloff), scale (the cone's summit lines tight, the lowlands open). Focal plane: Shishaldin's summit. 2D only.
6. **Continuity device state.** Gold: the 1.65 isoline around Unimak, OPEN where the right edge cuts the island's east end. Needle: local north at (-164.2, 54.77), about 7 degrees clockwise (computed). Tease: the Peninsula's west tip enters at x 1000 and its waterlines run off right; the loop line plants 03's lag.
7. **Technique stack.** Rendering mode: 2D canvas at 2x, because the burin lay is the deck's finest land mark and needs no GPU. Projection and DEM per the shared chart recipe, (-164.2, 54.77) at (480, 920). Waterlines as 01. Land: `akengrave.js` (needs `akcolor.js` loaded first) white-line surface on the npacific height raster resampled to the window at 2x: lay angle along the contour, line pitch 3.2 px, swell 0.4 to 1.6 px by Lambert term (az 315 el 35), lee thinning to 0.2 px, seed 20261229, reserves punched under every label box. Knockout as 01. Drop shadow as 01. `AKPOST.grade`, gold in SVG.
8. **Data-in-art mapping.** None on this frame beyond C03's gold isoline at 9.9 px [design]. The prices are type, never drawn as lengths, because halibut and sablefish sit on different weight bases (C71) and a shared scale would invite a false comparison.
9. **Palette.** Sea #07101A; grooves #B4C3CC/#DCE6EC; burin ink #DCE6EC on land plate #0B1520; coast #F4F8FF; gold #FFC72C isoline only. Headline #F4F8FF on #07101A about 17:1; body #F4F8FF; loop #F4F8FF; kicker #A7B4BC.
10. **Type spec.** Kicker JetBrains Mono 500 26 px caps +8 percent #A7B4BC. Headline Manrope wght 560, 96 px, leading 1.02, tracking -2 percent, #F4F8FF, `AK.fitText` 88 to 100 in 680 by 220, maxLines 2 at the given break. Body Manrope 400 34 px, leading 47 px, max width 760, #F4F8FF. Loop Manrope 500 34 px #F4F8FF. Labels Manrope 500 caps +6 percent 26 px #A7B4BC on knockouts.
11. **Iconography/anchor spec.** Anchor: Unimak Island from the npacific DEM, about 300 px long. Shishaldin a 6 px snow triangle at its summit point with a 1 px leader to its label. Furniture: neatline, ticks, needle, scale bar `100 KM` [design], coordinates footer.
12. **Reference intent.** A Bewick-school white-line engraving of a volcano island, set into an Admiralty chart.
13. **Risk flags.** At z7 Shishaldin's cone is only a few DEM cells (sampleCubic plus the burin swell carries it; if it reads as a blob at 432 px, add the summit triangle only, never invented relief). Burin lay under labels (reserves punched). The open isoline could read as a render glitch (it opens exactly at the right edge, and the cut is the tease).
14. **Acceptance checklist.**
- [ ] headline in two lines, `Halibut $9.05.` / `Sablefish $2.33.`, within 20 percent in length
- [ ] no "per pound" anywhere on the frame
- [ ] the burin lay visibly swells on lit northwest faces and thins in lee
- [ ] Shishaldin's summit is the brightest land point
- [ ] the gold isoline is open only at the right edge
- [ ] the loop line is the last text line and reads at 432 px
- [ ] no groove or burin line inside 28 px of any text rect

## SLIDE 03

1. **Beat.** The lag. Inherits: the bill doesn't start January 1st. New fact: invoices by January 15th, 2028 (C06), due February 15th, 2028 (C07), and the plan's line that partial coverage runs mainly on the prior year's fees (C68). Plants: so what does that fee pay for? Link out BUT (the answer turns the deck).
2. **COPY**
- kicker `THE BILL` 8 chars
- headline line 1 `The bill for 2027 landings` (C06, C07), 26 chars
- headline line 2 `comes in 2028.` (C06, C07), 14 chars
- body `NMFS sends invoices to processors and registered buyers by January 15th, 2028. Fees are due by February 15th, 2028. The final 2027 plan says partial coverage runs mainly on fees from the prior year's landings.` (C06, C07, C68), 210 chars, 36 words
- open loop, last line `So what does that fee pay for?` (no fact), 30 chars
- timeline labels `JANUARY 1ST, 2027` (C05, copywriter correction, Phase 6: a bare JANUARY 1ST on a track with two 2028 dates reads as 2028), `JANUARY 15TH, 2028` (C06), `FEBRUARY 15TH, 2028` (C07)
- place labels `PORT MOLLER`, `BRISTOL BAY` (gazetteer)
- counter `03 / 09`
- coordinates footer `55°59'N 160°35'W` (Port Moller)
- site fixture `alaskaaihq.com`
3. **Reader takeaway.** The fee on 2027 landings is billed in January 2028 and due in February 2028.
4. **Layout map.** Kicker cap-top 120. Headline columns 1 to 10 (x 96 to 900), y 150 to 330, two lines at 80 px. Body columns 1 to 9, y 360 to 560, 34 px. Loop line y 580 to 626, Manrope 500 34 px. Chart: Port Moller (-160.58, 55.99) at (380, 800), the Bering coast above it, the Pacific shelf and slope below. Timeline band y 1080 to 1200 across the Pacific waterlines: the gold track from Port Moller's Pacific coast drops at x 300 to y 1130 and runs right to x 1080 (off the edge in the art; the dated terminal sits at x 960 inside the safe zone). Focal point: the gold terminal at February 15th, 2028, lower-right third (960, 1130). Eye path: headline, body, loop, the track from its start to the gold terminal. Quiet zone: the type block. Grid violation: the track crosses the safe zone's right edge as art only.
4a. **Lower-third treatment.** The bottom band carries the stippled Pacific shelf and slope south of the Peninsula: dot density read from the DEM's depth, sparse silver on the shallow shelf and dense ink-dark texture down the slope toward the trench, graded across the band to the left, right and bottom edges, with the gold timeline track and its month ticks laid across it on a knockout channel and the Peninsula's hillshaded land plate with lee above it.
5. **Depth plan.** Layers: plate black; sea plate; bathymetric stipple (the primary mark, under the waterlines); waterline grooves at reduced alpha (0.35 max) so the stipple reads; land drop shadow; Peninsula land plate with hillshade; coast; gold track and ticks (SVG); labels; DOM type; grain. Cues: depth gradient (stipple density by metres of water), occlusion, shadow, relief, atmosphere (groove alpha falloff). Focal plane: the track. 2D only.
6. **Continuity device state.** Gold: the 1.65 isoline leaves Port Moller's Pacific coast and straightens into the timeline track (2 px), 14 month ticks (1 px silver, 10 px tall), a hair tick at January 15th, 2028 and the gold terminal dot (8 px) at February 15th, 2028. Needle: local north at (-160.58, 55.99), about 4 degrees clockwise. Tease: the track runs off the right edge; the loop line asks what the fee pays for.
7. **Technique stack.** Rendering mode: 2D canvas at 2x plus SVG. Projection per recipe, (-160.58, 55.99) at (380, 800). Stipple: `akstipple.js` field over the sea, density d = 0.02 + 0.9 * clamp(depth / 4000 m, 0, 1) dots per 4 px cell, dot radius 0.7 px, #B4C3CC at 0.6, Poisson-disc jitter seed 20261229, reserves from `AK.textRects` plus 28 px. NOTE akstipple and akstack both define the global `AKS`: this slide loads akstipple and must compute the distance transform with its own copy of the Felzenszwalb pass (24 lines, copied from akstack's `edt1d`, not the library) or load akstack after stipple has drawn and under another name; never both live at once. Waterlines as 01 at alpha 0.35 to 0.03. Hillshade as 01 on the Peninsula. Track: SVG path starting at x 300 on January 1st, 2027, its scale solved so the February 15th, 2028 terminal (day 410) lands at x 960, 660 px over 410 days, 1.61 px per day [design]; January 15th, 2028 (day 379) at x 910; labels stacked, `JANUARY 15TH, 2028` above the line at y 1100, `FEBRUARY 15TH, 2028` below at y 1176, both right-aligned to their ticks.
8. **Data-in-art mapping.** C05, C06, C07: the timeline at 1.61 px per day [design], January 1st, 2027 at x 300, January 15th, 2028 at x 910, February 15th, 2028 at x 960 (31 days, 50 px apart). Depth to stipple density from the DEM (a measured field, labelled as the sea floor, never as data about the fee).
9. **Palette.** Sea #07101A; stipple #B4C3CC at 0.6; grooves #B4C3CC at 0.35; land #04080D to #2B3B48; gold #FFC72C on the track, ticks at the two 2028 dates and the terminal only; month ticks #8A99A3. Text #F4F8FF on #07101A about 17:1; timeline labels #F4F8FF on knockouts.
10. **Type spec.** Kicker JetBrains Mono 500 26 px. Headline Manrope wght 560, 80 px, leading 1.02, `AK.fitText` 76 to 86 in 800 by 180, maxLines 2. Body Manrope 400 34 px leading 47. Loop Manrope 500 34 px. Timeline labels JetBrains Mono 500 26 px caps, #F4F8FF. Place labels Manrope 300 caps +12 percent 26 px (Bristol Bay, water) and Manrope 500 caps 26 px (Port Moller, land).
11. **Iconography/anchor spec.** Anchor: the Peninsula at Port Moller and the shelf from the npacific DEM. Port Moller a 6 px point, leader 1 px. The track is a chart course line: gold 2 px, round caps, ticks perpendicular. Furniture: neatline, ticks, needle, scale bar, footer.
12. **Reference intent.** A survey sheet's sounding stipple with a ship's track laid across it in the navigator's gold.
13. **Risk flags.** The AKS global clash (stated in 7). Stipple under the timeline labels (reserves). The two 2028 labels 50 px apart could collide (stacked above and below the line). Gold track reading as a coastline (it is straight, ticked and ends in a terminal dot).
14. **Acceptance checklist.**
- [ ] stipple is visibly denser down the slope than on the shelf
- [ ] the gold track starts at Port Moller's coast and ends in the terminal at February 15th, 2028
- [ ] the two 2028 labels don't collide and read at 432 px
- [ ] headline in two lines at the given break
- [ ] loop line `So what does that fee pay for?` is the last text line
- [ ] no stipple or groove inside 28 px of any text rect
- [ ] gold only on the track, its two 2028 ticks and the terminal

## SLIDE 04 TURN

1. **Beat.** THE TURN. Inherits: what does that fee pay for? Answers it (observers and EM systems in partial coverage, C04), then turns the deck: the fee notice's only AI is the Aleutian Islands (C72), and it never mentions artificial intelligence. New fact: C72 and C04. Plants: the artificial kind is in a different document. Link out THEREFORE.
2. **COPY**
- kicker `THE NOTICE` 10 chars
- headline line 1 `The fee notice's only AI` (C72), 24 chars
- headline line 2 `is the Aleutian Islands.` (C72), 23 chars
- body `The fee funds observers and electronic monitoring systems in partial coverage. The notice never mentions artificial intelligence.` (C04, C72), 129 chars, 18 words
- open loop, last line `The artificial kind is in a different NMFS document.` (C65 context), 52 chars, 9 words
- legend entry, verbatim, in a chart legend box `AI = Aleutian Islands subarea` (C72)
- place labels `ALEUTIAN ISLANDS`, `UNALASKA` (gazetteer)
- counter `04 / 09`
- coordinates footer `53°00'N 169°30'W` (window centre, chain)
- site fixture `alaskaaihq.com`
- Body plus loop 27 words.
3. **Reader takeaway.** The only "AI" in the fee notice stands for the Aleutian Islands; the fee pays for observers and monitoring systems.
4. **Layout map.** Kicker cap-top 120. Headline columns 1 to 10, y 150 to 330, two lines at 82 px. Body columns 1 to 9, y 360 to 460. Loop y 482 to 528. Chart pulled back: window centre (-169.5, 53.0) at (540, 930), 90 px per 100 km [design]; the chain arcs from about (120, 1080) to (1080, 760). Aleutian Islands label anchor (-173.50, 52.10) at about (300, 1010). Legend box at x 560 to 960, y 600 to 690: 1 px #8A99A3 border, mono entry inside; a declared `__akLeaders` polyline 1 px #B4C3CC from the box's left edge (560, 645) to the ALEUTIAN ISLANDS label anchor. Focal point: the legend box (760, 645), upper-right third. Eye path: headline, body, legend box, leader down to the chain, the small gold ring at Unalaska. Quiet zone: type block and legend box. Grid violation: the leader crosses the waterline field as art.
4a. **Lower-third treatment.** The bottom band carries the whole Aleutian chain wrapped in its merged waterline field: a hundred engraved grooves per island at 6 px pitch that meet along the medial lines between islands and nest into one envelope around the chain, lit lips toward the key and alpha falling seaward, so the band reads as stones dropped into still water; the islands are small hillshaded relief plates with lee, and the field runs off the left, right and bottom edges with the Peninsula cut at right.
5. **Depth plan.** Layers: plate black; sea plate; the merged waterline field (the primary mark); land plates with hillshade and a 2 px drop shadow (the islands are small at this scale); coast 1 px; gold isoline at Unalaska (SVG); legend box and leader (SVG); labels; DOM type; grain. Cues: atmosphere (alpha falloff seaward), occlusion (land over field), shadow, relief, scale (the change of scale from 03 to 04 is the turn). Focal plane: the chain. 2D only.
6. **Continuity device state.** Gold: only the 1.65 isoline around Unalaska Island (where 01 began), 1.5 px at this scale; the AI legend and its leader are silver, never gold. Needle: local north at (-169.5, 53.0), about 11 degrees clockwise. Tease: the Peninsula runs off the right edge; the loop line names a different document.
7. **Technique stack.** Rendering mode: 2D canvas at 2x plus SVG. Projection per recipe at 90 px per 100 km [design], (-169.5, 53.0) at (540, 930). The window's west edge sits at about -176.2 and the npacific DEM starts at -176.0: the 0.2 degree sliver west of the DEM is sea plate with no land drawn and no label (stated, never filled). Waterlines: pitch held at 6 px on screen, so at this scale the field reaches 667 km; `AKS.edt` on 720 by 900; `d3.contours` 100 thresholds; Chaikin twice; alpha 0.55 to 0.04. Islands under 2 square km dropped. Hillshade on land. Legend box SVG. `__akLeaders` declared for the leader. Knockout as 01, also around the legend box.
8. **Data-in-art mapping.** C72: the legend entry is the notice's own footnote abbreviation, verbatim, and the leader ties it to the gazetteer's Aleutian Islands anchor. C03: the gold isoline at 9.9 px [design].
9. **Palette.** Sea #07101A; grooves #B4C3CC/#DCE6EC; land #04080D to #2B3B48; legend border #8A99A3; legend text #F4F8FF; leader #B4C3CC; gold #FFC72C on the Unalaska isoline only. Text #F4F8FF on #07101A about 17:1.
10. **Type spec.** Kicker JetBrains Mono 500 26 px. Headline Manrope wght 560, 82 px, leading 1.02, `AK.fitText` 78 to 88 in 820 by 180, maxLines 2. Body Manrope 400 34 px. Loop Manrope 500 34 px. Legend entry JetBrains Mono 500 28 px, #F4F8FF, inside the box with 20 px padding. Labels: `ALEUTIAN ISLANDS` Manrope 500 caps +12 percent 26 px, `UNALASKA` Manrope 500 caps 26 px, on knockouts.
11. **Iconography/anchor spec.** Anchor: the chain from the npacific DEM at 90 px per 100 km [design]. Legend box styled as a chart's abbreviation table (double top rule 1 px and 0.5 px). Furniture: neatline, ticks every 1 degree at this scale, needle, scale bar `500 KM` [design] 450 px, footer.
12. **Reference intent.** The abbreviations table on an Admiralty chart, with a leader drawn to the place the abbreviation means.
13. **Risk flags.** The headline could read as a gag (the body states the plain fact at once and the loop points to the real AI document). A gate reading "AI" as artificial intelligence (the legend decodes it verbatim, C72 is the guard claim). The chain is thin at this scale (the waterline envelope gives it mass; islands keep their hillshade). The DEM's west edge (sea plate, no land, stated in 7).
14. **Acceptance checklist.**
- [ ] the legend entry reads verbatim `AI = Aleutian Islands subarea`
- [ ] the leader runs from the legend to the ALEUTIAN ISLANDS label anchor and is declared in `__akLeaders`
- [ ] waterlines visibly merge between islands into one envelope
- [ ] gold only on the Unalaska isoline; legend and leader silver
- [ ] headline in two lines, within 20 percent in length
- [ ] no land drawn west of -176.0
- [ ] no groove inside 28 px of any text rect or the legend box

## SLIDE 05

1. **Beat.** What EM means, in the plan's words. Inherits: the artificial kind is in a different document. New fact: the final 2027 plan says EM in the North Pacific usually means video imagery and sensors, with catch, discard and compliance information after video review (C69). Plants: the same plan lists an AI project for that video. Link out THEREFORE.
2. **COPY**
- kicker `THE PLAN` 8 chars
- headline line 1 `In the plan's words,` (C69), 20 chars
- headline line 2 `EM here usually means video.` (C69), 28 chars
- body `NMFS's final 2027 plan says EM in the North Pacific usually means video imagery and sensors. Catch, discard and compliance information comes after video review.` (C69), 162 chars, 26 words
- open loop, last line `The same plan lists an AI project for that video.` (C65), 49 chars, 10 words
- counter `05 / 09`
- coordinates footer `56°54'N 157°30'W` (window centre, Alaska Peninsula)
- site fixture `alaskaaihq.com`
- Body plus loop 36 words. No place label prints (the gazetteer holds none inside this window); the footer locates it.
3. **Reader takeaway.** In NMFS's own plan, electronic monitoring in the North Pacific mostly means video that gets reviewed afterwards.
4. **Layout map.** Kicker cap-top 120. Headline columns 1 to 10, y 150 to 330, two lines at 82 px. Body columns 1 to 9, y 360 to 515. Loop y 536 to 582. Chart: window centre (-157.5, 56.9) at (560, 930); the Peninsula's mountain spine runs from lower-left (0, 1150) to upper-right (1080, 760); Bering coast above-left, Pacific coast below-right; Kodiak Island's west coast enters at the right edge around y 1000. Focal point: the brightest volcano face at about (620, 930). Eye path: headline, body, loop, the spine, the gold coast segment running off right. Quiet zone: type block.
4a. **Lower-third treatment.** The bottom band carries the Alaska Peninsula's mountain spine as engraved white-line intaglio: burin lay following the DEM's contours, swelling on lit northwest slopes and thinning in lee, raised on its drop shadow above the waterline grooves on both coasts, the gold isoline tracing the Pacific coast as a segment that runs off the right edge toward Kodiak Island's cut west coast, the field running off the left, right and bottom edges.
5. **Depth plan.** Layers: plate black; sea plate; waterline grooves on both coasts; land drop shadow and ambient; the engraved land (akengrave); coast; gold segment (SVG); DOM type; grain. Cues: occlusion, shadow, relief (burin swell and lee), atmosphere (groove falloff), scale (tight lay on peaks, open on lowlands). Focal plane: the spine. 2D only.
6. **Continuity device state.** Gold: the 1.65 isoline only along the Pacific coast, from x 200 to the right edge (a segment, open at both ends). Needle: local north at (-157.5, 56.9), about 2 degrees clockwise. Tease: Kodiak Island's west coast and its waterlines cut by the right edge; 06 opens on Kodiak.
7. **Technique stack.** Rendering mode: 2D canvas at 2x. Projection per recipe, (-157.5, 56.9) at (560, 930). Land: `akengrave.js` (after `akcolor.js`) on the npacific raster, lay along contours, pitch 3.0 px (finer than 02 so the two frames differ in grain), swell 0.4 to 1.5 px by Lambert (az 315 el 35), lee to 0.2 px, seed 20261230. Waterlines as 01. Knockout as 01. Grade, gold in SVG.
8. **Data-in-art mapping.** None beyond C03's isoline at 9.9 px [design]. Nothing on this frame depicts video, a camera, a screen or a reviewer (honesty rule).
9. **Palette.** As 02, gold on the Pacific segment only. Text #F4F8FF on #07101A about 17:1.
10. **Type spec.** Kicker JetBrains Mono 500 26 px. Headline Manrope wght 560, 82 px, leading 1.02, `AK.fitText` 78 to 88 in 840 by 180, maxLines 2. Body Manrope 400 34 px leading 47. Loop Manrope 500 34 px.
11. **Iconography/anchor spec.** Anchor: the Peninsula spine from the npacific DEM, about 1,300 px of it diagonal across the frame. Furniture: neatline, ticks, needle, scale bar `100 KM` [design], footer.
12. **Reference intent.** A white-line wood engraving of a mountain coast inset into a survey chart.
13. **Risk flags.** Looks like 02 (different window, a diagonal spine rather than an island, finer lay pitch, a gold segment rather than a ring). The spine under the loop line (the spine is placed below y 700 at the text column). Any temptation to illustrate "video" (none is drawn).
14. **Acceptance checklist.**
- [ ] the spine runs diagonally lower-left to upper-right and off both edges
- [ ] burin lay swells on lit slopes and thins in lee
- [ ] the gold segment follows the Pacific coast only and runs off right
- [ ] Kodiak Island's coast is cut by the right edge
- [ ] nothing on the frame depicts a camera, screen, box or detection
- [ ] "video" is attributed to the plan in the copy
- [ ] no burin line or groove inside 28 px of any text rect

## SLIDE 06 BREATHER

1. **Beat.** The rest beat, and the AI project in its own words. Inherits: the same plan lists an AI project. New fact: the project's title (C65) and that it is one of five EM projects NMFS intends to support in 2027 (C67). Plants: read the clause in front of the list. Link out BUT.
2. **COPY**
- quote, set light, three lines `"Scaling AI tools to Modernize Data Collections` / `and Analytical Practices of` / `Electronic Monitoring Videos"` (C65, verbatim), 101 chars
- mono line `ONE OF FIVE EM PROJECTS NMFS INTENDS TO SUPPORT IN 2027` (C67, C65), 55 chars
- open loop, last line `Read the clause in front of the list.` (C66 pointer), 37 chars
- legend strip labels, five hollow rings, the fifth labelled `AI TOOLS FOR EM VIDEO` [design label, the C65 title shortened as a legend key] and the other four unlabelled
- place label `KODIAK ISLAND` (gazetteer)
- counter `06 / 09`
- coordinates footer `56°30'N 153°00'W` (window centre)
- site fixture `alaskaaihq.com`
- 33 words in all (quote 14, mono line 11, loop 8); the legend label is furniture.
3. **Reader takeaway.** NMFS's plan names an AI tools project for its EM video, one of five it intends to support.
4. **Layout map.** Quote columns 1 to 10 (x 96 to 900), y 380 to 560, Manrope 300 46 px. Mono line y 600 to 630. Loop y 664 to 710, Manrope 500 34 px. Chart: Kodiak Island at the top-left, island centre (-153.48, 57.40) at (250, 260), so its land plate fills the upper-left corner above and beside the quote's knockout; the open Gulf below to the bottom edge. Legend strip y 1150 to 1220: five hollow rings 36 px diameter, 1.25 px #B4C3CC, at x 120, 220, 320, 420, 520, the fifth's label to its right at x 556. Focal point: the quote's first line. Eye path: quote, mono line, loop, the five rings. Quiet zone: the whole middle band, sea with the outer waterlines at their faintest.
4a. **Lower-third treatment.** BREATHER, the deck needs a rest after three dense frames and before the verdict on 07: the bottom band is the open Gulf's waterline field at its quietest, grooves 60 to 100 off Kodiak's coast with lit lips at alpha 0.12 falling to 0.04, so the band is lit line-work with real tone, carrying the five hollow rings of the legend strip; `data-breather` is set on the slide body.
5. **Depth plan.** Layers: plate black; sea plate; waterline grooves (alpha falling to 0.04); Kodiak's land plate with hillshade and drop shadow at the top-left; coast; gold hairline isoline (SVG); legend rings (SVG); labels; DOM type; grain. Cues: atmosphere (the falloff is the frame's subject), occlusion (land over grooves), shadow, relief. Focal plane: the quote.
6. **Continuity device state.** Gold: reduced to a 1 px hairline isoline at 9.9 px around Kodiak Island (the rest beat). Five hollow silver rings in the legend strip (C67), all the same, none gold. Needle: local north at (-153.0, 56.5). Tease: Kodiak's eastern waterlines run off right; the loop line points at 07's clause.
7. **Technique stack.** Rendering mode: 2D canvas at 2x plus SVG. Projection per recipe at 270 px per 100 km [design], Kodiak Island centre at (250, 260). Waterlines as 01 but alpha 0.30 at line 1 falling to 0.04 (the breather's key is lower). Hillshade on Kodiak. Legend rings SVG. Knockout as 01. `data-breather` on the body.
8. **Data-in-art mapping.** C67: exactly five rings, the same size and state, because the staff clause (07) covers all five; only the fifth carries a label because the deck's story is the AI project. C03: the hairline isoline at 9.9 px [design].
9. **Palette.** Sea #07101A; grooves #B4C3CC at 0.30 to 0.04; land #04080D to #2B3B48; rings #B4C3CC; gold hairline #FFC72C. Quote #F4F8FF on #07101A about 17:1; mono #A7B4BC about 9:1; loop #F4F8FF.
10. **Type spec.** Quote Manrope wght 300, 46 px, leading 1.22, tracking -1 percent, #F4F8FF, straight double quotes, set by hand at the given breaks, max width 820, `AK.fitText` 42 to 48 maxLines 3. Mono line JetBrains Mono 500 26 px caps +8 percent #A7B4BC. Loop Manrope 500 34 px. Ring label JetBrains Mono 500 26 px caps #A7B4BC. `KODIAK ISLAND` Manrope 500 caps 26 px on a knockout.
11. **Iconography/anchor spec.** Kodiak Island from the npacific DEM at the top-left corner, running off the top and left edges. Rings as chart legend keys. Furniture: neatline, ticks, needle, scale bar `100 KM` [design], footer.
12. **Reference intent.** The open-water corner of a chart, where the engraver let the waterlines thin to nothing, with one quotation set in it.
13. **Risk flags.** A flat text frame (the scorer's known weak spot): the land plate in the corner and the lit waterlines carry real tone; if a critic still reads it flat, deepen the waterline lip contrast first, never add a scrim. Frame balance (declared breather). The quote's title case must stay as the source has it (verbatim).
14. **Acceptance checklist.**
- [ ] quote verbatim, straight double quotes, three lines at the given breaks
- [ ] exactly five rings, the same size and state, none gold
- [ ] Kodiak Island's land plate runs off the top and left edges with hillshade and lee
- [ ] waterline alpha visibly falls to near nothing toward the bottom right
- [ ] gold appears only as the 1 px hairline isoline
- [ ] `data-breather` set on the body
- [ ] no groove inside 28 px of any text rect

## SLIDE 07

1. **Beat.** The verdict, in the plan's own clause. Inherits: read the clause in front of the list. New fact: "Pending availability of staff resources" leads the list of all five (C66, C67). Plants: what is set fits on one card. Link out THEREFORE.
2. **COPY**
- kicker `THE CLAUSE` 10 chars
- headline, a straight-quoted verbatim, two lines `"Pending availability` / `of staff resources."` (C66), 40 chars (Phase 8, showrunner note 6: was three lines)
- body `That clause leads the plan's list of all five projects, the AI one included. The prices are set to the cent. The AI project waits on staff.` (C66, C67, C65, C09 to C16), 140 chars, 27 words
- open loop, last line `What is set fits on one card.` (no fact), 29 chars
- place label `KODIAK` (gazetteer, projected through the camera)
- counter `07 / 09`
- coordinates footer `57°47'N 152°24'W` (Kodiak)
- site fixture `alaskaaihq.com`
- Body plus loop 34 words.
3. **Reader takeaway.** The AI project, like all five, waits on NMFS staff; the prices don't wait.
4. **Layout map.** Kicker cap-top 120. Headline columns 1 to 9 (x 96 to 820), y 150 to 470, three lines at 96 px, over the fogged far sea (fully fogged above y 400 by the camera math in 5). Body columns 1 to 9, y 500 to 640, over fogged sea (transmittance under 0.2 above y 560; a knockout of the sea texture's grooves under the body rect keeps it flat). Loop y 660 to 706. The Kodiak relief model fills y 750 to 1350, island centre at screen (540, 880). Focal point: the lit ridge crest nearest the centre (560, 860). Eye path: quote, body, loop, the lit relief, the dashed ring. Quiet zone: the fog band y 110 to 720.
4a. **Lower-third treatment.** The bottom band carries the near half of the Kodiak Island relief model rendered in akthree: matte plaster terrain from the z10 DEM at 6x vertical exaggeration lit by a raking key from azimuth 315 at elevation 22, shadow-mapped lee valleys and lit ridge faces, the near coast and its sea-plate waterline grooves defocused by depth of field as they run off the left, right and bottom edges, the gold isoline projected around the coast.
5. **Depth plan.** Scene: world units km; x east, y up, z south. DEM `ak-kodiak-dem` (-156.3 to -151.8, 56.501 to 59.0) as a PlaneGeometry 750 by 833 segments, 267 by 278 km (59.4 km per degree of longitude at 57.75 N, 111.2 per degree of latitude), centred at (-154.05, 57.75), heights times 6 (Kodiak's high point about 1.36 km becomes 8.2 units). Island centre (-153.48, 57.40) maps to (33.9, 0, 38.9). Camera: 150 km horizontal from the island centre at bearing 225 (southwest), offset (-106, +106) so position (-72.1, 54.6, 144.9), lookAt (33.9, 0, 38.9); pitch -20 degrees (54.6 = 150 tan 20); PerspectiveCamera fov 40 vertical, so f = 675 / tan 20 = 1855 px; `setViewOffset` shifts the principal point down 205 px so the island centre lands at y 880. Horizon y = 880 - 1855 tan 20 = 880 - 675 = 205. Depression to screen y: y 400 gives tan(δ - 20) = (400 - 880) / 1855 = -0.259, δ = 5.5 degrees, distance 54.6 / tan 5.5 = 567 km; with FogExp2 density 0.0035 per km the transmittance there is exp(-(1.98)^2) = 0.02, so the quote sits on plate black fog. y 600: δ = 11.4, 271 km, transmittance 0.41. The island's near coast (about 110 km) at δ = 26.4, y = 880 + 1855 tan 6.4 = 1088; its far coast (about 190 km) at δ = 16, y = 750. Sea: a 2000 by 2000 km plane at y 0 under the model, its CanvasTexture the waterlines of this coast (1.5 km pitch [design], 60 lines). Layers: fog; far sea; island relief; near sea; depth of field (aperture so the near coast below y 1150 blurs to about 6 px); grade; SVG gold isoline and dashed ring; DOM type; grain. Cues: perspective, occlusion (ridge over ridge), shadow-mapped lee, aerial fog, depth of field. Focal plane: 150 km, the island centre.
6. **Continuity device state.** Gold: the 1.65 isoline around Kodiak Island, sampled in world coordinates and projected through `AKT.projectPoint` into SVG after the grade (2 px). A dashed silver ring at the 40th waterline [design], 12 on 12 dash #7E8E98, projected the same way, means pending. Needle: the needle on this frame is the projected north, drawn at the frame's lower right in SVG from projecting a north step at the island centre. Tease: the model's sea runs off right into fog; the loop line points at the card.
7. **Technique stack.** Rendering mode: lit 3D, because the verdict frame is the deck's masterful depth frame and the plaster relief is what turns a quote into a picture. `akthree.js` (three r170) via `AKT.setup(canvas, {w:1080, h:1350, supersample: 2})`, pixel ratio set before size. DEM through `AKCOR.loadDEM(assets, 'ak-kodiak-dem')`. MeshStandardMaterial colour #C9D3D9 roughness 0.92 metalness 0 (matte plaster); sea MeshStandardMaterial #07101A roughness 0.6 with the waterline CanvasTexture as its map at 4096 px. DirectionalLight azimuth 315 elevation 22 intensity 2.2, shadow map 4096, PCF soft, bias -0.0004; HemisphereLight sky #2B3B48 ground #03070C 0.25. FogExp2 #03070C 0.0035. Depth of field by a two-pass blur keyed to the depth buffer (near below 120 km). `AKT.snapshot(R).ok` checked. Fallback, designed in full: `akrelief.js` relit heightfield of the same DEM window in 2D at the same light, with the same layout, gold and ring drawn in SVG (the frame then loses its perspective and the CRAFT PLAN row is reconciled). `AKPOST.grade` then SVG.
8. **Data-in-art mapping.** C03: the gold isoline at the 1.65 offset of the sea texture's pitch [design]. C66: the dashed ring is the drawing's sign for "pending", [design], at the 40th waterline. The relief is real terrain (z10 DEM) at a stated exaggeration (6x [design]).
9. **Palette.** Fog and far sea #03070C; plaster lit #C9D3D9 under the grade to about #AEB9C0, lee #1A242C; sea #07101A; grooves in texture #B4C3CC at 0.4; gold #FFC72C isoline only; dashed ring #7E8E98. Quote #F4F8FF on #03070C about 19:1; body #F4F8FF on fog; loop #F4F8FF.
10. **Type spec.** Kicker JetBrains Mono 500 26 px. Quote headline Manrope wght 560, 96 px, leading 1.02, tracking -2 percent, straight double quotes, `AK.fitText` 90 to 100 in 740 by 330, maxLines 3 at the given breaks. Body Manrope 400 34 px leading 47, max width 760. Loop Manrope 500 34 px. `KODIAK` Manrope 500 caps 26 px on an `AK.canvasLabel` knockout at its projected point.
11. **Iconography/anchor spec.** Anchor: the Kodiak Island relief model from the z10 DEM, 6x exaggeration [design], camera as computed in 5. Kodiak a 6 px snow point projected from (-152.407, 57.790) with a 1 px leader. Furniture: neatline, needle (projected), footer. No scale bar (perspective has no single scale; stated).
12. **Reference intent.** A plaster relief model on a hydrographic office's table, lit low from the window, photographed with a long lens.
13. **Risk flags.** GPU snapshot failure (fallback in 7). Fog not dark enough behind the quote (the arithmetic gives transmittance 0.02 at y 400; verify by sampling L* under the quote rect). Shadow acne on steep relief (bias and PCF). The model's plane edges showing (the 2000 km sea plane and fog hide them; the DEM plane's edges sit inside the fog by 250 km). Gold isoline misregistered against the relief (project the world points and compare with the coast in the render on the contact sheet).
14. **Acceptance checklist.**
- [ ] `AKT.snapshot(R).ok` true; no black frame
- [ ] the quote sits on near-black fog, no relief or groove under any text rect
- [ ] ridges lit on northwest faces, lee valleys in shadow
- [ ] the near coast is defocused, the island centre sharp
- [ ] the gold isoline registers on Kodiak's coast within 3 px
- [ ] the dashed silver ring is visible and reads as dashed at 432 px
- [ ] quote headline in three lines at the given breaks, straight quotes

## SLIDE 08 KEEPABLE

1. **Beat.** The keepable card. Inherits: what is set fits on one card. New fact (it leads): the Pacific cod price spread by gear, $0.31 by pelagic trawl to $0.38 by non-pelagic trawl (C14, C16), then the full groundfish set (C11 to C16) with its unit (C70) and sources (C17, C18), and, if signed, what the fee comes to on a pound of pollock and of cod (C76, C77). Plants: the ask. Link out THEREFORE.
2. **COPY**
- kicker `THE PRICE CARD` 14 chars
- headline line 1 `Cod by pelagic trawl, $0.31.` (C14), 28 chars
- headline line 2 `By non-pelagic trawl, $0.38.` (C16), 28 chars
- card title `2027 STANDARD PRICES, ALASKA-WIDE` (C11 to C16, C05)
- card unit header `GROUNDFISH, PER POUND, ROUND WEIGHT` (C70)
- card gear column heads `HOOK-AND-LINE, POT OR JIG`, `NON-PELAGIC TRAWL`, `PELAGIC TRAWL` (C11 to C16)
- card row `POLLOCK` `$0.12` `$0.10` `$0.11` (C13, C12, C11)
- card row `PACIFIC COD` `$0.37` `$0.38` `$0.31` (C15, C16, C14)
- card box, separate, no bars `HALIBUT $9.05, HEADED AND GUTTED WEIGHT` (C09, C71) and `SABLEFISH $2.33, ROUND WEIGHT` (C10, C71)
- card fee header rule label `FEE 1.65 PERCENT OF EX-VESSEL VALUE` (C03)
- card fee line, C76 and C77 SIGNED (copy_bind: round weight beside every per-pound fee line) `At 1.65 percent, the fee on a round-weight pound of pollock is under a fifth of a cent. On a round-weight pound of Pacific cod, it's under two thirds of a cent.` (copywriter correction, Phase 6: 32 words, 159 chars, about three lines at Manrope 30 px on 888 px, so give the fee line about 40 px more than the y 900 to 970 slot and move the sources foot down to match; gold spans stay on `under a fifth of a cent` and `under two thirds of a cent`)
- card sources foot `Groundfish from CFEC gross revenue files, 2023 to 2025. Halibut and sablefish from the 2026 IFQ Buyer Report.` (C17, C18)
- place labels `HOMER`, `SELDOVIA`, `KACHEMAK BAY` (gazetteer)
- counter `08 / 09`
- coordinates footer `59°36'N 151°20'W` (Kachemak Bay)
- site fixture `alaskaaihq.com`
- No "AI" string anywhere on this frame (no Aleutian Islands row).
3. **Reader takeaway.** The whole 2027 groundfish price set on one card, cod from $0.31 to $0.38 by gear, with halibut and sablefish on their own weight basis.
4. **Layout map.** Kicker cap-top 120. Headline columns 1 to 10, y 150 to 320, two lines at 72 px. Card x 96 to 984, y 350 to 1050, on a flat sea plate knockout (no terrace under it): title row y 370; unit header y 418; fee header rule (gold, 2 px) at y 450 with its label; gear column heads y 480 to 540 at x 380, 600, 820 (right-aligned figures); POLLOCK row y 570 to 640 with cent bars under each figure; PACIFIC COD row y 670 to 740 with bars; halibut and sablefish box y 780 to 880 (1 px #8A99A3 border, no bars); fee line (pending) y 900 to 970; sources foot y 990 to 1040. Dot-bars: each groundfish figure carries a bar under it at 5 px per cent [design] (pollock 50 to 60 px, cod 155 to 190 px), left-aligned in its column, 6 px tall, round caps; the cod pelagic trawl and non-pelagic trawl bars (the headline's fact) are snow #F4F8FF, the other four silver #B4C3CC, and none is gold, because gold means the fee. Terraces: the Kachemak shore occupies y 1060 to 1350 and runs up the right edge x 980 to 1080 from y 350. Focal point: the cod row (600, 705). Eye path: headline, card title, cod row, pollock row, the boxed halibut and sablefish, the fee line, the terraces.
4a. **Lower-third treatment.** The bottom band carries the Kachemak shore as terraced paper-cut sheets from the z12 DEM: Homer Spit and the south shore at Seldovia stepped down into the bay, each terrace one waterline band of 6 px, lit by a heightfield shadow march from azimuth 315 so every riser has a lit lip and a dark lee and the pit floors carry ambient occlusion, the sheets running off the left, right and bottom edges under the card's foot, with HOMER and SELDOVIA labelled on knockouts.
5. **Depth plan.** Layers: plate black; ink ground (`AKS.inkGround`); the terraced sheets (stepped bands of the coast's signed distance, each step 6 px, 14 steps seaward and 8 landward of the coast); their self-shadow from the heightfield march; the lamp pool (L* 35 to 45 in the band, so the terrace shadows read on a lit ground, per technique 107's note); card plate area (flat sea plate #07101A, knockout); card type and dot-bars (DOM and SVG); gold header rule (SVG); labels; grain. Cues: occlusion (sheet over sheet), shadow (each terrace's self-shadow), relief (stepped heights), light (the lamp pool), atmosphere (terraces seaward fall in value). Focal plane: the card. 2D only.
6. **Continuity device state.** Gold: only the card's fee header rule (2 px, x 96 to 984 at y 450) and (C76 and C77 signed) the two fee figures' words `under a fifth of a cent` and `under two thirds of a cent` in gold. Needle: local north at (-151.35, 59.6), about 2 degrees counterclockwise. Tease: the terraces run off right; the card's foot leads into the ask.
7. **Technique stack.** Rendering mode: 2D canvas at 2x plus DOM table. Projection per recipe zoomed to 900 px per 100 km [design] for the z12 window, Kachemak Bay (-151.35, 59.61) at (540, 1180). DEM `AKCOR.loadDEM(assets, 'ak-kachemak-dem')`. Mask height > 0 m. `akstack.js`: `AKS.edt` on the mask, then `AKS.terrace` with bands of 6 px, 22 steps, lamp az 305 el 26 per the module (house default; the deck's key is 315, a 10 degree difference stated and accepted for the module's tuned shadow march), `AKS.inkGround` base, `AKS.pool` lamp pool centred (700, 1250) radius 520 at L* 40. Card: DOM table, JetBrains Mono tabular figures, flat #07101A plate under it (the terraces are masked out of the card rect plus 28 px). Dot-bars SVG. Do not load `akstipple.js` on this slide (global AKS clash). `AKPOST.grade` then gold in SVG.
8. **Data-in-art mapping.** C11 to C16: dot-bars at 5 px per cent [design] under each groundfish figure, one shared scale across both rows (pollock $0.10 = 50 px to cod $0.38 = 190 px). C09, C10, C71: halibut and sablefish in their own box with no bar and no shared axis, each with its weight basis, so nothing invites a cross-unit comparison. Terrace step = 6 px, the deck's waterline pitch [design].
9. **Palette.** Ink ground #03070C; terrace lit #2B3B48 to #4A5A66 in the lamp pool, risers lee #04080D; card plate #07101A; card rules #8A99A3; figures #F4F8FF; dot-bars #B4C3CC, the two headline bars #F4F8FF; gold #FFC72C header rule and pending fee words only. Figures #F4F8FF on #07101A about 17:1; column heads #A7B4BC about 9:1.
10. **Type spec.** Kicker JetBrains Mono 500 26 px. Headline Manrope wght 560, 72 px, leading 1.04, `AK.fitText` 68 to 76 in 880 by 170, maxLines 2 at the given break. Card title JetBrains Mono 500 28 px caps +8 percent #F4F8FF. Unit header and fee rule label JetBrains Mono 400 26 px caps #A7B4BC. Gear heads JetBrains Mono 500 26 px caps, two lines where needed (`HOOK-AND-LINE,` / `POT OR JIG`), #A7B4BC, right-aligned. Row labels Manrope 500 30 px caps. Figures JetBrains Mono 500 36 px tabular #F4F8FF, right-aligned. Box lines Manrope 500 30 px. Fee line Manrope 400 30 px #F4F8FF (gold words as DOM spans). Sources foot Manrope 400 26 px #A7B4BC.
11. **Iconography/anchor spec.** Anchor: the Kachemak shore from the z12 DEM as terraces. HOMER and SELDOVIA 6 px points with 1 px leaders, KACHEMAK BAY as a water name (Manrope 300 caps +12 percent). Card styled as a chart cartouche: double rule top and bottom, 1 px border. Furniture: neatline, needle, footer.
12. **Reference intent.** A harbourmaster's price board set into the cartouche of a coastal chart, with the coast below cut from stacked card.
13. **Risk flags.** Card density at thumb size (the title and cod row must read at 432 px; everything else is the save). Gear heads wrapping badly (two-line heads given). The pending fee line (cut if killed; the card then closes on the sources foot, and the frame's vertical rhythm closes up 90 px). Terrace shadows unreadable on a dark ground (the lamp pool at L* 40 first). The AKS global clash (never load akstipple here). No "AI" anywhere.
14. **Acceptance checklist.**
- [ ] headline in two lines at the given break, both prices correct
- [ ] the card's six groundfish figures match C11 to C16 by gear
- [ ] halibut and sablefish sit in their own box, no bars, weight basis printed, no "per pound"
- [ ] "per pound, round weight" appears only on the groundfish header
- [ ] no "AI" string anywhere on the frame
- [ ] terraces show lit lips and dark risers and run off three edges
- [ ] gold only on the fee header rule and (if signed) the fee words
- [ ] no terrace or groove inside 28 px of the card or any text rect

## SLIDE 09 CLOSE

1. **Beat.** The single ask. Inherits the card. New fact: none (a close). Plants nothing; the deck ends. No source note anywhere on the frame.
2. **COPY**
- headline `Save the 2027 price card.` (C05 context), 25 chars, one line
- wordmark `ALASKA.AI` (large, the close's brand lockup)
- place labels `CORDOVA`, `PRINCE WILLIAM SOUND` (gazetteer)
- counter `09 / 09`
- coordinates footer `60°33'N 145°45'W` (Cordova)
- site fixture `alaskaaihq.com`
3. **Reader takeaway.** Keep the 2027 price card.
4. **Layout map.** Headline columns 1 to 10, y 380 to 470, Manrope 560 76 px, one line. Wordmark lockup y 520 to 600, JetBrains Mono 500 40 px +12 percent, with the gold Polaris (a 4-point glyph, 36 px) at its right. Chart: Cordova (-145.76, 60.54) at (420, 1000); the mountain front above Cordova fills y 700 to 960 across the frame; Prince William Sound to the left; the Gulf below. Focal point: the Polaris (790, 560). Eye path: headline, wordmark and Polaris, the hachured front, Cordova's fading isoline. Quiet zone: y 110 to 650 night sea plate.
4a. **Lower-third treatment.** The bottom band carries the night chart at Cordova: the coast's waterline grooves at their lowest key running off the left, right and bottom edges, Cordova's isoline closing and fading, and above them the hachure field of the mountain front graded from dense dark lee hachures to sparse lit ones, its foot dissolving into the waterline field, so the lowest third is lit line-work with modelled tone at the deck's darkest value.
5. **Depth plan.** Layers: plate black; sea plate; waterline grooves (alpha 0.35 to 0.03); land drop shadow; hachure field on land (akhachure slope and aspect from the DEM); coast; the fading gold isoline (SVG); the Polaris (SVG); labels; DOM type; grain. Cues: relief (hachure density by slope and aspect), shadow (lee hachures dark), occlusion, atmosphere (groove falloff), scale. Focal plane: the Polaris and wordmark.
6. **Continuity device state.** Gold: Cordova's 1.65 isoline closed and faded to 30 percent; the north needle becomes the gold Polaris beside the wordmark (the needle's line is gone from the lower right). Tease: none; the deck ends.
7. **Technique stack.** Rendering mode: 2D canvas at 2x. Projection per recipe, Cordova at (420, 1000), 270 px per 100 km [design]. DEM npacific. `akhachure.js` field: hachure length 6 to 18 px by slope, density by slope times (1 - Lambert at az 315 el 35), stroke 0.8 px #B4C3CC, seed 20261229, reserved under labels. Waterlines as 01 at alpha 0.35 to 0.03. Grade, gold in SVG.
8. **Data-in-art mapping.** None; the close's argument is the ask. C03's isoline at 9.9 px [design].
9. **Palette.** Sea #03070C to #07101A; hachures #B4C3CC; land #04080D; gold #FFC72C on the fading isoline and the Polaris only. Headline #F4F8FF on #07101A about 17:1; wordmark #F4F8FF.
10. **Type spec.** Headline Manrope wght 560, 76 px, tracking -2 percent, `AK.fitText` 70 to 80 in 880 by 100, maxLines 1. Wordmark JetBrains Mono 500 40 px caps +12 percent #F4F8FF. Labels `CORDOVA` Manrope 500 caps 26 px, `PRINCE WILLIAM SOUND` Manrope 300 caps +12 percent 26 px.
11. **Iconography/anchor spec.** Anchor: the mountain front above Cordova from the npacific DEM in hachure. Cordova 6 px point, 1 px leader. Polaris 4-point glyph in gold. Furniture: neatline, ticks, scale bar `100 KM` [design], footer. No source note, no "sources in comments".
12. **Reference intent.** The last sheet of a chart folio at night, with the brand's star where the needle was.
13. **Risk flags.** A thin close (the hachured front and the night waterlines carry tone). Any source note (none prints, `copy_sync_check.py` enforces). The Polaris drifting to lemon (SVG after the grade).
14. **Acceptance checklist.**
- [ ] one headline line, the single ask, no second ask
- [ ] no source note or "sources in comments" string
- [ ] hachures dense in lee and sparse on lit slopes
- [ ] gold only on the faded isoline and the Polaris
- [ ] the darkest frame of the deck by mean value
- [ ] site fixture present at the bottom left

## BUILD RECONCILIATION

Every dossier number the build changed, and every Phase 8 showrunner fix (out/2026-12-29/showrunner_notes_art.md), measured off the renders of 2026-12-30. Critics judge the render against these numbers, not the dossier's originals.

| slide | dossier said | the build ships |
|---|---|---|
| all | knockout: every mark stops 28 px short of each text rect, 14 px feather | knockout follows the lettering (Phase 8, note 1): each line's glyphs dilated by a halo of min(gap, 6 + 0.2 x font size) px, the glyph box itself clear, then a 22 px fade with a value-noise edge. Needle boxes become discs, the scale bar a pill. Module change in assets/js/akwaterline.js (WL.knockout). The mask is drawn on an OffscreenCanvas and only subtracts; no canvas type reaches the frame |
| 01 | as dossiered | no number changed; knockout as above |
| 02 | as dossiered | no number changed; knockout as above |
| 03 | stipple density 0.05 to 0.90 by depth | density capped at 0.50 (0.05 + 0.6 x q^0.6), dot alpha 0.40 to 0.70, soundings stop at the neatline over a 40 px fade (note 2: the speckle at x 950 to 1080, y 1230 to 1350 is gone). The density assert is measured inside the neatline. Timeline labels unchanged: JANUARY 1ST, 2027 sits left of the x 300 tick on two lines, JANUARY 15TH, 2028 above its tick, FEBRUARY 15TH, 2028 below the due-date dot (note 3 was already resolved in the art build) |
| 04 | gold: the 1.65 isoline of the shared field, closing around Unalaska | gold is the 1.65 isoline of Unalaska Island's OWN distance field (WL.islandRings), so it rings that one island and never bounds the chain or reads as the AI subarea (note 9). No signed claim gives the subarea's extent and nothing shades or bounds it |
| 05 | headline at the right safe edge | measured: line 2 ends at x 965, inside the 984 safe edge (note 4); sizes unchanged. The coordinate and site fixtures now sit in glyph halos |
| 06 | waterlines thinning to open Gulf water, the lower 40 percent quiet sea | the lower 40 percent carries stepped depth tints between smoothed isobaths (-200, -1000, -2000, -3000, then every 250 m to -5250 m off the DEM), hairlines at 0.4 alpha knocked out around type, weighted 0.2 under the quote to 1.0 at y 1000 (note 5). The seamounts on the abyssal floor read as engraved rings. A new element in the slide, not in the module |
| 07 | headline three lines; vertical exaggeration 6x; camera 150 km SW at 54.6 km; dashed ring at the 40th waterline; needle at 960, 1190 | headline two lines, "Pending availability / of staff resources." (note 6, copy.json and dossier updated); 3x exaggeration, camera pulled back to about 210 km at 76 km up, the same 20 degree pitch, dashed pending ring at the 16th waterline (art build); relief heights continuous through the coast with a 20 m tanh lift, so the mesh crosses the sea plane along the DEM's own coast (the lower-right slab edge's staircase and black notches are gone); needle moved off the land to 975, 640 |
| 08 | land plate z 1.5, hyps 1400, full ramp | the land behind the card is a quiet plate (dark ramp to #1E2D3A, no snow lift, z 1.2, ambient 0.2, drop 0.45), never brighter than the card (note 7). The full-tone plate is kept only for the terrace band's soft-light pass. 600 px per 100 km (art build) |
| 09 | night falls over the chart above y 650 (linear 600 to 760) | an eased eight-stop fade from y 540 to 820 and the hachure field starting at y 470 rather than 560, so no hard band shows where the map begins (note 8) |

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-29. Do not hand-write these lines.
[PASS] render         9/9 slides OK, 0 page errors, 0 overflow warnings
[WARN] qa.py          WARN, 0 fails, 10 warns
[PASS] dossier_check  PASS, 9 dossiers, 0 fails, 0 warns
[PASS] reconciled     BUILD RECONCILIATION present, 10 table row(s), 3472 chars
[PASS] caption_check  PASS, 881 chars, hook 76, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-29 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 74 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 9 aggregate assertion(s) detected, 8 declared -> out/2026-12-29/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 28 claims indexed, 0 declared counts checked, 5 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[WARN] tonal_arc      plateau: 8 of 9 frames (01, 02, 03, 04, 05, 06, 08, 09) sit inside L* 5.3 to 11.8, one tone with 07 standing out. Move at least 2 of them cl
[PASS] bespoke        bespoke_check: PASS -- 9 slides, median pairwise art similarity 0.201 (fail at 0.60), max pair 0.585, drawn share 94% (91 drawn vs 6 blocky,
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] freshness      lead nmfs-observer-fee-2027-prices, primary event 0 day(s) old; 0 rejected
[PASS] docket_dates   docket dates clean at 2026-12-29: 447 assertions over 6 fixtures and 49 ledger items
[WARN] gas_watch      147 day(s) on record, 131 verified, no gaps, latest 2026-12-27, EIA through 202609 over 132 months, model misses by 6.82%, which is 3 days old
[WARN] gas_watch_live UNRESOLVED upstream: CINGSA's public dashboard (https://cingsa.com/operations/PublicDashBoard.html, read directly at about 2026-12-30T06:32Z) is still last updated 12/27/2026 16:00 and still prints the injection Available Capacity cell as "0]", with Compressor B down for maintenance. The collector keeps injection_available_mcfd and injection_in_progress_mcfd unavailable and records December 28th and 29th as unverified, never an inferred value. Separately, a real code defect blocked every scheduled collection from 2026-12-29T10:39Z: gaswatch_build.py --self-test raised KeyError on the unverified December 28th record before the collector ran. That defect was fixed and merged in PR #750, and the collector has run and committed since.
[WARN] cron_health    UNRESOLVED external blockers: gaswatch.yml:completion, gaswatch.yml:steps
[PASS] site_fresh     OK: docs/ is exactly a fresh build at --date 2026-12-29 (546 generated files)
[PASS] assemble       9 slides, pdf vector 14.37 MB, 9 thumbs, sources verified
[n/a ] score          score_report.json missing
[FAIL] ship_gate      score_report.json missing. The run cannot ship or stop until it has been scored. ITERATE, do not stop. weakest: ?
[PASS] artifacts      every named artifact present, JSON parses, 9 slides valid
>> 1 FAIL row(s). Fix the artifact, not the sentence.
```


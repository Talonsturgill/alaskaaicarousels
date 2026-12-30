# Treatment 1, cartographer lens: THE HUNDRED WATERLINES

## 1. Thesis
The 2027 prices work Alaska's observer money out to fractions of a cent at the dock (C03, C09 to C16), and the one AI tool the program lists for 2027 waits on staff (C65, C66). So anyone expecting AI to modernize monitoring should watch NMFS's people, not the fee.

The position: the fee is set to the cent, and the AI tool waits on people. The deck says this on 07 and on no other slide, and it never says or suggests that the fee pays for AI.

## 2. Arc (9 slides; the turn is on 04; each link is marked BUT or THEREFORE in storyboard.md)
Every frame is one window on a single continuous chart of the coast, from Adak east to Cordova. The window moves one frame east per swipe.

| # | Window (gazetteer labels) | Beat and copy draft | The one new fact | Open loop (last line) |
|---|---|---|---|---|
| 01 COVER | Adak | Kicker `UPDATE`. Display, 2 lines: "1.65 percent / at the dock." Sub: "NMFS set the 2027 prices." (11 words in all) | C03, C01, C05 | What are the prices? (Atka's rings are cut off by the right edge) |
| 02 PAYOFF (THEREFORE) | open chain, no labels | "Halibut $9.05. Pollock 10 to 12 cents a pound." Body: "Sablefish is $2.33, by round weight. Pacific cod runs 31 to 38 cents a pound. Halibut is priced by headed and gutted weight. The prices take effect January 1st, 2027." | C09 to C16, C70, C71, C05 | "So what is 1.65 percent of 11 cents?" |
| 03 (THEREFORE) | open chain | "On a pound of pollock, the fee is about a fifth of a cent." Body: "On $9.05 halibut it's about 15 cents. On $2.33 sablefish, about 4 cents. On Pacific cod, well under a penny a pound." | D1 to D4 (derived, see 5) | "Fractions of a cent pay for what?" |
| 04 TURN (BUT) | Unalaska, Dutch Harbor, Unimak Island, **Aleutian Islands** | "The notice says AI once. It means the Aleutian Islands." Body: "The fee funds observers and electronic monitoring systems in partial coverage. The notice never mentions artificial intelligence." Legend entry, verbatim: 'AI = Aleutian Islands subarea' | C72, C04 | "The artificial kind is in a different NMFS document." |
| 05 (THEREFORE) | Port Moller, Bristol Bay, Bering Sea | "Electronic monitoring here usually means video." Body: "NMFS's final 2027 plan says EM means video imagery and sensors. Catch, discard and compliance information comes after video review." | C69 | "The same plan lists an AI tool for those videos." |
| 06 BREATHER (THEREFORE, `data-breather`) | Alaska Peninsula coast, Gulf of Alaska | Quote set light at 44 px: "Scaling AI tools to Modernize Data Collections and Analytical Practices of Electronic Monitoring Videos". Mono line: ONE OF FIVE EM PROJECTS IN THE FINAL 2027 PLAN | C65, C67 | "NMFS intends to support all five in 2027, on one condition." |
| 07 (BUT) | Kodiak, Kodiak Island | Headline, a straight-quoted verbatim: "Pending availability of staff resources." Body: "That phrase sits in front of all five projects. The plan doesn't say the AI project is funded or has begun. The fee is set to the cent. The tool waits on people." | C66 (C65 note) | "So when does the 2027 money come in?" |
| 08 KEEPABLE DATA (THEREFORE) | Homer, Seldovia, Seward, Cook Inlet, Kenai Peninsula | THE CARTOUCHE. It opens on its new fact: "Fees on 2027 landings are due February 15th, 2028." Sub: "NMFS invoices processors and registered buyers by January 15th, 2028. Partial coverage runs primarily on the prior year's fee." Then the full price card (see 5) and a timeline strip. | C07, C06, C68, C17, C18 | (the table's foot leads into the ask) |
| 09 CLOSE | Prince William Sound, Cordova, Cape Hinchinbrook | "Save the price card. The invoices come in January 2028." Wordmark, gold Polaris. No source note. | none | none |

No frame repeats an earlier one. 08 starts on a fact that hasn't appeared yet (the due date) before its table.

## 3. Visual concept
- **Hero structure: NEW, THE HUNDRED WATERLINES.** This is Admiralty waterlining, the old engraver's method of echoing the shoreline out to sea in parallel lines. Here it is computed exactly. A land mask is rasterized from the DEM (elevation above 0, islands under 2 km² dropped), then run through a Felzenszwalb exact distance transform. d3.contours draws 100 isolines of that field at a fixed 6 px pitch, smoothed with two Chaikin passes. Bays fill in, and the lines meet along the medial axis between islands, so the Aleutian chain reads as stones dropped into still water.
- **Atmosphere: NEW, RAKING LIGHT ON AN ENGRAVED PLATE.** The sea is a copperplate in plate-black. Every waterline is an engraved groove: a 0.75 px silver stroke plus a 0.5 px lit lip offset toward one key light (azimuth 315, elevation 35). Line alpha falls with index, from 0.55 down to 0.04 at the 100th line, so open ocean goes quiet the way deep water does.
- **Land:** a raised plate. A cubic-sampled hillshade of the DEM (#33) sits in graphite, volcano summits such as Shishaldin catch the key light, and the land casts a two-part shadow (tight contact plus wide ambient) onto the sea plate.
- **Depth cues (five):** occlusion of land over sea; the cast shadow; the hillshade relief; the groove micro-emboss; atmospheric alpha falloff seaward.
- **Line voice: engraved hairline, four weights that each mean something.** Coastline 1.25 px snow. Waterlines 0.75 px silver. Leaders and needle 1 px silver. Gold fee mark 2 px.
- **Chart furniture on every frame (density 5):** a double-rule neatline at a 56 px inset with longitude ticks every 30 minutes; a km scale bar; a north needle; and the coordinates footer.
- **Palette: NEW, ENGRAVER'S SILVER ON PLATE BLACK, ONE GOLD WATERLINE.**
  - Plate black `#03070C` (base) and sea plate `#07101A`.
  - Land plate `#0B1520`, hillshade light `#2B3B48`, shade `#04080D`, cast shadow `#020509` at 0.6.
  - Waterline silver `#B4C3CC` and groove lip `#DCE6EC`. Coastline snow `#F4F8FF`.
  - Pending dashed silver `#7E8E98`. Secondary text `#A7B4BC`. Site fixture `#46545F`.
  - Flag gold `#FFC72C` has one meaning, the fee, plus the Polaris on 09. It is always drawn in SVG after the grade.
  - There is no teal, no oxide and no cobalt, which keeps it clear of No.127's sea glass and the last three decks.
- **Type: Space Grotesk variable plus JetBrains Mono.** This pairing is in neither of the last two decks.
  - Display: Space Grotesk wght 500, tracking -2%, leading 1.0, 72 to 150 px through AK.fitText (maxLines 2 or 3, sense breaks given in the copy).
  - Body: wght 400, 34 px, leading 1.38.
  - Water and area names: wght 300 caps tracked +12%. This is chart convention for hydrography, and it is not italic.
  - JetBrains Mono wght 400/500 for kickers, the counter `ALASKA.AI NN / 09`, the price card, the ticks and `alaskaaihq.com` (20 px at y 1290, decorative).
- **Text over art: the cartographic knockout.** Waterlines stop cleanly 28 px short of every text rect, the way chart lines break around lettering. No blur box and no scrim.
- **Hook archetype: NEW, THE RATE AT THE PLACE** (a number plus where it is charged).

## 4. Continuity system
1. **Panorama spine (the lead device).** One oblique Mercator (d3.geoTransverseMercator with a three-axis rotate), solved so that Adak sits at x 760 and Cordova at x 8·1080+620, with the arc held horizontal near y 520. Each slide translates x by 1080. Waterlines and coast cross the cuts; type never sits on a cut.
2. **Motif evolution: THE GOLD WATERLINE**, drawn at offset 1.65 times the pitch.

| slide | motif state |
|---|---|
| 01 | closed solid gold ring around Adak, with the band from coast to 1.65 filled gold at 35% |
| 02 | a gold notch at 1.65% of the length of each lead line |
| 03 | the notches magnified ×10 inside a circular chart inset |
| 04 | gold ring around Unalaska with a dot on Dutch Harbor (the Aleutian Islands leader stays silver) |
| 05 | the gold ring at Port Moller opens into a gold track that runs out across all 100 waterlines (the fee goes to sea) |
| 06 | gold reduced to a 1 px hairline ring (the rest beat); five hollow silver legend rings sit in the bottom strip |
| 07 | tight gold ring around Kodiak; a dashed silver ring far out at the 100th waterline (pending) |
| 08 | gold only in the fee column of the cartouche |
| 09 | the north needle becomes the gold Polaris (true north); the Cordova ring closes and fades |

3. **Edge-tease, in art and words.** Every right edge cuts the next ring system or headland, and every frame's last line asks what the next frame answers.
4. **North needle rotation.** The needle's angle on each frame is the projection's local north, taken by projecting a 0.1° northward step. It turns as the coast turns and ends as Polaris.

Camera move and palette-arc are not used.

## 5. Data-in-art mappings
- **C03:** 100 waterlines at 6 px pitch stand for 100% of ex-vessel value. The gold ring sits at 9.9 px (1.65 × 6). The gold cover number carries the same value.
- **C09 to C16, slide 02:** lead lines hang from a horizontal "price datum" at y 300, at 90 px per dollar.
  - Halibut drops 815 px, sablefish 210 px, cod 28 to 34 px, pollock 9 to 11 px.
  - Leather marks every $1, with sounding numerals at each foot in mono and units labeled (H&G weight, round weight, per pound round weight for groundfish).
- **D1 to D4, slide 03:** these are DERIVED claims the fact-checker must sign, the way C45 was signed. Each is 0.0165 × price.
  - Halibut $0.149. Sablefish $0.038. Cod $0.0051 to $0.0063. Pollock $0.00165 to $0.0020.
  - At ×10 (900 px per dollar) the gold segments are 134, 35, 4.6 to 5.7 and 1.5 to 1.8 px. Pollock's is a hair, which is the point.
- **C72, slide 04:** a declared `__akLeaders` polyline runs from the legend entry to the anchor of the Aleutian Islands area label. The label sits inside the gazetteer extent, near -165.
- **C67, slide 06:** five same-size hollow rings in the legend strip; the fifth carries the label.
- **C66, slide 07:** dashed ring, 12/12 dash.
- **C05, C06, C07, C18, slide 08:** a timeline at 0.985 px per day, from October 15th, 2025 to February 15th, 2028.
  - The IFQ landings window (C18) is a bar.
  - Ticks for publication (December 29th, C01) and for January 1st, 2027.
  - January 15th, 2028 and February 15th, 2028 are 31 days (31 px) apart at the right.
- **C17, slide 08:** three year ticks, 2023 to 2025, in the groundfish source row.
- **Price card rows (slide 08):** halibut, sablefish, cod by gear (hook pot jig / non-pelagic trawl / pelagic trawl), pollock by gear. Columns are price, fee at 1.65% (D-claims, in gold) and weight basis. No "AI" string appears on it.
- **Coordinates footer:** each frame's centre, from `projection.invert`.

## 6. Why Alaskans will swipe to the end
- People in Unalaska, Kodiak, Homer and Cordova watch their own coast get engraved line by line across the deck, and the next town is always cut off at the right edge.
- 03 gives a number nobody has printed: the fee on a pound of pollock is about a fifth of a cent. Processors will check it, and skeptics will screenshot it.
- 04 is a reveal locals enjoy, because the notice's only "AI" is the Aleutian Islands. It also earns trust with AI-skeptical readers before the deck makes its real AI point.
- 08 is a working reference for registered buyers through 2028, which makes it the save.

## 7. Feasibility notes
- **Canvas width.** 9720 px at 2x is over Chromium's 16384 px limit. Each frame renders its own window from the same projection, translated, with a 700 px pad on each side. The pad is wider than the 600 px waterline reach, so lines come out identical at every cut. The 1 px boundary columns of neighbouring frames are diffed to prove it.
- **Projection and geo_check.** If geo_check can't read the oblique projection as declared, the fallback is per-frame canonical conic windows. The panorama is dropped, and the motif, edge-tease and needle stay.
- **Small islands.** These come from the DEM mask, not coarse GeoJSON. Islands under 2 km² are dropped so specks don't make noise.
- **Antimeridian.** The west pad ends near -178.7, so the map never crosses it.
- **Stair-stepping.** The distance transform runs at device resolution on a mask given a 1.5 px Gaussian, then the contours get Chaikin smoothing. The land shade uses sampleCubic.
- **Busy art under text.** The knockout clips waterlines with a 28 px halo, and alpha is low far out at sea.
- **Ragged display lines.** AK.fitText with the line breaks written into the copy.
- **Top-loaded composition.**
  - On the Gulf frames the land sits at the top, the headline at y 620 to 900, and the legend, scale and neatline fill the bottom band.
  - On the chain frames the rings fill the full height, and the type sits lower-left in a knockout.
- **Safe zone.** Text stays at least 80 px inside the edge; the neatline at 56 px is decorative.
- **Gold drifting toward lemon under the grade.** Gold is drawn in SVG after the grade.
- **Reel.** On frame 0 the waterlines grow outward by index and the gold ring snaps in at 1.65. Then the lead lines drop, the inset zooms and the strip trucks east. That gives three or more held compositions.

## 8. Self-critique
1. **The geography is mostly setting, not data.** No Table 1 or Table 3 port or area rows are signed; only the AK rows are. So the map can't show prices changing from place to place, which is the cartographer's real argument. Only C72 and the "by species, port and gear" method (C17) are about place. A top-up would fix this: sign the port/area row names and one species' price by port (for example, Pacific cod HAL/POT/JIG). The gold ring could then appear only at ports with their own row, and 03 could become a true dot map. Frames 02, 03 and 06 are also open water with no labels, so they rest on the art alone.
2. **Two beats carry approval risk.** 03's headline needs the fact-checker to sign the derived D1 to D4, without which the deck loses its sharpest new number. 04's "AI = Aleutian Islands" turn is honest and backed by a guard claim, but it could read as a gag, or a gate could trip it even though it decodes the abbreviation explicitly. The fallback is to keep the legend entry and replace the headline with "The fee notice never mentions artificial intelligence." The oblique panorama is also the deck's biggest render risk, and its fallback costs the lead continuity device.

Save path for the main session: /home/user/alaskaaicarousels/out/2026-12-29/treatments/treatment-1-cartographer.md

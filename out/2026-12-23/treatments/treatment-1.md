# Treatment 1: THE SCALE DESCENT
**Director's lens: cartographer. The Gulf of Alaska shelf is the main character, and scale is how the story moves.**
Carousel No.141, run 2026-12-23. Story: the NOAA Fisheries AFSC deep learning seabed model (C01 to C10 only).

---

## 1. Thesis

A seabed map is only as useful as its honesty about where it's wrong. The Gulf of Alaska now has an AI map finer than 30 meters. Its error is not spread evenly: it is surest on sand and mud (94) and weakest on bedrock (78). So the map should ship with its error printed on it, and that is what this deck draws.

## 2. Arc (9 slides; slide 04 is the breather, slide 07 is the keepable)

The deck is a zoom. It moves through six nested map frames, each about ten times closer than the last, from the whole Gulf down to one 30 m cell. Then it climbs back out. Each swipe takes the reader one power of ten closer. A gold square follows the zoom, and it is drawn at the true size of a 30 m cell at each frame's scale.

All copy below obeys the house rules: no colons, no dashes, no banned words, no first person, ordinal dates with no year.

| # | Frame / scale | Beat and on-slide copy (claim ids) | Open loop to the next slide |
|---|---|---|---|
| **01 COVER** | F1, the whole Gulf, about 1,400 km across, scale bar 200 km | Headline: **"12 percent off, roughly. AI mapped the Gulf of Alaska floor."** (11 words, C02). One 2-word map tag, **"30 m"**, sits on a leader that ends on the gold ring (C09). | A 30 m patch of seafloor, under deep water, in a gulf this big. How do you read something that small? |
| **02 DELIVERS** | F2, the Kodiak shelf, about 140 km, bar 20 km | Kicker in mono: "NOAA FISHERIES, DECEMBER 22ND" (C01). Head: "A deep learning model reads the seafloor from survey sonar." Body: "Alaska Fisheries Science Center scientists built it from Gulf of Alaska acoustic survey data. It sorts the bottom into sand, mud, gravel and rock. Its maps carry about 12 percent error, in cells finer than 30 meters." (C01, C06, C02, C09; about 45 words) | Last line: "The surprise is how few frequencies it needs." |
| **03 MECHANISM** | F3, a bank flank, about 14 km, bar 2 km | Head: "Five frequencies in. Two did the same job." Body: "The full model listened at 18, 38, 70, 120 and 200 kHz. A reduced model kept only 38 and 120. Both landed near 12 percent error, per the study in Limnology and Oceanography Methods. Twenty cloud virtual computers did the processing." (C07, C08, C06, C05) | "Same error overall. Not the same everywhere." |
| **04 BREATHER** (declared, `data-breather`) | F4, about 1.4 km, bar 200 m | "Finer than 30 meters." Small second line: "At this scale the cell finally shows." (C09; 11 words, declared rest) | The gold square is now a real object. What's inside it? |
| **05 THE GEOGRAPHY OF ERROR** (hero) | F5, about 600 m, bar 100 m | Head: "Where it's sure, and where it isn't." Body: "When the model calls sand or mud, it's right about 94 percent of the time. When it calls bedrock, about 78. Soft bottom reads clean. Rock is where a map like this needs a second look." (C03, C04) | Will the same floor read the same way next survey? |
| **06 IT HOLDS STILL** | F6, 300 m, bar 50 m, a 10 by 10 grid of 30 m cells | Head: "Different survey years, same answer 95 percent of the time." Body: "The study compared results from different years at similar locations. They agreed 95 percent of the time. A map that holds still between surveys is one a manager can plan around." (C10) Mono tag: "drawn at the published rate" | "Here is the whole legend in one card." |
| **07 KEEPABLE: THE LEGEND** | No frame. A map legend card, the deck's save object | Title: "Legend, Gulf of Alaska seabed model". Rows: Sand and mud, precision about 94 percent (C03). Bedrock, precision about 78 percent (C04). Gravel, specimen swatch only. Overall error, about 12 percent (C02). Cell size, finer than 30 m (C09). Survey years agree, 95 percent (C10). Frequencies, five (18 to 200 kHz) or two (38 and 120), similar error (C07, C08). NOAA feature December 22nd, study February 19th (C01, C06). | The legend is complete. What should be done with the map? |
| **08 POSITION** | F1 again, the climb back out | Head: "Print the error on the map." Body: "Habitat maps this fine change what anyone fishing, permitting or protecting the Gulf floor can see. Publish them with the reliability layer on top, bedrock flagged at 78, so readers know which ground to trust." (C09, C04; position) | The ask. |
| **09 CLOSE (one ask)** | Abyssal plain, no frame | "Where would a seabed map finer than 30 meters change a decision you make?" Then "Answer in the comments." (C09) Wordmark, Polaris, site fixture. | Ends. |

The cover pays off in 11 words plus the "30 m" tag. Slide 02 delivers the who, what, when and the error. Slide 03 answers slide 02's loop. Slide 05 is the argument. Slide 07 is the save. Slide 09 has one ask.

## 3. Visual concept

**Hero structure: NEW: THE SCALE DESCENT.** Six nested plan-view map frames. Each one is about ten times the scale of the one before. Each frame's neatline is a fine luminous survey line hanging in dark water. There is no paper, no chart table and no physical sheet. Every frame shows the next frame's footprint as an ice hairline rectangle around the gold cell, so the reader sees where the zoom is going before they swipe. Each frame prints a real scale bar computed from its own d3 projection: the shortest 1, 2 or 5 times a power of ten that runs at least 80 px, using the d3-geo-scale-bar method parked in FIELD_NOTES. The bar sits bottom-left and works as the deck's second progress readout: 200 km, 20 km, 2 km, 200 m, 100 m, 50 m, then back to 200 km.

**Atmosphere: NEW: THE PING POOL.** The only light in the deck is an acoustic one. A single raking key (az 315, el 24, the same on every frame) lights a pool of relief centred on the gold cell, about 380 px in radius. The relief falls off with exp2 into abyss dark (#020A12) outside the pool. That falloff is the point of the design. Every text block sits in the unlit water outside the pool, so the type lands on calm ground because of how the frame is built, not because of a scrim. This is the run's attack on busy art under text. Detail lives inside the pool, and type lives outside it.

**Depth.**
- F1 and F2 use real bathymetry as plan oblique relief (#150). Depth is lifted so the shelf break reads as a lit wall dropping to the abyssal plain, with the lift feathered at the coast. Land is a near-black silhouette with a cased lit coastline. Sparse Tanaka contours (#144) run only inside the pool.
- F3 is an akthree oblique seabed bank, fog in the water's own blue.
- F4 is a soft bank flank with one sharp focal plane and a blurred foreground ridge bleeding off the lower edge (#42 multiplane).
- F5 is the hero: an akthree PBR seabed patch with a depth-pass focus pull (#99), using a focal region rather than a plane. Rippled sand and smooth mud meet a fractured bedrock outcrop. The key rakes across the ripples so they read as material at thumb size.
- F6 and slide 07 use akbench multi-material plan relief (#111). Sand ripples, mud with burrow dimples, gravel clasts and jointed bedrock each get their own albedo and sheen, under the same deck light.

**Line voice: Instrument/Editorial.** Dash symmetry with pathLength="100" (#68) carries the error encodings. Round-cap dot rhythm (#69) marks soft mud boundaries. Instrument corner readouts (#84) carry live coordinates. One neon triple-layer path per slide at most (#80), used only for the survey line. Weights follow the five-token system: neatlines fine, coast std, survey line bold, cell outline hero.

**Palette family: NEW: SEDIMENT UNDER SOUND.** Abyss blues give way to four substrate earths.
- Water: abyss #020A12, mid water #06192A, shelf water #0B2C40, lit relief #9FC7D6.
- Substrates: sand #CDB98E, mud #7F7A66, gravel #A3A7A6 with shadow #6F7578, bedrock #4A4C57 with lit edge #7A7F8F.
- Acoustic line: aurora ice #5AC8F0.
- Type: snow #F4F8FF. Labels: #8FA3B3. Site fixture: #46545F.
- Gold #FFC72C carries one meaning only: the 30 m cell, the map's resolution and the reader's stake. It becomes the Polaris on slide 09. It is drawn after the grade, with `AKPOST.holdInk` as the last art op, so it never drifts toward lemon or olive.

**Type.**
- Display: **Fraunces** (opsz 144, SOFT 60, WONK 0, wght 380, tracking -2%).
- Support: **Archivo** (wdth 92, wght 460, body 34 px).
- Instrument voice: **JetBrains Mono 500** (labels 22 to 24 px, tracked +8%).

This differs from both forbidden pairings, which were Fraunces + Manrope + JBM 400 and Instrument Serif + Bricolage + JBM 400. The SOFT axis gives the requested warmth (type_temperature 3) against a cold scene. Cover numeral and headline run 150 to 160 px. Content headlines run 72 to 88 px and wrap to at most 3 lines with `AK.fitText`.

## 4. Continuity system

There are two declared devices. Neither is an edge-tease or a locator inset, both of which slide 140 used.

**A. Motif evolution: the gold cell at true scale.** On every frame, the square's side is 30 m (C09) projected through that frame's scale. Below 3 px it is drawn as a 4 px point inside a 22 px ring, and the ring is what the "30 m" tag points to.

| Slide | Cell state |
|---|---|
| 01 | 0.02 px true size, so a gold point in a ring with the "30 m" tag. The F2 footprint is a 92 px ice rectangle around it. |
| 02 | 0.2 px, so the same ring, now on the shelf with the schematic survey line passing through it. |
| 03 | 2 px. This is the first true-size frame: a tiny gold square at the exact spot where the five frequency strands cross. |
| 04 | About 20 px. A real gold square sitting on the bank, the only warm thing in the frame. |
| 05 | About 46 px. A gold outline laid on the seabed in perspective. Half of it covers rippled sand and half covers the edge of the rock. |
| 06 | 92 px. One of the 100 grid cells is outlined in gold, and the 5 disagreeing cells take a gold corner tick. |
| 07 | The gold swatch on the "cell size" legend row. |
| 08 | Back to a ring on the F1 frame. All five footprints are drawn as a nested ladder of ice rectangles closing in on it, an index map of the whole descent. |
| 09 | The ring closes into the 4-point Polaris on the abyssal plain. |

**B. Palette arc: water to floor.** F1 to F3 are about 85 percent blue, with substrates absent or under 5 percent. F4 brings sediment in at the pool's centre. F5 and F6 run about 30 percent substrate earths. Slide 07 is fully earth swatches on abyss. Slide 08 returns to blue, with a thin earth key in the legend strip. Slide 09 is abyss plus gold. The hue moves from "you're looking at water" to "you're looking at what's on the bottom", which is the model's whole job.

Two fixed parts of the system: the scale bar ladder bottom-left, and the NN / 09 counter in JetBrains Mono top-right. A coordinates readout (computed from the cell's lon/lat, `data-decorative`) and the alaskaaihq.com fixture sit bottom-centre on every frame.

## 5. Data-in-art mappings

| Claim | Visual parameter |
|---|---|
| C09, less than 30 m | The cell's side on every frame, computed through the projection rather than typed. Also the scale bar ladder's final step. |
| C02 / C08, about 12 percent | The schematic survey line on slides 02, 03 and 05 is drawn with `pathLength="100"` and dash duty of 88 ink to 12 gap (period 40 px, so the gap is 4.8 px and survives the thumbnail). The line is literally 12 percent missing. |
| C03, about 94 percent | The sand and mud boundary on slide 05, and those legend swatches' borders, at duty 94 / 6. |
| C04, about 78 percent | The bedrock outcrop's outline on slide 05, and its swatch border, at duty 78 / 22. At thumb size the two edges read differently: one nearly solid, one visibly broken. |
| C07, five frequencies versus two | Slide 03: five parallel strands draped along the survey line. Their spacing is log(kHz) for 18, 38, 70, 120 and 200, so they sit unevenly and honestly. The 38 and 120 strands are solid ice. The other three are dashed phantoms (#67). |
| C10, 95 percent | Slide 06: a 10 by 10 grid of 30 m cells, two survey-year plates overprinted in register (crosses at the corners). 95 cells match; 5 differ in substrate and carry gold corner ticks. The positions of the 5 come from a seed, and the frame is tagged "drawn at the published rate". |
| C05, twenty virtual computers | Slide 03: a row of twenty 6 px mono pips under the body copy, one per machine. Small, exact, no other meaning. |
| C01 / C06 | Kicker date on slide 02. Dated legend row on slide 07. |

Real geography: F1, F2 and slide 08 use real bathymetry and coast. Every label comes from `assets/geo/ak-gazetteer.json`: "Gulf of Alaska" (area), "Kodiak Island", "Kenai Peninsula", "Prince William Sound", plus a "Kodiak" point. The cell sits on a shelf point east of Kodiak Island, picked from the DEM so it lands on shelf water and not land. It carries no name, only computed coordinates, so no fake place name is ever printed. `geo_check.py` runs on every map frame.

## 6. Why Alaskans will swipe it to the end

- **The format makes swiping the reward.** Each swipe is literally ten times closer. The gold square growing from an invisible dot into a frame-filling cell rewards the motion itself, which is rare for a policy-and-science page. The scale bar ladder tells the reader how far down they are.
- **The audience knows this water.** Kodiak, Homer, Seward and Cordova people, NPFMC watchers, AFSC staff and offshore industry readers know the Gulf shelf by shape. Seeing it drawn correctly, with real bathymetry and correct labels, earns trust on the cover.
- **It takes a position instead of cheering.** "Print the error on the map" fits the brand voice. A habitat manager or a skipper will want to argue with "rock needs a second look". That's a comment, not a like.
- **Slide 07 is a save.** It's a real cartographic legend holding every verified number on one card.
- **Being honest about the risk:** it's Christmas week, the feed is thin, and seabed science is niche. The descent is what keeps a non-specialist moving through slides 03 to 06. If that middle sags, it sags there.

## 7. Feasibility notes

- **Bathymetry source.** F1 and F2 need real Gulf bathymetry. If no Gulf grid is committed, pull AWS Terrarium tiles at z6 to z7 (they carry bathymetry) through the akglass loader pattern (No.127). Shade through `AKS.loadDEM(...).sampleCubic` so no cell lattice prints. Clamp the land so it renders as a silhouette only.
- **Honesty below public resolution.** F3 to F6 show seabed detail no public grid holds. Those frames are procedural seabed drawn to scale, and each carries a small mono tag, "illustration, to scale" or "drawn at the published rate". No substrate fill is ever laid over real geography, so the deck never fakes NOAA's map. This is the main editorial risk, and the dossiers have to keep it.
- **Sub-pixel motif.** On slides 01 and 02 the true cell can't render. The ring-and-point convention must be declared in the dossier. The leader is a world-coordinate polyline ending on the cell's lon/lat, declared in `window.__akLeaders`, so it never points at nothing.
- **Busy art under text.** Every dossier names the quiet field per text block, and every one sits outside the ping pool's exp2 falloff:
  - Cover: headline in the lower third over the flat abyssal plain.
  - Slide 02: upper-left over deep water.
  - Slide 03: right column off the bank.
  - Slide 05: upper band of open water above the seabed patch. The focal plane sits in the lower third so the lower band isn't blurred.
  - Slide 06: left margin beside the grid.
  - Slide 08: lower third over the abyssal plain.

  `AKENGRAVE.punchReserves` or `AKV.quietCanvas` is a fallback only, never the plan. Density dial 2 means one structure per frame.
- **akthree frames (03, 05).** Use `setPixelRatio` before `setSize`, check `AKT.snapshot` `.ok`, and design an AK3D heightfield fallback. Render offscreen, then composite, grade, and apply `holdInk` last.
- **Dash-duty legibility.** At 432 px the 94/6 and 78/22 edges must read as different. A 40 px period gives gaps of 2.4 px against 8.8 px at full size. Verify at thumb size in round 1, and lengthen the period if the 94 edge reads solid.
- **Word counts.** The cover is 11 words plus the "30 m" tag. Map labels and fixtures are furniture. Slide 04 is a declared breather at 11 words. The other content slides run 30 to 50.
- **Contact shadows.** Few objects sit on ground in this deck. The F5 rock outcrop and the slide 07 specimen tiles need lit pools before their casts, and contact rects go side by side (95a).

## 8. Self-critique

1. **The lens loses its literal truth exactly where the numbers live.** The real-geography frames (F1, F2, slide 08) carry the place. The frames that carry the argument (F3 to F6) are honest illustrations, because no public data resolves 30 m of Gulf seafloor and NOAA's own map isn't in the claims package. A strict critic could call the descent a real map that turns into a diagram halfway down. The tags handle the honesty, but the cartographic thrill drops at the same moment.
2. **The thesis leans on one asymmetric figure, and the legend has a hole.** "Rock needs a second look" rests on 78 against 94. Those are precision figures only, with no recall and no area share, and gravel has no figure at all, so slide 07's gravel row is a swatch with no number. A specialist could fairly say 78 percent precision on a hard class is good. The position is defensible as a call for publishing the reliability layer, but it is milder than it looks. The descent also spends two quiet frames (03 and 04) before the argument lands on 05, which is a momentum risk the showrunner may want to shorten.

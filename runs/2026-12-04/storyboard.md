# STORYBOARD No.132, 2026-12-04: ONE DECEMBER DAY ON COOK INLET

## DECK HEADER

- **Thesis.** On December 3rd Chugach Electric put the price and the dates of its gas on paper: its Beluga River stake goes to Hilcorp for about 21 Bcf of payment gas through June 2030, Hilcorp's firm supply runs to June 30th, 2031, and about $54 million a year reserves LNG import room at Nikiski for gas nobody has bought yet, with bills estimated up 18% to 22% from 2028 to 2030. In May, Chugach said Cook Inlet gas can't power a large AI data center, and the Air Force's JBER sites need a new Chugach connection. The agreements never mention data centers; that is exactly why they are the ground every Railbelt AI data center proposal now stands on.
- **Document title (PDF, under 60 chars).** `The Berth Is Booked. The Ship Isn't.`
- **Arc.** 01 hook (the price of an empty berth) -> 02 payoff (three agreements, three places) -> 03 Beluga (a field traded for gas) -> 04 breather and masterful depth (the inlet at noon, 200 then, 70 now) -> 05 Nikiski (the berth booked, the ship not) -> 06 the bill (18% to 22%) -> 07 keepable record (every date on paper) -> 08 the AI turn (JBER, a new connection) -> 09 single ask (save the record, check it in 2028). Temperature: cold dawn on 01, warming mid-morning maps 02 and 03, the bright noon peak on 04, steel afternoon 05, warm dusk 06, a neutral record 07, blue hour 08, night with aurora 09.
- **Slide count rationale.** Nine. One cover, six content beats each carrying its own verified record (the three agreements, Beluga, the terminal, the bill, the dates, the data center statement), one declared rest beat that also carries the long backstory, and one close.
- **Continuity system.**
  1. CAMERA MOVE over one real place. Every frame is the same Cook Inlet, drawn from the committed DEM `assets/geo/ak-cookinlet-dem` (lon -152.8 to -148.4, lat 59.8 to 61.9), re-aimed: offshore oblique at Nikiski (01), plan of the whole inlet (02), west shore at Beluga (03), high perspective over Anchorage looking down the inlet (04), plan of the lower inlet (05), the Anchorage bowl (06), the record (07, the one register shift), Knik Arm and JBER (08), Anchorage shore looking west at night (09).
  2. PALETTE ARC, one December day. Dawn cobalt, rose, pearl noon, steel afternoon, amber dusk, blue hour, night. The motif that carries it is the SUN ARC GLYPH beside the counter: a 120 by 40 px horizon hairline with the low arc of the December sun and an alpenglow dot (`#E3967A`, never gold) at that frame's hour.
  3. INK LAW, solid versus dashed. Solid ink exists on location or is signed. Dashed phantom ice `#5AC8F0` exists only on paper or not at all: the LNG tanker, the LNG itself, the reserved lane, the offered site. Gold `#FFC72C` means gas Chugach has on paper (signed supply), plus the Polaris.

| slide | camera | sun arc glyph (dot position) | gold | phantom ice |
|---|---|---|---|---|
| 01 | low oblique off Nikiski, looking east | dot on the left horizon, half disc | Polaris only | the empty tanker outline at the berth |
| 02 | plan, whole inlet | dot low, rising | the Beluga node | the Nikiski ring (room booked, no gas) |
| 03 | plan, west shore | dot rising | the 21 Bcf disc | none |
| 04 | high perspective over Anchorage, looking SSW | dot at the apex | none | none |
| 05 | plan, lower inlet | dot past the apex | none | the inbound lane and the hull |
| 06 | plan, Anchorage bowl | dot low on the right | none | none |
| 07 | the record | dot setting, half disc on the right | firm supply and payment gas bars | LNG supply row |
| 08 | plan, Knik Arm and JBER | dot below the horizon, hollow ring | none | the JBER connection, dashed |
| 09 | Anchorage shore looking west, night | no dot, the Polaris above the arc | Polaris | none |

- **Variety ledger check.** Last four: 11-29 phantom CT slice on a console monitor in night-shift clinical light; 12-01 two-faced pewter coin on a slate ledge under one raking key; 12-02 roll call pegboard in an ice fog softbox; 12-03 reading-room evidence table under a tungsten pool. Four tabletop still lifes in a row. This deck: NEW hero structure ONE DECEMBER DAY OVER REAL COOK INLET TERRAIN (open air, DEM relief, a terminal, a record; no table, no lamp, no single object on a surface). NEW atmosphere DECEMBER LOW SUN WITH SEA SMOKE (a sun that never clears 7 degrees, silt water, sea smoke bands). NEW hook archetype THE RESERVED EMPTY BERTH (a real price for a room with nothing booked to fill it; 12-01 was a zero price on a real good). NEW palette SILT, SEA SMOKE AND ALPENGLOW. Type Fraunces display plus Manrope body plus JetBrains Mono fixtures only (not Archivo width plus Mono, not Instrument Serif plus Mono). Continuity devices are a camera move over one real place, a day palette arc with a sun arc glyph, and a solid/dashed ink law; none of the gold peg, board camera move, softbox, socket idiom, evidence tape panorama, gold slip marker or lamp-pool arc.
- **Variance dials.** design_variance 5 (the first top-dial deck in five runs: location cartography and a rendered terminal instead of the house still life), visual_density 4 (relief, labels, sea smoke and annotation on every frame), type_temperature 4 (a warm soft serif display over a neutral humanist sans, mono demoted to fixtures).
- **Palette + type system.** Night base `#050B18`; twilight cobalt `#10244A`; silt water `#2E4F55`, light silt `#5E7C7C`; sea smoke `#A9B4BD`; snow `#F4F8FF` (type primary), snow shadow `#7F93B5`; spruce `#14261F`; alpenglow `#E3967A` (sun dot and low light); sodium amber `#D9772E` (06 and 08 lights, held away from gold); phantom ice `#5AC8F0` (paper only, dashed); forget-me-not `#6EA5FF` (the new load at JBER, 08 only); aurora green `#3CE6B4` (09 only); secondary type `#B8C6CF`; site fixture `#8FA3B5`; flag gold `#FFC72C` (signed gas and the Polaris, drawn after the grade or held with `AKPOST.holdInk` last). Display Fraunces 600, opsz 144, SOFT 50, tracking -2 percent, leading 1.0, fitted with `AK.fitText`. Body Manrope 500 34 px leading 1.36, secondary 28 px. Map and facility labels Manrope 700 caps 20 to 22 px tracked 0.08em. Instrument voice JetBrains Mono 500 for the counter, the site fixture and the record's axis only. No italic accent words, no pills, no numbered section labels.
- **One light per frame.** The December sun, low, its azimuth set by the frame's hour (dawn SE, noon SSW, dusk SW); never a second key inside a frame.
- **Fixtures.** `ALASKA.AI` wordmark Fraunces 600 26 px tracked 0.14em at top left (80, 60); `NN / 09` JetBrains Mono 500 22 px top right (right edge 1000, top 60); the sun arc glyph at (820, 54, 120 x 34), `data-decorative`; `alaskaaihq.com` JetBrains Mono 19 px `#8FA3B5` with a 3 px dark halo, bottom left at (80, 1296), `data-decorative`; Polaris (four-point, gold) on 01 and 09. No source note anywhere.

## Claims index

| claim | slides |
|---|---|
| C01 | 02 |
| C02 | 02, 03 |
| C03 | 02, 07, 09 |
| C04 | 01, 02, 05, 07 |
| C05 | NOT USED |
| C06 | 02, 07 |
| C07 | 07, 09 |
| C08 | 03 |
| C09 | 03, 07 |
| C10 | 03 |
| C11 | 03 |
| C12 | 01, 05 |
| C13 | 05 |
| C14 | 05 |
| C15 | 05, 07 |
| C16 | NOT USED |
| C17 | 06 |
| C18 | NOT USED |
| C19 | NOT USED |
| C20 | 01, 05, 07 |
| C21 | NOT USED |
| C22 | NOT USED |
| C23 | 06 |
| C24 | 06 |
| C25 | 03 |
| C26 | NOT USED |
| C27 | NOT USED |
| C28 | NOT USED |
| C29 | 06 |
| C30 | 08 |
| C31 | 08 |
| C32 | NOT USED |
| C33 | 08 |
| C34 | 08 |
| C35 | 09 |
| C36 | NOT USED |
| C37 | 03, 04 |
| C38 | 04 |
| C39 | 07 |
| C40 | 07 |
| C41 | NOT USED |
| C42 | NOT USED |
| C43 | NOT USED |
| C44 | NOT USED |
| C45 | 08 |

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | GPU PBR render (akthree) | the Kenai LNG terminal on the Nikiski bluff, lathe tanks and a pile trestle in PBR, rim-lit by the dawn sun, with a reflected lit edge in the silt water and sea smoke banding the waterline |
| 02 | slope-and-aspect hachure from the DEM | the land around Cook Inlet, hachure strokes whose length and weight follow real slope and whose tone follows aspect to a low SE sun, with a graded silt water body |
| 03 | white-line engraving of the DEM | the west shore and the Beluga flats rising to the Alaska Range foothills, swelled white lines wrapping the terrain form under a low SE key, lit faces wide and lee faces thin |
| 04 | rendered relief (akthree heightfield from the DEM) | the whole inlet under a noon sun at 6 degrees, a displaced DEM mesh with long cast shadows, exp2 fog in the sky's own pearl, and a glitter path on the water |
| 05 | tidal streamline field | the lower Cook Inlet water body, collision-spaced tapered streamlines following the inlet's axis, denser where the inlet narrows at the Forelands, with lit crests on the pale side |
| 06 | blue-noise stipple tone | the Chugach front range above the Anchorage bowl, stipple density following DEM shade toward a low SW sun, lit west faces sparse and lee faces dense, with 900 sodium lights on the bowl |
| 07 | drafting crosshatch material code | the firm-supply bar, a cased bar crosshatched at 45 and 135 degrees with a lit top edge and a lee underside, beside parallels for estimates and phantom dashes for what is not bought |
| 08 | topographic contours from the DEM | the Chugach foothills behind JBER, d3 contours at 50 m stepping their stroke weight and tone with elevation and lit on the side facing the last light, Knik Arm graded dark |
| 09 | aurora veil light curtains | the night sky over the inlet, three green-first curtains with displaced edges, their reflection broken in the dark water, and Mt Susitna's DEM silhouette in two fog depths |

Masterful depth frame: 04, the whole inlet seen from high over Anchorage looking SSW into the noon sun, a rendered DEM mesh with a blurred near ridge bleeding off the lower left as repoussoir, Fire Island and the Forelands receding through exp2 fog in pearl, one tack-sharp mid plane on the inlet's narrows, long terrain shadows thrown toward the camera, and a glitter path converging on the sun.
Tonal arc: a dark cool dawn on 01; rose mid-morning maps on 02 and 03; the lit peak on 04 at noon; steel afternoon 05; warm dusk 06; a neutral record 07; blue hour 08 and the darkest close on 09 under the aurora (if the aurora lifts 09 above 08 at contact-sheet scale, the reconciliation says so).

## SLIDE 01 — COVER (the price of an empty berth)

### A. NARRATIVE
1. **Beat.** Hook. A dollar figure, a real place and an absence in 11 words. Plants "why pay for a dock with no ship and no gas?"
2. **COPY, final.**
   - kicker: `KENAI LNG, NIKISKI` (C04)
   - headline: `$54 million a year` / `for LNG terminal space.` / `No LNG bought yet.` (C12, C04, C20)
   - art label at the berth: `BERTH RESERVED` (C04, C20)
   - counter `01 / 09`; wordmark `ALASKA.AI` with the Polaris; site fixture `alaskaaihq.com`
3. **Reader takeaway.** Chugach is paying for a dock at Nikiski with no gas bought to bring to it.

### B. COMPOSITION
4. **Layout map.** Kicker cols 1 to 6 at y 150. Headline cols 1 to 11, rows 1 to 3 (y 190 to 560), max 3 lines, the deck's largest type, set in the cobalt dawn sky. The scene fills rows 4 to 8 (y 560 to 1350): the Nikiski bluff runs across y 640 to 760 with the terminal's tanks at cols 7 to 11; the trestle runs from the bluff down and left out over the water to the berth at about (420, 900); the phantom tanker outline lies alongside the berth from x 160 to 700 at y 880 to 960; silt water and sea smoke fill the lower third. Focal point: the empty berth at (420, 900). Eye path: $54 million -> No LNG bought yet -> the dashed hull at the berth -> the tanks. Quiet zone: the sky above the bluff, upper right.
4a. **Lower-third treatment.** The lower third carries the silt water modelled by the render: the lit reflection of the terminal and the dawn sky broken by a ripple field, two bands of sea smoke with a lit top edge, the nearest piles of the trestle in PBR with a wet dark contact line where they enter the water, and the reflection of the dashed hull.
5. **Depth plan.** Sky gradient `#10244A` to rose `#E3967A` at the horizon -> far Kenai Mountains as a fogged silhouette -> bluff and tanks (sharp) -> trestle receding -> berth and phantom hull -> near piles -> sea smoke (near band blurred) -> DOM type -> grain. Cues: occlusion (trestle over water, tanks over the far range), atmospheric perspective (range lerped to the sky), scale (piles shrink at about 0.72 per bent), depth of field (near smoke band blurred), one key (the dawn sun low on the right, rim light on the tank domes). Camera: three.js perspective fov 46 at (0, 6, 62) metres looking at (8, 9, 0); horizon by `horizonY = cy + tan(-pitch) f` with pitch about -2.8 degrees and f = 675 / tan 23 = 1590, so the horizon sits near y 600 at the sky-bluff line.
6. **Continuity device state.** Sun arc glyph: dot on the left horizon, half disc. The phantom hull is the first phantom ice of the deck. No gold in the art; gold only on the Polaris.

### C. ART DIRECTION
7. **Technique stack.** akthree (`three.module.min.js`, `akthree.js`) offscreen at 2x. Tanks: three LatheGeometry cylinders radius 7, height 14, domed tops, MeshStandardMaterial `#C9D2D8` metalness 0.4 roughness 0.45. Plant blocks: BoxGeometry process buildings `#7F8A92`. Bluff: a PlaneGeometry displaced to a 12 m step, `#1E2A2E` with snow `#D9E2EA` top. Trestle: 18 pile bents (CylinderGeometry r 0.5) carrying a deck box 2.4 m wide from the bluff to the berth, loading platform BoxGeometry 18 x 2 x 10 with two breasting dolphins. Water: large plane `#2E4F55` roughness 0.15 metalness 0.2, lit by AKT.environment so the dawn sky reflects. Key DirectionalLight `#F2B49A` intensity 2.2 from azimuth 140 degrees elevation 3 degrees (low, from the right), castShadow; HemisphereLight sky `#3A4E78` ground `#1A2228` 0.5. Fog `#3A4A6A` near 120 far 600. `AKT.snapshot` and check `.ok`; fallback for `webglOK()===false` is the same scene in Canvas 2D gradient solids (tank cylinders as linear bands, trestle as stroked bents). Then 2D over the render: phantom tanker hull outline in `#5AC8F0` 2.5 px dashed `14 8` traced from projected hull corners (bow and stern points projected with `camera.project`), with a reflected dashed copy at 40 percent alpha; two sea smoke bands as blurred horizontal strips of `#A9B4BD` at alpha 0.18 and 0.10 with a lit top edge; ripple displacement over the reflection. `AKPOST.grade` (exposure -0.05, contrast 1.08, lift cool, vignette 0.22). Polaris drawn after the grade as SVG.
8. **Data-in-art mapping.** One empty berth = the terminal room booked (C04) with no LNG bought (C20). No quantity is drawn in perspective.
9. **Palette assignment.** Sky `#10244A` to `#E3967A`, water `#2E4F55`, smoke `#A9B4BD`, tanks `#C9D2D8`, phantom `#5AC8F0`. Headline `#F4F8FF` on sky about L* 16 (about 14:1). Gold only on the Polaris.
10. **Type spec.** Kicker Manrope 700 22 px tracked 0.10em `#E3967A`. Headline Fraunces 600 opsz 144 SOFT 50, fit box 920 x 370, 84 to 124 px, max 3 lines authored with `<br>`, leading 1.0, tracking -0.02em. Art label Manrope 700 18 px tracked 0.10em `#5AC8F0`, `data-decorative` not used (it is real text).
11. **Iconography/anchor spec.** The terminal and its berth are the anchor; the dashed hull is the annotation. One leader from `BERTH RESERVED` to the berth's projected centre, declared in `window.__akLeaders`.

### D. VERIFICATION
12. **Reference intent.** A dawn location still for a long magazine feature on Alaska energy, shot from a boat off the Nikiski docks.
13. **Risk flags.** The dashed hull reading as a real ship: dashes plus phantom ice only, no fill. Tanks reading as clip art: PBR with rim light and reflection. Headline crowding the bluff: fit box ends at y 560, bluff top at y 640.
14. **Acceptance checklist.**
   - [ ] $54 million a year is the largest type and reads at thumb size
   - [ ] the terminal reads as tanks and a trestle on a bluff, rim-lit from the right
   - [ ] the hull is dashed phantom ice only, alongside an empty berth
   - [ ] the lower third is water with reflection and sea smoke, not flat colour
   - [ ] gold appears only on the Polaris
   - [ ] the leader ends on the berth

## SLIDE 02 — THREE AGREEMENTS, THREE PLACES (payoff)

### A. NARRATIVE
1. **Beat.** Payoff, immediately: what Chugach signed and where each piece sits. Plants "what did Chugach give up at Beluga?"
2. **COPY, final.**
   - kicker: `DECEMBER 3RD, THREE AGREEMENTS` (C01)
   - headline: `Chugach put its Hilcorp gas` / `on paper to 2031.` (C03)
   - body: `Its two-thirds of the Beluga River Unit goes to Hilcorp. Hilcorp's firm supply runs to June 30th, 2031. A 10-year deal books LNG import room at Nikiski. The RCA still has to approve.` (C02, C03, C04, C06)
   - map labels: `BELUGA RIVER UNIT` (C02, C11), `KENAI LNG, NIKISKI` (C04), `ANCHORAGE`, water name `COOK INLET`
   - counter `02 / 09`; site fixture
3. **Reader takeaway.** Three signed pieces, two on Cook Inlet's shores, all still before the RCA.

### B. COMPOSITION
4. **Layout map.** Kicker, headline and body cols 1 to 7, rows 1 to 4 (y 140 to 620), set over the plain upper sky margin of the map where the land is north of the frame. The map fills the frame below and to the right: an equirectangular plan scaled by cos(61 degrees), lon -152.4 to -148.9, lat 59.9 to 61.75, fitted to x 0 to 1080, y 300 to 1350 so that Anchorage sits near (860, 470), Beluga near (520, 500) and Nikiski near (410, 830). Labels sit beside their nodes on water. Focal point: the Beluga gold node. Eye path: headline -> body -> Beluga -> Nikiski ring -> Anchorage. Quiet zone: the open inlet water at the centre.
4a. **Lower-third treatment.** The lower third carries the Kenai Peninsula's land hachured from the DEM (strokes by slope, tone by aspect), the graded silt water of lower Cook Inlet with faint tide lines, and the Nikiski ring and its label on the east shore.
5. **Depth plan.** Paper-dark ground `#0B1626` -> silt water graded `#2E4F55` to `#1C3238` toward the edges -> hachure land -> nodes and labels -> DOM type -> grain. A plan has no perspective; depth cues are tone (the land lit from the SE lifts off the water), occlusion (labels over water, the type block over a quiet margin), contrast falling toward the frame edge (vignette), and one light (SE at 4 degrees, every hachure stroke's tone).
6. **Continuity device state.** Sun arc glyph: dot low, rising. Gold on the Beluga node only. Phantom ice on the Nikiski ring only.

### C. ART DIRECTION
7. **Technique stack.** DEM via `AKS.loadDEM('@@ASSETS@@/geo/ak-cookinlet-dem')` then `AKS.smoothDEM(dem, 2, 2)`, sampled with `sampleCubic`. Slope and aspect hachure written for this slide: a jittered grid of seeds at 6 px spacing (seed 1204), at each land point (height > 2 m) compute the gradient by central difference on the cubic sampler, draw a stroke along the downslope direction of length 3 + 9 * slope_norm px and width 0.6 + 1.6 * slope_norm, ink tone from aspect against a sun at azimuth 140 elevation 4 (lit faces `#C8D3DA`, lee `#3A4A58`). Water: below 2 m, filled `#2E4F55`, with eight tide lines as slow streamlines `#5E7C7C` alpha 0.25. Coastline not stroked; the edge is where the hachure starts. Beluga node: gold disc r 9 with a dark ring; Nikiski: phantom ice ring r 11, dashed. Anchorage: snow dot r 6. Leaders from each label to its node declared in `window.__akLeaders`. Type reserve with `AKPOST.reserve` (ground colour `#0B1626`) under the copy block before the grade. `AKPOST.grade` (contrast 1.06), `AKPOST.holdInk` gold last.
8. **Data-in-art mapping.** Three nodes = the three agreements' places (C01, C02, C04); Anchorage is the city for scale. Hachure is real slope from the DEM; no invented relief.
9. **Palette assignment.** Ground `#0B1626`, water `#2E4F55`, hachure lit `#C8D3DA` lee `#3A4A58`, gold `#FFC72C` Beluga node only, phantom `#5AC8F0` Nikiski ring only. Body `#F4F8FF` on the ground about L* 8 (over 15:1).
10. **Type spec.** Kicker Manrope 700 22 px tracked 0.10em `#E3967A`. Headline Fraunces 600, fit box 600 x 200, 56 to 72 px, max 3 lines. Body Manrope 500 30 px leading 1.36, width 560. Map labels Manrope 700 20 px caps tracked 0.08em `#F4F8FF` with a 3 px `#0B1626` halo; water name Fraunces 400 22 px tracked 0.3em `#7F93B5`.
11. **Iconography/anchor spec.** The real inlet is the anchor; three leaders of under 120 px each, from label to node.

### D. VERIFICATION
12. **Reference intent.** A Swiss topographic plate (Imhof) at night, one inlet and three dots.
13. **Risk flags.** Hachure reading as noise: slope-driven length, aspect-driven tone, smoothed DEM. Body over land: the copy block sits over the sky margin north of the map's land, reserved. Grid lattice showing: cubic sampler only.
14. **Acceptance checklist.**
   - [ ] the land reads as relief lit from the SE, the water as water
   - [ ] three labelled places, each leader landing on its node
   - [ ] Beluga gold, Nikiski dashed ice ring, Anchorage plain
   - [ ] body text clear of hachure
   - [ ] lower third carries the Kenai Peninsula relief

## SLIDE 03 — BELUGA, A FIELD FOR GAS

### A. NARRATIVE
1. **Beat.** Escalation: what Chugach gave up and what it gets back. Plants "the payment gas stops in June 2030; what comes after?"
2. **COPY, final.**
   - kicker: `BELUGA, WEST SIDE OF COOK INLET` (C11)
   - headline: `A gas field,` / `traded for gas.` (C02, C08)
   - body: `Chugach's two-thirds of the Beluga River Unit goes to Hilcorp in a non-cash sale. Chugach gets about 21 Bcf of payment gas through June 2030. Hilcorp takes on Chugach's future liabilities in the field.` (C02, C08, C09, C10)
   - quote: `"So they shed a significant liability in having Hilcorp take over."` attribution `LARRY PERSILY, TO THE ADN` (C25)
   - disc labels: `21 BCF, PAYMENT GAS` (C09) and `70 BCF, RAILBELT USE IN A YEAR` (C37)
   - counter `03 / 09`; site fixture
3. **Reader takeaway.** Chugach swapped its field for a fixed amount of gas that runs out in June 2030.

### B. COMPOSITION
4. **Layout map.** Copy block cols 1 to 7, rows 1 to 4 (y 140 to 660): kicker, headline, body. Quote cols 1 to 7 at y 690 to 790. The engraved terrain (lon -151.75 to -150.55, lat 60.95 to 61.55) fills the whole frame behind, land in the upper and right parts, the inlet water low and to the right; the copy sits over the dark flats and sky-free upper left where the engraving is reserved. Two equal-area discs on the water at the lower right: 21 Bcf at (640, 1060), 70 Bcf at (850, 1010). Beluga marker at its true position. Focal point: the gold disc. Eye path: headline -> body -> quote -> discs.
4a. **Lower-third treatment.** The lower third carries the engraved Beluga flats and shoreline (swelled white lines modelling the low terrain toward the water) and the two discs standing on the engraved water, each with a soft cast onto it.
5. **Depth plan.** Ground `#081322` -> engraved terrain (white lines on dark, swell by light) -> water band with horizontal engraved lines -> discs with cast shadows -> quote and copy -> grain. Cues: tone (light swell), occlusion (discs over water lines), one light (SE, azimuth 135, elevation 22 for the engraving so the lines read, as the dossier spec allows for this bench), shadow (disc casts).
6. **Continuity device state.** Sun dot rising. Gold on the 21 Bcf disc only.

### C. ART DIRECTION
7. **Technique stack.** White-line engraving written for this slide: horizontal scan lines every 5 px in screen space; along each line sample the DEM height h and the shade s = lambert(normal, light az 135 el 22); the line's y offset is -h * 0.035 px (a gentle oblique lift so the lines wrap the form) and its width swells 0.4 + 2.2 * s; stroke `#E6EDF2` at alpha 0.85; water lines (h < 2 m) are flat, width 0.5, `#5E7C7C`. Reserve the copy with an offscreen field and `AKPOST.reserve(..., {erase: true})` on measured line boxes. Discs: flat 2D circles, radius r = k * sqrt(Bcf) with k = 9.8 px, so 21 Bcf r = 44.9 px and 70 Bcf r = 82.0 px; the 21 disc filled gold `#FFC72C` with a darker rim, the 70 disc an outlined snow ring `#F4F8FF` 2 px with a faint fill, each with a 6 px soft cast down-left. Beluga marker: a small snow tick with label `BELUGA` at (-151.04, 61.19). `AKPOST.grade` then `holdInk` gold.
8. **Data-in-art mapping.** Disc areas proportional to Bcf: 21 (C09) and 70 (C37), one scale. The 70 is a yearly use, the 21 a total through June 2030, and the labels say so; they share a unit, not a time base.
9. **Palette assignment.** Ground `#081322`, lines `#E6EDF2`, water lines `#5E7C7C`, gold disc only. Body `#F4F8FF` on reserved ground about L* 6.
10. **Type spec.** Kicker Manrope 700 22 px `#E3967A`. Headline Fraunces 600, fit box 620 x 200, 64 to 84 px, 2 lines. Body Manrope 500 30 px leading 1.36 width 580. Quote Fraunces 400 30 px leading 1.3 `#DCE4EA` with straight quotes; attribution Manrope 700 18 px tracked 0.1em `#B8C6CF`. Disc labels Manrope 700 18 px caps `#F4F8FF`.
11. **Iconography/anchor spec.** The Beluga flats are the anchor. Disc labels sit beside each disc with no leaders.

### D. VERIFICATION
12. **Reference intent.** A banknote-style intaglio plate of the west shore, with two coins of gas on the water.
13. **Risk flags.** Engraving at max width everywhere: elevation 22 key. Discs read as a time comparison: labels state "payment gas" and "use in a year". Body and quote over lines: erase reserve.
14. **Acceptance checklist.**
   - [ ] the terrain reads as engraved relief, lines swelling on lit faces
   - [ ] the 21 disc is visibly smaller than the 70 ring, by area
   - [ ] the quote is in straight quotes and attributed
   - [ ] gold only on the 21 disc
   - [ ] lower third carries engraved flats and the discs with casts

## SLIDE 04 — THE INLET AT NOON (breather, masterful depth)

### A. NARRATIVE
1. **Beat.** Rest and backstory in one picture: the inlet that once gave far more. Plants "so where does the next gas come from?"
2. **COPY, final.**
   - headline: `Cook Inlet once gave` / `more than 200 Bcf a year.` (C38)
   - line: `The Railbelt now uses about 70.` (C37)
   - counter `04 / 09`; site fixture
3. **Reader takeaway.** The inlet is the same place, giving far less.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 10 in the sky band, y 140 to 340; line y 360 to 410. The render fills the frame: a high perspective camera above Anchorage looking SSW down the inlet; horizon at y 470 (35 percent), the inlet's water a pale glitter path running from the lower centre to the horizon, the Kenai lowlands on the left, the west shore and Mt Susitna on the right, a near ridge (Chugach front foothills) blurred across the lower left. Focal point: the narrows at the Forelands near (560, 560). Quiet zone: the pearl sky.
4a. **Lower-third treatment.** BREATHER, the deck rests after three dense frames and before the terminal; the lower third still carries the rendered near ridge and the lit Turnagain and Knik water in the foreground with long terrain shadows, and `data-breather` is set.
5. **Depth plan.** Sky pearl `#D8D2CB` to `#9FB0C2` -> far horizon fogged -> the inlet narrowing to the Forelands (sharp mid plane) -> west shore relief -> near water -> near ridge blurred (repoussoir, lower left) -> type -> grain. Cues: occlusion (ridges), atmospheric perspective (exp2 fog density 0.0022 in pearl), scale (terrain detail falls with distance), depth of field (near ridge blurred via a second offscreen pass), cast shadows (sun elevation 6 degrees), glitter path. Camera: perspective fov 52 at (lon -149.9, lat 61.30, 2600 m) looking toward (lon -151.3, lat 60.55, 0) with vertical exaggeration 2.2; pitch about -5 degrees, f = 675 / tan 26 = 1384, horizonY = 675 - tan(5) * 1384 = 554, then the vertical offset of the look target puts the drawn horizon near y 470.
6. **Continuity device state.** Sun dot at the apex. No gold, no phantom.

### C. ART DIRECTION
7. **Technique stack.** akthree heightfield: a PlaneGeometry 360 x 340 segments over lon -152.6 to -149.2, lat 59.9 to 61.75, positions in km on a local equirectangular frame (x = (lon + 150.9) * 53.9, z = (61.2 - lat) * 111.2), y = max(h, 0) * 0.0022 (km, exaggerated); vertex colours: water (h <= 0) `#3E5A5E` rough 0.12, land graded spruce `#1E2C26` to snow `#E8EEF2` above 600 m. Key DirectionalLight `#F6E6D2` from azimuth 200 elevation 6, shadow map 4096, bias -0.0005; HemisphereLight `#B7C4D2`/`#2A3236` 0.6. Water material MeshStandardMaterial roughness 0.08 metalness 0.3 with AKT.environment so the sun's glitter path appears. Fog exp2 `#CDC8C2` density tuned to fade the horizon. Snapshot sentinel checked. Fallback for `webglOK()===false`: AK3D heightfield painter's render with Lambert shading and the same fog. Near ridge: re-render the nearest 8 km band to a second offscreen and blur it 12 design px before compositing. `AKPOST.grade` (exposure 0.05, contrast 1.05, gain warm, bloom on the glitter 0.3).
8. **Data-in-art mapping.** None in the art; the two numbers are type (C38, C37). The terrain is the real DEM.
9. **Palette assignment.** Sky pearl, water `#3E5A5E` lit to `#F3E4CF` in the glitter, land spruce to snow. Headline `#0A1424`? No: the sky is light, so the headline is set in `#0B1626` night ink at the top where the sky is palest (L* about 82, about 13:1).
10. **Type spec.** Headline Fraunces 600, fit box 920 x 200, 60 to 84 px, 2 lines authored, `#0B1626`. Line Manrope 600 32 px `#1C2C3C`.
11. **Iconography/anchor spec.** The real inlet is the anchor; no labels, no leaders (a rest beat).

### D. VERIFICATION
12. **Reference intent.** The view every Anchorage reader knows from a flight out of Ted Stevens in December, made precisely.
13. **Risk flags.** Dark text on a light frame breaking the night register: the deck's one light frame, declared as the tonal peak. Shadow acne at a 6 degree sun: explicit bias. Flat render: exaggeration 2.2 and fog.
14. **Acceptance checklist.**
   - [ ] the frame reads as Cook Inlet seen from above Anchorage, looking down the inlet
   - [ ] one sharp mid plane, a blurred near ridge, fog to the horizon
   - [ ] long shadows toward the camera, a glitter path on the water
   - [ ] the headline reads at thumb size
   - [ ] this is the brightest frame on the contact sheet

## SLIDE 05 — NIKISKI, THE BERTH BOOKED

### A. NARRATIVE
1. **Beat.** The import piece, with its numbers and its absence. Plants "who pays for the room?"
2. **COPY, final.**
   - kicker: `KENAI LNG, NIKISKI` (C04)
   - headline: `The berth is booked.` / `The ship isn't.` (C04, C20)
   - body: `About 12 Bcf a year of room, up to 60,000 Mcf a day, for about $54 million a year. First LNG is expected in July 2029. The LNG itself comes under separate, future agreements.` (C13, C14, C12, C15, C20)
   - art labels: `KENAI LNG` (C04), `NO LNG BOUGHT YET` (C20) on the lane
   - counter `05 / 09`; site fixture
3. **Reader takeaway.** Room is reserved and priced; the gas to fill it isn't.

### B. COMPOSITION
4. **Layout map.** Copy block cols 1 to 7, rows 1 to 4 (y 140 to 640) over the Kenai lowland land mass, which is plain dark land in this plan (land drawn flat, the art is on the water). Map: lon -152.8 to -150.6, lat 59.8 to 61.0, Nikiski near (760, 560) on the east shore, the lower inlet water filling the centre and bottom, the west shore on the left edge. The dashed inbound lane enters from the bottom edge at x 540 and curves north to the berth. Focal point: the berth at Nikiski. Eye path: headline -> body -> berth -> lane down to the frame edge.
4a. **Lower-third treatment.** The lower third carries the streamline-modelled water of the lower inlet, tapered lines with lit crests on the sun side and denser bunching toward the Forelands, the dashed inbound lane with its label, and a dashed hull outline at the lane's lower end reflected faintly in the lines.
5. **Depth plan.** Land `#0E1A1E` flat with a 1 px lit coast edge on the SE side -> water `#22383E` -> streamlines -> lane and hull (phantom) -> labels -> DOM -> grain. Cues: tone (streamline density and lit crests), occlusion, one light (afternoon sun azimuth 215 low, crests lit on the sun side), vignette.
6. **Continuity device state.** Sun dot past the apex. Phantom ice on the lane and hull. No gold.

### C. ART DIRECTION
7. **Technique stack.** Streamline field written for this slide: a vector field from the inlet's axis (bearing 205 degrees, rotated toward the shore normals near land using the DEM gradient so lines run along the shore), plus fbm curl noise (seed 1205, freq 0.004) at 0.25 weight; seeds on a jittered 9 px grid on water only; each line stepped 1.5 px for up to 240 steps, collision-spaced on a 6 px occupancy grid, tapered width 0.4 to 1.8 to 0.4; colour `#7F9AA0` with lit crest tint `#C9D6DA` where the line's direction faces the sun; lines thicken where the inlet narrows at the Forelands (density from the inverse of the local water width). Lane: a cubic from (540, 1350) to the berth, `#5AC8F0` 3 px dashed `16 10`; hull outline 160 x 42 px dashed at (470, 1200). Copy reserve via `AKPOST.reserve({erase: true})` on the streamline offscreen (land under the copy carries no streamlines anyway). `AKPOST.grade` (contrast 1.08).
8. **Data-in-art mapping.** The lane's width is constant; nothing scaled. The numbers are in type (C12, C13, C14, C15).
9. **Palette assignment.** Land `#0E1A1E`, water `#22383E`, lines `#7F9AA0` and `#C9D6DA`, phantom `#5AC8F0`. Body `#F4F8FF` on land about L* 9.
10. **Type spec.** Kicker Manrope 700 22 px `#5AC8F0`. Headline Fraunces 600, fit box 620 x 200, 64 to 84 px, 2 lines. Body Manrope 500 30 px leading 1.36 width 580. Labels Manrope 700 19 px caps.
11. **Iconography/anchor spec.** The berth at Nikiski is the anchor; the lane label sits beside the lane, no leader.

### D. VERIFICATION
12. **Reference intent.** A NOAA tidal current chart reworked as a night plate.
13. **Risk flags.** The lane reading as a real shipping route: it is phantom ice, unlabelled as a route, labelled NO LNG BOUGHT YET. Streamlines under text: land under the copy.
14. **Acceptance checklist.**
   - [ ] the water reads as flowing streamlines, denser at the narrows
   - [ ] the lane and hull are dashed phantom ice only
   - [ ] no gold anywhere
   - [ ] all four numbers legible in the body
   - [ ] lower third carries streamlines and the hull

## SLIDE 06 — THE BILL

### A. NARRATIVE
1. **Beat.** The consequence every member feels. Plants "and when does each piece run out?"
2. **COPY, final.**
   - kicker: `ANCHORAGE, 2028 TO 2030` (C17)
   - numeral: `18% to 22%` (C17)
   - line: `Chugach's estimate of how much total bills could rise.` (C17)
   - body: `A Chugach spokesperson put it at about $25 on an average residential bill. Chugach has roughly 90,000 members. Shipped LNG costs more than piped Cook Inlet gas.` (C23, C24, C29)
   - art label: `EACH LIGHT, 100 MEMBERS` [design]
   - counter `06 / 09`; site fixture
3. **Reader takeaway.** Bills could rise about a fifth, and the reason is imported gas.

### B. COMPOSITION
4. **Layout map.** Numeral cols 1 to 10, y 150 to 330, the frame's largest type. Line y 340 to 400. Body cols 1 to 7, y 420 to 560. Stipple plate: lon -150.05 to -149.35, lat 61.05 to 61.35, the Chugach front range across the upper right and right, the Anchorage bowl in the lower centre with 900 sodium lights, Knik Arm and Turnagain Arm water on the left edge. Label beside the lights at (140, 1140). Focal point: the lit bowl. Quiet zone: the dark water at the left under the copy.
4a. **Lower-third treatment.** The lower third carries the Anchorage bowl's 900 sodium lights, each with a small warm halo, over stippled foothill terrain whose density models the lee faces, and the dark water of Turnagain Arm at the lower left holding a graded reflection of the coastal lights.
5. **Depth plan.** Dusk sky absent (plan) -> water `#0C1620` -> stipple terrain (density by shade) -> lights with tiny glow -> type -> grain. Cues: tone (stipple density), one light (sun azimuth 225 elevation 1, lighting west faces), glow halos, vignette.
6. **Continuity device state.** Sun dot low on the right.

### C. ART DIRECTION
7. **Technique stack.** Blue-noise stipple written for this slide: candidate points by Poisson disk (min distance 2.6 px, seed 1206) over land; keep each with probability (1 - shade)^1.3 where shade is Lambert toward az 225 el 8 on the smoothed DEM (x 2 exaggeration); dot radius 0.7 to 1.2 px `#C8C0B6`; lit west faces sparse, lee dense; above 700 m a faint alpenglow tint `#E3967A` at alpha 0.5. Lights: 900 points by rejection sampling inside the bowl (land below 120 m and east of the coast, seed 6), each r 1.4 `#D9772E` with a 4 px halo alpha 0.25; their centres pushed to `window.__akAssert` as `points`. Water: `#0C1620` with a faint graded reflection of the lights near the coast. `AKPOST.grade` (contrast 1.07, warm gain).
8. **Data-in-art mapping.** 900 lights = roughly 90,000 members at 100 per light (C24, [design] ratio); declared as a count assertion.
9. **Palette assignment.** Water `#0C1620`, stipple `#C8C0B6`, lights `#D9772E` (not gold), alpenglow tint. Numeral `#F4F8FF`. No gold.
10. **Type spec.** Kicker Manrope 700 22 px `#E3967A`. Numeral Fraunces 600 opsz 144, fit box 920 x 180, 120 to 168 px, 1 line, tabular. Line Manrope 600 30 px. Body Manrope 500 30 px leading 1.36 width 580. Label Manrope 700 18 px caps `#D9772E`.
11. **Iconography/anchor spec.** The bowl and its lights are the anchor. No leaders.

### D. VERIFICATION
12. **Reference intent.** A night satellite view of Anchorage drawn as a stipple engraving.
13. **Risk flags.** Lights reading as a density map of members: label states the ratio and the lights fill the bowl evenly. Numeral wrapping: fit to one line.
14. **Acceptance checklist.**
   - [ ] 18% to 22% is the largest type, one line
   - [ ] the range reads as relief by stipple density
   - [ ] 900 lights, counted by the frame
   - [ ] lights are sodium amber, not gold
   - [ ] lower third carries lights over stippled terrain and water

## SLIDE 07 — THE RECORD (keepable data)

### A. NARRATIVE
1. **Beat.** The keepable sheet: every date on paper and what isn't. Plants "one place isn't on this record."
2. **COPY, final.**
   - kicker: `THE DATES ON PAPER`
   - headline: `Every gas date, side by side.`
   - rows (label, then the date or status at the bar's end):
     - `CHUGACH'S CURRENT HILCORP CONTRACT` / `ENDS MARCH 31ST, 2028` (C07)
     - `HILCORP FIRM SUPPLY` / `TO JUNE 30TH, 2031` (C03)
     - `BELUGA PAYMENT GAS, ABOUT 21 BCF` / `TO JUNE 2030` (C09)
     - `KENAI LNG ROOM, 10 YEARS` / `FIRST LNG EXPECTED JULY 2029` (C04, C15)
     - `LNG SUPPLY` / `NOT YET BOUGHT` (C20)
     - `MATANUSKA ELECTRIC CONTRACT` / `ENDS 2029` (C39)
     - `ENSTAR CONTRACT` / `ENDS 2033` (C40)
   - footer: `Each Chugach agreement awaits RCA review.` (C06)
   - axis year labels `2027` `2028` `2029` `2030` `2031` `2032` `2033` `2034` [design]
   - counter `07 / 09`; site fixture
3. **Reader takeaway.** One sheet with every gas date, and the one line that has no date.

### B. COMPOSITION
4. **Layout map.** Kicker y 140, headline y 170 to 260 cols 1 to 10. Axis: x 80 (January 1st, 2027) to x 1000 (January 1st, 2034), 920 px for 84 months, so 10.952 px per month; year ticks on a baseline at y 1180. Seven rows from y 330 to 1110, 112 px apart, each a label line above a 30 px bar. Bars start at the left edge of the axis (already running) unless stated. Footer y 1214. Focal point: the gold firm-supply bar's end at June 30th, 2031 (x 80 + 54 * 10.952 = 671). Eye path: headline -> rows top to bottom -> footer.
4a. **Lower-third treatment.** The lower third carries the last three rows' bars (MEA, Enstar and the dashed LNG supply row), each modelled with a lit top edge, a lee underside and its material hatching, standing above the axis baseline, plus the engraved axis ground band with year ticks.
5. **Depth plan.** Ground `#0B1626` with a faint paper tooth -> row guides (hairlines) -> bars (cased, hatched, a 1 px lit top and a 2 px lee) -> labels -> grain. Cues: tone and casing lift the bars off the ground; a soft 4 px cast under each bar; no perspective (a quantity).
6. **Continuity device state.** Sun dot setting, half disc on the right. Gold on the firm-supply and payment-gas bars. Phantom on the LNG supply row.

### C. ART DIRECTION
7. **Technique stack.** Canvas 2D drafting written for this slide. Signed bars (firm supply, payment gas): gold `#FFC72C` crosshatch at 45 and 135 degrees, 5 px pitch, 1.2 px lines over a `#4A3A10` fill, cased 1.5 px. Contract bars (Chugach current, MEA, Enstar): snow-grey `#9FB0BF` parallel hatch at 45 degrees, 6 px pitch. Terminal room bar: phantom-free solid outline in `#B8C6CF` hatched sparse, starting at July 2029 and running to the frame's right edge with an arrow (10 years runs past 2034). LNG supply row: dashed `#5AC8F0` outline only, no fill, label `NOT YET BOUGHT`. Bar ends at true months: March 31st, 2028 x = 80 + 15 * 10.952 = 244; June 2030 x = 80 + 42 * 10.952 = 540 (end of June: 80 + 42 * 10.952 = 540); June 30th, 2031 x = 671; July 2029 start x = 80 + 30 * 10.952 = 409; MEA 2029 ends at the year's span shown as a bracket from 2029 start to end (x 299 to 431) because the month isn't known; Enstar 2033 likewise bracket x 818 to 950. `data-scale` declares the axis with every tick and bar end as a mark with its meaning. `AKPOST.grade` light (contrast 1.03), `holdInk` gold last.
8. **Data-in-art mapping.** x is linear in months from January 1st, 2027 (C07, C03, C09, C15, C39, C40). Year-only dates are drawn as brackets across the year, never as a false month.
9. **Palette assignment.** Ground `#0B1626`, gold `#FFC72C` signed gas only, grey `#9FB0BF` contracts, phantom `#5AC8F0` LNG supply. Labels `#F4F8FF` on ground (over 15:1).
10. **Type spec.** Kicker Manrope 700 22 px `#E3967A`. Headline Fraunces 600, fit box 920 x 100, 56 to 72 px, 1 line. Row labels Manrope 700 20 px caps tracked 0.06em `#F4F8FF`; end values Manrope 600 20 px `#B8C6CF` right of each bar end. Axis years JetBrains Mono 500 18 px `#8FA3B5`. Footer Manrope 500 26 px.
11. **Iconography/anchor spec.** The record is the anchor; no leaders, every value sits at its bar's end.

### D. VERIFICATION
12. **Reference intent.** A utility rate case exhibit drawn by a careful draughtsman, the one page a staffer pins up until 2028.
13. **Risk flags.** Value text colliding with the next bar: values sit right of each bar end on the label line. Year-only dates faking a month: brackets. Axis marks undeclared: every tick in `data-scale`.
14. **Acceptance checklist.**
   - [ ] every bar ends at its true month or spans its year
   - [ ] gold only on the two signed-gas bars
   - [ ] the LNG supply row is a dashed empty outline
   - [ ] Enstar is the only bar past 2031 among the contracts
   - [ ] lower third carries hatched bars above the axis

## SLIDE 08 — JBER, A NEW CONNECTION (the AI turn)

### A. NARRATIVE
1. **Beat.** The turn: the AI data center question meets this gas. Plants "what does Anchorage require before a data center?"
2. **COPY, final.**
   - kicker: `IN MAY, BEFORE THESE AGREEMENTS` (C30)
   - headline: `The Air Force offered JBER` / `sites for AI data centers.` (C30, C33)
   - body: `Chugach and Golden Valley said dwindling Cook Inlet gas can't power a large data center. The JBER sites have "insufficient power" and need "a new connection" to Chugach. Chugach's December 3rd release doesn't mention data centers.` (C31, C33, C34, C45)
   - map labels: `JBER` (C33), `ANCHORAGE`, `A NEW CONNECTION` (C34)
   - counter `08 / 09`; site fixture
3. **Reader takeaway.** The Air Force's AI data center sites at JBER would need power Chugach said it can't supply from Cook Inlet gas.

### B. COMPOSITION
4. **Layout map.** Copy block cols 1 to 8, y 140 to 640, over the dark water of Knik Arm and the flats northwest of the city (this plan puts water upper left). Contour plate: lon -150.25 to -149.35, lat 61.08 to 61.48, Anchorage near (520, 1010), JBER near (690, 880), the Chugach foothills on the right half, Knik Arm diagonal across the upper left. The 230 kV and 138 kV lines from the committed transmission geodata drawn pale. A forget-me-not dashed ring at JBER with a dashed connector toward the nearest drawn line, labelled `A NEW CONNECTION`. Focal point: the JBER ring. Quiet zone: Knik Arm under the copy.
4a. **Lower-third treatment.** The lower third carries the Anchorage bowl and the foothills as stepped contours lit on their west faces by the last light, the city's sodium glow in a soft pool, and the pale transmission lines crossing toward the south.
5. **Depth plan.** Water `#08121E` -> contour terrain, stroke tone stepping with elevation and lit on west faces -> transmission lines -> JBER ring and connector -> labels -> DOM -> grain. Cues: tone stepping, one light (sun below the horizon at az 230, the west faces faintly lifted), glow pool, vignette.
6. **Continuity device state.** Sun glyph: dot below the horizon, hollow ring. Phantom on the connector only; the JBER ring in forget-me-not. No gold.

### C. ART DIRECTION
7. **Technique stack.** d3 contours (`d3.v7.min.js`) on a 360 x 240 grid sampled with `sampleCubic` from the smoothed DEM over the plate; thresholds every 50 m from 25 m to 1500 m; each contour stroked 0.6 to 1.6 px by elevation, tone from `#3C5368` low to `#C3CFDA` high, and multiplied by a west-face lift (dot of the contour's local gradient with the light direction) so west-facing slopes read brighter; index contours every 250 m at 1.8 px. Water: `#08121E` with three faint tide lines. Transmission: features of `ak-transmission-69kv.geo.json` whose points fall in the plate, drawn `#7F93B5` 1.2 px, cased dark. City glow: a soft radial pool `#D9772E` alpha 0.16 over the bowl, then 140 small sodium points. JBER: ring r 22 `#6EA5FF` 2.5 px dashed `8 6`; connector a 90 px dashed `#5AC8F0` stroke from the ring toward the nearest transmission vertex, stopping 18 px short of it; label beside the connector, leader declared. `AKPOST.grade` (contrast 1.08, cool lift).
8. **Data-in-art mapping.** None quantitative. Transmission lines are the committed geodata, no invented line. The connector's gap is the drawing state of C34.
9. **Palette assignment.** Water `#08121E`, contours `#3C5368` to `#C3CFDA`, lines `#7F93B5`, forget-me-not `#6EA5FF` at JBER only, phantom connector `#5AC8F0`. Body `#F4F8FF` on water about L* 5.
10. **Type spec.** Kicker Manrope 700 22 px `#6EA5FF`. Headline Fraunces 600, fit box 640 x 200, 60 to 80 px, 2 lines authored. Body Manrope 500 30 px leading 1.36 width 600. Labels Manrope 700 19 px caps with dark halo.
11. **Iconography/anchor spec.** JBER on the real terrain is the anchor; one leader from `A NEW CONNECTION` to the connector midpoint.

### D. VERIFICATION
12. **Reference intent.** A USGS topographic quadrangle at blue hour with one blue mark on it.
13. **Risk flags.** Implying the agreements were made for AI: the body says plainly they don't mention data centers. Contours busy under text: Knik Arm water under the copy. Inventing a site footprint: only a ring at the JBER point, no parcel.
14. **Acceptance checklist.**
   - [ ] contours read as foothills lit faintly from the west
   - [ ] the JBER ring is forget-me-not, the connector dashed and stopping short
   - [ ] transmission lines are pale and real
   - [ ] the body names that the agreements don't mention data centers
   - [ ] lower third carries contour terrain, city glow and lines

## SLIDE 09 — CLOSE (single ask)

### A. NARRATIVE
1. **Beat.** Close on the rule that ties it together and one ask.
2. **COPY, final.**
   - headline: `A data center in Anchorage` / `needs a utility assurance of` / `"sufficient system capacity."` (C35)
   - line: `Chugach's firm Hilcorp gas is on paper to June 30th, 2031.` (C03)
   - ask: `Save this. On March 31st, 2028, check it against what got signed.` (C07)
   - wordmark `ALASKA.AI` with the Polaris; counter `09 / 09`; site fixture
3. **Reader takeaway.** Keep the record and hold the next data center pitch to it.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 11, y 150 to 420, in the dark upper sky above the aurora's top edge. Line y 440 to 520. Ask cols 1 to 10 at y 1090 to 1180 over the dark water. The aurora curtains hang from y 300 to 820 across the right two thirds; Mt Susitna's silhouette from the DEM on the horizon at y 900; the water y 900 to 1350 holds the broken reflection. Polaris gold above the curtains at (900, 330). Focal point: the aurora's brightest fold at (700, 640). Quiet zone: upper left sky.
4a. **Lower-third treatment.** The lower third carries the dark inlet water holding a rippled reflection of the green curtains, Mt Susitna's silhouette and the far shore in two fog depths, and the ask set on the water's darkest band.
5. **Depth plan.** Night sky `#040912` -> stars (sparse, seeded) -> aurora curtains (screen blend) -> far shore silhouette (fog depth 2) -> Mt Susitna (fog depth 1) -> water with reflection -> type -> grain. Cues: occlusion (mountain over the aurora's foot), atmospheric perspective (two silhouette depths), reflection, scale.
6. **Continuity device state.** Sun glyph: no dot, the Polaris above the arc. Gold on the Polaris only.

### C. ART DIRECTION
7. **Technique stack.** Aurora written for this slide: three curtains, each a polyline of 160 points along x with y = base + 60 * fbm(x * 0.003, seed) (seeds 9, 19, 29); for each point draw a vertical gradient ray 140 to 320 px tall, `#3CE6B4` at the foot fading to transparent, with a violet top `#9664E6` at alpha 0.05 on the tallest folds only (green-first), composited with `lighter` at alpha 0.06 per ray, then blurred 6 design px on an offscreen. Mt Susitna: the DEM's horizon profile seen from Anchorage looking west (for each azimuth from 250 to 300 degrees, the maximum elevation angle along the ray, from `sampleCubic`), filled `#0A121C`, a far-shore band behind it `#101B28`. Water: the aurora offscreen flipped, squashed 0.6, displaced by a sine ripple, alpha 0.35. Stars: 240 seeded points r 0.5 to 1.1. `AKPOST.grade` (bloom on the curtains 0.25). Polaris as SVG after the grade.
8. **Data-in-art mapping.** None; Mt Susitna's profile is the real DEM.
9. **Palette assignment.** Sky `#040912`, aurora `#3CE6B4` (violet trace only), silhouettes `#0A121C` and `#101B28`, gold Polaris only. Headline `#F4F8FF` on sky about L* 3.
10. **Type spec.** Headline Fraunces 600, fit box 920 x 270, 56 to 76 px, max 3 lines authored. Line Manrope 600 30 px `#DCE4EA`. Ask Manrope 700 32 px `#F4F8FF` leading 1.3, width 880.
11. **Iconography/anchor spec.** Mt Susitna seen from Anchorage is the anchor; no leaders.

### D. VERIFICATION
12. **Reference intent.** The December aurora over the inlet from Point Woronzof, a postcard every Anchorage reader has seen, made with care.
13. **Risk flags.** Aurora as purple slop: green-first, violet a trace. Text over the curtains: headline above their top edge, ask on dark water. Reading as wallpaper: Mt Susitna's real profile anchors it.
14. **Acceptance checklist.**
   - [ ] one ask, no source note
   - [ ] the aurora is green-first with a broken reflection
   - [ ] Mt Susitna's profile reads on the horizon
   - [ ] gold only on the Polaris
   - [ ] lower third carries water, reflection and silhouettes

## BUILD RECONCILIATION

Every dossier number the build changed, and planned elements that did not ship:
- Fixtures (all slides): wordmark and counter moved from y 58 to y 80 to sit inside the 80 px safe margin; counter 24 px (dossier 22); every map and object label raised to 24 px (dossiers said 18 to 22) to clear the type floor.
- slide 01: camera at (-30, 19, 175) looking at (-40, 36, -40), fov 50 (dossier (0, 6, 62) fov 46); the far range is painted into the sky background, not modelled; the phantom hull lies parallel to the shore, x -150 to -10, z 24 to 44, against the berth's seaward face (dossier 160 x 42 px at the berth); the reflection is limited to a 150 px band under the bluff; ripple glints added on the near water; sun from (420, 45, 60). Gold declared present on 01 for the Polaris.
- slide 02: map fitted to the box [0, 520, 1080, 830]; hachure seeds 6.5 px; flats (slope under 0.05) carry a faint stipple instead of strokes; the DEM's north edge at 61.9 N fades into the ground.
- slide 03: discs placed by searching for open water near (880, 1030); the 21 Bcf label sits left of its disc; the copy reserve erases the engraving at full strength.
- slide 04: camera above lon -149.62, lat 61.12 at 4.6 km looking at lon -151.25, lat 60.52 (dossier lon -149.9, lat 61.30, 2,600 m); sun azimuth 222, elevation 5 (dossier 200, 6); vertical exaggeration 0.0032 km per m (dossier 2.2x); DEM smoothed r 1; the near band defocused by four blurred bottom bands rather than a second render; December snow on the low flats with fbm mottling.
- slide 05: view lon -152.85 to -150.91, lat 60.055 to 61.255 (dossier -152.8 to -150.6, 59.8 to 61.0) so Nikiski sits at the copy's right; streamlines follow depth contours of a DEM smoothed r 5 blended with the 205 degree axis.
- slide 06: view lon -150.03 to -149.53, lat 61.12 to 61.42; stipple density from lee and lit faces relative to flat ground; the planned alpenglow wash was removed (it read as a smear); land and water get base tones.
- slide 07: rows 120 px apart from y 318; each value is right-aligned on its label line instead of at its bar end; the payment gas bar fades in from the left because its start date isn't published; footer reworded to "Each Chugach agreement awaits RCA review." (no aggregate count).
- slide 08: the KNIK ARM water label was dropped (it collided with the body); the connector runs from the JBER ring toward the nearest drawn transmission vertex more than 60 px away and stops 18 px short of it; land filled from a 2 m d3 contour.
- slide 09: headline reworded to "needs its utility to assure" (a preposition hung at a line end); Mt Susitna's profile drawn with vertical exaggeration 4.2; a near shore with stranded ice pans added to the lower third.

### Craft cycle (round 4) on 04, 06, 03, 01, 09
- slide 04: water carries a wind-ripple normal map (repeat 5 x 22, normalScale 0.07, roughness 0.18) so the glitter breaks.
- slide 06: lights snap to a jittered 11 px street lattice on land between 4 m and 120 m inside the bowl box, density falling with height; stipple lee/lit gain 26, gradient x4.5.
- slide 03: local-contrast shade on terrain under 220 m so the Beluga lowland engraves.
- slide 01: a broken rose glow column laid down the water under the sun side of the terminal.
- slide 09: far west shore lifted to #1C2E44 so the two fog depths separate.

### Rounds 2 and 3 (pixel round 2, flow round 3)
- slide 01: camera from [-14,24,250] look [-14,33,-40]; hull x -112..-6; bluff carries a strata texture with a snow lip; reflection is drawn per device row and blurred 1.2 px; plant lights removed.
- slide 02: ground lifted to #34364F (rose cobalt); hachure north edge fades per stroke with fbm; seeds fully jittered; headline breaks before "gas".
- slide 03: ground lifted to #2E3048 to #3B3551; EXAG 6.0, LIFT 0.12; shore colour blends over -3 to 4 m.
- slide 04: EX 0.0040, fog 0.0068, hemisphere 0.58, water #7F96A0 roughness 0.3.
- slide 05: view shifted to west -152.79, east -150.85 (the DEM starts at -152.8; the black strip was off-DEM); land 42,56,62; label NO LNG BOUGHT YET at hull +96, +8.
- slide 06: body trimmed to two sentences (the LNG cost sentence cut for rhythm); fixture patch feathered.
- slide 07: lee strip on the gold bars.
- slide 08: transmission lines 1.0 px at 0.62 alpha; connector aims at a vertex beyond 100 px.
- slide 09: aurora single 2.5 px blur pass; reflection is a mirrored, row-displaced copy with a smooth ramp to 330 px; mist band at the shore foot.

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-04. Do not hand-write these lines.
[PASS] render         9/9 slides OK, 0 page errors, 0 overflow warnings
[WARN] qa.py          WARN, 0 fails, 12 warns
[WARN] dossier_check  WARN, 9 dossiers, 0 fails, 1 warns
[PASS] reconciled     BUILD RECONCILIATION present, 27 line(s), 4452 chars
[PASS] caption_check  PASS, 890 chars, hook 106, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-04 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 54 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 4 aggregate assertion(s) detected, 4 declared -> out/2026-12-04/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 45 claims indexed, 0 declared counts checked, 0 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[PASS] tonal_arc      brightest 04, darkest 09, span 54.0 L*, as declared
[PASS] bespoke        bespoke_check: PASS -- 9 slides, median pairwise art similarity 0.093 (fail at 0.60), max pair 0.239, drawn share 68% (94 drawn vs 45 blocky
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] docket_dates   docket dates clean at 2026-12-04: 444 assertions over 6 fixtures and 45 ledger items
[PASS] gas_watch      122 day(s) on record, 108 verified, no gaps, latest 2026-12-04, EIA through 202609 over 132 months, model misses by 6.82%
[PASS] gas_watch_live PASS, checked 2026-12-05T06:11:23Z
[PASS] cron_health    9 scheduled workflows audited at 2026-12-05T06:11:05.666676Z
[PASS] site_fresh     OK: docs/ is exactly a fresh build at --date 2026-12-04 (491 generated files)
[PASS] assemble       9 slides, pdf vector 10.15 MB, 9 thumbs, sources verified
[PASS] score          8.56 / 10 vs threshold 7.7, scorer says passes=True
[PASS] ship_gate      scored 8.56 against a threshold of 7.70; craft floor closed, one craft cycle ran on frames [4, 6, 3, 1, 9] (art 6.5 -> 6.8)
[PASS] artifacts      every named artifact present, JSON parses, 9 slides valid
>> 0 FAIL row(s). Paste this block verbatim into the run record.
```


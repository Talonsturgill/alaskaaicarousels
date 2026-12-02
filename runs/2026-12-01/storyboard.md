# STORYBOARD No.129, 2026-12-01: TWO FACES

## DECK HEADER

- **Thesis.** "No cost to schools" and "$498,946.90 from the General Fund" are two faces of one coin. Both are true. Only the first face was ever printed for schools; the price turns up only in Checkbook Alaska, and no public source says how many students it covers. DEED's own AI framework names Transparency, so the price belongs beside the words no cost.
- **Document title (PDF, under 60 chars).** `Free to schools. $498,946.90 from the General Fund.`
- **Arc.** 01 hook (a contradiction that is not one) -> 02 the checkbook row (pays at once) -> 03 the other face (both true) -> 04 what it buys -> 05 breather, the missing count -> 06 keepable data, Washington's arc -> 07 Alaska used to print the count -> 08 the principle on DEED's own record -> 09 single ask. Temperature: cool and factual 01 to 04, quiet 05, warm argument 06 to 08, calm close 09.
- **Slide count rationale.** Nine. One cover, seven content beats each with its own claim set, one close. The fact-checker killed the per-student figure, so the deck needs a breather to carry the absence honestly rather than a tenth slide padding it.
- **Continuity system.** (1) MOTIF EVOLUTION, the coin itself and a small turn ticker beside the counter: a pewter ellipse whose aspect is |cos theta| of the coin's turn on that frame, filled when the price face shows, outlined when the no cost face shows. (2) CAMERA MOVE, 01 and 09 are one akthree scene orbited from 35 degrees to edge-on. (3) EDGE-TEASE, the coin's rim leaves the right edge of 01 and returns as the cropped reverse at the lower right of 02; the obverse on 03 leaves the left edge.

| slide | coin state | ticker |
|---|---|---|
| 01 | standing, turned 35 deg, no cost face lit | narrow outline ellipse |
| 02 | price face, plan view, struck figure | full filled circle |
| 03 | no cost face, plan view, intaglio | full outline circle |
| 04 | a stack of four struck blanks and a capstone, turned on a lathe | flat stacked lines |
| 05 | gone, only the punched hole in the strip | dashed circle |
| 06 | multiplied into three columns | three short bars |
| 07 | rubbed through paper, one count blank | half hatched circle |
| 08 | not yet struck, the die | dot |
| 09 | edge-on, neither face | flat line |

- **Variety ledger check.** Last four: 11-26 GPU PBR band dater on a clerk's desk (paper and walnut); 11-27 interval rail carved in terrain under an aurora key; 11-28 transmitted-light sea glass sheet; 11-29 CT phantom slice in clinical night light. This deck: NEW hero structure THE TWO-FACED COIN (one struck pewter coin through eight mark-making systems), NEW atmosphere SLATE LEDGE UNDER ONE RAKING KEY (honed slate, low key from upper left), NEW hook THE FREE THING WITH A PRICE, NEW palette PEWTER, SLATE AND BANKER'S GREEN, type Fraunces 9pt..144 opsz with the SOFT axis + Manrope + JetBrains Mono (neither banned pairing). No aurora, no sea glass, no clinical phosphor, no paper desk.
- **Variance dials.** design_variance 4 (one object carried through eight renderers), visual_density 3 (one object, one annotation layer), type_temperature 3 (soft serif, neutral sans).
- **Palette + type system.** Base `#070D16`; elevations `#0E1A26`, `#16263A`; slate `#1A2630` lit to `#33424D`; pewter ramp `#5E6973` `#8D98A3` `#C2CAD1` `#E6EBEF`; banker's green `#3F6A5B` (ledger ink and the 06 hatch only); snow type `#F4F8FF`; secondary type `#AEBBC7`; site fixture `#46545F`; flag gold `#FFC72C` only on the Polaris, the paid figure's dollar sign accent rule, the Alaska column cap on 06 and the Transparency band on 08, drawn after the grade or held with AKPOST.holdInk. Display Fraunces (opsz 144, wght 520, SOFT 100 on no cost lines, SOFT 0 on checkbook lines), body Manrope 500 34 px, instrument voice JetBrains Mono 500 caps tracked 0.08em.
- **One light.** Key from the upper left, azimuth 300 deg (screen), elevation 24 deg, key to fill about 5:1, on every frame and every renderer.

## Claims index

| claim | slides |
|---|---|
| C01 | 01, 02, 05, 06, 07, 08, 09 |
| C02 | 02 |
| C03 | 02 |
| C04 | 02, 07 |
| C05 | 02 |
| C06 | 01, 02, 03 |
| C07 | 02 |
| C08 | NOT USED |
| C09 | 01, 03, 05, 08, 09 |
| C10 | NOT USED |
| C11 | 04 |
| C12 | 04 |
| C13 | 04 |
| C14 | 04 |
| C15 | NOT USED |
| C16 | 04 |
| C17 | 03, 04, 05 |
| C18 | 07 |
| C19 | 07 |
| C20 | 07 |
| C21 | 07 |
| C22 | 06 |
| C23 | 06 |
| C24 | 06 |
| C25 | 06 |
| C26 | 06 |
| C27 | 06 |
| C28 | 06 |
| C29 | 08 |
| C30 | NOT USED |

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | GPU PBR render (akthree) | the coin, pewter PBR lathe body with a relief normal map, key lit from the upper left, contact shadow on lit slate |
| 02 | height-field bas-relief shading | the price face, Lambert plus Blinn over a struck relief height map with cavity occlusion |
| 03 | white-line intaglio engraving | the no cost face, swelled-line lay wrapping the dome and letter relief, lit from the upper left |
| 04 | lathe ring engraving | the stack of four blanks and a capstone, swelled rings by Lambert with lee crosslines |
| 05 | GPU PBR render (akthree) | the punched coining strip, brushed steel PBR with a cast shadow on a lit slate pool seen through the hole |
| 06 | cabinet oblique crosshatch | the Washington FY25 column, hatched lit top face and shaded side faces with a cast to the ground |
| 07 | graphite frottage | the rubbing sheet over three coins, graphite stroke density keyed to relief gradient, paper lit with a lifted corner casting a shadow |
| 08 | mezzotint scrape | the coining die, a steel cylinder rocked dark and scraped light along its lit flank with seven raised bands |
| 09 | GPU PBR render (akthree) | the coin edge-on, reeded rim lit by the key, contact shadow on the lit slate pool |

Masterful depth frame: 01, the pewter coin standing on honed slate, PBR with a relief normal map, a lit ground pool and a measured contact shadow, foreground slate falling off into fog.
Tonal arc: dark and quiet 01 to 03, the brightest frame is the paper frottage on 07, then the darkest frame on 08 where one burnished band carries the light, and a lit close on 09 where the blank coin stands in the pool.

## SLIDE 01 — COVER (the free thing with a price)

### A. NARRATIVE
1. **Beat.** Hook. Plants "which one is true?"; slide 02 answers with the row.
2. **COPY, final.**
   - kicker: `CHECKBOOK ALASKA` (C01)
   - headline line 1: `No cost to schools.` (C09)
   - headline line 2: `$498,946.90 from the General Fund.` (C01, C06)
   - counter `01 / 09`; wordmark `ALASKA.AI`; site fixture `alaskaaihq.com`
3. **Reader takeaway.** A free school program has a half-million-dollar price.

### B. COMPOSITION
4. **Layout map.** Kicker and headline in cols 1 to 8, y 150 to 520, left aligned. The coin is the hero, centre (760, 900), apparent diameter about 760 px, turned 35 degrees so the no cost face catches the key; its right rim is cut by the right edge. Eye path: headline line 2 -> coin face -> cast shadow. Quiet zone: the dark upper right above the coin.
4a. **Lower-third treatment.** The lower third carries the coin's lower half and its contact: a lit pool on honed slate under the coin's foot falling off into the dark room, the coin's cast shadow running down and right across the slate, and the foreground slate edge out of focus at the bottom of the frame, all modelled tone from the render.
5. **Depth plan.** Fogged room `#070D16` -> slate ground with a lit pool -> cast shadow -> coin (PBR, sharp) -> foreground slate edge -> DOM type -> grain tile. Cues: occlusion, cast and contact shadow, fog, scale of the near slate edge. Camera fov 34, coin centre at world (0, 1.0, 0), camera at (2.6, 1.35, 6.2) looking at (0.55, 0.95, 0).
6. **Continuity device state.** Coin turned 35 deg, no cost face lit; ticker a narrow outline ellipse; the rim bleeds off the right edge into 02.

### C. ART DIRECTION
7. **Technique stack.** GPU PBR via `akthree.js` with `three.module.min.js`: coin body a LatheGeometry profile (radius 1.0, thickness 0.16, raised rim lip 0.035), reeded edge as 120 shallow flutes from a displaced CylinderGeometry, faces as CircleGeometry with a normalMap derived by Sobel from an offscreen relief raster (ring legend, central NO COST lettering, beaded border). MeshStandardMaterial pewter `#9AA4AE`, metalness 0.85, roughness 0.38. Slate ground roughness 0.62 `#1A2630`. Key DirectionalLight from upper left, PCFSoft 2048 shadow, AKT.environment intensity 0.45, fog `#070D16`. Composited into the 2D art canvas, then `akpost.js` grade (exposure -0.1, contrast 1.08) and grain tile from `noise.js`. Designed fallback if webglOK is false: a 2D shaded ellipse coin. Fonts via `aktype.js` fit.
8. **Data-in-art mapping.** None quantitative. The relief NO COST on the lit face is C09 drawn; the price is in the DOM.
9. **Palette assignment.** Pewter coin, slate ground, base `#070D16`. Type snow `#F4F8FF` on `#070D16` (about 18:1). Gold only on the Polaris.
10. **Type spec.** Kicker JetBrains Mono 500 24 px tracked 0.10em `#AEBBC7`. Headline Fraunces opsz 144 wght 520, fit box 860 x 360, max 104 px, 4 lines max; line 1 SOFT 100, line 2 SOFT 0.
11. **Iconography/anchor spec.** The coin is the anchor. No leaders on the cover.

### D. VERIFICATION
12. **Reference intent.** A numismatic catalogue plate shot like a product still at night.
13. **Risk flags.** Relief lettering too faint at thumb: deep normal scale 1.4. Gold drifting: none in the render. Coin reading as a plate: rim lip and reeding must read.
14. **Acceptance checklist.**
   - [ ] the coin reads as a struck metal coin at thumb size
   - [ ] the coin casts onto a lit slate pool and the contact reads
   - [ ] the right rim is cut by the right edge
   - [ ] the headline sits clear of the coin
   - [ ] no gold except the Polaris

## SLIDE 02 — THE ROW (where the price lives)

### A. NARRATIVE
1. **Beat.** Payoff. Answers "which is true" with the record; plants "so what were schools told?"
2. **COPY, final.**
   - kicker: `THE CHECKBOOK ROW` (C01)
   - headline: `The state paid it` / `on November 18th.` (C02)
   - body: `The Department of Education and Early Development paid Insight Public Sector Inc $498,946.90 from the General Fund.` (C01, C06)
   - row label `DESCRIPTION`, value `FY27 AI Ready Program- Minecraft Licenses` (C04)
   - row label `DIVISION`, value `Teaching and Learning Support` (C05)
   - row label `CODED AS`, value `Information Technology Consulting` (C07)
   - row label `INVOICED`, value `November 3rd` (C03)
   - counter `02 / 09`; site fixture `alaskaaihq.com`
3. **Reader takeaway.** The price is a real checkbook payment, and the row tells you exactly what it was for.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 9, y 150 to 330; body cols 1 to 8, y 360 to 500; four mono rows cols 1 to 7, y 540 to 820 with green hairline rules between. The price face is cropped into the lower right, centre (790, 1150), radius 460 px, so it fills cols 5 to 12 from y 690 to the bottom edge.
4a. **Lower-third treatment.** The struck price face fills the lower right as modelled relief: the beaded border, the ring legend and the struck $498,946.90 lit from the upper left, with cavity occlusion in the letter counters and a soft cast of the raised rim onto the field; the lower left carries the lit slate the coin lies on.
5. **Depth plan.** Base -> slate with a lit pool -> coin field (relief shaded) -> raised legend and rim -> DOM type -> grain. Cues: lit and shaded relief faces, cavity occlusion, cast from rim, crop off the frame.
6. **Continuity device state.** Price face up; ticker a filled circle; the coin enters from the bottom right as 01's rim left.

### C. ART DIRECTION
7. **Technique stack.** NEW: struck relief shading. An offscreen height raster at 2x (rim lip 1.0, field 0.25, legend and figure raised 0.62, beads 0.8) blurred by a 3-pass box for a die-struck bevel, normals by central difference, Lambert from the deck key plus Blinn specular exponent 48 and cavity occlusion from a larger-radius blur difference. Pewter ramp `#5E6973` to `#E6EBEF`. Grain tile from `noise.js`, grade with `akpost.js`, type fit with `aktype.js`.
8. **Data-in-art mapping.** The struck figure is C01, the same string as the DOM body.
9. **Palette assignment.** Pewter relief, slate `#1A2630`, banker's green `#3F6A5B` row rules, type `#F4F8FF` and `#AEBBC7`.
10. **Type spec.** Headline Fraunces SOFT 0 fit 860 x 190, max 92 px, 2 lines. Body Manrope 500 32 px width 720. Rows JetBrains Mono 24 px label `#8D98A3`, value Manrope 600 28 px `#F4F8FF`.
11. **Iconography/anchor spec.** The price face is the anchor; the rows are the annotation. No leader.

### D. VERIFICATION
12. **Reference intent.** A coin auction plate set beside a ledger line.
13. **Risk flags.** Rows over relief: rows end at x 640 and the face starts at x 330 only below y 690. Long description value: 41 characters at 28 px fits 620 px in Manrope.
14. **Acceptance checklist.**
   - [ ] the struck figure reads as raised metal, not printed ink
   - [ ] every row reads at thumb size
   - [ ] no row sits over the coin
   - [ ] the description string matches the checkbook exactly, hyphen included

## SLIDE 03 — THE OTHER FACE (what schools read)

### A. NARRATIVE
1. **Beat.** Turn. Answers "what were schools told"; plants "so what does it buy?"
2. **COPY, final.**
   - kicker: `WHAT SCHOOLS WERE TOLD` (C09)
   - headline: `The other face` / `says no cost.` (C09)
   - quote 1: `"Available now at NO COST for Alaska Public Schools"` (C09)
   - attribution: `DEED BULLETIN, MAY 20TH, 2025` (C09)
   - quote 2: `"Licenses are provided by DEED."` (C17)
   - close: `Both are true. Free to schools, paid by the state. So what does the money buy?` (C09, C06)
   - counter `03 / 09`; site fixture
3. **Reader takeaway.** Schools heard free; the state pays; both are true.

### B. COMPOSITION
4. **Layout map.** Type in cols 5 to 12 (x 470 to 1000), y 150 to 1000. The no cost face is engraved at the left, centre (180, 760), radius 520, bleeding off the left edge, filling cols 1 to 5 from y 240 to 1280.
4a. **Lower-third treatment.** The engraved face runs down through the lower third on the left as swelled-line intaglio tone, lit upper left and falling into lee crosslines at its lower right, with the raised border beads engraved around it; to the right the slate is a graded field carrying the close line.
5. **Depth plan.** Base `#070D16` -> faint slate gradient -> engraved face -> DOM type -> grain. Cues: modelled engraving tone, raised border catching the key, crop.
6. **Continuity device state.** No cost face up; ticker an outline circle; mirrors 02's crop on the other side.

### C. ART DIRECTION
7. **Technique stack.** `akengrave.js` white-line intaglio surface over a 2x canvas: form = coin dome (height 40 px at centre falling to the rim) plus letter relief from an offscreen NO COST raster sampled bilinearly as a mask only, seedDeg 37, budget main 5 cross 7 dots on, inkLo `#5E6973`, inkHi `#E6EBEF`, light az 300 el 24. Needs `noise.js`, `akcolor.js`, `aksnow.js`. Grade via `akpost.js`, fit via `aktype.js`.
8. **Data-in-art mapping.** The engraved lettering is C09's own NO COST.
9. **Palette assignment.** Pewter inks on `#070D16`; quotes `#F4F8FF`; attribution `#8D98A3`.
10. **Type spec.** Headline Fraunces SOFT 100 fit 540 x 220 max 92. Quotes Fraunces opsz 36 wght 400 40 px. Close Manrope 600 32 px.
11. **Iconography/anchor spec.** The engraved face is the anchor.

### D. VERIFICATION
12. **Reference intent.** A banknote vignette engraver's proof.
13. **Risk flags.** Lay collapsing on one iso line: seedDeg set, form varies in both axes. Type over engraving: type starts at x 470, engraving reserved by boxesFor.
14. **Acceptance checklist.**
   - [ ] the face reads as an engraved coin face, lit upper left
   - [ ] NO COST is legible in the engraving at full size
   - [ ] no type crosses the engraving
   - [ ] the quotes use straight quote marks

## SLIDE 04 — WHAT IT BUYS (four units, a capstone)

### A. NARRATIVE
1. **Beat.** Context. Answers "what does it buy"; plants "for how many?"
2. **COPY, final.**
   - kicker: `WHAT THE LICENSES BUY` (C17)
   - headline: `Four units` / `and a capstone exam.` (C12, C13)
   - body: `AI Ready Skills is a Prodigy Learning program that runs on Minecraft Education, for grades 6 to 8.` (C14, C11, C16)
   - unit labels: `Introduction to AI`, `Exploring Data and AI`, `Coding and AI`, `Practicing Responsible AI` (C12)
   - capstone label: `Capstone credential exam` (C13)
   - counter `04 / 09`; site fixture
3. **Reader takeaway.** It is a four-unit AI course with an exam, for middle school.

### B. COMPOSITION
4. **Layout map.** Headline and body cols 1 to 7, y 150 to 520. The stack stands at axis x 760, from y 560 to y 1240, radius 190 px; five labels sit at x 80 to 500 on the left, each joined by a short leader to its band.
4a. **Lower-third treatment.** The lower third carries the base of the stack and its ground: the bottom blank's lathe rings in full light falling into lee crosslines, a lit slate pool under its foot with a cast shadow drawn to the right, and the two lowest unit labels with leaders landing on their bands.
5. **Depth plan.** Base -> lit pool -> cast shadow -> lathe stack -> leaders -> DOM labels -> grain. Cues: Lambert ring weight, lee crosslines, cast and contact shadow, the gap fillets between blanks.
6. **Continuity device state.** The coin as a stack of four blanks plus a gold-rimmed capstone; ticker stacked lines.

### C. ART DIRECTION
7. **Technique stack.** `akengrave.js` lathe: axis 760, y0 560, y1 1240, r(y) five discs of 116 px height separated by 12 px fillets narrowing to 172 px, the capstone 60 px tall with a domed top; gap 4.4, ell 0.16, wMax 3.0, ramp pewter, lee gate 0.32. A lit pool and cast drawn in canvas, declared in data-contacts. Leaders declared in __akLeaders. `noise.js`, `akcolor.js`, `aksnow.js`, `akpost.js`, `aktype.js`.
8. **Data-in-art mapping.** Four blanks = C12's four units; the capstone = C13.
9. **Palette assignment.** Pewter ramp; leaders `#8D98A3`; capstone rim gold accent after the grade.
10. **Type spec.** Headline Fraunces fit 640 x 220 max 96. Body Manrope 32 px width 620. Labels Manrope 600 28 px `#F4F8FF`.
11. **Iconography/anchor spec.** The stack is the anchor; five leaders are the annotation, each ending on its band's left silhouette.

### D. VERIFICATION
12. **Reference intent.** An engraved catalogue plate of a stack of coins.
13. **Risk flags.** Leaders too long: each under 300 px. Labels colliding: 120 px vertical spacing.
14. **Acceptance checklist.**
   - [ ] five discs read as a stack of turned metal
   - [ ] each leader ends on its own band
   - [ ] the stack casts onto a lit pool and the contact reads

## SLIDE 05 — BREATHER (the missing count)

### A. NARRATIVE
1. **Beat.** Rest. Asks the question every reader now has; plants "has anyone counted?"
2. **COPY, final.**
   - headline: `How many students?` (killed claim stated as absence)
   - body: `No public source says. Not the bulletin, not the program page, not the checkbook row.` (C09, C17, C01)
   - counter `05 / 09`; site fixture
3. **Reader takeaway.** Nobody has published how many students the money covers.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 8, y 160 to 300; body cols 1 to 7, y 330 to 450. A punched steel strip crosses the frame diagonally from (−80, 760) to (1160, 1040), about 330 px wide, with one coin-shaped hole at (600, 900) through which the lit slate shows.
4a. **Lower-third treatment.** BREATHER — the deck rests here on one object and one absence after four dense frames. The strip's lower edge, its cast shadow and the lit slate pool seen through the hole still model the bottom band, and data-breather is set.
5. **Depth plan.** Base -> slate with pool -> strip cast shadow -> strip (PBR) -> hole showing the lit pool -> DOM type -> grain. Cues: cast shadow offset, occlusion at the hole edge, fog.
6. **Continuity device state.** Coin gone, the hole where it was punched; ticker a dashed circle.

### C. ART DIRECTION
7. **Technique stack.** GPU PBR via `akthree.js` with `three.module.min.js`: strip as AKT.extrude of a long rounded rectangle with a circular hole path, depth 0.06, steel material roughness 0.34 with a brushed anisotropic look from a stretched noise roughnessMap; slate ground; same key. `akpost.js` grade, grain from `noise.js`, fit via `aktype.js`.
8. **Data-in-art mapping.** None. The hole is the absent count [design].
9. **Palette assignment.** Steel `#8D98A3` to `#E6EBEF`, slate, base. Type `#F4F8FF`.
10. **Type spec.** Headline Fraunces fit 760 x 150 max 112. Body Manrope 34 px width 640.
11. **Iconography/anchor spec.** The strip and its hole.

### D. VERIFICATION
12. **Reference intent.** A mint floor still life.
13. **Risk flags.** Hole reading as a dot: hole radius 120 px with a lit rim bevel.
14. **Acceptance checklist.**
   - [ ] the strip reads as metal with a punched hole
   - [ ] the lit slate shows through the hole
   - [ ] the strip casts onto the slate

## SLIDE 06 — KEEPABLE (Washington's arc)

### A. NARRATIVE
1. **Beat.** Evidence, the save slide. Plants "did Alaska ever count?"
2. **COPY, final.**
   - kicker: `ANOTHER STATE, A SIMILAR PROGRAM` (C22, C28)
   - headline: `Washington paid,` / `counted, then stopped.` (C25)
   - column labels: `WA FY25`, `WA FY26`, `AK FY27` (C22, C23, C01)
   - values: `$3,004,000` (C22), `$1,500,000 set aside` (C23), `$1,305,483 spent` (C24), `$498,946.90` (C01)
   - counted line: `209 districts, 567 licenses started, 133 educators trained` (C26, C27, C28)
   - ended line: `Funding ended July 1st.` (C25)
   - Alaska line: `Count not published.` (C01)
   - guard: `A comparison, not the same contract.` (C22)
   - scale key: `$2 million` [design]
   - counter `06 / 09`; site fixture
3. **Reader takeaway.** Washington paid more, published the counts, and its funding ended; Alaska paid and published no count.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 10, y 140 to 330. Three cabinet columns on a baseline at y 1120, x centres 250, 540, 830, front faces 170 px wide, depth offset 60 px at 45 deg. Heights at 0.18 px per $1,000: $3,004,000 = 540.7 px, $1,500,000 = 270 px (dashed phantom), $1,305,483 = 235 px solid, $498,946.90 = 89.8 px. Value labels above each column, the counted and ended lines under the WA columns, the scale key at the right edge.
4a. **Lower-third treatment.** The column bases, their cast shadows on a lit slate ground pool and the densely hatched side faces fill the bottom band as modelled tone, with the lit pool brightest under the Alaska column; the label lines run under the columns and the guard line sits at the foot.
5. **Depth plan.** Base -> lit ground pool -> casts -> hatched columns (top lit, front mid, side dark) -> dashed phantom -> DOM labels -> grain. Parallel projection only.
6. **Continuity device state.** The coin multiplied into three columns; ticker three short bars.

### C. ART DIRECTION
7. **Technique stack.** NEW: cabinet crosshatch columns drawn in canvas, each face hatched at its own angle with line spacing keyed to the light (top 7 px single lay, front 4.5 px plus a cross lay, side 3 px triple), banker's green ink for WA, pewter for AK with a gold cap rule after the grade. Body `data-scale` declares the money axis. `noise.js` grain, `akpost.js` grade, `aktype.js` fit.
8. **Data-in-art mapping.** Column heights are C22, C23, C24 and C01 on one linear scale, 0.18 px per $1,000 [design].
9. **Palette assignment.** Banker's green `#3F6A5B` and `#6F9A88` for WA, pewter for AK, gold cap rule, type snow.
10. **Type spec.** Headline Fraunces fit 900 x 190 max 88. Values JetBrains Mono 26 px. Lines Manrope 28 px.
11. **Iconography/anchor spec.** The columns; the scale key is the annotation.

### D. VERIFICATION
12. **Reference intent.** An engraved bond-prospectus chart.
13. **Risk flags.** Labels on columns: values sit above each top. Perspective on quantities: none, cabinet only.
14. **Acceptance checklist.**
   - [ ] heights are proportional on one scale
   - [ ] the FY26 phantom reads as set aside but unspent
   - [ ] the guard line is legible
   - [ ] gold only on the Alaska cap

## SLIDE 07 — ALASKA'S OWN RECORD (the rubbing)

### A. NARRATIVE
1. **Beat.** Precedent at home. Plants "what rule fixes this?"
2. **COPY, final.**
   - kicker: `DEED'S EARLIER MINECRAFT PROGRAMS` (C18)
   - headline: `Alaska used to` / `print the count.` (C18)
   - row 1: `Coding in Minecraft, 2022-23` / `237 school licenses, 543 student licenses, 65 teachers trained` (C18, C19, C20)
   - row 2: `Cyber in Minecraft, November 5th, 2024` / `"no cost"` (C21)
   - row 3: `AI Ready, FY27` / `$498,946.90, count not published` (C04, C01)
   - counter `07 / 09`; site fixture
3. **Reader takeaway.** DEED has published counts before; this time only the price is out.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 9, y 140 to 330. A bone paper sheet lies across the frame, corners at (90, 400), (1010, 380), (1030, 1250), (70, 1270), slightly rotated, one corner lifted at lower right. Three coin rubbings at x 230, 540, 850, y 640, radius 130, each with its row text set below it on the sheet.
4a. **Lower-third treatment.** The paper sheet fills the lower two thirds as a lit, toothy surface with graphite rubbings, the third rubbing's field left smooth where a count would be, and the lifted corner at lower right showing its shaded underside against the dark slate.
5. **Depth plan.** Base -> slate -> paper cast shadow -> paper (lit gradient, tooth) -> graphite rubbings -> DOM text on paper -> grain. Cues: paper lift and cast, tooth catching the key, rubbing density by relief.
6. **Continuity device state.** Coins rubbed through paper; ticker a half hatched circle.

### C. ART DIRECTION
7. **Technique stack.** NEW: graphite frottage. Each coin is an offscreen relief raster (border beads, ring, a central device); thousands of short graphite strokes at a shared rubbing angle of −28 deg deposit only where the relief is raised (alpha = smoothstep of height), with paper tooth from seeded noise modulating every stroke. The third coin's central device is absent so its field stays bare paper. `noise.js`, `akpost.js`, `aktype.js`.
8. **Data-in-art mapping.** Three rubbings = three programs, C18 to C21 and C01.
9. **Palette assignment.** Paper `#D9D2C3` lit to `#ECE7DC`, graphite `#2B3036`, DOM text on paper `#1E2329`, slate base.
10. **Type spec.** Headline Fraunces fit 900 x 190 max 90 on dark. Row titles Manrope 700 26 px; row values Manrope 500 24 px, width 280 each, on paper.
11. **Iconography/anchor spec.** The rubbing sheet; no leaders.

### D. VERIFICATION
12. **Reference intent.** A brass rubbing in an archive reading room.
13. **Risk flags.** Rubbing reading as noise: strokes deposit only on relief; contrast of paper text 12:1.
14. **Acceptance checklist.**
   - [ ] each rubbing reads as a coin rubbed through paper
   - [ ] the third rubbing has a bare field
   - [ ] the lifted corner casts onto the slate
   - [ ] text on paper reads at thumb size

## SLIDE 08 — THE PRINCIPLE (DEED's own rule)

### A. NARRATIVE
1. **Beat.** Synthesis and position. Resolves into the ask.
2. **COPY, final.**
   - kicker: `DEED'S OWN AI FRAMEWORK` (C29)
   - headline: `One of seven principles` / `is Transparency.` (C29)
   - principles: `Human-Centered`, `Fair Access`, `Transparency`, `Oversight`, `Security`, `Ethical Use`, `Cultural Responsiveness` (C29)
   - position: `The price of a no cost program belongs beside the words no cost.` (C09, C01)
   - counter `08 / 09`; site fixture
3. **Reader takeaway.** DEED's own framework already asks for this.

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 9, y 140 to 330. The die stands at axis x 790, y 380 to 1250, radius 150, seven raised bands between y 520 and 1040. The principles column at x 80 to 520, one line per band height, Transparency in snow and the rest in secondary ink. The position line at y 1120 to 1230 cols 1 to 6.
4a. **Lower-third treatment.** The die's lower shank and its striking face fill the bottom band in mezzotint tone, the striking face catching a scraped highlight, standing in a lit slate pool with a cast shadow to the right; the position line sits on the graded slate at left.
5. **Depth plan.** Base -> lit pool -> cast -> die in mezzotint (rocked dark ground, scraped lights following the cylinder's Lambert) -> gold band after the grade -> DOM -> grain.
6. **Continuity device state.** The die that strikes the coin, not yet struck; ticker a dot.

### C. ART DIRECTION
7. **Technique stack.** NEW: mezzotint scrape. A rocker texture of dense seeded burr dots (6 to 9 per 10 px) covers the die silhouette; light is scraped out by erasing burr in proportion to Lambert of the cylinder normal and band profile, with burnished highlights on the bands; Transparency band gets a gold burnish via AKPOST.holdInk after the grade. `noise.js`, `akpost.js`, `aktype.js`.
8. **Data-in-art mapping.** Seven bands = C29's seven principles [design count matches the claim].
9. **Palette assignment.** Steel mezzotint `#0E1A26` to `#C2CAD1`; gold `#FFC72C` on one band.
10. **Type spec.** Headline Fraunces fit 900 x 190 max 88. Principles Manrope 600 28 px. Position Fraunces opsz 36 wght 500 34 px.
11. **Iconography/anchor spec.** The die; each principle sits level with its band.

### D. VERIFICATION
12. **Reference intent.** A mezzotint of a machine part in a 19th-century trade catalogue.
13. **Risk flags.** Burr reading as noise: dot density keyed to tone with a clean silhouette edge.
14. **Acceptance checklist.**
   - [ ] the die reads as a steel cylinder with raised bands
   - [ ] exactly one band is gold, level with Transparency
   - [ ] the die casts onto the lit pool

## SLIDE 09 — CLOSE (the ask)

### A. NARRATIVE
1. **Beat.** Single ask, a debate question.
2. **COPY, final.**
   - headline: `Should a no cost notice` / `print what the state pays?`
   - wordmark `ALASKA.AI` with the Polaris; counter `09 / 09`; site fixture
3. **Reader takeaway.** The ask: should free programs show their price?

### B. COMPOSITION
4. **Layout map.** Headline cols 1 to 10, y 220 to 520. The coin edge-on at centre (560, 980), its rim a lit band about 900 px long, standing on slate. Wordmark and Polaris lower left at y 1180.
4a. **Lower-third treatment.** The coin's edge-on rim and its contact on a lit slate pool fill the lower band, the reeded edge catching the key as a run of small highlights, the cast shadow running right across the slate, and the slate falling off into fog at both sides.
5. **Depth plan.** Same scene as 01, camera orbited to edge-on: fog -> slate pool -> cast -> coin rim -> DOM -> grain.
6. **Continuity device state.** Coin edge-on, neither face; ticker a flat line.

### C. ART DIRECTION
7. **Technique stack.** GPU PBR via `akthree.js` with `three.module.min.js`, the 01 coin rebuilt in this slide's own code with camera from (5.6, 0.75, 0.4) looking at (0, 0.9, 0) fov 30. `akpost.js` grade, `noise.js` grain, `aktype.js` fit.
8. **Data-in-art mapping.** None.
9. **Palette assignment.** Pewter, slate, base; gold only on the Polaris.
10. **Type spec.** Headline Fraunces fit 900 x 300 max 100, 3 lines.
11. **Iconography/anchor spec.** The coin edge-on.

### D. VERIFICATION
12. **Reference intent.** The last plate of the catalogue.
13. **Risk flags.** Edge-on coin reading as a bar: reeding and rim lip must catch light.
14. **Acceptance checklist.**
   - [ ] the coin reads edge-on, standing on slate
   - [ ] single ask, no source note
   - [ ] wordmark and Polaris present

## BUILD RECONCILIATION

Every place the build moved off the dossiers, written before the critics read the renders.

- Slide 01. Headline set in three authored lines (`No cost to schools.` / `$498,946.90` / `from the General Fund.`), max 92 px, because two lines overflowed the 860 px box. Camera from (1.2, 1.75, 6.4) to (-0.72, 1.6, 0), fov 34, so the coin sits lower right, foot near (850, 1222), rim cut by the right edge. Relief legend reads AI READY PROGRAM FOR ALASKA PUBLIC SCHOOLS. Environment intensity 0.95 (QA flagged the metal as unreflective at 0.42). Vignette 0.42 to hold the wordmark's contrast. Contact measured with contact_probe, dL 26.3.
- Slide 02. Rows set label above value (four rows), body moved directly under the headline at y 392, rows at y 486. Coin in plan centred at (810, 1260), radius 450, cropped by the bottom and right edges. Relief shading uses Lambert to the power 2.3 to keep the field darker than the struck figure.
- Slide 03. The letter relief could not be engraved: the lay traced the letter iso lines into loops. The face is engraved as a dome with rim and beads only (seed even), and NO COST plus the legend are struck as solid lettering with a cast and a lit gradient face over the engraving. Face centred (430, 1290), radius 600, rising from the lower left. Engraver light az 225 el 34 (its screen axes put upper left at 225, not 300).
- Slide 04. Kicker is `WHAT THE LICENSES BUY` (`unlock` is a banned phrase). Stack axis x 770, four blanks 116 px tall with 12 px fillets, capstone 604 to 664 under a domed top from 572. Five leaders declared with labels. Contact measured at the foot, dL 28.1.
- Slide 05. The strip is 9 x 2.4 units with the hole off centre, turned 0.42 rad about the vertical, steel at metalness 0.62 so it takes the key. The strip crosses the frame from the left edge to the upper right; the hole sits near (500, 640).
- Slide 06. Kicker is `ANOTHER STATE, A SIMILAR PROGRAM` because no claim names Washington's vendor. Scale is 0.18 px per $1,000 (the dossier's 0.2 put the tallest label into the headline). The measured axis is declared on the right-hand ruler, ticks at zero and each million.
- Slide 07. Rubbings radius 140 at y about 700, rows at y 902. No contact is declared: the lifted corner sits over slate at L* 2.6, where a cast has nothing to subtract from, so the corner shows its shaded underside instead.
- Slide 08. Principles right aligned at x 650 so each leader is about 60 to 100 px, not 400. Rim light added on the lee side so the die's silhouette holds. Contact measured, dL 9.6.
- Slide 09. Rebuilt with its own construction (bespoke_check measured the first build at 99 percent the same code as 01): a turned LatheGeometry blank with a raised rim lip, 240 instanced beads, machined turning rings and no struck relief, lit by one spot whose pool is the light itself. The faces carry nothing, which is the question the slide asks. The wordmark is set in dark ink because it sits on the lit pool. Contact measured, dL 30.6.

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-01. Do not hand-write these lines.
[PASS] render         9/9 slides OK, 0 page errors, 0 overflow warnings
[WARN] qa.py          WARN, 0 fails, 3 warns
[WARN] dossier_check  WARN, 9 dossiers, 0 fails, 3 warns
[PASS] reconciled     BUILD RECONCILIATION present, 10 line(s), 2980 chars
[PASS] caption_check  PASS, 864 chars, hook 129, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-01 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 62 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 8 aggregate assertion(s) detected, 10 declared -> out/2026-12-01/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 30 claims indexed, 0 declared counts checked, 0 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[PASS] tonal_arc      brightest 07, darkest 04, span 33.3 L*, as declared
[PASS] bespoke        bespoke_check: PASS -- 9 slides, median pairwise art similarity 0.145 (fail at 0.60), max pair 0.252, drawn share 81% (83 drawn vs 19 blocky
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] docket_dates   docket dates clean at 2026-12-01: 430 assertions over 6 fixtures and 45 ledger items
[PASS] gas_watch      119 day(s) on record, 105 verified, no gaps, latest 2026-12-01, EIA through 202608 over 132 months, model misses by 6.82%
[WARN] gas_watch_live UNRESOLVED upstream: CINGSA's public dashboard prints the injection Available Capacity cell as '0]' rather than a whole Mcf/d number (read from https://cingsa.com/operations/PublicDashBoard.html at about 2026-12-02T06:05Z). The collector correctly records injection_available_mcfd and injection_in_progress_mcfd as unavailable and exits 5 by design; storage itself (8,041,807 Mcf, source timestamp 2026-12-01 16:00 Alaska) was verified and is on the live page. Inferring the intended value would be a correction the Gas Watch rules forbid. Same upstream cell defect first recorded 2026-11-25.
[WARN] cron_health    UNRESOLVED external blockers: docket-watch.yml:schedule, gaswatch.yml:completion, gaswatch.yml:steps
[PASS] site_fresh     OK: docs/ is exactly a fresh build at --date 2026-12-01 (377 generated files)
[PASS] assemble       9 slides, pdf vector 16.61 MB, 9 thumbs, sources verified
[PASS] score          8.81 / 10 vs threshold 8.0, scorer says passes=True
[PASS] ship_gate      scored 8.81 against a threshold of 8.00; craft floor closed, one craft cycle ran on frames [2, 3, 4, 7, 8] (art 7.5 -> 7.8)
[PASS] artifacts      every named artifact present, JSON parses, 9 slides valid
>> 0 FAIL row(s). Paste this block verbatim into the run record.
```


### Round 1 repairs (pixel critics, all nine frames)
- Slide 01. Soft VSM shadows (setup softShadows 6), stronger reeding normal map, rim material roughness 0.5 so the edge stops reading cyan, face roughness 0.32. Contact re-measured, dL 28.3.
- Slide 02. Coin lowered to centre (820, 1320); bevel blur cut from 5 to 2 bitmap px and cavity occlusion halved, which removes the halos; ramp darkened to match 01's pewter; figure struck on one line as $498,946.90 with its rule; lit slate pool moved under the lower left.
- Slide 03. Face centre dropped to (430, 1420) so the apex rosette sits below the frame; engraver light set to az 45; the wordmark and fixture sit on an AKPOST.reserve in the slate colour.
- Slide 04. Capstone's domed top painted after the grade, lit from the upper left; lee crosslines gated at 0.26; cast deepened.
- Slide 05. Steel at metalness 0.86 with environment 1.0 and VSM shadows; hole path starts on the lee side; strip lowered.
- Slide 06. Pool moved under the Alaska column; streak flecks replaced by isotropic dots; scale key moved to the $2 million tick (the $1 million key collided with the Alaska value); count kept with its noun; guard line raised.
- Slide 07. Paper lit with a stronger gradient; lifted corner enlarged with a shaded underside, a lit slate patch and a soft cast; rubbings and rows lowered 30 px; the FY27 field left as bare paper; strokes shortened.
- Slide 08. Die lifted (foot at 1188); mezzotint dots jittered and varied in size; rim light on the lee raised; highlight arcs taper. Contact re-measured.
- Slide 09. Coin turned nearer edge-on with 150 instanced ribs for reeding; turning rings removed as normals (roughness only); 4096 shadow map; finer floor noise. Contact re-measured, dL 36.3.
- Every slide. The site fixture now sits at bottom left beside the wordmark, off the art.

### Round 2 repairs (flow critic work order)
- Slide 08 (weakest frame). The die is now drawn as a printmaker would: the tone of a smooth Lambert cylinder with each band an elliptical ring (lit top face, shaded underside, an occlusion line on the shank), then a rocked ground at 30 degrees thresholded against that tone so the burr survives only where the plate prints dark. The gold band uses the same ellipse and rocker. Contact re-measured below the foot, dL 17.6.
- Slide 03. Close line now ends on a question, `So what does the money buy?`, to pull into 04. Face moved to (470, 1290) so the lettering fills the band under the close line and clears the wordmark.
- Slide 01. Coin pushed right so a crescent of the rim leaves the frame; rim light tinted pewter.
- Slide 02. Coin shifted so the whole figure sits inside the frame; the wordmark and fixture sit on an AKPOST.reserve in the slate colour.
- Slide 04. Ticker shows four blanks and a gold capstone; lit pool raised for the first half's tonal rise.
- Slide 06. Washington green moved toward #3F6A5B with hairline outlines; the lee half of each front face takes a second lay; labels and count line separated.
- Slide 07. Ticker half is hatched in banker's green.
- Slide 09. Floor darkened to match 01's slate, spot lowered, rim tinted pewter, reeding as uniform round ribs, wordmark back to light ink and 01's size, so 01 and 09 read as one coin turning.

### Round 3, the craft cycle (scorer round 1: capped 6.9 on one hard fail, uncapped 8.76, artwork 7.5)
- Slide 02. The struck figure set at 146 px inside the inner ring, centred, with its rule, so the legend no longer touches the dollar sign (the hard fail). The fixture reserve feathers at 46 px.
- Slide 03. Lay opened about 15 percent, face radius 640 with the apex pushed below the frame, lettering given a lit upper-left edge and a lee edge in the coin's own ink.
- Slide 04. Capstone narrowed to radius 166 as planned; each blank takes its own radius and a rim lip so the seams no longer align; the pool under the foot raised.
- Slide 07. The lifted corner rebuilt as a true fold inside the sheet (flap reflected across the fold, slate showing where the corner was, a soft cast); rubbings deposit only on raised relief; the unreadable legend removed from the first coin.
- Slide 08. The gold band modelled with the same rocker and a gold ramp, lit lip and shaded underside; pool widened toward the foot.

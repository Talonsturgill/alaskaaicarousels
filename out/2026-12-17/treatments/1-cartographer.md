# Treatment 1, cartographer lens: "Drawn to the Dollar"

Carousel No.140, story `ciplink-unfunded-share`. The facts come only from claims C43 to C61 in `/home/user/alaskaaicarousels/out/2026-12-17/claims.json`. Every place label comes from `/home/user/alaskaaicarousels/assets/geo/ak-gazetteer.json`. I checked each one is present: Beluga, Tyonek, Soldotna, Kenai, Nikiski, Sterling, East Foreland, West Foreland, Point Possession, Fire Island, Kalgin Island, Mount Susitna, Susitna River, Cook Inlet, Kenai Peninsula, Anchorage, Point MacKenzie, Turnagain Arm, Knik Arm.

---

## 1. Thesis

AEA is steering CIPLink across one of Alaska's hardest stretches of water with a hole in its chart. $142.3 million of the non-federal share is still unfunded, and the governor's December 15th capital list carries no line for it. Cable makers still answer by December 22nd, and AEA aims to book factory capacity in 2027. The Legislature should put a number on that last stretch of water before the factory slot is booked, not after.

---

## 2. Arc (9 slides)

**Layout grammar for the whole deck.** Every frame is a printed nautical chart sheet. The chart sits in a neatline window in the lower part of the frame. The type sits in the sheet's paper margin above it.

- The window's chart is the frame's largest object, modelled in real detail.
- The margin is the measured quiet text field, so busy art under text is impossible by construction.
- The window's geometry changes each slide to meet design_variance 4.
- Fixtures on every frame, bottom margin y 1272 to 1300: alaskaaihq.com in mono 18px at #8B8577, the NN / 09 counter, and the coordinates footer. All are data-decorative.

**Copy rules applied to every string.** No colons, no dashes, no first person, "can't" never "cannot". Dates are ordinal with no year when the year is 2026. None of the banned words appear.

### 01 / COVER: "the line that doesn't reach shore"

**Copy (12 words)**
- Display: **$142.3 million unfunded.**
- Sub: **The December 15th capital list carries no CIPLink line.**
- Claims: C49, C61. C61 is printed in its softened, attributed form: the December 15th list "carries no line".

**Art**
- Window y 600 to 1240, viewport A: north-up Mercator, centre 60.86N 151.15W, about 13 px per statute mile.
- The magenta cable is drawn from the Beluga shore toward the Kenai shore:
  - solid magenta (federal);
  - a short gold run (state share secured);
  - a graphite phantom dash for the last stretch.
- Rendered brass dividers (akthree) lie open on the chart. One point is pricked at Beluga, the other at the gold-to-phantom junction, as if a navigator measured what is paid and stopped.
- Chart note on the water, in mono 20px: LENGTH DRAWN TO DOLLARS.

**Quiet text field:** x 80 to 1000, y 96 to 560, margin paper #F4EFE3. Luminance variance budget: L* std 1.2 or less, grain tile only, no ink within 24px.

**Largest object:** the dividers plus the Kenai lowland relief. Both sit in the lower window and stay clear of the text field.

**Edge-tease:** the phantom dash leaves the bottom-right edge of the window.

**Open loop:** what line, and why does it go gray in the water?

### 02 / PAYOFF: the chart read in full

**Copy (about 48 words)**
- Headline: **A 35-mile cable, drawn to its $413 million budget.** (C59, C46)
- Body: "Federal money covers half. AEA has secured $64.2 million of the $206.5 million non-federal share. The pencil end, $142.3 million, is still unfunded. Cable makers answer AEA by December 22nd at 2 p.m." (C47, C48, C49, C44)
- Chart note: SEGMENT ORDER IS EDITORIAL. ALIGNMENT DRAWN FOR SCALE, NOT AS SURVEYED.

**Art**
- Viewport B pulls back to about 10 px per mile, from Beluga and Tyonek to Soldotna and Sterling.
- Along-line labels follow the cable the way a channel name follows a channel: $206.5 MILLION FEDERAL, $64.2 MILLION SECURED, $142.3 MILLION TO FIND.
- The margin scale bar appears for the first time: 0 to 35 statute miles, partitioned in the same three inks. It is a fixed chart furniture item, not a state machine.

**Quiet text field:** x 80 to 1000, y 96 to 520, std 1.2 or less.

**Edge-tease:** a feathered flood arrow is cut by the right edge.

**Open loop:** the money is one problem. What is the water?

### 03 / THE WATER

**Copy (about 40 words)**
- Headline: **The tide here runs 3 to 6 knots.** (C52)
- Body: "AEA's figure for the project area, with higher local peaks possible. Every cable maker designs for it. AEA expects to release its marine survey data with the cable supply bid request around April 2027." (C52, C56, softened)

**Art**
- Viewport C zooms to mid-crossing at about 30 px per mile.
- NOAA Chart No.1 current arrows: flood is feathered and points up-inlet, ebb is plain and points down-inlet. Each carries a mono label "3 TO 6 KN".
- A streamline field over the water shows the current.
- The gold-to-phantom junction is in frame.

**Window:** bleeds off the left frame edge. This is the slide's single grid violation, and it is art only.

**Quiet text field:** x 80 to 1000, y 96 to 500.

**Edge-tease:** the soft magenta hatch of the next slide's zone enters at the top-right.

**Open loop:** where can't crews work at all?

### 04 / THE RULE ON THE WATER

**Copy (about 35 words)**
- Headline: **Up-inlet, the Susitna zone shuts down April 15th to November 15th.** (C53)
- Body: "AEA says the cable's own project area has no known exclusion window. The binding constraint on this job isn't on the chart. It's in the budget." (C53)

**Art**
- Viewport D pans north. The Susitna River mouth is in the window, with the Mount Susitna relief from the DEM as the modelled mass and Beluga at the bottom-left of the window.
- The exclusion zone is drawn as a feathered restricted-area hatch with no hard boundary, because the boundary isn't in the claims.
- It is labelled by a leader callout, not as a toponym: SUSITNA EXCLUSION ZONE, NORTH OF THE PROJECT AREA.

**Window:** the right two-thirds of the frame. The text runs in a left margin column, x 80 to 400 and y 96 to 1180, std 1.5 or less. This is the one frame that isn't bottom-weighted.

**Edge-tease:** the corner of a paper slip pokes in from the right edge.

**Open loop:** so the sea allows the work. Does the money?

### 05 / THE NOTICE (chart correction)

**Copy (about 45 words)**
- Headline: **December 15th. The governor's capital list carries two AEA lines.** (C61)
- Slip text, in mono caps: FY2028 CAPITAL LIST / ALASKA ENERGY AUTHORITY / BULK FUEL UPGRADES / ROUND 19 RENEWABLE ENERGY PROJECT GRANTS / CIPLINK, NO LINE
- Body: "Neither is CIPLink. AEA's own list of ways to close the shortfall starts with more state capital money. It also names USDA and DOE loans, more AEA bonds and general obligation bonds." (C61, C50)

**Art**
- A Notice to Mariners correction slip is pasted onto the chart over the phantom stretch, using the akstack paste-up: deckle edge, lifted corner, two-part cast.
- Mariners correct charts with pasted slips, so the new fact arrives physically as a correction.

**Quiet text field:** x 80 to 1000, y 96 to 470.

**Largest object:** the slip and its cast, kept inside the window.

**Edge-tease:** a black course line leaves the right edge of the window.

**Open loop:** with a third of the share missing, what does AEA do?

### 06 / THE TURN: plotting the course anyway

**Copy (about 38 words plus plot labels)**
- Headline: **AEA says it won't wait for full funding.** (C51, softened)
- Body: "It aims to secure submarine cable factory capacity in 2027. Addendum 04, issued December 17th, keeps responses due December 22nd. A later RFP goes only to offerors found technically qualified." (C51, C43, C44, C45)

**Art: a navigator's course plot drawn down-inlet in viewport E, toward Kalgin Island.** The chart symbols themselves carry the honesty:
- **Fixes** (circle with a dot) mark dated documents:
  - DEC 17TH ADDENDUM 04 (C43)
  - DEC 22ND 2 P.M. RESPONSES (C44)
  - JAN 28TH, 2027 CONVERTER FEED PROPOSALS (C57)
- **Dead-reckoning half-circles** mark plans:
  - APRIL 2027 CABLE BIDS, EXPECTED (C56)
  - 2027 FACTORY CAPACITY, AIM (C51)
  - JUNE 2032 IN SERVICE, SCHEDULED (C60)

The course is plotted in ink while the cable beside it stays pencil from the gold junction on.

**Quiet text field:** x 80 to 1000, y 96 to 500.

**Edge-tease:** the course line runs off the right edge into open water.

**Open loop:** what exactly is on the state's tab?

### 07 / BREATHER (declared, `data-breather`)

**Copy (13 words):** **Beluga to the Kenai shore, 35 miles under a 3 to 6 knot tide.** (C59, C52)

**Art**
- Full-bleed, no margin. Viewport F is the widest chart, from Kalgin Island to Knik Arm.
- The Chigmit foothills relief on the left and the Kenai lowlands relief on the bottom-right are the modelled masses.
- The cable is small. The streamlines are faint.

**Quiet text field:** the chart's own open deep-water white in mid-inlet. Rect about x 360 to 1000, y 380 to 640, L* std 2.0 or less. Streamlines are punched out with AKENGRAVE.punchReserves. This follows the chart convention that the title goes where nothing navigational lives.

**Edge-tease:** the corner of the cartouche enters at the bottom-right.

**Open loop:** keep the numbers.

### 08 / KEEPABLE DATA: the chart cartouche ledger

**Headline:** **Keep this. CIPLink's money and plan, per AEA.**

**Cartouche: CIPLINK CAPITAL STACK, ADDENDUM 03.** Tabular lining numerals.

| Row | Figure | Claim |
|---|---|---|
| Total budget | about $413 million | C46 |
| DOE GRIP award | $206.5 million | C47 |
| Non-federal share required | $206.5 million | C47 |
| Secured, state appropriations and AEA bonds | $64.2 million | C48 |
| Still to be found | $142.3 million | C49 |

**Spec strip under the table**
- 100 MW at start, built for 200 MW (C58)
- 48-fiber cable beside the HVDC cables (C54)
- three procurement packages (C55)

**Below:** the margin scale bar at hero size. 35 miles equals $413 million, in three inks.

**Composition:** the cartouche sits on a paper card set into the chart's water. The chart behind it is muted. The window stays in the lower frame.

**Quiet text field:** the card face is a flat #FBF9F3 plate, std 0.8 or less.

**Edge-tease:** a brass divider point enters from the right.

**Open loop:** so who carries the last stretch?

### 09 / CLOSE: single ask, no source note

**Copy (about 22 words)**
- Ask: **State capital money, federal loans, more AEA bonds or a general obligation bond. Which should carry CIPLink's $142.3 million?** (C50, C49)
- Then the ALASKA.AI wordmark and the site fixture.

**Art**
- Viewport A again, as a bookend with the cover. The dividers lie closed, laid along the phantom stretch.
- The compass rose's north point is the gold Polaris.

**Quiet text field:** x 80 to 1000, y 96 to 520.

---

## 3. Visual concept

**Hero structure (NEW): "The Corrected Chart."** A code-drawn NOAA-style nautical chart of upper Cook Inlet:
- true Mercator, the chart's own projection;
- real coastline and relief from a DEM;
- gazetteer toponyms only;
- Chart No.1 symbology: submarine cable in magenta, restricted-area hatch, feathered flood and plain ebb current arrows, fix and dead-reckoning symbols, compass rose, graphic scale bar.

The chart is printed on a sheet whose paper margin holds the type. The cable's 35 miles are partitioned by its budget.

**Atmosphere: chart-table daylight.** A high, soft north-window key from the upper left (az 315, el 50) with paper bounce. It is neither a low rake nor a twilight nor transmitted light, so it diverges from all of the last three.

**Depth, five cues**
1. Plan-oblique relief (#150) on land, with Lambert shading multiplied over the chart buff and fine 100 m brown contours. This is the land convention of a chart.
2. Rendered PBR brass dividers with a shadow catcher (#87, #153) on 01 and 09.
3. A pasted correction slip with a lifted corner and a two-part cast on 05.
4. A card cartouche set into the chart with a contact seam on 08.
5. Overlap of slip, card and dividers over the printed plane, with a thin-lens focus fall-off on the dividers' hinge.

**Line voice (NEW): Chart No.1 voice.** It is the Drafting voice (#67 phantom, #72 leaders, #73 dimension call for the 35 miles, #79 cased toponyms) speaking real hydrographic symbology. It uses butt caps and one terminal per deck, a 45-degree tick.

**Palette family: "four plates on chart buff."** It is light and warm by design, and it is argued, not a fallback: the ground is the story's own material, a chart sheet.

| Role | Hex |
|---|---|
| Margin paper | #F4EFE3 |
| Deep water | #FBF9F3 |
| Mid tint | #DDEDF3 |
| Shoal tint | #C4E0EC |
| Land buff | #EADBB0 |
| Relief lit | #F3E8C6 |
| Relief lee | #B89F6E |
| Contours | #9C7A4E |
| Chart magenta | #A81F7D |
| Ink | #1C2531 |
| Pencil phantom | #8A8D91 |
| Flag gold | #FFC72C, always cased 2px in #1C2531 and drawn after the grade or held with `AKPOST.holdInk` |

Gold has one meaning in the deck: the money actually secured. It also appears as the Polaris at the north of the compass rose on every slide.

**Type pairing**
- **Instrument Serif 400** for display: headlines and the cover figure, tracked -2%.
- **Bricolage Grotesque** (variable) for support:
  - body at opsz 14, wdth 100, wght 400, 34px;
  - land toponyms in caps at opsz 12, wdth 75, wght 600, tracked +8%.
- **Instrument Serif Italic for water names only** (Cook Inlet, Turnagain Arm), following the cartographic rule that hydrography is set in italic. It is never used as a headline accent.
- **JetBrains Mono 400** for the counter, claim tags, chart notes, scale numerals and coordinates.
- Three sizes per slide. The mix sets type_temperature 4: a warm serif with a characterful humanist grotesque.

---

## 4. Continuity system

The brief bans a one-object-in-a-changing-state device, so **nothing on the chart changes state.** The cable is surveyed once and keeps identical geometry and partition on every frame. The world holds still and the camera moves. That is the argument: the line won't change until someone funds it.

**Device 1: camera move over one chart.** Same projection, light and seed throughout. A small gray locator inset in the margin corner shows the viewport's box on the full chart, so the moves read as one navigator's hand.

| Slide | Viewport | Centre | Scale (px per mile) | Note |
|---|---|---|---|---|
| 01 | A | 60.86N 151.15W | about 13 | |
| 02 | B | 60.80N 151.10W | about 10 | |
| 03 | C | mid-crossing | about 30 | |
| 04 | D | 61.20N 150.85W | about 14 | |
| 05 | B | | | with slip |
| 06 | E | 60.60N 151.40W | about 12 | |
| 07 | F | 60.85N 151.00W | about 6 | full bleed |
| 08 | B | | | muted under the card |
| 09 | A | | | bookend |

**Device 2: edge-tease.** One true chart feature is cut by the right edge of every frame and becomes the subject of the next. The per-slide list is in section 2.

**Fixed reference, not a motif:** the 35-mile scale bar in the margin, identical on 02 to 09.

---

## 5. Data-in-art mappings

- **C59, 35 miles.** The drawn cable polyline measures exactly 35 statute miles at the viewport's true Mercator scale at latitude about 60.8, declared in `data-scale`.
- **C46, C47, C48, C49, the partition.** Line length is proportional to dollars out of $413 million. This applies to the cable and to the scale bar alike.

| Share | Dollars | Fraction | Miles | Ink |
|---|---|---|---|---|
| Federal | $206.5 million | 50.0% | 17.50 | solid magenta |
| Secured | $64.2 million | 15.5% | 5.44 | gold |
| Unfunded | $142.3 million | 34.5% | 12.06 | graphite phantom, dash `30 5 6 5 6 5` |

  The mileage figures are never printed. Only the dollar figures are printed.
- **C52, 3 to 6 knots.** Streamline trail length is 12 px per knot at viewport C, with every line's speed bounded to the 3 to 6 range, so trails run 36 to 72 px. The spatial arrangement is seeded and illustrative, and the dossier says so. The arrows are labelled with the range only.
- **C53, the shutdown.** Hatch only north of the crossing, and the project area left unhatched. Both halves of the claim are drawn.
- **C54, 48 fibers.** The fiber line in the cartouche legend's cable symbol carries 48 hair ticks, a micro-detail that rewards the zoom test.
- **C58, 100 MW and 200 MW.** Shown in the spec strip as a legend entry, a single bar half-filled.
- **C43, C44, C57 versus C51, C56, C60.** Fix symbol versus dead-reckoning symbol encode firm versus planned.
- **C61, the two AEA lines.** These are the slip's only line items, plus "CIPLINK, NO LINE".

---

## 6. Why Alaskans will swipe it to the end

- **They know this water.** Kenai, Nikiski, Tyonek and Anchorage readers have crossed it, fished it or watched the tide run past Fire Island. A chart that looks like the one on their own boat stops the scroll in a way another dark render won't.
- **The money is legible in one look.** The cover's gray stretch of cable is a dollar figure you can see, and slide 2 pays it off in one look.
- **The new development is current.** The December 15th capital list is days old and the session opens in January, so staffers and utility people will want the cartouche. Slide 08 is built to be saved.
- **It is easy to argue with.** The close names four real financing paths from AEA's own list, and every Railbelt reader has a view on which one to use.
- **It looks different.** After three dark night decks, a light chart sheet reads as new in the feed.

---

## 7. Feasibility notes

- **Light-deck rule.** brand.yaml limits a light deck to once per 8 runs as a variance-dial-5 move, while the plan "strongly prefers" a light or warm ground. The showrunner should check `ledger/artwork.json` for a light deck in the last 8.
  - Fallback: ECDIS dusk palette, a real chart display mode. Land stays buff, water goes to #12202E and #1A2E42, magenta stays, with the same layout.
- **DEM and coast.** Pull AWS Terrarium z10 tiles for 60.3 to 61.5N, 152.3 to 149.8W and commit them as a .bin, as No.67 did. Shade from `sampleCubic` (#103).
  - The Upper Cook Inlet tidal flats are ambiguous in coarse bathymetry, so draw no green drying areas, print no soundings and print no depth values. Depth tints are unlabelled bands only.
- **geo_check.** Toponyms come only from the gazetteer list above. The Susitna zone, "converter station near Beluga" and the chart notes are callout annotations, not place labels, and need marking as such for geo_check. Ask Phase 6 to confirm the annotation class.
- **Colon ban versus chart convention.** No ratio scale such as "1:80,000". Use a graphic scale bar only. "2 P.M." is the only clock string.
- **Route honesty.** The alignment is a smooth polyline from the Beluga point to the Kenai shore, sized to 35 miles. The persistent chart note "ALIGNMENT DRAWN FOR SCALE, NOT AS SURVEYED" goes on 01, 02, 03, 06 and 09. No landfall town is named.
- **Gold on light paper.** Always cased in ink. Draw it after `AKPOST.grade`, or hold it with `holdInk`. Text is never gold.
- **Dividers.** akthree with a lathe hinge, extruded tapered legs and steel points, on an alpha canvas with a shadow catcher. Design a Canvas 2D gradient-solid fallback.
  - The light paper makes contact pairs easy to measure, the opposite of the dark-desk failure. Still run `contact_probe.py` after every move.
- **Streamlines.** One `stroke()` per line (#126) so the joints don't bead. Punch them out of every toponym box and of the breather's text field.
- **Quiet fields are construction, not care.** The margin layout keeps art out of the type on 8 of 9 frames. The breather's field gets `punchReserves` and a measured std.
- **Word budgets.** 06 and 08 run long once labels are counted. Trim 08's spec strip to two items if a critic flags density, given visual_density 3.

---

## 8. Self-critique: the two weakest things

1. **The dollar partition laid along a geographic line invites a false reading.** A reader may think the Kenai end of the cable is the unfunded part. The note "SEGMENT ORDER IS EDITORIAL" is small type patching a big image.
   - A safer variant keeps the cable one uniform phantom-and-solid rhythm in the same proportions, and puts the partition only on the margin scale bar. That variant loses the cover's "doesn't reach shore" punch.
   - The cover's 12-word budget also can't hold both the capital list and December 22nd. I chose the capital list and moved December 22nd to slide 2.
   - Alternative cover B is 12 words if the showrunner rules that December 22nd must be on the cover: "$142.3 million unfunded, no capital list line, cable makers answer December 22nd." It is more telegraphic, and it drops the softened attribution of C61.
2. **The sheet-and-margin chassis risks a filmstrip of near-twins.** Eight frames of text-on-top and chart-below can read as random crops of one map rather than a guided camera. The locator inset and the varied window geometry (bleed left on 03, a side column on 04, full bleed on 07, a card on 08) are my answer, but the contact sheet may still feel even.
   - The light ground also departs from the constellation's dark register. If the ledger forbids it this run, the ECDIS dusk fallback keeps the concept but gives up the clearest break from the last three decks.

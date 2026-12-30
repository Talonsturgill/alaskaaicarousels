# Treatment 3, editorial-essayist: THE LEADER ROW

Carousel No.148, run 2026-12-29. This is an UPDATE of No.127. It runs 9 slides on dials 2 / 5 / 2 (restrained, dense, cool).

## 1. Thesis

NMFS has now priced the 1.65 percent observer fee to the cent for 2027. The same program's plan to scale AI tools for its EM video still sits behind "Pending availability of staff resources". The part of Alaska's monitoring bill the fleet pays is exact, and the part that would modernize the review has no date anywhere on the record. (C03, C05, C09 to C16, C65, C66)

Position taken: the collecting paperwork is finished and the modernizing paperwork isn't. The deck says so in type, and it never implies the fee pays for AI.

## 2. Arc (9 slides; turn on 04; breather 06; keepable 07; single ask 09)

Each frame pays one new fact and is joined to the next by BUT or THEREFORE. Each frame's last line is the open loop, and the next frame answers it. No frame recaps another.

| # | Beat | On-slide copy (draft, no colons, no dashes) | New fact (claim-ids) | Link out | Open loop (last line) |
|---|---|---|---|---|---|
| 01 | COVER, hook "THE PRICE TAG, SET" | Kicker mono `UPDATE`. Display `1.65 percent.` Subline `NMFS just set the 2027 prices it's charged on.` (12 words total) | Fee rate, and the new prices exist (C03, C01) | THEREFORE | The art asks it: the leader dots run off the right edge with no price showing yet |
| 02 | PAYOFF | `Halibut at $9.05. Sablefish at $2.33.` Body: `Those are the 2027 Alaska-wide standard prices, halibut by headed and gutted weight, sablefish by round weight. They set the ex-vessel value the 1.65 percent fee is figured on, for landings subject to the fee.` Margin note: `Not per pound. The notice weighs halibut headed and gutted.` | C09, C10, C71, C03 | BUT | `They take effect January 1st. The bill doesn't.` (C05) |
| 03 | CONSEQUENCE | `The bill for 2027 lands in 2028.` Body: `NMFS sends invoices to processors and registered buyers by January 15th, 2028. Fees are due February 15th, 2028. The final 2027 plan says partial coverage runs mainly on the fee from the prior year's landings.` | C06, C07, C68 | THEREFORE | `So what does that money buy?` |
| 04 | THE TURN (from the price to the work it buys) | `It buys observers, and video someone has to review.` Body: `The notice says the fee funds observers and electronic monitoring in partial coverage. The plan says EM in the North Pacific usually means video imagery and sensors, with catch and discard data coming after video review.` Margin note: `"Video" is the plan's word. The notice never uses it.` | C04, C69 | BUT | `The plan names one way to speed that review up.` |
| 05 | THE AI LINE | `Fifth on a list of five, AI tools for EM video.` Five leader rows, one per project: Central Gulf rockfish EM pilot / Freezer-longline Coalition EM pilot / RealTime Data and deckhand e-logbook / Pot cod EM catch handling / the fifth set in snow. Under it, the verbatim title in quotes: `"Scaling AI tools to Modernize Data Collections and Analytical Practices of Electronic Monitoring Videos"` | C65, C67 | BUT | `NMFS "intends to support" it. Read the clause in front of the list.` |
| 06 | BREATHER (data-breather) | One quote in display: `"Pending availability of staff resources"` Mono attribution: `THE FINAL 2027 PLAN, IN FRONT OF ALL FIVE` | C66 | THEREFORE | `The prices carry a date. This line carries a condition.` |
| 07 | KEEPABLE DATA, the 2027 price ledger | Lead headline (the new fact): `Cod by pot or hook, 37 cents a pound. By pelagic trawl, 31.` Table, Alaska-wide, `per pound, round weight`, with gear spelled out as hook-and-line, pot or jig / non-pelagic trawl / pelagic trawl. Pollock 0.12 / 0.10 / 0.11. Pacific cod 0.37 / 0.38 / 0.31. A separate block with a guard line: halibut 9.05 headed and gutted weight, sablefish 2.33 round weight, `different weight basis, not one scale`. Footnotes: `Groundfish from CFEC gross revenue files, 2023 to 2025. Halibut and sablefish from the 2026 IFQ Buyer Report.` | C11 to C16, C70, C17, C18 (C09, C10, C71 as reference rows) | BUT | `Search this notice for "AI" and you'll find it once.` |
| 08 | THE ESSAYIST'S STING | `The fee notice does say AI. It means the Aleutian Islands.` Body: `That's the only AI in pages 86974 to 86982, signed by Kelly Denit on December 22nd. The AI project lives in a different document, the final 2027 plan. Neither one says the fee pays for it.` | C72, C02, C08, C65 | THEREFORE | `One line is priced to the cent. The other is pending.` |
| 09 | CLOSE, one ask (debate) | `Should the AI review project get a staffed start date before the 2028 invoices go out?` Then the wordmark `ALASKA.AI`. No source note. | (C06 only as the anchor of the question) | | |

Slide 07 contains no "AI" string at all: the Aleutian Islands subarea rows are left out of the ledger, per C72. Slide 08 owns that joke openly.

## 3. Visual concept

**Hero structure (NEW): THE LEADER ROW.** The deck's one image is a row of leader dots, the Federal Register table habit `AK.................. 9.05` (C09 verbatim) magnified into the protagonist. A label sits on the left, dots run across, and a value or an empty slot sits at the end. Each frame is one dark typeset leaf set like a broadsheet essay page:
- a Fraunces headline in cols 1 to 8;
- a Manrope paragraph;
- a ruled margin column in cols 10 to 12 for non-photo-blue editor's notes;
- the leader row across the lower band at y 1128.

**Atmosphere (NEW): COLD LAMP ON A NIGHT DESK.** One raking key light from the upper left (az 315, el 22) crosses a blue-black paper stock. Paper Tooth (#6, feDiffuseLighting) runs at 4 to 5 percent. A lamp pool of L* 12 to 14 sits lower left and falls off into the desk, so the leaf's foot is on a brightness transition and the "plate on a near-black desk" defect can't happen. Grain pass last.

**Depth.**
- **Cover and close:** akthree renders the leaf as a real object. It is a PlaneGeometry with a 2 percent curl at the far edge, a paper-tooth texture, a soft shadow map onto a desk plane and a two-part shadow (tight contact plus wide ambient). DOF blur on the far edge, fov 50, low camera. Fallback is a CSS 3D stage (#40): rotateX 14deg, rotateZ -3deg, perspective 1100px.
- **Interiors:** the leaf lies flat-on with its left edge visible and Layered Shadow Elevation (#45). Every leader dot is debossed with SVG Phong Emboss (#44, az 225, el 45) so it catches the same lamp. One light for the whole deck.

**Line voice.**
- Round-Cap Dot Rhythm (#69) and pathLength Dash Symmetry (#68) for the leaders.
- A Scotch Rule (#70) masthead under the kicker.
- Rule Terminals (#71): a 4 px dot, deck-wide.
- Leader-Line Discipline (#72) in non-photo blue, linking each margin note to the exact word it corrects. Declared in `__akLeaders`.
- Five-token weights: hair for the margin rules, fine for the margin leaders, std for the table rules, hero for the leader dots only.

**Palette (NEW family): GRAPHITE LEAF, NON-PHOTO BLUE PENCIL, ONE PRICE GOLD.**

| Role | Hex |
|---|---|
| Desk | `#04080F` |
| Leaf stock | `#0C141E` |
| Leaf lit | `#152230` |
| Lamp pool | `#1C2A38` |
| Hairline rule | `#2B3A4A` |
| Body ink | `#C3CDD6` |
| Display snow | `#F4F8FF` |
| Secondary graphite | `#6B7A88` |
| Non-photo blue (margin notes and the caveat only) | `#8FD3E8` |
| Site fixture | `#46545F` |
| Flag gold | `#FFC72C` |

Flag gold has one meaning: a value that has been set, the end of a leader row. It is drawn in DOM/SVG after the grade.

**Type (NEW pairing).**
- **Display:** Fraunces at its cool axis settings: opsz 144, wght 300, SOFT 0, WONK 0, tracking -2 percent, leading 1.0, 84 to 150 px, fitted with `AK.fitText` (maxLines 3). The cover numeral `1.65` is 280 px, lining and tabular.
- **Body:** Manrope 400 at 34 px, leading 1.38. Manrope 600 only for the one figure per paragraph.
- **Ledger, margin notes and fixtures:** JetBrains Mono 500 caps, 20 to 24 px, +8 percent, tabular, for the leader rows, kicker, counter `NN / 09`, `alaskaaihq.com` and the footer `58°18'N · 134°25'W` (Juneau, NMFS Alaska Region, decorative). Margin notes are mono 400 at 24 px in sentence case.
- No italics anywhere, so no faux italic is possible.

**Grid (for the storyboarder).** 12 x 8 module grid, 80 px margins.
- Headline: rows 2 to 4 (y 230 to 670), never row 1. This is the fix for top-loading.
- Body: rows 4 to 6.
- Leader spine: row 7 (y 1128).
- Site and coordinates: row 8 (y 1290).
- Margin column: x 792 to 1000, inside the safe zone.

## 4. Continuity system

Lead device is motif evolution, plus panorama spine and edge-tease. None of the three is camera or palette-arc.

1. **Panorama spine.** One SVG leader line 9 x 1080 = 9720 px wide at y 1128, sliced per slide by viewBox. Dots cross every cut, which is legal for art. Each frame's mono label and value sit at least 80 px inside its own column.
2. **Edge-tease.** On every frame the dots run off the right edge mid-run and resume at the next frame's left edge. This is backed by the verbal open loop in the last line of each frame.
3. **Motif evolution: the row's state.**

| Slide | Leader row state | Gold |
|---|---|---|
| 01 | `FEE .................... 1.65 PERCENT`, debossed into the akthree leaf, dots bleeding off right | value `1.65 PERCENT` |
| 02 | `EFFECTIVE ............ JANUARY 1ST` | value |
| 03 | The row becomes a calendar: 59 dots, one per week from January 1st, 2027 to February 15th, 2028. A hair tick at week 54 (`INVOICES`) | gold terminal at `DUE FEBRUARY 15TH, 2028` |
| 04 | `PAYS FOR ............. OBSERVERS AND EM` | value |
| 05 | Splits into five stacked rows. Four rows have silver dots that end in quiet hair terminals. The fifth runs in snow | gold count `5` at the stack's foot |
| 06 | `SCALING AI TOOLS ...........`: dots thin from solid to hollow to absent, ending in an empty slot | a HOLLOW gold ring, a value slot with nothing in it |
| 07 | The row multiplies into the ledger. Dot-bars of 1 dot per cent | gold on the 0.31 cell (the headline's fact) |
| 08 | `"AI" ................. ALEUTIAN ISLANDS` | value |
| 09 | `ALASKA.AI ............ ★`, the akthree leaf pulled back wide, the spine ending for good | the gold Polaris |

The row's shape changes on every frame: a single line, a calendar, a stack, a fading run, a table, a closed row. It never changes by brightness alone.

## 5. Data-in-art mappings

- **C03 (1.65 percent):** cover numeral. The spine's dot pitch is 16.5 px across the whole deck. This is a quiet signature, stated in the dossier.
- **C05, C06, C07:** slide 03's 59 week-dots. January 1st, 2027 to February 15th, 2028 is 410 days. The invoice tick is at day 379, the gold due tick at day 410.
- **C11 to C16:** slide 07's dot-bars, 1 dot per cent at 12 px pitch on a shared baseline. Pollock 12 / 10 / 11, cod 37 / 38 / 31. Parallel, flat and honest.
- **C09, C10, C71:** halibut and sablefish appear as rows with no bars, because they are on a different weight basis. The guard line is printed so nobody compares 905 dots to 37.
- **C67:** exactly five rows on 05, titles from C67 and C65.
- **C66:** the 06 fade runs from 22 solid dots to 9 hollow dots to an empty slot. The fade is the caveat drawn. It is not a quantity, and the dossier says so.
- **C72:** the 08 row label is the notice's own abbreviation, in quotes.
- **C02, C08:** slide 08 body. **C17, C18, C70:** slide 07 footnotes and unit header.

## 6. Why Alaskans will swipe it to the end

- Slide 02 hands a halibut or sablefish fisherman, a processor or a Council staffer their 2027 number within one swipe, with the correct weight basis. That is a reason to stop.
- Slide 03 is the fact many readers won't know: 2027's fee is billed in January 2028. That makes the bill a planning date rather than a news item.
- Slide 07 is a ledger people will screenshot or save, laid out like the Register they already read but legible at thumb size.
- Slide 08 is the shareable beat. "The only AI in the fee notice is the Aleutian Islands" is true, local, slightly funny, and it sets up the close.
- The essay has a spine a smart reader can argue with. The close question has two real sides (staffing versus process), and comments come from that.

## 7. Feasibility notes

- **Top-loaded composition:** headlines start at row 2, and the lower band always carries the leader spine plus the lamp pool, which is modeled tone and not furniture on bare ground. Slide 06 is declared `data-breather`.
- **Busy art under text:** there is no art under any text block. The stock's tooth is 4 to 5 percent and the dots live only on row 7 and in the margin column. No reserve blur is needed.
- **Ragged display lines:** every headline is hand-broken at sense boundaries and run through `AK.fitText` with maxLines 2 or 3. The 05 and 07 headlines are drafted to break after the comma.
- **Outside the safe zone:** the margin column ends at x 1000. Spine labels sit at least 80 px inside each column. The site fixture sits at y 1290, left.
- **Contact shadow:** the cover and close leaf casts onto the declared lamp pool (`data-contacts`, L* 12 or more within 96 px).
- **Gold drift under the grade:** all gold is DOM/SVG after `AKPOST.grade`. Where gold is debossed into the akthree texture on 01, `AKPOST.holdInk` is the last art op.
- **akthree:** check `AKT.snapshot().ok`, use the designed CSS 3D fallback, and set pixel ratio before size. The interiors use no GL at all, so the render cost and risk sit on two frames.
- **Leader dots:** SVG round caps with pathLength set so both ends land on full dots, plus an emboss filter. Each dot row lives in one inline SVG per slide (one panorama slice), so the PDF embeds once.
- **The Reel moves without inventing anything:**
  - the dots draw left to right on frame 0;
  - the 03 calendar fills week by week to the gold due tick;
  - the 06 run fades to its empty slot;
  - the 07 bars grow to their cents.

  That is four held compositions.

## 8. Self-critique

1. **This is the deck most likely to be scored as a text deck.** Artwork craft is the window's most frequent weakest criterion (mean 7.52). My only image is a dotted line on dark paper, and the real depth lives on two frames. If the critics read the interiors as flat, the "restrained imagery" lens becomes the excuse for a low craft score. A showrunner taming this should spend the craft cycle on 07 (the ledger bars need tactile deboss and true lamp falloff) and on 06 (the fade has to look printed, not faded in software). Making the leaf itself bigger won't fix it.
2. **The thesis's central contrast is partly unfair, and two choices sit close to the line.**
   - A price notice was never going to mention AI. A fisheries professional could fairly call "priced to the cent, staffing pending" a rhetorical pairing of two instruments with different jobs. The copy never says the fee should fund AI, and 08 says plainly that neither document ties them. Still, the close question leans on that juxtaposition, and the selection itself rated the AI fit only 5 of 10.
   - Graphite-and-blue sits nearer No.145's HMI grey than I'd like.
   - Fraunces, even at SOFT 0 and wght 300, is a warmer face than type_temperature 2 strictly asks for.
   
   If the showrunner wants it colder, Manrope 300 can take the display and Fraunces can move to the 06 quote alone.


# Treatment 2: "The Date Stamp" (editorial-essayist lens)
Run 2026-12-31, Carousel No.149, UPDATE of No.125. Lead is FNSB Ordinance 2026-42 and its January 14th hearing. Sitka gets one slide on the first-reading vote. Petersburg and the governor are attributed background.

## 1. Thesis
Ordinance 2026-42 is written in dates, and the December 17th revision pushed every one of them later: the end date, the study window, the sunset. January 14th is the only date on the ordinance's calendar that is set aside for the public, so it is the one that counts.

## 2. Arc (9 slides, one declared breather, one keepable data slide, single-ask close)

**01 / 09 COVER, "the date struck."** This is a new hook archetype: not a named question, not a word written in, not a rate on a new base.
- Mono kicker, 22px: `ORDINANCE 2026-42`
- Display in Bricolage, 176px: `January<br>14th.`
- Sub, 44px: `Fairbanks takes its data center<br>moratorium to a public hearing.` That is 12 words with the date. (C37, C39)
- Art: the stamp lifts off a wet vermilion impression reading `2027 01 14`.
- Open loop: hearing on what, and why now?

**02 / 09 DELIVERS, "On the calendar."** (C35, C40, C41, C37)
- Head, 88px: `The hearing<br>is on the calendar.`
- Body, 36px: "The Assembly introduced Ordinance 2026-42 in revised form December 17th. On December 31st the borough posted the packet. The Committee of the Whole takes it up January 7th, item 4c, six attachments. Residents can testify January 14th." (40 words)
- A four-row dateline in mono: DEC 17TH, DEC 31ST, JAN 7TH, JAN 14TH. Only JAN 14TH is set in vermilion.
- Open loop: what does the revised text actually cover?

**03 / 09 "What counts as large scale."** (C42, C43, C47)
- Head: `What counts<br>as large scale.`
- Two verbatim lines in Instrument Serif, 52px: "five megawatts (5 MW) or greater" and "more than 40,000 square feet of gross floor area".
- Body: "Under current zoning they are allowed only in the GU-1 and GU-5 General Use Districts."
- The slide is framed as the text now introduced, not as the news.
- Open loop, set as a mono foot line: `THE REVISION ALSO MOVED THE CLOCK`

**04 / 09 "The clock got longer," the legislative redline.** (C45, C44, C46)
- Head: `The clock<br>got longer.`
- The body is set in amendment convention. "In effect through ~~December 31st, 2027~~ June 30th, 2028." Then "Study due within ~~six~~ ten months, on energy usage, air quality, water usage and water quality, and noise."
- Strike is 3.5px vermilion at x-height. Inserted words carry a 2px pewter underline.
- Open loop: why does the borough say it needs the time?

**05 / 09 BREATHER (declared, `data-breather`), the first WHEREAS.** (C50)
- Lead-in, 36px: `The borough's comprehensive plan`
- Verbatim in Instrument Serif, 64px, hand-broken into 5 lines: "was last updated in 2005, prior to growing demand from artificial intelligence creating a need for physical infrastructure,"
- Mono attribution: `FNSB ORDINANCE 2026-42, FIRST WHEREAS CLAUSE`
- This is the deck's AI sentence, in the government's own words. About 25 words.
- Open loop: who has written in so far?

**06 / 09 "23 of 24."** (C48, C49)
- Display figure, 150px: `23 of 24.`
- Body: "Staff counted 24 written public comments. 23 supported the moratorium or opposed data centers. One opposed the moratorium. The Planning Commission voted 11 to 0 to recommend it."
- The typos in the staff slide ("is support", "apposition") are paraphrased, never quoted, so they can't read as the deck's own errors.
- Open loop: Fairbanks is not the only town on this calendar.

**07 / 09 Sitka, one reading in.** (C23, C26, C27, C28, C30, C33) KCAW is named on every outcome line. The slide never says final and never gives a tally.
- Head: `Sitka,<br>one reading in.`
- Body: "Sitka's Assembly took up ORD 26-32 on first reading December 29th. KCAW reports it passed unanimously, for one year with an optional six month extension. Final approval is still owed. A blanket ban 'needs to be supported by data,' the municipal attorney said, per KCAW." (48 words)
- The attorney's line echoes Fairbanks' ten-month study. That echo is the essay's hinge.
- Open loop: where does each clock stop?

**08 / 09 KEEPABLE DATA, "Where three clocks stop."** (C44, C45, C87, C88, C28, C30, C37, C92)
- Flat 2D calendar ruler from January 2027 to July 2028. The scale is 18 months at 48px per month, 864px wide, with month ticks and year labels in mono.
- Petersburg: solid bar ending at a terminal tick, "September 30th, 2027". Tag: "adopted 5 to 2, per KFSK".
- Sitka: a dashed phantom bar, 12 months to scale plus 6 months in a lighter dash. Tag: "if adopted, per KCAW. Length to scale, start not yet set."
- Fairbanks: a vermilion ring at January 14th, then a dashed bar up to adoption and a solid end tick at "June 30th, 2028". A ghost tick marks the original December 31st, 2027.
- Foot line: "Governor Kreiss-Tomkins has called for a moratorium until the state sets regulations, with no specifics yet, per Alaska Public Media."
- Open loop: one date on this chart is for the public.

**09 / 09 CLOSE, single ask (save).**
- Display: `One date in<br>this ordinance<br>is for the public.`
- The stamp strikes `2027 01 14` at full ink.
- Ask in mono, 28px: `SAVE THIS FOR JANUARY 14TH`
- Wordmark, Polaris, site watermark. Nothing else.

## 3. Visual concept
The hero is one restrained object: **THE CLERK'S BAND STAMP** (NEW hero structure). It is a self-inking-style rotary date stamp with a birch handle (#CDB892, boreal Fairbanks wood), a brushed steel frame (#8A96A0) and charcoal rubber bands (#2A2B2E). It is built in **akthree GPU PBR (#87)** with lathe handle, extruded frame, band cylinders carrying CanvasTexture numerals, and PCFSoft shadows. The die reads mirrored, which is a true detail. The impression reads correctly, in ISO digits, because a date stamp is a citation stamp, the house exception for ISO.

- **Atmosphere** (NEW): ICE-FOG WINDOW SOFTBOX. A large diffuse cool key from upper left at elevation 55 to 60. Deliberately not raking, because raking light is forbidden this run. Fill is a ground bounce only, key to fill 4:1. Fairbanks winter noon through frosted glass.
- **Depth**: PBR soft shadows. A lit pool, then the cast, then the seam under the stamp foot (94a, 95a, declared in `data-contacts`). DOF only on the macro slide. Paper Tooth (#6) on the ground stock. The ground IS the page. No sheet object, so there is no overlap with THE SHEET OVER THE LAND.
- **Line voice**: Instrument/Editorial (#68, #70 Scotch rule under the kicker, #84 corner readouts) plus NEW: **Redline Strike**. This is the amendment convention as a type device: a 3.5px accent strike through deleted words, with inserted words underlined at 2px. One arrowhead style and no leaders except on slide 08.
- **Palette** (NEW family): ICE-FOG PEWTER AND DOCKET VERMILION ON BOROUGH NIGHT.

| Role | Hex |
|---|---|
| Ground | #0A1420 |
| Elevations | #0F1C2B, #16263A |
| Lit pool under the stamp | #1E3246 (L* about 20, never a near-black desk) |
| Body text (pewter) | #C7D1D6 |
| Display (snow) | #F4F8FF |
| Accent of meaning, ink art | #E4502F |
| Accent of meaning, text-size ink | #F25C3C (about 5.3:1 on the ground) |

  Gold #FFC72C is a fixture only: the Polaris glyph in the header and the close mark. It is never the meaning, so this run leaves gold-on-dark alone.
- **Type** (temperature 5, chosen for legibility at thumb size first):
  - **Bricolage Grotesque** for display and body. Display wght 760, opsz 96, wdth 86, tracking -2%. Body wght 420, opsz 24, 36px, leading 1.35, +1% tracking on dark.
  - **Instrument Serif** regular, upright, only for the ordinance's verbatim words, at 52 to 64px and never under 48px.
  - **JetBrains Mono** for fixtures, counter, datelines and chart labels, with a 22px floor.
  - Every display line is hand-broken with an authored `<br>` at a sense boundary, run through `AK.fitText` with maxLines equal to the authored count. No block runs past 5 lines. Each string's px size is stated in the dossier and checked at 360px width.

## 4. Continuity system
Two devices: **motif evolution** (the stamp's date bands) and **camera move** (one object, an evolving lens). Neither was used in the last 2 decks. The motif is a mechanical object, not a line or isoline. There is no palette arc and no edge-tease.

| Slide | Stamp bands | Camera and state |
|---|---|---|
| 01 | 2027 01 14 | Low 3/4 view, fov 50, stamp lifting off a wet full impression. Lower right, about 30% of the frame. |
| 02 | 2026 12 31 | Side profile, small, lower right, fresh impression. |
| 03 | 2026 12 17 | Overhead view, die face up and mirrored: "the text as introduced". |
| 04 | Mid-roll | Macro on the bands, DOF. Year wheel caught between 2027 and 2028, month wheel rolling 12 to 06. |
| 05 | None | Breather. Stamp at rest on its side, far and low, filling the composed bottom third. |
| 06 | None | High overview. 24 impressions in a 6 x 4 grid, 23 vermilion and 1 pewter. Stamp small at the grid's edge. |
| 07 | 2026 12 29 | 3/4 view. Impression at about 50% ink, broken and dry-brushed: one reading taken, final still owed. |
| 08 | None | Stamp held out so the data reads flat and honest. Three small flat ink dots mark the end ticks. |
| 09 | 2027 01 14 | Return to the cover angle, closer, at the moment of the strike. |

## 5. Data-in-art mappings

| Art parameter | Drives it | Claims |
|---|---|---|
| Band dates | The date of each slide's beat | C35, C40, C37, C23, C44, C45 |
| Slide 04 wheel roll | The month wheel is caught 6 detents through its turn. That is December 31st, 2027 moving to June 30th, 2028, a six-month extension. The year wheel is mid-turn. | C44, C45 |
| Slide 04 struck "six" vs "ten" | The redline strike; no invented geometry | C46 |
| Slide 06 impression count | 24 impressions, 23 in one ink and 1 in the other | C48 |
| Slide 07 ink coverage | 50%, first reading taken, final owed | C23, C30 |
| Slide 08 bar lengths | 48px per month. Petersburg ends September 30th, 2027. Sitka is 12 months plus 6 dashed. Fairbanks ends June 30th, 2028, with a ghost tick at December 31st, 2027. | C88, C28, C44, C45 |
| Slide 08 hearing ring | January 14th | C37 |
| Slide 03 | Carries no invented mapping. The two verbatim thresholds are the art. | C42, C43 |

## 6. Why Alaskans will swipe to the end
- The cover is a date a Fairbanks reader can act on, stated in 12 words.
- Slide 2 pays off in full: packet posted, item 4c, two meetings.
- The redline slide gives policy readers what they actually want, which is what changed in the text, in the form lawyers and staffers already read it.
- "23 of 24" is a number people will repeat in comments.
- The WHEREAS quote is the government itself saying AI forced this. That is the brand's story in the borough's own words.
- The three-clock calendar is a reference card staffers in Sitka, Petersburg and Juneau will save, because nobody else has drawn the three towns' end dates on one ruler.
- The close ties the save ask to a real calendar date.

## 7. Feasibility notes
- **Stamp numerals on curved bands.** Only the face-up row matters. Render the band texture at 2x and mirror it on the die. Verify `AKT.snapshot(R).ok`. The designed fallback for `webglOK()===false` is a 2D Gradient Solids (#43) and Cabinet Extrusion (#39) stamp with the same silhouette.
- **Impressions** are 2D canvas, drawn AFTER `AKPOST.grade`, so vermilion never drifts. Texture comes from a seeded dry-brush noise mask. Grain uses `AK.grainOn` as a DOM layer, never a canvas fill.
- **Object on a dark ground** (a known defect). Light the pool first, then cast at foot+2 with the pool centre at foot+14, then the seam. Declare `data-contacts` side by side and measure with `contact_probe.py`.
- **Type against art.** All type sits in DOM in columns 1 to 8. The stamp lives in columns 8 to 12, rows 5 to 8, routed around the text at plan time. `AKPOST.reserve` is only a backstop. There is no busy field anywhere under text, because the ground is quiet tooth.
- **Ragged display lines and tiny text** (the run's target weakness). Every break is authored. The mono floor is 22px and the body floor is 36px. The mid-dot and the strike are both checked by the thumb critic at 432px.
- **Slide 08** stays parallel 2D, with no perspective on quantities.
- **Nine renders** at about 3 to 9s each are well inside budget. Cache by seed.
- **Coordinates footer** reads Fairbanks, or Sitka on slide 07, taken from `assets/geo/ak-gazetteer.json`.

## 8. Self-critique
1. **One object across nine frames risks reading as a product shoot, not a story.** If the camera angles don't differ enough, the contact sheet turns into nine stamps on nine dark desks, and that is the exact "plate on a near-black desk" default the doctrine names. The showrunner should hold the pitch to the camera table above and cut the stamp entirely from any slide where it only decorates.
2. **Slide 08's Sitka bar is honest but awkward.** Its start isn't set, so a dashed bar left-aligned to January 2027 can still be read as "starts in January" despite the tag. A cleaner option is to pull Sitka off the ruler into a length-only dimension call (#73) beside it, at the cost of some unity in the chart.

   Also, slides 03 and 04 lean on text No.125 already covered in amendment form. I could not read No.125's shipped deck to confirm it didn't already use a redline device. The ISO years on the stamp also need a scorer who accepts the citation-stamp exception.

Source files read: /home/user/alaskaaicarousels/out/2026-12-31/selection.md, /home/user/alaskaaicarousels/out/2026-12-31/claims.json, /home/user/alaskaaicarousels/out/2026-12-31/plan.md, /home/user/alaskaaicarousels/knowledge/TECHNIQUE_LIBRARY.md, /home/user/alaskaaicarousels/knowledge/DESIGN_DOCTRINE.md, /home/user/alaskaaicarousels/knowledge/CAROUSEL_CRAFT.md, /home/user/alaskaaicarousels/config/brand.yaml.
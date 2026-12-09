# STORYBOARD No.136, 2026-12-08: THE DOME TO THE DESK

## DECK HEADER

- **Thesis.** Every pollock trawl trip off Alaska is on camera, but footage only becomes catch and discard data after a person watches it. PSMFC's report to the North Pacific Council (meeting in Anchorage December 4th to 9th) says its review team has reviewed 74 percent of 738 pollock drives from 2025 and 70 percent of 574 from 2026 so far, against a goal of 100 percent by March of the following year. Fixed gear is caught up. NMFS's final 2027 plan lists AI tools for EM video as one of five projects it intends to support, pending staff. UPDATE of No.127: the review backlog itself, never counted in our earlier decks.
- **Document title (PDF, under 60 chars).** `74% of 738 pollock camera drives reviewed`
- **Arc.** 01 hook (738 drives, 74 percent) -> 02 payoff (the goal is March, 2026 at 70 percent) -> 03 context (105 boats, every trip filmed) -> 04 keepable (the four review lines against March) -> 05 breather (Anchorage, the Council week) -> 06 the AI line, pending staff -> 07 single ask (check the number in March). Temperature: pewter noon 01 to 03, cool north window 04, a pale map 05, lamp-lit page 06, Bering dusk 07.
- **Slide count rationale.** Seven. One report, one plan line, one meeting. Cover, payoff, context, one keepable chart, a declared breather, the AI turn, a single-ask close.
- **Continuity system.**
  1. MOTIF EVOLUTION, the gold playhead. A scrub bar under the subject, its gold fill at the reviewed share. State per slide in the table.
  2. ONE TAKE, CAMERA PULLS BACK. Macro on the EM camera dome (01), the gantry and stern (02), the whole trawler at sea (03), through the lens onto the review screen (04), a crane over the map to Anchorage (05), onto the plan page (06), back out to sea at dusk (07).
  3. THE CABLE EDGE-TEASE. The dome's data cable leaves each GPU frame at the right edge at about y 980.

  | slide | playhead | subject | light |
  |---|---|---|---|
  | 01 | 74 percent, gold | EM dome macro | pewter noon |
  | 02 | 74 and 70, two bars | gantry and stern, dome mid | pewter noon |
  | 03 | running, small | whole trawler, wake | pewter noon, lower sun |
  | 04 | four bars, the chart itself | review screen | cool north window |
  | 05 | becomes the route line | map of the Bering to Anchorage | flat pale chart light |
  | 06 | a gold underline under project 5 | the plan page | one desk lamp |
  | 07 | parked at 74, March tick lit | trawler small at dusk | Bering dusk |

- **Variety ledger check.** Last four: 12-04 ONE INLET ONE DECEMBER DAY, 12-05 SPLIT-FLAP STATUS BOARD, 12-06 ICE-FOG SET PIECE, 12-07 SHOP-BENCH STILL LIFE. This deck is NEW: THE DOME TO THE DESK, one continuous pull back from an EM camera dome to the review desk and back to sea, outdoors on open water. Atmosphere NEW: BERING OVERCAST NOON TO DUSK (flat pewter key, no sodium, no tungsten until one desk lamp on 06). Hook NEW: THE WATCHED SHARE (a percent of recorded footage a person has seen). Palette NEW: BERING PEWTER. Type pairing Archivo (wdth 112) + Space Grotesk + JetBrains Mono, not either of the last two pairings. Earlier EM decks used THE FIELD KIT (No.115) and a transmitted-light sheet (No.127); this one is a moving camera at sea.
- **Variance dials.** design_variance 4, visual_density 3, type_temperature 2.
- **Palette + type system.** Sea base `#0A1418`, sea slate `#2E3D3F`, overcast `#8C969E`, spray white `#DCE6EA`, hull red `#7A2E26` (the trawler only), steel `#9AA6AE`, reviewed fill ice `#CFE3EA`, unreviewed `#3A4A50`, type snow `#F4F8FF`, gold `#FFC72C` (the playhead and the Polaris only). Archivo 700 wdth 112 display, tracking -0.015em. Space Grotesk 400/500 body 32 to 36 px. JetBrains Mono 500 for kicker, counter, site fixture.

## Claims index

| claim | slides |
|---|---|
| C01 | 01, 04, 05 |
| C10 | 01, 02, 04, 07 |
| C11 | 01, 02, 04 |
| C05 | 02, 04, 07 |
| C12, C13 | 02, 04 |
| C06 to C09 | 04 |
| C28, C29, C30, C36 | 03 |
| C34, C35, C22 | 05 |
| C19, C20, C21, C40 | 06 |

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | GPU PBR render (akthree) | the EM camera dome, a glass hemisphere with an env reflection over a dark lens and a cast aluminium housing on a steel gantry pipe, spray beads on the glass, the mount block seated under the pipe |
| 02 | GPU PBR render (akthree), three quarter | the stern gantry, a red A-frame with the dome on its crossbar, a lathe net reel below it, the steel deck lit by overcast |
| 03 | GPU PBR render (akthree), long lens | the trawler, an extruded red hull with a white wheelhouse, a wake painted in Canvas 2D on a slate sea |
| 04 | Canvas 2D modelled bezel and glass with akrelief bevel | the review monitor, a matte bezel with a lit top lip, a dark screen carrying four timeline bars as the chart |
| 05 | d3 + akgeo cartography, hachured coast | Alaska from the Bering Sea to Cook Inlet, coast hachure, a dotted gold route to Anchorage |
| 06 | Canvas 2D paper with tooth and curl shadow | one printed plan page under a desk lamp, a cast curl on the desk, five project lines with the fifth underlined gold |
| 07 | painted gouache (Canvas 2D ramps and glazes) | the trawler small on a dusk sea, painted hull and wheelhouse with lit deck lights, its long reflection broken by swell, the gold playhead parked |

Masterful depth frame: 01, the dome tack sharp in the foreground, the gantry pipe running away into fog, the sea falling out of focus. Build it first.
Tonal arc: pewter mid 01 to 03, a dark cool screen 04 (the darkest), pale map 05 (the lightest), warm lamp 06, a low dusk close 07.

## SLIDE 01 — COVER (the watched share)

### A. NARRATIVE
1. **Beat.** Hook. Plants "who watches?"
2. **COPY, final.**
   - kicker: `UPDATE. PSMFC REPORT TO THE NORTH PACIFIC COUNCIL` (C01)
   - headline: `738 pollock camera drives from 2025. 74% reviewed.` (C11, C10)
   - playhead label: `74% REVIEWED` (C10)
3. **Reader takeaway.** A quarter of last year's pollock camera footage has not been watched yet.

### B. COMPOSITION
4. **Layout map.** Kicker y 140. Headline cols 1 to 10, y 180 to 520 on the fogged sky. Dome hero rows 6 to 10, centred at (600, 900). Playhead bar x 80 to 1000, y 1170.
4a. **Lower-third treatment.** The steel gantry pipe the dome is bolted to, running diagonally out of frame lower left, wet and lit along its top; the sea below it falls into soft focus, with lit swell bands and drifting spray painted across the bottom third.
5. **Depth plan.** Fogged sky and sea (far) -> gantry pipe (mid) -> dome housing and glass (focal) -> spray beads -> DOM type -> grain. Cues: fog, occlusion, the pipe's shade on the mount block, env reflection, scale.
6. **Continuity device state.** Playhead 74 percent. Cable exits right at y 980.

### C. ART DIRECTION
7. **Technique stack.** akthree, akdome.js builders (`EMDOME.dome`, `EMDOME.pipe`, `EMDOME.beads`, `EMDOME.cable`), AKT.environment, softShadows 9, fog `#8C969E`, AKPOST.grade (the gold playhead is DOM, so it is never graded). noise.js for the spray bead scatter.
8. **Data-in-art mapping.** Playhead fill 0.74 = C10.
9. **Palette assignment.** Sky overcast, steel, ice glass, gold only in the playhead and Polaris.
10. **Type spec.** Headline Archivo 700 wdth 112, AK.fitText box 920 x 340, 80 to 120 px, maxLines 3, snow on a reserved sky. Kicker JetBrains Mono 500 22 px.
11. **Iconography/anchor spec.** The dome is the anchor.

### D. VERIFICATION
12. **Reference intent.** A product macro shot on a wet deck.
13. **Risk flags.** Type over bright fog: a reserve darkens the top band.
14. **Acceptance checklist.**
   - [ ] the dome reads as glass over a lens at thumb size
   - [ ] the headline sits on a quiet reserve
   - [ ] the playhead is gold at 74 percent

## SLIDE 02 — PAYOFF (the goal is March)

### A. NARRATIVE
1. **Beat.** Payoff. Answers "what is the bar?" Plants "who is filmed?"
2. **COPY, final.**
   - kicker: `THE GOAL` (C05)
   - headline: `100% by March of the following year.` (C05)
   - body: `PSMFC's video review team reported 74% of 738 pollock drives from 2025 reviewed, and 70% of 574 from 2026 so far.` (C10, C11, C12, C13)
   - bar labels: `2025  74%` and `2026  70%` (C10, C12)
3. **Reader takeaway.** Both pollock years are short of the March goal.

### B. COMPOSITION
4. **Layout map.** Kicker y 140, headline y 180 to 420, body y 440 to 560, the gantry and stern rows 6 to 10, two playhead bars y 1150 and 1200.
4a. **Lower-third treatment.** The steel stern deck under the A-frame, a wet diamond plate with an overcast sheen that brightens toward the stern ramp, two coils of hawser on it in the foreground and the ramp's edge falling dark into the sea below.
5. **Depth plan.** Fogged sea -> red A-frame and dome (focal) -> net reel -> deck plate -> type -> grain.
6. **Continuity device state.** Two bars, 74 and 70. Cable exits right.

### C. ART DIRECTION
7. **Technique stack.** akthree with akdome.js (`EMDOME.aframe`, `EMDOME.dome`, `EMDOME.reel`), softShadows 9, AKPOST.grade.
8. **Data-in-art mapping.** Bar fills 0.74 = C10, 0.70 = C12.
9. **Palette assignment.** Hull red on the A-frame only, steel deck, gold playheads.
10. **Type spec.** Headline Archivo 700 wdth 112, 70 to 104 px. Body Space Grotesk 400 34 px.
11. **Iconography/anchor spec.** The A-frame with the dome.

### D. VERIFICATION
12. **Reference intent.** A working deck at noon.
13. **Risk flags.** Body over the A-frame: the frame sits below y 600.
14. **Acceptance checklist.**
   - [ ] two bars read 74 and 70 and match the body
   - [ ] the dome is visible on the crossbar

## SLIDE 03 — CONTEXT (every trip on camera)

### A. NARRATIVE
1. **Beat.** Context. Answers "who is filmed?" Plants "how far along is each fleet?"
2. **COPY, final.**
   - kicker: `TRAWL ELECTRONIC MONITORING` (C36)
   - headline: `105 trawl EM boats. 100% at-sea camera coverage.` (C30, C28, C29)
   - body: `In 2027 the Bering Sea and Gulf trawl EM fleets have 100% at-sea coverage. Catch and discard data come after video review.` (C28, C29, C36)
3. **Reader takeaway.** Every trawl EM trip is filmed, so every trip waits on review.

### B. COMPOSITION
4. **Layout map.** Text top 40 percent. The trawler rows 7 to 10, bow left, centred at (560, 960). Wake runs to the lower right.
4a. **Lower-third treatment.** The slate sea with the trawler's wake, foam modelled in Canvas 2D strokes with lit crests and shadowed troughs, widening as it runs toward the lower right corner, with near swell lit along its tops and darker in its troughs at the bottom edge.
5. **Depth plan.** Fogged horizon -> trawler (focal) -> wake -> near swell -> type -> grain.
6. **Continuity device state.** Playhead small, running. Cable implied by the gantry at the stern.

### C. ART DIRECTION
7. **Technique stack.** akthree with akdome.js (`EMDOME.trawler`), AKT.environment, Canvas 2D sea and wake under the GL layer, noise.js, AKPOST.grade.
8. **Data-in-art mapping.** none, because the counts are in type.
9. **Palette assignment.** Hull red, wheelhouse white, sea slate, gold only on the playhead.
10. **Type spec.** Headline Archivo 700, 76 to 110 px. Body Space Grotesk 34 px.
11. **Iconography/anchor spec.** The trawler.

### D. VERIFICATION
12. **Reference intent.** A long lens photograph of a working trawler.
13. **Risk flags.** Hull reads as a toy: weathering streaks and a waterline band.
14. **Acceptance checklist.**
   - [ ] the trawler reads as a stern trawler with a gantry
   - [ ] the wake carries modelled foam

## SLIDE 04 — KEEPABLE (the four review lines)

### A. NARRATIVE
1. **Beat.** The keepable chart. Plants "and the AI?"
2. **COPY, final.**
   - kicker: `PSMFC REVIEW STATUS, AS REPORTED` (C01)
   - headline: `Fixed gear is caught up. Pollock is not.` (C06, C10)
   - row: `Fixed gear 2025` `100% of 123 drives` (C06, C07)
   - row: `Fixed gear 2026` `96% of 167 so far` (C08, C09)
   - row: `Pollock 2025` `74% of 738 drives` (C10, C11)
   - row: `Pollock 2026` `70% of 574 so far` (C12, C13)
   - goal line: `GOAL 100% BY MARCH` (C05)
3. **Reader takeaway.** The four review lines, side by side.

### B. COMPOSITION
4. **Layout map.** Headline y 170 to 400. Monitor bezel x 70 to 1010, y 470 to 1180. Four bars inside the screen at y 600, 740, 880, 1020, x 380 to 930. March line at x 930.
4a. **Lower-third treatment.** The monitor's lower bezel and its stand on the desk, the bezel's lit lip catching the window, the stand's cast shadow falling back on a grey laminate desk whose front edge carries a cool highlight and drops into shadow below.
5. **Depth plan.** Window-lit wall -> monitor bezel -> screen glass with reflection -> bars -> type -> grain.
6. **Continuity device state.** The playhead becomes the four bars.

### C. ART DIRECTION
7. **Technique stack.** Canvas 2D, akrelief bezel shading, noise.js, AKPOST.grade.
8. **Data-in-art mapping.** Bar fills 1.00, 0.96, 0.74, 0.70 = C06, C08, C10, C12. Bar lengths equal (each is that year's share).
9. **Palette assignment.** Screen `#0A1418`, reviewed ice `#CFE3EA`, unreviewed `#3A4A50`, March line gold.
10. **Type spec.** Row labels Space Grotesk 500 30 px, values JetBrains Mono 500 28 px.
11. **Iconography/anchor spec.** The monitor.

### D. VERIFICATION
12. **Reference intent.** A review station photographed straight on.
13. **Risk flags.** Bars read as decoration: every bar is declared on data-scale.
14. **Acceptance checklist.**
   - [ ] four bars, values matching claims
   - [ ] the March line is the only gold

## SLIDE 05 — BREATHER (Anchorage, the Council week)

### A. NARRATIVE
1. **Beat.** BREATHER, a rest after the chart, placing the decision room.
2. **COPY, final.**
   - kicker: `ANCHORAGE, DECEMBER 4TH TO 9TH` (C34)
   - headline: `The Council meets at the Egan Center.` (C34)
   - body: `Its B Reports, PSMFC's among them, were scheduled for Friday, December 4th. In June it asked to keep improving EM video review times.` (C35, C01, C22)
3. **Reader takeaway.** The report went to the body that sets the monitoring plan.

### B. COMPOSITION
4. **Layout map.** Text top 34 percent. Map rows 5 to 11, the Bering Sea left, Anchorage pin at about (800, 860).
4a. **Lower-third treatment.** BREATHER — the deck rests after the chart; the hachured Alaska Peninsula and the Aleutians run across the bottom band with modelled hachure tone.
5. **Depth plan.** Pale sea -> land with hachure -> route and pin -> type -> grain.
6. **Continuity device state.** The playhead becomes the dotted gold route.

### C. ART DIRECTION
7. **Technique stack.** d3, akgeo.js, Canvas 2D hachure, noise.js.
8. **Data-in-art mapping.** Pin at Anchorage, 61.22N 149.90W. Route from 57N 170W [design].
9. **Palette assignment.** Sea `#C9D3D8`, land `#EEF1EF`, hachure `#5E6B73`, route gold.
10. **Type spec.** Headline Archivo 700 wdth 112, 70 to 100 px, ink `#0A1418`.
11. **Iconography/anchor spec.** The Anchorage pin.

### D. VERIFICATION
12. **Reference intent.** A NOAA chart plate.
13. **Risk flags.** Map fit: AKGeo.zoomTo, never fitExtent to a small box.
14. **Acceptance checklist.**
   - [ ] the coast is true geography
   - [ ] one gold route, one pin

## SLIDE 06 — THE AI LINE (pending staff)

### A. NARRATIVE
1. **Beat.** Turn. The AI line exists, and it waits.
2. **COPY, final.**
   - kicker: `NMFS FINAL 2027 PLAN` (C19)
   - headline: `AI for EM video is on the list. The whole list waits on staff.` (C19, C20, C21)
   - page lines: `Central Gulf of Alaska Rockfish Program EM Pilot Project` `Freezer-longline Coalition EM Pilot Project` `RealTime Data/Deckhand Electronic Logbook Development` `Pot cod EM catch handling protocols` `Scaling AI tools for EM video` (C21, C19)
   - body: `One of five EM projects NMFS intends to support in 2027, pending availability of staff resources.` (C21, C20)
3. **Reader takeaway.** The AI project is listed, with a condition.

### B. COMPOSITION
4. **Layout map.** Headline y 160 to 400. The page x 120 to 960, y 470 to 1200, five lines at y 600 to 1000. Body y 1210 to 1270 under the page.
4a. **Lower-third treatment.** The page's lower half falling off the lamp's warm pool into a cool desk, the paper tooth still visible as the light drops, with the lifted corner's curl casting a soft shadow onto the desk at lower right where the lamp falls off.
5. **Depth plan.** Desk -> page with tooth -> curl and cast -> type -> grain.
6. **Continuity device state.** The playhead is the gold underline under line 5.

### C. ART DIRECTION
7. **Technique stack.** Canvas 2D paper, noise.js tooth, AKPOST.grade.
8. **Data-in-art mapping.** Five lines = C21.
9. **Palette assignment.** Paper `#E9ECE8`, ink `#1C2428`, gold underline.
10. **Type spec.** Page lines Space Grotesk 500 28 px ink. Headline Archivo 700.
11. **Iconography/anchor spec.** The page.

### D. VERIFICATION
12. **Reference intent.** A document under a lamp.
13. **Risk flags.** Implying AI fixes the backlog: copy states the list and the condition only.
14. **Acceptance checklist.**
   - [ ] five lines, line 5 underlined in gold
   - [ ] "pending" is in the headline

## SLIDE 07 — CLOSE (check it in March)

### A. NARRATIVE
1. **Beat.** Single ask.
2. **COPY, final.**
   - kicker: `NEXT CHECK` (C05)
   - headline: `March is the goal. Save this and check the pollock number then.` (C05, C10)
   - playhead label: `74% REVIEWED` (C10)
3. **Reader takeaway.** Come back in March.

### B. COMPOSITION
4. **Layout map.** Headline y 170 to 480. The trawler small at (640, 860) on a dusk horizon at y 820. Playhead y 1170 with a lit March tick.
4a. **Lower-third treatment.** The dusk sea in painted gouache bands, each swell lit on its back by the last of the sky and dark in its trough, a long broken reflection of the trawler's deck lights running down toward the bottom edge and the gold playhead.
5. **Depth plan.** Dusk sky -> horizon -> trawler -> reflected glow -> type -> grain.
6. **Continuity device state.** Playhead parked at 74, March tick lit.

### C. ART DIRECTION
7. **Technique stack.** Canvas 2D painted gouache (ramps and glazes), noise.js, AKPOST.grade.
8. **Data-in-art mapping.** Playhead 0.74 = C10.
9. **Palette assignment.** Dusk `#1B2A33` to `#5B6A72`, a low warm band `#C98A5E` at the horizon, hull lights, gold playhead.
10. **Type spec.** Headline Archivo 700, 70 to 104 px.
11. **Iconography/anchor spec.** The trawler.

### D. VERIFICATION
12. **Reference intent.** A last frame before dark.
13. **Risk flags.** Close prints no source note.
14. **Acceptance checklist.**
   - [ ] one ask, no source note
   - [ ] the playhead matches slide 01

## BUILD RECONCILIATION

- Slide 01: the camera framed the dome from (0.5, 0.0, 1.42) looking at (0.02, 0.262, 0), fov 30, not the dossier's macro; the crossbar pipe runs left to right below the headline; spray beads are 26 glass beads, not 70. A swell and spray layer was painted over the lower third after machine QA called the bottom third dead.
- Slide 02: the net reel was cut in the first build and restored in craft round 1 on pedestals in front of the gantry, clear of the bars; the lower third carries the diamond plate deck and two hawser coils. The dome is scale 8.5 on a bracket at the crossbar centre.
- Slide 03: the trawler is seen bow toward the camera at rotation -0.55 from (70, 12, 250), fov 15; the waterline foam strip was removed; the type reserve was darkened for contrast.
- Slide 04: the screen reflection triangle was cut to a thin top band (it crossed every measured band); each bar declares its 0 percent start and its unreviewed remainder as marks.
- Slide 06: row 5 prints C19's exact title and row 4 names the proposers (C40), so the page title is "EM projects NMFS intends to support in 2027"; numbers hang outside the text column.
- Slide 07: the trawler is painted gouache in Canvas 2D (no GPU), per the craft plan; a MARCH label sits over the lit end tick.
- All slides: counter and site fixture lifted to the 80 px safe margin; display lines break by authored <br>.

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-08. Do not hand-write these lines.
[PASS] render         7/7 slides OK, 0 page errors, 0 overflow warnings
[WARN] qa.py          WARN, 0 fails, 2 warns
[WARN] dossier_check  WARN, 7 dossiers, 0 fails, 1 warns
[PASS] reconciled     BUILD RECONCILIATION present, 7 line(s), 1370 chars
[PASS] caption_check  PASS, 855 chars, hook 74, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-08 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 36 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 6 aggregate assertion(s) detected, 6 declared -> out/2026-12-08/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 21 claims indexed, 0 declared counts checked, 0 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[PASS] tonal_arc      brightest 05, darkest 04, span 59.0 L*, as declared
[PASS] bespoke        bespoke_check: WARN -- 7 slides, median pairwise art similarity 0.056 (fail at 0.60), max pair 0.166, drawn share 57% (164 drawn vs 122 bloc
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] freshness      lead psmfc-em-video-review-backlog, primary event 4 day(s) old; 0 rejected
[PASS] docket_dates   docket dates clean at 2026-12-08: 430 assertions over 6 fixtures and 45 ledger items
[PASS] gas_watch      126 day(s) on record, 112 verified, no gaps, latest 2026-12-08, EIA through 202609 over 132 months, model misses by 6.82%
[PASS] gas_watch_live PASS, checked 2026-12-09T08:00:58Z
[PASS] cron_health    9 scheduled workflows audited at 2026-12-09T08:01:00.562569Z
[PASS] site_fresh     OK: docs/ is exactly a fresh build at --date 2026-12-09 (507 generated files)
[PASS] assemble       7 slides, pdf vector 4.74 MB, 7 thumbs, sources verified
[PASS] score          8.03 / 10 vs threshold 7.7, scorer says passes=True
[PASS] ship_gate      scored 8.03 against a threshold of 7.70; craft floor closed, one craft cycle ran on frames [4, 3, 2] (art 7 -> 7)
[PASS] artifacts      every named artifact present, JSON parses, 7 slides valid
>> 0 FAIL row(s). Paste this block verbatim into the run record.
```


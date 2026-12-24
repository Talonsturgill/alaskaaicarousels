# STORYBOARD, No.142, 2026-12-22. "The Crane Shot on One Road"

## Deck header

- **Thesis.** A federal rule in force December 22nd lets drones join the weekly seal survey on Hilcorp's Beaufort Sea ice roads, and what protects a ringed seal is still a short list of distances a person has to see and keep: 60 to 120 meters up, 50 meters from a seal, 150 from a lair, a marker within 15.
- **PDF title (57 chars).** `Drones join the seal watch on Alaska's Beaufort ice roads`
- **Arc.** 01 hook, the altitude number over one bright road with a drone and its shadow. 02 pays: what the rule is, where, how long, how often. 03 the turn the reader does not expect, two people run every flight. 04 the band, drawn to scale in section. 05 the distances on the ground, drawn to scale in plan, the road bending round a lair. 06 breather, the 800 meter stop on the open road. 07 what was asked for and not written in. 08 the take ledger. 09 the end date and one ask.
- **Slide count rationale.** 9. One rule, 20 verified figures in six families (term, flight, ground distances, cadence, refusals, takes). A cover, a payoff, a people beat, two scale frames, a rest, a refusal beat, a ledger and a close. No keepable card: the section on 04 and the plan on 05 are the save objects, and a tenth frame would restate them as a table.
- **Continuity system.** Three devices, none used by No.139, No.140 or No.141.
  1. MOTIF EVOLUTION, the marker stake. One lath stake with a gold top (C12, the physical mark within 15 m of the road edge). State table below.
  2. THE LONG SHADOW. One sun (azimuth 232, elevation 9 degrees [design]) throws every shadow 6.3 times the height of the thing that casts it, on every frame: stakes, people, pickup, seal. The drone-shadow device first planned here is DROPPED: at a 9 degree sun a drone 60 m up throws its shadow about 380 m away, so it can't sit under the drone on any honest frame.
  3. CAMERA MOVE, one crane shot. Eye level on the road (01), up to the map (02), straight down from the drone (03), side on (04), straight down at scale (05), back to the road (06), down on the snow (07, 08), eye level at dusk (09).
  4. ONE SCALE. The two scale frames, 04 and 05, share 1 px = 0.5 m [design] and print the same 100 m bar at 200 px. No other frame carries a distance in its drawing.

| slide | camera | scale | stake state | drone shadow |
|---|---|---|---|---|
| 01 | eye level, perspective | none | near foreground, out of focus, bleeding off the bottom edge | on the road ahead, mid distance |
| 02 | map, north up | 50 km bar, 292 px [design] | five small stakes as the markers of the five site names | none |
| 03 | straight down, drone view | none, tagged illustration | one stake at the road edge, casting a long shadow | the drone's own shadow, centre frame, the focal point |
| 04 | section | 1 px = 0.5 m | on the ice at the foot of the altitude ruler | none (section) |
| 05 | plan | 1 px = 0.5 m | at the road edge, 30 px from it, the 15 m tick drawn | small, on the road |
| 06 | eye level, perspective | none | a line of stakes receding along the road edge, one per stop | on the road, far |
| 07 | straight down | none | one stake per survey day, four of them | none |
| 08 | straight down, raking | none | one stake at the head of the ledger | none |
| 09 | eye level, dusk | none | one stake, sharp, near, its gold top the last light | none, the drone is down |

- **Variety ledger check (ledger/artwork.json).** Hero structures, last 4: the lifted parcel, the suspended leaf, the corrected chart, the scale descent. This deck: NEW "THE CRANE SHOT ON ONE ROAD". Atmosphere NEW: spring glare, low sun on fast ice with long blue shadows (last three: cold transmitted light, chart-table daylight, the ping pool). Hook NEW: THE ALTITUDE FIRST. Palette NEW: SNOWBLIND AND SHADOW BLUE. No.126 (the polar bear den deck of November 27th) was polar night under an aurora key with an interval rail at the foot of every frame and vermilion machines: this deck is daylight, has no rail, no aurora, no vermilion, and a different display face.
- **Variance dials.** design_variance 4 (light ground after three dark or buff decks, new structure), visual_density 2 (one object family per frame on open snow), type_temperature 4 (a warm high-contrast serif on a cold field).
- **Palette.** Snow #EEF3F6 (ground); lit snow #FAFCFD; road ice #BCCDD4; shadow blue #8FA9C4; deep shadow #5D7891; ink #15212D (type); label steel #4A5E70; open water and under-ice #1F3A52; machine steel #3A4652; seal #6B6660 with pale rings #A8A49C; gold #FFC72C, one law: what the rule gives the seal (the 50 m ring, the 150 m ring, the 15 m marker top, the empty column over a hauled out seal), keylined 1.5 px ink where it sits on snow, never type.
- **Type system.** Display Fraunces opsz 144 wght 560 SOFT 0 WONK 0, tracking -1.5%. Body and labels Space Grotesk 500, 34 px body, 28 px labels. Fixtures JetBrains Mono 500. No reader string under 28 px, map labels included. Three sizes a slide at most.
- **Legibility attack (the run's standing weakness).** Every text block sits on a declared quiet field of snow within 5 L* of #EEF3F6, with no drawn edge under a glyph; text mass centred at y 450 or lower on every frame; ink on snow is about 15:1; every frame is checked at 432 px before review.
- **Fixtures on every frame.** Counter `NN / 09` JBM 500 22 px #4A5E70 right-aligned to x 1000, baseline 96, data-decorative. Site `alaskaaihq.com` JBM 500 22 px #4A5E70 at x 80, baseline 1296, data-decorative. Scale bar on 04 and 05 only, right-aligned to x 1000, bar y 1246 to 1252, label baseline 1236, Space Grotesk 28 px.
- **Light.** One sun for every frame: azimuth 232 (low in the southwest), elevation 9 degrees, warm white #FFF4E0; sky fill #BFD3EA. Shadows fall to the upper right in plan frames and are blue, never grey. 09 drops the sun to the horizon for blue hour.
- **Honesty.** Real geography only on 02 (DEM, coast, three gazetteer labels, geo_check.py). The five sites are named in type and never plotted, because the gazetteer does not carry them. 01, 03, 06, 09 are an illustrated ice road, not a place. 04 and 05 are tagged `DRAWN TO SCALE` with `DRONE AND SEAL NOT TO SCALE` on 04. No frame shows software finding a seal: a person watches the imagery (C07). 69 is never printed and never drawn as one group.

## BUILD RECONCILIATION (written after the art build; where a dossier below and this section disagree, this section is what was built and what a critic judges)

- **Dropped device.** No frame draws a drone shadow. Every mention of one in the dossiers below (01, 03, 05, 06 depth plans, the continuity table, the 03 wordless claim) is void. The second continuity device is THE LONG SHADOW, above.
- **Libraries.** The plan and section frames (02, 03, 05, 07, 08) are drawn by `akiceroad.js` (AKICE: a seeded heightfield shaded under the deck sun with marched cast shadows). The perspective frames (01, 06, 09) are the akthree scene in `akiceroad3d.js` with `akdrone.js`. 04 is a 2D canvas section. Gold is a flat fill drawn after the grade on every frame.
- **Slide 01.** REVISED AFTER PIXEL ROUND 1. Camera is a crane height (4.6 m) on the left berm looking down the road, horizon near y 360. The stake (2.1 m) stands on the left berm at mid right and throws THE LONG SHADOW across the scraped ice to the right, 6.3 times its height. The seal (enlarged) lies on the left apron above the headline with its own shadow. The drone flies top right, clear of the counter, in machine steel with no warm accent. Shadows are draped ribbons from `akiceroad3d.js` `shadow()`, the renderer's shadow map is off. Snow carries no normal map (no moire). The gold is the stake top's projected outline, drawn after the grade.
- **Slide 02.** REVISED AFTER PIXEL ROUND 1. DEM is ak-northslope-dem at 3.8 px per km. The coast is the state's own vector outline (alaska-state.geo.json), stroked once and used as the land mask, so the shade and the line agree and nothing is stair stepped. Relief is a continuous hillshade at 38 degrees with no cast shadow stencils, toned toward shadow blue with elevation. PRUDHOE BAY sits right of and below its dot, DEADHORSE left of its dot, both in label steel #4A5E70 like BEAUFORT SEA. The 50 KM bar is bottom left (190 px). List stakes are 10 by 36 px with gold tops.
- **Slide 03.** REVISED AFTER PIXEL ROUND 1. The road crosses the top as a shallow diagonal band, 240 px wide (12 m at 20 px per m), with two tyre lanes and grader lay along its axis and soft windrow berms. Operator at (190, 277), observer at (400, 262), pickup at (660, 217), so no long shadow reaches the counter. Seal (58 px, enlarged a little) at (918, 512) by its hole at (866, 552). Stake at the road's far edge near (150, 180). The pressure crack is a narrow dark slot with lit lips, lower right. Tags sit under the two figures.
- **Slide 04.** REVISED AFTER PIXEL ROUND 1. Ice line y 1140; band y 900 to 1020; ceiling y 226 dashed on the right with the altitude rule at x 1000. Headline at y 268 and body at y 452 (text mass centred near y 460). The ice sheet shows in section: a lit snow cap, a pale slab with keels and fractures, daylight glowing through into the water. Seal at x 196 with fore and hind flippers. The gold is a hatched keep-out column over the seal (x 134 to 246) from y 730 down, open at the top with shortening dashes so it reads as running on up. NOT DIRECTLY OVER sits to the right of the column at y 738. The to-scale pickup is dropped (it drew at 11 px and read as nothing). The air carries haze strata and a far pressure ridge on the horizon.
- **Slide 05.** REVISED AFTER PIXEL ROUND 1. Adds tags SEAL and SUSPECTED LAIR. Honesty tag is two lines, DISTANCES TO SCALE. / SEAL AND MARKER ENLARGED, top left under the 100 M bar. Lair at (730, 430), seal at (176, 336). The marker stake stands 15 m off the road's edge near (432, 654) on the lair side, outside the 150 m ring, and MARKER, WITHIN 15 M sits level with it on the left of the road. 150 M sits left of its radius leader. The old route ghost leaves the live road at the bend (786, 1034) and runs straight on through the ring; OLD ROUTE sits beside it at y 880. The road carries one tyre lane each side, not pinstripes.
- **Slide 06.** REVISED AFTER PIXEL ROUND 1. The camera stands on the road near its right edge, fov 36, horizon near y 690, and the headline is set in the sky (y 150 to 340). The sun is low and nearly straight ahead (bearing 13 degrees left), so the pickup's shadow and the stakes' shadows run back toward the viewer and a run of glare lies down the scraped ice. The pickup (rebuilt: cab glass, bed, tailgate, wheels, both front doors open) is stopped 34 m ahead. Stakes run down the right edge at 18, 40, 66, 98, 140 and 200 m: NOT at 800 m, because real 800 m spacing puts the second stake past the vanishing haze. The speed sign is a white plate on a lath post with `45 MPH LIMIT` set on it.
- **Slide 07.** REVISED AFTER PIXEL ROUND 1. Text on top (headline y 150, body y 340). Two 22 day lines at y 742 (four gold-topped stakes on days 1, 8, 15, 22) and y 858 (eight empty sockets pressed in the snow on days 1, 4, 7, 10, 13, 16, 19, 22, shaded by the heightfield, no outline). The strip keeps calmer snow relief. A dog's line of four-toed prints (about 24 px) walks up from the bottom left toward the strip and stops short of it, beside SNIFFING DOGS, NOT REQUIRED.
- **Slide 08.** REVISED AFTER PIXEL ROUND 1. Headline is `The rule allows 13 takes a year.` 65 hollows pressed into the snow in five rows of 13 (x 250 to 976, y 606 to 870), smooth bowls with no keyline. Four filled marks at y 1040 are hollows holding dark meltwater with a glint. The stake (larger, the head of the ledger) stands at (800, 1180) with a scour tail in its lee, and a wind drift crosses the lower band.
- **Slide 09.** REVISED AFTER PIXEL ROUND 1. Blue hour, the deck's darkest frame: camera 3.3 m up on the snow left of the road, horizon near y 520, the road running off to the right. The tonal arc moved in the build: 07 is the brightest frame and 09 the one dark frame, 06 is no longer the peak, sun 4.5 degrees up behind a warm horizon. Type is light (#F4F8FB) on the dark snow, fixtures #BCCDD4. The stake is the hero at the right, its gold top the brightest thing on the frame with a soft halo, and it stands on the snow just off the left berm and throws THE LONG SHADOW toward the road, 12.7 times its height. The drone is down on the road at mid distance with a pool of shadow under it. A warm run of sky light lies on the ice.
- **Copy.** The five copywriter corrections are in (04 body, 07 body, 08 headline, 05 honesty tag and two added tags).

## Claims index

| claim | slides |
|---|---|
| C01 in force December 22nd through December 22nd, 2031 | 01, 02, 09 |
| C02 five sites | 01, 02 |
| C03 survey by vehicle or with drones | 01, 02 |
| C04 once per week, daylight or night vision | 02, 03, 07 |
| C05 60 to 120 m altitude | 01, 04 |
| C06 maximum under 457 m, FAA protocol | 04 |
| C07 trained operator flies, dedicated observer watches | 03 |
| C08 never directly over hauled out seals | 04 |
| C09 stop every 800 m | 06 |
| C10 no work within 50 m of a seal | 05 |
| C11 new route 150 m from a suspected structure | 05 |
| C12 structure marked within 15 m of the road edge | 05 |
| C13 13 takes a year, 65 over 5 years | 08 |
| C14 four M/SI takes over 5 years | 08 |
| C15 under 0.01 percent of the stock | 08 |
| C16 Commission asked for every third day, rule keeps weekly | 07, 09 |
| C17 sniffing dogs determined impracticable | 07 |
| C18 seven comment letters | 07 |
| C20 45 mph limit | 06 |

## CRAFT PLAN

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | three.js PBR sea ice road at eye level with thin-lens focus | the ice road running to the horizon, scraped PBR ice between snow berms lit by a raking low sun with long cast shadows and aerial haze |
| 02 | hillshaded DEM relief map of the Prudhoe coast | the coastal plain and foothills, relief shaded by the deck sun and graded to snow where the sea ice begins |
| 03 | carved snow plan from akiceroad.js seen straight down | the snow surface with sastrugi and the scraped road, lit by the raking sun so every ridge casts a blue shadow |
| 04 | orthographic section with graded air and water | the air column over the ice, graded from horizon haze to zenith blue, with the ice sheet lit on top and translucent green below |
| 05 | carved snow plan at true scale with inked survey rings | the bent ice road, a scraped channel with shadowed berms curving round the lair drift, lit by the raking sun |
| 06 | three.js PBR sea ice road, long lens, deep focus | the road and its line of stakes receding, PBR ice with tyre texture, each stake casting a long shadow across the berm |
| 07 | snow strip with pressed marks and planted stakes | the wind-packed snow strip, relief lit by the raking sun, stakes casting shadows and dog prints pressed in with shaded hollows |
| 08 | pressed-hollow tally relief from akiceroad.js | the tally field, 65 thumb-sized hollows pressed in snow with lit far rims and shadowed near walls, and four filled with ink |
| 09 | three.js PBR sea ice road at blue hour | the road at dusk, ice holding the last cold sky light with a warm horizon band, the stake near and sharp |

Masterful depth frame: 01, the three.js road in perspective, with a defocused foreground stake bleeding off the bottom edge, the drone's shadow on the road in the focal region, a seal on the ice in the middle distance and aerial haze lifting the horizon, so four planes read in true depth.
Tonal arc: high and bright from 01, cooler and flatter on the map of 02, raking contrast on 03 to 05, the brightest peak 06 (open road in full glare), quieter and bluer on 07 and 08, and the darkest 09 (blue hour with one warm band).

## SLIDE 01 COVER

1. **Beat.** Hook: the altitude first. Plants "a drone is doing the seal watch?", which 03 overturns.
2. **COPY**
- headline `60 to 120 meters up, drones join the seal watch.` (C05, C03), 48 chars, broken `60 to 120 meters up,` / `drones join` / `the seal watch.`
- deck line `A new federal rule for Hilcorp's Beaufort Sea ice roads.` (C01, C02)
- counter `01 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** Drones are now part of a required seal survey on Alaska ice roads.
4. **Layout map.** Headline x 80 to 960, y 470 to 800, three lines. Deck line y 830 to 880. Horizon at y 400. Road vanishing point (640, 400). Drone at (700, 250) about 44 px wide; its shadow on the road at (610, 560). Seal a small dark form at (880, 470) on the ice right of the road. Foreground stake at x 930 to 1000, y 900 to 1350, out of focus. Quiet field x 60 to 900, y 450 to 900: the near left snow apron, smooth and lit, within 5 L* of #EEF3F6. Eye path: headline number, drone, its shadow, the seal.
4a. **Lower-third treatment.** The bottom band carries the near road and its left snow berm in three.js PBR, the scraped ice catching the low sun with a long specular streak and tyre texture, the berm's shadowed lee face in blue, and the blurred foreground stake with its gold top crossing the band on the right, so the lower third holds the closest, heaviest modelled forms in the frame.
5. **Depth plan.** Sky (graded #BFD3EA at top to #F4F1E8 at the horizon), haze band, far ice, the seal, the road receding, the drone and its shadow, near berm, foreground stake (defocused, sigma 9 px), type, grain. Camera: world metres, perspective fov 34, position (0, 1.7, 0), looking down the road toward (4, 1.2, -60). Road width 12 m [design], berms 0.6 m. Depth cues: linear perspective of the road, haze, scale of stake against seal, thin-lens blur on the foreground.
6. **Continuity device state.** Stake: near, blurred, bleeding off the bottom. Drone shadow: on the road, about 50 px, sharp. Crane: eye level.
7. **Technique stack.** akthree.js GPU PBR Scene: AKT.setup supersample 3, hard key shadows; ground from a seeded heightfield (AKPOST.field, seed 20261222) with sastrugi; road a scraped strip, MeshStandardMaterial #BCCDD4 roughness 0.35 with a seeded scratch normal; snow #EEF3F6 roughness 0.9; DirectionalLight az 232 el 9, fill hemisphere #BFD3EA; fog linear in the horizon hue. Drone from akdrone.js build(). Seal a low-poly lofted body. Snapshot checked for .ok with a canvas fallback (AKICE.grid and AKICE.shade plus a drawn road in 2D perspective). AKPOST.grade after setTransform(2,0,0,2,0,0), then gold top via a flat gold fill drawn. Text in DOM.
8. **Data-in-art mapping.** none, because a perspective frame can't carry a distance honestly; the number lives in the headline and is drawn to scale on 04.
9. **Palette.** Ink on snow apron about 15:1. Gold only on the stake top.
10. **Type spec.** Headline Fraunces opsz 144 wght 560, 104 px, leading 0.98, max width 880, 3 lines, fit-to-box 92 to 108 px. Deck line Space Grotesk 500 34 px #4A5E70.
11. **Iconography/anchor spec.** A quadcopter survey drone, four arms, camera gimbal below, steel grey. Ringed seal as a small resting form beside a dark breathing hole.
11a. **Wordless claim.** A drone hangs over a road on sea ice and its shadow falls on the road: drone `[656,220,90,60]`, shadow `[570,540,90,40]`.
12. **Reference intent.** A Sebastian Copeland polar plate set as a Monocle cover.
13. **Risk flags.** Headline over detail (the left apron is kept smooth; no sastrugi under a glyph). Drone too small at thumb (shadow enlarged and kept dark). akthree black frame (snapshot check and fallback).
14. **Acceptance checklist.**
- [ ] the headline number reads at 432 px
- [ ] the drone and its shadow both read at 432 px
- [ ] no drawn edge under any glyph
- [ ] the foreground stake is out of focus and bleeds off the bottom
- [ ] gold only on the stake top
- [ ] site fixture present

## SLIDE 02

1. **Beat.** The payoff: what this is, where, how long, how often. Inherits the cover's question, plants "who runs it?".
2. **COPY**
- kicker `NMFS FINAL RULE, IN FORCE DECEMBER 22ND` (C01)
- headline `Five years of ice roads, and a seal survey every week.` (C01, C04), broken `Five years of ice roads,` / `and a seal survey` / `every week.`
- body `The rule covers Hilcorp's ice roads and trails at five sites on the Beaufort coast. A dedicated observer surveys for ringed seals by vehicle, or now with a drone's help.` (C02, C03), 31 words
- site list `West Dock` / `Northstar` / `Spy Island Drillsite` / `Oliktok Production Pad` / `Oooguruk Drillsite` (C02)
- map labels `BEAUFORT SEA`, `PRUDHOE BAY`, `DEADHORSE` (gazetteer)
- scale bar label `50 KM` [design]
- counter `02 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** A five-year federal rule with a weekly seal survey at five named sites.
4. **Layout map.** Sea ice fills y 0 to about 820 as the quiet field (flat lit snow). Coast near y 820 to 900, land relief y 900 to 1350. Kicker y 190, headline y 230 to 480, body y 510 to 660, columns 1 to 10 (x 80 to 900). Site list x 80 to 520, y 700 to 800 in two columns, each with a small stake marker. Map labels: BEAUFORT SEA at the sea's upper right (x 620 to 1000, y 130), PRUDHOE BAY and DEADHORSE beside their points with 1.5 px leaders. Focal point the Prudhoe Bay coast about (640, 860). Eye path: kicker, headline, body, list, coast.
4a. **Lower-third treatment.** The bottom band carries the coastal plain and the first foothills of the DEM as hillshaded relief under the deck sun, thaw lakes and river braids reading as shaded low relief, graded from lit snow at the coast to deeper shadow blue at the bottom edge, so the lower third is the frame's modelled mass under a quiet sea.
5. **Depth plan.** Sea ice ground (flat, a 2 percent seeded mottle), coast line (ink 1.5 px), land hillshade from AKS.loadDEM ak-northslope-dem with sampleCubic, hypsometric tint snow to #8FA9C4, labels, type, grain. Conic equal area projection via AKGeo.alaskaProjection and zoomTo centred on (-148.9, 70.75), about 5.8 px per km [design], north up.
6. **Continuity device state.** Stake: five small stakes as list markers, gold tops. Crane: up at map height. No drone.
7. **Technique stack.** AKS.loadDEM hillshade (az 232 el 30 for relief legibility, declared in aggregates), multidirectional fill at 20 percent; coast from the DEM's zero contour; AKGeo.place for all three labels so qa.py and geo_check.py see them; leaders declared in window.__akLeaders. Sea is drawn as fast ice, land as snow-covered tundra, one ramp. AKPOST.grade then stake tops.
8. **Data-in-art mapping.** none beyond geography: the map says where, the copy says what. The five sites are not plotted.
9. **Palette.** Ink on sea ice about 15:1. Labels #4A5E70 28 px caps tracked 6%. Gold only on the five stake tops.
10. **Type spec.** Kicker JBM 500 28 px caps tracked 6% #4A5E70. Headline Fraunces 560, 78 px, leading 1.02, max width 840, 3 lines. Body Space Grotesk 500 34 px leading 1.36, max width 820, 5 lines max. List Space Grotesk 500 28 px.
11. **Iconography/anchor spec.** Stake glyph 8 x 30 px with a 8 x 8 gold top, ink keyline. Point markers 6 px ink dots.
11a. **Wordless claim.** A northern coast where land meets a frozen sea: land `[0,880,1080,470]`, sea `[0,0,1080,820]`.
12. **Reference intent.** A Swisstopo winter sheet with an Economist briefing set over the sea.
13. **Risk flags.** Text high in the frame (the sea is the only quiet field on a north-up map; the block's mass is centred near y 480). Label collision at Prudhoe Bay and Deadhorse, 6 km apart, about 35 px (labels set left and right of their points). DEM sea cells noisy (clamped to zero below 1 m).
14. **Acceptance checklist.**
- [ ] all three map labels at 28 px or more and from the gazetteer
- [ ] the five site names legible at 432 px
- [ ] no relief under any glyph of the headline or body
- [ ] land relief reads as terrain, not noise
- [ ] north is up and the coast is where the DEM puts it
- [ ] gold only on the five stake tops

## SLIDE 03

1. **Beat.** The turn: the drone does not do the watching. Inherits "who runs it?", plants "how high, exactly?".
2. **COPY**
- headline `One flies it. One watches the feed.` (C07), broken `One flies it.` / `One watches the feed.`
- body `A trained operator must fly the drone while a dedicated observer watches the aerial imagery for seals. Once a week, in daylight, or in low light with night vision.` (C07, C04), 29 words
- shadow tag 1 `OPERATOR` (C07)
- shadow tag 2 `OBSERVER` (C07)
- honesty tag `DRONE VIEW, ILLUSTRATION`
- counter `03 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** Two trained people run every drone survey; a person finds the seal.
4. **Layout map.** Straight-down view. The road crosses the top right as a diagonal band from (560, 0) to (1080, 420). A pickup on the road near (800, 210); two people standing beside it at (690, 290) and (730, 330), each throwing a shadow about 250 px long to the upper right across the road. The drone's own shadow at (540, 420). A seal beside its breathing hole at (930, 560) on open snow. Stake at the road edge (610, 150). Headline y 640 to 830, body y 860 to 1050, x 80 to 880. Quiet field x 60 to 920, y 610 to 1080, smooth snow. Eye path: the two long shadows, headline, body, the seal.
4a. **Lower-third treatment.** The bottom band carries wind-carved snow from AKICE.grid and AKICE.shade, sastrugi ridges running with the wind and raked by the low sun so each casts a soft blue shadow, growing bolder toward the bottom edge where a pressure crack with a shadowed wall runs off the frame, so the band is lit relief rather than a blank.
5. **Depth plan.** Snow relief ground, road channel (scraped, 2 px lower, berm shadows), pickup with its long shadow, the two figures seen from above (head and shoulders, 12 px) with long shadows, drone shadow, seal and hole, tags, type, grain. Depth cues: cast shadow length, overlap of shadows on the road, relief shading.
6. **Continuity device state.** Stake: at the road edge with a long shadow. Drone shadow: centre, the focal point, about 70 px, soft edged. Crane: straight down.
7. **Technique stack.** AKICE.grid and AKICE.shade heightfield (seed 20261222) lit az 232 el 9; smooth mask under the text rects (relief amplitude tapered to 10 percent inside the quiet field); shadows drawn as blurred polygons in #5D7891 at 70 percent with AKICE.longShadow from each foot; pickup a lofted top view with cab glass; seal a shaded ellipse body with pale ring marks. Tags in SVG with leaders declared in window.__akLeaders. AKPOST.grade then gold stake top.
8. **Data-in-art mapping.** Two human shadows, one per role in C07: exactly two figures, asserted in __akAssert.
9. **Palette.** Ink on smoothed snow about 15:1. Tags #15212D 28 px. Gold only on the stake top.
10. **Type spec.** Headline Fraunces 560, 84 px, leading 1.0, max width 820, 2 lines. Body Space Grotesk 500 34 px leading 1.36, max width 800, 5 lines max. Tags Space Grotesk 600 28 px caps tracked 5%. Honesty tag JBM 500 22 px #4A5E70 at (80, 1236), data-decorative.
11. **Iconography/anchor spec.** People from above, parkas in ink blue. Pickup, white with a steel bed. No screen UI, no detection boxes.
11a. **Wordless claim.** Two people stand under the drone's shadow and a seal lies off the road: figures `[660,260,110,110]`, seal `[890,520,90,80]`.
12. **Reference intent.** A Bernhard Edmaier aerial with New York Times Magazine captions.
13. **Risk flags.** Figures unreadable at thumb (the shadows carry them; minimum shadow 240 px). Relief under type (taper mask). Seal mistaken for a rock (breathing hole drawn as a dark ellipse with a raised rim).
14. **Acceptance checklist.**
- [ ] exactly two human shadows, each tagged
- [ ] both shadows read at 432 px
- [ ] the seal is recognisable beside a hole
- [ ] no sastrugi under any glyph
- [ ] no detection boxes or screen furniture anywhere
- [ ] gold only on the stake top

## SLIDE 04

1. **Beat.** The band, to scale. Inherits "how high?", plants "and on the ground?".
2. **COPY**
- headline `The band is 60 to 120 meters.` (C05), broken `The band is` / `60 to 120 meters.`
- body `That is the altitude the rule sets for a survey flight. The ceiling is under 457 meters, per FAA protocol. A drone also can't be flown directly over a seal hauled out on the ice.` (C05, C06, C08), 34 words
- ruler tag 1 `120 M` (C05)
- ruler tag 2 `60 M` (C05)
- ruler tag 3 `UNDER 457 M` (C06)
- column tag `NOT DIRECTLY OVER` (C08)
- honesty tag `DRAWN TO SCALE. DRONE AND SEAL NOT TO SCALE`
- scale bar label `100 M` (design) [design]
- counter `04 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** Survey drones fly a 60 to 120 meter band and never straight over a hauled out seal.
4. **Layout map.** Ice surface at y 1140 across the full width; water below to 1350. Altitude ruler at x 690, from y 1140 up: 60 m at y 1020, 120 m at y 900, 457 m at y 226. The band is a tinted strip x 560 to 1080, y 900 to 1020. Drone inside the band at (800, 960). Seal hauled out on the ice at (960, 1128). The gold empty column over the seal x 915 to 1005, y 226 to 1128. Headline y 420 to 610, body y 640 to 850, x 80 to 600. Quiet field x 60 to 620, y 390 to 880, graded air within 5 L* across the block. Eye path: headline, band, drone, gold column, seal.
4a. **Lower-third treatment.** The bottom band carries the ice sheet in section, a lit snow cap over translucent blue-green ice with trapped bubble strings and a brine-dark underside, sea water graded from #1F3A52 to near black beneath it, and the seal resting on the surface casting a long cast shadow, so the lower third is the heaviest, most modelled part of the frame.
5. **Depth plan.** Air (vertical grade #F4F1E8 at the horizon line up to #D5E2EF at the top), far pressure ridge silhouette at 12 percent, band strip (#BFD3EA at 45 percent with a 1.5 px steel edge), ruler and ticks, drone, gold column (after grade), ice sheet section (2 m thick drawn at 14 px [design], not to scale and inside the honesty tag), water, seal, stake at the ruler's foot, type, grain.
6. **Continuity device state.** Stake: on the ice at the foot of the ruler, x 690. One scale: 2 px per m, bar 200 px. Crane: side on.
7. **Technique stack.** 2D canvas at 2x: graded air via AKPOST.field dithered gradient; ice section with seeded bubble strings (AK.rng) and subsurface tint; water grade with a soft caustic falloff; drone side view from vector parts; seal lofted in 2D with rim light from az 232. Ruler ticks every 20 m, labelled only at 60, 120 and 457. Gold column drawn after AKPOST.grade with holdInk: a 90 px wide column of gold at 22 percent with 1.5 px gold edges keylined in ink at the foot. __akAssert: band top y minus ice y equals 240 px, band bottom 120 px, ceiling 914 px.
8. **Data-in-art mapping.** Heights are true at 2 px per m: 60 m = 120 px, 120 m = 240 px, 457 m = 914 px above the ice (C05, C06). The gold column is the space C08 keeps empty. data-encodes declared for the three heights.
9. **Palette.** Ink on graded air about 13:1 at worst. Tags ink 28 px. Gold only on the column.
10. **Type spec.** Headline Fraunces 560, 84 px, leading 1.0, max width 520, 3 lines max. Body Space Grotesk 500 32 px leading 1.36, max width 520, 7 lines max. Tags Space Grotesk 600 28 px caps. Honesty tag JBM 500 22 px #4A5E70, data-decorative.
11. **Iconography/anchor spec.** Drone side view about 60 px. Seal about 70 px. Both larger than scale, said so on the frame.
11a. **Wordless claim.** A drone flies in a marked band above the ice and the space straight above a seal stays empty: band `[560,900,520,120]`, column `[915,226,90,902]`.
12. **Reference intent.** A Popular Science cutaway redrawn by Dorling Kindersley.
13. **Risk flags.** Body narrow at 520 px (32 px body, seven lines, still 28 or more). Gold column read as a beam of light (tag `NOT DIRECTLY OVER` at its top, drone drawn outside it). 457 tick near the top edge at y 226 (kept clear of the counter at y 96).
14. **Acceptance checklist.**
- [ ] 60, 120 and 457 ticks sit at 120, 240 and 914 px above the ice line
- [ ] the drone is inside the band and outside the gold column
- [ ] the honesty tag is present
- [ ] the seal reads as a seal at 432 px
- [ ] ice and water in the lower third are modelled, not flat fills
- [ ] gold only on the column

## SLIDE 05

1. **Beat.** The distances on the ground, to scale. Inherits "and on the ground?", plants "how do they find a lair in the first place?".
2. **COPY**
- headline `50 meters from a seal. 150 from a lair.` (C10, C11), broken `50 meters from a seal.` / `150 from a lair.`
- body `Find a seal and work can't happen within 50 meters of it. A new route must avoid a suspected lair by 150. The lair gets a physical marker within 15 meters of the road's edge.` (C10, C11, C12), 35 words
- ring tag 1 `50 M` (C10)
- ring tag 2 `150 M` (C11)
- marker tag `MARKER, WITHIN 15 M` (C12)
- route tag `OLD ROUTE`
- seal tag `SEAL` (C10)
- lair tag `SUSPECTED LAIR` (C11)
- honesty tag, two lines `DISTANCES TO SCALE.` / `SEAL AND MARKER ENLARGED`
- scale bar label `100 M` (design) [design]
- counter `05 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** Three ground distances protect a seal: 50, 150 and 15 meters.
4. **Layout map.** Plan at 2 px per m. Lair drift centred (730, 430) with the 150 m gold ring r 300 (x 430 to 1030, y 130 to 730). Seal at (150, 250) with the 50 m gold ring r 100. The road, 24 px wide, enters at the right edge near y 1010, runs up-left to about (360, 760), bends north through (300, 480) between the two rings and leaves at the top near x 400. The old route, a faint dashed ghost, runs straight from the bend through the ring. Marker stake 30 px off the road edge at (330, 430) toward the lair, with a 15 m tick. Headline y 890 to 1040, body y 1065 to 1215, x 80 to 700, below and left of the road. Quiet field x 60 to 720, y 860 to 1230. Eye path: the big ring, the bend, the seal ring, headline, marker.
4a. **Lower-third treatment.** The bottom band carries the road's eastern run as a scraped channel in carved snow, its berms lit on the sun side and blue in the lee, with tyre ruts and drift tails streaming downwind from the berm, and smooth wind-packed snow under the text grading to rougher sastrugi at the bottom corners, so the band is lit relief.
5. **Depth plan.** Snow relief ground, lair drift (a raised lens of snow 30 px across with a soft lee shadow), road channel and berms, ghost route, seal and breathing hole, rings (after grade), stake and tick, drone shadow on the road at (700, 930), tags, type, grain.
6. **Continuity device state.** Stake: its named role, planted 30 px from the road edge, gold top. Drone shadow: small, on the road. One scale: 2 px per m, bar 200 px. Crane: straight down.
7. **Technique stack.** AKICE.grid and AKICE.shade (seed 20261222) lit az 232 el 9 with a taper mask under text; road as a spline channel carved into the heightfield before shading so the berms shade with the same light; rings as SVG circles 3 px gold with a 1.5 px ink keyline outside, drawn after AKPOST.grade; ring tags on the ring at the 45 degree point with an ink plate-free label; leaders in window.__akLeaders. __akAssert: ring radii 100 and 300 px, stake 30 px from the road edge, minimum distance from road centreline to lair centre at least 300 px plus half the road width, and from road edge to the seal at least 100 px.
8. **Data-in-art mapping.** Ring radii are true: 50 m = 100 px, 150 m = 300 px; the stake sits 15 m = 30 px from the road edge (C10, C11, C12). data-encodes declared for the two rings.
9. **Palette.** Ink on smoothed snow about 15:1. Gold on the two rings and the stake top only.
10. **Type spec.** Headline Fraunces 560, 72 px, leading 1.02, max width 620, 3 lines max. Body Space Grotesk 500 30 px leading 1.36, max width 620, 6 lines max. Tags Space Grotesk 600 28 px caps. Honesty tag JBM 22 px, data-decorative.
11. **Iconography/anchor spec.** Lair as a drift with a faint dashed outline of the chamber under it. Seal by a dark hole. No vehicles.
11a. **Wordless claim.** A road bends to stay outside a large ring and a smaller ring guards a seal: large ring `[430,130,600,600]`, small ring `[50,150,200,200]`.
12. **Reference intent.** A Bradford Washburn survey sheet with National Geographic annotation.
13. **Risk flags.** Text low and left in a corner (30 px body; block mass at y 1050). Road too close to the seal ring (asserted). Ring tag over the road (tags placed on the far arc).
14. **Acceptance checklist.**
- [ ] ring radii 100 px and 300 px, measured
- [ ] the road never enters either ring
- [ ] the stake sits 30 px from the road edge, tick drawn
- [ ] the ghost route visibly crosses the big ring
- [ ] no relief under any glyph
- [ ] gold only on the two rings and the stake top

## SLIDE 06 BREATHER

1. **Beat.** Rest and the rhythm of the survey. Breather: one short line on open road. Inherits "how do they find one?", plants "is weekly enough?".
2. **COPY**
- headline `Every 800 meters, stop. Look both ways.` (C09), broken `Every 800 meters, stop.` / `Look both ways.`
- sign `45 MPH LIMIT` (C20)
- counter `06 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** The ground survey stops every 800 meters to look to each side.
4. **Layout map.** Road in long-lens perspective from the bottom centre to a vanishing point at (540, 330); horizon y 330. Stakes along the right road edge, one per stop, shrinking to the horizon. A parked pickup far down the road at about (560, 470), doors open. A small speed sign post at (840, 620) carrying the sign copy. Headline y 760 to 960, x 80 to 760 on the left snow apron. Quiet field x 60 to 780, y 730 to 990. Eye path: headline, the stakes receding, the pickup, the sign.
4a. **Lower-third treatment.** The bottom band carries the near road in three.js PBR at full glare, polished ice with a hard specular run toward the sun, tyre studs and grader chatter in the normal map, the right berm's long blue shadow thrown across it, and the nearest stake's shadow crossing the full width, so the band holds the frame's strongest light and form.
5. **Depth plan.** Sky, haze, far ice, pickup, stakes in ranks, sign, road, near berm, type, grain. Camera: fov 20 (long lens), position (0, 2.2, 0), deep focus. Stakes every 800 m in world units from 400 m on [design: the first three visible stakes project to about y 610, 440 and 385].
6. **Continuity device state.** Stake: a line of them, one per stop. Drone shadow: tiny on the road beyond the pickup. Crane: back at eye level. Tonal arc peak: brightest frame.
7. **Technique stack.** The deck's akthree road scene with the long-lens camera; sun glare as a lifted exposure (+0.35 stops in AKPOST.grade) and a soft bloom on the specular run; sign as a mesh plate with DOM text positioned by AKT.projectPoint. Snapshot check and 2D fallback. data-breather on the body.
8. **Data-in-art mapping.** Stake spacing is 800 m in world space (C09), stated in aggregates; perspective makes it unreadable as a measure and no label claims otherwise.
9. **Palette.** Ink on lit apron about 15:1. Sign ink on white plate. Gold only on the stake tops.
10. **Type spec.** Headline Fraunces 560, 88 px, leading 1.0, max width 700, 3 lines max. Sign Space Grotesk 600 28 px caps.
11. **Iconography/anchor spec.** White rectangular speed sign on a lath post, plain, no federal shield. Pickup with both doors open.
11a. **Wordless claim.** A road runs to the horizon with stakes at even stops and a truck halted on it: stakes `[600,360,300,420]`, truck `[520,440,90,70]`.
12. **Reference intent.** An Edward Burtynsky ice road frame with a Pentagram one-line poster set on it.
13. **Risk flags.** Sign type under 28 px after projection (sign is DOM, sized 28 px, placed by projection). Glare washing the headline (apron exposure capped at L* 95, ink text).
14. **Acceptance checklist.**
- [ ] this is the brightest frame on the contact sheet
- [ ] at least three stakes read at 432 px
- [ ] the pickup is stopped, doors open
- [ ] sign text legible at 432 px
- [ ] gold only on stake tops

## SLIDE 07

1. **Beat.** What was asked for and not written in. Inherits "is weekly enough?", plants "and what does the rule allow to go wrong?".
2. **COPY**
- headline `Asked for every third day. Kept weekly.` (C16), broken `Asked for every third day.` / `Kept weekly.`
- body `Seven comment letters came in. The Marine Mammal Commission asked for a seal survey at least once every three days. The final rule keeps it at once a week. Separately, NMFS determined that sniffing dogs used to find seals under snow were impracticable.` (C16, C17, C18), 43 words
- row tag 1 `WEEKLY, IN THE RULE` (C16, C04)
- row tag 2 `EVERY THIRD DAY, ASKED` (C16)
- trail tag `SNIFFING DOGS, NOT REQUIRED` (C17)
- counter `07 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** The rule kept weekly surveys though the Commission asked for every third day.
4. **Layout map.** Headline y 250 to 430, body y 460 to 700, x 80 to 900. The day strip runs x 80 to 1000 across y 800 to 1010: a row of 22 day ticks [design] at 43.8 px pitch; on the upper line (y 840) planted stakes with gold tops on days 1, 8, 15 and 22; on the lower line (y 960) empty pressed post holes on days 1, 4, 7, 10, 13, 16, 19 and 22. Dog prints enter from the bottom left at (120, 1280), cross toward the strip and stop at about (520, 1100). Quiet field x 60 to 920, y 220 to 730. Eye path: headline, body, the four stakes, the eight empty holes, the trail that ends.
4a. **Lower-third treatment.** The bottom band carries wind-packed snow in relief under the raking sun, the four planted stakes throwing long blue shadows down across it, the row of empty post holes each with a lit far rim and a shadowed near wall, and a trail of dog prints pressed into the crust that fades out before reaching the strip, so the band is modelled snow with cast shadows.
5. **Depth plan.** Snow relief ground (low amplitude), day tick marks scratched in the crust, post holes (pressed, shaded), stakes with shadows, dog prints (four-toed pressed pads, 26 px, alternating gait), tags, type, grain.
6. **Continuity device state.** Stake: four of them, one per weekly survey. Crane: straight down. No drone.
7. **Technique stack.** akiceroad.js pressed marks into an AKICE surface: holes and prints are height stamps applied before lighting so they shade with the deck sun; stakes drawn top-down as 8 px squares with 110 px shadows and gold tops after AKPOST.grade. Tags left of each line, leaders in window.__akLeaders. __akAssert: 4 stakes, 8 holes, 22 ticks.
8. **Data-in-art mapping.** Over the same run of days, weekly lands on 4 of them and every third day on 8 (C16, C04): position on a common day axis. The counts are drawn and asserted, never printed.
9. **Palette.** Ink on smooth snow about 15:1. Gold only on the four stake tops (the survey the rule gives).
10. **Type spec.** Headline Fraunces 560, 80 px, leading 1.0, max width 840, 2 lines. Body Space Grotesk 500 32 px leading 1.38, max width 820, 6 lines max. Tags Space Grotesk 600 28 px caps.
11. **Iconography/anchor spec.** Post holes as round pressed sockets. Dog prints, not wolf: small, close gait.
11a. **Wordless claim.** Four planted stakes stand over eight empty holes on the same line of days: stakes `[80,800,920,90]`, holes `[80,930,920,70]`.
12. **Reference intent.** A Sugimoto-quiet snow study annotated like a FiveThirtyEight chart.
13. **Risk flags.** Reads as a chart on blank ground (relief, shadows and pressed holes carry modelled tone). Day axis misread as a full season (no number printed; tags name the cadence only). C16 wording: nothing on this frame says who called the tighter cadence impracticable.
14. **Acceptance checklist.**
- [ ] exactly four stakes and eight empty holes on a shared day axis
- [ ] the dog trail stops short of the strip
- [ ] no statement that NMFS called every third day impracticable
- [ ] stakes cast shadows consistent with the deck sun
- [ ] body legible at 432 px
- [ ] gold only on the four stake tops

## SLIDE 08

1. **Beat.** The ledger: what the rule allows. Inherits "what can go wrong?", plants "for how long?".
2. **COPY**
- headline `The rule allows 13 takes a year.` (C13), broken `The rule allows` / `13 takes a year.`
- body `A take is a legal count. NMFS authorized 65 takes by harassment over five years, and four by serious injury or death. It put that at under 0.01 percent of the ringed seal stock.` (C13, C14, C15), 34 words
- field tag 1 `65 BY HARASSMENT, 13 A YEAR` (C13)
- field tag 2 `4 BY SERIOUS INJURY OR DEATH` (C14)
- row tags `YEAR 1` / `YEAR 2` / `YEAR 3` / `YEAR 4` / `YEAR 5` [design]
- counter `08 / 09`, site fixture `alaskaaihq.com`
3. **Reader takeaway.** Up to 65 harassment takes and four serious ones over five years, a tiny share of the stock.
4. **Layout map.** Headline y 180 to 350, body y 380 to 580, x 80 to 900. Tally field x 150 to 1000, y 680 to 1010: five rows of 13 pressed hollows, pitch 64 px across and 66 px down, hollows 40 px. Row tags at x 80. The four ink-filled marks stand apart at x 150 to 400, y 1110 to 1150, with field tag 2 to their right. Field tag 1 above the field at y 650. Stake at the field's top left corner (112, 640). Quiet field x 60 to 920, y 150 to 610. Eye path: headline, body, the 65 field, the four dark marks.
4a. **Lower-third treatment.** The bottom band carries the lower rows of pressed hollows in snow relief, each a thumb-deep bowl with a lit far rim and a blue shadowed near wall under the raking sun, and below them the four marks pressed deeper and filled with ink-dark meltwater that holds a small specular glint, on wind-packed snow grading rougher toward the edge, so the band is modelled relief.
5. **Depth plan.** Snow ground, pressed hollows (akiceroad.js height stamps), four deep filled marks (#15212D with a 10 percent sky reflection), stake and shadow, tags, type, grain.
6. **Continuity device state.** Stake: one at the head of the ledger. Crane: straight down, raking light. No drone.
7. **Technique stack.** akiceroad.js heightfield with 65 hemispherical stamps and 4 deeper stamps, lit az 232 el 9; filled marks composited after shading with a soft meniscus highlight. No gold on this frame except the stake top: a take is not something the rule gives the seal. __akAssert: 5 rows by 13 hollows, 4 filled marks, and the two groups separated by at least 90 px so they never read as one sum.
8. **Data-in-art mapping.** One hollow per authorized harassment take, 13 to a row for each of five years (C13); four filled marks for the serious injury or mortality takes (C14). Counted marks, asserted.
9. **Palette.** Ink on snow about 15:1. Filled marks ink. Gold only on the stake top.
10. **Type spec.** Headline Fraunces 560, 80 px, leading 1.0, max width 840, 2 lines. Body Space Grotesk 500 32 px leading 1.38, max width 820, 6 lines max. Tags Space Grotesk 600 28 px caps.
11. **Iconography/anchor spec.** Hollows, not seal icons: a count, not a portrait.
11a. **Wordless claim.** Five even rows of small hollows and, apart from them, four dark ones: rows `[150,680,850,330]`, four `[150,1100,250,60]`.
12. **Reference intent.** A Mona Chalabi hand count carved the way Andy Goldsworthy works snow.
13. **Risk flags.** The two groups read as one total (separated, separately tagged, never summed). "Take" misread as a kill (body opens by defining it). Hollows too faint at thumb (depth and shadow tuned at 432 px).
14. **Acceptance checklist.**
- [ ] exactly 65 hollows in five rows of 13, and exactly four filled marks
- [ ] the two groups are separate and separately tagged
- [ ] 69 appears nowhere
- [ ] hollows read as pressed forms at 432 px
- [ ] body defines a take before the numbers
- [ ] gold only on the stake top

## SLIDE 09 CLOSE

1. **Beat.** The end date and one ask. Inherits "for how long?", hands the thread to the reader.
2. **COPY**
- headline `In force through December 22nd, 2031.` (C01), broken `In force through` / `December 22nd, 2031.`
- ask `Weekly, or every third day. Which would you write into the rule?` (C16)
- wordmark `Alaska.Ai`
- counter `09 / 09`, site fixture `alaskaaihq.com`
- No source note.
3. **Reader takeaway.** The rule runs five years; say which survey cadence you would have written.
4. **Layout map.** Dusk road in perspective, horizon y 520, vanishing point (600, 520). The stake near and sharp at (860, 640 to 1180), about 540 px tall with its gold top at y 640. The drone landed on the road shoulder at (430, 900), small. Headline y 620 to 790, ask y 830 to 990, x 80 to 760 on the left apron. Wordmark at x 80, y 1180. Quiet field x 60 to 780, y 590 to 1020, smooth dusk snow. Eye path: headline, ask, the stake's gold top, wordmark.
4a. **Lower-third treatment.** The bottom band carries the near road at blue hour in three.js PBR, the ice holding a cold sky reflection with a warm streak from the horizon band, the stake's base planted in a small drift with a soft long cast shadow and rime on its windward face, and the landed drone on the shoulder with its own faint shadow, so the band holds modelled forms in low light.
5. **Depth plan.** Sky (deep #5D7891 at top through #8FA9C4 to a warm #F0C9A0 band at the horizon), far ice, road, landed drone, stake, apron, type, grain. Sun at elevation 0, key dropped to 0.5, sky fill raised; snow sits near L* 62 so ink type keeps about 7:1 and this is the darkest frame without being night.
6. **Continuity device state.** Stake: the hero, sharp and near, its gold top the brightest point. Drone: down, no shadow in the air. Crane: lands. Tonal arc: darkest frame.
7. **Technique stack.** The deck's akthree road scene with the dusk rig; AKPOST.grade exposure -0.6 stops with a cool shadow tint; gold top via a flat gold fill drawn after the grade with a 30 px warm halo at 18 percent. Snapshot check and 2D fallback.
8. **Data-in-art mapping.** none, because the close carries the term and the ask.
9. **Palette.** Ink #15212D on dusk snow about 7:1 (checked by qa.py; if under 7 the apron lifts, the type does not go white). Gold only on the stake top and its halo.
10. **Type spec.** Headline Fraunces 560, 76 px, leading 1.02, max width 680, 3 lines max. Ask Space Grotesk 500 40 px leading 1.3, max width 660, 4 lines max. Wordmark per brand.yaml, ink.
11. **Iconography/anchor spec.** The stake: a weathered lath, gold-painted top 60 px, rime on one face.
11a. **Wordless claim.** One marker stake stands by an empty road at dusk with the drone on the ground: stake `[820,620,90,580]`, drone `[390,870,90,60]`.
12. **Reference intent.** The last frame of a Roger Deakins winter film, set as a Kinfolk back cover.
13. **Risk flags.** Dusk too dark for ink type (snow L* floor 62). Reads like No.126's polar night (no aurora, sky stays blue and warm, the ground is light).
14. **Acceptance checklist.**
- [ ] one ask only, no source note
- [ ] this is the darkest frame on the contact sheet and still daylight blue, not night
- [ ] ink type contrast 7:1 or more
- [ ] the stake is sharp and its gold top is the brightest point
- [ ] wordmark and site fixture present
- [ ] gold only on the stake top and halo

## GATE STATUS, generated by scripts/gate_status.py --sync

```
GATE STATUS -- generated by scripts/gate_status.py from the artifacts in out/2026-12-22. Do not hand-write these lines.
[PASS] render         9/9 slides OK, 0 page errors, 0 overflow warnings
[WARN] qa.py          WARN, 0 fails, 12 warns
[PASS] dossier_check  PASS, 9 dossiers, 0 fails, 0 warns
[PASS] reconciled     BUILD RECONCILIATION present, 12 line(s), 6166 chars
[PASS] caption_check  PASS, 897 chars, hook 76, 3 hashtags
[PASS] word_ban       word_ban: 0 banned word(s) in out/2026-12-22 and the docket
[PASS] copy_sync      copy_sync_check: PASS -- 66 authored slide strings all present in the render; alaskaaihq.com on every slide; no banned slide string; no curl
[PASS] aggregate      aggregate_check: PASS -- 16 aggregate assertion(s) detected, 16 declared -> out/2026-12-22/aggregate_report.json
[PASS] plan_drift     plan_drift_check: PASS -- 19 claims indexed, 0 declared counts checked, 6 body quote(s) checked, 0 11a region set(s) checked, 0 drift(s)
[WARN] tonal_arc      peak: the plan puts it on 06, and 06 measures L* 86.4, 7th of 9 by lightness; 08 holds that place at L* 94.1. Re-key 06 or say in the reconc
[PASS] bespoke        bespoke_check: PASS -- 9 slides, median pairwise art similarity 0.089 (fail at 0.60), max pair 0.366, drawn share 62% (92 drawn vs 56 blocky
[PASS] scanner_sync   the live scan page still matches the routine contract
[PASS] ledger_guard   LEDGER GUARD: PASS, 8 cron-written file(s) untouched
[PASS] freshness      lead nmfs-hilcorp-ringed-seal-drone-itr, primary event 0 day(s) old; 0 rejected
[PASS] docket_dates   docket dates clean at 2026-12-24: 434 assertions over 6 fixtures and 48 ledger items
[PASS] gas_watch      142 day(s) on record, 128 verified, no gaps, latest 2026-12-24, EIA through 202609 over 132 months, model misses by 6.82%
[PASS] gas_watch_live PASS, checked 2026-12-24T16:02:56Z
[PASS] cron_health    9 scheduled workflows audited at 2026-12-24T16:01:19.296854Z
[PASS] site_fresh     OK: docs/ is exactly a fresh build at --date 2026-12-24 (527 generated files)
[PASS] assemble       9 slides, pdf vector 3.36 MB, 9 thumbs, sources verified
[PASS] score          8.01 / 10 vs threshold 8.0, scorer says passes=True
[PASS] ship_gate      scored 8.01 against a threshold of 8.00; craft floor closed, one craft cycle ran on frames [6, 1, 3, 8] (art 6 -> 6)
[PASS] artifacts      every named artifact present, JSON parses, 9 slides valid
>> 0 FAIL row(s). Paste this block verbatim into the run record.
```



AFTER PIXEL ROUND 2 (build notes): 01 the near stake moved closer (z -8) with sawn grain and rime, so the lower third holds its long shadow. 06 the pickup is yawed about 17 degrees with doors swung 41 degrees. 08 the hollows are shallow pressed bowls close to snow value and the uncast wind drift is gone. 09 the stake carries grain, rime and a foot drift, the drone is larger, the snow relief is stronger and a soft shade sits under the type. 03, 05, 07, 08 share a rebuilt snow relief with a steep lee face on every ridge.

AFTER SCORING CYCLE 1 (repair notes): 06 the pickup is rebuilt as one bevelled side profile (hood, raked screen, cab, open bed, wheel arches, underbody), moved nearer (z -24), driver door open. 01 the drone is larger and the near stake's shadow is wider. 03 the pickup's shadow starts at its footprint. 04 the headline breaks before 'is'. Body type is 30 px or larger on 04, 05, 07 and 08.

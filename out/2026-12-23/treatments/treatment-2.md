# Treatment 2: THE ROUND-TRIP PING
### Director's lens: cinematographer. One continuous water column, one sonar ping, and the camera rides it down to the Gulf of Alaska floor and back up.

---

## 1. Thesis

A deep learning model now reads Gulf of Alaska seabed type from acoustic survey echoes at about 12 percent error (C02). The surprise is how little sound it needs: two frequencies did as well as five (C07, C08). The honest limit is rock, at about 78 percent precision against 94 for sand and mud (C03, C04).

Position taken: the news isn't "AI maps the seafloor." The news is that a usable habitat map came out of sound that surveys already send down, from a leaner instrument than the full model, and the place it still struggles is the hard ground.

---

## 2. Arc (9 slides)

The motif is a single gold ping. It leaves the transducer on 01, reaches the floor on 05 and is back at the hull on 09. Its round trip is the deck's progress bar, so every open loop is literal as well as editorial.

| # | Beat | On-slide copy (draft, gate-clean) | Claims | Open loop out |
|---|---|---|---|---|
| 01 | **COVER: the ping leaves** | Headline: "About 12 percent error. AI reads the Gulf seafloor by echo." (11 words, opens on the number) | C02 | Where is the ping going, and what will it hear? |
| 02 | **DELIVERS: what happened** | H: "A seabed map, heard not seen." B: "On December 22nd NOAA Fisheries' Alaska Fisheries Science Center described a deep learning model that reads seabed type from acoustic survey echoes. Sand, mud, gravel and rock, at about 12 percent error. The study maps habitat finer than 30 meters." Mono tag: "EACH PING CARRIES FIVE TONES" | C01, C02, C09 | Five tones? |
| 03 | **THE INSTRUMENT** | H: "Five tones, 18 to 200 kHz." B: "The study's full model listened on five sonar frequencies, 18, 38, 70, 120 and 200 kHz. Karuna Agarwal, Christopher Rooper and Kresimir Williams published it February 19th in Limnology and Oceanography Methods." Mono tag: "THEN THEY MUTED THREE" | C07, C06 | What happens with three silenced? |
| 04 | **THE TURN** | H: "Two tones. Same map." B: "A reduced model kept only 38 and 120 kHz. Both versions landed at about 12 percent error in seabed composition. That lowers the bar for what a survey has to carry." | C07, C08 | The ping is about to land. What does it find? |
| 05 | **BREATHER: impact** (declared `data-breather`) | Display: "Sand. Mud. Gravel. Rock." Mono: "WHAT THE ECHO SAYS IS DOWN THERE" | NOAA's own four words (C01 source) | How often is the echo right? |
| 06 | **KEEPABLE DATA: precision** | H: "Rock is where it squints." Grid labels: "SAND AND MUD 94 / 100" and "BEDROCK 78 / 100". B: "Of every 100 spots the model calls sand or mud, about 94 are. Of every 100 it calls bedrock, about 78 are. Map cells run finer than 30 meters." | C03, C04, C09 | Would it say the same thing next year? |
| 07 | **ECHO RETURNING: repeatability** | H: "Two survey years, one answer." B: "Compared across different survey years at similar locations, the results agreed 95 percent of the time. A habitat map has to pass that test before anyone plans around it." | C10 | What did it run on? |
| 08 | **SYNTHESIS: back at the hull** | H: "Twenty cloud computers did the listening." B: "The team processed the acoustic data on twenty virtual computers. The result is a Gulf of Alaska habitat map read from survey echoes, about 12 percent error, from two tones or five." | C05, C02, C08 | (Resolves) The ping is home. |
| 09 | **CLOSE: single ask** | "Which Alaska survey archive should a model listen to next?" plus the wordmark | none | (End) The debate question |

Cadence:
- Hook, then delivery, then mechanism, turn, breather, data, proof, synthesis and close. That is CAROUSEL_CRAFT's nine-beat rhythm.
- Content slides run 30 to 45 words. The breather runs 10 words and the cover 11.
- No colons, no dashes, no "And" or "But" openers, no first person, no banned words. Dates are ordinal and carry no year.
- The 18 to 200 kHz figure appears only as C07, the paper. The NOAA page version stays dead.
- Every slide carries the site fixture, the NN / 09 counter and the wordmark. No slide carries a source note.

---

## 3. Visual concept

**Hero structure: NEW, THE ROUND-TRIP PING.**
- One 3D water column in the Gulf of Alaska at polar-season night, two days past solstice.
- At the top is a survey vessel's dark keel against a barely lit surface ceiling. Five thin sonar beams drop from a drop-keel transducer pod, one per frequency, side by side, never nested, so no beam-width physics is implied.
- At the bottom is an illustrative seafloor in four NOAA substrates, each a real material:
  - sand: rippled, domain-warped normals
  - mud: smooth, low roughness, dark
  - gravel: instanced low-poly pebbles
  - rock: displaced outcrops with lit arrises
- Every slide is one camera position on that single scene. The ping, a gold spherical-shell slice, is the one glowing path per frame.

**Atmosphere: NEW, ECHO-LIT BLACKWATER.**
- No sun, no sky and no transmitted daylight.
- The beams carry a faint additive glow with interference-ring wavefronts (#13, adapted). This is the beam's own light, not light through the water.
- Where the ping lands it throws a lit pool onto the floor. Doctrine says light the ground first, and the pool also gives contacts something to darken.
- A sparse marine-snow particle drift (#14) is lit only inside the beams and blurred by depth of field into bokeh (#101 discs). Every text rect is in its `avoid` list.
- Outside the beams the water is near-uniform dark navy with exp2 fog in the water's own hue. That emptiness is the quiet field every text block sits on.
- This is the direct attack on busy art under text: the type lives in open water, where the scene is calm by physics, not by a scrim.

**Depth stack, six cues:**
- akthree PBR (#87) for hull, pod and floor, with a designed AK3D column-march fallback (#140).
- Fog in the water hue.
- Depth-pass focus pull with a focal region (#99) on the floor or beam.
- Occlusion: the keel over the surface ceiling, beams over the floor.
- A scale gradient in the pebbles and particles.
- One key: the ping pool, with two-part shadows on gravel and rock.
- Film grade via AKPOST at the end. Gold goes on after the grade with `holdInk`.

**Line voice: Instrument/Editorial.**
- #80 neon triple layer for the ping, the one glowing path per slide.
- #84 instrument corner readouts.
- #68 pathLength dash symmetry and #67 phantom dashes for muted beams and "wrong" cells.
- #69 round-cap dot leaders.

**Palette family: NEW, BLACKWATER AND SEDIMENT.**

| Role | Hex anchors |
|---|---|
| Water | surface ceiling #0D2038, mid-column #071526, abyss #030A12 |
| Beam glow | #5AC8F0 at 4 to 10 percent alpha |
| Ping (the only saturated accent) | gold #FFC72C, halo #FFDA6E |
| Sediments, saturated only at the floor | sand #CDB688, mud #5E5A4A, gravel #8C877C, rock #36424A, rock lit edge #6F7E86 |
| Type | snow #F4F8FF |
| Phantoms and fixtures | #46545F |

**Type pairing: NEW, Fraunces + Archivo + JetBrains Mono 500.** This sits at type temperature 3.
- **Display:** Fraunces, opsz 144, wght 560, SOFT 100, WONK 0. Warm and rounded, the human voice in cold water. Cover 132 to 150 px, headlines 72 to 96 px, tracking -2 percent.
- **Body:** Archivo, wdth 92, wght 400 (light on dark drops a notch), 34 px, leading 1.36, about 36-character measure.
- **Telemetry:** JetBrains Mono 500, 20 to 22 px, tracked +10 percent. Used for the counter, the ping-state readout, kHz labels and grid labels.

Fraunces + Manrope and Instrument Serif + Bricolage are both avoided.

---

## 4. Continuity system

**Three devices: camera move, motif evolution and palette arc.** Neither of the last two decks' devices is used. There is no leaf lift state, and no chart camera, edge-tease or locator inset.

**Camera path.** One scene module and one seed, from the run date. World units are illustrative and never printed. The transducer sits at (0, 0, 0) and the floor plane at y = -100.

| # | Camera position | Looks at | Lens | Frame |
|---|---|---|---|---|
| 01 | (8, -5, 12) | (0, -100, 0) | fov 70 | Wide drama down the beams. Keel cut by the top edge, beams in the right third, floor a fogged glow in the lower band. |
| 02 | (16, -30, 20) | (0, -45, 0) | fov 55 | Alongside the column mid-water. Beams cross the frame on a diagonal from upper right. |
| 03 | (2, -38, 3) | straight down | fov 58 | Looking down the column, the five beam footprints spread across the floor glow below. |
| 04 | same axis, (2, -62, 3) | straight down | fov 58 | Three beams turn to phantom dashes, two stay lit. |
| 05 | (26, -95, 32) | the impact point | fov 52 | Low horizon at 25 percent from the bottom, monumental. The ping flattens across the floor. |
| 06 | orthographic, pitched 70 degrees | the floor | parallel | Parallel projection for data honesty. The floor's far edge dissolves into fog at the top of the frame. |
| 07 | (-18, -58, 22) | upward, along the return | fov 55 | The floor and its 100-cell patch recede below. |
| 08 | (10, -14, 16) | up at the hull | fov 60 | Twenty return threads converge on the pod. |
| 09 | (34, -3, 44) | the whole column | fov 50 | Pull-back. Hull small, beams hairline, the floor a faint lit pool far below. |

**Motif: the ping, state per slide.**
1. 01, Leaving: a thin gold arc just off the pod. Readout "PING OUTBOUND".
2. 02, Mid-column: the arc spans all five beams.
3. 03, Lower: it crosses five labeled beams (18, 38, 70, 120, 200 kHz).
4. 04, Near the floor: the arc is lit only where it crosses 38 and 120 and dashed phantom across the other three.
5. 05, Impact: the arc flattens into a ring on the floor and lights the pool. Readout "AT THE FLOOR".
6. 06, Plan view: the gold ring spreads across the floor, ringing the two precision grids, which are not gold.
7. 07, Return: a narrower arc starts upward. Readout "ECHO RETURNING".
8. 08, Splitting: the return divides into 20 gold threads up to the pod.
9. 09, Home: the threads close into the four-point Polaris star on the transducer. Readout "HOME".

**Palette arc.**
- Navy surface (01 and 02).
- Deepening to abyss (03 and 04).
- Sediment warmth peaks at the floor (05 and 06).
- Cooling back up the column (07 and 08).
- Navy plus gold Polaris at the close (09).

On the contact sheet this reads as a V-shaped dive, light to dark to warm and back.

**Screen anchors keep it from reading as nine underwater pictures.**
- The ping is always the brightest object in the frame.
- The counter and readout share one corner, top right.
- On every column frame the beams hold the right third, so the type column on the left never moves.

---

## 5. Data-in-art mappings

| Claim | Number | Visual parameter |
|---|---|---|
| C07 | five frequencies, 18, 38, 70, 120, 200 kHz | Five beams, each labeled in mono at its root. Beam count is 5 on 01 to 03. |
| C07, C08 | reduced model, 38 and 120 kHz, same error | On 04 the lit beam count drops to 2, exactly 38 and 120, and the other three go phantom (#67 `30 5 6 5 6 5`). The ping's error fringe (next row) keeps the same width before and after, so "same error" is drawn, not just said. |
| C02, C08 | about 12 percent error in composition | The ping carries a soft uncertainty fringe: a second, fainter arc trailing at 0.12 of the ping's lead distance. On 06 each grid cell's composition bar carries a ghost overhang 12 percent of its length. This is composition error drawn as composition, never "12 of 100 cells wrong". |
| C03 | 94 percent precision, sand and mud | 10 x 10 grid: 94 solid snow cells, 6 dashed phantom cells (blue-noise placed, seeded). Flat 2D in the dossier, parallel to the frame. |
| C04 | 78 percent precision, bedrock | Second 10 x 10 grid: 78 solid, 22 phantom. Same cell size, same scale, side by side. |
| C09 | map cells finer than 30 m | On 06 the floor resolves into a mosaic, and the scale bar reads "30 m" against one cell edge (drawn just under 30). On 05 the floor mosaic is faint under the materials at the same cell size. |
| C10 | 95 percent agreement across survey years | On 07 a 100-cell patch on the receding floor: 95 cells show two overlaid "year" outlines that coincide, 5 show offset dashed outlines. |
| C05 | twenty virtual computers | On 08 the return echo splits into exactly 20 gold threads. |
| C01 | December 22nd | Copy only, 02. |
| C06 | February 19th, authors, journal | Copy only, 03. |

None of the cell positions, substrate layout or floor geometry claims a real location. Slides 05 and 06 carry a small mono line "ILLUSTRATIVE SEABED" (data-decorative), which is honest and is not a source note.

---

## 6. Why Alaskans will swipe it to the end

- **The loop is physical.** A reader who sees a ping leave on the cover wants to see it land, and once it lands wants it back. The readout gives a reason to swipe that copy alone can't fake.
- **Slide 04 rewards the swipe with an argument.** "Two tones. Same map." is counterintuitive, and fisheries and survey people on this audience list will want to argue about it.
- **Slide 06 is the save.** Two clean grids, 94 against 78, with "Rock is where it squints" says exactly where the tool is weak. NPFMC watchers, trawl and habitat people, UAF and AFSC researchers will screenshot it.
- **The close asks something an Alaskan can answer from experience.** Which archive next? It doesn't ask for a like.
- **Honest risk:** this is Christmas week and a science story with no dollar figure or deadline. The deck is betting on curiosity and craft, not stakes.

---

## 7. Feasibility notes

**Busy art under text (the run weakness).**
- Every text block sits in open water outside the beams, where the scene is fog in one hue.
- Particles take every measured text rect in `avoid`, and the beams are routed into the right third at plan time.
- The dossier names each quiet field by address:
  - 01 to 04, 07, 08: left column, x 80 to 600.
  - 05: upper-left water above the low horizon.
  - 06: the top band, where the far floor dissolves into fog.
  - 09: centre-left water.
- No scrims. If a WARN appears, the fix is to move the beam or fog, not to add a plate.

**Lower third composed.**
- On 01 to 04 and 07 to 09 the lower band is the fogged floor with the ping-lit pool: real modeled tone, not void.
- On 05 and 06 the floor fills it.
- Breather 05 is declared.

**Volumetric beams.**
- Additive planes with fog off, per #127, or the fog paints rectangles.
- Glow alpha capped at 0.10.
- Interference rings at a fine pitch, so they read as wavefronts, not a target.

**Gold drift.**
- The ping, its fringe, the threads and the Polaris are drawn after `AKPOST.grade`, with `holdInk` on anything inside the render.

**Substrates at thumb size.**
- Sand ripples read as ripples only at 100 percent, so value carries the distinction too: sand light, mud dark, gravel mid and speckled, rock dark with lit edges.
- Weld before displace (#128) on any rock sphere geometry.

**Seams.** The floor shading samples a C1 field (`AKPOST.field`), never bilinear.

**Contacts.** Pebbles and outcrops cast into the ping pool, and the pool is lit before the cast. Probe with `contact_probe.py` after every camera change.

**Render cost.**
- One shared scene module, for example `assets/js/akping.js`, with a camera table.
- About 11 s per depth-of-field frame. Nine frames is within budget.
- Slide 06's orthographic camera skips depth of field.
- Fallback for `webglOK()===false`: AK3D column-march floor plus 2D beams.

**Leaders.** The kHz labels and the "30 m" scale bar are declared in `__akLeaders` and end on beam roots and cell edges.

**Geography.**
- The only place names are "Gulf of Alaska" and the coordinates footer.
- Both must come from `assets/geo/ak-gazetteer.json`. If "Gulf of Alaska" isn't an entry, the footer falls back to the nearest gazetteer place, such as Kodiak.
- No map is drawn, so `geo_check` exposure is minimal.

**Copy gate.**
- Slide 04's last sentence and slide 07's second sentence are analysis, not claims. The scorer may ask for softer wording, and both have short fallbacks ready:
  - 04: "Two tones were enough."
  - 07: "The answer held across years."

---

## 8. Self-critique

1. **A vertical dive told through horizontal swipes.** The camera descends while the thumb moves sideways, so the contact sheet risks reading as nine dark underwater stills rather than one shot. The screen anchors (ping as brightest object, fixed beam third, one readout corner) are the defence, but they are untested. Combined with density 2 and a mostly empty water column, a critic may call slides 02, 03 and 07 near-empty.
2. **Alaska authenticity is thin and the floor is invented.** The seabed is illustrative and labeled that way, which is honest but takes away the place. There is no coastline, no Kodiak shelf and no real bathymetry, so "Gulf of Alaska" lives in the type, not the picture. The 12 percent composition-error fringe is also an abstraction many readers won't decode without the copy. If the showrunner wants geography carried by the art, the fix is a real Gulf DEM under the floor on 05 and 06. That costs a gazetteer and geo_check pass, and raises the risk of implying the substrate pattern sits at real coordinates.

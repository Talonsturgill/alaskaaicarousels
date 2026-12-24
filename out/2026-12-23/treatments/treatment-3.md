# Treatment 3: THE RUNNING ECHOGRAM
### No.141, field-documentarian lens. The survey as it happened, the instruments and the record, honest to what was measured.

---

## 1. Thesis

A seabed map is only as useful as its stated error, and this one states it: lean on the model when it calls sand and mud (about 94 percent, C03), treat its rock calls as leads to check (about 78 percent, C04), and judge it by its 12 percent (C02), not by the word "AI".

The position: the news is not that a machine can read the seafloor. The news is that this machine reports where it reads badly, and Alaskans should use the map that way.

---

## 2. Arc (9 slides, counter `NN / 09`)

The whole deck sits on one display strip. It is a running echogram recorded across all nine frames: the water column above, the seabed return as a strong rust band, and below it the model's composition ribbon (the deck's own drawing of what the model calls). Text never enters the strip. On body slides the strip lives in a fixed band at y 820 to 1130. Copy sits in the console field above it (y 150 to 760), which is quiet by construction.

| # | Beat | On-slide copy (draft, no colons, no dashes) | Claim ids | Open loop it leaves |
|---|---|---|---|---|
| 01 | **COVER. The error bar first** | Display: **About 12% error.** Sub: **NOAA's AI reads the Gulf seabed by sound.** (11 words) | C02, C01 | 12 percent of what? And where is it wrong? |
| 02 | **Payoff. What the machine does** | Head: "A deep learning model that reads the seafloor by its echo." Body: "NOAA Fisheries says the maps show the seafloor's shape and type (sand, mud, gravel and rock) across the Gulf of Alaska with about 12 percent error. The feature ran December 22nd." Loop line (mono): "That 12 percent is an average." | C01, C02, C06 | An average hides where it's sure. |
| 03 | **The split** | Head: "Sure on sand and mud. Less sure on rock." Body: "When it called sand or mud, it was right about 94 percent of the time. When it called bedrock, about 78 percent." Loop: "Is that real ground or noise? Survey it again." | C03, C04 | Would a second pass agree? |
| 04 | **Repeatability** | Head: "Different years, same answer, 95 percent of the time." Body: "The study compared results from different survey years at similar locations. They agreed 95 percent of the time, which is what a map of real ground should do." Loop: "The bigger surprise was the hardware." | C10 | What about the hardware? |
| 05 | **Five versus two** | Head: "Five frequencies or two. Same error." Body: "The full model listened at five frequencies, 18, 38, 70, 120 and 200 kHz. A reduced model used only 38 and 120 kHz. Both landed near 12 percent error." Loop: "Fewer inputs, same map. How fine is it?" | C07, C08 | How fine is the map? |
| 06 | **BREATHER (declared, `data-breather`)** | "Habitat maps of the Gulf of Alaska, every cell finer than 30 meters." (12 words) | C09 | So what exactly was measured? |
| 07 | **KEEPABLE. The Survey Log** | Title "What was measured." Nine ruled rows, MEASURED / VALUE. Map error, about 12 percent (C02, C08). Sand and mud calls, about 94 percent right (C03). Bedrock calls, about 78 percent right (C04). Year to year agreement, 95 percent (C10). Map cell, under 30 m (C09). Frequencies, 5 or 2, same error (C07, C08). Compute, twenty cloud virtual computers (C05). Study, Agarwal, Rooper and Williams, Limnology and Oceanography Methods, February 19th (C06). NOAA feature, December 22nd (C01). | C01 to C10 | Fine, so how should anyone use it? |
| 08 | **Synthesis. The position** | Head: "Read it like any survey." Body: "Lean on the sand and mud calls. Treat a rock call as a lead to check. A map that tells you where it is weak is worth more than one that claims to be right everywhere." | C03, C04 (opinion framed on them) | Where would it change a decision? |
| 09 | **CLOSE. One ask** | "Where in Alaska would a seafloor map with known error change a decision first?" Wordmark, Polaris, site. | none | none (the comment thread) |

Grammar check. The cover pays off in 11 words and opens on the hard number. Slide 02 delivers the what, the who and the when with no agenda. 06 is the declared breather. 07 is the save object. 09 carries one ask only, a debate question. Content slides run 30 to 48 words, the log counts as labels, and no slide carries a source note.

---

## 3. Visual concept

**Hero structure: THE RUNNING ECHOGRAM** (NEW). One survey record runs across the deck as a lit display strip set into a matte black console, and every slide shows the next stretch of the record. Inside the strip the water column is near empty: sparse seeded backscatter speckle, a few small fish marks, density held low on purpose. The seabed return is the one heavy mark, a 14 to 22 px rust band with its typical second-echo ghost faint below it. Under the return sits the **composition ribbon**, the model's call drawn as a thin stacked bar per ping column. Substrate is coded by **material hatching, not colour** (technique 65): sand and mud as fine stipple, gravel as coarse round dots, rock as dense 45/135 crosshatch, all in snow at low alpha. That keeps the strip from turning into a rainbow.

**Atmosphere: SOUNDER SPILL** (NEW). The room is a blacked-out dry lab, and the record's own emission is the only key light. It spills upward off the strip's top bezel onto the console as a soft OKLCH falloff, so the ground under the strip is lit and the upper console fades to near black where the type sits. There is no sky, no twilight, no transmitted light and no daylight. It diverges from 138, 139 and 140.

**Depth:** a cover-only block diagram. The 01 strip is the front face of a cabinet-oblique water-column block. Its top and back carry the seabed continuing into depth as plan-oblique relief (technique 150) from the committed Gulf bathymetry along a transect south of Kodiak Island. Depth cues: occlusion (the block's lid over its back edge), atmospheric fade of the water column toward deep navy with depth, the bezel's occlusion seam, emissive spill as the lit ground, and one sharp focal plane at the front face. Body slides then show the face orthographically, the record seen straight on.

**Line voice:** Instrument/Editorial (68, 69, 74, 84) on every slide. pathLength dash symmetry for phantom marks, round-cap dot leaders, balloon numerals on 02's anatomy, and corner telemetry readouts (`PING 0412 · DEPTH 148 M` style, decorative). Never mixed with drafting or hand-ink.

**Palette family: ECHOGRAM BACKSCATTER ON DRY-LAB BLACK** (NEW).
- Console: #050A12 (base), #0B1624 (bezel), #13233A (lit console under the spill).
- Backscatter ramp, weak to strong: #0E2A4F, #1C5D8A, #5AC8F0 (aurora ice), #3CE6B4 (aurora green), #C9D86A, #E0863A, #9E3B24 (bottom return rust).
- The ramp deliberately **skips pure yellow**, so #FFC72C belongs only to the ping cursor and the Polaris.
- Type and fixtures: snow #F4F8FF, mono labels #8FA3B5, site #46545F.

**Type:** Fraunces display (opsz 144, wght 560, SOFT 60, WONK 0) for the warmth the dial asks for (type_temperature 3); Archivo body (wdth 92, wght 420, 34 to 38 px); JetBrains Mono 500 for instrument labels (tracked +10 percent, small caps, tabular nums). This is not the 139 pairing (Fraunces + Manrope) and not 140's.

**Hook archetype: THE ERROR BAR FIRST** (NEW). The deck leads with its weakness as the headline. That is distinct from shrink to zero, sentence and raw material, and measured hole.

---

## 4. Continuity system (two devices, neither used in 139 or 140)

**A. Panorama spine.** The strip is one master record nine frames wide. Ping column, speckle and bottom profile are pure functions of `globalX = (slide-1)*1080 + localX`, so the return band seams exactly at every cut. The strip is the only thing that crosses a cut, and no text sits on a cut.

On 06 and 07 the strip narrows to a 90 px trace along the bottom band (y 1150 to 1240), so the record visibly keeps running under the breather and the log. On 08 it pulls back to a full-record overview (all nine stretches compressed into one frame). No edge-tease element and no locator inset.

**B. Motif evolution: the gold ping cursor.** It is the only #FFC72C mark on every slide, drawn after the grade or held with `AKPOST.holdInk`. It changes **shape**, not brightness:

| Slide | Cursor state |
|---|---|
| 01 | One gold vertical ping line from surface to bottom, with a bright return blip where it meets the rust band |
| 02 | The line sprouts three dot-leaders to the water column, the seabed echo and the composition ribbon (balloon numerals 1 to 3) |
| 03 | Forks into two cursors at two pings, one over a stipple (sand/mud) call and one over a crosshatch (rock) call, each hanging a 10x10 dot grid |
| 04 | Doubles vertically. Two stacked strips (year A, year B), the cursor a linked pair of lines with a bridge |
| 05 | Becomes five short ticks across five channel strips. Three are hollow, two solid |
| 06 | Lifts off the trace as a single gold square (the 30 m cell) at the end of a zoom leader on the map |
| 07 | A gold ruled underline on the log's first row (the 12 percent) |
| 08 | Sits at the far right of the overview. Its eight earlier positions are left as faint snow ghost ticks, the record so far |
| 09 | The ping line shortens and resolves into the four-point Polaris at the strip's end |

---

## 5. Data-in-art mappings

| Claim | Visual parameter |
|---|---|
| **C02, C08** (about 12 percent error in compositions) | The composition ribbon carries a phantom error halo whose thickness is **12 percent of the ribbon's height** on every slide where the ribbon shows. On 05 the two result bars (five-frequency, two-frequency) are drawn at identical 12-unit length on one printed scale. The mapping follows "error in compositions" literally: a band around a composition bar, not a share of the seafloor marked wrong. |
| **C03** (about 94 percent precision, sand and mud) | 03, left grid. 100 dots, **94 solid, 6 hollow**, declared in `__akAssert`. |
| **C04** (about 78 percent precision, bedrock) | 03, right grid. **78 solid, 22 hollow**. Same dot size, same pitch. |
| **C10** (95 percent agreement) | 04. 100 aligned ribbon segments across the year A and year B strips. **95 joined by fine vertical agreement ticks**, 5 marked with an open mismatch notch (snow, never gold). |
| **C07** (5 frequencies, 18 to 200 kHz; reduced 38 and 120) | 05. Five channel strips labelled 18, 38, 70, 120, 200 kHz, **vertical position set by log10(kHz)** on one printed axis. Only the 38 and 120 strips are lit with the backscatter ramp; 18, 70 and 200 drop to slate #2A3644. |
| **C09** (under 30 m) | 06. The magnified swatch's grid cell is drawn at **30 m on a printed scale bar**, and the gold square is one cell. |
| **C05** (twenty virtual computers) | 07. A row of **20 identical small mono blocks** beside the compute row (ISOTYPE, same size, no enlargement). |
| Bottom profile | Depth values along the strip come from real bathymetry along a gazetteer-anchored transect, with a mono depth scale on the bezel. Decorative context, not a claim, and marked as such. |

Honesty label: substrate calls in the strip are illustrative. 02 carries one mono bezel line, "ILLUSTRATIVE RECORD", and the dossier marks every class segment `data-decorative`. The lens demands that the deck not pass its drawing off as the survey's data.

---

## 6. Why Alaskans will swipe it to the end

- **Many of them know this picture.** A large share of this audience has stood in a wheelhouse watching a sounder paint the bottom: Kodiak and Cordova fleets, processors, NPFMC watchers, agency staff. A cover that looks like their own instrument stops the thumb faster than a glowing brain would, and it signals early that the deck is about the record, not the hype.
- **The cover breaks the AI-news habit.** It leads with the error, which reads contrarian on LinkedIn and asks to be checked. The 12 percent opens a loop the 94 and 78 split pays off on slide 03, and that split comes with a usable rule (trust sand, check rock). A busy reader can repeat that rule at a meeting.
- **05 is a real surprise.** Two frequencies did as well as five. Every loop up to there is genuine: average to split, split to "is it noise", noise to repeatability, repeatability to hardware.
- **07 is worth saving.** It is the one-card summary a staffer or researcher wants on file: every measured number, the authors, the journal, the date.
- **The close asks for their knowledge, not a like.** People who work the Gulf have strong views on where such a map would change a decision, and the question asks for exactly that.

---

## 7. Feasibility notes

- **Busy art under text, attacked by construction.** Copy never overlaps the strip; the strip has a fixed address and the type field is plain console. Per-slide quiet fields for the dossier: 01 at x 80 to 1000, y 140 to 620; body slides at x 80 to 960, y 150 to 760; 07's log on its own opaque card (#0B1624, 2 px lit top edge) with the trace below it. Water-column speckle density stays capped low (about 0.4 percent pixel coverage) so even the strip reads calm at thumb.
- **The bottom third is composed.** The strip fills it on every slide, and the 06 and 07 trace keeps it composed on the light slides. frame_balance should pass without help.
- **Cover in Canvas 2D, not GPU.** The block diagram uses plan-oblique relief (technique 150) with coast-feathered lift and cubic DEM sampling (technique 103, `sampleCubic`), so there is no WebGL fallback to design and no black-frame risk. If the Gulf bathymetry asset can't be loaded (check the akglass Terrarium DEM's extent at plan time), fall back to a seeded C1 profile through `AKPOST.field`. The bezel label then switches to "SCHEMATIC PROFILE" and the depth scale is removed.
- **Seams.** Every strip function takes global x, and speckle uses a seeded hash of (globalX, y), never per-slide RNG. Verify with a contact-sheet seam diff before critics.
- **Lines.** Constant-alpha lines are one `stroke()` (technique 126, no beads). Hatching and speckle go on an offscreen layer composited once.
- **Gold.** Drawn after `AKPOST.grade`. No yellow in the ramp, so no gold leaks.
- **Grain.** A DOM layer via `AK.grainOn` (instinct 2).
- **Counts.** Dot grids, agreement ticks and compute blocks are SVG, with the counts declared in `__akAssert` so critics verify 94, 78, 95 and 20 from the render.
- **Map (06).** d3 canonical conic (parallels 55/65, rotate 154). Labels only "Gulf of Alaska", "Kodiak Island" and "Cordova", all present in `assets/geo/ak-gazetteer.json`. `geo_check.py` runs on the slide. No survey tracks or study extent are drawn, because no claim gives them.
- **Copy hazards found.** No colons anywhere (brand rule). "about" is kept on 12, 94 and 78 because the sources say it. "February 19th" and "December 22nd" carry no year. The killed five-class list is never printed. The 18 to 200 kHz range is attributed to the study (C07), not to NOAA.
- **Lines not used.** The NOAA page's "real time" line and "twenty" as a speed claim are in notes only, so neither appears. "Old sonar" and "fisheries survey" appear nowhere, because no claim supports them. Slide copy says "acoustic" and "by sound".

---

## 8. Self-critique

1. **A documentarian deck built on an illustrative record.** The lens promises "honest to what was measured", but the echogram and its class calls are the studio's drawing, not the survey's data. Only the bottom profile, if the DEM loads, is real. One bezel label and decorative markup are an honest fix but a thin one. A sharp reader may still feel the picture is wearing the authority of an instrument it doesn't have. A showrunner could reasonably strip the composition ribbon down to hatching with no implied locations.

2. **The middle runs on a single chassis and 06 is the softest beat.** Nine frames of the same strip band risk reading as one picture repeated. The cursor's shape changes and the 04 and 05 multi-strip layouts carry the variety, which is a lot to ask of a small gold line. The 06 breather (a Gulf map zooming to a 30 m cell) adds a register change but also a zoom leader and swatch that could crowd a rest frame. It may need to be cut to the map plus the one gold square. Also, mapping C02 as a 12 percent-of-height halo is a reasonable reading of "error in compositions", not the paper's own definition. The critic should check that it never reads as "12 percent of the seafloor is wrong".

# Treatment 3: editorial-essayist. "THE GROUND KEEPS A RECORD"

Carousel No.144. Lead: fairbanks-permafrost-seismic (C01 to C06), with C07 as labelled background only. Seven slides. The lens, in one line: the essay is set in warm, large type, and under it lies one restrained, fully modelled still life. A nickel-silver protractor rests on a long strip of record paper on snow-covered Interior muskeg, and the light runs through the four hours of a solstice day.

---

## 1. Thesis

The news near Fairbanks is a running instrument more than a permafrost finding. For about 15 months an array listened to the ground's own hum and heard it swing by about 0.12 radians through thaw and refreeze. It keeps listening until September 2027. The honest AI story is that this paper names no machine learning: the group's machine learning so far sits in a February preprint about forests, and this stream has not yet had that treatment in print.

The position: the stream is the asset, and the 0.12 is its first sentence. The deck says plainly what an AI page usually won't, that there is no AI here yet.

PDF title (60 characters or fewer): `0.12 radians. Fairbanks ground, heard through a thaw` (51)

---

## 2. Arc (7 slides; the record is thin, and every frame carries a claim)

Rhythm: hook, delivery, keepable data, honest split, breather, AI line, single ask. The temperature of the deck follows the solstice day: dawn rose on 01, the brightest noon on 05, dusk on 06, night on 07.

| # | Beat | Copy (draft for the copywriter; every figure carries its claim-id) | Open loop it plants |
|---|---|---|---|
| 01 | HOOK, THE ANGLE FIRST | Kicker `NEAR FAIRBANKS`. Display `0.12 radians.` Deck line `How far the ground's hum swung as Fairbanks thawed.` (C03). The cover is 11 words before the kicker and 13 with it. | "Whose hum? Who was listening?" |
| 02 | DELIVERY, the instrument | Headline `An array near Fairbanks listened to the ground for 15 months.` (C02). Body `No blast and no drill, just the ground's constant background hum, recorded without a break. The paper came out December 20th in the Journal of Vibration and Acoustics. Two of its 11 authors work at UAF's EWHALE Lab.` (C02, C01, C06; 41 words). The fact-checker must sign "no blast and no drill" as a fair gloss of "ambient", or it is cut. | "So what did it hear?" |
| 03 | KEEPABLE DATA, the swing | Headline `Up through the spring thaw. Back down through the autumn refreeze.` Body `The geometric phase, an angle computed from the waves, rose and fell by about 0.12 radians. It's an angle in the signal, not a tilt in the ground.` (C03; 31 words). Dial labels `RISES WITH SPRING THAW`, `FALLS WITH AUTUMN REFREEZE`, `0.12 RADIANS` (C03). `ABOUT 7 DEGREES` prints only if the fact-checker signs the conversion (0.12 x 57.2958 = 6.88). | "Was all of that the ground?" |
| 04 | THE HONEST SPLIT | Headline `The authors attribute about 0.06 radians to where the noise came from.` Body `Noise sources shift direction with the seasons, and the authors put about 0.06 radians down to that. They point to changes in the ground itself as the larger cause.` (C04; 31 words). Guard label `TWO FIGURES FROM THE PAPER, NOT ONE SPLIT` [design]. | "Is it finished?" |
| 05 | BREATHER (`data-breather`) | `Still listening.` / `The network is set to run until September 2027.` (C05; 11 words) | "Then where is the AI?" |
| 06 | THE AI LINE | Headline `This paper names no machine learning. A February preprint does.` Body `Posted February 10th by overlapping authors and not peer reviewed, it sorted forest cover from Alaska seismic noise at 86 percent accuracy. Forests, not thaw. Whether anyone points those tools at this record is still open.` (C07, background; about 40 words). | "Who should read it?" |
| 07 | SINGLE ASK | `Who in Alaska should be reading this record before September 2027?` (C05). Wordmark, Polaris, site fixture. No source note. | Answered by the reader |

Constraints the copy respects:
- C04 always reads "the authors attribute" or "put down to", never a flat fact.
- 0.06 is never printed or drawn as a share of 0.12.
- C07 never sits on the dial or the strip. It is never called a permafrost result, and the words "preprint" and "not peer reviewed" both appear on the slide.
- No local stake is invented: no roads, no foundations, no money.
- No colons, no dashes, ordinal dates without the year, and none of the banned words.

---

## 3. Visual concept

**Hero structure (NEW): THE PROTRACTOR ON THE RECORD.** A full-circle nickel-silver drafting protractor with an index arm lies on a long strip of record paper. The strip unspools across the deck over snow-covered black spruce muskeg. The arm is set to the measured angle.

Why a protractor: phase is naturally an angle on a circle. The selection notes asked for "the phase dial swinging through a year". A protractor makes that dial a real, ownable object, so the art never has to draw a borehole, the array's hardware (no verified reference exists) or an AI brain.

**Atmosphere (NEW): NOON TWILIGHT AT THE SOLSTICE.**
- It is four days past the solstice. The sun never clears the spruce line, so the light comes from the sky.
- Apricot sits at the horizon, then rose, then blue overhead. Lit snow tops go pink and lee faces go blue.
- The shadows are soft and short. No cast runs longer than its caster's own height.
- This is the opposite of No.142's hard low sun and No.143's interior lamp.
- The deck light is declared once: a sky lobe at azimuth 200 and elevation 4, a zenith fill, key to fill about 3 to 1.

**Depth technique:**
- akthree PBR (technique 87) on 01, 04 and 05.
- Depth-pass thin-lens focus with a focal region on the strip (99), and exp2 fog in the sky's own hue.
- AKT.contactShadow under everything that meets paper or snow.
- 2D frames use the same geometry from one shared module (below).

**Line voice:** Instrument/Editorial.
- A Scotch rule (70) as the essay's masthead over each kicker.
- Round-cap dot leaders (69).
- pathLength-even dashes (68) for the phantom states.
- Rule terminal: a 4 px dot, used deck-wide.
- This is a different voice from No.143's drafting rail.

**Palette family (NEW): SOLSTICE APRICOT ON SPRUCE NIGHT**

| Role | Hex |
|---|---|
| Night sky and base | #0A1626 |
| Upper twilight | #22385A |
| Twilight rose | #C98A8F |
| Horizon apricot | #E9A46A |
| Spruce black | #14241F |
| Lit snow | #F1E6E0 |
| Snow lee | #6F7FA0 |
| Record paper | #EDE4D3 |
| Paper grid | #B9C7C9 |
| Trace ink | #2B2F3A |
| Nickel silver | #C9CED1 |
| Flag gold #FFC72C | Only the 0.12 sector, the month-15 tick on 06 and the Polaris on 07 |

The protractor is nickel silver and not brass on purpose, so it can never be read as the gold meaning. The base stays in the dark-arctic register: the sky above the type is #0A1626 to #22385A, and the warmth comes from the horizon, the snow and the type.

**Type pairing:**
- **Display:** Fraunces at opsz 144, wght 340, SOFT 100, WONK 1 (drop WONK if the committed file lacks the axis). Tracking -2%, leading 0.98, lining tabular figures. This is the warmest voice in the library. No.142's pairing was Fraunces at SOFT 0, wght 560 with Space Grotesk and JetBrains Mono, so this pairing differs on every axis.
- **Support:** Manrope at wght 500 for body (32 to 34 px, leading 1.38). Labels are Manrope 600 in uppercase, 28 px, tracked +6%, tabular.
- **No mono voice in the deck's own type.** JetBrains Mono survives only in the two constellation fixtures the brand fixes (the `NN / NN` counter and the alaskaaihq.com watermark at #8FA3B5 with a dark halo). That breaks the four-deck JetBrains Mono habit and the model's "monospace labels" default.
- No italic accent words, no pills and no numbered section labels.
- The type floor is 28 px.

---

## 4. Continuity system

Three devices, none of them used in the last two decks:

1. **The chained strip (94c).** One paper strip, and every exit height is the next frame's entry height. It is declared once as a list: 01 exit y 1060, 02 entry 1060 and exit 1010, 03 entry 1010 and exit 1050 (plan view), 04 entry 1050 and exit 1030, 05 enters at the left and recedes, 06 entry 1040 ending in a curl at x 760, 07 phantom continuation. Each frame carries three of the 15 month ticks: 02 has 1 to 3, 03 has 4 to 6, 04 has 7 to 9, 05 has 10 to 12 and 06 has 13 to 15. Only frame 06 dead-ends, at the record's end in this paper. Frame 07 continues it as a phantom.
2. **Motif evolution: the index arm.**

| Slide | Arm state |
|---|---|
| 01 | Open at +0.12 rad, gold sector lit |
| 02 | At zero, small, far right on the strip. A gold zero tick only: before. |
| 03 | Plan view. Solid arm at +0.12 with the gold sector, a phantom-dash return arrow to zero and two direction labels. |
| 04 | Arm at +0.12. A separate semicircular protractor carries its own hatched 0.06 sector, never nested in the 0.12. |
| 05 | The protractor is a defocused near repoussoir at bottom right. The gold sector is a soft out-of-focus glint. |
| 06 | Arm closed to zero. The gold moves to the month-15 tick at the strip's end. |
| 07 | Arm at zero in night light. The gold moves to the Polaris beside the wordmark. |

3. **Edge-tease.** The strip, or on 03 the arm's shadow, is cut by the right edge on 01 to 05 and completes on the next frame.

**Palette arc (day clock):** dawn rose on 01, sunrise apricot on 02, morning on 03, late morning on 04, the brightest noon on 05, slate dusk on 06 and night on 07. The cover and the close use different cameras (01 is an oblique three-quarter view, 07 is a high plan-oblique), so there is no camera bookend.

---

## 5. Data-in-art mappings

| Claim | Number | Visual parameter |
|---|---|---|
| C03 | 0.12 rad | The arm angle and the gold sector are exactly 0.12 rad (6.875 degrees) on 01, 03 and 04. 03 is orthographic, so the angle is true on the page. |
| C04 | 0.06 rad | A hatched sector of exactly 0.06 rad on a second, smaller protractor. It is placed beside the first, never inside it, with the guard label. |
| C02 | about 15 months | 15 month ticks on the strip, three per frame across 02 to 06, at 360 px per month in the plan frames. The ticks carry no calendar names, because the start date was not verified. |
| C05 | September 2027 | The strip continues past its curl on 07 as a pathLength-even phantom dash off the right edge, with a printed `NOT TO SCALE` [design]. |
| C06 | 11 authors, 2 at UAF | 11 seed beads along the strip's margin on 02. Two are filled in nickel and nine are open. The text states the same fact. |
| C01 | December 20th | Copy only (02). |
| C07 | 86 percent | Type only, on a separate preprint sheet with a gap of open snow between it and the strip on 06. No bar and no dial, so it can't read as a finding from this study. |
| [design] | none | The strip's trace is a seeded illustrative hum with no data shape, labelled `ILLUSTRATIVE HUM, NOT THE RECORDED DATA` on 02. No curve shape is ever drawn for the seasons. |

**Wordless claim on 06 (field 11a):** the record and the preprint are separate objects that never touch. The two regions are the strip curl at [600, 930, 260, 220] and the sheet at [760, 980, 280, 300]. The snow gap between them is the argument.

---

## 6. Largest object, thirds and contact shadows (the standing weakness)

Every object is built from **one shared module, NEW `assets/js/akprotractor.js`**. It holds the protractor geometry (outer radius R, limb ring at 0.82R to R, tick lengths of 0.06R, 0.10R and 0.14R for 1, 5 and 10 degrees, arm width 0.09R, hub 0.11R) and the strip geometry (width 300 px at plan scale, paper thickness 1.6 px edge, grid at 12 px with a heavier rule every 5th). The PBR, engraved and relief frames all read from it, so the object is the same thing in every register.

**Real types and parts** (references to be fetched into the dossiers):
- **Full-circle drafting protractor with index arm and vernier, the nickel-silver kind Keuffel & Esser catalogued.** Reference: the Smithsonian NMAH mathematical-instruments collection or a K&E catalogue scan. Parts: engraved limb with 1, 5 and 10 degree ticks and numerals every 10 degrees, a bevelled outer edge, an open centre with a cross-hair, a knurled pivot screw, a bevelled index arm with a fiducial line, a vernier window and a finger knob.
- **Chart-recorder paper roll on a cardboard core.** Reference: a recorder-paper supplier's product photo. Parts: a core bore with a visible fibre edge, winding layer lines on the end face, a printed grid and a torn leading edge.
- **Black spruce (Picea mariana).** Reference: USDA Silvics of North America. Parts: a narrow spire, short drooping branches and the dense club top.
- **Cotton-grass tussocks under snow (Eriophorum vaginatum).** They read as rounded hummocks.

Before any shading, fill each hero flat black and check it at 160 px (the 2026-12-25 craft refresh rule).

Thirds are top 0 to 450, middle 450 to 900, bottom 900 to 1350.

| # | Primary mark-making | Largest object and its modelling | Top third | Middle third | Bottom third | Contact shadows |
|---|---|---|---|---|---|---|
| 01 | akthree PBR | Protractor, about 760 x 520 on screen (oblique, pitch 52 degrees), centre (600, 930), nickel-silver PBR with an engraved limb from a normal and roughness texture, sky reflections, gold sector | Kicker at 96, `0.12` at 240 px over y 130 to 360, `radians.` and the deck line to y 450 on the #0A1626 to #22385A sky | Horizon at y 520: fogged spruce line at y 470 to 540, apricot band, the snow plane starting, the protractor's upper limb | The protractor's lower half, the strip running diagonally off the right edge (edge-tease), near tussock crust defocused at y 1240 to 1350 overlapping the strip's edge | AKT.contactShadow under the rim on paper; a tight multiply under the strip edges on snow; base flush on both |
| 02 | Carved snow surface (aksnow, nearEdge bottom) | Paper roll at x 80 to 400, y 820 to 1110, modelled as a cylinder: a tonal lit-to-lee body first, then akengrave lathe rings on the wound face, a lit end face and a dark bore | Headline Fraunces 96 px, 3 lines, y 130 to 440 | Body 33 px in columns 1 to 7 at y 470 to 690; locator inset at right (Alaska outline and a Fairbanks dot from the gazetteer, geo_check); horizon at y 720 with a spruce line | The strip unspools from the roll across the frame at y 980 to 1080 with ticks 1 to 3 and the 11 beads; carved snow hummocks overlap its far edge; a small protractor at zero at x 900 | Roll foot: lit pool first, then cast at foot+2 and a seam (94a); the strip's lifted wave over one hummock casts a tight band |
| 03 | White-line intaglio, plan view (akengrave) | Protractor top-down, diameter 820, centre (540, 860), engraved with ring lathe lay on the limb and a swelled-line arm, on a tonal body (field note 2026-11-26) | Headline y 120 to 330, body y 350 to 450 in columns 1 to 9 | The upper half of the protractor, the gold sector, a phantom return arrow, the dial labels on hatch knockouts (75) | The lower half of the protractor, the strip in plan at y 1010 to 1190 with ticks 4 to 6, snow hummocks in plan with ranked hachure (AK.rankHachure) from a hummock heightfield | A soft occlusion ring under the rim (light from the south), offset 6 px north; strip edge occlusion seams |
| 04 | akthree PBR macro | Full-circle protractor, close, filling x 120 to 980 and y 560 to 1200. A semicircular protractor overlaps it at lower left, carrying the 0.06 hatch. Same materials, thin-lens focus on the arm | Headline y 120 to 420 | Body y 440 to 600 at left; the protractors' upper limbs; the guard label | Both lower limbs, the strip (ticks 7 to 9), near snow defocused | contactShadow under both; the semicircle's rim casts a tight cast onto the larger limb (overlap depth) |
| 05 | akthree PBR wide, MASTERFUL DEPTH | The strip, receding from x 0 and y 1200 to a vanishing point near (700, 690), modelled with paper thickness, lit top, cool lee edge and small lifts over hummocks. Focal region over its middle (AKSTROBE.depthRange) | `Still listening.` 120 px at y 140 to 300, the line under it at y 330 to 400, on the brightest apricot sky | Horizon at y 690, the strip's far run into exp2 fog, spruce spires at four fog depths (0.72 to the i scale gradient), ice fog | Sharp strip with ticks 10 to 12; near tussocks crossing it; the defocused protractor bleeding off the lower right at 980 to 1350 | contactShadow along the whole strip; the near protractor's rim blurs with its own shadow |
| 06 | Mezzotint threshold | The strip's end curl, a rolled paper end at x 600 to 860 and y 900 to 1130, Lambert-tone cylinder bands thresholded against a rocked ground | Headline y 120 to 400 on slate dusk | Body y 420 to 640; the strip entering at y 1040 then rising into the curl; the gold month-15 tick | The curl, a gap of open snow, the preprint sheet at x 760 to 1040 (a dashed phantom outline per 58e and its own `BACKGROUND, PREPRINT` stamp), dusk-blue snow hummocks | Curl and sheet each get pool, cast and seam; the sheet's corner lifts with a two-part cast |
| 07 | Multi-material plan relief (akbench), night | Protractor at zero in plan-oblique, diameter 640, centre (620, 900), nickel and paper and snow albedos under one cold starlit key | The ask in Fraunces 84 px over 3 lines at y 150 to 450 | Wordmark and gold Polaris at y 520 to 600 at left; the protractor's upper half | Its lower half, the strip's phantom continuation off the right edge (`NOT TO SCALE`), snow relief, fixtures | A relief cast march from the key; a tight occlusion at the rim |

**CRAFT PLAN lines:**
- Families used: PBR on three frames (01, 04, 05), one each of carved snow, intaglio, mezzotint and plan relief.
- Masterful depth frame: 05, the strip receding into ice fog with a focal region on its middle, a defocused protractor in front and four fog-graded spruce planes.
- Tonal arc: the brightest frame is 05, the darkest is the night close on 07, and 06 steps down at dusk.

---

## 7. Why Alaskans will swipe it to the end

- **The image is new to them.** Fairbanks readers live on this ground, and "someone listened to the frozen ground for 15 months and heard it thaw" is a picture they have never been given. The cover hands them an odd, precise number and an object they can read at 432 px, an open protractor.
- **Slide 02 earns the swipe.** It names the place, the journal, the date and UAF's two authors before any abstraction.
- **The keepable frame is useful.** 03 is the one image a researcher, staffer or teacher would save: the angle drawn true, with a plain sentence that it is a signal angle and not a ground tilt.
- **The AI slide builds trust.** An AI page that says "this paper names no machine learning" is the contrarian beat that wins trust and comments. It is fair to the group, because it names their real preprint and says what it was and wasn't.
- **The close is an open question.** It asks who should read a record that is still running, which invites utility, borough, tribal and university people to answer.
- **The risk, said honestly.** This is a science deck with no money and no buildings, and the beat weight says science follows lift less. The essay voice and the object have to carry it.

---

## 8. Feasibility notes

- **Gold under ACES goes ochre.** The 0.12 sector is a separate unlit MeshBasicMaterial with toneMapped false, or it is drawn in 2D from projected arm points after the grade, with `AKPOST.holdInk('#FFC72C')` as the last art op.
- **Engraved numerals as raster text.** The limb numerals are painted into an OffscreenCanvas texture, so render.py's canvas-text hook won't flag them as labels. Every reader-facing label stays in the DOM.
- **Paper on snow will z-fight and float.** The strip is a thin box with a real 1.6 px edge, offset above the displaced snow with polygonOffset, and run through AKT.audit's coplanar check. Bases sit flush. Pool, cast and seam go in that order, and both are measured with contact_probe.py. Re-probe after every light change.
- **Snow texture traps.** The procedural snow normal map runs at 0.12 strength, because the default reads as zebra (No.126 note). Plan frames use the hummock heightfield through AKPOST.field (C1), never bilinear.
- **Similar frames.** 01, 03 and 04 all show the protractor. They differ by camera (oblique, orthographic, macro), by mark-making (PBR, intaglio, PBR macro with a second instrument) and by lower-third material, which keeps bespoke similarity down. 03 must not reuse 01's render.
- **The dial must be honest.** 03 is orthographic, so the 0.12 is true on the page. Perspective frames show the angle and never ask a reader to measure it. 0.06 is never nested inside 0.12.
- **Top-loaded composition.** Type lives in the sky band, and the hero mass sits in the middle and bottom thirds by construction. Every bottom third has overlapping near tussocks and the strip, not one prop.
- **Geography.** The only map is 02's locator inset, with labels from ak-gazetteer.json, run through geo_check.py. There are no station coordinates. The coordinates footer gives Fairbanks city (64°50'N · 147°43'W, from the gazetteer) and is labelled as Fairbanks.
- **PDF size.** Opaque canvas layers only, to stay inside the 2 to 25 MB band (No.141 shipped at 41 MB).
- **Self-check.** Look at every frame at full size and at 432 px before any re-score.

---

## 9. Self-critique

1. **The hero is a metaphor, and a metaphor can mislead.** A protractor on snow could suggest the ground tilted 0.12 radians, or that the study used anything like it. Slide 03's sentence ("an angle in the signal, not a tilt in the ground") carries the correction, but a skimmer at thumb size may never read it. The deck also never shows the array itself, because no verified reference exists. A field-documentarian pitch may beat this on Alaska authenticity.
2. **The most interesting nuance is the least visual, and the stream is partly invented texture.** The 0.06 attribution can't be drawn in proportion to the 0.12, so 04 relies on a guard label and two separate instruments, which is the weakest frame. The strip's hum is an illustration, not data. It is labelled once on 02, but a data purist could still call five frames of trace decorative.

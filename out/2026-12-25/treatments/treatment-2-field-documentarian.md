# Treatment 2, field-documentarian: "The Field Year"

Carousel No.144, run 2026-12-25. Lead: fairbanks-permafrost-seismic (C01 to C06). C07 appears only as labelled background. 7 slides.

---

## 1. Thesis

Before anyone trains a model on Alaska's ground, someone has to spend a year listening to it. A seismic array near Fairbanks did that for about 15 months (C02). The result is physics, not AI: a swing of about 0.12 radians that rose in the thaw and fell back in the refreeze (C03). That record is still running (C05), and it is the asset.

The position: the patient field record is the story, and the deck says plainly that this paper used no machine learning. The deck treats the field record as worth more than any model trained on it later.

PDF title (60 chars max): `0.12 radians: a year of Fairbanks ground, heard` would break the no-colon rule, so the title is `0.12 Radians. A Year of Fairbanks Ground, Heard` (47 chars).

---

## 2. Arc (7 slides, thin record, every frame carried by a claim)

The whole deck is one continuous stretch of Interior black-spruce muskeg, and global x is time. Each frame is one season of a year and a quarter. The kickers use the Alaskan words for the seasons (BREAKUP, FREEZE-UP), so the calendar is the one Fairbanks lives by. The art never prints month names, because the abstract doesn't give a start month.

| # | Season (art) | Beat | Copy (verbatim intent) | Claims | Open loop planted |
|---|---|---|---|---|---|
| 01 | WINTER, noon sun 1.7 deg | HOOK | `0.12` (170 px) / `radians` (120 px) / `Ground near Fairbanks, read thawing and refreezing from ambient noise.` That's 12 words. | C03, C02 | Radians of what? A gold sliver runs off the right edge. |
| 02 | BREAKUP, about 40 deg | PAYOFF, slide 2 delivers | Kicker `BREAKUP`. Headline `Up 0.12 in the thaw. / Down 0.12 in the refreeze.` Body: `The Journal of Vibration and Acoustics published the study on December 20th. A seismic array near Fairbanks recorded about 15 months of continuous ambient noise. Its geometric phase rose about 0.12 radians in spring thaw and fell by about as much in autumn refreeze.` (about 46 words) | C01, C02, C03 | How do you weigh frozen ground with noise? |
| 03 | SUMMER, 48.6 deg | HOW: the instrument is patience | Kicker `SUMMER`. Headline `The array just listened, for about 15 months.` Body: `No source was set off. It recorded the ground's ambient seismic noise, continuously, and tracked one quantity in it, the geometric phase, as the ground changed.` Hand-ink annotation on the true wedge: `A radian is the angle whose arc equals its radius. 0.12 radians is an arc 12 percent of the radius.` (definition and arithmetic, needs the fact-checker's signature) | C02, C01, C03 | Unless the noise itself moved with the seasons... |
| 04 | LATE SUMMER, fireweed in seed, about 35 deg | THE DOUBT, answered honestly | Kicker `LATE SUMMER`. Headline `Is it the ground, or the noise?` Body: `Noise sources shift with the seasons too. The authors attribute about 0.06 radians to seasonal changes in the direction the noise comes from, and point to changes in the ground as the larger cause.` (about 36 words) | C04 | Who did the listening? |
| 05 | FREEZE-UP, overcast, skim ice, about 20 deg | BREATHER (`data-breather`) | Kicker `FREEZE-UP`. Headline `Eleven authors. Two at UAF.` Body: `Elizabeth Whitney and Falk Huettmann work at the EWHALE Lab, Institute of Arctic Biology, University of Alaska Fairbanks.` | C06 | What's on the record, in one place? |
| 06 | FIRST DARK, dusk, about 6 deg | KEEPABLE DATA CARD | Headline `The field record, on one card`. Seven rows (below). Locator inset. Graphic scale `one month`. | C01 to C07 | Is it still recording? |
| 07 | WINTER AGAIN, months 13 to 15, aurora night | CLOSE, single ask | Headline `The network is set to keep recording until September 2027.` Ask: `Save the field card.` No source note. | C05 | Loop closed. A phantom wedge says the next thaw isn't measured yet. |

**Slide 06 rows** (Bricolage 30 px, tabular, hand-ink hairline between rows):
- `Published` / `December 20th, Journal of Vibration and Acoustics` (C01)
- `Recording` / `about 15 months of continuous ambient noise` (C02)
- `Seasonal swing` / `about 0.12 radians, up in thaw, down in refreeze` (C03)
- `Noise direction` / `about 0.06 radians, as the authors attribute it` (C04)
- `Running until` / `September 2027` (C05)
- `Authors` / `11, two at UAF's EWHALE Lab` (C06)
- `Machine learning` / `None in this paper. The group's February 10th preprint, not peer reviewed, used it to classify forest cover.` (C07, BACKGROUND)

The slides never print the 86 percent. Putting it on a card about thaw invites the misreading the brief forbids, so it lives only in the caption with the preprint label.

The emotional temperature runs from winter wonder (01) to a clean reveal (02), the calm of the method (03), a fair fight (04), a human rest (05), something to keep (06) and the dark with the instruments still on (07).

---

## 3. Visual concept

**Hero structure.** NEW: THE FIELD YEAR TIME-SLICE. One illustrated stretch of Interior black-spruce muskeg, 7,560 px long, seen from a locked ground-level camera: 1.6 m high, vfov 52, pitch -4.75 deg. Global x is time, so the seasons pass left to right across the deck the way Stephen Wilkes's "Day to Night" compresses time into one frame. The camera never moves, which diverges from 142's crane and 143's camera bookend. Only the year moves.

**Atmosphere.** NEW: THE FIELD YEAR'S SUN. There is one sun, at Fairbanks solar noon and due south. Its elevation is solved per season with `F.sunAt` (technique 115, NOAA solver for Fairbanks):
- 1.7 deg in December
- about 40 deg at breakup
- 48.6 deg at midsummer
- about 20 deg at freeze-up
- under 6 deg at first dark

The sky follows the sun: winter alpenglow, wet breakup glare softened by cloud, summer haze, freeze-up overcast, aurora night on the close. It is one light source physically, so the doctrine's one-light rule holds. It is not 142's spring glare (one fixed low sun on fast ice).

**Depth technique.** Multiplane parallax (technique 42) in five planes:
- far spruce line, fogged toward each season's sky with `AKPOST.depthGrade`
- mid spruce
- near spruce or tussock row
- foreground near elements overlapping the mid plane
- a defocused repoussoir sapling or stalk bleeding off-frame

Breakup meltwater pools reflect the sky and the spruce, and the reflection separates bases from ground. Contact is handled with `AKSNOW.contactShadow` and `AKNIGHT.contact` in the order pool, cast, seam.

**Line voice.** Hand-ink (59 tapered ribbon, 62 rough double-stroke, 63 seeded hachure, 71 a 4 px dot rule terminal). It is a field notebook's annotation over painted ground: the clean art plus hand-ink pairing the library calls the strongest. Last four decks: instrument, survey, instrument, drafting.

**Palette family.** NEW: BLACK SPRUCE FIELD YEAR.

| Role | Hex |
|---|---|
| winter sky top | #0E1830 |
| alpenglow horizon | #D99A8E |
| lit taiga snow | #E9EEF0 |
| snow lee, Interior lilac (not 142's shadow blue) | #8B8AA6 |
| spruce | #1B2620 |
| spruce lit | #3D4A35 |
| breakup meltwater | #4F6F7A |
| wet loess silt | #8C7A5E |
| tussock straw | #B59E66 |
| summer sedge green | #5E7A3E |
| red sphagnum | #8E3B2E |
| dwarf birch rust | #B5582A |
| freeze-up overcast | #A7ADB0 |
| polar night | #070C18 |
| aurora | #3CE6B4 (green-first) |
| ink on light frames | #13201B |
| type on dark frames | #F4F8FF |

Gold #FFC72C appears only on the 0.12 radian wedge, plus the Polaris on 07. Gold is drawn after the grade, or `AKPOST.holdInk` runs as the last art op.

**Type pairing.** Fraunces display at opsz 144, wght 440, SOFT 100, WONK 0: the warmest cut in the library, for type_temperature 5. The support face is Bricolage Grotesque:
- body at opsz 24, wdth 88, wght 450, 34 px
- labels at opsz 12, wdth 75, wght 600, caps tracked +8 percent, 28 px floor, tabular-nums

No mono anywhere, including the counter and the site fixture (Bricolage tabular). That deliberately breaks the four-deck JetBrains Mono habit. The showrunner should note it bends the constellation's "NN / NN in JetBrains Mono" line, as plan.md invites. Bricolage has a high x-height, which suits the 28 px floor (FIELD_NOTES 2026-12-24). No italic accent words, no numbered section labels, no pills.

Hook archetype: NEW: THE ANGLE THE GROUND MADE. A unit-less number is drawn at true size as the cover image.

---

## 4. Continuity system

Four devices, none on the forbidden list:

1. **Panorama spine (time-slice).** Terrain profile, spruce positions, tussock positions and season state are all pure functions of global x (gx = slide index x 1080 + local x). Seams are exact. Season state s(gx) plateaus on each frame's centre and blends only within 120 px of each cut. Horizon y = 790 on every frame.
2. **Motif evolution: the true 0.12 radian wedge.** Two tapered ink rays from one vertex, opening at exactly 0.12 rad, filled gold at 0.45 alpha. It is a flat overlay in screen space, never in perspective, because quantities stay parallel.
3. **Edge-tease 01 to 02.** The cover's wedge is drawn in global coordinates with radius 1,700 px, vertex at global (96, 1196). It leaves 01's right edge 118 px open, and its arc (204 px long, from y 992 to 1196) lands at 02 local x of about 700, where the hand-ink label "0.12 radians" sits. The cover pays off on slide 2 in the art as well as the copy.
4. **Palette arc.** The seasons do this for free: L* climbs from winter to the summer peak, then falls through freeze-up to the darkest close.

**Motif state per slide:**

| # | Wedge state |
|---|---|
| 01 | Full open 0.12 wedge, gold, vertex lower left, mouth cut by the right edge |
| 02 | The arc and its label arrive. A hand-ink up arrow at the mouth says `thaw` and a return arrow under it says `refreeze` |
| 03 | A small calibration wedge for the radian lesson: radius 600 px along a tussock crest, arc 72 px, both dimension-called in hand-ink |
| 04 | Two wedges at separate vertices, never nested: 0.12 gold-filled and 0.06 gold-outlined and hachured (technique 63), labelled `as the authors attribute it` |
| 05 | Collapsed to a single gold hairline lying on the skim ice. Refrozen, back down |
| 06 | Legend size in the card beside the swing row |
| 07 | The same vertex geometry as 01, reopening as an unfilled phantom dash (technique 67). The next thaw isn't measured yet |

---

## 5. Data-in-art mappings

| Claim | Visual parameter |
|---|---|
| C03, about 0.12 rad | The wedge's opening angle, exactly 0.12 rad, on 01 to 04 and 07. On 01 and 02, radius 1,700 px gives an arc of 0.12 x 1,700 = 204 px. On 03, radius 600 gives 72 px. Printed only as "0.12 radians". Degrees never print unless the fact-checker signs about 6.9 deg. |
| C04, about 0.06 rad | The second wedge's angle on 04 and the legend on 06. Separate vertex, outline and hachure, no fill. It is never drawn inside the 0.12 wedge, because the source sentence is truncated and "half of" is not verified. |
| C02, about 15 months | Panorama length. 7,560 px = 15 months, so 504 px a month. Slide 06 prints a 504 px graphic scale labelled `one month`, with the caption `Seasons in order. The abstract gives no start month.` |
| C05, September 2027 | The close's phantom wedge: dashed because the readings after the paper aren't in the record. Text carries the date; no distance encodes it. |
| C06, 11 authors | Optional, for the showrunner: 11 sedge stems pierce 05's skim ice, two catching the low sun. Kill it if it reads as kitsch. |
| [design] sun elevation per frame | NOAA solar noon at Fairbanks for a representative date per season. This is astronomy, not a claim, so it carries [design] in every dossier. |

Value rule (FIELD_NOTES, notan): the wedge carries its meaning in value as well as geometry. Gold at 0.45 over lilac snow lee is about 25 L* above the snow around it, so the sliver survives at 432 px.

---

## 6. Why Alaskans will swipe it to the end

- **The cover is their own ground in this week's light.** Fairbanks noon in late December is a sun barely clearing the spruce. Anyone in the Interior recognises that rose horizon behind black spruce spires before reading a word.
- **The words are theirs.** BREAKUP and FREEZE-UP are what the Interior calls its seasons. Cotton-grass tussocks, red sphagnum, fireweed gone to seed and moose postholes in new snow are details that people who walk muskeg near Goldstream recognise, and Outside designers don't draw them.
- **It turns a radian into something you can see.** Nobody carries radians around. Drawing 0.12 rad at true size, and saying "arc 12 percent of the radius," gives a reader a small win on slide 3. That's a reason to keep going.
- **Slide 4 picks a fight with its own headline.** "Is it the ground, or the noise?" is the question a skeptical researcher or engineer would ask. Answering it in the authors' words earns trust.
- **The card is worth saving.** It is the whole record in seven rows, a locator, and one honest line about AI. That last line is the one an Alaska.Ai follower came for.
- **Honest limit:** there is no money, road or foundation stake, and the deck invents none. Readers who want "what does this mean for my house" won't get it, and the caption shouldn't promise it.

---

## 7. Feasibility notes (and tonight's standing weakness, frame by frame)

**Documentary honesty rules for the build.** Station positions were not fetched, so:
- No sensor, vault or array layout is ever drawn. The record names a network (C05) and an array, and no hardware, so the documentarian refuses to invent the instrument.
- The ground is a representative Interior muskeg, stamped on 01 as `REPRESENTATIVE GROUND. STATIONS NOT SHOWN.` (Bricolage 28 px caps).
- 06's locator shows only the gazetteer's Fairbanks point, captioned `Fairbanks shown. Station positions not in the record.`
- The footer coordinates are Fairbanks's GNIS point (64°50'N 147°43'W), data-decorative, and `geo_check.py` runs on 06.
- Nothing looks like a borehole, a cutaway or an AI brain.

**Camera arithmetic (shared by all frames).** vfov 52, so f = 675 / tan 26 deg = 1,384 px. With horizonY = 790, tan(-pitch) = (790 - 675) / 1384 = 0.083, so pitch = -4.75 deg (looking slightly up, sky for type). A 5 m black spruce at 8.9 m puts its top at y = 790 - 1384 x 3.4 / 8.9 = 261 and its base at y = 790 + 1384 x 1.6 / 8.9 = 1039.

**Largest object per frame, by real type, with parts, references, thirds and contacts.** Phase 7 must fetch the named references before building and fill each hero silhouette flat black at 160 px first (FIELD_NOTES 2026-12-25). If the type can't be named from the shape, the geometry is wrong.

- **01. Black spruce (Picea mariana), x 760 to 1000, y 261 to 1039.**
  - Parts: narrow spire about 1:6; short drooping branches with upturned tips; a dense club-shaped "crow's nest" top-knot in the top 15 percent; lower branches layering onto the snow; snow clumps on upper bough faces; bare dead twigs near the trunk.
  - References: USDA Forest Service, Silvics of North America vol. 1, "Black Spruce" (Viereck and Johnston); Viereck et al. 1992, The Alaska Vegetation Classification (open black spruce woodland). Bough build follows FIELD_NOTES 2026-11-20: filled drooping masses, needle ticks on the lower edge, cap clumps on top.
  - Thirds: top 0 to 450 holds "0.12 / radians" in cols 1 to 7 on dark sky, with the spire tip at right. Middle 450 to 900 holds the sub-line at y 520 to 640 over calm upper horizon, and three spruce planes backlit with rim light on the rose horizon at 700 to 790. Lower 900 to 1350 holds the taiga snow surface (`AKSNOW.surface`, nearEdge bottom; soft rounded hummocks over buried tussocks, NOT sastrugi, because Interior snow is calm), two overlapping near hummock rows, a defocused sapling bleeding off the left edge, and the gold wedge band from (96, 1196) out the right edge.
  - Contacts: trunk foot in a tree well. Lilac lee hollow; pool lit first at foot+14, cast at foot+2, seam last, foot w 90 (technique 95a); saplings the same.
  - This is the masterful depth frame and is built first.
- **02. Cotton-grass tussock cluster (Eriophorum vaginatum), x 60 to 520, y 1000 to 1350.**
  - Parts: raised pedestals of dead leaf bases (straw); last year's splayed leaves as tapered ribbons; new green shoots at the crowns; dark meltwater in the hollows between.
  - Reference: USDA PLANTS, Eriophorum vaginatum, plus Viereck 1992 (tussock muskeg).
  - Thirds: top is the headline. Middle is the body over pale breakup sky (ink #13201B), with snow remnants in spruce shade at the horizon. Lower is the tussocks and mirror pools (sky and inverted spruce, broken by a 2 px ripple displacement), with the wedge arc and label at right, x 600 to 720, y 992 to 1196.
  - Contacts: a wet dark ring at every pedestal waterline, plus the reflection.
- **03. Tussock and sphagnum hummock in flower, lower right.**
  - Parts: single stalks of 30 to 50 cm with white cotton bristle heads; a red and green sphagnum cushion at the base; Labrador tea with white flower clusters.
  - Reference: USDA PLANTS.
  - Thirds: top is the headline. Middle is the body on summer haze, with mid spruce receding through four fogged planes. Lower is the near hummock row overlapping a mid row, and the 600 px calibration wedge along a hummock crest with dimension calls (technique 73 in hand-ink).
  - Contacts: tight multiply gradient at hummock bases.
- **04. Fireweed stand in seed (Chamaenerion angustifolium), right, x 640 to 1040, y 560 to 1350.**
  - Parts: tall stalks; lanceolate leaves turning crimson; split linear pods with white silky coma drifting.
  - Reference: USDA PLANTS.
  - Thirds: top is the headline. Middle is the body at left over late-summer sky, with fireweed tops rising beside it. Lower is the two separate wedges at left, x 80 to 600 (0.12 above at vertex y 1060, 0.06 below at vertex y 1220), over hachured grass.
  - Contacts: stalk bases in a grass clump, multiply gradient. Wedges cast nothing, because they are diagram.
- **05. Skim-iced muskeg pool (new black ice), lower half.**
  - Parts: clear dark ice; trapped bubbles; a radial crack; rimed sedge stems piercing the ice; a hoar-frosted margin.
  - Reference: a freshwater ice formation text (USGS or a limnology primer) for black ice and hoarfrost.
  - Thirds: top is the overcast quiet zone (bounded, at most a quarter of the frame) with the headline. Middle is the body, with frosted dwarf birch rust and snow-dusted spruce at the horizon. Lower is the ice with the gold hairline lying on it.
  - Contacts: dark occlusion rings where stems pierce the ice, plus small reflections.
  - BREATHER, `data-breather`: it's the only frame with under 25 words.
- **06. Taiga snowpack with a moose trail, lower third y 960 to 1350.**
  - Parts: deep oval postholes, cloven prints of about 13 to 15 cm at the bottoms, drag marks between holes, the trail receding diagonally and overlapping the mid plane.
  - Reference: Alaska Department of Fish and Game moose species profile and a track guide.
  - Thirds: top is the headline. Middle is the seven rows at y 380 to 960 over calm dusk sky (no plate; the table sits on the sky the way a field book's ruled page would), plus the locator at upper right. Lower is the trail, the snow hummocks and the wedge legend at lower left.
  - Contacts: lilac lee inside each posthole (negative contact).
- **07. A pair of hoarfrosted black spruce, silhouette, left of centre.**
  - Same parts as 01, rimed.
  - Thirds: top is a green-first aurora veil (technique 1, two layers) and the headline. Middle is the ask on dark sky. Lower is aurora-lit snow (the pool lit first in #3CE6B4 at low alpha, then the cast) and the phantom wedge from 01's geometry.
  - Contacts: tree-well hollows as on 01.

**CRAFT PLAN draft** (no family carries more than 3 frames):

| slide | primary mark-making | largest object, and how it is modelled |
|---|---|---|
| 01 | carved snow surface with painted bough masses | the black spruce, filled bough masses lit on the rim by a 1.7 deg sun, tree-well contact |
| 02 | mirrored-sky meltwater with tapered-ribbon leaves | the tussock cluster, straw pedestals with waterline ring and reflection |
| 03 | akengrave swelled-line grass lay | the flowering hummock, sphagnum cushion with lit crown, multiply contact |
| 04 | seeded hachure | the fireweed stand, crimson leaf masses with lit and lee faces, grass-clump contact |
| 05 | transmitted light through black ice | the skim-iced pool, dark transmission with bubbles, crack, rimed stems, occlusion rings |
| 06 | carved snow surface with receding trail | the snowpack and moose trail, lee-shaded postholes overlapping the mid plane |
| 07 | aurora veil with silhouette | the rimed spruce pair, silhouette edges lit green, tree-well contact |

- Masterful depth frame: 01, five planes, rim-lit spruce, tree well, a defocused sapling bleeding off the edge.
- Tonal arc: a dark winter cover on 01, the lit peak on 03 (summer), stepping down through 05's overcast, the darkest close on 07.

**Render risks and dodges:**
- **Spruce reads as clip art.** It cost five passes on No.120. One shared `AKSPRUCE` helper (harness, so free for the bespoke check), silhouette-tested at 160 px before any shading. Check `runs/2026-11-20/` for the shipped bough builder before writing a new one.
- **Tussocks read as hay or hair.** Pedestal mass first, leaves as tapered ribbons drawn as filled polygons (technique 59), never per-segment strokes (technique 126, beading).
- **Text over spires.** Spruce height is multiplied by a clearing mask built from the measured type rects after `fonts.ready` (`AKNIGHT.reserve` per line box). This is honest because the ground is illustrative, and it means no plates.
- **Muddy season blends at the cuts.** Plateau-and-blend s(gx), transitions only within 120 px of a cut, checked on the contact sheet as a filmstrip.
- **Gold drift under the grade.** The wedge is drawn after `AKPOST.grade`, or `holdInk` runs last.
- **Grain.** A DOM layer (instinct 3); akcolor loads before akengrave (instinct 4).
- **PDF size.** An opaque art canvas (FIELD_NOTES No.141: partial alpha pushed the PDF to 41 MB).
- **Self-check.** Every frame at full size and at 432 px before any re-score (the plan's step 3).
- **No GPU.** This deck stays on Canvas 2D on purpose: organic forms are where three.js primitives have failed (No.142's pickup), and the depth comes from multiplane, reflection and overlap. If the showrunner wants a rung, the one candidate is an akthree snow heightfield under 01's foreground with `AKT.contactShadow`, with the 2D version as the designed fallback.

---

## 8. Self-critique

1. **The AI stake is one row and a caption.** This is a beautiful field film about a physics paper on an AI page, and it can draw the same "why is this here" reply No.143 did. I chose to state the absence ("None in this paper") rather than dress the data stream up as AI, because the brief forbids implying it. The deck's case for being on Alaska.Ai rests on readers accepting that a 15-month continuous record is the raw material machine learning will need, and the slides only say that by implication. Another director's lens may carry the AI line harder.

2. **A documentarian drawing a site it has never seen.** The ground is representative, the hardware is deliberately absent, and the honesty stamps and the "no start month" caption are small. A reader may still take the muskeg for the actual site or read the left-to-right seasons as the record's calendar. I've also bet the deck's craft on black spruce and tussocks, the exact organic forms that have eaten critic rounds before. If the spruce reads as clip art on the first build, the whole spine fails at once, because every frame shares it. Last, slide 05 rests on C06 alone, which is the thinnest beat in a thin record. If the showrunner wants 6 slides, 05's people line folds into the card.

Paths read: /home/user/alaskaaicarousels/out/2026-12-25/claims.json, /home/user/alaskaaicarousels/out/2026-12-25/selection.md, /home/user/alaskaaicarousels/out/2026-12-25/plan.md, /home/user/alaskaaicarousels/ledger/artwork.json, /home/user/alaskaaicarousels/knowledge/TECHNIQUE_LIBRARY.md, /home/user/alaskaaicarousels/knowledge/FIELD_NOTES.md, /home/user/alaskaaicarousels/assets/geo/ak-gazetteer.json.

# Treatment 1, the cartographer: "THREE PINS, ONE MAP"
Carousel No.149, run 2026-12-31. This is an UPDATE of No.125. The lead is FNSB Ordinance 2026-42 and the January 14th hearing. Sitka gets one slide, Petersburg is background.

## 1. Thesis
Alaska's data center decisions are being made town by town. Three towns are at three stages of the same decision, and the only one still open to the public is Fairbanks, on January 14th. A reader should see where that decision lives on a map of the state, and how far each town has pushed its own pin.

## 2. Arc (9 slides)

The whole deck is one physical object: a vacuum-formed, glossy plastic raised-relief map of Alaska, the kind that hangs in a borough office or a schoolroom. Three push pins are stuck into it. The camera flies over that one map. How far each pin is pushed in is the town's stage:
- **Seated to the hilt:** adopted.
- **Half in:** first reading passed, final approval owed.
- **Standing tall, needle exposed, longest shadow:** introduced, hearing ahead.

Only the Fairbanks pin is flag gold.

| # | Beat | On-slide copy (hand-broken lines marked /) | Claims | Open loop |
|---|---|---|---|---|
| 01 COVER | Wide oblique over the whole map from above the Gulf of Alaska, looking northwest. The two Southeast pins are in the near right, sitting low. The gold Fairbanks pin stands in the Interior and throws the longest shadow on the map. | "Fairbanks data center / moratorium" (72 px) · "Public hearing" (72 px) · "January 14th." (140 px). 8 words, plus map labels Sitka and Petersburg makes 10. | C37 | Why is one pin standing while the other two are pushed in? |
| 02 DELIVERS | Low camera south of Fairbanks looking north. Alaska Range relief sits defocused in the bottom band as a repoussoir. The gold pin is tack sharp at about (620, 820). The copy sits on the dark wall above the map's far edge. | Head "The hearing / is set." Body: "Ordinance 2026-42 came back December 17th in revised form. It goes to the Committee of the Whole January 7th, then to a public hearing January 14th. Sponsors are Mayor Hopkins and Assemblymember Armstrong." Mono tag: "JANUARY 7TH PACKET POSTED DECEMBER 31ST" | C35, C36, C37, C40 | What would it actually freeze? |
| 03 | Macro on the gold pin. The steel needle enters the plastic at the gazetteer point for Fairbanks. Its shadow falls southeast toward the North Pole and Eielson Air Force Base labels. DOF comes from the thin-lens focus pull. | Head "What it / would pause." Body: "Land use permits for data centers drawing 5 MW or more, or using more than 40,000 square feet of gross floor area. Today they are allowed only in the GU-1 and GU-5 districts." Quote chip: "growing demand from artificial intelligence" | C42, C43, C47, C50 | Who has weighed in so far? |
| 04 KEEPABLE COUNT | Orthographic camera (parallel, so the count stays honest) over the map's aluminium frame rail, where a cork legend strip runs beside the Interior. It holds 24 tacks in one row: 23 snow, 1 slate. They sit OFF the map, because commenter locations are unknown and putting them on the map would be invented. | Head "23 of 24 / written comments." Body: "Staff counted 24. Twenty-three supported the moratorium or opposed data centers. One opposed it. The Planning Commission voted 11 to 0 to recommend approval. The pause would run through June 30th, 2028." | C48, C49, C44 | Fairbanks is not the only town asking this. |
| 05 BREATHER (`data-breather`) | Long lens from behind the Fairbanks pin, which is a huge gold bokeh disc bleeding off the left edge, looking southeast down the length of the map. The two Southeast pins are small and sharp far away. The relief carries the frame. | One line: "Two towns in Southeast / took up the same question." | none (geography) | Which two, and how far did they get? |
| 06 SITKA (the single Sitka slide, framed on the vote) | Camera over the open Pacific west of Sitka looking east. The snow-white pin is half in. The flat printed ocean is the reading room for the copy, on the left half. | Head "Sitka, / first reading." Body: "KCAW reports the Assembly voted unanimously December 29th for a one-year ban with an optional six-month extension. Final approval is still owed at its next regular meeting. The mayor warned new load could push the town onto diesel." | C23, C26, C27, C28, C30, C34 | One town already finished. |
| 07 PETERSBURG | Camera looking north up the printed channels toward Petersburg. The pin is seated flush, its head is all that shows, and its shadow is a tight ring. Copy sits on the sea. | Head "Petersburg, / adopted." Body: "KFSK reports the Borough Assembly adopted its data center moratorium on final reading December 14th, 5 to 2. It expires September 30th, 2027. This pin is pushed all the way in." | C87, C88 | Put all three side by side. |
| 08 KEEPABLE MAP KEY | Top half is an orthographic plan render of the whole relief map with the three pins, a true scale bar (valid here, since plan view) and gazetteer labels. Bottom half is a map-key table, with the pin symbols as the legend. The term bars are flat 2D on one shared time axis. | Title "Map key." Rows: FAIRBANKS NORTH STAR BOROUGH · Ord. 2026-42 · hearing January 14th · through June 30th, 2028 (start unset, dashed) / SITKA · ORD 26-32 · first reading December 29th, final owed · one year plus optional six months, per KCAW (phantom bar, not final) / PETERSBURG · adopted 5 to 2, per KFSK · expires September 30th, 2027 / STATE (dashed ring, no pin) · "Alaska Public Media reports the governor has called for a moratorium until the state sets rules. No specifics yet." | C37, C44, C23, C28, C30, C87, C88, C92 | Only one of these pins still stands. |
| 09 CLOSE (one ask) | The cover's camera pulled back and higher, so the pins are smaller. The gold pin is still standing and its shadow is still the longest on the map. Polaris and the ALASKA.AI wordmark sit lower right. | "One pin is still / standing." · "Fairbanks residents can testify January 14th." · ASK: "Save this map for the hearing." | C37 | none (the ask) |

- **Recap discipline:** 40,000 square feet, June 30th, 2028 and ten months appear only as terms (slides 03, 04, 08), never as "amendments." I never say five amendments, never a 7 to 0 vote on the moratorium, never Hall's argument.
- **Dates:** written in the house style.
- **Banned words:** none of gap, matters, pattern on any slide.

## 3. Visual concept
The hero structure is NEW, **THE PINS IN THE RELIEF MAP**: a rendered vacuum-formed plastic relief map of Alaska, with three rendered push pins whose insertion depth is the data.

- **The map.** It is built in the house conic (parallels 55 and 65, rotate 154) from the committed state DEM, at roughly 20x vertical exaggeration. It is displaced in akthree under a MeshPhysicalMaterial with clearcoat 1.0, clearcoatRoughness 0.3 and roughness 0.45.
- **The print.** Vacuum-formed tints are printed on the plastic with a fine halftone rosette that shows at 100 percent zoom, slightly out of register with the relief, as real ones are:
  - sea, printed flat in two bands: inshore #8FB3C9, offshore #3E6A8A
  - lowland sage #B5BE9C
  - upland tan #D2BE93
  - mountain umber #9A7452
  - peak snow #F2F1EC
- **Atmosphere (NEW): OFFICE SOFTBOX SHEEN ON GLOSS PLASTIC.** One overhead softbox through AKT.environment sends a long specular streak across the relief. One key light sits at azimuth 315, elevation 40 and never moves. The room around the map is the brand's dark register: wall and desk #0B1826 to #0E2138, with a lit spill pool under the frame edge so the map never sits on dead black.
- **Depth.** Real 3D, plus the thin-lens depth pass (technique 99) with focal regions, a blurred relief repoussoir in the foreground, and two-part pin shadows (shadow map plus a technique 153 contact catcher at the needle entry).
- **Line voice: Instrument/Editorial.**
  - Round-cap dotted leaders (69), ending in a 5 px dot on the pin's entry point and declared in `__akLeaders`.
  - Corner readouts in mono (84): the focal pin's gazetteer coordinates.
  - One scotch rule (70) under the map-key title only.
  - Map labels use a cartographic halo in the local land tint, never a plate.
- **Palette family (NEW): SCHOOLROOM RELIEF PRINT INKS ON GLOSS PLASTIC.** Flag gold #FFC72C means one thing only, the Fairbanks pin (the open decision). It is held by `AKPOST.holdInk` as the last art operation, so the grade can't lemon it. Elsewhere gold appears only as the counter's current digit. The other two pins are snow plastic #F4F8FF on steel needles #C9CED3. The dominant field is the mid-value, colourful print, so this is not gold-on-dark.
- **Type (warm, type_temperature 5, legibility first):**
  - Display: **Bricolage Grotesque**, wght 720, wdth 85 to 92, opsz 96, tracking -2 percent.
  - Body: **Fraunces**, opsz 36, wght 440, SOFT 50, WONK 0, leading 1.34, at 36 px on the 700 px measure.
  - Map lettering: Bricolage at wght 600, wdth 100, 34 px, title case.
  - Fixtures: JetBrains Mono for the counter (22 px), coordinates and site (20 px), all `data-decorative`.

  Neither of the last two pairings repeats. Fraunces appears only as the body voice, with a different partner.

## 4. Continuity system
I use two devices, and neither was used in the last two decks.

**Camera move.** One map, one light, nine camera stations, flown in this order: Gulf establishing shot, Interior low, Fairbanks macro, frame rail, a long lens down the state, the Pacific off Sitka, the channels north to Petersburg, overhead plan, pulled-back Gulf shot. The map never changes between frames, only the camera does.

**Motif evolution: the pins.** The state change is position and shape (needle length, shadow length), not brightness.

| Slide | Fairbanks (gold) | Sitka | Petersburg |
|---|---|---|---|
| 01 | standing, longest shadow | half in | seated |
| 02 | standing, sharp, centre | off frame | off frame |
| 03 | macro, needle and entry point | off frame | off frame |
| 04 | at the end of the 24-tack cork row, standing | n/a | n/a |
| 05 | bokeh foreground disc | tiny, sharp | tiny, sharp |
| 06 | off frame | half in, hero | off frame |
| 07 | off frame | off frame | seated, hero |
| 08 | legend symbol: standing | legend symbol: half | legend symbol: seated, plus a dashed ring for the state (no pin, no document) |
| 09 | still standing, longest shadow | half in | seated |

I use no palette arc, no chained line and no edge-tease.

## 5. Data-in-art mappings
- **Pin insertion depth is the vote stage (ordinal, stated on the key).**
  - Petersburg: seated, adopted on final reading (C87).
  - Sitka: half in, first reading passed per KCAW, final owed (C26, C27, C30).
  - Fairbanks: fully standing, introduced and advanced with no verified vote on the item, hearing January 14th (C35, C37, C38 caution).

  The key says "stage, not amount."
- **Shadow length** is derived physically from needle height under the single key light. The longest shadow on the map always points at the open decision.
- **The 24 tacks on the cork strip are C48:** 23 snow, 1 slate, in one row, same size (ISOTYPE rule), shot with an orthographic camera.
- **Time bars on slide 08 share one flat 2D axis.** None of them uses perspective.
  - Petersburg runs solid from December 14th to September 30th, 2027 (C87 event date, C88).
  - Fairbanks has a solid end at June 30th, 2028 and a dashed start, because the effective date is unset (C44).
  - Sitka is a phantom dash, "one year plus optional six months if final" (C28, C30).
- **Pin positions are gazetteer points, never eyeballed,** and the same points set the coordinate readouts:
  - Fairbanks 64.8378, -147.7164 (64°50'N 147°43'W)
  - Sitka 57.0531, -135.33 (57°03'N 135°20'W)
  - Petersburg 56.8113, -132.9513 (56°49'N 132°57'W)
- **Labels** come only from the gazetteer: Fairbanks, North Pole, Eielson Air Force Base, Sitka, Petersburg, Juneau, Wrangell, Gulf of Alaska. I never label Baranof, Mitkof, the Tanana River or the Alaska Range, because none of them is in the file.
- **No distance is printed.** The Fairbanks to Sitka distance is not a claim, so the deck shows it only as geography.

## 6. Why Alaskans will swipe it to the end
- The object is familiar. Half the audience has stood in front of that glossy relief map in a borough lobby or a classroom, and seeing their own state rendered as a real, lit, touchable object stops the thumb.
- The cover asks a question a child could read: why is one pin standing? Every swipe answers part of it and leaves the next part open.
- Fairbanks readers get a date and a place to show up. Southeast readers see their towns lit as the ones that acted first. Both find themselves on the map.
- Slides 04 and 08 are worth saving: a count you can cite and a map key with all three towns' terms in one frame.

## 7. Feasibility notes
- **New shared module, `assets/js/akvacuum.js`.** It holds the world only: the projection via `SM.projKm`-style conic km, the DEM stack, the exaggeration, the print ramp and halftone, the key light, the pin builder and the camera presets. Each slide owns its own camera, composition and type, following the No.146 lesson (shared world, own picture).
- **Southeast DEM softness at close range.** The state DEM is coarse where Sitka and Petersburg sit.
  - Sample it with a B-spline (`AKPOST.field` or `WL.bspline`), never bilinear.
  - Each slide builds its displaced plane and its print texture (4096) only for its own view.
  - The coast is printed from the 10 m GeoJSON at texture resolution.
  - The softness is honest to the medium, because vacuum forming rounds detail.
  - Cap each close-up so a DEM cell stays under about 4 device px, or blend in a finer Southeast DEM if one is committed.
- **Clearcoat specular washing the copy.** The copy lives on the flat printed sea or the dark wall. The light and camera are placed so the softbox streak lands on the relief away from the copy rects. Measure worst-point contrast. Snow #F4F8FF on offshore #3E6A8A computes to about 5.8:1.
- **Shadow acne on the displaced surface.** Use key elevation 40 (not grazing) and a normalBias of about 0.02. Each pin also gets a contact catcher at its foot. All three pins stand on flat valley or sea-level ground. Declare `data-contacts` through `contact_probe.py`.
- **Gold drift under ACES.** Use `AKPOST.holdInk('#FFC72C')` as the last art operation on any frame where the pin is in the render.
- **Fallback for `webglOK()===false`.** A per-pixel 2D hillshade through the same print ramp, with gradient-solid pins and drawn casts.
- **Legibility (the stale weakness):**
  - Every display line is broken by hand at sense boundaries with an authored `<br>`, as shown above.
  - No text block runs over 6 lines: body copy stays at or under 40 words on a 700 px measure.
  - Every reader-facing string is 28 px or larger, except the fixtures (20 to 22 px).
  - The cover date uses `AK.fitText` with maxLines 1, min 120, max 148.
  - The bottom third is always modelled relief or the cork rail, never empty ground.
- **Text against geometry.** No text ever sits on relief. Map labels carry halos and are DOM with declared leaders, so the canvas holds no text.

## 8. Self-critique
1. **Variety risk, because this is the third map-led deck in four runs** (12-27 sheet over the land, 12-29 waterlines). No.148's own lesson was "pair it with a different medium next time." My answer is a glossy, colourful rendered object instead of an engraved plate, a new palette family and a moving camera instead of a fixed sheet. Still, a scorer may read it as "another Alaska map." If the showrunner has to trade, keep the pin-depth motif and the cork count and lose the statewide relief.
2. **The pin-depth encoding makes a judgement call and leans on thin sources.** Pushing Sitka "half in" asserts a first-reading vote that only KCAW reports (C26, C27). Standing Fairbanks fully up might read as "Fairbanks is behind" rather than "Fairbanks is open." The key has to say "stage, not amount" and attribute Sitka to KCAW, or the art overclaims. Two smaller risks: C48 may already have appeared in No.125, so the showrunner should confirm it is new before slide 04 leads with it, and four of the nine slides are Fairbanks copy on the same dark-wall placement, so those frames need varied camera heights to avoid reading as a template.

Source files read:
- /home/user/alaskaaicarousels/out/2026-12-31/selection.md
- /home/user/alaskaaicarousels/out/2026-12-31/claims.json
- /home/user/alaskaaicarousels/out/2026-12-31/plan.md
- /home/user/alaskaaicarousels/assets/geo/ak-gazetteer.json
- /home/user/alaskaaicarousels/knowledge/TECHNIQUE_LIBRARY.md
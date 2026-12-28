# Replan v2, deck Reel 2026-12-27 (director, room round 0)

Plan: out/2026-12-27/room/scene_plan_v2.json (validate PASS, 0 hard fails, 0 notes). The voice is locked and unchanged, with no re-voice. 15 shots, 0 to 35.0 s, and every cut sits on a lyvo_vice beat.

## What changes in V0Rule.tsx, globally

- **One space.** The film is a dark navy desk, seen from above or at an angle, with the snow kept as a faint top layer. It holds Alaska's map (gazetteer outline via akProject), the open 2025 draft on the left and the sealed final rule on the right. A folder with a clasp across its middle, and the 165 tick ruler lying along its spine. Every shot is a camera move or cut inside this one space. Drop the pale-card-centred-on-navy template.
- **The clause** is one gold page cut to Alaska's outline, a gold hatch fill with a 6 px gold edge and a soft shadow. It is at least 35 percent of frame height in s1-b (about 720 px). It breathes (scale 0.5 to 1.5 percent, period about 3 s) whenever it holds. Same object in every shot, never redrawn or re-entered.
- **Box language.** A dashed, empty box means a date nobody has (PUBLISHED, IN EFFECT, and the dashed Alaska outline on the final's cover). A solid gold box means a fixed date: only the grant due box. Don't use the dashed style for anything else.
- **Remove** the per-shot mono header, the ghosted grant date and clock, the OIRA card, the Federal Register page, the draft quote, the cross-section, LOWER 48, ILLUSTRATIVE ROUTES, NOT FLIGHT DATA and THE NOTICE NEVER NAMES ALASKA.
- **Keep one ILLUSTRATION chip** at 48 px caps, top right, inside x 516 to 900 at y 250. Contrast at least 4.5 to 1.
- **Text.** Every string sits inside x 120 to 900 and y 240 to 1248, at least 48 px. Rows are 56 px, FEBRUARY 19TH is 110 px and the 165 about 300 px. Below y 1248 there is imagery only (the map, documents, ruler and shadows), and it fills the lower frame in every shot.
- **Easing.** No linear easing on position, scale or rotation. Entrances use cubic-bezier(0.05, 0.7, 0.1, 1), moves use (0.2, 0, 0, 1), and two-axis moves travel on an arc.
- **Cue times.** Key every cue to film.json's real word times. The plan's times are the midpoint of the estimate and the real take. The real word each cue keys to is in brackets below.
- **map.json and geo_check.** The new labels are ANCHORAGE, BETHEL and NOME, with a Kotzebue pin and no label. Fairbanks, Dillingham and Kodiak are removed. Rerun `geo_check.py check`.

## Shot by shot

1. **s1-a, 0.00 to 2.49, wide.** Frame 0 must already show all of this.
   - The 165 is about 300 px serif at x 140, y 300 to 560.
   - A ruler of 165 ticks runs across x 140 to 900 at y 680. Its right end is open, with no cap and no date. The gold scan head is already a third of the way along at frame 0.
   - Alaska's map fills x 40 to 1040, y 820 to 1640, with the gold page lying flat on it.
   - DAYS IN REVIEW (56 px) lands under the 165 at 1.399 [days 1.35].
   - The scan head lights the 165th tick and stops at 1.832 [review 1.783], with a tick sfx. Then a slow push down toward the map.
2. **s1-b, 2.49 to 4.37, close** on the gold page, which is already curling at one corner.
   - It peels up off the map at 3.06 [clause 3.05], with its shadow growing and its lifted edge pointing right.
   - 2025 DRAFT, ALASKA SECTION (48 px, top left in the safe zone) lands at 3.701 [draft 3.683].
   - The camera rises with the page.
3. **s1-c, 4.37 to 5.78, medium.**
   - The open draft sits left, with an Alaska-shaped hole in its page. The sealed folder sits right, FINAL RULE on its cover, a clasp, and a dashed Alaska outline.
   - The page swings between them, peaking at 4.967 [limbo 4.917]. KEPT OR CUT? (64 px) lands above it at the same moment, as one signal.
   - The camera eases right. This is new.
4. **s2-a, 5.78 to 7.66, insert** on the ruler along the folder spine, right end still open.
   - A gold end cap slams down on the scan head at 6.526 [finished 6.517], with a clunk sfx and a small camera jolt.
   - WHITE HOUSE REVIEW: DONE (56 px) lands above it.
   - This is the first and only time the ruler closes. It's new, replacing the OIRA card.
5. **s2-b, 7.66 to 10.48, medium.** The camera rises from the spine to the cover, which has FAA DRONE RULE, FINAL printed on it.
   - The page presses at the dashed slot by the clasp at 8.10 [FAA drone rule 7.85 to 8.6].
   - A date stamp strikes the cover at 8.656 [December 8.617] and leaves DECEMBER 22ND in ink. The clasp stays shut.
   - DECEMBER 22ND appears nowhere else in the film. This is new.
6. **s3-a, 10.48 to 12.36, overhead** on the cover. A dashed, empty PUBLISHED box sits beside the clasp.
   - The page pushes into its slot, hits the clasp and bounces back a hand's width at 11.899 [published 11.903], with a paper thud sfx.
7. **s3-b, 12.36 to 13.77, insert** on the lower box, with IN EFFECT printed.
   - Its dashed border draws itself around nothing, finishing at 13.035 [effect 13.003].
8. **s3-c, 13.77 to 15.65, pov** through a reading lens.
   - The lens slides over the cover to the dashed Alaska outline and frosts white at 14.832 [read 14.837]. No text inside the lens.
9. **s4-a, 15.65 to 18.47, reverse.** The camera swings left with the lens across the desk to the open draft, with AUGUST 7TH, 2025 printed at its head.
   - The gold page drops into its hole and fits edge to edge at 17.658 [draft 17.563].
10. **s4-b, 18.47 to 21.76, overhead map,** matched from the page outline to the coastline.
    - Gold spreads from the page edge over the state at 18.812 [affect 18.697].
    - Cyan routes draw from Anchorage to Bethel, Nome and Kotzebue at 19.309 [intrastate 19.263]. Each ends at its town, and none crosses the border.
    - STARTS AND ENDS IN ALASKA (56 px) lands at 19.65.
    - BETHEL and NOME pins drop at 19.996 [aviation 19.997], with a pop sfx. ANCHORAGE is printed from the start, left of its pin.
    - Slow push toward Bethel from 20.0. Scale the map so every label clears x 120 to 900.
    - s4-c is killed.
11. **s5-a, 21.76 to 23.17, wide.** Pull back to show a clear grid sheet, labelled NATIONAL RULE, over Alaska and running off the right edge.
    - A card reading SAME RULE IN ALASKA? pins onto the state at 22.637 [asked 22.623].
12. **s5-b, 23.17 to 26.93, close** on Alaska under the sheet.
    - The grid inside the border lifts and re-spaces into a wider gold grid at 24.437 [differently 24.29]. The grid outside stays put.
    - ALASKA'S OWN VERSION? lands at 25.318 [inside 25.19].
    - The gold piece settles back on the state. L cut out, with the music carrying over.
13. **s6-a, 26.93 to 28.81, wide, from above.**
    - The grant card sits on the top half. USDOT DRONE GRANTS lands at 27.615 [grants 27.687]. Its due box is outlined only.
    - The sealed folder sits on the lower half, with its dashed, empty PUBLISHED box. The gold page sits between them.
    - The due box draws solid gold and its calendar starts flipping at 28.283 [date 28.387]. The page tilts toward it at the same moment.
14. **s6-b, 28.81 to 31.16, insert** on the grant rows, all 56 px and printed from the cut.
    - The rows are GOVERNMENTS ONLY, TRIBAL GOVERNMENTS ELIGIBLE and UP TO 50 PERCENT UNLESS WAIVED. The waiver words sit on the same row, in full, the whole shot (f3).
    - GOVERNMENTS ONLY checks at 28.95 [governments 29.12]. TRIBAL GOVERNMENTS ELIGIBLE checks at 29.444 [Tribal 29.653].
15. **s6-c, 31.16 to 35.00, wide payoff hold.**
    - The grant block sits at y 260 to 600, where the 165 was: FEBRUARY 19TH at 110 px inside the solid gold box.
    - The closed ruler is at y 680. The sealed folder sits at y 760 to 1240 with the PUBLISHED box still dashed, and the gold page leans at its slot (it turns up at 31.40 [apply by 31.32]).
    - The calendar lands at 31.638 [February 31.82], with a chime.
    - 2027, 5 P.M. EASTERN (56 px) lands at 32.96 [twenty 33.087].
    - Pull back to frame 0's height from 32.96. No new text after that.
    - The last frame shares the ruler and page positions with frame 0 for the loop. The film ends at 35.0, so the mixer tail is 0.9 s past the estimate (1.11 s past the real last word). If deck_reel refuses 35.0, put the refusal text in handoff.md.

## Sound
Five effects, all at -26 dB:
- tick at 1.832
- clunk at 6.526
- paper thud at 11.899
- pop at 19.996
- chime at 31.638

## Spoken words
Unchanged. No narration_proposed.json.

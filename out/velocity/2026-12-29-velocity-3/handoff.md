# handoff: 2026-12-29-velocity-3, SCRIPT stage done (velocity-producer-3, 2026-12-30)

## Done and locked
- Room: `out/2026-12-29-velocity-3/room/` initialised (lane velocity). `submit brief` PASSED (23 claims signed,
  C01 to C23, fact_check.by "fact-checker"), `submit beats` PASSED (5 beats, BUT, BUT, BUT, THEREFORE). Round now `voice`.
- `out/velocity/2026-12-29-velocity-3/brief.json`, `beats.json`, `narration.json` (lint `--film` clean, 85 words).
- claims.json is the fact-checker's revised file (23 signed, 12 killed); claims_check PASS 23/23.

## Narration (lines_sha256 cdbc83abd19547d33166d8bd1e5ebeb73d1774ae7cce44bff54124ac844fcbe4, UNSIGNED)
1. Alaska quakes got seven thousand one hundred eighty one test forecasts from six California trained models. (C06, C04, C11)
2. But on California's own later quakes, all six models lost their two main tests to the paper's baseline. (C09, C10)
3. Yet in Alaska, with no retraining, all six edged past that same baseline, though only by a sliver. (C11, C05, C14)
4. Still, the author writes the gain came from quieter alarms when no big quake followed, not foresight. (C18, C19)
5. [pause 0.7] So the single author preprint, written with AI help, calls its own Alaska result descriptive only. (C02, C03, C20, C19)
hook_who "Alaska", hook_stake "Alaska quakes" (both in the first two words, so H3 holds with timing).

## Next step (`director_room.py status` prints)
"for velocity the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) ... voice it
ONCE with Gemini Sulafat ... at 160 to 185 words a minute, then `submit EDITION voice narration.json result.json`".
So: fact-checker signs (brief /home/user/alaskaaicarousels/out/2026-12-29/briefs/4.6-4-fact-checker-3.md), then a
NEW build producer voices (`deck_reel.py --film x --measure --copy copy.json --out x`) and builds.

## Open notes
- PACE RISK: 85 words, estimated 30 to 33 s with the 0.7 s pause, so 155 to 165 wpm against the 160 floor. If the
  measure reads under 160, the picture can't fix it: trim the 0.7 pause to 0.6 or tighten a line before paying for takes.
- round_cap reads 2, not the sheet's 3 (`round_cap()` drops to the floor once review spend hits ten percent of the run).
  Sheet section 2 should say so.
- Picture notes for the build: no ROC gloss, no nats; Core8 is the primary model, never "best" (Phys_G24 scored higher);
  baseline is "ETAS-based", never "standard ETAS"; box 51 to 66 N, 170 to 130 W, no named place; USGS ComCat data only;
  "preprint, one author, written with AI help" on screen; 371 of 7,181 and "M4+ within 7 days and 25 km" on screen.
  Neural nets are not in the voice; if shown, overall slightly above the baseline, below only on deep triggers (40 km+).
- No copy.json yet (deck_reel `--copy` needs one beside narration.json).

## Gemini takes
0 spent (spent() = (0, 0)) of 14 planned for this film; per-post cap 18. Five lines = 5 takes for one full voicing.

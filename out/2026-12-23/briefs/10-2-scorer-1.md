Scorer brief, run 2026-12-23, Phase 10 scoring cycle 2 of at most 2: the CRAFT FLOOR re-score.

You grade the finished deck against `config/scoring_rubric.yaml`. You have Read only, and you can't list a
folder, so every file you need is named below by path. All paths are under /home/user/alaskaaicarousels/.

Why this score exists: cycle 1 (`out/2026-12-23/work/craft_before/score_report.json`, read it) scored 8.485 vs
8.3 but Artwork craft 7.0, under the 8.5 craft floor, so the run owed ONE craft cycle on the frames that report
named in `artwork_weakest_frames`: 03, 04, 09, 01. Those four were repaired, re-rendered, re-qa'd and re-gated.
02, 05, 06, 07 and 08 are byte-identical to cycle 1. Score the WHOLE deck fresh and honestly; do not anchor on
cycle 1's numbers, and do not reward effort, only what the pixels now show.

Revision count: `revision_rounds` = 3 (two pixel rounds plus this craft cycle, of the five-round cap). On the
rubric's iteration ladder that is the 3 band, so the CURRENT THRESHOLD IS 8.0.

Read, in this order:
1. `config/scoring_rubric.yaml` (criteria, weights, hard fails, ladder; total is the plain sum, never /1.10).
2. Renders, each at full size: `out/2026-12-23/render/slide-01.png` through `out/2026-12-23/render/slide-09.png`.
   Zoom tiles (regenerated after the repair): `out/2026-12-23/render/crops/slide-NN-r{1..3}c{1,2}.png` (NN = 01 to 09).
   Feed thumbs: `out/2026-12-23/final/thumbs/slide-NN-thumb.png`. Contact sheet: `out/2026-12-23/final/contact_sheet.png`.
   The pre-repair renders of the four frames, for comparison only: `out/2026-12-23/work/craft_before/render/slide-01.png`,
   `slide-03.png`, `slide-04.png`, `slide-09.png`.
3. `out/2026-12-23/storyboard.md` (dossiers, BUILD RECONCILIATION with its new "Craft cycle" bullet saying exactly
   what changed per frame, and the gate block, re-synced after the repair).
4. `out/2026-12-23/copy.json` and `out/2026-12-23/caption.txt` (unchanged since cycle 1).
5. `out/2026-12-23/claims.json`.
6. `out/2026-12-23/render/machine_qa.json` (verdict WARN, 0 fails) and `out/2026-12-23/render/render_report.json`.
7. `out/2026-12-23/final/assemble_report.json` (pdf_mode vector, 9 slides, pdf 41.06 MB: over the usual 2 to 25 MB
   band, under the 90 MB cap; the hard fail is pdf_mode != vector, which does not apply).
8. Gate evidence: `out/2026-12-23/aggregate_report.json`, `out/2026-12-23/caption_report.json`,
   `out/2026-12-23/freshness.json`, `out/2026-12-23/story_guard.json`.
9. Ledgers: `ledger/topics.json`, `ledger/artwork.json`, `ledger/captions.json`.
10. Pixel review record: `out/2026-12-23/review/pixel-r2-01-02.json` ... `pixel-r2-09.json` (round 2, pre-repair).
11. `out/2026-12-23/run_state.json`, keys `craft_cycle`, `phases.pixel_review` and `phases.flow_review`.

Known context to weigh honestly, neither forgiving nor double counting:
- No critic re-looked at the repaired frames: `run_cost.py review-room` reads AT CAP (12.5 percent of the run on
  review), so you are the only eye on them. Zoom-test 03, 04, 09 and 01 yourself on the crop tiles.
- 08 still repeats 01's map composition and its plan-oblique foot was not repaired (it was not a named frame).
- tonal_arc WARN: 03 (L* 19.2) and 04 (L* 14.8) within 3 L* of the declared peak 06 (L* 17.6). No flow critic ran.

Return ONLY the JSON the scorer agent spec defines, criteria named exactly as the rubric names them, with
`threshold` 8.0 and `artwork_weakest_frames` whenever Artwork craft is under 9. The main session persists your
final message to `out/2026-12-23/score_report_craft.json` (NOT score_report.json: the next phase runner keeps the
better of the two and writes the craft_cycle record).

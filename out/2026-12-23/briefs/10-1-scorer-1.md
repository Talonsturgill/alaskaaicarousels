Scorer brief, run 2026-12-23, Phase 10 scoring cycle 1 of at most 2.

You grade the finished deck against `config/scoring_rubric.yaml`. You have Read only, and you can't list a
folder, so every file you need is named below by path. All paths are under
/home/user/alaskaaicarousels/.

Revision count: `revision_rounds` = 2 (two pixel review rounds used of the five-round cap). On the rubric's
iteration ladder that is the 0-2 band, so the CURRENT THRESHOLD IS 8.3.

The deck: 9 slides, "AI Reads the Gulf of Alaska Seafloor at 12 Percent Error" (document title from copy.json).

Read, in this order:
1. `config/scoring_rubric.yaml` (criteria, weights, hard fails, ladder; total is the plain sum, never /1.10).
2. Renders, each at full size: `out/2026-12-23/render/slide-01.png` through `out/2026-12-23/render/slide-09.png`.
   Zoom tiles for the zoom test: `out/2026-12-23/render/crops/slide-NN-r{1..3}c{1,2}.png` (NN = 01 to 09).
   Feed thumbs: `out/2026-12-23/final/thumbs/slide-NN-thumb.png` (NN = 01 to 09).
   Contact sheet: `out/2026-12-23/final/contact_sheet.png`.
3. `out/2026-12-23/storyboard.md` (dossiers, BUILD RECONCILIATION, and the synced gate block; gate rows were
   re-synced at Phase 10 start and are fresh).
4. `out/2026-12-23/copy.json` (post copy, first comment, every slide string) and `out/2026-12-23/caption.txt`.
5. `out/2026-12-23/claims.json`.
6. `out/2026-12-23/render/machine_qa.json` and `out/2026-12-23/render/render_report.json`.
7. `out/2026-12-23/final/assemble_report.json` (pdf_mode vector, 9 slides, pdf 40.84 MB: over the usual 2 to 25 MB
   band but under the 90 MB hard cap; the rubric hard fail is pdf_mode != vector, which does not apply).
8. Gate evidence: `out/2026-12-23/aggregate_report.json`, `out/2026-12-23/caption_report.json`,
   `out/2026-12-23/freshness.json`, `out/2026-12-23/story_guard.json`.
9. Ledgers: `ledger/topics.json`, `ledger/artwork.json`, `ledger/captions.json`.
10. Pixel review record: `out/2026-12-23/review/pixel-r2-01-02.json`, `pixel-r2-03-04.json`, `pixel-r2-05-06.json`,
    `pixel-r2-07-08.json`, `pixel-r2-09.json` (round 2, the last; round 1 files are the same names with `r1`).
11. `out/2026-12-23/run_state.json`, keys `phases.pixel_review` and `phases.flow_review`.

Known context you must weigh honestly, neither forgiving nor double counting:
- Pixel review stopped at round 2 because `run_cost.py review-room` read AT CAP (10.8 percent of run on review).
  The flow critic was skipped for the same reason. Known shortfalls recorded by the run: 01 plan-oblique sawteeth
  at the wall foot; 03 ridge still an even jointed band (tyre-tread read) and near flank soft; 04 sand halo
  across cell lines, bedrock mottle kept for the qa marks; 09 plain closer to hammered water than sediment.
- tonal_arc WARN: 03 (L* 18.5) and 04 (L* 14.8) sit within 3 L* of the declared peak 06 (L* 17.6). Judge the
  flow yourself from the contact sheet since no flow critic ran.

Return ONLY the JSON the scorer agent spec defines, criteria named exactly as the rubric names them, with
`threshold` 8.3 and `artwork_weakest_frames` whenever Artwork craft is under 9 (slide numbers, most damaging
first, one concrete fix each: the CRAFT FLOOR repairs exactly those frames). The main session persists your
final message to `out/2026-12-23/score_report.json`.

# Brief: scorer, run 2026-12-24, carousel No.143 (Phase 10, scoring cycle 1)

You are the `scorer`. Follow `.claude/agents/scorer.md` exactly and grade against
`config/scoring_rubric.yaml`. Repo root: /home/user/alaskaaicarousels. All paths below are
relative to it. Return ONLY the report-card JSON; the main session persists it to
`out/2026-12-24/score_report.json`.

## Revision count and threshold

- `revision_rounds`: 1 (pixel round 1 critics + round 1 fixes). Scoring cycle 1 of 2.
- Iteration ladder (rubric): rounds 0-2 -> threshold 8.3. Use 8.3.
- Review is AT CAP (run_cost review-room: 10.5 percent of the run against the owner's ten percent),
  so there was no pixel round 2 and no flow critic. Score the deck as it is; do not soften or raise
  any score because of the cap.

## Inputs (read them, do not ask for them pasted)

- Renders: `out/2026-12-24/render/slide-01.png` .. `slide-09.png` (and `slide-NN.canvas.png`),
  zoom crops in `out/2026-12-24/render/crops/` (rNcM tiles, thumb, per-slide json)
- Thumbs: `out/2026-12-24/final/thumbs/slide-01-thumb.png` .. `slide-09-thumb.png`
- Contact sheet: `out/2026-12-24/final/contact_sheet.png`
- PDF and its report: `out/2026-12-24/final/carousel.pdf`, `out/2026-12-24/final/assemble_report.json`
  (pdf_mode vector, 7.34 MB, 9 slides, title from copy.json)
- Storyboard with dossiers, BUILD RECONCILIATION and the freshly synced gate block (lines ~350-375):
  `out/2026-12-24/storyboard.md`
- Copy: `out/2026-12-24/copy.json` (caption, first comment, slides[1..9] with claim_ids),
  `out/2026-12-24/caption.txt`, `out/2026-12-24/caption_report.json`, `out/2026-12-24/captions/critic.json`
- Claims: `out/2026-12-24/claims.json` (lead ferc-cook-inlet-lng, C24-C30), `out/2026-12-24/aggregates.json`,
  `out/2026-12-24/aggregate_report.json`
- Machine QA: `out/2026-12-24/render/machine_qa.json`, `out/2026-12-24/render/render_report.json`
  (full rendered text per slide and the copy_sync quote-mark census by codepoint and face)
- Selection and freshness: `out/2026-12-24/selection.md`, `out/2026-12-24/freshness.json`,
  `out/2026-12-24/story_guard.json`
- Pixel round 1 verdicts: `out/2026-12-24/pixel_review/round1-critic-1.json` .. `round1-critic-5.json`
- Ledgers: `ledger/artwork.json`, `ledger/topics.json`, `ledger/story_guard.json`, `ledger/captions.json`
- Rubric: `config/scoring_rubric.yaml`

## Gate state at hand-off (gate_status --sync, Dec 25)

All PASS except: qa.py WARN (0 fails; 08 parts sheet and 09 placard motifs mostly under opaque DOM),
dossier_check WARN (0 fails, 2 warns), tonal_arc WARN (08 at L* 46.9 is the one spike, the other 8
span L* 12.6 to 22.5), and ship_gate FAIL only because score_report.json does not exist yet.
site_fresh, copy_sync, aggregate (20/20), plan_drift, caption_check, word_ban, bespoke (median
0.087), assemble: PASS.

## Pixel round 1 verdicts (all nine "revise"; fixes applied, NOT re-reviewed)

| slide | critic | round 1 score | encoding at 432 px |
|---|---|---|---|
| 01 | 1 | 7.0 | steel vs white split reads without labels |
| 02 | 1 | 6.0 | white boundary off a cape; 2 miles only from the label |
| 03 | 2 | 6.0 | no: anchor tokens grey-metallic like the platform, platform a 25 px block |
| 04 | 2 | 5.0 | reads as a blue-and-white sled on sand, not an anchor set in the bed |
| 05 | 3 | 5.8 | n/a |
| 06 | 3 | 6.4 | n/a |
| 07 | 4 | 6.0 | yes: short grey run vs long white bar, about 1 to 2 |
| 08 | 4 | 5.5 | two near-equal tiles, honest to 1.126 |
| 09 | 5 | 6.4 | n/a |

Round 1 fixes: deck-wide chassis fixes in `assets/js/akstudy.js` (commit 83e5230c5: fascia lee, rail
groove, table pool and arris, glyph options, plinth edgeShown, platform steel) plus per-slide fixes on
all nine, re-rendered and re-gated. Judge the renders on disk, not the round 1 scores; the round 1
scores describe the pre-fix frames.

## Known shortfalls you must weigh (check each on the render and charge what you see)

1. Slide 03: the legend labels crowd one another.
2. Slide 08: the header wraps to 2 lines at 28 px.
3. Slide 09: the easel's right-foot ground rect samples the object itself, so its contact reading is
   not a true ground measure.
4. dossier_check warns on 02 and 04: each dossier promises a cast shadow (02 lee shadow onto the
   layer below, 04 shank shadow onto the seabed) and neither slide declares data-contacts, so no gate
   measures whether the cast reads.
5. None of the round 1 fixes were re-reviewed by a critic (review cap), and no flow critic ran.

## What the routine needs back

- Every rubric hard fail checked one by one with evidence (transcribe suspect strings yourself).
- `criteria` named exactly as the rubric names them, the plain weighted sum (weights add to 1.10),
  threshold 8.3, `ship`, `weakest_criterion` as a plain string, `one_sentence_fix`.
- `artwork_weakest_frames` (required when Artwork craft is under 9): slide numbers most damaging
  first, one concrete fix each; the CRAFT FLOOR repairs exactly these frames.
- `editor_notes_for_email`: include the review-cap disclosure (one pixel round, no flow critic) and
  any shortfall above that still shows.

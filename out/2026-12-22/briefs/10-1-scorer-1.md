# Scorer brief, run 2026-12-22 (No.142), Phase 10 scoring cycle 1

You are the `scorer`. Grade the finished deck against `config/scoring_rubric.yaml` exactly as your
agent definition says, and return ONLY the report-card JSON as your final message (you have no
Write tool; the phase runner saves it to `out/2026-12-22/score_report.json`). All paths are relative
to `/home/user/alaskaaicarousels`.

## Revision count and threshold

- Revision rounds used: 2 (run_state.json `revision_rounds`). Ladder row 0-2: threshold 8.3.
- This is scoring cycle 1 of at most 2.

## Review history, stated honestly

- Two pixel-critic rounds ran. Round 1 verdicts: `out/2026-12-22/pixel_review/r1-critic-{1..5}.json`.
  Round 2 verdicts: `out/2026-12-22/pixel_review/r2-critic-{1..5}.json`.
- Round 2 scores (all verdict "revise"): 01 6.0, 02 7.0, 03 6.7, 04 6.4, 05 6.6, 06 5.4, 07 6.5,
  08 6.0, 09 6.3.
- After round 2 the showrunner applied one more fix pass to slides 01, 03, 05, 06, 07, 08 and 09
  (shared snow relief rebuilt with a steep lee face, stake detail with grain and rime, pickup yawed
  about 17 degrees with doors open, hollows reworked as shallow pressed bowls, slide 09 rebuilt
  closer) and re-rendered all nine. That pass is described in the storyboard paragraph
  "AFTER PIXEL ROUND 2 (build notes)" (line 404 of `out/2026-12-22/storyboard.md`). NO critic has
  seen it: the review cap was reached, so there was no round 3. Judge the current renders yourself;
  do not assume the round 2 issues are fixed or still open, check each one against the pixels.
- The flow critic did NOT run (review cap). Judge sequence and continuity yourself from the
  contact sheet.
- The deck Reel is still in the director's room (`out/2026-12-22/room/`) and has NOT been rendered.
  It is not part of this score; do not charge the deck for it and do not credit it.

## Read these (by path)

- Renders, full size: `out/2026-12-22/render/slide-01.png` ... `slide-09.png`
- Zoom crops (fresh with the renders): `out/2026-12-22/render/crops/slide-NN-r{1..3}c{1,2}.png`,
  `slide-NN-thumb.png`, `slide-NN.json`
- Feed thumbs: `out/2026-12-22/final/thumbs/slide-01-thumb.png` ... `slide-09-thumb.png`
- Contact sheet: `out/2026-12-22/final/contact_sheet.png`
- Assembly: `out/2026-12-22/final/assemble_report.json` (pdf_mode vector, 3.36 MB, 9 slides)
- Storyboard with the synced GATE STATUS block and BUILD RECONCILIATION: `out/2026-12-22/storyboard.md`
- Copy: `out/2026-12-22/copy.json`, `out/2026-12-22/caption.txt`, `out/2026-12-22/caption_report.json`
- Claims: `out/2026-12-22/claims.json`
- Machine QA: `out/2026-12-22/render/machine_qa.json` (WARN, 0 fails, 14 warns),
  `out/2026-12-22/render/render_report.json` (copy_sync quote census is derived from it)
- Aggregates: `out/2026-12-22/aggregate_report.json`
- Selection and plan: `out/2026-12-22/selection.md`, `out/2026-12-22/plan.md`
- Ledgers: `ledger/artwork.json`, `ledger/topics.json`, `ledger/captions.json`
- Rubric: `config/scoring_rubric.yaml`
- Slide sources if you need to verify a string: `out/2026-12-22/slides/slide-01.html` ... `slide-09.html`

## Gate state at brief time (gate_status --sync, already in the storyboard block)

PASS: render 9/9, dossier_check, reconciled, caption_check (897 chars, hook 76), word_ban, copy_sync
(66 strings), aggregate 16/16, plan_drift, bespoke (median 0.088, drawn 62%), scanner_sync,
ledger_guard, freshness, docket_dates, gas_watch, gas_watch_live, cron_health, site_fresh, assemble,
artifacts. WARN: qa.py (14 warns, 0 fails); tonal_arc (plan puts the peak on 06 at L* 87.1, 7th of 9;
08 holds the lightness peak at L* 94.2). FAIL: ship_gate only, because no score exists yet.

## What to return

Your agent definition's JSON, every rubric criterion named exactly as the rubric names it,
`weighted_total` the plain sum. `artwork_weakest_frames` is required if Artwork craft is under 9:
name the frames you charge, most damaging first, one concrete fix each, because the CRAFT FLOOR
cycle repairs exactly those. Put the review history above (two rounds, unreviewed final pass, no
flow critic, Reel not yet rendered) in `editor_notes_for_email`.

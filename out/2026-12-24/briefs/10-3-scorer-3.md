# Brief: scorer, run 2026-12-24, carousel No.143 (Phase 10, scoring round 3)

START ONLY AFTER the round 3 fixes in `out/2026-12-24/fix_list_round3.md` have been applied,
re-rendered and re-gated, and `revision_rounds` in `out/2026-12-24/run_state.json` reads 3. The
runner that applies them fills in the "What changed" section below before this brief is used.

You are a NEW `scorer`. You did not score rounds 1 or 2. Follow `.claude/agents/scorer.md` exactly
and grade against `config/scoring_rubric.yaml`. Repo root: /home/user/alaskaaicarousels. All paths
below are relative to it. Return ONLY the report-card JSON; the main session persists it.

## This is round 3, after 7.92 and 8.08

- Round 1 gave 7.92 (art 6); round 2 gave 8.08 (art 7), no hard fails, ship false. Both reports are
  saved verbatim: `out/2026-12-24/score_report_round1.json`, `out/2026-12-24/score_report_round2.json`.
  Read them, then judge the renders on disk now. Score what you see: do not anchor on earlier rounds
  and do not raise a score because a fix was attempted. Charge anything still broken.
- `revision_rounds`: 3 (pixel round 1, the craft cycle, this below-threshold round). The rubric's
  iteration ladder sets the threshold at 8.0 for 3 rounds. Use 8.0, and write it in `threshold`.
  The ladder relaxes the threshold, never the scores.
- The ship gate refused round 2 ("scored 8.08 against a threshold of 8.30. This run does NOT stop
  here.") and named the work order: the scorer's one_sentence_fix on 04, then frames 04, 09, 06, 02.

## Honest disclosures (put them in editor_notes_for_email)

- Review is AT CAP (run_cost review-room about 10.5 percent of the run against the owner's ten
  percent). One pixel-review round ran (round 1); no flow critic ran; no pixel critic has seen the
  round 1, round 2 or round 3 fixes. You are the only eyes on them.

## What changed since round 2

(The fixing runner writes this: per slide, what changed, whether copy or claims changed, and the
gate state at hand-off from `gate_status --sync`.)

## Inputs (read them, do not ask for them pasted)

- Renders: `out/2026-12-24/render/slide-01.png` .. `slide-09.png` (and `slide-NN.canvas.png`),
  zoom crops in `out/2026-12-24/render/crops/`
- Thumbs: `out/2026-12-24/final/thumbs/slide-01-thumb.png` .. `slide-09-thumb.png`
- Contact sheet: `out/2026-12-24/final/contact_sheet.png`
- PDF and its report: `out/2026-12-24/final/carousel.pdf`, `out/2026-12-24/final/assemble_report.json`
- Slide sources: `out/2026-12-24/slides/slide-NN.html`
- Storyboard with dossiers, BUILD RECONCILIATION and the synced gate block: `out/2026-12-24/storyboard.md`
- Copy: `out/2026-12-24/copy.json`, `out/2026-12-24/caption.txt`, `out/2026-12-24/caption_report.json`,
  `out/2026-12-24/captions/critic.json`
- Claims: `out/2026-12-24/claims.json` (C24-C30), `out/2026-12-24/aggregates.json`,
  `out/2026-12-24/aggregate_report.json`
- Machine QA: `out/2026-12-24/render/machine_qa.json`, `out/2026-12-24/render/render_report.json`
- Selection and freshness: `out/2026-12-24/selection.md`, `out/2026-12-24/freshness.json`,
  `out/2026-12-24/story_guard.json`
- Pixel round 1 verdicts: `out/2026-12-24/pixel_review/round1-critic-1.json` .. `-5.json`
- Fix list for this round: `out/2026-12-24/fix_list_round3.md`
- Ledgers: `ledger/artwork.json`, `ledger/topics.json`, `ledger/story_guard.json`, `ledger/captions.json`
- Rubric: `config/scoring_rubric.yaml`

## What the routine needs back

- Every rubric hard fail checked one by one with evidence (transcribe suspect strings yourself).
- `criteria` named exactly as the rubric names them, the plain weighted sum (weights add to 1.10,
  never normalise), threshold 8.0, `ship`, `weakest_criterion` as a plain string, `one_sentence_fix`.
- `artwork_weakest_frames` (required when Artwork craft is under 9): slide numbers most damaging
  first, one concrete fix each.
- `editor_notes_for_email`: the disclosures above, any shortfall that still shows, and the posting
  note from round 2 if it still holds (no claim ties the deck to AI or data centers; the Railbelt
  stake is unstated).
- Do not write `craft_cycle`; the runner keeps the record from rounds 1 and 2.

# Brief: scorer, run 2026-12-25 (phase 10, scoring cycle 1)

Agent: `scorer` (.claude/agents/scorer.md). Read-only. Return the report card as JSON in your final
message; the main session persists it to out/2026-12-25/score_report.json.

Repo: /home/user/alaskaaicarousels. Grade against config/scoring_rubric.yaml, every hard fail checked
one by one with evidence, weighted total as the plain sum (weights add to 1.10, never divide).

Read, by path:
- Renders: out/2026-12-25/render/slide-01.png ... slide-07.png (2160x2700), thumbs
  out/2026-12-25/render/crops/slide-0N-thumb.png (432 px), contact sheet
  out/2026-12-25/final/contact_sheet.png
- out/2026-12-25/storyboard.md (gate block re-synced after the last edit, BUILD RECONCILIATION
  includes six "(flow round)" rows)
- out/2026-12-25/copy.json, out/2026-12-25/caption.txt, out/2026-12-25/caption_report.json
- out/2026-12-25/claims.json (deck uses C01 to C07)
- out/2026-12-25/render/machine_qa.json (WARN, 0 fails: 02 label ring touches art 3 percent, verify
  "0.12 RADIANS" on slide 02 is not crossed), out/2026-12-25/render/render_report.json
- out/2026-12-25/final/assemble_report.json (vector PDF, 8.38 MB, 7 slides)
- out/2026-12-25/aggregate_report.json, out/2026-12-25/flow_review.json (round 1: 7.0, revise,
  art predicted 7.0; its fixes were applied as this run's craft work)
- Ledgers: ledger/topics.json, ledger/artwork.json, ledger/captions.json
- Quote census: copy_sync_check output (all quote marks U+0027, straight)

State for the report:
- revision_rounds: 3 of 5 used (pixel round 1, pixel round 2, flow round 1). Review room is AT CAP
  (10.2 percent of the run): no further critic rounds this run.
- List `artwork_weakest_frames` with one concrete change each, and a `one_sentence_fix`, so the
  craft floor (art under 8.5) can run its one cycle if the main session can still afford it.
- The 0.06 and 0.12 radian figures are two figures from the paper, never one split; judge that the
  deck never relates them beyond slide 04's label.

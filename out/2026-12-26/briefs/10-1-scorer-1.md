# Brief: scorer, run 2026-12-26 (carousel No.145, "The Annunciator Ledger"; phase 10, scoring cycle 1)

Agent: `scorer` (.claude/agents/scorer.md). Read-only. Return the report card as JSON in your final
message; the main session persists it to out/2026-12-26/score_report.json.

Repo: /home/user/alaskaaicarousels (every path below is relative to it). Grade against
config/scoring_rubric.yaml, every hard fail checked one by one with evidence, weighted total as the
plain sum (weights add to 1.10, never divide).

Before you are started, the Phase 10 runner re-syncs the gate block (gate_status.py --sync) and
applies any flow-round fix; if a flow fix changed a slide, the runner notes it at the end of
out/2026-12-26/HANDOFF.md and in the storyboard's BUILD RECONCILIATION ("flow round" rows).

Read, by path:
- Renders: out/2026-12-26/render/slide-01.png ... slide-07.png (2160x2700). Thumbs (432 px):
  out/2026-12-26/final/thumbs/slide-01-thumb.png ... slide-07-thumb.png. Contact sheet:
  out/2026-12-26/final/contact_sheet.png. Native crops for texture: out/2026-12-26/render/crops/.
- out/2026-12-26/storyboard.md (header, claims index, CRAFT PLAN, seven dossiers, BUILD
  RECONCILIATION with pixel round 1 and round 2 rows, and the gate block)
- out/2026-12-26/copy.json, out/2026-12-26/caption.txt, out/2026-12-26/caption_report.json
- out/2026-12-26/claims.json (the slides use C09 to C16 and C18 to C23)
- out/2026-12-26/render/machine_qa.json (WARN, 0 fails, 28 warns: tiny-text warns on 04's labels,
  safe-zone counter warns, contact dL comfort warns), out/2026-12-26/render/render_report.json
- out/2026-12-26/final/assemble_report.json (vector PDF, 7 slides)
- out/2026-12-26/aggregate_report.json
- out/2026-12-26/flow_review.json (written by the flow critic before you; its verdict and craft
  block are context, never a substitute for your own read of every frame)
- out/2026-12-26/p8/tonal_flow.txt (tonal census: 03 peak, 07 darkest, PASS)
- Ledgers: ledger/topics.json, ledger/artwork.json, ledger/captions.json
- Quote census: out/2026-12-26/p8/copy_sync_r3.txt (every quote mark U+0027, straight; Manrope and
  Unbounded draw it slanted, so a curly-looking mark is not a finding)

State for the report:
- revision_rounds: read run_state.json `revision_rounds` (2 at the end of Phase 8: pixel round 1
  and pixel round 2 fixes; a flow round, if one ran, makes it 3). Threshold from the rubric ladder
  for that count. The pixel review budget is spent; no more per-slide critic rounds this run.
- List `artwork_weakest_frames` with one concrete change each, and a `one_sentence_fix`, so the
  craft floor (art under 8.5) can run its one cycle.
- Slide 07's headline is a question by design (the close); the NUMBER FIRST rule binds captions
  and the first spoken Reel line, not slide headlines. Slide 03's body says "This is
  control-system security, not AI": judge that it is sourced and honest, not that it departs
  from the brand's beat.

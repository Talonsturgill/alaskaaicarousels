# Scorer brief: run 2026-12-17 (CIPLink deck), Phase 10 scoring cycle 1

Read `.claude/agents/scorer.md` for your method and output, then grade the finished package against
`config/scoring_rubric.yaml`. Repo root: /home/user/alaskaaicarousels. Everything is under
`out/2026-12-17/` unless named otherwise.

Inputs (read them; nothing is pasted here):
- Renders: `render/slide-01.png` to `render/slide-09.png` (1080x1350), crops in `render/crops/`.
- Final package: `final/carousel.pdf`, `final/contact_sheet.png`, `final/thumbs/`, `final/assemble_report.json` (vector, 5.66 MB, 9 slides).
- Plan and record: `storyboard.md` (BUILD RECONCILIATION and GATE STATUS block synced just now), `plan.md`, `copy.json`, `caption.txt`, `caption_report.json` (PASS, 900 chars), `claims.json`.
- Machine checks: `render/machine_qa.json` (0 fails, warns only), `render/render_report.json`, `aggregates.json`.
- Review record: `review/pixel-r1-01-02.json`, `review/pixel-r1-03-04.json`, `review/pixel-r1-05-06.json`, `review/pixel-r1-07-08.json`, `review/pixel-r1-09.json` (round 1; all fixes applied and re-rendered).
- Ledgers: `ledger/topics.json`, `ledger/artwork.json`, `ledger/captions.json`.

Context the orchestrator owes you:
- Revision rounds used: 1 (`run_state.json` revision_rounds). Threshold by the ladder: 8.3.
- Pixel round 2 and the flow critic did not run: `run_cost.py review-room` was AT CAP (START rule 10). Judge the frames yourself; their absence is not a defect to score.
- Fact fix applied after review: the Reel room's fact-checker ruled (`reel/sign5.json`, C111) that no claim names the prequalification respondents as "cable suppliers". The caption, Instagram caption, slide 02 body and PDF document_title now say "Prequalification answers are due December 22nd" / "CIPLink takes prequalification answers with ..." (C44, C45). Logged in copy.json `slide_copy_corrections`. Slide 02 re-rendered, qa.py 0 fails, copy_sync PASS, bespoke PASS, re-assembled.
- Open gate rows you will see: `site_fresh` FAIL (docs/ rebuilt in the ship phase, not a deck defect), `ship_gate` FAIL (waits on your report), `tonal_arc` WARN (sheet spans L* 86.8 to 90.4), gas_watch_live and cron_health WARN (upstream, not the deck).
- Known shortfalls kept from round 1: slide 01 leg 380 px vs the planned 520, slide 04 depth stripes, the tonal arc.

Do not open or judge `out/2026-12-17/reel/`. You have no Write tool: return ONLY the report-card JSON
as your final message, with `artwork_weakest_frames` filled whenever Artwork craft is under 9. The
orchestrator saves it to `out/2026-12-17/score_report.json`.

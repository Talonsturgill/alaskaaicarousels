# Brief: scorer, run 2026-12-25 (phase 10, scoring cycle 2, after the craft cycle)

Agent: `scorer` (.claude/agents/scorer.md). A fresh scorer. Read-only. Return the report card as
JSON in your final message; the main session persists it to out/2026-12-25/score_report.json.
Score what is on disk now, from scratch. Do not open out/2026-12-25/score_report.json,
out/2026-12-25/craft_cycle.json or any file under out/2026-12-25/briefs/ other than this one.

Repo: /home/user/alaskaaicarousels. Grade against config/scoring_rubric.yaml, every hard fail checked
one by one with evidence, weighted total as the plain sum (weights add to 1.10, never divide).

Read, by path:
- Renders: out/2026-12-25/render/slide-01.png ... slide-07.png (2160x2700), thumbs
  out/2026-12-25/render/crops/slide-0N-thumb.png (432 px), contact sheet
  out/2026-12-25/final/contact_sheet.png
- out/2026-12-25/storyboard.md (gate block re-synced after the last edit; BUILD RECONCILIATION
  includes six "(craft cycle)" rows naming what changed on 01 to 06)
- out/2026-12-25/copy.json, out/2026-12-25/caption.txt, out/2026-12-25/caption_report.json
- out/2026-12-25/claims.json (deck uses C01 to C07)
- out/2026-12-25/render/machine_qa.json (WARN, 0 fails: 02 label ring touches art 3 percent, verify
  "0.12 RADIANS" on slide 02 is not crossed), out/2026-12-25/render/render_report.json
- out/2026-12-25/final/assemble_report.json (vector PDF, 7 slides)
- out/2026-12-25/aggregate_report.json, out/2026-12-25/flow_review.json (the earlier flow round;
  its fixes are already in)
- Ledgers: ledger/topics.json, ledger/artwork.json, ledger/captions.json
- Quote census: copy_sync_check output (all quote marks U+0027, straight)

State for the report:
- revision_rounds: 4 of 5 used (pixel round 1, pixel round 2, flow round 1, the craft cycle). The
  review room is at cap: no further critic rounds this run.
- Give the Artwork craft score on its own evidence; the run records it as art_after and keeps the
  better version. List `artwork_weakest_frames` and a `one_sentence_fix` as usual.
- The 0.06 and 0.12 radian figures are two figures from the paper, never one split; judge that the
  deck never relates them (slide 04 draws them on separate vertices facing opposite ways, under the
  guard tag). Fact locks: near Fairbanks; no AI claim about the December 20th paper.

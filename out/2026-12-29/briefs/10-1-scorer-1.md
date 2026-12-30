# Scorer brief, run 2026-12-29, carousel No.148 (Phase 10, scoring cycle 1)

You are the `scorer` (.claude/agents/scorer.md). Read every input below yourself, then return ONLY the
report-card JSON your agent file specifies. You have no Write tool; the next phase runner persists your
JSON to out/2026-12-29/score_report.json. Never pass a model or effort anywhere.

Revision rounds used: 3 of 5 (round 1 showrunner art pass, rounds 2 and 3 art rounds; round 3's close-out
fixed 05's lay beading and moved 06's KODIAK ISLAND label onto quiet sea). Ladder threshold at 3 rounds:
8.0 (config/scoring_rubric.yaml). Craft floor: Artwork craft under 8.5 owes one craft cycle, so name
`artwork_weakest_frames` precisely (slide number, problem, one concrete fix each).

Inputs (all under /home/user/alaskaaicarousels):
- Rubric: config/scoring_rubric.yaml
- Renders, full size: out/2026-12-29/render/slide-01.png to slide-09.png (2160x2700, 2x of 1080x1350)
- Native crops for texture (read these unscaled, never judge texture from a downscale):
  out/2026-12-29/render/crops/ (six tiles per slide; slide-NN-thumb.png is the 432 px feed thumb)
- Feed thumbs: out/2026-12-29/final/thumbs/slide-NN-thumb.png; contact sheet: out/2026-12-29/final/contact_sheet.png
- Assembly: out/2026-12-29/final/assemble_report.json (pdf vector, 21.82 MB, 9 slides)
- Storyboard with dossiers, CRAFT PLAN, BUILD RECONCILIATION and the synced gate block: out/2026-12-29/storyboard.md
- Copy and caption: out/2026-12-29/copy.json, out/2026-12-29/caption.txt, out/2026-12-29/caption_report.json
- Claims: out/2026-12-29/claims.json; aggregates: out/2026-12-29/aggregates.json, out/2026-12-29/aggregate_report.json
- Machine QA: out/2026-12-29/render/machine_qa.json (WARN, 0 fails, 7 warns; its `reuse` block is the reuse census)
- Earlier reviews, for context only (they describe older renders): out/2026-12-29/pixel_review/round2-slide-NN.json,
  out/2026-12-29/flow_review.json (flow read after round 2, verdict revise)
- Ledgers: ledger/artwork.json, ledger/topics.json, ledger/captions.json
- Selection and story: out/2026-12-29/selection.md

Machine census you would otherwise re-derive (from this phase's runs):
- Tonal arc (tonal_arc_check): 01 8, 02 10, 03 11, 04 8, 05 11, 06 6, 07 17, 08 12, 09 5 L*; peak 07 PASS,
  darkest 09 PASS, span 12.0; WARN plateau (8 of 9 frames inside L* 5.4 to 12.1).
- bespoke_check PASS: median pairwise art similarity 0.117, max pair 0.221, drawn share 90 percent.
- copy_sync PASS 74 strings; aggregate PASS; plan_drift PASS 0 drifts; dossier_check PASS 9/9;
  caption_check PASS 881 chars; word_ban PASS.
- Quote-mark census (copy_sync_check): every quote mark in the source is straight U+0027 or U+0022.
  Manrope draws U+0027 comma-shaped and JetBrains Mono is straight; a curly-looking mark in Manrope is not a
  finding. Run `python3 scripts/copy_sync_check.py --copy out/2026-12-29/copy.json --render-report
  out/2026-12-29/render/render_report.json` output is summarised here because you cannot run it.
- Known qa warns: 01 and 04 and 06 authored line breaks ending on 'the', 'AI', 'of'; 04 and 05 small canvas
  ink near headline line 2; 06 breather lower third (declared data-breather); 08 SELDOVIA inside 80 px margin.

Name every criterion exactly as the rubric does; weighted_total is the plain sum (weights add to 1.10).

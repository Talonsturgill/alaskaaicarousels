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

Written by the fixing runner. No pixel critic re-reviewed any of these frames: review is at its cap
(run_cost review-room about 10.5 percent), so the only checks after the fixes are the machine gates
below and the runner's own look at each re-render. Judge the pixels yourself.

- Slide 04 (copy CHANGED, claims not). Anchor rebuilt as a drag-embedment form: broad shouldered
  fluke with a chisel tip bevelled in two thinner steps, a centre ridge and two stiffening ribs on
  its back, twin shank plates that taper from a long root to a narrow eye about 34 degrees to the
  fluke, forward shackle; the fins came off. Camera dropped to a low eye (0, 0.13, 0.74), fov 28, so
  the bed and the cut face read from one height; key raised to el 52 so the shank's cast lies flat
  on the bed behind the anchor (data-contacts re-declared on the new cast). Anchor yawed 13 degrees
  and scaled down so the fluke's back shows and the whole object sits in frame. The 29 ghost ticks,
  their `__akAssert` and the half-dome fan glyph were removed. Headline was "Up to 30 of these, set
  into the seafloor." and is now "Up to 30 of these would moor the floating unit." (C27 only: "The
  floating storage and regasification unit would be moored with up to 30 drag-embedment anchors";
  copy.json slides[4] lines and claim_ids updated, storyboard updated). Known left: a light
  vertical rectangle where the cut plane slices the far shank plate (the clipped plate's inside face)
  still shows mid-shank; the bed above the anchor is a large quiet field.
- Slide 09 (no copy change). Board thickness 10 to 16 px on the top and lee side, a diagonal key
  gradient across the face, the easel mast now rises clear above the board with a crossbar behind it
  and a top clamp gripping the board's top edge with its own soft cast on the face; the 4 px gold UI
  edge became an inlaid 2.5 px rule 16 px inside the edge, set in a groove (dark cut, lit lip), the
  Polaris moved onto the rule's corner. Feet contacts unchanged. Not done: the face is still dark
  resin, not paper.
- Slide 06 (no copy change). Key moved to the side (az 285, el 38), sky fill halved, lamp fill and
  env lowered, bounce kept weaker, so the barrel's lower half falls into a core shade; the terminator
  is clearer than round 2 but still soft. A lower key (el 22) was tried and rejected because the
  ground under the pipe went black and the skid's cast stopped reading (qa FAIL). The flat blue
  cleared-strip stroke behind the open end is gone: the strip is now scraped ground, the tundra
  texture brightened and noise-broken, so the textured ground continues behind the pipe.
- Slide 02 (no copy change). Platform glyph about 1.5x (34 px deck, legs, module, helideck, crane)
  with a stronger lit rim on the lamp sides, uncertainty ring r 26 to r 40; still unlabelled and
  marked approximate (C26 only). The water-step lit rims and lee shades fade out within about 75 to
  150 design px of the platform, so the lines left in that channel are the faint 2-mile locus and
  the dimension, which is now drawn over the ring. geo checks inside qa clean. Contacts re-declared.
  At this scale 2 miles is about 48 px, so the visible dimension between coast and deck is short.
- Not fixed this round: slide 08's tonal spike (L* 43.3, tonal_arc WARN), 07 re-saying 05 plus 06,
  02's map labels sitting on contour strokes, the dim alaskaaihq.com fixture.

Gate state at hand-off (`gate_status --sync`): render PASS 9/9, qa.py WARN 0 fails 2 warns (08 and
09 motif rects mostly under DOM), dossier_check PASS, reconciled PASS, caption_check PASS,
word_ban PASS, copy_sync PASS 83 strings, aggregate PASS 20/20, plan_drift PASS, tonal_arc WARN
(08), bespoke PASS 0.061, site_fresh PASS, assemble PASS (vector PDF 7.5 MB, 9 thumbs); score and
ship_gate FAIL only because round 3 is unscored. `revision_rounds` is 3 in run_state.json.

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

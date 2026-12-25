# Brief: scorer, run 2026-12-24, carousel No.143 (Phase 10, scoring cycle 2 of 2)

You are a NEW `scorer`. You did not score round 1. Follow `.claude/agents/scorer.md` exactly and
grade against `config/scoring_rubric.yaml`. Repo root: /home/user/alaskaaicarousels. All paths
below are relative to it. Return ONLY the report-card JSON; the main session persists it to
`out/2026-12-24/score_report.json`.

## This is round 2, after a 7.92

- Round 1 (a different scorer) gave 7.92 against 8.3: no hard fails, Artwork craft 6 (the weakest
  criterion), ship false. Its full report is saved verbatim at `out/2026-12-24/score_report_round1.json`.
  Read it, then judge the renders on disk now. Score what you see: do not anchor on round 1, and do
  not raise a score because a fix was attempted. Charge anything still broken.
- `revision_rounds`: 2 (pixel round 1 + this craft cycle). Iteration ladder: rounds 0-2 -> threshold
  8.3. Use 8.3. This is the last scoring cycle (max 2).
- The CRAFT FLOOR cycle ran once on the frames round 1 listed in `artwork_weakest_frames`. If
  Artwork craft is still under 8.5 the deck ships as is after this score (one cycle, never more),
  so make `artwork_weakest_frames` and `editor_notes_for_email` say honestly what still shows.

## Honest disclosures (put them in editor_notes_for_email)

- Review is AT CAP (run_cost review-room about 10.5 percent of the run against the owner's ten
  percent). Only one pixel-review round ran (round 1, all nine "revise"); no flow critic ran.
- The round 1 pixel fixes and this round's craft fixes were NOT re-reviewed by any pixel critic.
  You are the only eyes on them.

## What changed since round 1 (slides 02, 03, 04, 06, 08, 09; copy unchanged, no new claim)

No slide string, caption or claim changed (copy_sync PASS on the same 83 strings). Slides 01, 05, 07
are byte-identical to what round 1 scored. Round-1 sources and renders are kept for comparison at
`/tmp/claude-0/-home-user-alaskaaicarousels/a59cbfb1-11a1-5b33-95ba-712e979c2b2d/scratchpad/render_r1/`
(may be cleared; the round 1 report describes them).

1. 04 (round 1's one_sentence_fix): the cut plane now runs down the anchor's centre line, so the
   visible half-anchor and its section meet at the same mudline. The fluke dives tip first, about
   three quarters under the bed; its trailing edge breaks the surface and the buried part continues,
   aligned, in the cut face (fluke and ridge one solid in section). The face's top edge follows the
   bed's own profile, with a lip of displaced sediment ahead of where the shank enters, low berms,
   a shallow trench behind, darkened churned sediment, and a calmer bed near the anchor. Key moved
   to az 222 el 34 so the shank's cast lands on the bed behind it; declared in data-contacts
   (dL about 9.5). A multiply lamp pool now falls off from the anchor, so the ripple field above it
   reads as floor in the dark rather than a texture filling the frame.
2. 02: land is now the study model's warm stone board against teal resin water, with a lit coast
   rim. The Osprey Platform is a steel glyph (deck, jacket legs, module block, helideck ring, crane
   boom, cast on the water away from the lamp, declared in data-contacts, dL about 20). Its position
   follows C26 only: it sits on the 2-mile line offshore of the cape's tip. C26 gives a distance and
   no bearing, and the gazetteer has no platform entry, so the glyph is unlabelled and marked
   approximate with a dashed uncertainty ring and only a short faint run of the 2-mile locus beside
   it. The full dashed iso-line that read as a coastline is gone. A dimension runs from the nearest
   point of West Foreland's coast to the platform (measured on the DEM: the platform sits on the
   chamfer-distance 2-mile line, so the dimension reads about 2 miles at the map scale), and the ABOUT 2 MI leader lands on its midpoint. Every place label still comes from
   `assets/geo/ak-gazetteer.json` through AKGeo.place; `geo_check.deck_problems` returns none.
3. 08: the tiles are cast resin plates (thicker body, 5 px bevel lit and shaded, top arris
   highlight, specular sweep, casting bubbles, two-part contact shadow; both declared, dL 22 and 13).
   The slate pool and the paper were pulled down in value (slide L* 46.9 -> 43.3; tonal_arc still
   WARN, 08 is still the one spike). Tile captions now clear the guard line by 34 px (was about 11).
   The kicker is one line (letter-spacing -0.01em, no copy change).
4. 03: the legend moved to the open lower left, a two-row key with each label at the margin and its
   cube just right of it, clear of the ring and its tokens; the parts tray (30 pockets, still
   counted 30/30) took the lower right. No label sits over the anchor ring. Cube contacts re-measured.
5. 06: the pipe has a mill coating (epoxy orange peel and draw streaks as colour and bump, the ERW
   seam on the upper flank, a faint stencilled joint mark of ticks and an inspection ring, no words),
   the key rides higher with lower fills so the cylinder carries a terminator and a weaker reflected
   underside, and a second skid sits under the left end in frame. Skid contact re-measured.
6. 09: the slab's front face has its own bevel and it now sits on a real ledge (lit shelf top,
   tight contact line and forward shadow, front face with lit arris, shelf shadow on the legs). The
   easel foot contacts now measure the table on each foot's OUTER side, so no ground rect samples
   the easel or the pool between the feet (dL 14.8 and 13.2).

## Gate state at hand-off (gate_status --sync)

All PASS except: qa.py WARN (0 fails; 08 parts sheet 45 percent and 09 placard 40 percent of motif
rect clear of DOM), tonal_arc WARN (08 at L* 43.3 against 11.6 to 18.6), and score / ship_gate FAIL
only because the score on file is round 1's 7.92. dossier_check is now PASS (0 warns; round 1's two
undeclared casts on 02 and 04 are declared). site_fresh, copy_sync (83 strings), aggregate (20/20),
plan_drift, caption_check, word_ban, bespoke (median 0.064), assemble (vector, 7.44 MB, 9 slides):
PASS.

## Inputs (read them, do not ask for them pasted)

- Renders: `out/2026-12-24/render/slide-01.png` .. `slide-09.png` (and `slide-NN.canvas.png`),
  zoom crops in `out/2026-12-24/render/crops/`
- Thumbs: `out/2026-12-24/final/thumbs/slide-01-thumb.png` .. `slide-09-thumb.png`
- Contact sheet: `out/2026-12-24/final/contact_sheet.png`
- PDF and its report: `out/2026-12-24/final/carousel.pdf`, `out/2026-12-24/final/assemble_report.json`
- Slide sources (each round 2 change is commented "round 2" in place): `out/2026-12-24/slides/slide-NN.html`
- Storyboard with dossiers, BUILD RECONCILIATION and the freshly synced gate block:
  `out/2026-12-24/storyboard.md`
- Copy: `out/2026-12-24/copy.json`, `out/2026-12-24/caption.txt`, `out/2026-12-24/caption_report.json`,
  `out/2026-12-24/captions/critic.json`
- Claims: `out/2026-12-24/claims.json` (C24-C30), `out/2026-12-24/aggregates.json`,
  `out/2026-12-24/aggregate_report.json`
- Machine QA: `out/2026-12-24/render/machine_qa.json`, `out/2026-12-24/render/render_report.json`
- Selection and freshness: `out/2026-12-24/selection.md`, `out/2026-12-24/freshness.json`,
  `out/2026-12-24/story_guard.json`
- Pixel round 1 verdicts (pre-fix frames): `out/2026-12-24/pixel_review/round1-critic-1.json` .. `-5.json`
- Round 1 score: `out/2026-12-24/score_report_round1.json`
- Ledgers: `ledger/artwork.json`, `ledger/topics.json`, `ledger/story_guard.json`, `ledger/captions.json`
- Rubric: `config/scoring_rubric.yaml`

## What the routine needs back

- Every rubric hard fail checked one by one with evidence (transcribe suspect strings yourself).
- `criteria` named exactly as the rubric names them, the plain weighted sum, threshold 8.3, `ship`,
  `weakest_criterion` as a plain string, `one_sentence_fix`.
- `artwork_weakest_frames` (required when Artwork craft is under 9): slide numbers most damaging
  first, one concrete fix each.
- `editor_notes_for_email`: the disclosures above, any shortfall that still shows, and the posting
  note from round 1 if it still holds.
- Do not write `craft_cycle`; the runner records it from your Artwork score (art_before 6).

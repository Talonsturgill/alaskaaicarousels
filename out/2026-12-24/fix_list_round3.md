# Fix list, round 3 (Phase 10 -> Phase 8 work order), run 2026-12-24, No.143

Source: `out/2026-12-24/score_report.json` (round 2 scorer, installed verbatim plus craft_cycle
{frames [4,2,8,3,6,9], art_before 6, art_after 7}). 8.08 against 8.3, no hard fails, ship false.

Gate words (`python3 scripts/ship_gate.py --run-dir out/2026-12-24`, exit 1):
"SHIP GATE: STOP -- scored 8.08 against a threshold of 8.30. This run does NOT stop here."
"Go back to Phase 8, fix them, re-render, re-run the gates and re-score."
gate_status row: "[FAIL] ship_gate scored 8.08 against a threshold of 8.30. This run does NOT stop
here. ITERATE, do not stop. weakest: Story arc & swipe momentum"

Why another round although phase_10 says "Max 2 scoring cycles": the ship gate is a FAIL row that
the run may not stop on, prompts/rules/run.md says "Repeat until it clears", and the ROUND_CAP is 5
with 2 rounds used. The craft floor is CLOSED (one cycle recorded); this round is the below-threshold
work order, not a second craft cycle. After this round `revision_rounds` is 3, and the rubric's
iteration ladder sets the threshold at 8.0 for 3 rounds (7.7 at 4+, "ship best version, flag
shortfall in email"). Never alter a score; keep the higher-scoring version if the round does not help.

## The work order (scorer's one_sentence_fix first, then artwork_weakest_frames in its order)

1. Slide 04 (weakest criterion Story arc, plus art frame 1). The scorer's fix: "Give slide 04 a job
   and a believable object at once."
   - Object: rebuild the anchor as a real drag-embedment form: tapered shank, broad fluke at about
     30 to 50 degrees to the shank, stiffening ribs, bevelled tip.
   - Camera: lower it so the bed and the cut face share one eye height; the shank's cast lies flat
     on the bed behind it (no vertical ribbon running up the background like a crack). Re-declare
     the cast in data-contacts.
   - Remove or label the stray lower-left rail ticks and the half-dome glyph.
   - Job: the beat now restates the 30. The scorer asks for "a new verified specific about the
     anchor spread". Use only a verified claim. C27 is already verified and carries what the anchors
     do ("The floating storage and regasification unit would be moored with up to 30 drag-embedment
     anchors spread over about 250 acres of seafloor"), so a headline that says what the 30 hold
     (the floating terminal) is a new beat on an existing claim id. Any fact not in claims.json needs
     a fact-checker first: write a brief and stop rather than invent. If the headline changes, update
     copy.json slides[4] (lines + claim_ids), then copy_sync, caption_check --copy, word_ban,
     plan_drift, aggregate must PASS.
2. Slide 09: make the placard a physical board (paper or resin face with edge thickness, key-light
   gradient, soft cast onto the easel), swap the gold UI stroke for a printed or inlaid rule, show
   more easel crossbar above and behind it. Re-declare contacts.
3. Slide 06: lower and side the key so the barrel carries a clear terminator, darker underside and
   reflected bounce; replace the flat blue swoosh behind the open pipe end with the textured table
   continuing or a soft-focus trench edge.
4. Slide 02: scale the Osprey Platform glyph and its uncertainty ring up 1.5 to 2x with a stronger
   rim light (still unlabelled and approximate, C26 only); drop or fade the water-side contour
   strokes near the platform so the only lines in the channel belong to the dimension. geo_check
   must stay clean.
5. If budget allows (other low criteria, scorer's notes): 08 is still the tonal spike (L* 43.3,
   tonal_arc WARN); 07 re-says 05 plus 06; the 02 map labels sit on contour strokes; the
   alaskaaihq.com fixture is very dim.

## After the fixes (the same order as the craft cycle)

Re-render the touched slides, qa.py, bespoke_check, dossier_check, geo_check (02), copy gates if copy
changed, assemble.py (vector PDF), site rebuild only if site_fresh fails, set `revision_rounds` to 3
in run_state.json, `gate_status --sync`, checkpoint, then start the scorer with
`out/2026-12-24/briefs/10-3-scorer-3.md` and install its JSON verbatim as score_report.json, keeping
the existing craft_cycle record (it stays true: art_before 6, art_after = the better artwork score
on file; if the round 3 art differs, the report must carry the better of 6 and the new figure, so
record "art_after" from whichever version is kept). Keep round 2 as score_report_round2.json.
Review is AT CAP (about 10.5 percent): no pixel critics this round, disclosed to the scorer.

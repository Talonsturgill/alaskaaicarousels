# Automation retro, run 2026-12-22 (No.142)

Phase 12 step 1, written by the phase runner. This is an EXTRA run the owner fired by hand on
December 24th and filed in the open 2026-12-22 slot (HANDOFF, RE-DATED line). Nothing in it marks
2026-12-24 or tonight's scheduled run as done. Deck only: no velocity, roundup or agency lane.

The weekly machine pass is NOT due: `machine_due.py --date 2026-12-22` exit 1 ("last pass
2026-12-23, due at 7; 138 items queued, 1 repeat offender"). Steps 2 to 4 don't run today. No
upgrade commit and no new `ledger/upgrades.json` entry. Every machine change this run found is
queued in `knowledge/MACHINE_QUEUE.md` for the weekly pass.

## Standing repeat offender (trend_check --window 10)

Artwork craft and genuine detail: weakest on 3 of 10 scored runs, mean 7.29, last worked
2026-11-11 (STALE). Legibility and platform fitness: 2 of 10, never worked. This run proved both
again: scorer 8.01 at cycle 1 and 8.01 at cycle 2, art 6 before and 6 after the CRAFT FLOOR cycle
on 06, 01, 03 and 08. The answer for today: queued for the weekly pass, which ran on December 23rd
and named the same two themes first. It is deferred again because a pass is not due; what would
have to be true to tackle it in a daily run is a craft fix that a critic can verify inside the
review cap, which this run did not have. Defect classes still shipping: top-loaded composition
(5 runs), busy art under text (4), tiny-text, ragged display line (3 each).

## Deviations, phase by phase, with evidence

1. Review spend over the owner's cap. `run_cost.py review-room` read AT CAP at 13.6 percent before
   pixel round 2 (HANDOFF). The final cost report reads review $13.27 of $75.76 transcripts, 18
   percent. By agent: pixel-critic $7.40 (two rounds of five), scorer $1.87 (two scores),
   critic-craft $1.45, critic-swipe $1.08, naive-viewer $0.44, room-moderator $0.41 (the deck Reel
   first-look panel). One extra pixel round (round 2) was opened past the cap by the main session on
   the owner's own statement starting this run, that tokens are not a limiting factor. That
   override goes in the owner summary.
2. Flow critic did not run (run_state flow_review skipped, cap). The post-r2 fix pass and the craft
   cycle were never re-read by a critic.
3. Pixel round 2 scores: 01 6.0, 02 7.0, 03 6.7, 04 6.4, 05 6.6, 06 5.4, 07 6.5, 08 6.0, 09 6.3
   (out/2026-12-22/pixel_review/r2-critic-{1..5}.json). Every frame under 7.5; 06 the weakest.
4. Scoring: 8.01 twice. ship_gate STOP at 8.3 on cycle 1, PASS at the round-3 ladder threshold 8.0
   on cycle 2. Art 6 before and after the craft cycle: the cycle bought no art points.
5. The cycle-1 renders were overwritten by the craft cycle with no copy kept, so ship_gate's "better
   of before and after" rule can't restore pixels if the after is worse. It held here only because
   art tied.
6. `ledger/captions.json` had no entries for 2026-12-17 (No.140) or 2026-12-23 (No.141), and Phase
   11 of this run did not append 2026-12-22 either. Fixed in this phase: all three appended from
   each run's shipped `runs/<date>/copy.json` (caption_meta and first line). The cause, that Phase
   11's append is prose in phase_6.md step 6 with no script and no gate row, is queued.
7. `run_checkpoint.py prune` push refused with HTTP 403 at wake (open item from No.141, repeat).
8. Upload-Post 429 during Phase 3.7 view collection after 38 reads; Facebook follows came from
   stored data.
9. `motion_check.py --sheet` takes a path, but a producer brief used the bare flag.
10. critic-craft tagged note c19 "house craft (gold)", a non-rubric tag that `director_room.py
    submit notes` refuses; resubmitted as HOUSE with the original kept as rubric_as_written. The
    December 10th fix for word tags shipped, and the agent prompt still invites one.
11. The room's round_cap dropped to 1 once review reached the cap, while the deck Reel lane cap is 3.
    `status` does not say why, the same confusion as the open 2026-12-16 velocity item.
12. Ask payload headroom was 572 bytes under 190,000 at Phase 3.5 (open item, repeat, down from 649).
13. The deck Reel was not rendered by Phase 11: the room stopped at the plan and animatic rounds, so
    every feed platform but Pinterest waits on the Reel (deck-format: video). That is delivery's
    work after merge and Gmail, not a machine defect, and it is named so tonight's run sees it.
14. Cost meter: the main loop's 227 calls are booked to a model with no price row in run_cost.py,
    so the main loop reads $0.00 and the report says "a price row needs checking". The main
    session's model is outside this phase's remit (model lock); the owner summary should name it.
15. Voice: line 1 needed a revoice for a fact-checker word change; Gemini 16 of 18 takes for the
    post. The whisper digit-vs-word refusal was fixed in-run (reel_voice.py match(), f32befb99).

## Art library changes this run (in the run PR)

- `assets/js/akdrone.js` gained an optional `copper` material option for the motors (default
  unchanged).
- New shared art libraries `assets/js/akiceroad.js` (2D sea ice road, sastrugi, shadow lattice,
  marker stake, pickup) and `assets/js/akiceroad3d.js` (3D pickup profile and road).

## Queued for the weekly pass

New items in MACHINE_QUEUE.md dated 2026-12-22: captions ledger append has no script, craft cycle
keeps no before render, motion_check --sheet brief misuse, critic-craft non-rubric tag recurrence,
room round_cap at review cap unexplained, Upload-Post 429 in view collection, unpriced main loop
model in run_cost. Repeats raised: checkpoint prune 403, ask payload headroom, review cap
ordering (no lanes ran this time and the deck's own review still went over).

No upgrades in this run's Phase 12.

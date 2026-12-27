# Automation retro, run 2026-12-26 (No.145)

Weekly machine pass: NOT due (`machine_due.py` exit 1, last pass December 24th, due at 7 days).
Steps 2 to 4 don't run today. The queue holds 160 items; this run added 5 and raised 8.

## Trend check (window 10)

Top repeat offender: Artwork craft and genuine detail, weakest on 4 of 10, mean 7.34, last upgrade
match November 11th. Queued for the weekly pass, which is the answer on a non-pass day. This run's
art went to the craft cap (5 rounds) and finished at 8.0 artwork, 8.13 total, so the offender is
held at the bar by rounds, not by the first draft. What would let the pass tackle it: the week
digest's flow-critic notes on modelling of the largest object, which recur again this run (flow
critic revise 7.3, artwork 7.0, round 3).
Defect classes still shipping: busy art under text (4 runs, latest today), ragged display line
(3), outside safe zone (2), contact shadow (2).

## Deviations, with evidence

1. Deck art needed 5 rounds (cap) to clear 8.0: scores 7.99 (round 4), 8.06, 8.13. Craft floor
   capped at 5 (ship_gate).
2. `director_room.py cut` without --score spent a review round and released unjudged cuts at the
   cap with total 0 (velocity 1 and 3), judged by hand before posting. Queued (raised).
3. A hand-built stills index with count 0 cost one judge look. Queued (new).
4. The kit's default ILLUSTRATION tag fails the judge's T4 and T5 on every velocity film. Queued (new).
5. Velocity 3 script inside the 95-word lint voiced to 40.8 s against the 35 s cap (139 wpm),
   refused A11/L3, 6 paid takes spent; scripts trimmed to about 75 words. Queued (raised).
6. Round voice has no resubmit route for beats/brief; velocity 2 and 3 files edited in place after
   a scratch-copy validation. Queued (raised).
7. deck_reel: no square window flag (velocity 1 square sidecar mismatch refused 3 platforms at dry
   run), --voice-only-out ignored with --film, fade 0 read as 2.2. Queued (raised).
8. Pin font curls straight apostrophes mid-line. Queued (raised).
9. caption_gate audit mode misses the 55-word Instagram cap and number first (B caption at 57
   words passed the CLI). Queued (raised).
10. 6 mistaken Reel takes billed. Queued (raised on voice_takes).
11. Checkpoint prune push refused HTTP 403 at wake again. Queued (raised to 3; escalated item,
    owner decision still owed).
12. Governor press-release URL returns 404. FIXED in this PR (Phase 3.56 names /newsroom/).
13. Federal documents write "Super Intelligence" for AI; no Phase 2 query searched it. FIXED in
    this PR (Phase 2 step 2).
14. Deck captions on LinkedIn, Facebook, TikTok and YouTube described the carousel rather than
    the film; fixed by hand after the fact-check. Queued (new).
15. The velocity 2 producer edited scripts/deck_reel.py (credit wrap); reviewed, tests clean,
    merged in PR #736, carried into this branch by the main merge.

## Cost

$261.03 in transcripts to Phase 12 (main $51.75, subagents $209.28). Phase 7 $190.82 is the
largest phase. Review $26.98, 10 percent, OVER THE CAP: video-judge $15.33, pixel-critic $5.54,
scorer $2.16, room panel (critic-craft, critic-swipe, naive-viewer) about $2.5.

## Upgrades

No machine upgrades today (weekly pass not due). Two in-run runbook fixes for what broke:
items 12 and 13 above, in prompts/routine_instructions.md.

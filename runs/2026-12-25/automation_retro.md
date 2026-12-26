# Automation retro, run 2026-12-25 (No.144)

## Weekly pass

`python3 scripts/machine_due.py --date 2026-12-25` exits 1: "weekly machine pass not due: last pass
2026-12-24, 1 day(s) ago, due at 7; 156 item(s) queued, 0 repeat offender(s)". Steps 2 to 4 of the
weekly pass don't run today. This run fixed four things that broke in it (below), queued 4 new items
and raised 2 open ones in `knowledge/MACHINE_QUEUE.md`, and closed 1.

## Top repeat offender (trend_check --window 10)

Artwork craft and genuine detail, weakest on 5 of 10 runs, mean 7.24, last worked November 11th
(marked STALE by the text match; the December 24th pass worked on it under the coplanar and contact
shadow upgrades without naming it). Tonight's art scored 7.0 and 7.5 after the one craft cycle.
Answer: QUEUED for the next weekly pass as its first theme, as the December 24th pass did. It is
deferred today because the pass is weekly and a daily run fixes only what broke in it. Legibility
(2 of 10, never worked) and story arc (2 of 10) follow. The defect classes that keep shipping are
top-loaded composition (4 runs) and ragged display line (3 runs).

## Cost and the review cap

`run_cost.py report`: $225.51 in transcripts up to Phase 12 (phase 8 $127.00, phase 6 $52.35, phase
5 $15.98), main loop $29.73, main context peak 302K with 2 compactions. Review took $23.31, 10.3
percent, OVER the owner's 10 percent cap. By agent: video-judge $12.55 (three velocity cuts and the
deck Reel plan), pixel-critic $4.85, scorer $2.09, critic-craft $1.28, critic-swipe $0.79,
flow-critic $0.65, caption-critic $0.56, naive-viewer $0.31, room-moderator $0.23. The flow critic's
reserve (December 24th) held: the deck got its flow review this time, and the cap fell after it, so
there was no flow round 2. The deck Reel plan was re-judged once over the cap (09:42Z), because a
plan resubmitted after a cap release puts the room back (queued).

## Deviations, phase by phase, with evidence

- Phase 0: checkpoint prune refused by git push HTTP 403 again (open, escalated item). run_guard's
  UTC date named tonight's own date as missed (open item, repeat 5).
- Phase 3.6: gas watch live audit failed late_post; gaswatch.yml dispatched, re-audit PASS (open
  item, evening slots).
- Phase 3.7: analytics rate limit after 42 reads, Facebook follows HTTP 429, scored from stored.
- Phase 4.6 velocity: voice_takes.py and `deck_reel.py --measure` key the take cache differently,
  so about 11 takes were paid twice (velocity-1 6, deck Reel 5). Sulafat read 144 to 157 wpm, so v2
  locked at 146 and v3 at 157, under the 160 floor, when the post's take budget ran out; the 95-word
  script limit is about 84 at her pace. v3's final cut was released at the spend cap unjudged while
  its film_review.json held round 1's fail for the older cut, so the publish gate needed a second
  look. v2's music entry was swapped through music_log's private _push (no replace command). The
  Wrap needed `velocity.py owed --now` inside the December 25th Alaska day.
- Deck Reel room: `video_kit.py music` defaulted to `--lane velocity` and logged the deck's track
  under velocity; a `--no-log` animatic mixed Funk City instead of the logged track; three signed
  line 1 openers failed `reel_voice.py --lint` (no number in the first 6 words), so the line was
  signed twice; a fact check found "seismic phase" named the wrong quantity and line 1 was re-voiced.
  `film_preflight.py --claims room/brief.json` reported false FACT hard fails (and crashes on a bare
  list). Judge briefs named only the 9:16 stills index.
- Phase 8: review-room AT CAP (10.2 percent) after the flow round. A bare `run_cost.py review-room`
  call (no --run-dir) keeps the deck's reserve even after flow_review.json exists.
- Phase 10: ship gate PASS 8.57 vs 7.7 after the craft cycle (art 7.0 to 7.5).
- Phase 11: main's docs/ were built for 2026-12-26; the run merged main and rebuilt at that date.

## Fixed in this run (each with its self-test)

1. `scripts/film_preflight.py`: `--claims` reads the run's claims.json, the room's brief.json (its
   `text` and `quote` keys) or a bare list, instead of reporting every label as unsigned or crashing.
   Replay on tonight's plan: 9 false FACT fails become 2 real ones (labels "2" and "1" that no signed
   claim carries). Self-test 13/13, three new checks (a bare list still fails an unsigned label).
2. `scripts/run_cost.py`: `review-room` without `--run-dir` reads the newest out/<date> that holds a
   run_state.json and says which; with none, the reserve still holds. The cap and the reserve are
   unchanged. Self-test passed, two new checks.
3. `scripts/velocity.py`: `owed` and `log` take `--date <run date>`, so a run past Alaska midnight
   reads its own night; the bare default is unchanged. Self-test 0 fails, one new check;
   tests/test_velocity_no_exit.py and tests/wrap_run_velocity_verify.py pass. The routine names
   `--date` at both call sites. Closes the 2026-12-24 queue item.
4. `prompts/velocity_routine.md`: the fact-checker's sign-off brief states the voice gate's line 1
   rule (a hard number in the first 6 words, the who and the stake by 3.0 seconds).
   `knowledge/PRODUCER_KIT.md` says what `--claims` takes.

tests/test_owner_rules.py: 37 tests OK.

## Queued, not fixed (four files in use by the deck Reel producer tonight)

director_room.py, reel_voice.py, deck_reel.py and video_kit.py were not edited. Raised: voice take
cache keys (repeat 3), video_kit music lane default and `--no-log` (repeat 1). New: the script word
limit against the voice's real pace, a scoreless `cut` counting as a round and a cap release the
publish gate refuses, a resubmit after a cap release reopening the room, and judge briefs that need
the square stills index and the ILLUSTRATION tag in both crops (video-judge.md is under .claude/, left
for the pass).

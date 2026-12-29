# Selection, run 2026-12-28 (No.147)

## Decision
NO LEAD. No story may lead tonight's deck under the five day rule and the seven day story rule together.

The only LEAD-OK finalist, dmv-knowledge-test-ai-monitoring (S1, claims C01 to C18, Amendment One to ITB
2027-0200-0183, December 23rd), is a REPEAT. The velocity lane told the same story from the same primary
document on December 26th as edition 2026-12-25-velocity-1 ("Alaska's at-home DMV test will be watched mostly
by AI...", same Amendment One, same 9,645 tests, photo every 25 to 30 seconds, second violation fails), landed
on all 10 platforms with read-back ok (ledger/velocity.json), itself an update of a December 18th post. No new
development since: bids still open January 4th, 2027. story_guard.py printed PARTIAL (REPEAT on youtube,
threads, pinterest) because its text match missed the other seven platforms' wording; the semantic call is
ours and it is the same story two days later on every platform. Owner, December 7th: "we shouldn't even talk
about the same thing in a week." It does not lead and does not ride along.

## Why nothing else can lead
- freshness_gate.py candidates --pool (out/2026-12-28/candidates.json): LEAD-OK only S1. Every other finalist
  is 6 to 14 days old (REJECT for lead). freshness.json written (PASS on S1 as file shape only, superseded here).
- beat_weight.py rank (today 2026-12-28), scorecard read fine:
  1. dmv-knowledge-test-ai-monitoring 9.0 (other, stakes money) LEAD-OK but REPEAT
  2. fnsb-data-center-moratorium-intro 8.0 (11 days) 3. petersburg-data-center-moratorium 8.0 (14 days)
  4. alaska-met-toolkit-dataset 7.842 (14 days) 5. noaa-ums-awards-saildrone 7.5 (7 days)
  6. surveillance-pricing-bill-intent 7.0 (11 days) 7. chugach-rate-filing-ta596 6.342 (6 days, no AI)
  8. seismic-alarm-triage-paper 3.373 (13 days)
- story_guard.py: every finalist but S1 CLEAR (out/2026-12-28/story_guard.json).
- dedupe_check.py on S1: soft overlaps only in ledger/topics.json (velocity posts are not in topics.json).
- coverage.py check record:dmv-knowledge-test-ai-monitoring: NOT COVERED by the tracker, but covered by velocity.

## Fallback ladder rerun (Phase 4 "Exit 1 means ... go back to the Phase 2 fallback ladder")
Runner 4, after the repeat was found: 8 WebSearch calls (session total about 10) and 6 WebFetch calls.
Federal Register API "Alaska artificial intelligence" and "Alaska super intelligence" published since
December 23rd: 0 documents. NSF awards API, AK, "artificial intelligence", from December 20th: 0. Searches for
Alaska AI news, alaska.gov AI pages, data centers, the governor, the Anchorage Assembly and the University of
Alaska since December 23rd: nothing dated inside the window. ADN RSS (10 items, December 28th): no AI item
(one hunting-tech column checked in full, no AI, drones or rule). Alaska Business AI tag: latest November 14th.
Every Alaska AI event inside the window that the run knows of was already told by the velocity lane
(December 23rd to 26th editions: DMV Amendment One, farm bill research hubs, Eielson microreactor, Department
of Law GenAI survey, and others).

## Runner-up and considered and set aside (for the velocity lane, Phase 4.6)
None can lead the deck. As velocity stories (14 day window, each still to clear velocity.py check and
story_guard): noaa-ums-awards-saildrone (S3, 7 days, maritime), fnsb-data-center-moratorium-intro (S7, UPDATE,
January 14th hearing ahead), petersburg-data-center-moratorium (S8), alaska-met-toolkit-dataset (S9),
surveillance-pricing-bill-intent (S5). Set aside: chugach-rate-filing-ta596 (no AI), seismic-alarm-triage-paper
(no learned model), S4, S6, S10 (no AI element). The DMV story is told and is never a velocity story either.

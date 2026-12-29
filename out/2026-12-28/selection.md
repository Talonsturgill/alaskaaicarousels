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

## Reopened for one candidate: RHTP Year 2 fall awards (runner 5, after the Phase 3.5 docket note)
Decision: CAN'T LEAD. NO LEAD stands and NO_DECK.md stays.
- Primary source read tonight: https://health.alaska.gov/media/tcvker5a/ak_rhtp_awardsnotice_2026.xlsx
  (HTTP last-modified Tue, December 22nd 20:55 UTC; workbook properties modified December 21st 18:53).
  Sheet "Year 2 - Fall Cycle": 34 preliminary awards, $12,151,966.91, column "Notification Date"
  December 15th (14 rows) and December 22nd (20 rows). Both AI rows are dated December 22nd:
  BP2F-IA-215 OrthoAlaska $1,606,300 (AI driven EMR migration, ambient scribe) and BP2F-IA-024 Alaska
  Oncology and Hematology $267,600 (EHR with interfaces to ambient AI scribes).
- No later dated act exists: the RHTP page (last-modified December 15th) says only "has begun released its
  funding decisions for Year 2" with no date; the DOH news list's newest RHTP release is November 17th (Year 2
  award amount) and its newest item is December 21st (Medicaid work rules). No press release on these awards.
- Event date is December 22nd (award notification), 6 days before 2026-12-28. The file's date is not used to
  stretch it, and nothing dated December 23rd or later exists to make it an UPDATE.
- freshness_gate.py candidates --pool: REJECT lead, 6 day(s) old, exit 1.
- story_guard.py candidates: CLEAR on every platform. Not told by any velocity post (ledger/velocity.json has
  no RHTP or OrthoAlaska entry) and not in agency_stories.json.
- dedupe_check.py: exit 1, LIKELY DUPLICATE No.128 (2026-11-29, AI stroke triage, shares DOH and RHTP); RHTP
  decks No.35, No.45, No.59, No.110 (November 9th, Year 2 CMS award and the seven Year 1 AI aims). Semantically
  the fall cycle awards are new (an UPDATE of No.110), but that does not cure freshness.
- beat_weight.py rank: 7.5, can_lead true (health 0.34 lift not counted, stakes money +1.5). --velocity: 7.5,
  can_lead false, "source_date 2026-12-22 is outside the 5 day window".
- Velocity lane: NOT SUITABLE. The lane holds every post to the same five day rule (source_date within 5 days of
  the edition's Alaska date), and December 22nd is 6 days before tonight and 7 before December 29th's editions.
- It may ride as background or a secondary inside 14 days if a fresh lead appears. The checked entry is
  out/2026-12-28/rhtp_candidate_checked.json. The state's year-end award dashboard (due December 31st per the
  docket) would be a new dated act and could lead a later run.

## Settled after the velocity sweeps (runner 7, PHASE 4.6 Phase 1 "Rank by")
Decision: NO LEAD, final. NO_DECK.md stands as written.

What the two velocity sweep scouts returned (61 WebSearch, 87 feeds and APIs; files
/home/user/velocity-worktree/out/velocity/scouts/sweep-1.json and sweep-2.json): 0 stories from sweep 1, and one
low-confidence item from sweep 2, the Alaska Watchman op-ed of December 28th (Gleb Tsipursky, "OPINION", five
safeguards before agentic AI goes into myAlaska). Runner 7 read the op-ed at its source (December 28th, 8:22 a.m.,
five safeguards quoted) and walked Online Public Notices IDs 226344 to 226375 (nothing newer than 226347, December
28th, no AI) plus two searches (nothing dated December 23rd or later).

What each rule refused:
- myalaska-agent-authority-oped (December 28th, inside five days, story_guard CLEAR, dedupe_check exit 0 with soft
  overlaps only): velocity.py check likely_repeat true against 2026-12-05-velocity-1 ("$25,659.25 so far for the
  myAlaska AI chatbot", same RFI 02-107-26, same agentic AI plan). Phase 1: "Any of them flagging a repeat drops it,
  unless a major new development happened since (rule 8)". An op-ed is not a vote, a deal, a ruling or a new number.
  Dropped. It reports no state action since the RFI closed December 8th, 2025, so it could not lead the deck either
  (Phase 4: "Never reframe a stale record ... With no new dated action it is background").
- dmv-knowledge-test-ai-monitoring: REPEAT on every platform (2026-12-25-velocity-1), seven day story rule.
- rhtp-year-2-fall-awards: freshness_gate REJECT, December 22nd, 6 days.
- Every other deck finalist: freshness_gate REJECT for lead, 6 to 14 days old.

Why this is final for the deck: NO_DECK.md lets a lead in only as "a fourth verified fresh story beyond the velocity
lane's three". Tonight the velocity lane holds zero of its three, so no fourth can exist from this pool. Every fresh
story a widening sweep finds goes to the velocity editions first (PHASE 4.6: "the phase ends only when velocity.py owed
exits 0").

Velocity lane: all three editions (2026-12-28-velocity-1, -2, -3) logged `story_failed` on THE FALLBACK LADDER, which
printed "drop this story for this edition and take the next verified candidate from Phase 1 (widen the pool if none
is left). The edition still posts today." No rung lets fewer than three through. One widening sweep scout is briefed
at out/2026-12-28/briefs/4_6-2-scout-1.md on routes the first two sweeps did not touch.

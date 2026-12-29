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

## Reopened for the DOE bulk-power system rule (runner 8, 2026-12-29, after velocity sweep 3)
Decision: LEAD (pending the claims gate). doe-bulk-power-rule-alaska (S12), an UPDATE of No.54. The main session
ruled the "fourth story" condition in NO_DECK.md a runner's proposal, not a runbook rule. NO_DECK.md is kept until
claims_check passes on S12, then deleted.
- Source: /home/user/velocity-worktree/out/velocity/scouts/sweep-3.json. DOE proposed rule "Securing the United
  States Bulk-Power System" (RIN 1901-AB79, FR Doc. 2026-26453), filed for public inspection December 28th,
  published December 29th. Names "Alaska, Hawaii, and the Territories" in the 69 kV definition; an SI application
  that governs control systems can be a covered associated article; LLMs used only for data analysis are out.
- freshness_gate.py --pool: LEAD-OK (publication 1 day after the run date, inside the one day time zone slack).
  freshness_gate.py with role lead: PASS, freshness.json rewritten. DMV's role "lead" removed (REPEAT, never rides).
- story_guard.py candidates: CLEAR on every platform, story_guard.json rewritten.
- Seven day rule by meaning: the last 7 days of posts (briefs/_recent_posts.txt, ledger/velocity.json, the
  velocity worktree's told files) carry no DOE grid rule, EO 14421, foreign grid equipment or Intertie story.
  Nearest neighbours are different stories: Cook Inlet LNG FERC scoping (December 24th to 26th), the Eielson
  microreactor grid tie (December 24th to 25th), the Part 108 drone rule (December 27th to 28th). CLEAR.
- dedupe_check.py: exit 0. Strongest match No.54 (2026-09-09, 111 days, LIKELY DUPLICATE in the 91 to 120 day
  matching scan), read in full: it told that EO 14421 neither includes nor excludes Alaska ("nobody has said
  Alaska is in"), RFI comments closed October 9th. Material new development: DOE's rule now writes Alaska into
  the definition, adds the SI control-system clause, a 60 day comment window and a January 27th webinar. The deck
  runs as an UPDATE of No.54 and says so on the cover. Soft overlaps only inside 30 days (No.134, No.130).
- beat_weight.py rank (2026-12-28): 1. doe-bulk-power-rule-alaska 10.342 (energy_data_centers, stakes power and
  money, follows lift 2.14, can_lead true, 69 kV, date ahead 2027-01-27); 2. dmv 9.0 (REPEAT, out); 3. fnsb 8.0;
  4. petersburg 8.0; 5. alaska-met 7.842; 6. noaa-ums 7.5; 7. surveillance-pricing 7.0; 8. chugach 6.342;
  9. seismic 3.373. Pick the top one. Runner-up for the lead: none LEAD-OK and clear. Secondaries inside 14 days:
  chugach-rate-filing-ta596 (Railbelt rates, no AI) and the FNSB and Petersburg data center moratoria could ride.
- coverage.py: no tracker key for this rule (not an agency record, notice, payment or bill). agency_stories.json:
  not an agency AI record.
- runs/2026-12-28/view_choices.json rewritten: the follows levers (energy_data_centers, number hook) go to the deck.
- Fact-checker brief: briefs/3-2-fact-checker-1.md, writes claims_s12.json (C86 up); the next runner appends it
  to claims.json (existing 85 claims unchanged, sha256 in briefs/_claims_before_s12.json copy) and runs claims_check.

## Phase 5 synthesis (phase runner, 2026-12-29)

Three treatments read: 1 data-journalist "THE CORNER" (one chart built one layer a frame, a steel framing square seated on the 69 kV / August 26th corner), 2 systems-illustrator "THE EXPLODED BAY" (one 138 kV substation bay taken apart part by part), 3 field-documentarian "The Wire Divides the Page" (a winter line between Willow and Healy, words in the sky above the wire, things on the snow below).

Judged against the rubric's eyes and tonight's weights (legibility is the standing weakness; Alaska authenticity can't rest on generic hardware; no printed deadline date; SI and LLM wording is preamble only; no unverified Intertie tower type pictured as real; a realistic build with fewer rendering systems):

- Sharpest thesis: 3 ("Alaska is named. SI isn't defined."). It moves No.54's open question from whether to what next and gives the close a real ask. 1's thesis is the same move stated as geometry and is the clearest explanation of the scope; it supplies the organs.
- Most legible: 3's layout law (words above one line, the place below it, nothing written over detailed art) is a legibility decision before it is a style, and it answers the five binding points in plan.md by construction. 1's header-over-unruled-card is the runner-up.
- Most authentic: 3, because its Alaska is real ground and real sky (Willow, Healy, Denali, the low December sun, the Dipper and Polaris). 2 is a catalogue of generic substation hardware with federal text on it, which is the No.145 trap that scored Alaska authenticity 5; it is set aside whole. 1's carpenter's square is a metaphor object and its own self-critique concedes it.
- Most feasible: 1. 3 as pitched carried nine mark-making systems and a parametric lattice tower whose type nobody has verified.

DECISION. Winner treatment 3, rebuilt on fewer systems and with every piece of hardware removed:
1. No tower, footing, insulator or conductor macro is drawn anywhere. The Intertie's structure type is unverified, so the deck's line is a DRAWN line (a cased drafting rule chained edge to edge), never hardware. Alaska rests on DEM terrain, gazetteer places, the real December sun and the real sky.
2. Four rendering systems, each reused and done well: akthree PBR terrain from the committed DEM stack (01, 03, 06), akengrave white-line intaglio on the same DEM sampler (02, 05, 07, and as the ground accent on 04 and 08), one vector chart grammar (04, 08), one computed star field (09). One shared world module holds the DEMs, the sun and the line's height chain.
3. T3's snow pit (04) and corridor stipple (08) are cut. 04 becomes 1's date test drawn on the line itself (the line turns into the time axis), 08 becomes 1's keepable timeline with the phantom-capped 60-day bar and no end date.

Organs taken from treatment 1: the UPDATE thesis (Alaska is in by name, the question is now what next); 02's verbatim sentence with "Alaska" lit in gold and the EO 14421 contrast; 04's "gear already on the Railbelt sits left of this line"; 05's two brackets (governs equipment, may qualify; analysis only, not in for that alone), drawn as the line forking; 08's day-scaled calendar with the December 22nd to 29th cluster as one bracket and the comment window as a bar with a phantom end cap; Form BP-1's three estimates as the paperwork stake.
Organs taken from treatment 2: "software has no shape" (no frame pictures SI as an object, it exists only in words and as a branch of the line); the behind-the-meter data center row (C98, C99) on 07, which brings the data center stake from the record itself.
Organs kept from treatment 3: the words-above, place-below law; the palette arc through one short December day (blue hour to starlight); the Dipper drawn now and again 60 days on at the same clock hour, so the window is the sky's own clock and no date prints; the in/out keepable divided by the line; coordinates moving from Willow (01 to 05) to Healy (05 to 09).
Rulings on the treatments' open questions: the counter and the site stay in JetBrains Mono, as brand.yaml requires (T3's Space Grotesk counter is declined); the 345 kV figure prints once, on 03, attributed to AEA as its description; penalties (C106) stay off the slides; 8:45 a.m. (C87), 94 pages (C88) and the RIN (C89) are left to the caption and first comment; no route is drawn between Willow and Healy, although assets/geo/ak-transmission-69kv.geo.json holds AEA's own layer, because the fact-checker's lock is ends only.
Record: out/2026-12-28/storyboard.md (deck header, CRAFT PLAN, nine dossiers).

# Selection, run 2026-12-29 (No.148)

## Decision
LEAD, CONDITIONAL ON ONE CLAIMS TOP-UP: nmfs-observer-fee-2027-prices, as an UPDATE of No.127 (November 28th,
final 2027 Annual Deployment Plan) and No.115 (November 14th, draft plan). Primary event: NMFS's 2027 standard
ex-vessel prices for the North Pacific Observer Program fee, FR Doc. 2026-26456, 91 FR 86974 to 86982,
published December 29th, signed December 22nd (claims C01 to C18). The material new development, named on
the cover: the 2027 prices the 1.65 percent fee is charged on, effective January 1st. No secondary story rides
along (the five supporting stories share no thread with the fee and would dilute the arc).

## Alaska AI fit, judged honestly
- The notice itself states no AI, no machine learning, no video review and no cameras. It says observers and
  "electronic monitoring (EM) systems" in partial coverage are funded by the fee. On the notice alone this is a
  fisheries money story with no AI in it, and it can't lead an Alaska AI deck.
- The AI link lives in a different primary document: NMFS's final 2027 Annual Deployment Plan (NPFMC agenda
  B2) lists "Advancing Fisheries Monitoring: Scaling AI tools to Modernize Data Collections and Analytical
  Practices of Electronic Monitoring Videos" as one of five EM projects NMFS intends to support in 2027,
  "Pending availability of staff resources", and says partial coverage funding "is primarily obtained from an
  ex-vessel fee on landings". Verified in No.127 (C34, C37) and No.136 (C19 to C21), not in this run's
  claims.json. So the fit is real but second hand and thin: the fee pays into a monitoring program whose 2027
  plan names an AI review project that is pending staff, not funded by line item, not started on the record.
- Fit score: 5 of 10. It passes only if the deck says exactly that and no more. The tie is "the program this
  fee funds", never "the fee pays for AI", never "AI reviews the footage", never "cameras" from the notice.
- Condition: the fact-checker re-reads the final ADP this run and signs the AI project, the staff caveat and
  the fee-funding sentence as new claim-ids (brief out/2026-12-29/briefs/4-1-fact-checker-1.md). If the ADP
  can't be fetched or those strings aren't there, the lead fails the AI fit and the run goes to a top-up sweep
  (Phase 2 fallback ladder (a) to (d) for Alaska AI events dated December 24th to 30th), never a stretched
  lead and never a widened window.

## Gates
- freshness_gate.py candidates --pool: PASS, LEAD-OK only the fee notice (0 days). Every other finalist is 12
  to 14 days old (REJECT for lead). With roles marked: PASS, out/2026-12-29/freshness.json.
- story_guard.py candidates: all six CLEAR on every platform (out/2026-12-29/story_guard.json). ledger/velocity.json
  on main holds no observer fee or EM edition in the last week.
- dedupe_check.py (entities NMFS, North Pacific Observer Program, Kelly Denit; keywords observer fee, standard
  ex-vessel prices, electronic monitoring, partial coverage): EXIT 1. LIKELY DUPLICATE inside 90 days, No.115
  (46 days) and No.127 (32 days), both read in full; soft overlap No.136 (December 8th, PSMFC EM review, inside
  30 days) and No.86. None of them told the fee prices: No.115 and No.127 told the deployment plan's budget and
  selection rates, No.136 the review backlog. Same program, new dated action, so it goes ahead only as an UPDATE
  that names the 2027 prices on the cover. The AI project was already told three times (No.115, No.127, No.136):
  the deck may name it as context with its staff caveat, never as news.
- beat_weight.py rank (today 2026-12-29), scorecard read fine:
  1. fnsb-data-center-moratorium-update 8.289 (energy_data_centers, 12 days, REJECT for lead)
  2. taps-permafrost-landslide-asme 8.0 (science_climate, 12 days, REJECT for lead, no AI element)
  3. nmfs-observer-fee-2027-prices 7.0 (maritime, 0 days, LEAD-OK)
  4. fy28-baseline-budget-oit 6.0  5. aoos-ocean-tech-day 5.5  6. governor-energy-working-group 5.0
  The top two can't lead under the five day rule; the beat ranking only orders stories that pass it. The fee
  notice is the top LEAD-OK candidate, and the only one.
- coverage.py: no tracker key for this notice. plan:nmfs-2027-adp-em-projects is COVERED by No.136, so the AI
  project is context, not the lead.
- Killed claims that bind the copy (claims.json "killed"): never "every landing" (use "landings subject to the
  fee"), never "EM cameras" from the notice, never "34 species", no "per pound" until the unit header is signed,
  no AI review of EM implied without a signed claim.

## Runner-up and considered and set aside (for the velocity lane, Phase 4.6)
Tonight's deck lead (the observer fee notice and the ADP AI project as its context) is told and is never a
velocity story. As velocity stories (14 day window, each still to clear velocity.py check and story_guard):
fnsb-data-center-moratorium-update (C55 to C64, UPDATE of No.125, January 14th hearing ahead, runner-up),
fy28-baseline-budget-oit (C41 to C54, state IT money, no new AI money), aoos-ocean-tech-day (C19 to C24,
autonomous glider). Set aside: taps-permafrost-landslide-asme (no learned model in the fetched abstracts),
governor-energy-working-group (no titles or AI on the release; the Koplin data center premise was killed).

## View call
EXPLOIT day. The follows beat (energy_data_centers) has no lead-eligible story, so the beat stays maritime;
number hook (1.65 percent first) and film for the deck Reel. runs/2026-12-29/view_choices.json.

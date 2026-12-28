# Selection, run 2026-12-27 (No.146)

## Decision
LEAD: faa-part108-bvlos-oira (S13, claims C01 to C13). The FAA's Part 108 BVLOS final rule (RIN 2120-AL82)
cleared OIRA review on December 22nd, Consistent with Change, 165 days after OIRA received it on July 10th.
It is not yet published. The 2025 proposal cited Section 1205 (how far Alaska is not served by transportation
other than aviation), said the rule "could, if adopted, affect intrastate aviation in Alaska" and asked for
Alaska-specific comment.

SECONDARY: usdot-drone-inspection-grants (S14, claims C14 to C25). USDOT's $9 million Drone Infrastructure
Inspection Grant NOFO (December 21st, due February 19th, 2027, up to 15 projects, $250,000 to $4.5 million,
tribal governments eligible, up to a 75 percent federal share). Tightly coupled: the same week, the same
federal drone push, and the money Alaska governments can apply for to fly the inspections the rule governs.

Runner-up for the lead: none LEAD-OK. Next best overall: fnsb-data-center-moratorium-intro and
petersburg-data-center-moratorium (both REJECT for lead: 10 and 13 days old, UPDATEs of No.108/No.125 and No.102).

## Why
- Freshness pool: the only LEAD-OK finalist (5 days old). Every other finalist is 6 to 13 days old (REJECT for lead).
  `freshness_gate.py candidates --date 2026-12-27 --write freshness.json`: PASS, lead 5 days, secondary 6 days.
- BEAT WEIGHT printed ranking (beat_weight.py rank, today 2026-12-27):
  1. petersburg-data-center-moratorium 8.832 (energy_data_centers, stakes power/local_fight) REJECT for lead
  2. fnsb-data-center-moratorium-intro 8.832 (energy_data_centers, stakes power/local_fight) REJECT for lead
  3. usdot-drone-inspection-grants 7.688 (business_economy, stakes money) REJECT for lead, rides as secondary
  4. taps-permafrost-landslide-forecast 7.5 (science_climate) REJECT for lead, no AI link
  5. faa-part108-bvlos-oira 7.4 (government_policy, -0.10) LEAD-OK, can_lead true (number "165 days")
  6. surveillance-pricing-bill-intent 6.0, 7. aoos-ocean-tech-day 5.175, 8. noaa-ocean-drone-contracts 4.88
  The top four can't lead under the five day rule (freshness REJECT), a reason the script can't see.
  S13 is the top LEAD-OK candidate. Scorecard read fine (no 1.0 fallback).
- story_guard: CLEAR on every platform for all eight finalists (out/2026-12-27/story_guard.json).
- Dedupe (dedupe_check.py) on S13: exit 1 on No.95 (2026-10-24, Kenai cloud seeding ordinance, shares only
  "drones, FAA"). Read in full: a different story (a borough land-use rule on weather modification). Not a repeat.
  Matches 91 to 120 days (No.59, No.62, No.67, No.45: Ryan Air RHTP award, ACUASI Windracers flight, XPRIZE Wildfire)
  are other drone stories, scan-only. Part 108 itself was never covered: No.92 (October 21st) named it a runner-up
  "still unpublished". Soft overlap No.142 (NMFS seal survey drone rule) is a different rule and agency.
- Dedupe on S14: soft overlaps only (No.134 data center law, No.142, No.143), exit 0. Distinct.
- Not a tracker lead (no coverage key) and not an agency AI record (agency_stories.json has no Part 108 entry).

## Locked notes for the room and copy
- The rule is NOT published and NOT in effect (C06). Never say it is final law or that it takes effect.
- Nobody says what OIRA changed (C02). "Consistent with Change" is the label; don't describe the changes.
- 1,320 pounds and 400 feet are PROPOSAL figures (C12, C13); the final rule may differ. Word them as the draft's.
- The missed December 7th statutory deadline is DRONELIFE's (C07); credit DRONELIFE on the slide.
- The Alaska clause is 2025 proposal language (C09 to C11). Whether the final keeps an Alaska distinction is unknown.
- 165 days is derived from the two OIRA dates (C04); the page doesn't state it.
- S14 never mentions Alaska; the Alaska stake is eligibility (state, boroughs, cities, tribes) and the 75 percent line.
- Local stake on the cover (plan.md: No.145 lost on Alaska authenticity): the Alaska clause and Alaska's
  aviation-only reach are the honest local stake. No jobs, money or power stake is claimed for S13.
- Year rule: "August 7th, 2025" keeps its year (a different year); "February 19th, 2027" keeps 2027.
- Petersburg/Mazzella spelling not settled: that story is not in the deck.

## Phase 5 synthesis (treatment judging, step 2)

Three treatments: 1 cartographer (THE SHEET OVER THE LAND, originally "the thermoformed skin"), 2 historian-of-the-future (THE STRIP BAY), 3 editorial-essayist (IF, THEN BY).

Judged on the rubric's eyes, weighted tonight toward Alaska authenticity (No.145 lost there at 5) and artwork craft (the standing weakness, mean 7.34 over 10 runs).
- Sharpest thesis: 3. "The rule speaks to Alaska only in the conditional; the grant has a date" is the one argument a reader repeats. 1's "did the clause survive" is the sharpest HOOK. 2's "every step dated but publication" is the best keepable frame.
- Alaska authenticity: 1 wins clearly. It draws Alaska itself, big and correct, on every frame, with gazetteer names (Bethel, McGrath, Dillingham, Utqiagvik) and Section 1205's own words about Alaska's geography printed over the land they describe. 2 is a tower console in an unnamed room (an indoor control-room object the night after No.145's annunciator, which its own author flagged). 3's windsock and polar noon carry Alaska as feeling, and its author flagged it too.
- Craft and feasibility: 1 runs on committed DEMs (state, westcoast, bristolbay, northslope) and proven benches (akthree, akengrave, rankHachure, Tanaka #144, plan oblique #150, akbench #111), one projection and one light, so the frames read as one place, not a sampler (3's named risk). 2 needs a new strip-and-holder object family; 3 needs a new windsock cloth sim. 1's risk is the clear sheet reading as cling film; the fix is the lit flange plus the offset cast, prototyped on 01 first.
- Swipeability: 1's cover asks a named question and 02 answers "nobody can say yet" in one swipe.

WINNER: treatment 1, strengthened with organs from the others.
- From 3: the "if, then by" turn becomes slide 07's headline ("The rule's Alaska answer has no date. $9 million in drone grants does.") and the deck's thesis line.
- From 2: 08's dates are hung on one day-scaled scale bar (a map's scale bar, drawn as time) with the Federal Register row left unticked, because placing it would be a prediction. 02's ruler gets 2's DRONELIFE December 7th phantom tick.
- Cut from 1: the craft knife on 05 (a knife reads as a tabletop model, which edges toward No.143's banned study model, and a half-cut line implies a cut is under way); 05 becomes a low oblique fogscape over Bristol Bay with the sheet lifted above it. Cut the "plaster buck" too: the land is December snow cover on real relief, running off every edge, never an object on a table. Cut 07's "offcut" reading (the grants are not a piece of the rule): the gold trim is absent on 07.
- Type moved off No.143's Archivo wdth 112 display: Instrument Serif roman headlines, Archivo wdth 125 caps for map region lettering, Archivo body, JetBrains Mono furniture.
- Close: 1's place-naming ask, worded neutrally.
Facts unchanged: everything in "Locked notes" above binds the storyboard. C22 prints only its own words (governments only, Tribal governments eligible); "state, local" stays in notes.

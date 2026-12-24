# Selection, 2026-12-24 (No.142)

## Decision

LEAD: NMFS final rule, FR Doc. 2026-26056 (published December 22nd, signed December 18th by
Jonathan M. Kurland): five years of ringed seal incidental take regulations for Hilcorp's Beaufort
Sea ice roads and trails at five sites (West Dock, Northstar, Spy Island Drillsite, Oliktok
Production Pad, Oooguruk Drillsite), December 22nd, 2026 to December 22nd, 2031. A dedicated
observer runs the required weekly seal survey from the ground or with the assistance of drones
flown 60 to 120 m above the ice (50 CFR 217.155), never directly over a hauled out seal; work
stays 50 m from any seal found and a rerouted road 150 m from a suspected lair. 65 Level B takes
over five years (13 a year) plus four serious injury or mortality takes; under 0.01 percent of the
stock. Claims C01 to C23, all primary (govinfo). Candidate id `nmfs-hilcorp-ringed-seal-drone-itr`.

NO SECONDARY STORY in the deck (showrunner's call). Petersburg (Ordinance 2026-24A, December 14th,
10 days old) can't lead under the five day rule and goes to the velocity lane's pool.

RUNNER-UP: ProPublica and ADN, GCI school internet part two (December 21st), `$80,000 per child`.

## Gates for the lead

- claims_check: PASS, 66/66 usable, 47 primary, 66 with outlet.
- freshness_gate (pool): PASS, LEAD-OK for the NMFS rule (2 days) and the GCI part two (3 days);
  Petersburg (10), Chena LiDAR (7), AOOS Ocean Technology Day (8) and Backyard Buoys (14) REJECT
  for the lead. Final check with role lead: PASS, primary event 2 days old
  (out/2026-12-22/freshness.json).
- story_guard: PARTIAL. Clear on facebook, instagram, tiktok, youtube, linkedin, threads, bluesky,
  telegram, pinterest; blocked on x by No.141's scheduled X series post ("Two sonar frequencies,
  38 and 120 kilohertz ... NOAA's Gulf of Alaska seafloor model", 2026-12-25T01:15Z). The shared
  tokens are `num:120` (kilohertz there, meters here), `name:noaa`, `survey`, `surveys`: a token
  false positive, a different story. No override recorded, because `story_guard.py override` is for
  a major development on a story that already ran, and this one never ran. Per the rule the lead
  posts on its clear platforms only, so X skips this edition unless the guard clears it at upload
  time (the same check runs again inside `upload_post_rest.py upload`).
- Why a PARTIAL leads over a CLEAR runner-up: the rule lets a PARTIAL lead when no CLEAR finalist
  holds up. The GCI part two is CLEAR on story_guard but does not hold up as tonight's lead:
  (1) its dedupe check exits LIKELY DUPLICATE inside the 90-day rule on No.72 (E-Rate notice,
  86 days) and No.101 (GCI Arctic fiber, 54 days), so it could only run as an UPDATE; (2) every one
  of its claims (C41 to C52) is the investigation's own reporting, none a primary document, so the
  deck would retell another newsroom's findings, including an attributed influence claim about a
  law; (3) there is no AI or machine element in any verified claim, while the lead's drone survey is
  the technology change written into the rule itself. The CLEAR rejects (Petersburg, AOOS, Chena)
  can't lead on freshness.
- beat_weight: NMFS lead first.
- coverage.py: not a tracker key (no agency record, notice, payment or bill), nothing to check.
- ledger/agency_stories.json: no entry for the rule, Hilcorp or ringed seals.

## beat_weight.py rank (printed, beat read from text, no override)

1. nmfs-hilcorp-ringed-seal-drone-itr  wildlife_fisheries  editorial 8.0  bonus -0.22  score 7.783  can_lead
2. propublica-adn-gci-erate-part-two   education           editorial 7.0  bonus -0.01  score 6.986  can_lead
3. petersburg-data-center-moratorium   government_policy   editorial 6.5  bonus -0.02  score 6.476  (freshness REJECT)
4. aoos-backyard-buoys-2026            other               editorial 5.0  bonus  0.00  score 5.000  (freshness REJECT)
5. aoos-ocean-technology-day           education           editorial 4.5  bonus -0.01  score 4.486  (freshness REJECT)
6. uaf-chena-lidar-drone-fort          transportation      editorial 5.0  bonus -0.60  score 4.396  (freshness REJECT)

The top candidate printed is the pick. Scorecard present (ledger/views/scorecard.json). No stakes
bonus fired on any candidate.

## Dedupe gate (semantic call)

`dedupe_check.py` exit 1. Every printed LIKELY DUPLICATE read in full in ledger/topics.json:

- No.127 (November 28th, 26 days), the FINAL 2027 observer and EM Annual Deployment Plan: shares
  only the agency name (NMFS, NOAA Fisheries). Different instrument (a fisheries monitoring budget
  and selection rates), different program, waters (Gulf and BSAI fisheries), actors (fishing fleet)
  and document. Not a repeat.
- No.115 (40 days) and No.86 (71 days), the draft ADP and the NPFMC motion on it: same reasoning as
  No.127, agency name only. Not a repeat.
- No.57 (103 days, matching scan only), the ONR Arctic acoustic research IHA: shares NMFS and Arctic
  ringed seal as a listed stock. Different applicant (Navy research, not oil and gas), instrument
  (one-year IHA, not five-year regulations), activity (acoustic navigation sources offshore, not ice
  road construction) and technology (moored sound sources, not survey drones). Outside 90 days.
  Not a repeat.
- No.126 (November 27th, 27 days), SOFT OVERLAP, read in full as the brief asks: USFWS's proposed
  one-year IHA for AIDEA's 2026-27 seismic survey in the ANWR 1002 Area, polar bears, a Monte Carlo
  den model (2 to 16 dens), aerial infrared den surveys. Tonight's lead differs on every axis: a
  different agency (NMFS, not USFWS), a different species (ringed seal, not polar bear), a different
  applicant and activity (Hilcorp ice roads at five existing production sites, not AIDEA seismic in
  the refuge), a different instrument (final five-year incidental take regulations under 50 CFR
  part 217, not a proposed one-year IHA) and a different document (FR Doc. 2026-26056 of December
  22nd, not 91 FR 73773 of November 17th). The machine angle differs too: drones flown in the survey
  itself, not a statistical model behind a take estimate. Shared only: "Beaufort Sea" and the
  generic words incidental, authorization, survey. Not a repeat, and not an UPDATE of No.126 or of
  No.99 (USFWS polar bear and walrus ITR), which the No.99 note says needs a challenge, an LOA with
  den results or a model revision.

Decision: a new story, not an UPDATE. The cover needs no UPDATE line.

## View loop (EXPLOIT day)

out/2026-12-22/view_choices.json (copy in runs/2026-12-22/view_choices.json): exploit,
wildlife_fisheries, number hook, short. Open the Reel moving from frame 0 (deck Reel lost 78.8% of
Instagram viewers by second 3), number in the first six words.

## Notes for Phase 5 and later

- Killed claims to stay off every slide: the 69 total (a sum, label it or use 65 and 4), any ice
  road mileage, any Alaska Native co-management language, the Northstar 2019 to 2025 seal counts
  (unquoted tables).
- A drone here is an aid to a human observer who watches the imagery (C07). Never say AI detects
  seals; the rule says no such thing.
- C16 and C17 give the deck a turn: the Marine Mammal Commission asked for surveys every three days
  and NMFS kept weekly; NMFS rejected sniffing dogs as impracticable.


## Phase 5 synthesis (showrunner, main session)

Three pitches came in: the cinematographer's one-shot crane move, the cartographer's one piece of ice at one scale, and the systems illustrator's exploded survey stack. All three agreed on daylight, true-scale frames and gold for the seal's protective distances. The storyboard takes the crane move as the deck's spine (camera continuity across nine frames), the cartographer's single scale for the two frames that carry distances (04 section, 05 plan, 1 px = 0.5 m), and the illustrator's take ledger (08) and refusals beat (07). The exploded stack itself was dropped: it would have put a diagram on every frame and repeated No.141's nested-frame logic. Gold is held to one law, what the rule gives the seal, so the take ledger carries no gold. Room fact-check corrections applied: C16 (nobody on the deck says NMFS called every third day impracticable), C05 (altitude, never 'above the ice'), C23 (dated line read verbatim). dossier_check.py PASS, 9 dossiers, 0 fails, 0 warns.

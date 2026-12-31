# Selection, run 2026-12-30 (No.149)

## Decision
LEAD: S01-dnr-cook-inlet-2027-lease-nsni. Primary event: DNR Division of Oil and Gas Director Haley Paine's
Decision of No Substantial New Information for the 2027 Cook Inlet and Alaska Peninsula areawide lease sales,
dated December 30th (signed decision PDF, Online Public Notice 226364; claims S01-C01 to S01-C17). No secondary
story rides along: none of the other finalists shares the thread, and each would dilute the arc.

Angle (for the directors room): ONE COMMENT, FIFTEEN PAPERS, ONE MACHINE'S EAR. The call for new information
drew one timely comment, from ADF&G. Among the publications it cited is an open-source deep learning framework
that listens for the endangered Cook Inlet belugas through industrial noise. The state kept the 2027 sales on
the existing findings without a supplement, and filed ADF&G's material to be reviewed when new findings are
drafted. The question for the reader: when AI-built wildlife science reaches a state energy decision, what
does the record do with it? The record's answer is "retained and reviewed" later, not now.

## Alaska AI fit, judged honestly (both limits bind every slide, caption, narration and comment)
- LIMIT 1, THE AI LABEL IS THE PAPER'S, NOT DNR'S. The decision never uses "AI", "machine learning" or "deep
  learning". The AI element is the cited paper's own abstract (S01-C10, Crossref 10.1111/mms.70213; 5 of 8
  authors at Microsoft AI for Good, S01-C11, needs softening). Never write that DNR considered, weighed,
  reviewed or rejected "AI", or that the state "said no to AI".
- LIMIT 2, "WILL STRENGTHEN FUTURE DECISIONS" COVERS ALL OF ADF&G'S MATERIAL. DNR's response (S01-C12, S01-C13)
  treats every ADF&G item together and never names the acoustic paper. Never write that DNR judged the AI paper
  specifically, or that the AI paper "did not move" or "failed to trigger" anything (killed claim: "DNR
  evaluated the AI acoustic-monitoring paper and found it did not justify a supplement"). Correct form: the one
  comment cited 15 publications, the beluga AI paper among them, and DNR said that material will strengthen
  future decisions but does not justify a supplement now.
- Can S01 lead honestly as an AI story? YES, at fit 6 of 10, because the deck is about where an AI monitoring
  tool's evidence lands in a state energy decision, which is a real, dated, primary-source event, and the
  copy says no more than the record. It would NOT be honest as "DNR rejects AI" or as a re-telling of the
  beluga detector itself (that was No.13, below). If the room can't build the arc inside both limits, it
  escalates back here rather than stretching.
- Other bindings from claims.json: the decision does not say the sales "go ahead" (S01-C03 note): write that
  the 2027 sales proceed on the existing findings with no supplement. "15 publications" is the fact-checker's
  tally (S01-C08, needs softening: "15 publications listed in the decision"). Appeal deadline is "around
  January 19th" (S01-C16, computed). November 2028 for the 2018 finding's ten years is arithmetic, never a
  stated expiry (S01-C15). Killed: "the 2018 Cook Inlet finding was never supplemented" (the history table
  lists a Supplemental Finding); "five of the 15 are beluga papers".

## Gates
- claims_check.py --date 2026-12-30: PASS, 83/83 usable, 83 primary (83 signed claims, 24 killed; S01 has 17).
- freshness_gate.py candidates --pool: PASS, LEAD-OK S01, S02, S03 (0 days); S04 to S10 REJECT for lead (8 to
  14 days, all inside 14 for riding along or velocity). With S01 marked lead: PASS, out/2026-12-30/freshness.json.
- story_guard.py candidates: all ten CLEAR on every platform (out/2026-12-30/story_guard.json).
- dedupe_check.py (entities Alaska DNR, Division of Oil and Gas, ADF&G, Cook Inlet beluga, Microsoft AI for
  Good, Haley Paine, Castellote; keywords Cook Inlet lease sale, areawide, best interest finding, beluga,
  acoustic monitoring, deep learning, no substantial new information): EXIT 1. LIKELY DUPLICATE inside 90 days:
  No.90 (October 19th, Kenai Loop gas storage lease finding, ENSTAR against Hilcorp) and No.112 (November 11th,
  STAK Energy ADL 422741 data center lease). Both read in full: same agency and director, different decisions
  (a storage lease and a data center land lease, not the areawide oil and gas sales), no beluga and no AI paper.
  Distinct story, not an UPDATE of either. No.68 (97 days) is the same: shared agency only.
- PRIOR COVERAGE OUTSIDE THE SCAN, NAMED HONESTLY: No.13 (July 21st, "Now a machine can hear them through the
  ship noise.") told the beluga deep learning detector itself, from the same paper (Crossref 10.1111/mms.70213),
  162 days ago, outside the 120-day scan and the 90-day rule. The detector is therefore background, never news:
  the material new development is the December 30th decision, where that paper entered a state lease record.
  candidates.json carries "update_of": [13]; the room may name it as a callback ("the ear we covered in July")
  but the cover leads on the decision.
- coverage.py check notice:226364: NOT COVERED. ledger/agency_stories.json holds no beluga or 226364 entry.
- beat_weight.py rank --today 2026-12-30 (scorecard read fine, follows basis), out/2026-12-30/beat_rank.json:
  1. S01 9.68 (energy_data_centers +0.68, stakes power and fish_and_resources +1.5, LEAD-OK)
  2. S06 9.18 (energy_data_centers, 13 days, REJECT for lead)  3. S04 8.0 (maritime_arctic, 14 days, REJECT)
  4. S05 7.71  5. S09 7.68  6. S02 6.5 (LEAD-OK)  7. S07 6.5  8. S08 3.45  9. S03 2.928 (LEAD-OK)  10. S10 2.428
  The top candidate is also the strongest LEAD-OK candidate. The pick follows the printed ranking.
- Number for the cover: "1 comment" / "15 publications" (number first; the AI paper is the one picked out).

## Runner-up and considered and set aside (for the velocity lane, Phase 4.6)
Tonight's deck lead (S01: the DNR 2027 Cook Inlet and Alaska Peninsula lease decision, the ADF&G comment and the
beluga deep learning paper inside it) is told and is never a velocity story.
Runner-up: S02 SMALTv2 (lead-eligible, 0 days, but its AI link is indirect: "remote sensing algorithms", not
machine learning; fit 4 of 10).
Velocity candidates (14 day window, each still to clear velocity.py check, dedupe and story_guard):
S04 arrowtooth explainable ML (genuine ML, maritime, 14 days, so only through December 30th),
S06 FNSB Ordinance 2026-42 UPDATE (January 14th hearing ahead; Fairbanks moratorium ran as 2026-12-16-velocity-2
and Sitka's pause as 2026-12-29-velocity-2, so check the angle is new), S05 Cordova Telecom 528-mile fiber
easement (AI link indirect), S09 Chugach TA596-8 7.09% (AI link context only), S02 SMALTv2.
Set aside: S03 IARC ERA5 code (no AI, no numbers), S07 FDL-A landslide papers (physics, no AI), S08 NOAA UMS
(no source names Alaska), S10 NSF TITAN-3D (no AI).

## View choices (EXPLORE day)
Beat energy_data_centers (the follows leader; S01 is a Cook Inlet gas decision). Hook number (required). Length
long where the platform allows (Instagram capped at 55 words). Lever tried and its honest limit are in
out/2026-12-30/view_choices.json.

## Phase 5, treatment judgment (showrunner's call, recorded by the phase runner)
- Treatments: 1 editorial-essayist (THE ROOM OF ONE, paper still lifes on one desk), 2 historian-of-the-future
  (THE RETAINED FILE, a folder on a records table), 3 field-documentarian (THE CHAIN OF CUSTODY, water plus desk).
- Winner: treatment 3. Sharpest thesis (the place to hold the record to the evidence is the next finding, not
  this decision) and the most swipeable world: the only one that shows the whale and the water, real objects at
  true detail, which attacks the standing artwork-craft weakness with a new medium. Feasible on akthree, aksdf
  and a 2D wash, with the mooring honestly labelled illustrative.
- Organs taken: from treatment 1, its slide line that the words AI and deep learning appear nowhere in DNR's
  decision (now on 04, pending its own signed claim, proposed S01-C18) and its LIMIT 2 picture of one answer laid
  evenly over all 15 (here the clip on 06). Treatment 2 lent nothing structural (its folder world overlaps the desk
  frames; its opener is weaker than a count).
- Changes to treatment 3: the mooring is labelled `ILLUSTRATIVE HYDROPHONE MOORING, NO SPECIFIC STATION` on 04,
  where it is largest; the twine is restrained (2.5 px, bottom band only, no curls, never under type); nothing
  says or draws DNR judging the paper; "January 19th" and "November 2028" are dropped from the slides (computed,
  notes only) for "20 calendar days" and "valid ten years" from November 2nd, 2018; the notice number and the six
  earlier-decision ticks are dropped (notes only); every footer uses the Anchorage view reference, so no
  coordinate reads as the mooring's location.
- Light deck: NOT available. brand.yaml allows one light deck per 8 runs and No.142 (snow ground) and No.140
  (chart buff) sit inside 141 to 148. The deck is a warm mid-key silt register instead (grounds L* 17 to 38),
  never navy or plate black, with the light carried by paper, cards, beluga and ice; 05 is the bright peak.
- Type moved from treatment 3's Fraunces (147 shipped Fraunces) to Instrument Serif plus Bricolage plus Mono.
- Feedback experiment: none (read_social_feedback.py returned [] after attaching the repo).
- storyboard.md written, dossier_check PASS 9/9 (0 fails, 0 warns).

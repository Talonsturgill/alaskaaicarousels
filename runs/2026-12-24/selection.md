# Selection, run 2026-12-24 (No.143)

LEAD is ferc-cook-inlet-lng. FERC's notice of scoping for the Cook Inlet LNG Project, docket
PF26-11-000, published in the Federal Register December 21st (FR Doc. 2026-25940, notice dated
December 16th). Claims C24 to C30. Floating storage and regasification unit moored to the
converted Osprey Platform about 2 miles off West Foreland, up to 30 drag-embedment anchors over
about 250 acres of seafloor, three reused subsea lines (about 2 miles), three reused onshore
lines (about 1.7 miles), a new 7.7 mile 12-inch onshore line (mileposts 3.7 to 11.4), about 421
acres used in construction and about 534 kept for operation. Scoping comments due 5 p.m. Eastern,
January 15th, 2027. Comment window open, so the reader can act.

RUNNER-UP is blm-ohv-unmanned (BLM proposed OHV rule, RIN 1004-AF55, filed December 23rd, manned and
unmanned vehicles, 70 million acres in Alaska, about 200 Alaska Native Corporations offered
consultation, comments due February 26th, 2027). Claims C15 to C23, C17 needs softening.

## Ranking (scripts/beat_weight.py rank, scorecard read at run time, EXPLOIT day)

1. dmv-ai-monitoring 9.50 (beat other, local stakes money +1.50)
2. ferc-cook-inlet-lng 8.716 (stakes power and fish_and_resources +1.50, energy_data_centers follows lift 1.90 over 34 posts +0.72)
3. blm-ohv-unmanned 8.00 (transportation lift 0.32 not counted against local stakes, +1.50)
4. eielson-microreactor-sync 7.716 (stakes power +1.50, energy_data_centers +0.72)

Full output in out/2026-12-24/beat_rank.json.

## Why the top printed candidate does not lead

dmv-ai-monitoring is the same story the film lane posted on December 18th (the DMV's bid for its
at-home driver knowledge test, 8,939 tests in 2025, the $10 fee and the $15 vendor cap, the
penalty for a flag, automated face matching with no accuracy standard; ledger/views/posts.json).
story_guard.py printed CLEAR, but the semantic call is ours and the owner's rule is "we shouldn't
even talk about the same thing in a week". Amendment One (December 23rd) confirms AI-assisted
photos, moves the deadline to January 4th and adds a 2026 count, which is an incremental update,
not a major development. Automated monitoring and the $15 cap were already in the December 18th
posts. It neither leads nor rides along. It stays tracked on the docket
(dmv-knowledge-test-ai-monitoring) and is a fair candidate after December 25th.

## Gates

- Freshness. freshness_gate.py candidates --pool PASS (4 LEAD-OK); --write out/2026-12-24/freshness.json PASS, lead primary event 3 days old.
- Seven day story rule. story_guard.py CLEAR on all ten platforms for the lead (out/2026-12-24/story_guard.json).
- Dedupe. dedupe_check.py no LIKELY DUPLICATE (exit 0). Strongest match No.137 (December 10th, SOFT, 0 shared entities). Read No.132 and No.137 in full. Both are Chugach Electric's Kenai LNG terminal booking in Nikiski and its RCA dockets U-26-030 and U-26-031. This is a different developer (Cook Inlet LNG, LLC), a different site (West Foreland, Osprey Platform), a different decider (FERC) and a different public step. It is a second import route, not an UPDATE of No.132. Copy may name No.132's route as context only from a claim in this run, and this run's claims carry none, so the deck stands on C24 to C30.
- Tracker coverage. The coverage check on the FERC docket item key (docket, ferc-cook-inlet-lng-import-terminal) printed NOT COVERED. At Phase 11 add a covers list naming that docket key to the topics.json entry.

## Notes for the director's room

- No claim ties this project to AI or data centers. Say nothing about data centers, JBER or Chugach's plan unless a claim supports it. The stake is Railbelt gas supply and the open federal comment window.
- Number first candidates are "30 anchors over about 250 acres", "2 miles offshore", "7.7 miles of new pipe", "January 15th".
- Visual. A coded map of West Foreland and the Osprey Platform, the anchor spread as geometry, the pipeline mileposts 3.7 to 11.4. Maps come from assets/geo/ak-gazetteer.json and geo_check.py.
- Dates are "December 21st", "January 15th" (year 2027 kept where it is doing work).

## PHASE 5 synthesis (director's room, three treatments)

Treatments: out/2026-12-24/treatments/treatment-{1-cartographer,2-data-journalist,3-historian-of-the-future}.md.

WINNER is treatment 3, historian-of-the-future, "Not Built Yet": a white study model of the plan set
beside the real steel of the Osprey Platform on a slate plinth cut open to the inlet. Sharpest thesis
at thumb size (two values, steel is there and white is paper), the most swipeable reveal order
(platform, ship, anchors, old pipe, new pipe, ground) and the most honest about what the notice does
not give (it promises types, not sizes). Its weakness, a slow platform-only frame, is fixed by merging
its 02 to 04 into one split frame (03) at true area scale.

ORGANS TAKEN. From treatment 1 (cartographer): the real map on 02, ak-cookinlet-dem with gazetteer
labels only and a 2-mile geodesic arc on West Foreland's water side, which claims a distance without
inventing a bearing; and its "mostly new" position line, rebuilt as the long section on 07. Its
three-sheet panorama is cut, because two of its frames were straight gold over representative snow
with no claimed alignment. From treatment 2 (data-journalist): every scale declared, parallel
projection for every quantity, and the guard line that prints the 421 and 534 acres as FERC gives
them with no sum. Its nameplate world is set aside (eight dark plan views of one material read samey).

DROPPED FIGURES. The 8-inch and 6-inch line sizes, the milepost 0.0 and 2.0 labels and the metering
station at milepost 11.2 live only in the notes of C28 and C29, so they print nowhere and the
metering station is not drawn. The reused lines are three equal schematic tubes tagged
`LINE SIZES NOT SHOWN`. If the caption room wants any of them, a fact-checker has to verify them as
claims first.

Storyboard: out/2026-12-24/storyboard.md, 9 slides, dossier_check PASS (0 fails, 0 warns).

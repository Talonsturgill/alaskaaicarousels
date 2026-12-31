# 2026-12-30-velocity-2 pick

Story: Alaska DOT runs a 20-foot mobile data center that turns drone imagery into terrain models, among a state with no hyperscale data center
Alaska Public Media reported December 30th that Alaska has no large hyperscale data centers and no official count of small ones; they range from hospital server closets to a 20-foot mobile data center at DOT&PF that processes drone imagery and builds terrain models.

Stakes: land, power. Who: Alaskans weighing data centers in their towns, from Cordova to Fairbanks, while the state keeps no count of the ones already running
Why it wins: the follows-leading data center beat with a fresh, concrete, unusual object (a 20-foot mobile data center for drone imagery) and the honest frame that Alaska keeps no count of its small data centers; primary is Alaska Public Media original reporting December 30th, so the fact-checker looks for a DOT&PF primary page for the unit too. Ranked by beat_weight.py rank --velocity (out/velocity/rank.txt), velocity.py check, dedupe_check.py and story_guard.py check all clear.
Primary source: https://www.ktoo.org/2026/12/30/whats-going-on-with-data-centers-in-alaska/ (publication, 2026-12-30).
Format: an illustrated, voiced film in the house engine (Phase 3), never slides; still only by the fallback ladder.

## Phase 2, claims_check FAIL and the ladder (runner, 2026-12-31 UTC)
claims_check FAIL: 11/11 usable, 0 primary (all on the KTOO republication of Alaska Public Media). `velocity.py ladder --event story_failed` printed replace_story. Widened sweep for a replacement with a primary event on or after December 25th: KTOO feed (two pages), Alaska Beacon, Juneau Empire, Juneau Independent, Nome Nugget, Alaska Native News science, UAF news, Alaska Business AI tag, Federal Register API ("artificial intelligence" since Dec 24th: only a DOL joint-employer rule), arXiv, and seven web searches. Found only stale or told items (NOAA Gulf of Alaska seabed deep learning Dec 22nd, told Dec 23rd; DOE bulk-power proposed rule Dec 29th, told Dec 28th and its text never says AI; Alaska Watchman opinions; AOOS heatwave tracker, no AI). No fresh untold candidate, so this story is kept pending a second fact-check pass for primaries: the governor's own platform statement (jktforak.com) for his data center position. Brief: /home/user/alaskaaicarousels/out/2026-12-30/briefs/4.6-2-fact-checker-3.md. If it still has no primary, go down the ladder again (sweep, then the next ladder rung).

## Second ladder pass (runner, 2026-12-31 ~07:40 UTC)
DOT mobile data center story is DEAD: claims_check still FAIL after fact-checker-3 (0 primary). Ladder event recorded (step replace_story, "widen the pool if none is left").
Replacements from the run's verified claims (out/2026-12-30/claims.json), each run through `freshness_gate.py candidates` as this edition's lead (files in replacements/):
- S04 arrowtooth flounder explainable-ML paper (Frontiers, Dec 16th): REJECT, 14 days old.
- S06 FNSB Ordinance 2026-42 moratorium (introduced Dec 17th, hearing Jan 14th): REJECT, 13 days old; no new dated action since (Committee of the Whole is Jan 7th). Also the data center pause topic ran 2026-12-29-velocity-2 (Sitka).
- S05 DNR ADL 109504 Juneau to Cordova fiber easement (Dec 21st): REJECT, 9 days old.
Every other verified story is out: S01 is the deck lead, S02 is v1, S03/S07/S10 no AI element, S08 no Alaska link, S09 Dec 21st/22nd stale and no AI. Dedupe and story_guard not run on rejected stories (freshness is the first gate and refused).
Widened sweep, all empty for a fresh (Dec 25th to 31st) untold Alaska AI primary: Crossref titles with Alaska places created since Dec 24th (beluga line-transect Dec 28th is the deck's subject and no AI; polar bear Prudhoe Bay preprint Dec 28th uses GLMs, no AI; Poker Flat lidar no AI), arXiv abs:Alaska newest (Dec 30th airline delay audit: statistics, no AI), Federal Register "artificial intelligence" and "Alaska" since Dec 26th (only DOL joint-employer and fisheries/AD notices, no AI text), SAM.gov AI+Alaska (no AI notice), Alaska Beacon front page, UAF news, governor newsroom (Dec 24th Mt. Edgecumbe only), NOAA Fisheries Alaska (Gulf substrate deep learning already told Dec 23rd), 6 web searches.
State: v2 has NO story. candidates.json/freshness.json in this folder still describe the dead DOT story; do not build on them.

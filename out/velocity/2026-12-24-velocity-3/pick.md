# 2026-12-24-velocity-3 pick

Story: Drones measure 130 million cubic yards of unstable rock at the Matanuska Narrows.
Commercial UAV News reported December 23rd that Glacier View's Corax LLC flies repeat drone surveys over the Matanuska Narrows Instability, an estimated 130 million cubic yards of unstable rock that could cut highway access and dam the Matanuska River. The work depends on federal rules for flights beyond visual line of sight.

Stakes: land. Who: Glacier View residents along the Matanuska River, whose highway access and utilities a collapse at the Matanuska Narrows could cut.

Why it wins: Commercial UAV News reported December 23rd that Glacier View's Corax LLC flies repeat drone surveys of the Matanuska Narrows Instability, about 130 million cubic yards of unstable rock that could cut highway access and dam the Matanuska River. AI element: uncrewed aircraft and automated photogrammetry measuring ground movement over time, and the pending federal BVLOS rule (Part 108) that decides how far such drones may fly unwatched. The fact-checker verifies every number and the place; if the AI element or the place cannot be sourced, the ladder replaces the story.

Primary source: https://www.commercialuavnews.com/when-mountains-move-mapping-alaska-with-uncrewed-aircraft (publication, 2026-12-23).
Date ahead: None.

Format: Film. A coded map of the Matanuska River at the Narrows (gazetteer places only), the drone's repeat passes building point clouds, the displacement between two surveys. No alert (no date ahead).

Checks run 2026-12-25 UTC: velocity.py check likely_repeat false; story_guard.py CLEAR on all platforms; dedupe_check.py no blocking repeat (see velocity lane HANDOFF note).

## REFRAME (2026-12-25, velocity Phase 2b, after the fact-checker)

The hook "Corax flies repeat drone surveys of the Narrows" was KILLED (claims.json `killed`). The story
stands on verified C01 to C15 instead, reframed: geologist Bretwood Higman contacted Glacier View's
Corax LLC in 2023 about terrain deformation near the community (C03); the Matanuska Narrows
Instability holds an estimated 130 million cubic yards of unstable rock (C04, soft: "estimated");
a collapse could cut the community's highway access and utilities and block the river (C05, C06,
soft: "could"); researchers recruited by Higman covered the slopes with GPS sensors and flew drone
surveys (C14). AI element: Corax's Bill Billmeier is interested in remotely operated drone docking
stations near unstable mountains, autonomous data acquisition (C11, C12), and the proposed FAA Part
108 rule for routine beyond visual line of sight flight (C13). Never say Corax surveys the Narrows,
never name the highway (no source does), never use "one in 30" (that is Portage Lake), never quote
Billmeier. Freshness re-run PASS, story_guard CLEAR. Alert none. Voice mode true (Phase 1 pick).

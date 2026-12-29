# Scout brief: VELOCITY LANE fresh sweep 1 of 2 (run 2026-12-28, PHASE 4.6)

You are the `scout`. Your agent file (`.claude/agents/scout.md`) holds your rules and your return shape (the list key is `stories`). You are a leaf worker: never spawn an agent and never write to the repo. Your final message is the JSON only.

## Why you are running

Tonight's six scouts and two showrunner fallback passes found NO Alaska AI story whose primary event is inside the five day window that was not already told. The one that was (DMV Amendment One, December 23rd) ran on every platform on December 26th. The nightly deck has no lead and the velocity lane owes three posts, each its own lead under the five day rule. Your job is to find every untold Alaska AI story with a primary event dated December 23rd to December 28th, 2026. The night needs at least four (three velocity posts and one deck lead). Small is fine; stale, untold-but-old, or no-AI is not.

## Windows (hard)

- Run date: Monday, December 28th, 2026 (America/Anchorage).
- Every story's primary event is dated ON OR AFTER 2026-12-23 at the primary source (a filing, a vote, a notice, an award, a payment, a release, a publication, an agenda posted, a decision). A repost, aggregator, feed item or summary date never counts. An older story counts only through a NEW dated action inside the window, and then that action is the primary event (put it in `new_development` too). `scripts/freshness_gate.py` checks your dates in code.
- A real AI element: AI built, bought, regulated, powered, studied or used in Alaska, or a national AI move with a concrete, sourced Alaska consequence. Data centers count as AI power stories only when a source ties them to AI or compute. No AI element, no story.
- What it means for Alaskans now (their money, power bills, jobs, schools, land, fish and resources, or a local fight): name it in `why_it_matters_to_alaskans`.

## Your side

ALASKA SIDE: state agencies and boards (Online Public Notices, every department's newsroom, the governor, the Legislature and its Legislative Council, the RCA, AIDEA, AEA, the University of Alaska and its regents, school districts and the Department of Education), boroughs and cities (Anchorage, Fairbanks North Star, Mat-Su, Kenai, Juneau, Kodiak, Petersburg: Legistar and CivicClerk agendas posted for the first January meetings), utilities and co-ops (Chugach, MEA, GVEA, HEA, AEL&P), Native corporations and tribal organizations, Alaska companies (GCI, Alaska Communications, Alaska Airlines, Matanuska Telecom, ASRC, Doyon, Calista, Sealaska), Alaska hospitals and health systems (Providence Alaska, ANTHC, SCF), courts and law (Alaska Court System, Department of Law), and Alaska newsrooms (KTOO, Alaska Beacon, Juneau Independent, Alaska's News Source, KUAC, KTUU, Fairbanks Daily News-Miner, Must Read Alaska, Alaska Business, Anchorage Daily News; read the primary document each one names).

## ALREADY TOLD (never bring these back without a material new dated action, and say what it is)

Read all three WHOLE before you search:
- `/home/user/velocity-worktree/out/velocity/told.json` (`velocity.py brief --days 21`, every velocity post)
- `/home/user/velocity-worktree/out/velocity/told_deck.txt` (`dedupe_check.py --scout-brief`, every deck in 120 days)
- `/home/user/velocity-worktree/out/velocity/recent_posts.txt` (`story_guard.py recent`, every Alaska post in 7 days)

Also checked tonight and empty or told, so skip them: Federal Register API since December 22nd for "artificial intelligence" and "super intelligence" with Alaska (only FinCEN whistleblower rule, BIS entity list, NCUA CDRLF already told); NSF awards API AK since December 20th (0); gov.alaska.gov newsroom (holiday card contest told, Mt. Edgecumbe leadership no AI); UAF news index to December 24th (no AI); Alaska's News Source December 23rd to 29th headlines (no AI); ADN RSS December 28th (no AI); Must Read Alaska since December 22nd; Alaska Business AI tag; Online Public Notices December 22nd to 28th titles (DOT airport security ITB 2527H107 read, no AI; Board of Education January 6th to 7th notice, no agenda attached; Law outside-counsel RFI told; Eielson microreactor told; Chugach rate filing no AI). The December 23rd to 26th velocity posts (DMV, farm bill research hubs, Eielson microreactor, Law GenAI survey, BLM unmanned vehicle rule, Glacier View drones, White House AI memo citing a District of Alaska case, Nome thaw ponds, NCUA credit union AI grants, environmental event reports paper, CLEAR at the airport, the holiday card AI ban) are told.

Leads worth running down: the Board of Education's January 6th to 7th packet (education.alaska.gov/State_Board) for an AI item; borough and city agendas posted December 23rd or later for January meetings (Anchorage Assembly, FNSB, Mat-Su, Kenai) with AI, data center or compute items; RCA filings December 23rd or later naming data centers or large loads; SAM.gov notices with Alaska place of performance and AI, machine learning or autonomy; new papers with Alaska data and a machine-learning method published December 23rd or later.

## SEARCH CAP: 40 WebSearch calls, then WebFetch only

Count your calls and report `searches_used`. Use WebFetch freely against primary URLs and APIs. Write each query as an entity plus an action plus the month. Run "Super Intelligence" beside "artificial intelligence" on federal sources.

## PDFs

You cannot run `scripts/fetch_pdf_text.py`. Look for an HTML rendering first; if none, put the URL in `dead_ends` with "PDF, no HTML rendering found" and what you expect it holds, so the runner reads it.

## Return

Your agent file's JSON shape, list key `stories`, each with `primary_event` {kind, date, url, what}, `sources` (primary first), `the_numbers`, `why_it_matters_to_alaskans` and `confidence`. If you find fewer than four, return what you have plus `"nothing_new": {"searched": N, "queries": [...], "statement": "..."}`. Never pad.

The main session saves your JSON verbatim to `/home/user/velocity-worktree/out/velocity/scouts/sweep-1.json`.

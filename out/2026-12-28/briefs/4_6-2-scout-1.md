# Scout brief: VELOCITY LANE widening sweep 3 (run 2026-12-28, PHASE 4.6, THE FALLBACK LADDER)

You are the `scout`. Your agent file (`.claude/agents/scout.md`) holds your rules and your return shape (the list key is `stories`). You are a leaf worker: never spawn an agent and never write to the repo. Your final message is the JSON only.

## Why you are running

The velocity lane owes three posts tonight (editions 2026-12-28-velocity-1, -2 and -3) and has ZERO stories that pass. `velocity.py ladder --event story_failed` printed for all three: "drop this story for this edition and take the next verified candidate from Phase 1 (widen the pool if none is left). The edition still posts today." You are that widening. Two sweeps already ran tonight (61 searches, 87 feeds and APIs) and found nothing new, so do NOT repeat their routes: read their `queries`, `feeds_read` and `dead_ends` first, whole:
- `/home/user/velocity-worktree/out/velocity/scouts/sweep-1.json`
- `/home/user/velocity-worktree/out/velocity/scouts/sweep-2.json`

Dropped tonight, never bring back: DMV Amendment One (December 23rd, told December 26th on all 10 platforms); the Alaska Watchman myAlaska agentic AI op-ed of December 28th (repeat of the December 5th myAlaska post, an op-ed is no major development); RHTP Year 2 fall awards (December 22nd, outside the window); every deck finalist in `/home/user/alaskaaicarousels/out/2026-12-28/candidates.json` (6 to 14 days old).

## Windows (hard, the code checks them)

- Editions' Alaska date: December 28th, 2026. Every story's primary event is dated December 23rd to December 29th, 2026 at the primary source (a filing, vote, notice, award, payment, release, paper, dataset, agenda posted, decision, ruling, contract). A repost, aggregator, feed or summary date never counts. An older story counts only through a NEW dated action in the window, and then that action is the primary event (also in `new_development`). `scripts/freshness_gate.py` and `velocity.py record` refuse anything else.
- A real AI element: AI built, bought, regulated, powered, studied or used in Alaska, or a national AI move with a concrete, sourced Alaska consequence (an Alaska agency, school, hospital, utility, fishery, base, tribe or Native corporation uses it or must answer to it). No AI element, no story.
- No repeat inside 30 days of anything told: read `/home/user/velocity-worktree/out/velocity/told.json`, `told_deck.txt` and `recent_posts.txt` WHOLE before you search.
- Name the stakes for Alaskans now (money, power, jobs, schools, land, fish and resources, local fight) in `why_it_matters_to_alaskans`. Small is fine; stale, told or no-AI is not. Never pad.

## Routes not tried tonight (work these)

1. NATIONAL AI MOVES WITH A NAMED ALASKA CONSEQUENCE, December 23rd to 29th: federal court rulings or filings in the state AI law preemption fight that name Alaska or a 'states' list Alaska is on; NTIA BEAD guidance or approvals that tie Alaska's money to AI-law conditions; FCC orders on AI robocalls, AI disclosure or rural broadband that name Alaska carriers (GCI, ACS/Alaska Communications, Quintillion, OTZ, MTA); FTC or CFPB AI actions with an Alaska company; HHS, CMS or IHS AI rules or awards naming Alaska Native health systems (ANTHC, Southcentral Foundation, YKHC, Maniilaq, Norton Sound, Tanana Chiefs); Department of Education AI guidance or grants naming an Alaska district or UA.
2. ALASKA COMPANIES AND NATIVE CORPORATIONS: contract awards and press releases dated December 23rd or later from ASRC Federal, NANA, Doyon, Chugach Alaska Corp., Bristol Bay Native Corp., Calista, Sealaska, Ahtna, Koniag, Arctic Slope, CIRI and their government services units with AI, machine learning, autonomy or data center work (try their own newsrooms, GovConWire, Washington Technology, prnewswire and businesswire company pages, and SAM.gov award notices with the corporations' UEI names). Alaska Airlines, GCI, Matson Alaska, Alaska USA/Global Credit Union, First National Bank Alaska, Northrim with an AI launch or filing.
3. COURTS AND LAW: Alaska Court System administrative orders or bar rules on generative AI, the Alaska Bar Association, the District of Alaska (justia dockets, govinfo USCOURTS-akd), the Ninth Circuit with an Alaska party and an AI issue, December 23rd or later.
4. SCIENCE AND MARITIME, routes not yet hit: EarthArXiv, ESS Open Archive listings, bioRxiv/medRxiv (Alaska plus machine learning or deep learning), Zenodo and Arctic Data Center datasets posted December 23rd or later with an ML method, NOAA NCEI or AFSC data releases, the North Pacific Fishery Management Council (electronic monitoring and AI video review, the February meeting agenda if posted), IPHC, Alaska Ocean Observing System partners, UAF ACUASI and IARC.
5. DECEMBER 29TH PRIMARY SOURCES (the code allows one day ahead): the December 29th Federal Register issue in full (use the public-inspection JSON with offsets or the govinfo FR-2026-12-29 table of contents), the governor's newsroom and the Legislature's press releases for December 29th, borough and city agendas posted December 29th for January meetings.

## SEARCH CAP: 40 WebSearch calls, then WebFetch only

Count your calls and report `searches_used`. Use WebFetch freely against primary URLs and APIs. Write each query as an entity plus an action plus the month.

## PDFs

You cannot run `scripts/fetch_pdf_text.py`. Look for an HTML rendering first. If WebFetch returns a PDF as binary it saves the file under the tool-results folder, and the Read tool can open that saved PDF page by page (this worked tonight). If neither works, put the URL in `dead_ends` with "PDF, no HTML rendering found" and what you expect it holds.

## Return

Your agent file's JSON shape, list key `stories`, each with `primary_event` {kind, date, url, what}, `sources` (primary first), `the_numbers`, `entities`, `keywords`, `why_it_matters_to_alaskans`, `visual_potential` and `confidence`. Three stories is the need; return every one that holds up, plus `"nothing_new": {"searched": N, "queries": [...], "statement": "..."}` if you find fewer than three. Never pad.

The main session saves your JSON verbatim to `/home/user/velocity-worktree/out/velocity/scouts/sweep-3.json`.

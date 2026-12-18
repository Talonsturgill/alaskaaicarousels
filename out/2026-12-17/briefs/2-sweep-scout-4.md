# Phase 2 scout brief: Beat D, Policy & money [policy]

Run date: 2026-12-17 (Anchorage), carousel No.140, Alaska.Ai. You are the `scout` agent; follow `.claude/agents/scout.md` and return its JSON shape exactly (the list key is `stories`, never renamed). Repo root: /home/user/alaskaaicarousels (read files there with Read, absolute paths).


## Windows (THE FIVE DAY RULE, owner, December 6th, 2026)
- LEAD eligible: primary event dated on or after 2026-12-12 (run date minus 5).
- ANY story: primary event on or after 2026-12-03 (run date minus 14), or a `new_development` dated on or after 2026-12-12.
- Date the event at the primary source (a filing, vote, release, payment, launch, publication, award, decision). A news article's date, a repost or a feed item date never counts. `scripts/freshness_gate.py` checks your JSON in code.

## Audience (config/brand.yaml)
Alaskans who follow policy, infrastructure, and tech: legislators, staffers, utility execs, journalists, university researchers, tribal corporation staff, AK-based founders, engaged civic professionals. Sophisticated but busy. Not Bay Area tech press. On LinkedIn they also include Outside decision-makers who touch Alaska: federal program officers, defense contractors, energy and fisheries executives. A story that names what it means for Alaskans now (money, power bills, jobs, schools, land, fish and resources, a local fight) is never pushed down by its beat.

## Seasonal notes
Read the "Seasonal Alaska context for the scouts" section of /home/user/alaskaaicarousels/out/2026-12-17/plan.md (four days to the winter solstice and polar night in Utqiagvik; peak heating load and Cook Inlet gas; a new governor since early December and the transition budget; the 35th Legislature's second session in January with prefiling; Bering Sea winter crab, pollock A-season January 20th, NPFMC met in early December; winter Arctic military training; end of the UA fall term).

## ALREADY COVERED (read both files in full; they are the scripts' verbatim output)
- /home/user/alaskaaicarousels/out/2026-12-17/briefs/p2/already_covered.txt : `python3 scripts/dedupe_check.py --scout-brief --date 2026-12-17`. Match leads against the ENTITIES and KEYWORDS. A new URL for the same story is the same story; bring one back only with a MATERIAL new development since its date, and say what it is.
- /home/user/alaskaaicarousels/out/2026-12-17/briefs/p2/recent_posts.txt : `python3 scripts/story_guard.py recent`, the last 7 days of every Alaska post on every platform. Do not return these stories again without a new dated action.

## Your beat
state and federal AI policy touching AK, legislature, RCA, congressional delegation, grants, procurement, defense contracts.

## Beat D extra inputs
- Agency watch leads: `ledger/agency_watch.json` `candidates` is EMPTY tonight (0 entries), so there are no unreported state notices or checkbook payments from our own sweep to verify.
- WHAT WE ALREADY COVERED: read `/home/user/alaskaaicarousels/out/2026-12-17/briefs/p2/coverage_leads.txt` (output of `python3 scripts/coverage.py leads`, verbatim). A lead it does not list is already covered and is not news. Under COVERED BEFORE, MOVED SINCE are covered leads usable only as an UPDATE. The uncovered leads are one input among many, never the slate, and never picked just because they are on the list. Each still owes the five day rule: the record itself dated on or after 2026-12-12 for a lead, or a new dated action (an award, an amendment, a payment, a vote).

## Your feeds (output of `python3 scripts/freshness_gate.py feeds --beat policy`, verbatim)
Read /home/user/alaskaaicarousels/out/2026-12-17/briefs/p2/feeds_policy.txt and WebFetch every feed on it.

## Search protocol (all three steps; a scout that skips a step has not searched)
1. FEEDS FIRST, no search spent. WebFetch every feed and keep each item dated on or after 2026-12-03. Each item is a lead, never a source: follow it to the primary document and date the event there.
2. THE PRIMARY SET: run 10 WebSearch queries, each an entity plus an action plus the month ("Coast Guard Arctic District December 2026"), never a bare topic. Vary outlet-specific, entity-specific and community phrasing.
3. THE FALLBACK LADDER, only while below your minimum, in order: (a) `site:` queries on primary hosts (uscg.mil, noaa.gov, fisheries.noaa.gov, usgs.gov, alaska.edu, nsf.gov, federalregister.gov, alaska.gov, akleg.gov); (b) entity queries built from names in your feed items; (c) the keyless primary routes in config/sources.yaml (NSF awards API, Federal Register API, Legistar, CivicClerk), which cost WebFetch calls and no searches; (d) last week's ledger entities from the ALREADY COVERED block, searched for a NEW dated action only.

## Search cap: 20 WebSearch calls, hard
A session has 200 WebSearch calls for the whole day and six scouts run at once. The cap exists so Phase 3, Phase 3.5 and Phase 12 can still search. Past 20, work by WebFetch against URLs already in hand. Report `searches_used` and every query in `queries`. If you hit the wall, say so in `dead_ends`.

## Return minimum: 3 fresh candidates
Each with a `primary_event` (`kind`, `date` at the primary source, `url` of the primary source, `what`) inside the 14 day window, or a `new_development` inside 5 days. If the whole ladder finds fewer, return what you have plus `"nothing_new": {"searched": N, "queries": [...], "statement": "searched N queries, found nothing new"}` with N at least 12. Never pad with stale or undated stories.

## PDFs
A primary source that is a PDF is not a dead end. You can't run shell commands; look for an HTML rendering or the agency's summary/notice page, and otherwise put the URL in `dead_ends` with the words "PDF, no HTML rendering found" so the showrunner can run `python3 scripts/fetch_pdf_text.py <url>` on it. Never cite a document you could not read. `config/sources.yaml` `refuses_automated_fetch` lists hosts that refuse a fetch and the routes around them; try the source anyway, don't rediscover the workaround.

## Craft notes (top instincts, for visual_potential)
Note what the art could encode: geography, quantity, network, timeline, comparison. Hunt the numbers (megawatts, dollars, dates, jobs, kilometers, fish counts).

## Output
Your final message is the JSON only, nothing else. You can't write files; the showrunner saves it verbatim to out/2026-12-17/scouts/policy.json.

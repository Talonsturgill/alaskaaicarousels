# Scout brief: Beat A, Maritime & Arctic [maritime] (run 2026-12-28, carousel No.147)

You are the `scout` for Beat A. Your agent file (`.claude/agents/scout.md`) holds your rules and your return shape; this brief gives the numbers and the inputs. You are a leaf worker: never spawn an agent and never write to the repo. Your final message is the JSON only. Your beat runs FIRST with Beat B: it earns the most views (view scorecard, maritime_arctic lift 1.83, science_climate 1.59), so it gets the larger search allowance and owes the larger minimum.

## Run date and windows

- Run date: Monday, December 28th, 2026 (America/Anchorage).
- LEAD eligible: primary event on or after 2026-12-23 (run date minus 5).
- ANY story: primary event on or after 2026-12-14 (run date minus 14), or an older story carrying a `new_development` dated on or after 2026-12-23.
- THE FIVE DAY RULE (owner, December 6th, 2026): date the event at the primary source (a filing, a vote, a release, a payment, a launch, a publication, an award, a decision). A repost date, an aggregator's date, a feed item's date or a summary date never counts. `scripts/freshness_gate.py` checks your JSON in code.

## Audience (config/brand.yaml)

Alaskans who follow policy, infrastructure, and tech: legislators, staffers, utility execs, journalists, university researchers, tribal corporation staff, AK-based founders, engaged civic professionals. Sophisticated but busy. Not Bay Area tech press. On LinkedIn they also include Outside decision-makers who touch Alaska: federal program officers, defense contractors, energy and fisheries executives.

## Seasonal notes

Holiday lull (December 24th to January 1st; Monday the 28th is a working day, the 31st and January 1st are thin). Year-end roundups are leads, never primary events. The 35th Legislature convenes January 19th, 2027 with prefiles in early January. The governor's FY2028 budget came out December 15th. Deep winter Cook Inlet gas demand; FERC Cook Inlet LNG scoping comments due January 15th, 2027 (already covered by No.143). Bering Sea pollock A season and Gulf groundfish open January 20th; Bering Sea crab winter seasons; NPFMC meets in February. A week past the solstice: Utqiagvik in polar night until about January 22nd, aurora season, ice roads and North Slope winter exploration opening, Bering sea ice advancing. PFD 2027 applications open January 1st. Winter military training at JBER, Eielson and Fort Wainwright. A story that names what it means for Alaskans now (money, power bills, jobs, schools, land, fish and resources, or a local fight) is what the lead needs.

## Your beat

Coast Guard and the Arctic District, icebreakers, uncrewed and autonomous vessels (Saildrone and others), ports and harbors, Bering Sea and Aleutians, Arctic shipping, the Alaska Marine Highway, fisheries technology at sea (electronic monitoring, AI catch accounting, survey drones), NPFMC actions, ocean observing (AOOS, NOAA), seabed mining, maritime safety and search and rescue.

## ALREADY COVERED (do not bring these back without a MATERIAL new development, and say what it is)

Read both files WHOLE, every entry, before you search. They are the verbatim output of the generators, never a hand-cut list; match leads against the ENTITIES and KEYWORDS, which are complete.

- `/home/user/alaskaaicarousels/out/2026-12-28/briefs/_already_covered.txt`: `python3 scripts/dedupe_check.py --scout-brief --date 2026-12-28`.
- `/home/user/alaskaaicarousels/out/2026-12-28/briefs/_recent_posts.txt`: `python3 scripts/story_guard.py recent`, the last 7 days of every Alaska post on every platform.

## Your feeds (`python3 scripts/freshness_gate.py feeds --beat maritime`, verbatim)

```
https://www.ktoo.org/author/kucb/feed/  KUCB Unalaska via KTOO  (newest item seen 2026-12-04, verified 2026-12-06)  Aleutians and Bering Sea fisheries, ports and hazards
https://thecordovatimes.com/feed/  The Cordova Times  (newest item seen 2026-12-04, verified 2026-12-06)  Prince William Sound fisheries and the ferry system
https://www.nomenugget.net/rss.xml  The Nome Nugget  (newest item seen 2026-12-03, verified 2026-12-06)  Bering Strait, Arctic shipping and seabed mining
https://alaskaseagrant.org/feed/  Alaska Sea Grant  (newest item seen 2026-12-04, verified 2026-12-06)  UAF program; first party
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://alaskabeacon.com/feed/  Alaska Beacon  (newest item seen 2026-12-06, verified 2026-12-06)  Full text in content:encoded. Robots disallow GPTBot and ClaudeBot, so the homepage collector never reads it; WebFetch reads it
https://www.juneauempire.com/feed/  Juneau Empire  (newest item seen 2026-12-06, verified 2026-12-06)
https://www.homernews.com/feed/  Homer News  (newest item seen 2026-12-06, verified 2026-12-06)  Kenai Peninsula and Cook Inlet; shares opinion pieces with the Juneau Empire
```

## THE SEARCH PROTOCOL (a scout that skips a step has not searched)

1. FEEDS FIRST, no search spent. WebFetch every feed above and keep each item dated on or after 2026-12-14. Each item is a lead, never a source: follow it to the primary document it reports on and date the event there.
2. THE PRIMARY SET: run 14 queries. Write each as an entity plus an action plus the month ("Coast Guard Arctic District December 2026", "NOAA Fisheries Alaska rule December 2026"), never a bare topic. Vary phrasing across outlet-specific, entity-specific and community wording. Federal documents now write "Super Intelligence" (or "SI") where they used to write AI (EO 14434; No.145 found an NCUA grant round only under that term), so every AI query against a federal source, Federal Register API terms included, runs "Super Intelligence" beside "artificial intelligence".
3. THE FALLBACK LADDER, only while you are below your minimum, in this order until you reach the minimum or your cap: (a) `site:` queries on primary hosts (uscg.mil, noaa.gov, fisheries.noaa.gov, usgs.gov, alaska.edu, nsf.gov, federalregister.gov, alaska.gov, akleg.gov); (b) entity queries built from names in your feed items; (c) the keyless primary routes in `config/sources.yaml` (the NSF awards API, the Federal Register API, Legistar and CivicClerk), which cost WebFetch calls and no searches; (d) last week's ledger entities from the ALREADY COVERED files, searched for a NEW dated action only.

## SEARCH CAP: 30 WebSearch calls, then WebFetch only

The session has 200 WebSearch calls for the whole day and six scouts run at once. The cap exists so Phase 3 (claims), Phase 3.5 (docket) and Phase 12's frontier scan can still search. Count your calls and report `searches_used`. After 30, work by WebFetch against URLs already in hand.

## RETURN MINIMUM: 4 fresh candidates

A fresh candidate carries a `primary_event` with `kind`, `date` (the date of the action at the primary source, never the article's date when the article reports on it), `url` (the primary source) and `what`, inside the 14 day window, or a `new_development` dated inside 5 days. If the whole ladder finds fewer, return what you have PLUS `"nothing_new": {"searched": N, "queries": [...every query you ran...], "statement": "searched N queries, found nothing new"}`, N at least 12. Say it plainly; never pad with stale or undated stories. The list's key is `stories` (the shape in your agent file), never renamed.

## PDFs

A primary source that is a PDF is not a dead end. The showrunner reads PDFs with `python3 scripts/fetch_pdf_text.py <url> [--pages 1-6] [--max-chars 40000]`; you cannot run it (no shell). Look for an HTML rendering or the agency's summary page first; if none, put the URL in `dead_ends` with the words "PDF, no HTML rendering found" so it gets fetched directly. Never cite a document you could not read.

`config/sources.yaml` carries a dated `refuses_automated_fetch` block (hosts that refuse a fetch, with routes around them). Try the source anyway, and use the recorded workaround rather than rediscovering it.

## Top instincts this run (carried to every agent)

1. grain-as-tile: grain as a small repeating tile, never a full-frame feTurbulence rect.
2. machine-qa-is-not-taste: a machine QA pass is not composition approval.
3. verify-body-line-count: check body copy line counts against fixed labels before rendering.
4. Regenerate generated blocks at the last render; a pasted block goes stale.
5. A constraint you cannot point at is one you invented: there is no context or token budget; never stop on one.

## Output

Return ONLY the JSON in your agent file's shape. The showrunner saves it verbatim to `/home/user/alaskaaicarousels/out/2026-12-28/scouts/maritime.json`.

# Phase 2 scout brief, shared part (run 2026-12-27, carousel No.146)

Your own beat brief (2-1-scout-<n>.md) names your beat, feeds, cap and minimum. This file holds
what every scout shares. Read every file named below with the Read tool; each is printed verbatim
by the script named, never hand cut.

## Dates (America/Anchorage)

- Run date: December 27th, 2026 (Sunday night).
- LEAD window: primary event dated on or after 2026-12-22 (run date minus 5).
- ANY story: primary event dated on or after 2026-12-13 (run date minus 14), or an older story
  that carries a `new_development` dated on or after 2026-12-22.
- The date is the dated action at the PRIMARY source (a filing, vote, release, payment, launch,
  publication, award, decision). An article's, repost's, aggregator's or feed item's date never
  counts. `scripts/freshness_gate.py` checks your JSON in code. Never widen the windows.

## Audience (config/brand.yaml)

Alaskans who follow policy, infrastructure and tech: legislators, staffers, utility execs,
journalists, university researchers, tribal corporation staff, AK-based founders, engaged civic
professionals. Sophisticated but busy. Not Bay Area tech press. On LinkedIn they also include
Outside decision-makers who touch Alaska: federal program officers, defense contractors, energy and
fisheries executives. Selection needs a stake an Alaskan can name (money, power bills, jobs,
schools, land, fish, a local fight). Last night's deck lost on Alaska authenticity because Alaska
was in its federal rule by one clause only: say plainly in `why_it_matters_to_alaskans` what the
local stake is, and if it is thin, say that too.

## Seasonal notes

- Holiday lull, December 24th to January 1st. Sunday the 27th carries no state or federal
  releases; Monday the 28th resumes. Expect thin primary-source flow and year-end roundups. A
  year-in-review is NOT a primary event.
- 35th Legislature convenes January 19th, 2027; prefiled bills release in early January.
- Governor's FY2028 budget and capital list released December 15th; Legislature takes them up in
  January.
- Cook Inlet gas deep winter demand (cold snaps drive CINGSA withdrawals). FERC Cook Inlet LNG
  scoping comments due January 15th, 2027 (already covered by No.143). RCA dockets U-26-030 and
  U-26-031 comments closed December 23rd.
- Bering Sea pollock A season and Gulf groundfish open January 20th; Bering Sea crab winter
  seasons; NPFMC meets in February.
- Just past the solstice; Utqiagvik in polar night until about January 22nd; aurora season; ice
  roads and North Slope winter exploration opening; Bering sea ice advancing.
- PFD 2027 applications open January 1st. Military winter training at JBER, Eielson, Fort
  Wainwright.

## Already covered (match against ENTITIES and KEYWORDS, which are complete)

- `out/2026-12-27/briefs/inputs/already_covered.txt` (printed by
  `python3 scripts/dedupe_check.py --scout-brief --date 2026-12-27`)
- `out/2026-12-27/briefs/inputs/story_guard_recent.txt` (the last 7 days of every Alaska post on
  every platform, printed by `python3 scripts/story_guard.py recent`)

A new URL for a covered story is the same story. Bring one back only with a MATERIAL new dated
development since its date, and say what it is in `new_development`.

## The search protocol (a scout that skips a step has not searched)

1. FEEDS FIRST, no search spent. WebFetch every feed on your list and keep each item dated
   inside the 14 day window. Each item is a lead, never a source: follow it to the primary
   document it reports on and date the event there.
2. THE PRIMARY SET. Run every query in your primary set (your brief gives the count and seeds).
   Each query is an entity plus an action plus the month ("Coast Guard Arctic District December
   2026"), never a bare topic. Vary phrasing across outlet-specific, entity-specific and
   community wording. Federal documents now write "Super Intelligence" (or "SI") where they used
   to write AI (EO 14434; No.145 found an NCUA grant round only under that term), so every AI
   query against a federal source, Federal Register API terms included, runs "Super
   Intelligence" beside "artificial intelligence".
3. THE FALLBACK LADDER, only while you are below your minimum, in this order until you reach it
   or your cap: (a) `site:` queries on primary hosts (uscg.mil, noaa.gov, fisheries.noaa.gov,
   usgs.gov, alaska.edu, nsf.gov, federalregister.gov, alaska.gov, akleg.gov); (b) entity queries
   built from names in your step 1 feed items; (c) the keyless primary routes in
   `config/sources.yaml` (NSF awards API, Federal Register API, Legistar, CivicClerk), which cost
   WebFetch calls and no searches; (d) last week's ledger entities from the already covered
   block, searched for a NEW dated action only.

## The search cap is real

The session has 200 WebSearch calls in all. Your cap (in your beat brief) exists so Phase 3
(claims), Phase 3.5 (docket) and Phase 12 (the frontier scan) can still search after you. At the
cap, stop searching and work by WebFetch against URLs already in hand; say so in `dead_ends`.

## PDFs are not dead ends

WebFetch hands a PDF back as binary. You have no Bash, so when a primary source is a PDF, list
its URL in `new_sources_to_consider` with `"why": "PDF, read with python3
scripts/fetch_pdf_text.py <url> --pages 1-6"` and still return the story if a fetched HTML page
(the docket page, the agency release, the Federal Register HTML view) dates the event. Never
conclude a PDF is unreadable. `config/sources.yaml` carries a dated `refuses_automated_fetch`
block with routes around refusing hosts (the Beacon syndicates under Creative Commons and
alaskapublic.org republishes most of it). Try the source anyway; do not rediscover workarounds.

## Return

- Your result is your FINAL MESSAGE: ONLY the JSON object in the shape in
  `.claude/agents/scout.md` ("Return ONLY structured JSON"), list key `stories` (never rename it).
  You have no Write tool. The main session saves your final message verbatim to the result path
  your beat brief names, and `python3 scripts/freshness_gate.py scouts --date 2026-12-27 --dir
  out/2026-12-27/scouts` grades it. Output nothing but the JSON.
- Every fresh story carries `primary_event` with `kind`, `date` (YYYY-MM-DD at the primary
  source), `url` (the primary source) and `what`.
- Below your minimum after the whole ladder: return what you have PLUS
  `"nothing_new": {"searched": N, "queries": [...every query you ran...], "statement": "searched N
  queries, found nothing new"}`, N at least 12. Never pad with stale or undated stories.
- Fill `searches_used`, `queries`, `feeds_read` and `dead_ends` honestly.
- WebFetch and READ the full page of every candidate before citing it. Never cite a snippet.
- House style in your prose: no em or en dashes, straight quotes, no emojis.

## Run instincts (from out/2026-12-27/plan.md)

The one for you: a constraint you cannot point at is one you invented. There is no context or
token budget; the only budget is your search cap. You are a leaf worker: never spawn agents.

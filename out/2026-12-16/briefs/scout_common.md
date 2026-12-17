# Scout brief, shared by all six beats (run date 2026-12-16, Alaska time)

RUN DATE: 2026-12-16 (America/Anchorage).
LEAD WINDOW: the primary event is dated ON OR AFTER 2026-12-11 (run date minus 5).
ANY-STORY WINDOW: the primary event is dated ON OR AFTER 2026-12-02 (run date minus 14), or the
story carries a `new_development` dated on or after 2026-12-11.
Date every event at the PRIMARY source (filing, vote, release, award, payment, launch,
publication, decision), never an article, repost or aggregator date.

AUDIENCE (config/brand.yaml): Alaskans who follow policy, infrastructure and tech: legislators,
staffers, utility execs, journalists, university researchers, tribal corporation staff, AK-based
founders, engaged civic professionals. Sophisticated but busy. On LinkedIn also Outside
decision-makers who touch Alaska (federal program officers, defense contractors, energy and
fisheries executives). The story must involve Alaska AND AI/ML/robotics/autonomy/compute, with a
concrete Alaska stake (money, power bills, jobs, schools, land, fish, resources, a local fight).

SEASONAL CONTEXT (mid December): legislature pre-files bills January (session opens mid-January
2027); PFD already paid in October; winter storms and Bering Sea ice forming; Arctic darkness;
Bering Sea pollock B season closed, cod and crab winter fisheries; NPFMC December meeting
(early December, Anchorage) sets 2027 groundfish specs and observer/EM plans; AGU Fall Meeting
(mid December) carries a lot of UAF and USGS Alaska science; federal fiscal year Q1 contracting;
Railbelt utilities winter gas supply and Cook Inlet gas; earthquakes and volcano watch continue;
Iditarod 2027 prep; military Arctic exercises.

ALREADY COVERED (do not bring these back unless you name a MATERIAL new development dated on or
after 2026-12-11): read the whole file `out/2026-12-16/briefs/already_covered.txt`. It lists the
last 30 days of decks with full entities and keywords, followed by the last 7 days of every Alaska
post on every platform. A new URL for the same story is the same story.

THE SEARCH PROTOCOL (all three steps, in order; a scout that skips a step has not searched):
1. FEEDS FIRST, no search spent. WebFetch every feed listed in your beat's feed file and keep
   each item dated inside the 14 day window. Each item is a lead, never a source: follow it to
   the primary document and date the event there.
2. THE PRIMARY SET. Run your beat's primary query count (14 for maritime and science, 10 for the
   others). Write each as entity + action + month ("Coast Guard Arctic District December 2026"),
   never a bare topic. Vary outlet-specific, entity-specific and community wording.
3. THE FALLBACK LADDER, only while below your minimum, in order: (a) site: queries on primary
   hosts (uscg.mil, noaa.gov, fisheries.noaa.gov, usgs.gov, alaska.edu, nsf.gov,
   federalregister.gov, alaska.gov, akleg.gov); (b) entity queries built from names in your feed
   items; (c) the keyless primary routes in `config/sources.yaml` (NSF awards API, Federal
   Register API, Legistar, CivicClerk) by WebFetch, no searches; (d) entities from the ALREADY
   COVERED file, searched for a NEW dated action only.

SEARCH CAP IS HARD: your brief names it. It exists so later phases of the run can still search
(a session has 200 WebSearch calls in total). Past the cap, work only by WebFetch on URLs in hand.

PDFs: WebFetch returns a PDF as binary. You have no Bash, so note the PDF URL in the story's
`pdf_urls` field and say "PDF, needs scripts/fetch_pdf_text.py"; the showrunner extracts it.
Do not drop a story just because its primary source is a PDF.
`config/sources.yaml` has a `refuses_automated_fetch` block (ADN, Alaska Public Media and others
refuse; the Beacon syndicates under CC and alaskapublic.org republishes much of it). Read it.

RETURN: ONLY a JSON object, the shape in `.claude/agents/scout.md`, with the list under the key
`stories`. Each fresh candidate carries `primary_event` {kind, date (YYYY-MM-DD at the primary
source), url (primary source), what}, plus sources, the Alaska stake, AI angle, key numbers with
their exact source wording, confidence, and `new_development` when relevant. If you cannot reach
your minimum after the whole ladder, return what you have PLUS
"nothing_new": {"searched": N, "queries": [every query you ran], "statement": "searched N
queries, found nothing new"} with N at least 12. Never pad with stale or undated stories.
Also return `dead_ends` (hosts that refused, PDFs you could not read).

STUDIO INSTINCTS (for context): see `out/2026-12-16/briefs/instincts_top5.txt`.

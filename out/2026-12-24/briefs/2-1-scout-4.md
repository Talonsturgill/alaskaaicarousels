# Scout brief: Beat D, Policy & money [policy]
Run 2026-12-24, carousel No.143. Phase 2 (research sweep), second wave.

You are the `scout` agent (`.claude/agents/scout.md` holds your full rules and the return shape). You are a leaf worker: never spawn another agent, never write to the repo.

## YOUR RESULT AND WHERE IT GOES

You can't write files. RETURN YOUR JSON AS YOUR FINAL MESSAGE, nothing else in that message, in the exact shape in `.claude/agents/scout.md` (the list's key is `stories`, never `candidates`). The next phase runner saves it verbatim to:

    /home/user/alaskaaicarousels/out/2026-12-24/scouts/policy.json

and then runs `python3 scripts/freshness_gate.py scouts --date 2026-12-24 --dir out/2026-12-24/scouts` on it.

## Dates and windows (THE FIVE DAY RULE)

- Run date: 2026-12-24 (Christmas Eve, America/Anchorage).
- LEAD-eligible: the primary event (the dated action at the primary source) is on or after 2026-12-19.
- ANY story: the primary event is on or after 2026-12-10, or it carries a `new_development` dated on or after 2026-12-19.
- Date the event at the primary source itself. An article's date, a repost, an aggregator's date or your summary date never counts. An old record with no new dated action is background only (`background_context: true`, no `primary_event`) and never counts toward your minimum.

## Your beat

Beat D, Policy & money [policy]: state and federal AI policy touching AK, legislature, RCA, congressional delegation, grants, procurement, defense contracts.

## Audience

Alaskans who follow policy, infrastructure, and tech: legislators, staffers, utility execs, journalists, university researchers, tribal corporation staff, AK-based founders, engaged civic professionals. Sophisticated but busy. Not Bay Area tech press. On LinkedIn they also include Outside decision-makers who touch Alaska: federal program officers, defense contractors, energy and fisheries executives. (config/brand.yaml)

## Seasonal Alaska context

Christmas Eve night, three days past the winter solstice: about 5h29m of light in Anchorage, polar
night in Utqiagvik until about January 22nd. The thinnest news night of the year: state offices
closed December 25th, so look for notices, RFPs, intents to award, checkbook entries and court
filings dated December 22nd to 24th, year-end federal actions (Federal Register, agency AI use-case
inventories, DOE, NOAA, DoD), and anything that publishes on the 24th itself. The morning run found
every beat thin and only two lead-eligible items, both now spent, so scouts should go deep on primary
sources rather than wide on news. The 35th Legislature convenes January 19th, 2027, with prefiling in
early January; the governor's FY2028 budget and capital list came out December 15th. Cook Inlet gas at
winter peak demand. Bering Sea pollock A season opens January 20th; NPFMC meets in February.
Military winter training at JBER, Eielson and JPARC. University of Alaska between semesters.

## Top 5 instincts (ledger/instincts.json, confidence >= 0.7; carried into every brief)

1. Apply grain as a small repeating tile (AK.grainTile), never a full-frame feTurbulence rect.
2. Never treat a machine_qa PASS as composition approval; the pixel critics judge composition,
   hierarchy and collision at full size and thumb size.
3. Before rendering, sanity-check long serif/body copy line counts against any fixed-position labels,
   bars or plates; DOM text overlaps pass machine QA but fail the eye.
4. A generated block pasted into a run record goes stale the moment another round runs: regenerate
   gate_status lines at the LAST render, never hand-write them.
5. A constraint you cannot point at is a constraint you invented: there is no context, token or
   remaining-budget gate in this routine.

## THE SEARCH PROTOCOL (the same three steps for every scout; a scout that skips a step has not searched)

1. FEEDS FIRST, no search spent. WebFetch every feed on your list below and keep each item dated inside the 14 day window (on or after 2026-12-10). Each item is a lead, never a source: follow it to the primary document it reports on and date the event there.
2. THE PRIMARY SET. Run 10 queries for your beat. Write each query as an entity plus an action plus the month ("Coast Guard Arctic District December 2026", "NOAA Fisheries Alaska rule December 2026"), never a bare topic. Vary phrasing across outlet-specific, entity-specific and community wording.
3. THE FALLBACK LADDER, only while you are below your minimum, in this order until you reach the minimum or your cap: (a) `site:` queries on primary hosts (uscg.mil, noaa.gov, fisheries.noaa.gov, usgs.gov, alaska.edu, nsf.gov, federalregister.gov, alaska.gov, akleg.gov); (b) entity queries built from names in the feed items of step 1; (c) the keyless primary routes in `config/sources.yaml` (the NSF awards API, the Federal Register API, Legistar and CivicClerk), which cost WebFetch calls and no searches; (d) last week's ledger entities from the ALREADY COVERED block, searched for a NEW dated action only.

## Your search cap: 20 WebSearch calls

At most 20 WebSearch calls, then work by WebFetch against the URLs already in hand. The cap exists so later phases (claims, the docket, the Phase 12 frontier scan) can still search: the session holds 200 WebSearch calls for the whole day across six scouts. Count them and report `searches_used`. When the cap bites, say so in `dead_ends` and keep working.

## Your return minimum: 3 fresh candidates

A fresh candidate carries a `primary_event` with `kind`, `date` (the date of the action at the primary source), `url` (the primary source) and `what`, and its event is inside the 14 day window, or it carries a `new_development` inside 5 days. If the whole ladder finds fewer, return what you have PLUS `"nothing_new": {"searched": N, "queries": [...every query you ran...], "statement": "searched N queries, found nothing new"}`, with N at least 12. Say it plainly; never pad with stale or undated stories.

## PDFs

A primary source that is a PDF is not a dead end. You can't run `scripts/fetch_pdf_text.py` (that needs a shell, which scouts don't have). Look for an HTML rendering or the notice or docket page that links the PDF; if neither exists, put the URL in `dead_ends` with the words "PDF, no HTML rendering found" so the runner can fetch it with `python3 scripts/fetch_pdf_text.py <url>`. Never cite a document you could not read.

## Hosts that refuse an automated fetch

`config/sources.yaml` carries a dated `refuses_automated_fetch` block with the route around each one (the Beacon syndicates under Creative Commons and alaskapublic.org republishes most of it). Read it with your Read tool before you rediscover a workaround; still try a source anyway.

## Your feeds (`python3 scripts/freshness_gate.py feeds --beat policy`, verbatim)

```
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://alaskabeacon.com/feed/  Alaska Beacon  (newest item seen 2026-12-06, verified 2026-12-06)  Full text in content:encoded. Robots disallow GPTBot and ClaudeBot, so the homepage collector never reads it; WebFetch reads it
https://www.juneauempire.com/feed/  Juneau Empire  (newest item seen 2026-12-06, verified 2026-12-06)
https://www.akbizmag.com/feed/  Alaska Business  (newest item seen 2026-12-03, verified 2026-12-06)
```

## Leads for this beat (Phase 2, Beat D)

AGENCY WATCH CANDIDATES (`ledger/agency_watch.json`): the `candidates` list is EMPTY tonight (0 entries). A verified Alaska state notice or checkbook payment naming AI, found by our own sweep and reported by nobody, is still the strongest kind of story this publication has: look for one yourself on the Alaska Online Public Notices and Checkbook Alaska routes in `config/sources.yaml`, dated inside the window (the notice or payment itself, or a new dated action on it: an award, an amendment, a payment, a vote).

WHAT WE ALREADY COVERED, `python3 scripts/coverage.py leads`, verbatim. A lead it does not list is already covered and is not news. Under COVERED BEFORE, MOVED SINCE are covered leads whose record or bill moved after the last story, usable only as an UPDATE. The uncovered leads are one input among many, never the slate, and never picked just because they are on the list; each still owes the five day rule (a new dated action inside the window).

```
UNCOVERED TRACKER LEADS, last 30 days. One input among many, never the slate.
      record:myalaska-agentic-ai-rfi  2026-11-30  agency record  myAlaska agentic AI request for information  https://alaskaaihq.com/agency-ai/myalaska-agentic-ai-rfi/
      record:sourcewell-ai-readiness-cooperative  2026-11-30  agency record  Sourcewell AI readiness cooperative solicitation  https://alaskaaihq.com/agency-ai/sourcewell-ai-readiness-cooperative/
      record:state-employee-copilot-rollout  2026-11-30  agency record  Copilot and Teams transcription for state employees  https://alaskaaihq.com/agency-ai/state-employee-copilot-rollout/
COVERED (not new): 14 leads. See coverage.py check <key>.
```

## 30-day dedupe list (plan.md; stories already told since 2026-11-24)

No.123 Petersburg moratorium update; No.124 Alaska Railroad / AIDEA Houston; No.125 FNSB planning
commission; No.126 USFWS IHA; No.127 NMFS 2027 observer ADP; No.128 Alaska stroke-triage AI;
No.129 DEED / Insight Public Sector checkbook; No.130 H.R. 2347 cleared Congress; No.131 Troopers /
Closure Intelligence; No.132 Chugach Beluga River Unit to Hilcorp; No.133 DOH RFP 2026-1600-0073;
No.134 H.R. 2347 signed, sec. 2117; No.135 DOT&PF RFI 2527H198; No.136 PSMFC EM update to NPFMC;
No.137 RCA docket U-26-030 Chugach LNG; No.138 AIDEA G26-17 Houston withdrawal; No.139 JBER Herrera
sentencing; No.140 Cook Inlet Powerlink match / FY2028 capital list; No.141 NOAA AFSC deep learning
seabed sonar (Gulf of Alaska); No.142 NMFS final rule FR Doc. 2026-26056, Hilcorp ringed seal ITR
with drone-assisted surveys (shipped this morning under 2026-12-22).

Already worked today by the morning run and NOT a lead tonight without a new development: ProPublica
GCI part two (dedupe LIKELY DUPLICATE No.72/No.101), Petersburg Ord. 2026-24A (velocity pool),
agency_watch candidates (empty this morning). RCA comments on U-26-030 / U-26-031 closed December
23rd; CIPLink prequalification answers were due December 22nd: either only as an explicit UPDATE.

## ALREADY COVERED (`python3 scripts/dedupe_check.py --scout-brief --date 2026-12-24`, verbatim)

```
ALREADY COVERED in the last 30 days to 2026-12-24 (a new URL for the same story is the same story; only bring one back with a MATERIAL new development since its date, and say what it is). Match a lead against the ENTITIES and KEYWORDS, which are complete; the topic line is cut.
- 2026-11-24 No.123: Petersburg drafted three data center tests. Then it widened the freeze.
  topic: UPDATE of No.102 (November 1st). Petersburg Borough Ordinance 2026-24, a temporary moratorium on borough building, electrical, plumbing and land use permits for data centers (defined to include artificial intelligence computing). ...
  entities: Petersburg Borough Assembly; Ordinance 2026-24; Petersburg Municipal Power & Light; PMPL; Southeast Alaska Power Agency; SEAPA; Jeff Meucci; Bob Lynn; Jeigh Stanton Gregor; James Valentine; Bob Martin; Donna Marsh; Scott Newman; Steve Harbour; Andrew Mazzella; Mazzella Alaska; Greensparc; KFSK; Petersburg Pilot; Fairbanks North Star Borough; Mitkof Island
  keywords: data center moratorium; second reading; third reading; all data centers amendment; current grid capacity in writing; generators for normal load; backup generation; closed-loop cooling; 100 percent contained; Alaska-licensed engineer; September 30th, 2027; June 21st, 2027; November 30th; Scow Bay standby generation; hydropower; Southeast Alaska
- 2026-11-25 No.124: A $311 million line. Two ends. No named data center.
  topic: UPDATE of No.81 (October 8th) and the AIDEA Houston thread (No.111, No.120). The Alaska Railroad's board gave final approval in the week of November 16th to the $311 million, 32-mile Port MacKenzie rail extension from the port to ...
  entities: Alaska Railroad; AIDEA; Port MacKenzie; Houston; Matanuska-Susitna Borough; Kreiss-Tomkins; Terra Energy; Alaska Beacon; CRISI
  keywords: Port MacKenzie rail extension; final approval; CRISI grant; Amended Second Resolution G26-07; AIDEA match; spending freeze; Houston conveyance; coal-fired data center; reconsideration
- 2026-11-26 No.125: Ends June 30th, 2028. The start waits on the Assembly's vote.
  topic: UPDATE of No.108 (November 7th). On November 10th the Fairbanks North Star Borough Planning Commission voted 11-0, with all eleven members present, to recommend Ordinance 2026-42, the data center moratorium, to the Assembly with ...
  entities: Fairbanks North Star Borough; FNSB Planning Commission; FNSB Assembly; Ordinance 2026-42; Grier Hopkins; Eielson Air Force Base; KTUU; Title 18
  keywords: data center moratorium; Ordinance 2026-42; 11-0; five amendments; June 30th, 2028; ten-month study; 40,000 square feet; gross floor area; January 14th; government purpose exception; Eielson
- 2026-11-27 No.126: 2 to 16 polar bear dens. FWS estimates 8.
  topic: UPDATE of No.99 (October 29th). On November 17th the U.S. Fish and Wildlife Service proposed a one-year incidental harassment authorization (91 FR 73773, docket FWS-R7-ES-2026-4357, comments due December 17th) for AIDEA's winter ...
  entities: U.S. Fish and Wildlife Service; AIDEA; Arctic National Wildlife Refuge; 1002 Area; Coastal Plain; SnowDens; Kaktovik; Southern Beaufort Sea polar bear stock; 91 FR 73773; FWS-R7-ES-2026-4357; Resolution G26-05; Alaska Beacon
  keywords: polar bear; denning; incidental harassment authorization; seismic; vibroseis; Monte Carlo; 10,000 iterations; 95 percent interval; aerial infrared survey; exclusion zone; comment deadline; December 17th; ANWR
- 2026-11-28 No.127: The final plan grew. Five of six selection rates fell.
  topic: UPDATE of No.115 (November 14th) and No.86 (October 14th). NMFS's FINAL 2027 Annual Deployment Plan for North Pacific observers and electronic monitoring, agenda item B2 for the North Pacific Council's December 4th to 9th meeting ...
  entities: NMFS; NOAA Fisheries Alaska Regional Office; North Pacific Fishery Management Council; Annual Deployment Plan; ODDS; Kodiak; False Pass; Gulf of Alaska; Bering Sea and Aleutian Islands; agenda item B2
  keywords: electronic monitoring; fishery observers; annual deployment plan; final 2027 ADP; selection rates; partial coverage; Gulf trawl EM; EM video review; AI video review; ex-vessel fee; False Pass shoreside observer
- 2026-11-29 No.128: The transfer call beat the CT report. Proof is still out.
  topic: UPDATE of No.110. Alaska's AI stroke-triage network as STAT reported it on November 24th: the Alaska Stroke Coalition (a volunteer nonprofit founded 2023) runs RapidAI so a CT flags a suspected large vessel occlusion in seconds ...
  entities: Alaska Stroke Coalition; RapidAI; Providence Alaska Medical Center; Alaska Native Medical Center; Kelly Isaacs; Kevin Myrick; Lucy He; Ryan Wilson; Dylan Latif; STAT; Katie Palmer; HB 27; Genevieve Mina; Alaska Department of Health; Rural Health Transformation Program; CMS; Utqiagvik; Juneau; Anchorage
  keywords: stroke; AI triage; large vessel occlusion; thrombectomy; neurointerventionalist; CT perfusion; clot retrieval; outcome data; stroke designations; major emergency; three-year reporting; evidence; rural hospitals; transfer time
- 2026-12-01 No.129: Free to schools. $498,946.90 from the General Fund.
  topic: Checkbook Alaska shows the Department of Education and Early Development (Teaching and Learning Support) paid Insight Public Sector Inc $498,946.90 from the General Fund on November 18th, invoice November 3rd, described 'FY27 AI ...
  entities: Department of Education and Early Development; DEED; Teaching and Learning Support; Insight Public Sector Inc; Prodigy Learning; Minecraft Education; AI Ready Skills; Checkbook Alaska; Washington OSPI; Statewide IT Academy; ISTE; Coding in Minecraft; Cyber in Minecraft; General Fund
  keywords: AI literacy; K-12; school licenses; no cost; checkbook; state spending; Minecraft; AI Ready; middle school; transparency; FY27; agency AI purchase
- 2026-12-02 No.130: 249 to 176. Alaska's whole delegation voted yes.
  topic: H.R. 2347 cleared Congress on December 1st when the House agreed to the Senate amendment 249 to 176 (roll call 332, Begich yea), after Senate passage 62 to 33 on November 19th (Murkowski and Sullivan yea); no presidential signing ...
  entities: H.R. 2347; U.S. House; U.S. Senate; Nick Begich; Lisa Murkowski; Dan Sullivan; Regulatory Commission of Alaska; RCA; Department of Energy; Alaska DNR; Fairbanks North Star Borough; North Slope; Railbelt
  keywords: H.R. 2347; roll call 332; Federal Power Act; section 224(d); section 229; data centers; rate class; RCA; North Slope lease; Fairbanks moratorium
- 2026-12-03 No.131: $61,000. State Troopers licensed Closure. Anchorage put it to a vote.
  topic: The Alaska State Troopers paid Closure Intelligence, Inc (NY) $61,000 on October 28th for a 'Closure Intelligence License Agreement PO 270003644' (invoice October 9th, General Fund), coded in Checkbook Alaska as 'Business ...
  entities: Alaska State Troopers; Department of Public Safety; Closure Intelligence; Anchorage Assembly; Anchorage Police Department; Sean Case; Checkbook Alaska; Carahsoft
  keywords: Closure Intelligence; police AI; license agreement; checkbook; expense coding; jail calls; Anchorage ordinance; police technology oversight; public vote
- 2026-12-04 No.132: $54 million a year for LNG terminal space. No LNG bought yet.
  topic: Chugach Electric announced three agreements on December 3rd: its two-thirds Beluga River Unit stake goes to Hilcorp in a non-cash sale for about 21 Bcf of payment gas through June 2030, Hilcorp firm supply runs to June 30th, ...
  entities: Chugach Electric; Hilcorp; Beluga River Unit; Kenai LNG; Nikiski; Regulatory Commission of Alaska; JBER; U.S. Air Force; Golden Valley Electric; Matanuska Electric; Enstar; Larry Persily; Cook Inlet
  keywords: Cook Inlet gas; LNG imports; terminal capacity; gas supply contract; electric rates; AI data centers; JBER data center sites; Railbelt utilities; RCA review
- 2026-12-05 No.133: 77,540 travel authorizations in one year. Alaska plans to automate them.
  topic: Alaska Department of Health RFP 2026-1600-0073, the Alaska Electronic Service Authorization Solution: a September 4th Notice of Intent to Award names Telligen most advantageous at 787.92 of 1,000 points (Conduent 611.32, Comagine ...
  entities: Alaska Department of Health; Division of Health Care Services; Telligen; Conduent; Comagine; Concourse Tech; Gainwell; Alaska Medicaid; RFP 2026-1600-0073; Jackie Lea
  keywords: Medicaid service authorization; prior authorization; automatic decisioning; automation incentive; Medicaid travel; non-emergent transportation and accommodation; notice of intent to award; fixed price incentive contract; AI review; state AI procurement
- 2026-12-06 No.134: 12 data center topics the new law lets Alaska ask about
  topic: UPDATE: H.R. 2347, the Bipartisan American Affordability and Jobs Act of 2026, signed December 3rd. Section 2117 creates the Data Center Community Assistance Program: within 180 days the Energy Department must offer State, local ...
  entities: H.R. 2347; Section 2117; Data Center Community Assistance Program; U.S. Department of Energy; Federal Power Act section 229; Fairbanks North Star Borough; Fairbanks North Star Borough Assembly; FNSB Planning Commission; Alaska's News Source; White House
  keywords: data center community assistance; data center siting; local government data center questions; plain-English toolkit; voluntary developer data; data center moratorium; Fairbanks data center vote; who pays for grid upgrades; data center rate class; federal second opinion
- 2026-12-07 No.135: 15 DOT&PF training subjects, one names AI
  topic: Alaska DOT&PF RFI 2527H198 (Online Public Notice 226120, published December 7th, Southcoast Region): an annual training RFI listing 15 numbered training subjects; line 9, 'Data Analytics, Artificial Intelligence, and Emerging ...
  entities: Alaska DOT&PF; RFI 2527H198; Online Public Notice 226120; Southcoast Region; AK Marine Highway System
  keywords: Alaska DOT&PF training RFI; AI training state employees; public sector AI training Alaska; RFI 2527H198
- 2026-12-08 No.136: 738 pollock camera drives from 2025. 74% reviewed.
  topic: PSMFC's B9 update to the North Pacific Fishery Management Council (uploaded November 25th, December meeting in Anchorage): EM video review status, pollock 2025 at 74% of 738 drives reviewed and 2026 at 70% of 574 so far, fixed ...
  entities: PSMFC; North Pacific Fishery Management Council; NMFS; Annual Deployment Plan; agenda item B9; Egan Center; Bering Sea and Aleutian Islands pollock trawl; Gulf of Alaska
  keywords: Alaska pollock electronic monitoring video review; PSMFC EM review 2025 drives; NMFS 2027 annual deployment plan AI; EM video AI Alaska fisheries
- 2026-12-10 No.137: December 23rd closes comment on Chugach's LNG and Beluga plan
  topic: UPDATE of No.132: the RCA's December 9th public notice (Online Public Notices 226151) opening docket U-26-030 (Chugach's LNG import cost recovery) and U-26-031 (sale of Chugach's 66.67% Beluga River Unit working interest to ...
  entities: Regulatory Commission of Alaska; Chugach Electric Association; Hilcorp Cook Inlet, LLC; Harvest Midstream; Beluga River Unit; Kenai LNG; Nikiski; CINGSA; JBER
  keywords: RCA U-26-030 Chugach LNG cost recovery; U-26-031 Beluga River Unit sale Hilcorp; Chugach LNG import public comment December 23; Chugach Electric bills 18% 22% LNG
- 2026-12-15 No.138: Houston land withdrawn. North Slope lease on hold.
  topic: UPDATE of No.120: AIDEA Resolution G26-17 (December 15th) withdraws the authority's original and revised application for about 19,500 acres near Houston after DNR approved about 6,800 acres (ADL 234762) on November 10th and ...
  entities: Alaska Industrial Development and Export Authority; Alaska Department of Natural Resources; Matanuska-Susitna Borough; STAK Energy; John Crowther; Rebecca Windt Pearson; Senate Resources Committee; Houston; Deadhorse
  keywords: AIDEA Houston land withdrawn G26-17; AIDEA Houston industrial park data centers; DNR reconsideration STAK Energy North Slope lease; ADL 234762 Houston conveyance
- 2026-12-16 No.139: 15 years, and the clause Alaska added July 1st
  topic: A federal judge in Alaska sentenced former JBER soldier Seth Herrera to 15 years in prison and 20 years of supervised release (KTUU reported December 16th) for crimes in which he used AI tools to alter nonexplicit images of ...
  entities: Seth Herrera; Joint Base Elmendorf-Richardson; JBER; U.S. District Court for the District of Alaska; U.S. Attorney Michael Heyman; KTUU; HB 239; Chapter 9 SLA 26; AS 11.61.121; AS 11.61.122; HB 47; Sarah Vance; Senate Judiciary; Homeland Security Investigations; Army Criminal Investigation Division
  keywords: AI-generated child sexual abuse material; generated obscene child sexual abuse material; regardless of whether an actual child was used; class B felony; class C felony; 100 items prima facie; federal sentence 15 years; plea range 15 to 20 years; 200 months; 180 months; HB 47 organization civil penalties; Senate Judiciary
- 2026-12-17 No.140: $142.3 million unfunded. The December 15th capital list carries no CIPLink line.
  topic: The Alaska Energy Authority still has $142.3 million of the Cook Inlet Powerlink's $206.5 million non-federal match to find after securing $64.2 million against a $206.5 million DOE award, and the governor's FY2028 capital ...
  entities: Alaska Energy Authority; AEA; Cook Inlet Powerlink; CIPLink; Cook Inlet; U.S. Department of Energy; Office of Management and Budget; Governor's FY2028 capital budget; Railbelt; Beluga; Soldotna; Addendum 04
  keywords: CIPLink unfunded match; $142.3 million; $206.5 million DOE award; $64.2 million secured; FY2028 capital list no CIPLink line; prequalification answers December 22nd; HVDC submarine cable; cable factory capacity 2027; Cook Inlet second transmission path
- 2026-12-22 No.142: 60 to 120 meters up, drones join the seal watch.
  topic: NMFS final rule FR Doc. 2026-26056 (published December 22nd, in force through December 22nd, 2031) lets drones fly the weekly ringed seal survey on Hilcorp Alaska's Beaufort Sea ice roads and trails: flown 60 to 120 meters up by ...
  entities: NMFS; NOAA Fisheries; Hilcorp Alaska; Beaufort Sea; North Slope; ringed seal; Marine Mammal Commission; Federal Register
  keywords: incidental take regulations; ringed seal survey by drone; 60 to 120 meters altitude; 50 meter seal buffer; 150 meter lair buffer; 15 meter marker; 800 meter stops; weekly survey; 13 takes a year; ice roads and trails; five year rule
- 2026-12-23 No.141: About 12 percent error.
  topic: NOAA Fisheries' Alaska Fisheries Science Center (December 22nd feature) describes a deep learning model that reads Gulf of Alaska seabed type from fisheries survey sonar at about 12 percent error overall, about 94 percent ...
  entities: NOAA Fisheries; Alaska Fisheries Science Center; AFSC; Gulf of Alaska; Kodiak; Kenai; Limnology and Oceanography Methods; Agarwal; Rooper; Williams
  keywords: seabed substrate deep learning; 12 percent error; 94 percent sand and mud precision; 78 percent bedrock precision; 95 percent survey year agreement; 38 and 120 kHz; finer than 30 meters; fisheries acoustic survey; habitat maps

EARLIER, 31 to 120 days back (ledger/topics.json binds a 90-day repeat rule: a lead on one of these stories inside 90 days comes back only as an UPDATE with the material new development named). Headline and the first five entities:
- 2026-08-26 No.41: Five National Science Foundation projects, funded across six awards to University of Alaska campuses in summer 2026, obligate 18,647,929 dollars to teach machin | National Science Foundation; University of Alaska Fairbanks; University of Alaska Anchorage; Erin Trochim; Christine Waigl
- 2026-08-27 No.42: Rainmaker Technology Corporation, an El Segundo company operating on the Kenai Peninsula since June, flew drone based glaciogenic cloud seeding over the Kenai o | Rainmaker Technology Corporation; Kenai Peninsula Borough; EL-151; EL-153; Stratus
- 2026-08-28 No.43: Thirty Lake Beds After a Cold Alaska Winter | Permafrost Discovery Gateway; Woodwell Climate Research Center; Anna Liljedahl; Ingmar Nitze; Alfred Wegener Institute
- 2026-08-29 No.44: Written Before the Water | Woods Hole Oceanographic Institution; Oregon State University; University of Alaska Fairbanks; NOAA Fisheries; Chukchi Sea
- 2026-08-30 No.45: Eight Machines, One Sheet | Alaska Department of Health; PeaceHealth Ketchikan Medical Center; Alaska Stroke Coalition; MapHabit; Maniilaq Association
- 2026-08-31 No.46: The Unsewn Volume | Federal Communications Commission; Universal Service Administrative Company; USAC; Rural Health Care Program; Telecommunications Program
- 2026-09-01 No.47: Fairbanks Wrote One Line Twice | Fairbanks North Star Borough; Resolution 2026-25; Garrett Armstrong; Scott Crass; Sarah Hollister
- 2026-09-02 No.48: Counted by hand. Counted by machine. Same answer. Now Fairbanks votes. | Fairbanks North Star Borough; FNSB Assembly; FNSB Clerk; Proposition 3; Barbara Haney
- 2026-09-03 No.49: Five turning. One still. A new load with no number on it. | Kodiak Electric Association; U.S. Navy; Spruce Cape; Terror Lake; Pillar Mountain
- 2026-09-04 No.50: The state's own words go this far and stop. | Alaska Department of Natural Resources; Division of Mining, Land and Water; AIDEA; City of Houston; Matanuska-Susitna Borough
- 2026-09-05 No.51: One Race Late | Alaska Public Offices Commission; Anthropic; Jonathan Kreiss-Tomkins; Zac Johnson; Drake Thomas
- 2026-09-06 No.52: Two Instruments, One Line | NOAA Fisheries; Alaska Fisheries Science Center; North Pacific Fishery Management Council; Partial Coverage Fishery Monitoring Advisory Committee; NMFS
- 2026-09-07 No.53: A Comma Hides $20,632,119.41 | FPDS-NG; USAspending; Leisnoi Professional Services LLC; Koniag IT Systems; Tuknik Government Services
- 2026-09-09 No.54: The Sentence That Isn't in Executive Order 14421 | Executive Order 14421; Department of Energy; 16 U.S.C. 824o; Federal Power Act; Railbelt Reliability Council
- 2026-09-10 No.55: One Agenda. Two Items. One Vote. | Anchorage Assembly; Anchorage Police Department; Real Time Crime Center; AO 2026-108; Keith McCormick
- 2026-09-11 No.56: Section 1200 Is Called Interruption | Enstar; CINGSA; Hilcorp; Cook Inlet; Kenai
- 2026-09-12 No.57: The Permit Knows Where the Machine Is | NMFS; Office of Naval Research; Beaufort beluga; Eastern Chukchi beluga; Arctic ringed seal
- 2026-09-13 No.58: Alaska's Senate Voted on Who Pays. Its House Didn't. | H.R. 9340; Ratepayer Protection Act; House Committee on Energy and Commerce; Brett Guthrie; Alaska Senate Bill 250
- 2026-09-14 No.59: The Plan Got $250,000. The Aircraft Got More. | Ryan Air; Tanana Chiefs Conference; ACUASI; University of Alaska Fairbanks; Alaska Department of Health
- 2026-09-15 No.60: One center. 17,210 outside it. | Executive Order 14426; Department of Veterans Affairs; Federal Register; VetPop2023; Census ACS
- 2026-09-17 No.61: The University of Alaska Generative AI Security Standard, effective January 2025 and therefore twenty months old, which binds every user of UA computing resourc | University of Alaska; UA Office of Information Technology; Board of Regents; Ben Shier; UAA
- 2026-09-18 No.62: Out of Nenana and Back, With the Finding Pending | ACUASI; University of Alaska Fairbanks; International Testing Agency; Windracers; Sysmex America
- 2026-09-19 No.63: Utqiagvik Observers and an Arctic Ocean Model | AAOKH; International Arctic Research Center; University of Alaska Fairbanks; MOM6 COBALT ARC11k; Communications Earth and Environment
- 2026-09-20 No.64: Every Notice Went Up. None Came Down. | Kenai Peninsula Borough; Rainmaker; Alaska DNR; Alaska Department of Environmental Conservation; KPB Assembly
- 2026-09-21 No.65: So far, the Cook Inlet data center is a document. | DeepGreen Cook Inlet SPV LLC; FERC; Alaska Energy Authority; Curtis W. Thayer; ORPC
- 2026-09-23 No.66: What Mat-Su's Plate Reader Ban Actually Reaches | Matanuska-Susitna Borough Assembly; MSB 23.30; Ordinance Serial No. 26-106; Information Memorandum 26-181; Michael Bowles
- 2026-09-24 No.67: Tested at Nenana. Awarded in New York. Next stop unnamed. | XPRIZE Wildfire; Nenana; Nenana Municipal Airport; University of Alaska Fairbanks; ACUASI
- 2026-09-25 No.68: Six Data Center Sites. Two Answer to Juneau. | STAK Energy; ADL 422741; Milepost 390; Dalton Highway; Alaska DNR
- 2026-09-26 No.69: "Source access is not the same thing as editorial judgment." | Alaska News; alaskanews.com; Communities News LLC; Walter; Cale Green
- 2026-09-27 No.70: A Bigger Tank, Not a Bigger Engine | Bradley Lake; Dixon Glacier; Alaska Energy Authority; Curtis Thayer; FERC
- 2026-09-28 No.71: A Say on 5 Megawatts at Eielson, Until September 30th | Eielson Air Force Base; Oklo; Spruce Lake; 354th Fighter Wing Public Affairs; KUAC
- 2026-09-29 No.72: Limited or Sunset? What Alaska Adds to the E-Rate Record | FCC; USAC; E-Rate; WC Docket 26-133; FCC 26-41
- 2026-09-30 No.73: Right for Most of Alaska. Wrong for Kodiak. | Google; AI Overviews; Alaska Department of Public Safety; Alaska Wildlife Troopers; Alex Wick
- 2026-10-01 No.74: Three Yeas, Three Short, No Start Date | H.R. 9340; Ratepayer Protection Act; U.S. Senate; U.S. House; Lisa Murkowski
- 2026-10-02 No.75: Alaska's SNAP Bill Reads a Year That Opened Thursday | Public Law 119-21; SNAP; USDA Food and Nutrition Service; Alaska Department of Health; Division of Public Assistance
- 2026-10-03 No.76: Fairbanks Votes Tuesday. Six Voices on AI Data Centers | Fairbanks North Star Borough Assembly; Miguel Ramirez; Alexis Howell; Nick LaJiness; Shelly Shupe
- 2026-10-04 No.77: Togiak missed by 702 fish. Its tower counted 10 minutes an hour. | Alaska Department of Fish and Game; Togiak River; Wood River; Bristol Bay counting towers; WASSIP Technical Document 18
- 2026-10-05 No.78: More than three Alaskas of power, planned for Prudhoe Bay. | North Slope Power; North Slope Borough; Twenty First Century Utilities; Prudhoe Bay; EIA
- 2026-10-06 No.79: Of 150 cited, 119 used AI. | University of Alaska Anchorage; University of Alaska Board of Regents; Dean of Students Office; Aaron Dotson; Stephanie Erickson
- 2026-10-07 No.80: Alaska's second wire has a passenger list. | U.S. Department of Energy; Chris Wright; Alaska Energy Authority; Curtis Thayer; Alaska delegation
- 2026-10-08 No.81: 829 Acres, 20 Years, and a Notice That Named No Tenant | University of Alaska; UA Land Management; Adrienne Stolpe; Terra Energy; Terra Energy Center Corporation
- 2026-10-09 No.82: Alaska's newest rare-earth AI won't hunt for ore. It will mind microbes. | National Science Foundation; NSF EPSCoR; University of Alaska Anchorage; University of Alaska Fairbanks; Montana Technological University
- 2026-10-10 No.83: A 123-vote lead. 1,235 ballots still out. | Fairbanks North Star Borough; FNSB Assembly; Alexis Howell; Miguel Ramirez; Nick LaJiness
- 2026-10-11 No.84: 14 days in code, or a limit set in policy? | Anchorage Assembly; AO 2026-108; Mayor Suzanne LaFrance; Keith McCormick; Sydney Scout
- 2026-10-12 No.85: 57 of 112 said outlaw large AI data centers in Mat-Su. | Mat-Su Sentinel; Flip the Script State Edition; Glenn Massey Theater; Palmer; Alaska DNR
- 2026-10-14 No.86: Software can read the tape. 76 boats would still lose the camera. | North Pacific Fishery Management Council; NMFS; NOAA Fisheries; Alaska Fisheries Science Center; Advisory Panel
- 2026-10-15 No.87: Fairbanks' grid had 15 MW to spare. This carousel is one gigawatt wide. | Golden Valley Electric Association; GVEA; KUAC; Ashley Bradish; Doug Burgum
- 2026-10-16 No.88: "The Governor's office has not given us permission to attend." | Alaska Department of Natural Resources; DNR; John Crowther; AIDEA; Alaska Industrial Development and Export Authority
- 2026-10-17 No.89: Forecasts now run on AI. The map under them has holes. | NOAA; AIGFS; GFS; GDAS; National Weather Service
- 2026-10-19 No.90: One rock. Two readings. | Alaska DNR; Division of Oil and Gas; ENSTAR; Hilcorp; AIX Energy
- 2026-10-20 No.91: Played Bethel's Yup'ik, the model most often answered across the sea. | Brandeis University; AmericasNLP 2026; Meta; MMS-LID; Whisper
- 2026-10-21 No.92: The State Flew the Kuskokwim. An AI Prospector Arrived. | Geomorphic AI; Golden Dyke Exploration LLC; Masi Resources; Alaska Division of Geological and Geophysical Surveys; USGS Earth MRI
- 2026-10-22 No.93: Cook Inlet's AI data center named AEA. AEA says they never spoke. | DeepGreen Cook Inlet SPV LLC; Alaska Energy Authority; CIPLink; ORPC; FERC
- 2026-10-23 No.94: "Only" two zones. 97 percent of the map. | Fairbanks North Star Borough; Mayor Grier Hopkins; FNSB Assembly; FNSB Planning Commission; GVEA
- 2026-10-24 No.95: The sky has no state rule. The ground does now. | Kenai Peninsula Borough; KPB Assembly; Mayor Peter Micciche; Len Niesen; Rainmaker Technology Corporation
- 2026-10-25 No.96: 96 trillion cubic feet. "No method" to market it. | USGS; Department of the Interior; STAK Energy; Alaska DNR; North Slope Borough
- 2026-10-27 No.97: The decision could beat December 7th. The handoff likely won't. | AIDEA; Alaska DNR; John Crowther; Eric Forrer; David Eastman
- 2026-10-28 No.98: $75 million behind eight locks. $25 million at $9.25 a share. | AIDEA; Northstar Fiber Development LLC; Resolution G26-11; NuCube Energy; NuSun
- 2026-10-29 No.99: One line of code. Harassed denning bears went 6 to 22. | U.S. Fish and Wildlife Service; Alaska Oil and Gas Association; Beaufort Sea ITR; Arctic National Wildlife Refuge; Prudhoe Bay
- 2026-10-30 No.100: 50 to 100 MW, or 3 gigawatts. | Ky Holland; John Boyle; STAK Energy; House District 9; Alaska DNR
- 2026-10-31 No.101: The FCC cleared GCI's Arctic fiber deal citing Starlink, regardless of whether | FCC; GCI; Quintillion; Alaska Communications; Starlink
- 2026-11-01 No.102: Not how big. What it plugs into. | Petersburg Borough Assembly; Petersburg Planning Commission; Petersburg Municipal Power and Light; Southeast Alaska Power Agency; Greensparc
- 2026-11-02 No.103: Its "Strategic Partner" is a cable still on paper. | DeepGreen Cook Inlet SPV LLC; Alaska Energy Authority; CIPLink; Cook Inlet PowerLink; FERC
- 2026-11-03 No.104: Pause. Never hyperscale. Believer. Embrace. | Jonathan Kreiss-Tomkins; Bernadette Wilson; Dave Bronson; Treg Taylor; Alaska Department of Natural Resources
- 2026-11-04 No.105: Weight. Cold. Mountains. The Army's Alaska drone, taken apart. | 11th Airborne Division; 2nd Mobile Brigade Combat Team; Richardson Training Area; Fort Wainwright; Angel Ascent
- 2026-11-05 No.106: Notice over numbers. | Anchorage Assembly; Anchorage Police Department; AO 2026-108(S); Eva Gardner; Erin Baldwin Day
- 2026-11-06 No.107: No Senate race drew more from AI-company employees. Zero Alaska addresses. | Alaska Beacon; Federal Election Commission; Mary Peltola; Dan Sullivan; Anthropic
- 2026-11-07 No.108: A data center, sized like an 800-seat venue. | Fairbanks North Star Borough; FNSB Planning Commission; Ordinance 2026-42; Kellen Spillman; Title 18
- 2026-11-08 No.109: Who drafted UA's AI statement? | University of Alaska Board of Regents; University of Alaska; AI Engaged; Gregory Hartley; Joel Potter
- 2026-11-09 No.110: 254 rural health awards. Seven include AI. | Alaska Department of Health; Centers for Medicare & Medicaid Services; Rural Health Transformation Program; Alaska Stroke Coalition; MapHabit
- 2026-11-10 No.111: 6,800 acres, down from 19,500. | Alaska Department of Natural Resources; John Crowther; AIDEA; Alaska Industrial Development and Export Authority; Houston
- 2026-11-11 No.112: Past a gigawatt, the rate falls. | Alaska Department of Natural Resources; Division of Oil and Gas; STAK Energy; ADL 422741; Dalton Highway
- 2026-11-12 No.113: Alaska Data Corporation and InvestNorth, announced by Gov. Dunleavy on November 9th: an AIDEA subsidiary meant to facilitate distributed data centers in communi | Alaska Industrial Development and Export Authority; AIDEA; Alaska Data Corporation; AKDC; InvestNorth
- 2026-11-13 No.114: Waymo's cold-weather self-driving testing in Alaska this winter: its November 5th post said it would run closed-course evaluations and heavy snowfall data colle | Waymo; Waymo Driver; Chris Bonelli; Golden Valley Electric Association; GVEA
- 2026-11-14 No.115: NOAA Fisheries' Draft 2027 Annual Deployment Plan for observers and electronic monitoring off Alaska, posted November 6th: a preliminary $5.45M partial-coverage | NOAA Fisheries; NMFS; Alaska Regional Office; Alaska Fisheries Science Center; North Pacific Fishery Management Council
- 2026-11-15 No.116: UPDATE of No.109: University of Alaska regents postponed the vote on AI Engaged, the four-page system AI statement of intent, to February and directed the AI Co | University of Alaska Board of Regents; University of Alaska; AI Engaged; AI Coordinating Council; Ben Shier
- 2026-11-17 No.117: On the Naknek, the newest salmon counter listens. | Bristol Bay Regional Seafood Development Association; BBRSDA; National Fish and Wildlife Foundation; NOAA Fisheries; SeaSignal Technologies
- 2026-11-18 No.118: For 261 minutes, no flight left Alaska. | FAA; Air Space Intelligence; SMART; Alaska Airlines; Flyways
- 2026-11-19 No.119: Asked to wait, AIDEA's board met behind closed doors. | AIDEA; Jonathan Kreiss-Tomkins; Mike Dunleavy; Randy Ruaro; Becky Windt Pearson
- 2026-11-20 No.120: Two land rights decided. One still open. | Alaska DNR; Alaska LNG; AGDC; AIDEA; Mat-Su Borough
- 2026-11-21 No.121: The Senate bill names Alaska once. | H.R. 2347; Bipartisan American Affordability and Jobs Act; Shelley Moore Capito; Lisa Murkowski; Dan Sullivan
- 2026-11-22 No.122: Alaska's AI budget order changes hands December 7th. | Administrative Order 359; Mike Dunleavy; Office of Management and Budget; Jonathan Kreiss-Tomkins; Alexei Painter
```

## Every Alaska post on every platform, last 7 days (`python3 scripts/story_guard.py recent`, verbatim)

```
12-17,12-24  15 Years for a Former JBER Soldier in an AI Abuse Image Case 15 years in federal prison for a former JBER sold
12-17  Google must pay $1 billion over Gemini and kids under 13 $1 billion is what Google must pay under an FTC order
12-17  Fairbanks weighs a data center permit moratorium A data center drawing 5 MW or more at peak would get no land 
12-18  December 15th, Alaska's governor said he's "very interested" in a law regulating data center development, the 
12-18  35 pages, and Alaska's DMV bid for its at-home driver test sets no accuracy standard for the automated face ma
12-18  $142.3 million is still missing from the Cook Inlet power link's match, and the governor's December 15th capit
12-18  AIDEA's new director reviews Alaska data center investments $200 million in financial commitments since Octobe
12-18  About $46 million keeps Alaska's state IT servers and licenses running in the FY2028 budget. Every new dollar 
12-18  $10 is the fee for Alaska's at-home driver knowledge test today, per the State's bid. The vendor could charge 
12-22,12-24  60 to 120 meters up, drones join the seal watch. NMFS final rule FR Doc. 2026-26056 (published December 22nd, 
12-22,12-24  The Bar for These Ears 
12-23,12-24  About 12 percent error. NOAA Fisheries' Alaska Fisheries Science Center (December 22nd feature) describes a de
12-23,12-24  CLEAR opens its first Alaska lanes at Anchorage's airport, $219 a year at CLEAR's list price The Alaska Intern
12-23,12-24  Alaska's Department of Law asks outside law firms how they use generative AI, 20 pages due January 12th A Dece
12-23,12-24  Governor Kreiss-Tomkins's 2027 holiday card contest bars AI art, entries close December 31st The governor's fi
12-23  A Photo Teaches the Echo 
12-23  Homeschool students built a working sensor dashboard. Ten high school students from across rural Alaska spent 
12-24  $1.6 million, the biggest Year 2 rural health award in Alaska so far, comes with ears. The state health depart
```

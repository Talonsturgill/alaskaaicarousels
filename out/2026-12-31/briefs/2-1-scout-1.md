# Scout brief: Beat A, Maritime & Arctic [maritime], run 2026-12-31 (carousel No. 149)

You are the `scout` for Beat A. Follow `.claude/agents/scout.md`. Your final message is the JSON return shape in that file, under the key `stories` (never rename it), and nothing else.

## Dates
- Run date: 2026-12-31 (America/Anchorage).
- LEAD window (THE FIVE DAY RULE): the primary event is dated ON OR AFTER 2026-12-26.
- ANY story window: primary event ON OR AFTER 2026-12-17, or an older story carrying a `new_development` dated on or after 2026-12-26.
- Date the event at the primary source (the filing, vote, release, payment, launch, publication, award, decision), never at a repost, an aggregator or a news article's own date when the article reports on it. `scripts/freshness_gate.py` checks this on your output.
- The Federal Register does not publish on January 1st.

## Audience
Alaskans who follow policy, infrastructure, and tech: legislators, staffers, utility execs, journalists, university researchers, tribal corporation staff, AK-based founders, engaged civic professionals. Sophisticated but busy. Not Bay Area tech press. On LinkedIn they also include Outside decision-makers who touch Alaska: federal program officers, defense contractors, energy and fisheries executives. (config/brand.yaml, audience)

## Seasonal notes
- New Year's week. The Federal Register does not publish on January 1st (federal holiday), so the
  last FR issues in the window are December 29th to 31st; state offices are thin between holidays.
- 35th Alaska Legislature convenes in Juneau in mid January 2027; bill prefiling releases come in
  early January. The new administration's first budget and AI promises are live (site tracker).
- Deep winter: sea ice building in the Bering and Chukchi, freeze-up on rivers, polar night north of
  the Brooks Range, aurora season, avalanche and cold-snap power load on the Railbelt and Cook Inlet gas.
- Bering Sea pollock A season and Pacific cod trawl open January 20th; NPFMC meets in early February;
  the Alaska Marine Science Symposium is in late January in Anchorage (program and abstracts surface now).
- Iditarod is in March (entries and sponsors surface now); Fur Rondy late February.
- Military: JBER, Eielson and Fort Wainwright winter training; the Eielson microreactor bid is already covered.
- Year-end: annual reports, 2026 recaps and "year in review" pieces are not news events; a lead still
  needs a dated primary action inside five days (on or after December 26th).

## Your beat
Beat A, Maritime & Arctic [maritime]: Coast Guard and the Arctic District, icebreakers, uncrewed and autonomous vessels (Saildrone and others), ports and harbors, Bering Sea and Aleutians, Arctic shipping, the Alaska Marine Highway, fisheries technology at sea (electronic monitoring, AI catch accounting, survey drones), NPFMC actions, ocean observing (AOOS, NOAA), seabed mining, maritime safety and search and rescue.
MARITIME AND SCIENCE RUN FIRST: they earn the most views (view scorecard 2026-12-05, maritime_arctic lift 1.83 over 10 posts, science_climate 1.59 over 38, against 0.30 for government_policy), so this beat has the larger search allowance and the larger minimum.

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

## THE SEARCH PROTOCOL (three steps; a scout that skips a step has not searched)
1. FEEDS FIRST, no search spent. WebFetch every feed above and keep each item dated inside the 14 day window (on or after 2026-12-17). Each item is a lead, never a source: follow it to the primary document it reports on and date the event there.
2. THE PRIMARY SET. Run 14 queries for this beat. Write each as an entity plus an action plus the month ("Coast Guard Arctic District December 2026", "NOAA Fisheries Alaska rule December 2026"), never a bare topic. Vary phrasing across outlet-specific, entity-specific and community wording. Federal documents now write "Super Intelligence" (or "SI") where they used to write AI (EO 14434; No.145 found an NCUA grant round only under that term), so every AI query against a federal source, Federal Register API terms included, runs "Super Intelligence" beside "artificial intelligence".
3. THE FALLBACK LADDER, only while you are below your minimum, in this order until you reach it or your cap: (a) `site:` queries on primary hosts (uscg.mil, noaa.gov, fisheries.noaa.gov, usgs.gov, alaska.edu, nsf.gov, federalregister.gov, alaska.gov, akleg.gov); (b) entity queries built from names in the feed items of step 1; (c) the keyless primary routes in `config/sources.yaml` (the NSF awards API, the Federal Register API, Legistar and CivicClerk), which cost WebFetch calls and no searches; (d) last week's ledger entities from the ALREADY COVERED block, searched for a NEW dated action only.

## SEARCH CAP: at most 30 WebSearch calls
The session has 200 WebSearch calls in all, and Phase 3, Phase 3.5 and Phase 12 still need about 65 after the six scouts. The cap is real: past it, work by WebFetch against the URLs you already hold. If the ceiling bites, say so in `dead_ends` and keep working.

## RETURN MINIMUM: at least 4 fresh candidates
A fresh candidate carries a `primary_event` with `kind`, `date` (at the primary source), `url` (the primary source) and `what`, inside the 14 day window, or a `new_development` inside 5 days. If you can't reach 4 after the whole ladder, return what you have PLUS `"nothing_new": {"searched": N, "queries": [...every query you ran...], "statement": "searched N queries, found nothing new"}` with N at least 12. Say it plainly; never pad with stale or undated stories.

## PDFs
A primary source that is a PDF is not a dead end. You can't run a shell, so follow `.claude/agents/scout.md` ("A PRIMARY SOURCE THAT IS A PDF"): find the HTML rendering or the landing page, and otherwise list the PDF URL as "PDF, no HTML rendering found" so the showrunner can run `python3 scripts/fetch_pdf_text.py <url> [--pages 1-6] [--max-chars 40000]` on it.

Hosts that refuse an automated fetch, and the route around each, are in `config/sources.yaml` under `refuses_automated_fetch`: try the source anyway, and don't spend the run rediscovering a workaround.

## Top 5 instincts (ledger/instincts.json, confidence at least 0.7; injected into every brief)
TOP 5 INSTINCTS (confidence >= 0.7, ledger/instincts.json, highest confidence then most recently confirmed)
1. [unnamed | conf 0.99 | confirmed 2026-09-26] A GENERATED BLOCK PASTED INTO A RUN RECORD GOES STALE THE MOMENT ANOTHER ROUND RUNS. gate_status.py prints 'do not hand-write these lines' and run 2026-08-05 pasted it once, then rendered four more times, and the scorer caught the block contradicting the shipped artifacts on four rows. Regenerate it at the LAST render, not the first. CONFIRMED 2026-08-07: the block was pasted after the critic round, a third revision round then ran, and the scorer found it reporting 29 qa warns and 'score_report.json missing' on a deck that measured 20 and had scored. The pasted-block verifier only runs at the completion gate, which is AFTER the last chance to be wrong about it in a subagent's eyes.
2. [unnamed | conf 0.99 | confirmed 2026-09-26] AK.grainTile RETURNS A DATA URL, NOT A CANVAS. Passing it to createPattern throws, the page errors, and the slide produces NO PNG AT ALL, which is a hard render failure rather than a warning. It is documented for a repeating CSS background on a DOM div at mix-blend-mode overlay and opacity 0.05 to 0.12, which is also how the demo deck uses it. Grain is a DOM layer over the graded art canvas, never a canvas fill.
3. [machine-qa-is-not-taste | conf 0.99 | confirmed 2026-07-21] Never treat a machine_qa PASS as composition approval; the pixel critics judge composition, hierarchy, and collision at full size and thumb size.
4. [verify-body-line-count | conf 0.99 | confirmed 2026-07-21] Before rendering, sanity-check long serif/body copy line counts against any fixed-position labels, bars, or plates; DOM text overlaps pass machine QA but fail the eye.
5. [grain-as-tile | conf 0.99 | confirmed 2026-07-18] Apply grain as a small repeating tile (AK.grainTile), never a full-frame feTurbulence rect.

## ALREADY COVERED (`python3 scripts/dedupe_check.py --scout-brief --date 2026-12-31`, verbatim)
```
ALREADY COVERED in the last 30 days to 2026-12-31 (a new URL for the same story is the same story; only bring one back with a MATERIAL new development since its date, and say what it is). Match a lead against the ENTITIES and KEYWORDS, which are complete; the topic line is cut.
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
- 2026-12-24 No.143: Up to 30 anchors. About 250 acres. Not built yet.
  topic: FERC notice of scoping for the Cook Inlet LNG Project (docket PF26-11-000, FR Doc. 2026-25940, notice dated December 16th, published December 21st): a floating storage and regasification unit moored to the converted Osprey ...
  entities: FERC; Cook Inlet LNG, LLC; Osprey Platform; West Foreland; Cook Inlet; Federal Register; Railbelt
  keywords: LNG import terminal; floating storage and regasification unit; FSRU; drag-embedment anchors; 250 acres of seafloor; reused subsea pipelines; 7.7 miles of new 12-inch pipe; mileposts 3.7 to 11.4; 421 acres construction; 534 acres operation; scoping comments January 15th; PF26-11-000
- 2026-12-25 No.144: 0.12 radians
  topic: A seismic deployment near Fairbanks (Journal of Vibration and Acoustics, DOI 10.1002/jova.70011, published online December 20th): about 15 months of continuous ambient seismic noise from a dense array heard the ground's geometric ...
  entities: University of Alaska Fairbanks; EWHALE Lab; Elizabeth Whitney; Falk Huettmann; Fairbanks; Journal of Vibration and Acoustics; Interior Alaska
  keywords: permafrost; ambient seismic noise; geometric phase sensing; 0.12 radians; spring thaw; autumn refreeze; noise source direction; dense seismic array; 15 months of recording; September 2027; black spruce muskeg; machine learning preprint
- 2026-12-26 No.145: 27%
  topic: Interior's proposed offshore safety rule (BSEE and MMA, Federal Register December 22nd, FR 2026-26076, regulations.gov BSEE-2026-0331, comments due February 22nd, 2027) would have operators assess the cybersecurity risk in their ...
  entities: Bureau of Safety and Environmental Enforcement; Marine Minerals Administration; Department of the Interior; Federal Register; regulations.gov; Arctic OCS; ANCSA corporations
  keywords: offshore OT cybersecurity; operational technology; SEMS audit; 27% audited; 50% never audited; cyberattack response drills; proposed rule; BSEE-2026-0331; February 22nd, 2027 comment deadline; Arctic OCS exploratory drilling; $10,845 per company; 64 operators
- 2026-12-27 No.146: Drone rule cleared White House review. Did Alaska's clause?
  topic: The FAA's Part 108 BVLOS drone rule cleared White House (OIRA) review on December 22nd as "Consistent with Change" after 165 days and is still unpublished, so whether the 2025 draft's Alaska clause (Section 1205, "could, if ...
  entities: Federal Aviation Administration; Part 108; OIRA; reginfo.gov; Federal Register; U.S. Department of Transportation; Drone Infrastructure Inspection Grant; Simpler.Grants.gov; DRONELIFE; Tribal governments; Bethel; Bristol Bay; Kuskokwim delta
  keywords: BVLOS drone rule; Part 108; OIRA review concluded; Consistent with Change; 165 days of review; Section 1205; intrastate aviation in Alaska; 400 feet AGL; 1,320 lb; $9 million drone inspection grants; February 19th, 2027 deadline; 75 percent federal share
- 2026-12-28 No.147: DOE's draft rule now names Alaska.
  topic: DOE's proposed rule "Securing the United States Bulk-Power System" (RIN 1901-AB79, FR Doc. 2026-26453), filed for public inspection December 28th and published December 29th, writes "Alaska, Hawaii, and the Territories" into its ...
  entities: U.S. Department of Energy; Executive Order 14421; Federal Register; RIN 1901-AB79; Alaska Energy Authority; Alaska Intertie; Railbelt; Willow; Healy; Denali; Hawaii; the Territories
  keywords: bulk-power system rule; 69 kV definition; names Alaska; 138 kV Intertie; 170-mile line; August 26th date test; SI Super Intelligence; materially governs; large language models out of scope; associated article; 60 day comment window; January 27th webinar; foreign adversary grid equipment
- 2026-12-29 No.148: 1.65 percent.
  topic: NMFS publishes the 2027 standard ex-vessel prices for the North Pacific Observer Program fee (FR Doc. 2026-26456, 91 FR 86974, published December 29th, signed December 22nd, effective January 1st, 2027): the fee stays 1.65 ...
  entities: National Marine Fisheries Service; NOAA Fisheries; North Pacific Observer Program; North Pacific Fishery Management Council; Federal Register; 2027 Annual Deployment Plan; Unalaska; Dutch Harbor; Unimak Island; Port Moller; Aleutian Islands; Kodiak Island; Homer; Kachemak Bay; Cordova
  keywords: observer fee; 1.65 percent; standard ex-vessel prices; 2027 prices; halibut $9.05; sablefish $2.33; partial coverage; electronic monitoring; EM video AI review; pending staff resources; AI means Aleutian Islands; billed in 2028; round weight; headed and gutted

EARLIER, 31 to 120 days back (ledger/topics.json binds a 90-day repeat rule: a lead on one of these stories inside 90 days comes back only as an UPDATE with the material new development named). Headline and the first five entities:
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
- 2026-11-24 No.123: Petersburg drafted three data center tests. Then it widened the freeze. | Petersburg Borough Assembly; Ordinance 2026-24; Petersburg Municipal Power & Light; PMPL; Southeast Alaska Power Agency
- 2026-11-25 No.124: A $311 million line. Two ends. No named data center. | Alaska Railroad; AIDEA; Port MacKenzie; Houston; Matanuska-Susitna Borough
- 2026-11-26 No.125: Ends June 30th, 2028. The start waits on the Assembly's vote. | Fairbanks North Star Borough; FNSB Planning Commission; FNSB Assembly; Ordinance 2026-42; Grier Hopkins
- 2026-11-27 No.126: 2 to 16 polar bear dens. FWS estimates 8. | U.S. Fish and Wildlife Service; AIDEA; Arctic National Wildlife Refuge; 1002 Area; Coastal Plain
- 2026-11-28 No.127: The final plan grew. Five of six selection rates fell. | NMFS; NOAA Fisheries Alaska Regional Office; North Pacific Fishery Management Council; Annual Deployment Plan; ODDS
- 2026-11-29 No.128: The transfer call beat the CT report. Proof is still out. | Alaska Stroke Coalition; RapidAI; Providence Alaska Medical Center; Alaska Native Medical Center; Kelly Isaacs
```

## Last 7 days of every Alaska post on every platform (`python3 scripts/story_guard.py recent`, verbatim)
```
12-24  Alaska Department of Law asks law firms about generative AI On December 23rd the Alaska Department of Law issu
12-24  Alaska rural health award comes with an AI scribe · The Bar for These Ears On December 22nd the Alaska Departm
12-25   Bids are open to wire a planned microreactor into the Eielson Air Force Base grid Responses are due January 6
12-25   Comments are open on a BLM rule that would count unmanned vehicles as off-highway vehicles Comments close Feb
12-25,12-26   FERC is taking comments on a floating gas import plan in Cook Inlet Comments close January 15th. Up to 30 dra
12-25  Alaska AI this week as state lawyers ask firms about generative AI Four things moved in Alaska AI this week. T
12-25  CLEAR's $219 a year ID lanes reach Anchorage airport CLEAR now has lanes at Ted Stevens Anchorage Internationa
12-25  Beaufort Sea Ringed Seal Surveys by Drone Under NMFS Rule 60 to 120 meters up, a drone hangs over a Beaufort S
12-25  2 of Apple's 2026 App of the Year picks made opposite bets. Bevel AI Health Coach won on the Watch. (Not Borin
12-25  Your Thumb Takes Back the Photo Your Thumb Takes Back the Photo
12-25,12-26  0.12 radians A seismic deployment near Fairbanks (Journal of Vibration and Acoustics, DOI 10.1002/jova.70011, 
12-25,12-26  Alaska's at-home DMV test will be watched mostly by AI, and a second flagged violation fails you, but a person
12-25,12-26  A White House memo on enforcing existing federal law against AI harms cites a District of Alaska case in footn
12-25,12-26  A deep learning detector maps thaw ponds around Nome at 30 to 50 cm detail, from 2012 to 2023 A paper publishe
12-25,12-26  One Desk at a Time 
12-25,12-28  An estimated 130 million cubic yards of loose rock hangs over Glacier View. A collapse could cut the town's hi
12-26  2 rules for AI in Fairbanks classrooms for now, per the superintendent. AI is generally not recommended or all
12-26  About 15 months of nonstop ground noise near Fairbanks went into this permafrost study. The slide shows what i
12-26,12-27  27% Interior's proposed offshore safety rule (BSEE and MMA, Federal Register December 22nd, FR 2026-26076, reg
12-26,12-27  Up to $25,000 per grant for credit union AI, and 3 Alaska credit unions hold the required designation On Decem
12-26,12-27  December 23rd farm bill lets UAF compete to host new farm research hubs, with AI in one focus and no money pro
12-26,12-27  2 Alaska co-authors on a paper aiming AI at environmental event reports A journal paper published online Decem
12-26  Still in the Box 
12-27  0 patients enrolled. That's the line in a preliminary $245,477 Alaska rural health award for remote monitoring
12-27  Questions Before Gadgets Questions Before Gadgets
12-27,12-28  Drone rule cleared White House review. Did Alaska's clause? The FAA's Part 108 BVLOS drone rule cleared White 
12-27,12-28  Which Way It Leans 
12-28  11 sonar sites from Alaska to Northern California, and the AI counters tended to undercount fish moving in the
12-28  400 feet above ground was the 2025 draft's line for these drones, and on this map it follows Alaska's terrain.
12-28,12-29  DOE's draft rule now names Alaska. DOE's proposed rule "Securing the United States Bulk-Power System" (RIN 190
12-28,12-29  Override Asked. Signer Not Named. 
12-29  On December 4th, 2025, Alaska answered 4 vendor questions on its myAlaska AI request, all about the app's soft
12-29,12-30  1.65 percent. NMFS publishes the 2027 standard ex-vessel prices for the North Pacific Observer Program fee (FR
12-29,12-30  1,102-bus grid model based on the Alaska Railbelt finds siting benefit varies nearly threefold A HICSS-60 conf
12-29,12-30  7,181 Alaska forecast points test six California trained quake models A single author preprint posted to Zenod
12-29,12-30  100 to 300 homes per megawatt in Sitka's draft data center pause Sitka's DRAFT Ordinance 2026-32 would pause d
12-29,12-30  Nothing To Lean On 
12-29  3 things are out, per DOE's proposal, from gear installed before August 26th to data center backup used only o
12-30  $7 million is what project lead Richard Wies estimated a second phase of Alaska's AURORA-AI would need to prod
12-30,12-31  Every Bear in a Box 
12-31  Over 385,000 Alaska soil readings to check satellite maps #Shorts Over 385,000 soil moisture and active layer 
12-31  35 percent. That's how many of a polar bear detector's flags held a bear on new satellite images, in a USGS st
12-31  On December 29th EPA published a diesel rule that notes Alaska commenters' safety concerns about derates in su
```

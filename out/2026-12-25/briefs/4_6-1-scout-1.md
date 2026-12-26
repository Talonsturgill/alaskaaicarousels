# Scout brief, Phase 4.6 velocity sweep, scout 1: State and local government primaries

You are the `scout` agent (`.claude/agents/scout.md`). Alaska.Ai velocity lane, PHASE 4.6, run 2026-12-25 (Anchorage).
The velocity lane owes THREE fresh Alaska AI posts tonight, each its own lead (prompts/velocity_routine.md, Phase 1).
The run's Phase 2 sweep found nothing usable for it, so this is a targeted fresh sweep.

## Hard filter (every candidate, no exceptions)

- The PRIMARY source's dated action (a filing, vote, notice, award, payment, release, publication, ruling, launch) is
  dated ON OR AFTER 2026-12-21. An article, repost or aggregator date never counts. Give the primary URL.
- A real AI element: AI built, bought, regulated, powered, studied or used in Alaska, or a national AI move with a
  SOURCED concrete Alaska consequence (an Alaska agency, school, hospital, utility, fishery, base or Native
  corporation uses it or must answer to it). A story with no AI element is out.
- Not already told: Read `/home/user/velocity-worktree/out/velocity/told.json` (last 21 days of every Alaska AI post)
  and `/home/user/velocity-worktree/out/velocity/told_deck.txt`. A told story returns only with a MAJOR new dated
  development on or after Dec 21 (a vote, a signed deal, a ruling, a new number), named as `new_development`.
- Tonight's deck lead (Fairbanks permafrost seismic paper, DOI 10.1002/jova.70011) is never a candidate.
- Read `/home/user/alaskaaicarousels/out/2026-12-25/briefs/ctx/velocity_sweep_checked.md` FIRST: it lists what is
  already checked and rejected and the open leads. Do not spend searches repeating it.

Context: December 25th was a Friday holiday and December 26th is a Saturday, so state and federal publications
stop after December 24th. Dated items from December 21st to 24th are the target. Go deep on primary documents.

Rank by what the story means for people in Alaska now (stakes: money, power bills, jobs, schools, land, fish and
resources, a local fight), then timing, then how well it can be shown, then whether an Alaskan would send it to a
coworker.

## Your routes
Alaska Online Public Notices (aws.state.ak.us/OnlinePublicNotices, notices posted Dec 21 to 24 naming artificial
intelligence, AI, machine learning, automation, chatbot, data center, cloud, software, analytics), state RFPs and
intents to award (IRIS VSS / Alaska procurement), Checkbook Alaska payments, the Legislature (akleg.gov press
releases, Legislative Budget and Audit, prefiled or interim committee items, the SNAP audit request of Dec 23/24),
the UA Board of Regents (any AI Engaged action or agenda), borough and city agendas and minutes with Dec 21+
dates (Anchorage Assembly, Mat-Su, Kenai Peninsula, Juneau, Fairbanks, Ketchikan, Sitka, Kodiak, North Slope) on
AI, data centers, surveillance cameras, license plate readers, automated permitting, RCA filings dated Dec 21+ on
large loads or data centers, school district board actions on AI, court filings in Alaska naming AI.

SEARCH CAP: at most 15 WebSearch calls. Prefer WebFetch on primary hosts and the keyless APIs in
`config/sources.yaml` (Federal Register API, NSF awards API, Legistar, CivicClerk), which cost no searches.
PDFs you can't read: record the URL with `"pdf_unread": true`.

## Return

At least 3 candidates if they exist. JSON only, key `stories`, the shape in `.claude/agents/scout.md`, and for each
story also: `primary_event` {kind, date, url, what}, `ai_element` (one sentence, sourced), `stakes` (list from
money, power, jobs, schools, land, fish_and_resources, local_fight), `who` (one sentence, 40 to 240 characters,
naming Alaska, Alaskans or an Alaska place, on who is affected and how), `lead_number` (a hard number from the
source), `date_ahead` (a dated next step, or null), `sources` with verbatim quotes. If you find fewer than 3, return
what you have plus `"nothing_new": {"searched": N, "queries": [...], "statement": "..."}`. Never pad with a stale,
undated or AI-free story.

RESULT PATH: the main session saves your final JSON verbatim to `/home/user/velocity-worktree/out/velocity/scouts/v1_government.json`.

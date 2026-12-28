# Phase 2 scout brief: Beat F, Community signal [community]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

What Alaskans are actually discussing about tech and AI. Angles and salience only, never sole sourcing, and a community story still needs a dated primary event to be a candidate. REDDIT IS NOT REACHABLE (WebFetch refuses reddit, site:reddit.com returns no Reddit). ADN and Alaska Public Media refuse a fetch too (see sources.yaml). Reachable routes, in order: (1) minuted public testimony at assemblies, the RCA and legislative hearings; (2) letters and op-eds in the Juneau Empire, Homer News and the Alaska Beacon feeds, the Alaska Landmine and Must Read Alaska; (3) Hacker News through the Algolia API, ONE query at most: https://hn.algolia.com/api/v1/search_by_date?query=Alaska&tags=(story,comment)&hitsPerPage=20

Holiday week: assemblies mostly do not meet December 22nd to January 1st, so check the meetings that DID happen December 13th to 22nd for minuted testimony.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat community`, verbatim)

```
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://www.juneauempire.com/feed/  Juneau Empire  (newest item seen 2026-12-06, verified 2026-12-06)
https://www.homernews.com/feed/  Homer News  (newest item seen 2026-12-06, verified 2026-12-06)  Kenai Peninsula and Cook Inlet; shares opinion pieces with the Juneau Empire
```

## Your numbers

- Search cap: AT MOST 15 WebSearch calls. The cap exists so later phases can still search;
  past it, work by WebFetch against URLs already in hand.
- Primary set: 10 queries. Seeds below; rewrite any that a feed item makes sharper, keep the
  entity plus action plus month shape, and keep the count.
- Return minimum: at least 3 fresh candidates, else the `nothing_new` block (N at least 12).

## Primary set seeds

1. Juneau Empire letter artificial intelligence December 2026
2. Homer News opinion AI December 2026
3. Alaska Landmine AI December 2026
4. Must Read Alaska artificial intelligence December 2026
5. Anchorage Assembly testimony data center December 2026
6. Fairbanks North Star Borough Assembly technology December 2026
7. Alaska school district AI policy December 2026
8. Alaska Beacon commentary AI December 2026
9. Alaska Native corporation AI December 2026
10. Juneau Assembly technology December 2026

## Result

Your final message is the JSON object and nothing else, `"beat": "community"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/community.json`.

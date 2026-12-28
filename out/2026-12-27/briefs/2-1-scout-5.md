# Phase 2 scout brief: Beat E, Field AI, robotics & national-with-AK-teeth [field]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

Aviation, drones on land, oil and gas, mining, wildlife, robotics deployments, and national or global AI stories whose CONCRETE Alaska impact is provable.

For a national story, the CONCRETE Alaska impact must be provable from a document, not inferred. Last night lost on Alaska authenticity for exactly that reason.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat field`, verbatim)

```
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://www.homernews.com/feed/  Homer News  (newest item seen 2026-12-06, verified 2026-12-06)  Kenai Peninsula and Cook Inlet; shares opinion pieces with the Juneau Empire
https://www.akbizmag.com/feed/  Alaska Business  (newest item seen 2026-12-03, verified 2026-12-06)
```

## Your numbers

- Search cap: AT MOST 20 WebSearch calls. The cap exists so later phases can still search;
  past it, work by WebFetch against URLs already in hand.
- Primary set: 10 queries. Seeds below; rewrite any that a feed item makes sharper, keep the
  entity plus action plus month shape, and keep the count.
- Return minimum: at least 3 fresh candidates, else the `nothing_new` block (N at least 12).

## Primary set seeds

1. Alaska drone delivery December 2026
2. FAA Alaska drone OR BVLOS December 2026
3. North Slope oil AI OR automation December 2026
4. Alaska mine permit December 2026 decision
5. Alaska wildlife drone survey December 2026
6. Alaska aviation weather camera AI December 2026
7. Hilcorp OR ConocoPhillips Alaska December 2026 announcement
8. Alaska Railroad technology December 2026
9. Alaska robotics deployment December 2026
10. national AI rule Alaska impact December 2026

## Result

Your final message is the JSON object and nothing else, `"beat": "field"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/field.json`.

# Phase 2 scout brief: Beat C, Power & compute [power]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

Data centers, grid, gas supply, AI energy footprint in AK, broadband, fiber and satellite tied to AI workloads.

Straight energy and data center posts score 0.36 lift when told without a local stake; a story that names power bills or jobs is never pushed down. Do not touch or second-guess Gas Watch numbers; ledger/gaswatch*.jsonl and power*.json are cron data.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat power`, verbatim)

```
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://alaskabeacon.com/feed/  Alaska Beacon  (newest item seen 2026-12-06, verified 2026-12-06)  Full text in content:encoded. Robots disallow GPTBot and ClaudeBot, so the homepage collector never reads it; WebFetch reads it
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

1. Alaska data center December 2026
2. Railbelt grid Chugach Electric December 2026
3. Cook Inlet gas supply December 2026 announcement
4. Regulatory Commission of Alaska order December 2026
5. AIDEA data center December 2026
6. Alaska broadband BEAD December 2026
7. GCI fiber Alaska December 2026
8. Starlink OR Kuiper Alaska December 2026
9. Matanuska Electric OR Golden Valley Electric December 2026
10. Alaska LNG December 2026 announcement

## Result

Your final message is the JSON object and nothing else, `"beat": "power"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/power.json`.

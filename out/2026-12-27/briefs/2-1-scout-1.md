# Phase 2 scout brief: Beat A, Maritime & Arctic [maritime]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

Coast Guard and the Arctic District, icebreakers, uncrewed and autonomous vessels (Saildrone and others), ports and harbors, Bering Sea and Aleutians, Arctic shipping, the Alaska Marine Highway, fisheries technology at sea (electronic monitoring, AI catch accounting, survey drones), NPFMC actions, ocean observing (AOOS, NOAA), seabed mining, maritime safety and search and rescue.

This beat earns the most views (maritime_arctic lift 1.83 over 10 posts). You start first with the larger allowance and owe the larger minimum.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat maritime`, verbatim)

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

## Your numbers

- Search cap: AT MOST 30 WebSearch calls. The cap exists so later phases can still search;
  past it, work by WebFetch against URLs already in hand.
- Primary set: 14 queries. Seeds below; rewrite any that a feed item makes sharper, keep the
  entity plus action plus month shape, and keep the count.
- Return minimum: at least 4 fresh candidates, else the `nothing_new` block (N at least 12).

## Primary set seeds

1. Coast Guard Arctic District December 2026
2. Coast Guard icebreaker Alaska contract December 2026
3. Saildrone Alaska uncrewed survey December 2026
4. NOAA Fisheries Alaska rule December 2026
5. NOAA Fisheries Alaska electronic monitoring December 2026
6. Alaska Fisheries Science Center machine learning December 2026
7. North Pacific Fishery Management Council December 2026 action
8. Port of Alaska Anchorage modernization December 2026
9. Alaska Marine Highway December 2026 announcement
10. Bering Strait Arctic shipping December 2026
11. AOOS ocean observing Alaska December 2026
12. Coast Guard Alaska rescue drone December 2026
13. Alaska seabed mining December 2026
14. Federal Register Alaska fisheries "artificial intelligence" OR "Super Intelligence" December 2026

## Result

Your final message is the JSON object and nothing else, `"beat": "maritime"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/maritime.json`.

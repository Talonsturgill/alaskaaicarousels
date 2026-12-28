# Phase 2 scout brief: Beat B, Science & climate [science]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

UAF, the Geophysical Institute, IARC, ACUASI, UAA and APU research; USGS and the Alaska Volcano Observatory; NOAA science; permafrost, sea ice, glaciers, earthquakes, tsunamis, wildfire science; NSF awards to Alaska institutions; Alaska Sea Grant; Indigenous science, language models for Alaska Native languages and data sovereignty (Sealaska, ANSEP).

This beat earns the second most views (science_climate lift 1.59 over 38 posts). You start first with the larger allowance and owe the larger minimum. The NSF awards API (config/sources.yaml) is a keyless WebFetch route worth using early.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat science`, verbatim)

```
https://www.nomenugget.net/rss.xml  The Nome Nugget  (newest item seen 2026-12-03, verified 2026-12-06)  Bering Strait, Arctic shipping and seabed mining
https://alaskaseagrant.org/feed/  Alaska Sea Grant  (newest item seen 2026-12-04, verified 2026-12-06)  UAF program; first party
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://alaskabeacon.com/feed/  Alaska Beacon  (newest item seen 2026-12-06, verified 2026-12-06)  Full text in content:encoded. Robots disallow GPTBot and ClaudeBot, so the homepage collector never reads it; WebFetch reads it
https://alaska-native-news.com/category/science/feed/  Alaska Native News science  (newest item seen 2026-12-02, verified 2026-12-06)
https://www.uaf.edu/news/  UAF news index (Geophysical Institute and IARC stories post here)  (newest item seen 2026-12-04, verified 2026-12-06)  an HTML index, not RSS; dated cards
```

## Your numbers

- Search cap: AT MOST 30 WebSearch calls. The cap exists so later phases can still search;
  past it, work by WebFetch against URLs already in hand.
- Primary set: 14 queries. Seeds below; rewrite any that a feed item makes sharper, keep the
  entity plus action plus month shape, and keep the count.
- Return minimum: at least 4 fresh candidates, else the `nothing_new` block (N at least 12).

## Primary set seeds

1. University of Alaska Fairbanks machine learning study December 2026
2. Geophysical Institute UAF December 2026 release
3. Alaska Volcano Observatory December 2026
4. USGS Alaska earthquake model December 2026
5. NSF award University of Alaska December 2026
6. Alaska permafrost AI study December 2026
7. Alaska sea ice forecast model December 2026
8. ACUASI drone UAF December 2026
9. UAA research artificial intelligence December 2026
10. Alaska Native language AI model December 2026
11. NOAA Arctic report Alaska December 2026
12. Alaska wildfire science model December 2026
13. Alaska glacier satellite study December 2026
14. NSF "Super Intelligence" OR "artificial intelligence" Alaska award December 2026

## Result

Your final message is the JSON object and nothing else, `"beat": "science"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/science.json`.

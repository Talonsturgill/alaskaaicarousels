# Phase 2 scout brief: Beat D, Policy & money [policy]

Run 2026-12-27 (carousel No.146). Read `out/2026-12-27/briefs/2-1-scout-common.md` FIRST and whole:
it carries the dates (lead on or after 2026-12-22, any story on or after 2026-12-13), the
audience, seasonal notes, the already covered files, the three step search protocol and the
return rules. Then read `.claude/agents/scout.md` for the JSON shape.

## Your beat

State and federal AI policy touching AK, legislature, RCA, congressional delegation, grants, procurement, defense contracts.

AGENCY WATCH LEADS: `ledger/agency_watch.json` (read only, generated 2026-12-28T00:13Z) has 0 `candidates` tonight, so there are no fresh agency-sweep leads to hand you. COVERED LEADS: read `out/2026-12-27/briefs/inputs/coverage_leads.txt` (printed by `python3 scripts/coverage.py leads`). A lead it does not list is already covered and is not news. The uncovered leads (myAlaska agentic AI RFI, Sourcewell AI readiness cooperative, state employee Copilot rollout, all first seen November 30th) are one input among many, never the slate, and each still owes the five day rule: it is a candidate only with a NEW dated action inside the window (an award, an amendment, a payment, a vote). Straight government policy scores 0.30 lift; it leads only with a concrete number or a date still ahead, so carry the number.

## Your feeds (printed by `python3 scripts/freshness_gate.py feeds --beat policy`, verbatim)

```
https://www.ktoo.org/feed/  KTOO and Alaska Public Media statewide  (newest item seen 2026-12-05, verified 2026-12-06)
https://alaskabeacon.com/feed/  Alaska Beacon  (newest item seen 2026-12-06, verified 2026-12-06)  Full text in content:encoded. Robots disallow GPTBot and ClaudeBot, so the homepage collector never reads it; WebFetch reads it
https://www.juneauempire.com/feed/  Juneau Empire  (newest item seen 2026-12-06, verified 2026-12-06)
https://www.akbizmag.com/feed/  Alaska Business  (newest item seen 2026-12-03, verified 2026-12-06)
```

## Your numbers

- Search cap: AT MOST 20 WebSearch calls. The cap exists so later phases can still search;
  past it, work by WebFetch against URLs already in hand.
- Primary set: 10 queries. Seeds below; rewrite any that a feed item makes sharper, keep the
  entity plus action plus month shape, and keep the count.
- Return minimum: at least 3 fresh candidates, else the `nothing_new` block (N at least 12).

## Primary set seeds

1. Alaska Legislature prefiled bill artificial intelligence December 2026
2. Governor Kreiss-Tomkins AI December 2026
3. Alaska Department of Administration AI December 2026
4. Alaska state procurement artificial intelligence December 2026
5. Murkowski OR Sullivan OR Begich AI December 2026
6. Federal Register Alaska "Super Intelligence" December 2026
7. Alaska federal grant award AI December 2026
8. Department of Defense contract Alaska December 2026
9. Anchorage Assembly technology December 2026
10. Alaska Department of Law generative AI December 2026

## Result

Your final message is the JSON object and nothing else, `"beat": "policy"`, list key `stories`.
The main session saves it verbatim to `out/2026-12-27/scouts/policy.json`.

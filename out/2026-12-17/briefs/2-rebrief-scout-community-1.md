# Phase 2 scout RE-BRIEF (second and last pass): Beat F, Community signal [community]

Run date 2026-12-17, carousel No.140. You are the `scout` agent (`.claude/agents/scout.md`). This is the one re-brief the routine allows a THIN scout (prompts/run/phase_2.md). Repo root /home/user/alaskaaicarousels; read files with Read, absolute paths.

Why: `python3 scripts/freshness_gate.py scouts` read your first pass as THIN: 2 fresh stories, the beat owes 3, and no `nothing_new` block. Also write the `beat` field as plain `community` this time.

Read first, in full:
- Your original brief, whose windows, beat, audience, ALREADY COVERED files and rules all still hold: /home/user/alaskaaicarousels/out/2026-12-17/briefs/2-sweep-scout-6.md
- Your first pass, with the URLs you already hold, the 15 queries you ran, your feeds and dead ends: /home/user/alaskaaicarousels/out/2026-12-17/scouts/community.json
- Keyless primary routes: `keyless_primary_routes` and the Federal Register API entry under `government_primary` in /home/user/alaskaaicarousels/config/sources.yaml

Search allowance: NONE. Your 15 WebSearch calls are spent (the cap protects Phase 3, 3.5 and 12). This pass is WebFetch only, against URLs in hand and the keyless routes.

The fallback steps your first pass skipped or left short, in order:
1. (b) entity leads from your feed items, by WebFetch: the KTOO December 17th workforce report (find it on labor.alaska.gov's research pages and date it there; a candidate only if it names data centers or AI); the AIDEA G26-18 resolution (DocumentCloud 403'd: try https://r.jina.ai/<url> or the AIDEA board packet page) to date the December 15th action at the primary source; the Fairbanks schools AI community conversation, dated at k12northstar.org board agendas or a BoardDocs page if the news page still 403s.
2. (c) keyless routes, no searches: Legistar (`https://webapi.legistar.com/v1/<client>/events` and `/matters`, try kpb, matsu, juneau and others) for assembly or board items dated December 3rd or later that name AI, data centers or surveillance tech with minuted testimony; FNSB CivicClerk for the December 17th Assembly minutes or action memo with public testimony on Ordinance 2026-42 (testimony at the hearing is new community signal; the introduction alone is already posted); the Federal Register API is not this beat.
3. (d) last week's ALREADY COVERED community entities, for a NEW dated action only.

Return: the full JSON of `.claude/agents/scout.md`, list key `stories`, carrying your first pass's stories unchanged (correct one only if a primary source proves it wrong, and say so) plus any new fresh candidate. `searches_used` and `queries` cover BOTH passes. If you still have fewer than 3 fresh candidates after the whole ladder, add `"nothing_new": {"searched": N, "queries": [...every query from both passes...], "statement": "searched N queries, found nothing new"}`. Never pad with stale or undated stories. Your final message is the JSON only; the showrunner saves it verbatim over out/2026-12-17/scouts/community.json.

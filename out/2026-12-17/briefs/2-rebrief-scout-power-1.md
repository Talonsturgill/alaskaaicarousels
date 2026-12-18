# Phase 2 scout RE-BRIEF (second and last pass): Beat C, Power & compute [power]

Run date 2026-12-17, carousel No.140. You are the `scout` agent (`.claude/agents/scout.md`). This is the one re-brief the routine allows a THIN scout (prompts/run/phase_2.md). Repo root /home/user/alaskaaicarousels; read files with Read, absolute paths.

Why: `python3 scripts/freshness_gate.py scouts` read your first pass as THIN: 2 fresh stories, the beat owes 3, and no `nothing_new` block.

Read first, in full:
- Your original brief, whose windows, beat, audience, ALREADY COVERED files and rules all still hold: /home/user/alaskaaicarousels/out/2026-12-17/briefs/2-sweep-scout-3.md
- Your first pass, with the URLs you already hold, the 17 queries you ran, your feeds and dead ends: /home/user/alaskaaicarousels/out/2026-12-17/scouts/power.json
- Keyless primary routes: `keyless_primary_routes` and the Federal Register API entry under `government_primary` in /home/user/alaskaaicarousels/config/sources.yaml

Search allowance: 3 WebSearch calls left of your 20 (the cap protects Phase 3, 3.5 and 12). Everything else by WebFetch. Never rerun a query you already ran.

The fallback steps your first pass skipped or left short, in order:
1. (a) `site:` queries on primary hosts, none run yet: spend your 3 searches here (for example site:rca.alaska.gov, site:akenergyauthority.org, site:alaska.gov data center or large load, December 2026).
2. (b) entity queries from your feed items, by WebFetch on pages already in hand: the RCA docket search for Chugach, ML&P, GVEA and Enstar filings dated December 3rd or later; the HB 307 text (akleg.gov/PDF/33/Bills/HB0307Z.PDF, via https://r.jina.ai/<url> if a PDF won't read) only if it carries a new dated action.
3. (c) keyless routes, no searches: the Federal Register API with other terms (conditions[term]=Railbelt, Cook Inlet, data center, FERC Alaska), the FERC eLibrary route in sources.yaml for DeepGreen and Bradley Lake filings dated December 3rd or later, FNSB CivicClerk for a December 17th action memo on Ordinance 2026-42 (an adopted or amended action would be new; an introduction already posted is not).
4. (d) last week's ALREADY COVERED power entities, for a NEW dated action only.

Return: the full JSON of `.claude/agents/scout.md`, list key `stories`, carrying your first pass's stories unchanged (correct one only if a primary source proves it wrong, and say so) plus any new fresh candidate. `searches_used` and `queries` cover BOTH passes. If you still have fewer than 3 fresh candidates after the whole ladder, add `"nothing_new": {"searched": N, "queries": [...every query from both passes...], "statement": "searched N queries, found nothing new"}`. Never pad with stale or undated stories. Your final message is the JSON only; the showrunner saves it verbatim over out/2026-12-17/scouts/power.json.

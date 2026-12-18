# Brief: fact-checker, run 2026-12-17 (Carousel No.140), PHASE 3 CLAIMS

You are the `fact-checker` (.claude/agents/fact-checker.md is your method and pinned output schema; follow it exactly).

Inputs (read by path; do not read anything under runs/):
- Merged findings for THIS edition only: /home/user/alaskaaicarousels/out/2026-12-17/merged_findings.json (six beats: maritime, science, power, policy, field, community; each beat is its scout's JSON verbatim).
- Fetch scope: /home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md (verify today's candidate claims fresh; group claims by URL and fetch each distinct URL once; no archive sweep).
- Pinned field names: run `python3 scripts/claims_check.py --schema` if you need the schema text (fields `claim`, `source_url`, `source_outlet`, `source_is_primary`, `date_of_source`).

Windows: any story's primary event on or after 2026-12-03; a lead's primary event on or after 2026-12-12 (THE FIVE DAY RULE). Date events at the primary source, never an article or aggregator date. A PDF source is readable with `python3 scripts/fetch_pdf_text.py <url> [--pages 1-6]` if you have a shell; otherwise say so for that URL.

Job: decompose every story into atomic claims, verify each verbatim against one fetch of its URL, kill what a fetched page does not support, flag soft spots with `needs_softening`. A story needs at least 3 verified claims to survive. At least 80 percent of claims must carry a usable source URL and at least one source must be primary. Include `source_fetch_summary` (webfetch_calls, distinct_urls_fetched, repeat_reasons).

Output: write the claims JSON to /home/user/alaskaaicarousels/out/2026-12-17/claims.json. Your final message is at most ten lines: the path, claims verified and killed per story, which stories survive (3 or more verified claims) with their primary event dates, and your fetch counts. Do not paste the JSON into your final message. You never spawn agents.

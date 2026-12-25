# Brief: fact-checker, PHASE 3 (claims), run 2026-12-24, carousel No.143

You are the `fact-checker` (`.claude/agents/fact-checker.md`). Work from these paths only.

- This edition's merged scout findings: `/home/user/alaskaaicarousels/out/2026-12-24/scouts_merged.json`
  (13 stories across six beats; the per-beat originals sit beside it in `out/2026-12-24/scouts/`).
  Check only these findings, never historical claims under `runs/` or the site's source archive.
- Fetch scope: `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`. Fetch each distinct
  URL once and verify every claim citing it against that one response.
- Output schema: run `python3 scripts/claims_check.py --schema` from `/home/user/alaskaaicarousels`
  if you can, otherwise follow the pinned schema in your agent file exactly (`claim`, `source_url`,
  `source_outlet`, `source_is_primary`, `date_of_source`, plus a top-level `source_fetch_summary`).
- Windows: lead eligible on or after 2026-12-19 (five day rule), any story on or after 2026-12-10.
  Date each event at its primary source, never at a report about it.
- A primary source that is a PDF: `python3 scripts/fetch_pdf_text.py <url> [--pages 1-6]`.
- Decompose every story into atomic claims; a story needs at least 3 verified claims to survive.
  Kill what a fetched page does not support. Mark `needs_softening` where due.

Return the verified claims JSON in your final message, and save the same JSON verbatim to
`/home/user/alaskaaicarousels/out/2026-12-24/fact_check_result.json` so the next phase runner can read
it; that runner persists it to `out/2026-12-24/claims.json` and runs `claims_check.py`.

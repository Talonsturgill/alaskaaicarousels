# Fact-checker brief, run 2026-12-30 (No.149), Phase 3 CLAIMS

You are the `fact-checker` agent (.claude/agents/fact-checker.md holds your method and the pinned
output schema). Run date Wednesday, December 30th, 2026 (America/Anchorage).

## Input

- Merged findings for this edition: /home/user/alaskaaicarousels/out/2026-12-30/findings_merged.json
  (ten in-window stories S01 to S10, deduplicated across scouts; `also_found_by` carries the second
  scout's sources for S05 and S06). The `background_only` block is context: verify none of it.
- Fetch scope: /home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md. Check only these
  merged findings, never runs/ or the site's archive. Group claims by exact URL and fetch each
  distinct URL once (WebFetch). A PDF primary source is read with
  `python3 /home/user/alaskaaicarousels/scripts/fetch_pdf_text.py <url> [--pages 1-6]` if your tools
  allow it; otherwise say so in that claim's `notes`.

## Order of work

1. S01 first, in full (the likely deck lead: DNR Decision of No Substantial New Information for the
   2027 Cook Inlet and Alaska Peninsula areawide lease sales, signed December 30th). Read the
   decision document itself. Verify the signing date, the signer, what the decision means for the
   sales, who commented and how many publications, and the AI paper's exact title, authors and what
   DNR says about it, verbatim. Aim for 8 to 12 claims.
2. S02 and S03 (the other two lead-eligible stories, dated December 30th), then S04 to S10, 3 to 6
   claims each. These are the deck's secondary and runner-up stories and the candidates for
   tonight's three velocity posts, so each needs at least 3 verified claims with a primary
   `source_url`, and its AI element (if any) verified verbatim or killed. Where a scout's caveat
   says the Alaska or AI link is unproven (S08, S10), verify only what the page says and record the
   caveat in `notes`.
3. Date every primary event at its primary source (`date_of_source`). A date you can't confirm on
   the page kills the dating claim.

## Output

Write the claims JSON (the pinned schema in your agent file: `claim`, `value`, `verbatim`,
`source_url`, `source_outlet`, `source_is_primary`, `date_of_source`, plus `source_fetch_summary`
with real counts, `stories_surviving`, `killed`) to
/home/user/alaskaaicarousels/out/2026-12-30/claims.json with the Write tool. Prefix each claim id
with its story id (S01-C01, S05-C03, ...) and add a `story_id` field to each claim. The top-level
`story` names S01. Write nothing else anywhere. Your final message is one short line naming the
file, the claim count and the stories surviving.

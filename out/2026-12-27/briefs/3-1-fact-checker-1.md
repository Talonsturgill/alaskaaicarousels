# Phase 3 brief: fact-checker (run 2026-12-27, Carousel No.146)

Repo: /home/user/alaskaaicarousels. Read these files, nothing else under runs/:

1. Your input, this edition's merged scout findings only:
   /home/user/alaskaaicarousels/out/2026-12-27/findings_merged.json
   (18 stories, S01 to S18, each tagged with its beat. Several are the same event found by two
   beats: Petersburg Ordinance 2026-24A is S08, S11, S16; FNSB Ordinance 2026-42 is S09, S12, S17;
   AOOS Ocean Technology Day is S02, S07. Verify each event once and tag the claims with every
   merged_id that uses it.)
2. Source fetch scope: /home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md
3. The pinned output schema: /home/user/alaskaaicarousels/out/2026-12-27/briefs/inputs/claims_schema.txt

Windows (THE FIVE DAY RULE): lead-eligible events on or after December 22nd, 2026; any story on
or after December 13th, 2026 (or carrying a new development on or after December 22nd). Date each
claim at its primary source, never an article or repost date. Stories with no primary_event are
background only unless you find a dated primary action inside the window.

Method: your agent definition (.claude/agents/fact-checker.md). Group claims by exact URL, fetch
each distinct URL once, verify every claim on it against that one response, verbatim quote of at
most 40 words per claim. A PDF is not a dead end: `python3 scripts/fetch_pdf_text.py <url>
[--pages 1-6] [--max-chars 40000]` (you have no Bash, so if a PDF returns binary, mark the claim
unverified with why "pdf_needs_text_extract" and name the URL, and the runner extracts it).
Claim text: no em or en dashes, no colons, straight quotes, dates as "December 22nd". Kill
anything unproven. A story survives with at least 3 verified claims.

Output: return the claims JSON as your FINAL MESSAGE (no prose around it), in the pinned schema,
with one top-level `claims` list across all stories (each claim carries `story_ids`, a list of
merged_ids, and `story`), a `stories` summary list (merged_id, verified_claim_count,
primary_event_date, lead_eligible true or false), `killed`, and `source_fetch_summary`
(`webfetch_calls`, `distinct_urls_fetched`, `repeat_reasons`). Set top-level `story` to the
strongest lead-eligible story. The main session saves it verbatim to
/home/user/alaskaaicarousels/out/2026-12-27/claims.json. Do not spawn agents.

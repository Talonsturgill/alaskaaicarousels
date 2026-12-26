# Fact-checker brief: run 2026-12-25 (Anchorage), Carousel No.144, Phase 3 CLAIMS

Repo: /home/user/alaskaaicarousels. You are the `fact-checker` (your agent file holds the method and
the pinned output schema). Read these, and only these:

1. `/home/user/alaskaaicarousels/out/2026-12-25/findings_merged.json`: this edition's merged scout
   findings, 12 stories (S1 to S12) with tiers, plus an `excluded` list you do not check.
2. `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`: SOURCE FETCH SCOPE. Check only
   this edition's findings, never the historical claims under `runs/` or the site's source archive.

Windows: run date 2026-12-25. A LEAD's primary event must be dated on or after 2026-12-20; any other
story on or after 2026-12-11. Date each event at its primary source, never an article or aggregator
date. Put the primary event date in each story's first claim's `notes` with "Lead-eligible" or
"Not lead-eligible".

Order of work (verify in this order, so the leads are never the ones cut short):
- Tier 1, S1 and S2, the only two lead-eligible stories: verify every number in the_numbers and the
  primary event. S1's journal page (asme.onlinelibrary.wiley.com) returned 403 to the scout; use
  `https://api.crossref.org/works/10.1002/jova.70011` and try the DOI landing page once. Say plainly
  in `notes` whether any AI or machine-learning element is in the Dec 20 paper itself or only in the
  group's earlier arXiv paper (that one is background). For S2 use the NSF Award API JSON (primary).
  Find whether either story has a second source; a primary-only story is fine.
- Tier 2, S3 to S9: verify the primary event date and every number the scout lists, plus the AI
  element in one claim each (S7: the ordinance's definition naming AI computing, the 5 to 2 final
  vote and the September 30th, 2027 end date; it is an UPDATE of No.123, so say what is new since
  November 24th).
- Tier 3, S10 to S12: one fetch each, verify the date and one number only.

PDFs: you have no Bash, so read a PDF by WebFetch and then Read the saved file it reports (the
policy scout found this works). Group claims by exact URL and fetch each distinct URL once.

Every story needs at least 3 verified claims to survive; list survivors in `stories_surviving` with
their merged_id in each title (for example "S1: Fairbanks permafrost seismic array"). Put the
merged_id at the start of every claim's `notes` ("Story S4. ..."). Ids run C01 upward across all
stories. Dates in `claim` text take the ordinal, month first, no year when it is 2026 ("December
20th"); `date_of_source` stays ISO. No em or en dashes, no colons in `claim`, straight quotes. Never
use the words "gap", "gaps", "matters", "pattern" or "patterns" in a claim; write "can't", never
"cannot". Include `source_fetch_summary` with real counts.

OUTPUT: write the claims JSON with your Write tool to
`/home/user/alaskaaicarousels/out/2026-12-25/claims.json` and reply with one short line naming the
file, the claim count and the surviving stories. Write nothing else anywhere.

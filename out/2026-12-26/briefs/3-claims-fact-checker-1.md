# Fact-checker brief: run 2026-12-26 (Anchorage), Carousel No.145, Phase 3 CLAIMS

Repo: /home/user/alaskaaicarousels. You are the `fact-checker` (your agent file holds the method and
the pinned output schema). Read these, and only these:

1. `/home/user/alaskaaicarousels/out/2026-12-26/findings_merged.json`: this edition's merged scout
   findings, 9 stories (S1 to S9) with tiers. Each story keeps every scout's version verbatim under
   `versions`; check the union of their numbers. The `excluded` list is background you do not check.
2. `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`: SOURCE FETCH SCOPE. Check only
   this edition's findings, never the historical claims under `runs/` or the site's source archive.

Windows: run date 2026-12-26. A LEAD's primary event must be dated on or after 2026-12-21; any other
story on or after 2026-12-12. Date each event at its primary source, never an article or aggregator
date. Put the primary event date in each story's first claim's `notes` with "Lead-eligible" or
"Not lead-eligible". The field is thin (holiday week): only S1 and S2 are lead-eligible, so they
come first and get full depth.

Order of work (verify in this order, so the leads are never the ones cut short):
- Tier 1, S1 and S2, the only lead-eligible stories. Verify the primary event date and every number
  the versions list, plus one claim each that states plainly what the AI, data or computing element
  is and is not.
  S1: the NSF Award API JSON is primary:
  `https://api.nsf.gov/services/v1/awards/2628482.json?printFields=id,title,date,startDate,expDate,awardeeName,fundsObligatedAmt,estimatedTotalAmt,piFirstName,piLastName,coPDPI,poName,fundProgramName,abstractText`
  (amount, initial amendment date December 21st, start January 15th, 2027, end December 31st, 2029,
  PI and co-PIs, three TITAN-3D sites, EISCAT-3D, open dataset). Say in `notes` that it carries no
  machine learning in the abstract if that is what the abstract shows.
  S2: the Federal Register raw text is primary:
  `https://www.federalregister.gov/documents/full_text/text/2026/12/22/2026-26076.txt`. Verify the
  publication date, the agency, the comment deadline, what the rule asks of operators on operational
  technology or cybersecurity, and every place it names Alaska (OCS, Beaufort or Chukchi, ANCSA
  consultation). Say plainly in `notes` how strong or thin the Alaska tie is.
- Tier 2, S3 to S6: verify the primary event date and every number the versions list, plus the AI
  element in one claim each. S3 is an UPDATE of No.123 (Petersburg): the final-reading vote count,
  the September 30th, 2027 end date, the definition that names AI computing, and the power agency's
  no-surplus statement, and say what is new since No.123. S4 is an UPDATE of No.125 (FNSB): the
  December 17th introduction, the January 7th committee and January 14th hearing dates. S5: the
  Senate roll call (vote 340, December 20th) result and the $15 million Arctic autonomous sensing
  line, at a primary page (senate.gov, congress.gov or a delegation release). S6: the December 18th
  reading on the tracker page; the page's December 7th launch is background only.
- Tier 3, S7 to S9: one fetch each, verify the date and one number only.

PDFs and CivicClerk packets: you have no Bash, so read a PDF by WebFetch and then Read the saved file
it reports. CivicClerk `GetMeetingFileStream(...,plainText=true)` URLs return text. Group claims by
exact URL and fetch each distinct URL once.

Every story needs at least 3 verified claims to survive; list survivors in `stories_surviving` with
their merged_id in each title (for example "S1: NSF award to UAF TITAN-3D"). Put the merged_id at the
start of every claim's `notes` ("Story S4. ..."). Ids run C01 upward across all stories. Dates in
`claim` text take the ordinal, month first, no year when it is 2026 ("December 21st"); a different
year stays ("January 15th, 2027"); `date_of_source` stays ISO. No em or en dashes, no colons in
`claim`, straight quotes. Never use the words "gap", "gaps", "matters", "pattern" or "patterns" in
a claim; write "can't", never "cannot". Include `source_fetch_summary` with real counts.

OUTPUT: write the claims JSON with your Write tool to
`/home/user/alaskaaicarousels/out/2026-12-26/claims.json` and reply with one short line naming the
file, the claim count and the surviving stories. Write nothing else anywhere.

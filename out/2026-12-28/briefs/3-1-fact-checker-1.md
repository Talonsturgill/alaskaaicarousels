# Fact-checker brief: run 2026-12-28 (Anchorage), Carousel No.147, Phase 3 CLAIMS

Repo: /home/user/alaskaaicarousels. You are the `fact-checker` (your agent file holds the method and
the pinned output schema). Read these, and only these:

1. `/home/user/alaskaaicarousels/out/2026-12-28/findings_merged.json`: this edition's merged
   findings, 11 stories (S1 to S11) with tiers. Each story's `primary` is the scout's best copy;
   `copies` are other beats' versions of the same story (use their URLs and numbers too). Do not
   check the `excluded` list.
2. `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`: SOURCE FETCH SCOPE. Check only
   this edition's findings, never the historical claims under `runs/` or the site's source archive.

Windows: run date 2026-12-28. A LEAD's primary event must be dated on or after 2026-12-23; any other
story on or after 2026-12-14 (or carry a new development on or after 2026-12-23). Date each event at
its primary source, never an article or aggregator date. Put the primary event date in each story's
first claim's `notes` with "Lead-eligible" or "Not lead-eligible".

Order of work (verify in this order, so the lead is never the one cut short):
- Tier 1, S1, the ONLY lead-eligible story tonight (no scout found one; the runner's fallback sweep
  found it in the docket queue). Primary: Amendment One to ITB 2027-0200-0183 / 02-106-27 Knowledge
  Testing, `https://aws.state.ak.us/OnlinePublicNotices/Notices/Attachment.aspx?id=165958` (a PDF; the
  runner read it with fetch_pdf_text.py, 13 pages). Verify the issue date (December 23rd), the bid
  opening (January 4th, 2027, 2:00 p.m.), Question 5 (State accepts AI-assisted monitoring photos at
  the start and randomly, subject to State IT review), Question 40 and 41 (photo every 25 to 30
  seconds, warning then automatic failure on the second violation, "more AI recorded versus a human
  person", a person can review a disqualification), the $15 all-inclusive fee cap (Question 39), the
  one hour results rule, the March 29th, 2027 go-live and the February 26th, 2027 integration date,
  and that it follows a cancelled ITB 02-100-27. Try once to find the ITB itself or its public notice
  page on aws.state.ak.us/OnlinePublicNotices for the issuing date and any budget figure, and say
  whether any news outlet has reported it (none is expected; a primary-only story is fine). Quote the
  AI sentences exactly in `notes`.
- Tier 2, S2 to S9: verify the primary event date, the AI element (one claim each; say plainly when
  a story has none, S2 Chugach rates especially) and every number the scout lists. S3 (NOAA drone-boat
  awards, December 21st) is maritime: check the award date and the $74.9 million ceiling at SAM.gov or
  NOAA. S7 and S8 are UPDATES of No.125 and No.123: say what is new since those decks. S8's final
  vote was December 14th; KTOO's December 28th story only reports it.
- Tier 3, S10 and S11: one fetch each, verify the date and one number only.

PDFs: if WebFetch hands one back as binary, Read the saved file it reports. Group claims by exact
URL and fetch each distinct URL once.

Every story needs at least 3 verified claims to survive; list survivors in `stories_surviving` with
their merged_id in each title (for example "S1: DMV AI-monitored knowledge test"). Put the merged_id
at the start of every claim's `notes` ("Story S4. ..."). Ids run C01 upward across all stories.
Dates in `claim` text take the ordinal, month first, no year when it is 2026 ("December 23rd");
`date_of_source` stays ISO. No em or en dashes, no colons in `claim`, straight quotes. Never use the
words "gap", "gaps", "matters", "pattern" or "patterns" in a claim; write "can't", never "cannot".
Include `source_fetch_summary` with real counts. Pinned field names: `claim`, `source_url`,
`source_outlet`, `source_is_primary`, `date_of_source` (`python3 scripts/claims_check.py --schema`
prints the schema if you need it; you have no Bash, so follow your agent file's schema).

OUTPUT: write the claims JSON with your Write tool to
`/home/user/alaskaaicarousels/out/2026-12-28/claims.json` and reply with one short line naming the
file, the claim count and the surviving stories. Write nothing else anywhere.

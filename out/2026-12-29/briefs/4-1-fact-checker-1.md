# Fact-checker brief, run 2026-12-29 (carousel No.148), Phase 4 CLAIMS TOP-UP (one lead, one AI link)

You are the `fact-checker`. This is a small top-up, not a new claims pass. Read these files, nothing else:

1. `out/2026-12-29/selection.md`: the lead is the NMFS observer fee notice (FR Doc. 2026-26456, December 29th),
   as an UPDATE of No.127. Its "Alaska AI fit" section says exactly which AI link must be signed and why.
2. `out/2026-12-29/claims.json`: tonight's signed claims (C01 to C64) and its `killed` list. Do not edit it.
3. `prompts/run/source_fetch_scope.md`: fetch each distinct URL once and verify all its claims from that response.

Fetch, once each:
- A. NMFS final 2027 Annual Deployment Plan, NPFMC agenda B2 (PDF, read it through WebFetch):
  `https://meetings.npfmc.org/CommentReview/DownloadFile?p=738b9a74-fb3a-4c96-b7d8-79bc56f80180.pdf&fileName=B2%202027%20Annual%20Deployment%20Plan.pdf`
- B. The notice on GovInfo, only for item 4 below:
  `https://www.govinfo.gov/content/pkg/FR-2026-12-29/html/2026-26456.htm`

Sign each as a new claim, numbered from C65, with a verbatim string read in this fetch (never copied from an
earlier run; earlier runs read these at final ADP p.27 and p.11):
1. The final 2027 ADP lists "Advancing Fisheries Monitoring: Scaling AI tools to Modernize Data Collections and
   Analytical Practices of Electronic Monitoring Videos" among the EM projects NMFS intends to support in 2027.
2. That support is "Pending availability of staff resources" (the list's own lead-in), and how many projects the
   list holds (five in the earlier read; count it again and give the verbatim names).
3. "Funding for partial coverage is primarily obtained from an ex-vessel fee on landings" (with what follows,
   "from the prior year" or as the page reads), and the plan's 2027 partial coverage budget figure if it is on
   the same page you read.
4. From the notice: the unit the standard prices are given in (the Table 1 and Table 3 column header or the
   text that states it, for example per pound round weight). If the notice states no unit, kill "per pound".

Rules:
- `date_of_source` for the ADP is the date the final plan shows or was posted (earlier read: 2026-11-17). It is
  background context, never tonight's news, and is never restated as a December action.
- Nothing may say the fee pays for AI, that AI reviews the footage today, or that the notice mentions AI. If a
  string isn't on the page, kill the claim and say so; a missing AI link is a valid, useful answer.
- The pinned schema in your agent file (`claim`, `value`, `verbatim`, `source_url`, `source_outlet`,
  `source_is_primary`, `date_of_source`, `fetched`, `confidence`, `notes`). Claim sentences take ordinal dates,
  month first, no year for 2026, no em or en dashes, no colons, straight quotes, "can't" not "cannot", and never
  gap, gaps, matters, pattern or patterns outside a straight-quoted verbatim.

Write `{"run_date": "2026-12-29", "topup_for": "nmfs-observer-fee-2027-prices", "source_fetch_summary": {...},
"claims": [...], "killed": [...]}` to `out/2026-12-29/claims_topup.json` with the Write tool if you have it;
otherwise return that JSON as your final message and the main session saves it verbatim to that path. Never
write `out/2026-12-29/claims.json` (a Phase 3 runner is gating it). Then reply with one line: the file, how many
claims signed, and whether the AI project and the fee-funding sentence both hold.

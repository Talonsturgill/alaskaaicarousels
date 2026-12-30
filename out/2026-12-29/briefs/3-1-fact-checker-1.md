# Fact-checker brief, run 2026-12-29 (carousel No.148), Phase 3 CLAIMS

You are the `fact-checker`. Read these files, nothing else from the run:

1. `out/2026-12-29/findings_merged.json`: this edition's merged scout findings, 6 in-window stories.
   Story 1 (NMFS North Pacific Observer Program 2027 standard ex-vessel prices, FR Doc. 2026-26456,
   published December 29th) is the ONLY lead-eligible story (lead window: on or after 2026-12-24).
   The other five are supporting stories (window: on or after 2026-12-15). Check them in that order,
   and spend most of your care on story 1.
2. `out/2026-12-29/sweep_ladder.json`: the showrunner's ladder sweep. It re-verified 2026-26456 on GovInfo,
   which you may fetch as your copy of the primary text:
   `https://www.govinfo.gov/content/pkg/FR-2026-12-29/html/2026-26456.htm` (federalregister.gov document
   pages redirect to an access wall; the full_text/text route can 429).
3. `prompts/run/source_fetch_scope.md`: the SOURCE FETCH SCOPE. Fetch each distinct current-edition URL
   once and verify all of its claims from that response. Report actual counts in `source_fetch_summary`.

Rules for this edition:
- Your output schema is the pinned one in your agent file; `python3 scripts/claims_check.py --schema` prints it.
  Use `claim`, `value`, `verbatim`, `source_url`, `source_outlet`, `source_is_primary`, `date_of_source`.
- A PDF primary source is not a dead end. You have no Bash, so read PDFs through WebFetch. The two OMB budget
  PDFs (omb.alaska.gov) fail `scripts/fetch_pdf_text.py` on the host's TLS chain this run; if WebFetch can't
  read them either, kill only the claims they alone would prove and say so in `notes`.
- Story 1 has no AI in the notice text itself. Verify what the notice says about electronic monitoring (EM)
  exactly and do not let any claim imply AI review of EM video unless a fetched primary page says so.
  If you find a primary NOAA page that states how EM video is reviewed, you may add it as a claim with its quote.
- Never stretch a date. `date_of_source` is the date of the action at the primary source. A repost date
  (KTOO's December 28th republication of KFSK) never counts. Flag any figure that is a scout's sum or
  derivation (for example the FY2028 OIT total) with `needs_softening` or kill it if the page does not show it.
- Dates in `claim` text take the ordinal, month first ("December 29th"), and drop the year when it is 2026.
  No em or en dashes, no colons in claim sentences, straight quotes, "can't" not "cannot", and never the
  words gap, gaps, matters, pattern or patterns outside a straight-quoted verbatim.
- Stories need at least 3 verified claims to survive; list them in `stories_surviving`.

Write your JSON to `out/2026-12-29/claims.json` with the Write tool if you have it; otherwise return the JSON
as your final message and the main session saves it verbatim to that path. Then reply with one short line
naming the file and how many claims and stories survived.

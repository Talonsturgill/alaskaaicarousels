# Fact-checker brief: run 2026-12-31 (Anchorage), Carousel No.149, Phase 3 CLAIMS

Repo: /home/user/alaskaaicarousels. You are the `fact-checker` (your agent file holds the method and
the pinned output schema). Read these, and only these:

1. `/home/user/alaskaaicarousels/out/2026-12-31/findings_merged.json`: this edition's merged scout
   findings, 12 stories (S1 to S12) with tiers, each with a `showrunner_note` and, where the
   showrunner already extracted a primary PDF, `local_source_texts` (Read them; they are verbatim
   pypdf text of the primary documents and count as the fetched primary source).
2. `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`: SOURCE FETCH SCOPE. Check only
   this edition's findings, never the historical claims under `runs/` or the site's source archive.

Windows: run date 2026-12-31. A LEAD's primary event must be dated on or after 2026-12-26; any other
story on or after 2026-12-17 unless it carries a new development dated on or after 2026-12-26. Date
each event at its primary source, never an article or aggregator date. Put the primary event date in
each story's first claim's `notes` with "Lead-eligible" or "Not lead-eligible".

Order of work (verify in this order, so the leads are never the ones cut short):
- Tier 1, the lead-eligible stories. Verify every number in the_numbers, the primary event and its
  date, and the AI element in one claim each.
  - S1 Kuskokwim River town digital twin (HICSS paper, ScholarSpace record dated December 27th).
    The full-text PDF is behind a Cloudflare check: the showrunner's fetch_pdf_text.py got an HTML
    interstitial from the bitstream URL and from the DSpace API route. Try WebFetch once on
    `https://scholarspace.manoa.hawaii.edu/bitstreams/900182e3-10e1-4934-8957-1bf61058d492/download`
    and Read any saved file it reports; if it fails, verify from the OAI-PMH record the scout cites
    and say in `notes` that the town name and results are unverified. Never name the town from
    inference.
  - S2 wildfire-spread models (Zenodo release December 30th): verify the 64 models figure, the
    Canada and Alaska scope, the license and the date on the Zenodo record.
  - S3 Sitka ORD 26-32 (December 29th first reading). The agenda text is saved at
    `out/2026-12-31/sources/sitka_agenda_2026-12-29.txt` (primary, proves the item and its title,
    not the vote). The vote result (unanimous, one year plus optional six months, sponsors) rests on
    KCAW: fetch the KCAW article the scout cites and verify each. The ordinance text itself was not
    reachable (Sitka Legistar webapi and site both 403 tonight); say so in `notes`.
  - S4 FNSB Ordinance 2026-42 UPDATE of No.125. Ordinance text and staff report are saved at
    `out/2026-12-31/sources/fnsb_ord_2026-42_att11825.txt` and `..._att11831.txt`, the meeting
    record at `out/2026-12-31/sources/fnsb_meeting_5364.json` (primary, source_url
    `https://fnsb.api.civicclerk.com/v1/Meetings/5364`). Verify the December 17th introduction, the
    January 14th hearing, the January 7th Committee of the Whole packet posting (new development
    December 31st, `https://fnsb.api.civicclerk.com/v1/Events/6201`), the 23 of 24 comments figure,
    and the ordinance's definition of a data center and its end date. Say what is new since
    November 26th.
- Tier 2, S5 to S9: verify the primary event date and every number the scout lists, plus the AI
  element in one claim each. S9's Arctic or Alaska scope must be verified at a primary source or
  the claim dies.
- Tier 3, S10 to S12, background only: one fetch each, verify the date and one number only.

PDFs: you have no Bash, so read a PDF by WebFetch and then Read the saved file it reports. Group
claims by exact URL and fetch each distinct URL once. A local source text needs no fetch; cite its
original public URL as `source_url` (Sitka agenda
`https://www.kcaw.org/wp-content/uploads/2026/12/Agenda-29.pdf`; FNSB ordinance and staff report
`https://fnsb.api.civicclerk.com/v1/Meetings/5364`, attachments 11825 and 11831) and say in `notes`
that the text was read from the showrunner's pypdf extraction.

Every story needs at least 3 verified claims to survive; list survivors in `stories_surviving` with
their merged_id in each title (for example "S1: Kuskokwim River town digital twin"). Put the
merged_id at the start of every claim's `notes` ("Story S4. ..."). Ids run C01 upward across all
stories. Dates in `claim` text take the ordinal, month first, no year when it is 2026 ("December
29th"); `date_of_source` stays ISO. No em or en dashes, no colons in `claim`, straight quotes. Never
use the words "gap", "gaps", "matters", "pattern" or "patterns" in a claim; write "can't", never
"cannot". Include `source_fetch_summary` with real counts.

OUTPUT: write the claims JSON with your Write tool to
`/home/user/alaskaaicarousels/out/2026-12-31/claims.json` and reply with one short line naming the
file, the claim count and the surviving stories. Write nothing else anywhere.

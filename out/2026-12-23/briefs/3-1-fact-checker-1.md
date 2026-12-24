# Fact-checker brief: run 2026-12-23 (carousel No.141), Phase 3 claims

Repo: /home/user/alaskaaicarousels. Read these files, nothing else is needed:

1. Merged findings for this edition: /home/user/alaskaaicarousels/out/2026-12-23/findings_merged.json
   (16 story groups; a story found by several scouts carries every scout's version under `versions`).
2. Source fetch scope: /home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md
3. Primary PDF text already extracted this run (Read these instead of re-fetching the PDF; cite the
   original PDF URL listed in `pdf_extracts` of the findings file as `source_url`):
   - /home/user/alaskaaicarousels/out/2026-12-23/pdf/law_rfi_226319.txt (Department of Law RFI, notice 226319)
   - /home/user/alaskaaicarousels/out/2026-12-23/pdf/petersburg_ord_2026-24A_excerpt.txt (Petersburg December 14th packet: agenda, minutes, ordinance text; full file petersburg_ord_2026-24A.txt beside it)
   - /home/user/alaskaaicarousels/out/2026-12-23/pdf/petersburg_ord_list.txt
   - /home/user/alaskaaicarousels/out/2026-12-23/pdf/fnsb_ord_2026-42_excerpt.txt (FNSB December 17th packet, Ordinance 2026-42; full file fnsb_packet_13545.txt beside it)

Windows: the lead's primary event must be on or after 2026-12-18; any other story on or after
2026-12-09, or carrying a new development on or after 2026-12-18. Date each claim at the primary
source, never an aggregator's date. Note conflicts you find (for example the Petersburg vote count:
scouts say 5 to 2, the packet minutes show an earlier 4 to 3 reading; settle which vote was the
December 14th adoption from a fetched record, or kill the count).

Method and output schema: your agent definition (.claude/agents/fact-checker.md). Verify every
story group, decomposing into atomic claims; group by URL and fetch each distinct URL once. The
background-labeled science item (Arctic Report Card) may be verified as background only.

OUTPUT: write the pinned claims.json with the Write tool to
/home/user/alaskaaicarousels/out/2026-12-23/claims.json
(include `source_fetch_summary` with real counts, `stories_surviving`, `killed`). Field names are
exact: `claim`, `source_url`, `source_outlet`, `source_is_primary`, `date_of_source`. House style in
claim text: no em or en dashes, straight quotes, no colons. Then reply with one short line naming
the file, the number of verified claims and the surviving stories count. Write nothing else anywhere.

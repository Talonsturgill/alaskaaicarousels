# Fact-checker brief: velocity edition 2026-12-25-velocity-2 (run 2026-12-25, Phase 4.6 velocity Phase 2)

Repo for scripts and rules: /home/user/velocity-worktree (the velocity lane's worktree). You are the
`fact-checker` (your agent file holds the method and the pinned output schema). This is ONE velocity
edition, one story. Check only this story's sources; never the historical claims under runs/.

Rules for claim text: dates take the ordinal, month first, no year when it is 2026 ("December 23rd");
`date_of_source` stays ISO. No em or en dashes, no colons in `claim`, straight quotes. Never the
words "gap", "gaps", "matters", "pattern", "patterns"; write "can't", never "cannot". Every number,
name and date that a caption, frame or spoken line could use is its own atomic claim with verbatim
source text. A claim the source does not carry word for word is dropped, never softened. The story
needs at least 3 verified claims including the primary event and its date (on or after 2026-12-20,
dated at the primary source). Put the primary event date and "Lead-eligible" or "Not lead-eligible"
in the first claim's `notes`. Include `source_fetch_summary` with real counts and list the story in
`stories_surviving` if it survives.

PDFs: you have no Bash, so read a PDF by WebFetch and then Read the saved file it reports (this
worked for the scouts tonight). r.jina.ai also reads Alaska Online Public Notices attachments.
Group claims by exact URL and fetch each distinct URL once.

Read these, and only these:
1. /home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/pick.md (the story, the cautions).
2. /home/user/velocity-worktree/out/velocity/scouts/v2_science.json, its FIRST story only (Nome thaw ponds); the Kenai sonar entry is
   background and not yours.

Story: "A machine learning-based approach to detect and assess thaw pond change in permafrost
landscapes", Journal of Water and Climate Change, DOI 10.2166/wcc.2026.439, published online
December 23rd. The publisher page (iwaponline.com) refused the scout with 403: try
https://doi.org/10.2166/wcc.2026.439 once, then use https://api.crossref.org/works/10.2166/wcc.2026.439
(publisher deposit: online date, authors, funder and award W913E522C0001, license, abstract) and
https://api.openalex.org/works/doi:10.2166/wcc.2026.439 (abstract as an inverted index: rebuild the
words in order to quote it verbatim, and affiliations). Verify: the online publication date; deep
learning object detection in ArcGIS Pro (version as written); trained on a small amount of data;
the study area near Nome, Alaska, on discontinuous permafrost; 2012 to 2023; 30 to 50 cm resolution;
precision 0.88 and F1 0.70; the funder and award; the authors; thaw ponds as "indicators of Arctic
permafrost melt"; and any infrastructure or risk line the abstract carries. Do NOT add pond counts,
area change or a year-by-year trend unless you read them in the full text; say in `notes` whether
the full text was read.

OUTPUT: write the claims JSON with your Write tool to
/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-2/claims.json and reply with one short line naming the file, the claim
count and whether the story survives. Write nothing else anywhere.

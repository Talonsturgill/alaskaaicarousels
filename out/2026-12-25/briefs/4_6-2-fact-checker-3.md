# Fact-checker brief: velocity edition 2026-12-25-velocity-3 (run 2026-12-25, Phase 4.6 velocity Phase 2)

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
1. /home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/pick.md (the story, the angle, the SOMBER cautions).
2. /home/user/velocity-worktree/out/velocity/scouts/v3_national.json, its FIRST story only (the White House memo); the chip vote entry is
   not yours.

Story: the White House Super Intelligence Force memo of December 22nd, "Coordinating the Enforcement
of Federal Law to Protect America and the American People", PDF at
https://www.whitehouse.gov/wp-content/uploads/2026/12/SI_Force_Protecting_America.pdf (WebFetch it,
then Read the saved PDF). Verify: the date (in the PDF, or the govexec and AP stories of December
22nd: https://www.govexec.com/technology/2026/12/white-house-tells-agencies-enforce-existing-laws-ai/417964/
and https://www.alaskasnewssource.com/2026/12/22/facing-ai-fears-trump-task-force-says-new-memo-it-will-enforce-laws-protect-americans/);
who it is addressed to; the page count (18); the 4 risk categories as named; "Vigorously enforce
existing federal law"; footnote 7's citation of United States v. Herrera, No. 3:24-cr-00091-SLG-KFR
(D. Alaska June 24, 2026) and its description of the plea, word for word; "the Department will
coordinate with its state, local, and tribal partners"; and "does not create any right or benefit".
This story is about child sexual abuse material. Keep claims to what the memo says; record no detail
of the images or the victims, and no claim that describes the abuse beyond the memo's own citation
wording. State in `notes` that the Herrera case was told December 16th (carousel No.139) and that
this memo is the new dated action.

OUTPUT: write the claims JSON with your Write tool to
/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/claims.json and reply with one short line naming the file, the claim
count and whether the story survives. Write nothing else anywhere.

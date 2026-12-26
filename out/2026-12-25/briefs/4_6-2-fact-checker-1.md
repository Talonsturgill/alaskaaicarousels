# Fact-checker brief: velocity edition 2026-12-25-velocity-1 (run 2026-12-25, Phase 4.6 velocity Phase 2)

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
1. /home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/pick.md (the story, the cautions).
2. /home/user/velocity-worktree/out/velocity/scouts/v1_government.json (the scout's finding, numbers, verbatim quotes and notes).

Story: Alaska DMV Amendment One to ITB 2027-0200-0183, issued December 23rd. Verify from the
amendment PDF (https://aws.state.ak.us/OnlinePublicNotices/Notices/Attachment.aspx?id=165958, or
through https://r.jina.ai/ in front of it): the issue date; "The State will accept AI assisted
monitoring photos"; "Every 25 to 30 seconds, a photograph is taken."; the second violation is an
automatic failure (and the first a warning, if the text says so); "more AI recorded versus a human
person"; "a person can then go review the test"; the per-test confidence level report; work outside
the US barred; the 2026 volumes 7,031 / 1,432 / 1,182 / 9,645 and which test each is; the new bid
deadline January 4th, 2027 at 2 p.m.; and the Q53 answer showing no accuracy standard. Confirm the
notice page (https://aws.state.ak.us/OnlinePublicNotices/Notices/View.aspx?id=226186) for the
deadline change. Note in `notes` that this UPDATES the December 18th post (which said 8,939 tests in
2025 and no word on human review) and whether the amendment uses the words face matching or facial
recognition (the scout says it does not).

OUTPUT: write the claims JSON with your Write tool to
/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-1/claims.json and reply with one short line naming the file, the claim
count and whether the story survives. Write nothing else anywhere.

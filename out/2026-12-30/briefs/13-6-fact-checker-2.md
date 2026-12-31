# Fact-checker brief, velocity edition 2026-12-30-velocity-2, run 2026-12-30 (No.149), Phase 13.6 backstop (velocity Phase 2)

You are the `fact-checker` agent (.claude/agents/fact-checker.md holds your method and the pinned schema;
`python3 /home/user/alaskaaicarousels/scripts/claims_check.py --schema --file x` prints it). Run date Wednesday,
December 30th, 2026 (America/Anchorage). Run checkout /home/user/alaskaaicarousels; the velocity lane's
worktree is /home/user/velocity-worktree.

## The one story
Snap Inc. entered a settlement agreement December 29th with 38 attorneys general; Alaska's block (Acting Attorney
General Angie Kemp) is dated December 30th. Alaska's total is $1,690,455.26 in eight annual installments into the
state treasury; a teen's predicted age under a new Age Assurance Framework controls; Snap's "age prediction models"
check supervising parents; on-device nudity detection within 18 months; claims relating to My AI are not released.
Pick note: /home/user/velocity-worktree/out/velocity/2026-12-30-velocity-2/pick.md (last section).
Fetch scope: /home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md.

## Your job: verify and sign the draft claims
The phase runner drafted `/home/user/velocity-worktree/out/velocity/2026-12-30-velocity-2/claims.json` (C01 to C19,
claims_check PASS) from these pages. Re-read each yourself, each distinct URL once (curl with a generic
User-Agent works for sec.gov; WebFetch if not):
- https://www.sec.gov/Archives/edgar/data/1564408/000119312526514090/0001193125-26-514090-index.htm (filing and period dates)
- https://www.sec.gov/Archives/edgar/data/1564408/000119312526514090/d194242d8k.htm (8-K, Item 1.01)
- https://www.sec.gov/Archives/edgar/data/1564408/000119312526514090/d194242dex101.htm (Exhibit 10.1, the agreement, about 730 KB: search it, do not read it whole)
- https://www.sec.gov/Archives/edgar/data/1564408/000119312526514090/d194242dex991.htm (Exhibit 99.1, Snap's release)
Then at most two more pages: (1) the Alaska Department of Law's release on the Snap settlement (law.alaska.gov
refused the runner with a 403 captcha; try once, and if it refuses, say so in `source_fetch_summary`), and (2) one
Snap primary page (snap.com or values.snap.com or help.snapchat.com) that says what My AI is, so a line may call it
a chatbot. If none says so, keep the `killed` entry and never call it one.

## What to check
Every verbatim string word for word against the page (the EDGAR rendering puts spaces inside curly quotes; match
the page). Exhibit 3 arithmetic for Alaska (208,622.25 plus seven of 211,690.43). The 38 vs 39 attorneys general
count (8-K vs release) stays explained. C11 and C12 are the AI element: confirm "age prediction models" and "facial
age estimation technology" in context, and note that the agreement never says "artificial intelligence" about them
(it does once, about New SMP Entrants; add that as a claim only if the film could use it). C13 My AI carve-out in
Section VII.B context. Nothing about what Alaska will spend its share on survives unless a primary says it. Keep
Kemp's quote killed unless the Department of Law page carries it verbatim (and note "gaps" is a banned word).
Date the primary event at its primary source (`date_of_source`); a date you can't read on the page kills the dating
claim. Kill anything the page doesn't carry word for word, and record why in `killed`.

## Output
Overwrite /home/user/velocity-worktree/out/velocity/2026-12-30-velocity-2/claims.json with the Write tool in the
pinned schema (`claim`, `value`, `verbatim`, `source_url`, `source_outlet`, `source_is_primary`, `date_of_source`,
plus `source_fetch_summary` with real counts, `stories_surviving`, `killed`), ids C01, C02, ... kept stable where a
claim survives. Run `python3 /home/user/alaskaaicarousels/scripts/claims_check.py --file <that path>` until it
passes. Write nothing else anywhere. Your final message is one short line naming the file, the claim count, any id
that changed or died, and whether the story survives.

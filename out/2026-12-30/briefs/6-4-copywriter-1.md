# Brief: copywriter, run 2026-12-30 (No.149), Alaska.Ai deck

Return ONLY the JSON your agent file defines as your final message, plus two optional keys,
`search_title` and `search_description` (proposals, see below). The main session saves it verbatim to
out/2026-12-30/copywriter.json.

Read:
- THE WINNING CAPTION: out/2026-12-30/caption.txt (caption room winner A, director-1, with the critic's one fix
  applied; caption_check PASS, 895 chars, hook 119). `post_copy` is this file BYTE FOR BYTE, hashtag line
  included. Do not touch it; flag a factual worry in notes only.
- Its Instagram caption (49 words, already written, not yours to change): out/2026-12-30/instagram_caption.txt.
- The deck summary line (must stay verbatim, already in the caption): "The slides hold the decision, all 15
  publications in DNR's order and the appeal clock."
- out/2026-12-30/storyboard.md (final slide copy, the claim map, "Pending claims" section).
- out/2026-12-30/claims.json, story S01 only (S01-C01 to S01-C17, plus S01-C18 if present, see below).
- out/2026-12-30/selection.md (LIMIT 1 and LIMIT 2 bind every word you write).
- config/brand.yaml, knowledge/CAROUSEL_CRAFT.md (post copy section), top instincts in ledger/instincts.json.
- For shape only: runs/2026-12-29/copy.json (`first_comment`, `document_title`, `aftercare`).

SLIDE 04 AND S01-C18 (decide this yourself from the file, at the moment you read it):
- Slide 04's line that the words "AI" and "deep learning" appear nowhere in DNR's decision rests on S01-C18,
  which was being signed in the deck Reel room. When this brief was written (2026-12-31 07:10 UTC) S01-C18 was
  NOT in out/2026-12-30/claims.json.
- Open claims.json. If it now holds an entry with "id": "S01-C18", `fetched` true, `source_is_primary` true and the
  decision PDF (Attachment.aspx?id=166054) as `source_url`, slide 04 may keep the line, worded no stronger than
  that claim's text, and cite S01-C18.
- Otherwise CUT that sentence from 04 (a `slide_copy_corrections` entry with `now` the body ending on the
  authors line, why "S01-C18 unsigned") and nothing else moves. Say in notes which way you went.
- Either way the caption never uses it, and no string says DNR judged, weighed, rejected or ignored the paper or
  "AI".

Locks (every string you write, first comment and corrections included):
- LIMIT 1: the AI label is the paper's own (S01-C10, S01-C11, "listed with"), never DNR's.
- LIMIT 2: "will strengthen future decisions" covers ALL the ADF&G material, never the paper alone.
- "stay on the existing findings", never "go ahead". Never "2028", "expires", or the computed January 19th, and
  no notice number on a slide (notes-only figures, storyboard).
- The mooring on 04 stays labelled ILLUSTRATIVE HYDROPHONE MOORING, NO SPECIFIC STATION.
- Never "SMALTv2" anywhere (that is a velocity post's lock, but keep it out of here too).
- House rules: no em or en dashes, straight quotes, no emojis, no prose colons (style_lint runs on
  `first_comment`; the header is "Sources, primary first"), "can't" never "cannot", banned words gap, gaps,
  matters, pattern, patterns. Dates in sentences take the ordinal, month first, year dropped when it is 2026
  ("December 30th"); a dated citation in the source block may carry the year, still ordinal ("December 30th,
  2026"), never "December 30, 2026" (caption_check --copy fails bare dates in first_comment and slide strings).

First comment: primary first, each line outlet, headline fragment, full raw URL as plain text, URLs taken from
claims.json `source_url` exactly (the DNR decision PDF, the Crossref record for Marine Mammal Science
10.1111/mms.70213, and any other S01 primary you cite; prefer the doi.org link for the paper if a claim carries
it, otherwise the URL as given). Then one light alaskaaihq.com line (not salesy, different from No.148's), then one
line inviting context. No music credit block from you: the deck Reel's credit is added at ship by the Reel lane.

Document title: at most 60 chars, specific, Title Case, no colon.
search_title (proposal): 35 to 58 chars, Title Case, place and named thing first, no colon, semicolon or dash,
no wordplay, not in config/search_titles.json or any runs/*/copy.json (for example the lines "Cook Inlet 2027
Lease Sale ..." are fine only if unused; check). search_description (proposal, optional): 100 to 155 chars, one
or two plain sentences, who did what.
Aftercare: a LIST of 4 strings.

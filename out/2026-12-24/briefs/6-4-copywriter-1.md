# Brief: copywriter, PHASE 6 step 4, edition 2026-12-24 (carousel No.143)

You are the `copywriter` (`.claude/agents/copywriter.md` is your contract and your return JSON). You
have Read only: read every file below yourself, nothing is pasted here, and return ONLY your JSON. A
phase runner saves it to `out/2026-12-24/copy.json` and runs the gates after you.

Lead: FERC's scoping notice for the Cook Inlet LNG import project, docket PF26-11-000 ("Not Built Yet":
steel is what exists, white is what is only on paper). Why it leads: `out/2026-12-24/selection.md`.

## The winning caption (byte for byte, it is the room's)
- `out/2026-12-24/caption.txt` is the final linted caption (candidate A, the critic's one fix applied:
  "Every line on the second list is still a plan."). `caption_check.py --ledger --deck-summary` PASS,
  844 chars, hook 99. `post_copy` is that file's text verbatim, hashtag line included (strip only the
  final trailing newline).
- Its moves and deck-summary line: `out/2026-12-24/captions/winner.json` (opening_move LEDGER TALLY,
  structure PUNCH THEN PROOF, closing_move FORK, `deck_summary`). Return `caption_meta` {opening_move,
  structure, closing_move} and `deck_summary_line` (verbatim) with your JSON.
- If you think the caption has a factual error, say so in `notes`. Never edit it.

## Read
- `out/2026-12-24/storyboard.md` (deck header, every slide's COPY block, claims index).
- `out/2026-12-24/claims.json`, claims C24 to C30 ONLY (every other claim is another story). Use each
  claim's `source_url` for the source block, primary first (the Federal Register / FERC notice).
- `config/brand.yaml` (voice, banned_phrases, banned_words), `knowledge/CAROUSEL_CRAFT.md` (post copy
  section), the top instincts in `ledger/instincts.json`.
- `config/search_titles.json` (never repeat an earlier search_title).

## Return, beyond your contract's fields
- `instagram_caption`: at most 55 words before the hashtags, number first in the first six words, the one
  fact a reader would repeat, the deck's three hashtags at the end. House voice (voice mode is false).
- `search_title`: place and named thing first, 35 to 58 characters, Title Case, no colon, semicolon or
  dash, no wordplay, e.g. along the lines of "Cook Inlet LNG Import Terminal FERC Scoping".
- `search_description` only if needed: 100 to 155 characters, one or two plain sentences, who did what.
- `voice`: false. `aftercare` MUST be a list of strings (4 lines).
- `first_comment`: colon-free header line, one line per source with its full raw URL, primary first,
  one light alaskaaihq.com line, one line inviting context. No music credit there (the deck Reel's
  credit is added later in its own block).

## Locks (any break fails the gates or the critic)
- Facts only from C24 to C30. Not the 8-inch or 6-inch sizes, not mileposts 0.0, 2.0 or 11.2 (they live
  only in claim notes). C30's 421 and 534 acres as FERC gives them (land AND seabed), never summed or
  explained. Nothing about AI, data centers, JBER, Chugach, Railbelt supply or gas prices.
- The single ask is a scoping comment by 5 p.m. Eastern, January 15th (C25); notice dated December 16th
  (C24). Dates ordinal, month first, no year unless it does work ("2027" only in the source block's
  citation stamps). No em or en dashes, no colons in prose (style_lint fails prose colons in
  first_comment), no semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap",
  "matters" or "pattern". No brand claims.
- Slide corrections: only where a string breaks a rule or word budget; keep claim ids.

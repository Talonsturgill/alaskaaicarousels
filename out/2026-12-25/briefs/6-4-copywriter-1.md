# Brief, copywriter (Phase 6 step 4), run 2026-12-25 (Carousel No.144)

Lead: fairbanks-permafrost-seismic, deck "The Field Year", 7 slides. Voice mode false (house voice
on every platform). You are a leaf agent with Read only: never spawn agents.

THE WINNING CAPTION (the room's, already judged and linted, caption_check PASS 877 chars):
/home/user/alaskaaicarousels/out/2026-12-25/caption.txt
`post_copy` is that file BYTE FOR BYTE, hashtag line included. Never edit it; flag a factual worry in
your notes instead. Its deck summary line (verbatim inside it) is in
/home/user/alaskaaicarousels/out/2026-12-25/caption_room/candidate-C.summary, and the room's
Instagram caption is /home/user/alaskaaicarousels/out/2026-12-25/caption_room/instagram-C.txt
(carry both verbatim as `deck_summary_line` and `instagram_caption`).
caption_meta: opening_move "TIMELINE COLLAPSE", structure "NEW: THE FIELD YEAR", closing_move
"SUFFICIENCY TEST", first 8 words and hook_type as in caption_room/director-3.md part 4.

Read, all under /home/user/alaskaaicarousels/:
- out/2026-12-25/storyboard.md (final slide copy) and out/2026-12-25/selection.md
- out/2026-12-25/claims.json (only C01 to C07 belong to this deck; C07 is background, preprint,
  not peer reviewed, February 10th, 86 percent on forest cover only)
- config/brand.yaml, knowledge/CAROUSEL_CRAFT.md (post copy section), the top entries of
  ledger/instincts.json, config/search_titles.json

Produce your agent file's JSON, plus three keys the run needs in copy.json:
- `search_title`: 35 to 58 characters, Title Case, place and named thing first, no colon, semicolon
  or dash, no wordplay, never one already in config/search_titles.json.
- `search_description` (REQUIRED tonight: claims.json's `story` line is a candidates note, not a
  sentence about the story): 100 to 155 characters, one or two plain sentences naming who did what.
- `aftercare` as a LIST of strings (never one string).

House laws on every string you write (first comment, document title, slide corrections): no
em or en dashes, no prose colons (the header is "Sources, primary first"), no semicolons, straight
quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters", "pattern", "patterns".
Dates take the ordinal, month first, and drop the year when it is 2026 ("December 20th"), except
inside the first-comment source lines, where a dated citation may carry it. Every source line has
its full raw URL as plain text, primary first: the Crossref record
https://api.crossref.org/works/10.1002/jova.70011 (C01 to C06) and, if you cite C07, the arXiv
preprint https://arxiv.org/abs/2602.18485 labelled as a preprint, not peer reviewed. The network
belongs to the University of Arizona's NewFoS center, never UAF's. Do not add a music credit block
(the Reel's credit is added later by deck_reel.py). No claim of AI in the December 20th paper.

Return only the JSON. The main session saves it verbatim to
/home/user/alaskaaicarousels/out/2026-12-25/copywriter.json.

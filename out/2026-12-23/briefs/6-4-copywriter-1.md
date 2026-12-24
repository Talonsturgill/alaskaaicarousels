# Copywriter brief: run 2026-12-23 (carousel No.141), Phase 6 step 4

Repo: /home/user/alaskaaicarousels. You are the `copywriter` (Read only). Return ONLY the JSON your agent file
defines; the main session saves it verbatim to /home/user/alaskaaicarousels/out/2026-12-23/captions/copywriter.json.

## Read, in this order
1. /home/user/alaskaaicarousels/out/2026-12-23/caption.txt: THE WINNING CAPTION, already judged and linted.
   `post_copy` is this file BYTE FOR BYTE, hashtag line included (drop only the trailing newline). Never edit it;
   flag any factual doubt in a `notes` field.
2. /home/user/alaskaaicarousels/out/2026-12-23/captions/winner.md (deck summary line, caption_meta, instagram_caption).
3. /home/user/alaskaaicarousels/out/2026-12-23/storyboard.md (deck header and every slide's COPY field).
4. /home/user/alaskaaicarousels/out/2026-12-23/claims.json, claims C01 to C10 ONLY, with their source URLs. Killed,
   never print: the five class substrate list, and the 18 to 200 kHz range attributed to NOAA (the range is the
   study's, C07). "gravel" is in no claim. Single-outlet claims flagged needs_softening are attributed, never asserted.
5. /home/user/alaskaaicarousels/config/brand.yaml (voice, banned_words, banned_phrases, hashtags).
6. /home/user/alaskaaicarousels/knowledge/CAROUSEL_CRAFT.md (post copy section) and the top instincts in
   /home/user/alaskaaicarousels/ledger/instincts.json.
7. /home/user/alaskaaicarousels/config/search_titles.json (never repeat an earlier search_title).

## What you write (beyond your agent file's fields)
- first_comment: header "Sources, primary first", primary first (the NOAA Fisheries page and the study), one line
  each with outlet, headline fragment in straight quotes if it carries a banned word, and the FULL RAW URL; then one
  light alaskaaihq.com line, then one line inviting readers to add context. No prose colons anywhere outside URLs
  (style_lint fails them). A dated citation may keep its year.
- document_title: at most 60 chars. The deck title is "AI reads the Gulf of Alaska seafloor at 12 percent error";
  keep it or tighten it.
- slide_copy_corrections: only where a storyboard string breaks a rule (voice, budgets, dates, banned words,
  "cannot", colons, dashes) or a claim. Never duplicate the caption's sentences onto slides.
- aftercare: a JSON LIST of 4 strings, never one string.
- Also return `search_title` (35 to 58 chars, Title Case, place and named thing first, no colon, semicolon or dash,
  no wordplay, e.g. along the lines of "NOAA Gulf of Alaska Seafloor Deep Learning Map") and `search_description`
  (one or two plain sentences, 100 to 155 chars, who did what, house punctuation, claims only).
- `media_credits`: "" (the deck Reel's music credit is added later by the run).

## House rules (fail on any)
No em or en dashes, straight quotes, no emojis. Dates ordinal and month first, this year dropped ("December 22nd").
"can't" never "cannot". Never "gap", "matters", "pattern" (or plurals). No brand superlatives. Every factual string
maps to a claim id in claims_used.

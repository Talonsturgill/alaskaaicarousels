# Brief, copywriter, run 2026-12-26 (Carousel No.145), Phase 6 step 4

Lead: bsee-sems-ot-cyber-rule, deck "The Annunciator Ledger", 7 slides. You are a leaf agent with
Read only: never spawn agents, never write files. Return ONLY the JSON your agent file names, with
the extra keys listed under EXTRA KEYS below. The main session saves your final message verbatim to
out/2026-12-26/copywriter.json.

THE WINNING CAPTION (the room's, already judged and linted PASS, 883 chars, hook 100)
- /home/user/alaskaaicarousels/out/2026-12-26/caption.txt is post_copy BYTE FOR BYTE, hashtag line
  included (#OTSecurity #OffshoreSafety #BSEE). Never rewrite, trim or reflow it. If you think a
  fact in it is wrong, say so in `notes`.
- /home/user/alaskaaicarousels/out/2026-12-26/caption_room/final.md holds the same caption plus the
  deck summary line, the instagram_caption (52 words), caption_meta and the claim-id per sentence.
  Carry deck_summary_line, instagram_caption and caption_meta into your JSON verbatim.

READ (absolute paths under /home/user/alaskaaicarousels)
- out/2026-12-26/caption_room/final.md
- out/2026-12-26/storyboard.md (final slide copy for slides 01 to 07, the COPY block of each)
- out/2026-12-26/claims.json, claims C09 to C23 only (the lead); read every note, the URLs for the
  source block come from these claims' source fields
- out/2026-12-26/briefs/ctx/caption_room_common.md (THE HONEST LINE: not AI, "would", no year on
  the audit shares, the 23 never named, C21 softened wording only, never 64 next to a dollar figure,
  no C17, the Alaska tie stated as thin)
- config/brand.yaml (voice, banned_words, banned_phrases)
- knowledge/CAROUSEL_CRAFT.md (post copy section)
- the top instincts in ledger/instincts.json
- config/search_titles.json (every search_title already used; never repeat one)
- runs/2026-12-25/copy.json (yesterday's shape for first_comment and the extra keys, for format only)

HOUSE LAWS on every string you write (caption_check.py --copy fails them in first_comment,
document_title, deck_summary_line, every slide string): no em or en dashes, no prose colons (the
first comment's header line is colon-free, "Sources, primary first"; a colon inside a URL is fine),
no semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters",
"pattern", "patterns" (a source title carrying one goes in straight quotes), ordinal month-first
dates ("December 22nd", "February 22nd, 2027"; the year only for a different year, or in the
first-comment source block where a dated citation is a citation), no brand claims about Alaska AI.

WHAT YOU OWN
1. post_copy = caption.txt verbatim. hook_chars 100, total_chars as you count them, hashtags the 3 tags.
2. first_comment: header "Sources, primary first", then one line per source, primary first (the
   Federal Register proposed rule from BSEE and the Marine Minerals Administration at Interior
   first), each line with outlet, title fragment, date and its FULL RAW URL as plain text. Then
   ONE light site line pointing at https://alaskaaihq.com, worded differently from yesterday's,
   and one line inviting readers who work on offshore OT security or the Arctic OCS to add
   context. No music or credits here (the deck Reel's credit block is written later).
3. document_title, 60 chars or fewer, specific, Title Case, no clickbait, no colon.
4. slide_copy_corrections, only where a storyboard string breaks a voice rule, a word budget or the
   honest line. Preserve claim-ids. An empty list is a fine answer.
5. aftercare, a LIST of 4 strings (never one string): when to post (Tue to Thu 8 to 11 a.m. AKT
   strongest, the human owns cadence), paste the sources comment within 60 seconds, reply to
   every comment in the first 90 minutes, note saves and comments after 48 hours. Mention the
   comment deadline February 22nd, 2027 if useful.
6. claims_used, every claim-id behind a string you wrote.

EXTRA KEYS (Phase 6 step 6 puts them in copy.json)
- deck_summary_line, instagram_caption, caption_meta: verbatim from final.md. voice: false.
- search_title: the words a stranger would type into Google to find this story, 35 to 58
  characters, Title Case, lead with the named thing (BSEE, the offshore OT cybersecurity rule),
  no colon, semicolon or dash, no wordplay, nothing the claims don't support, not in
  config/search_titles.json. Never call it AI.
- search_description: one or two plain sentences, 100 to 155 characters, naming who proposed what
  and the comment date, house punctuation.
- notes: anything the showrunner must know (a suspected fact error, a source with no URL).

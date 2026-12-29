# Brief, copywriter, run 2026-12-28 (Carousel No.147), Phase 6 step 4

Lead: doe-bulk-power-rule-alaska (S12), deck "The Line Across the Short Day", 9 slides, an UPDATE of No.54.
You are a leaf agent with Read only. Return ONLY the JSON your agent file defines; the main session
saves it verbatim to /home/user/alaskaaicarousels/out/2026-12-28/copywriter.json.

THE WINNING CAPTION (the room's, linted PASS; post_copy is this file BYTE FOR BYTE, hashtag line included):
/home/user/alaskaaicarousels/out/2026-12-28/caption.txt
Deck summary line (verbatim in the caption): /home/user/alaskaaicarousels/out/2026-12-28/caption_room/candidate-C.summary
Instagram caption (44 words, linted): /home/user/alaskaaicarousels/out/2026-12-28/caption_room/instagram-C.txt
Room's moves: opening THE ABSURD DETAIL, structure ZOOM, close NEW: THE TEST CASE (from caption_room/director-3.md, section 4).

Read:
- /home/user/alaskaaicarousels/out/2026-12-28/storyboard.md (final slide copy per dossier, claims index)
- /home/user/alaskaaicarousels/out/2026-12-28/claims.json (C86 to C110 are this story; sources are the four URLs on those claims)
- /home/user/alaskaaicarousels/out/2026-12-28/briefs/ctx/caption_room_common.md, section THE HONEST LINE and House laws. They bind the first comment and every slide string too: proposed rule, never final; SI preamble sentences "DOE says in the proposal"; SI never glossed as AI; comments "60 days after publication", never a calendar date; no Federal Register page cite and no docket number in reader text (a URL keeps its own characters); webinar January 27th, 2027 at 2 p.m. Eastern; "operates at 138 kV", never built or designed for 345; EO 14421 "does not name" Alaska; no utility reaction, no ratepayer cost.
- /home/user/alaskaaicarousels/config/brand.yaml, /home/user/alaskaaicarousels/knowledge/CAROUSEL_CRAFT.md (post copy section), top instincts in /home/user/alaskaaicarousels/ledger/instincts.json
- Not printed on slides: C87, C88, C89, C106. C106 (penalties) stays out of every reader-facing string.

Produce, in your JSON, besides your agent file's fields:
- first_comment: colon-free header "Sources, primary first", then one line per source with outlet, headline fragment and the FULL RAW URL: the DOE proposed rule (Federal Register public inspection raw text, then the public inspection JSON record), Executive Order 14421 (govinfo), AEA's Alaska Intertie page. Ordinal month-first dates; a dated citation in this block may carry its year. One light, varied site line to https://alaskaaihq.com (not the December 27th wording "Every federal decision like this one that reaches Alaska, with its next date, lives at"), and one line inviting context from people who run or plan Railbelt grid software. No prose colons (style_lint), no "cannot", no banned words.
- document_title: at most 60 chars, Title Case. Must differ from No.54's "The Sentence That Isn't in Executive Order 14421".
- search_title: 35 to 58 chars, Title Case, place plus named thing, no colon, semicolon or dash, nothing the claims don't support, not in /home/user/alaskaaicarousels/config/search_titles.json (taken nearby: "Executive Order 14421 and Alaska's Railbelt Grid").
- search_description: one or two plain sentences, 100 to 155 chars, who did what.
- instagram_caption: the instagram-C.txt text verbatim. voice: false (voice_mode said house voice). caption_meta: the room's three moves above plus hook_type and first_8_words from director-3.md section 4.
- deck_summary_line: the candidate-C.summary line verbatim.
- aftercare: a LIST of strings, one per line. Leave media credits out: the music credit is added from the Reel's music log after it renders.
- slide_copy_corrections only where a storyboard string breaks a rule; keep claim-ids.
If you believe the caption carries a factual error, say so in a "notes" field; never edit it.

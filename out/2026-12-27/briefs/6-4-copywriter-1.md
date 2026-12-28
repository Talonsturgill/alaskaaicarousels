# Brief, copywriter, run 2026-12-27 (Carousel No.146), Phase 6 step 4

The lead is faa-part108-bvlos-oira (S13) with the drone inspection grants (S14), deck "The Sheet Over
the Land", 9 slides. You are a leaf agent: never spawn agents. Your tools are Read only. Your final
message is your JSON and nothing else; the main session saves it verbatim to
/home/user/alaskaaicarousels/out/2026-12-27/caption_room/copywriter-1.json
so it must parse as JSON on its own (no prose, no fences).

FIRST read the caption critic's verdict:
/home/user/alaskaaicarousels/out/2026-12-27/caption_room/critic-1.json
- If `winner` is "neither", stop there and return only {"status": "neither"}. The room reruns a
  director and you are briefed again.
- If the file is missing or does not parse, return only {"status": "no_verdict"}.
- Winner "A" is /home/user/alaskaaicarousels/out/2026-12-27/caption_room/director-1.md, winner "B" is
  /home/user/alaskaaicarousels/out/2026-12-27/caption_room/director-2.md.

THE CAPTION IS THE ROOM'S, BYTE FOR BYTE. `post_copy` is the winner's section "1. CAPTION" exactly as
saved (from its first line through the hashtag line, line breaks as `\n`, no leading or trailing
blank lines), with the critic's `fix_find` replaced by `fix_replace` once, literally, when
`fix_find` is not empty. Nothing else changes. `instagram_caption` is the winner's section
"3. INSTAGRAM_CAPTION" through its hashtag line (drop any word-count note in parentheses), with
`ig_fix_find` / `ig_fix_replace` applied the same way. `deck_summary_line` and `caption_meta` come
from the critic's JSON. If you think the caption carries a factual error, say so in `notes`; never
edit it.

READ (absolute paths):
- /home/user/alaskaaicarousels/out/2026-12-27/storyboard.md (every slide's COPY, for the polish)
- /home/user/alaskaaicarousels/out/2026-12-27/claims.json (C01 to C25 only, with their source URLs;
  nothing on the `killed` list)
- /home/user/alaskaaicarousels/out/2026-12-27/selection.md ("Locked notes for the room and copy")
- /home/user/alaskaaicarousels/out/2026-12-27/briefs/ctx/caption_room_common.md (THE HONEST LINE and
  the house laws; they bind the first comment and every slide string too)
- /home/user/alaskaaicarousels/config/brand.yaml
- /home/user/alaskaaicarousels/knowledge/CAROUSEL_CRAFT.md (post copy section)
- /home/user/alaskaaicarousels/ledger/instincts.json (the top instincts)
- /home/user/alaskaaicarousels/config/search_titles.json (earlier search titles, never repeat one)
- Shape to match: /home/user/alaskaaicarousels/runs/2026-12-26/copy.json

WRITE, beyond the agent file's own list:
- first_comment: "Sources, primary first" then one line per source with its full raw URL (the
  OIRA/reginfo record, the 2025 proposed rule, the USDOT notice, DRONELIFE credited by name for the
  December 7th statutory deadline), then one light alaskaaihq.com line and one line inviting context.
  No prose colons outside URLs and clock times (scripts/style_lint.py checks it). Ordinal month-first
  dates, no year for 2026 dates in prose, a citation stamp may keep its year.
- No media-credits block: the deck Reel's music is picked later and deck_reel.py and music_log.py
  write its credit. Set "media_credits": null.
- document_title: at most 60 chars, specific, Title Case, no colon.
- search_title: the words a stranger would type into Google, place and named thing first ("Part
  108", "FAA", "Alaska", "BVLOS"), 35 to 58 chars, Title Case, no colon, semicolon or dash, no
  wordplay, nothing the claims don't support, and the rule is never called final law.
- search_description: one or two plain sentences, 100 to 155 chars, who did what.
- slide_copy_corrections: only where a storyboard string breaks a voice rule, the house laws or the
  honest line, with claim-ids kept. Another agent is building the art from storyboard.md right now,
  so list corrections only, never a rewrite, and mark any that is a factual must-fix with
  "why": "MUST FIX ..." so the runner carries it to the art build.
- aftercare: a LIST of four strings. Next strong slot is Tuesday, December 29th, 8 to 11 a.m. AKT;
  the grant deadline is February 19th, 2027.
- "voice": false (voice_mode said standard voice), and "status": "ok".

Return ONLY this JSON:
{ "status": "ok", "post_copy": "", "hook_chars": 0, "total_chars": 0, "hashtags": ["", "", ""],
  "deck_summary_line": "", "caption_meta": {}, "instagram_caption": "", "first_comment": "",
  "media_credits": null, "document_title": "", "search_title": "", "search_description": "",
  "voice": false, "slide_copy_corrections": [], "aftercare": ["", "", "", ""],
  "claims_used": [], "notes": "" }

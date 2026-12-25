# Captions, edition 2026-12-24-velocity-1

Facts from claims.json C15 to C23 only. Voice mode off. Alert window-open, 2027-02-26.

- `linkedin.txt` reported post, 1,364 characters, five paragraphs, opens "70 million acres" (C23, C15, C16, C17, C18, C22, C19, C21, C20)
- `linkedin_comment.txt` one line, one alaskaaihq.com link with `?c=li`, plus the Federal Register and BLM Alaska source URLs
- `facebook.txt` 657 characters, opens "70 million acres"
- `instagram.txt` 40 words before three hashtags, opens "70 million acres"
- `tiktok.txt` opens "70 million acres", three hashtags
- `youtube_title.txt` 50 characters, no colon
- `youtube.txt` description, three paragraphs
- `x.txt` 229 characters, opens "70 million acres", no hashtag
- `threads.txt` 312 characters, opens "200 Alaska Native Corporations", no hashtag
- `bluesky.txt` 265 characters, opens "7 exclusions", place in the first line
- `telegram.txt` alert angle, first line is the headline for the helper to bold, next line opens "Comments close February 26th."
- `pinterest_title.txt` 82 characters, opens "Alaska BLM land"
- `pinterest.txt` description, 268 characters, no hashtags

C17 is softened everywhere to "mentions" unmanned and self-driving vehicles. The 70 million acres is always BLM's own count of what it manages in Alaska.

## Gate results (run 2026-12-25 UTC)

- `python3 scripts/velocity.py copy-check captions/*.txt` printed "copy rules OK", exit 0
- `python3 scripts/style_lint.py --file <file>` clean on all 13 files (the script takes `--file`, not a bare path)
- `python3 scripts/caption_gate.py <platform> <file>` in audit mode, exit 0 with no fixes and no blocks on linkedin, facebook, instagram, tiktok, youtube, x, threads, bluesky, telegram and pinterest
- `caption_gate.py linkedin <file> publish` also returned no fixes and no blocks

# Captions, 2026-12-24-velocity-1 (copy agent, Opus 5.5, fresh from claims C15 to C23, voice mode off)

Gates run 2026-12-25 UTC. velocity.py copy-check on all files: "copy rules OK". style_lint.py --file on every file: clean.

- linkedin.txt: reported post, 1427 chars, 5 paragraphs, opens "70 million acres". caption_gate linkedin: 0 blocks, 0 fixes.
- linkedin_comment.txt: one line, one alaskaaihq.com link (?c=li) plus Federal Register and BLM Alaska source URLs. style_lint clean (no gate kind for a comment).
- facebook.txt: opens "About 200 Alaska Native Corporations". caption_gate facebook: 0 blocks, 0 fixes.
- instagram.txt: 47 words without hashtags, number in first six words. caption_gate instagram: 0 blocks, 0 fixes.
- tiktok.txt: opens "7 exclusions". caption_gate tiktok: 0 blocks, 0 fixes.
- youtube.txt: description. caption_gate youtube: 0 blocks, 0 fixes.
- youtube_title.txt: 57 chars, no colon. caption_gate youtube title: 0 blocks, 0 fixes.
- x.txt: 266 chars, opens "70 million acres", no link or hashtag. caption_gate x: 0 blocks, 0 fixes.
- threads.txt: 396 chars, opens "About 200", no hashtag. caption_gate threads: 0 blocks, 0 fixes.
- bluesky.txt: 242 chars, opens "70 million acres". caption_gate bluesky: 0 blocks, 0 fixes.
- telegram.txt: alert (window-open, 2027-02-26) first line, then "Comments close February 26th.", 502 chars. caption_gate telegram: 0 blocks, 0 fixes.
- pinterest.txt: description, 310 chars, opens "Alaska". caption_gate pinterest: 0 blocks, 0 fixes.
- pinterest_title.txt: 58 chars, opens "Alaska". caption_gate pinterest title: 0 blocks, 0 fixes.

Softening held: C17 is written as "the proposal mentions unmanned and self-driving vehicles", never as the rule's stated reason. C23's 70 million acres is always "BLM says it manages" in Alaska, never the rule's count.

FIX round 4 caption pass (runner, 2026-12-25 ~09:15Z): instagram, threads and facebook now say "BLM says it will email about 200 Alaska Native Corporations to offer consultation" (C19, a plan); bluesky attributes the 70 million acres to BLM (C23); linkedin drops "nationwide" and linkedin and youtube drop "water or other natural terrain" (no claim; C16 says land). Originals in ../captions_before_fix4/. copy-check OK, style_lint clean, caption_gate 0 fixes 0 blocks on all 12 gated files.

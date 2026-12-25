# Captions, 2026-12-24-velocity-2 (Eielson microreactor synchronization, alert deadline 2027-01-06)

Gates run 2026-12-25 in the velocity worktree. `velocity.py copy-check captions/*.txt` printed "copy rules OK" on all 13 files. `style_lint.py --file` came back clean on every file. `caption_gate.py <platform>` (audit mode) gave 0 fixes and 0 blocks on every platform file.

- linkedin.txt: reported post, 1,646 chars, 5 paragraphs (number, what it means, who decides, AI element, next date). copy-check OK, style_lint clean, gate 0 blocks
- facebook.txt: 690 chars. copy-check OK, style_lint clean, gate 0 blocks
- instagram.txt: 53 words without the hashtag. copy-check OK, style_lint clean, gate 0 blocks
- tiktok.txt: 324 chars, 3 hashtags. copy-check OK, style_lint clean, gate 0 blocks
- youtube.txt: description, 796 chars. copy-check OK, style_lint clean, gate 0 blocks
- youtube_title.txt: 63 chars, no colon. copy-check OK, style_lint clean, gate 0 blocks
- x.txt: 276 chars, no hashtag. copy-check OK, style_lint clean, gate 0 blocks
- threads.txt: 408 chars, no hashtag. copy-check OK, style_lint clean, gate 0 blocks
- bluesky.txt: 272 chars. copy-check OK, style_lint clean, gate 0 blocks
- telegram.txt: alert headline first, then "Responses are due January 6th.", 543 chars. copy-check OK, style_lint clean, gate 0 blocks
- pinterest.txt: description, 418 chars, no hashtags. copy-check OK, style_lint clean, gate 0 blocks
- pinterest_title.txt: 85 chars, opens with "Alaska". copy-check OK, style_lint clean, gate 0 blocks
- linkedin_comment.txt: one line, signup link with ?c=li (velocity has no article page) plus the two primary sources on SAM.gov. copy-check OK, style_lint clean

Claims used: C31 to C43 only. C31 is hedged as "Army Corps of Engineers staff listed as its contacts". C41 is credited to KUAC with its September 15th date. C42 and C43 are credited to Alaska's News Source. The AI data center offer sits beside the reactor solicitation as a separate effort, and every long caption says the reactor record never mentions data centers. Nothing from `killed` appears.

# Caption-director brief 2: run 2026-12-23 (carousel No.141), Phase 6 step 2

Repo: /home/user/alaskaaicarousels. You are one of two caption directors. Write ONE complete LinkedIn
caption candidate for tonight's deck, through YOUR assignment below. The other director has a
different one; the caption-critic judges both.

## Your assignment (a starting constraint, not an order; CAPTION_CRAFT "THE ASSIGNMENT IS A STARTING CONSTRAINT")
- Opening move: **THE ABSURD DETAIL**. The one verified fact that sounds made up and is not: a reduced model listening on only two sonar frequencies (38 and 120 kHz) did as well as the full five (C07, C08), both at about 12 percent error. The number ("Two", "Five" or "12 percent") lands in the first six words.
- Structure: **ZOOM**: the whole Gulf of Alaska, then the shelf, then one cell finer than 30 meters (C09), the same descent the deck draws, or the reverse.
- Suggested close kind: a WHO DECIDES or PREDICTION question (who should publish the map and its error layer, or what changes first when habitat maps this fine exist). Your call, inside the rules below.

## Read, in this order
1. /home/user/alaskaaicarousels/knowledge/CAPTION_CRAFT.md (the laws, the banned furniture, the menus)
2. /home/user/alaskaaicarousels/config/brand.yaml (voice, banned_words, banned_phrases, hashtags)
3. /home/user/alaskaaicarousels/out/2026-12-23/claims.json, claims C01 to C10 ONLY. Every figure must sit in a
   claim's claim, value or verbatim field. KILLED (never print): the five class substrate list, and the
   18 to 200 kHz range attributed to NOAA (the range belongs to the study, C07). The word "gravel" is in no
   claim: write sand, mud and bedrock (or rock).
4. /home/user/alaskaaicarousels/out/2026-12-23/storyboard.md, the deck header and each slide's COPY field (what the
   deck argues: "print the error on the map", trust sand and mud, treat a rock call as a lead to check). Never
   duplicate slide text verbatim.
5. /home/user/alaskaaicarousels/out/2026-12-23/briefs/inputs/caption_burns.txt, the burn list, verbatim output of
   `caption_check.py --burns`. Forbidden right now: opening moves DEFINITION SUBVERSION, COLD NUMBER, THE DEADLINE,
   THE SHARE, THE LINE ITEM, LETTER FRAME; structures PUNCH THEN PROOF, COLD OPEN WARM CLOSE and the dated docket
   structure; closing move FORK. A close named NEW: must be new against every name in that list.
6. /home/user/alaskaaicarousels/out/2026-12-23/briefs/inputs/captions_recent6.json, the last six ledger entries
   (first four words of your caption must differ from the last twelve listed in the burn file).

## Owner rules pasted verbatim (Phase 6)
VOICE MODE: `voice_mode.py pick --edition 2026-12-23` answered `"voice": false`, reason "standard voice". The
LinkedIn caption is in the house voice either way.

NUMBER FIRST (owner, December 6th, 2026). The caption's first line carries a hard number from the claims in its
first six words (a dollar amount, count, percent, date or measurement, digits or spelled out), never a question and
never who, what, why, how, where or which. Any opening move still works if the number lands inside those six words.
`caption_check.py` fails a caption that doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok.
The same run also writes `instagram_caption` into copy.json, at most 55 words, number first, with the deck's
hashtags, which is the Instagram manifest's title. No caption calls Alaska AI the best, the only, number one or the
most trusted.

## Hard rules (caption_check.py fails these)
Hook complete in the first 140 characters and standing alone for a stranger. 300 to 900 characters. No colons, no
semicolons, no em or en dashes, straight quotes, no emojis, no links, no sources, no credits, no first person and no
narrating the studio's own work, no sentence opening with "And" or "But", "can't" never "cannot", dates ordinal and
month first with this year dropped ("December 22nd", "February 19th"), never "gap", "matters" or "pattern", under
6.2 commas per 100 words and about 1.05 per 100 characters, exactly 3 niche hashtags as the final line. A DECK
SUMMARY LINE is mandatory: one plain line naming what the deck contains (not the hook, not the question), and you
must hand it back separately so it can be passed to `--deck-summary` verbatim. Close on a real, debatable question.
Attribute softly where the source is a single page ("NOAA says"). Precision figures are "about 94 percent" and
"about 78 percent", the error "about 12 percent", the resolution "finer than 30 meters".

## Output (you have Read only; no file writes)
Return as your final message, in this order:
1. `CAPTION` block: the full caption exactly as it would post, hashtag line included.
2. `DECK SUMMARY LINE`: the line, verbatim as it appears in the caption.
3. `META`: opening_move, structure, closing_move (a NEW: name only if genuinely new), hook_type.
4. `CLAIMS`: each factual string and its claim id.
5. `INSTAGRAM`: an instagram_caption of at most 55 words, number first, ending with the same 3 hashtags.
6. One line if your assigned move fought the story, and what you did instead.
The main session saves your reply verbatim to /home/user/alaskaaicarousels/out/2026-12-23/captions/candidate-2.md.

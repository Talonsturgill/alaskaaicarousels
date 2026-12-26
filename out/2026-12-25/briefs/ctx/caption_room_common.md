# Caption room, run 2026-12-25 (Carousel No.144), shared rules for both directors

Read, in this order (paths only, all absolute under /home/user/alaskaaicarousels):
- knowledge/CAPTION_CRAFT.md (menus, banned furniture, voice)
- config/brand.yaml (voice, banned_words, banned_phrases, the 3 canonical hashtags, deck_summary_line)
- out/2026-12-25/claims.json (use ONLY C01 to C07; C07 is BACKGROUND)
- out/2026-12-25/storyboard.md (what the 7-slide deck argues, slide by slide)
- out/2026-12-25/selection.md (the AI line and where it stops; the room synthesis)
- out/2026-12-25/caption_burns.txt (the burn list, verbatim from caption_check.py --burns; paste-equivalent)
- the last 8 entries of ledger/captions.json, plus runs/2026-12-24/caption.txt (No.143, NOT yet in the ledger)

ALSO FORBIDDEN because No.143 (2026-12-24) shipped them and the ledger has not caught up: opening
move LEDGER TALLY, structure PUNCH THEN PROOF, closing move FORK, first four words "1 platform and 6".
So tonight: opening move not LEDGER TALLY, CONTRADICTION, SCENE, MAP MOVE, DEFINITION SUBVERSION or
COLD NUMBER; structure not PUNCH THEN PROOF, INVERTED PYRAMID, ZOOM or BRAID; close not FORK and not
STAKE. A close named NEW: must be a name not already in the burn list.

VOICE MODE (scripts/voice_mode.py pick --edition 2026-12-25): {"voice": false, "platforms": [],
"reason": "standard voice"}. House voice on every platform.

NUMBER FIRST (owner, December 6th, 2026). The caption's first line carries a hard number from the
claims in its first six words (a dollar amount, count, percent, date or measurement, digits or
spelled out), never a question and never who, what, why, how, where or which. Any opening move
still works if the number lands inside those six words. caption_check.py fails a caption that
doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. The same run also
writes instagram_caption into copy.json, at most 55 words, number first, with the deck's hashtags,
which is the Instagram manifest's title. No caption calls Alaska AI the best, the only, number one
or the most trusted.

THE HONEST LINE (locked by all three treatment directors and the showrunner):
- The December 20th paper's ABSTRACT names no machine learning. Say "abstract" (only the abstract
  was read). Never say or imply the new paper used AI.
- C07 is background: an overlapping team's February 10th arXiv preprint, not peer reviewed, used
  supervised machine learning on Alaska seismic noise to classify forest cover at 86 percent
  accuracy. If you use it, say "preprint" and "not peer reviewed", and never tie 86 percent to
  permafrost or thaw.
- C04 reads "the authors attribute" about 0.06 radians to seasonal shifts in where the noise comes
  from, with ground changes the larger cause. Never call 0.06 half of 0.12, never subtract.
- No unit conversion (no degrees) and no definition of a radian or of geometric phase: tonight
  either needs the fact-checker's signature, so neither appears.
- No local stake is on record: no roads, foundations, homes, bills or money. Invent none.
- C05 is a plan: "is set to run until September 2027" (keep the year, it is a different year).
- Dates "December 20th", "February 10th", "September 2027". No year on this-year dates.

House laws (caption_check.py hard fails): no em or en dashes, no colons (clock times excepted), no
semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters",
"pattern", "patterns", under 6.2 commas per 100 words, ordinal month-first dates, hook under 140
chars, 300 to 900 chars total, exactly the 3 canonical hashtags from brand.yaml as the final line,
no links, no sources, no credits, close on a real debatable question.

RETURN (as your final message, plain text, nothing else; the main session saves it verbatim to
out/2026-12-25/caption_room/director-<n>.md):
1. CAPTION, the full post copy including the hashtag line.
2. DECK_SUMMARY_LINE, one sentence that appears in the caption verbatim, describes what the slides
   show for a screen reader, and is neither the hook nor the closing question. Not the burned shape
   "The record runs from X through Y to Z".
3. INSTAGRAM_CAPTION, at most 55 words before the hashtags, number first, the one fact a reader
   would repeat, then the 3 hashtags.
4. CAPTION_META, opening_move / structure / closing_move as named on the menus, hook_type in a few
   words, first 8 words.
5. CLAIMS USED, claim-id per sentence.

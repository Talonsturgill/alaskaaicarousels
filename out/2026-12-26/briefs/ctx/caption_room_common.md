# Caption room, run 2026-12-26 (Carousel No.145), shared rules for both directors

Read, in this order (paths only, all absolute under /home/user/alaskaaicarousels):
- knowledge/CAPTION_CRAFT.md (menus, banned furniture, voice)
- config/brand.yaml (voice, banned_words, banned_phrases, the 3 canonical hashtags, deck_summary_line)
- out/2026-12-26/claims.json (use ONLY C09 to C23, the lead bsee-sems-ot-cyber-rule; read every claim's notes)
- out/2026-12-26/storyboard.md (what the 7-slide deck "The Annunciator Ledger" argues, slide by slide)
- out/2026-12-26/selection.md (the computing line, the thin Alaska tie, the Phase 5 synthesis)
- out/2026-12-26/caption_burns.txt (the burn list, verbatim from caption_check.py --burns)
- out/2026-12-26/view_scorecard.txt (tonight is an EXPLORE day: the lever is the share-of-a-whole number hook)
- the last 8 entries of ledger/captions.json (the ledger is current through 2026-12-25)

FORBIDDEN TONIGHT (ledger windows): opening move not TIMELINE COLLAPSE, LEDGER TALLY, CONTRADICTION,
SCENE, MAP MOVE or DEFINITION SUBVERSION; structure not NEW: THE FIELD YEAR, PUNCH THEN PROOF or
INVERTED PYRAMID; close not a SUFFICIENCY TEST in any wording. First four words must differ from the
last 12 listed in the burn file. A close named NEW: must be a name not already in the burn list.
The 2026-12-08 ledger note burned "the percent-of-count opener" as a formula ("N percent of the X"):
put the percent inside a real sentence or Interior's own words, never as that stock frame.

VOICE MODE (scripts/voice_mode.py pick --edition 2026-12-26): {"voice": false, "platforms": [],
"reason": "standard voice"}. House voice on every platform.

NUMBER FIRST (owner, December 6th, 2026). The caption's first line carries a hard number from the
claims in its first six words (a dollar amount, count, percent, date or measurement, digits or
spelled out), never a question and never who, what, why, how, where or which. Any opening move
still works if the number lands inside those six words. caption_check.py fails a caption that
doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. The same run also
writes instagram_caption into copy.json, at most 55 words, number first, with the deck's hashtags,
which is the Instagram manifest's title. No caption calls Alaska AI the best, the only, number one
or the most trusted.

THE HONEST LINE (locked by the three treatment directors and the showrunner):
- NOT AI. This is cybersecurity for operational technology, the hardware and software that monitor
  and control platform equipment (C12). Never call it AI, machine learning or automation by AI, and
  never imply it. Saying plainly that it is not AI is allowed and honest.
- PROPOSED, NOT FINAL. Write "would" for every requirement (C12, C13, C14). Published in the
  Federal Register on December 22nd (C09) by BSEE and the Marine Minerals Administration at
  Interior (C10). Comments due February 22nd, 2027 (C11, keep the year, a different year).
- THE AUDIT SHARES (C20) are Interior's own words in the rule: only 27% of active drilling rigs had
  a SEMS audit in the past three years and 50% had never been audited. Attribute them ("Interior
  says", "the rule says"). NO YEAR may be given for these shares. The 23 between them is never named.
- C21 only in its softened wording, "the rule describes a 15% audit coverage requirement". Never
  call it new or existing.
- COSTS are Interior's estimates: about $10,845 per company per year (C18), $8,263,110 estimated
  total undiscounted (C16), 4,271 paperwork hours a year (C19). No period, no dollar-year basis.
  NEVER divide or multiply across them: $826,311 (C17) divided by 64 operators (C15) is not
  $10,845, because the rule computes them on different bases. Don't put 64 and a dollar figure in
  one sentence, and don't use C17 at all unless you need it.
- THE ALASKA TIE IS THIN AND IS STATED AS IT IS. The Arctic OCS appears in one separate audit
  provision for exploratory drilling on the Arctic OCS (C22); Alaska appears in the record of
  consultation with ANCSA corporations (C23, outcome not characterized). The rule names no
  Beaufort or Chukchi sea, no Alaska project and no count of Alaska operators among the 64 (C15).
  Never say or imply an Alaska platform or operator is affected now. "By reach, not by name" is
  the deck's own phrasing of it.
- 64 is an agency planning assumption of active offshore operators (C15), not a count of anyone in
  Alaska.
- Dates "December 22nd", "February 22nd, 2027". No year on this-year dates.

House laws (caption_check.py hard fails): no em or en dashes, no colons (clock times excepted), no
semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters",
"pattern", "patterns", under 6.2 commas per 100 words, ordinal month-first dates, hook under 140
chars, 300 to 900 chars total, exactly the 3 canonical hashtags from brand.yaml as the final line,
no links, no sources, no credits, close on a real debatable question. No "it's not X, it's Y"
reframe.

RETURN (as your final message, plain text, nothing else; the main session saves it verbatim to
out/2026-12-26/caption_room/director-<n>.md):
1. CAPTION, the full post copy including the hashtag line.
2. DECK_SUMMARY_LINE, one sentence that appears in the caption verbatim, describes what the slides
   show for a screen reader, and is neither the hook nor the closing question. Not the burned shape
   "The record runs from X through Y to Z".
3. INSTAGRAM_CAPTION, at most 55 words before the hashtags, number first, the one fact a reader
   would repeat, then the 3 hashtags.
4. CAPTION_META, opening_move / structure / closing_move as named on the menus, hook_type in a few
   words, first 8 words.
5. CLAIMS USED, claim-id per sentence.

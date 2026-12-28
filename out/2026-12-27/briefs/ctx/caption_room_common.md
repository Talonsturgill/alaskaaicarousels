# Caption room, run 2026-12-27 (Carousel No.146), shared rules for both directors

Read, in this order (paths only, all absolute under /home/user/alaskaaicarousels):
- knowledge/CAPTION_CRAFT.md (menus, banned furniture, voice)
- config/brand.yaml (voice, banned_words, banned_phrases, the 3 canonical hashtags, deck_summary_line)
- out/2026-12-27/claims.json (use ONLY C01 to C25; S13 = C01 to C13, S14 = C14 to C25; nothing on the `killed` list)
- out/2026-12-27/storyboard.md (what the 9-slide deck "The Sheet Over the Land" argues, slide by slide; read the deck header and each slide's COPY)
- out/2026-12-27/selection.md ("Locked notes for the room and copy" and "Phase 5 synthesis")
- out/2026-12-27/caption_burns.txt (the burn list, verbatim from caption_check.py --burns)
- the last 8 entries of ledger/captions.json, plus runs/2026-12-26/caption.txt (No.145, NOT yet in the ledger)

ALSO FORBIDDEN because No.145 (2026-12-26) shipped them and the ledger has not caught up: opening
move COLD NUMBER, structure BRAID, closing move WHO DECIDES, first four words "50%. Interior's own
proposed". So tonight: opening move not TIMELINE COLLAPSE, LEDGER TALLY, CONTRADICTION, SCENE, MAP
MOVE, DEFINITION SUBVERSION or COLD NUMBER; structure not NEW: THE FIELD YEAR, PUNCH THEN PROOF,
INVERTED PYRAMID or BRAID; close not WHO DECIDES and not SUFFICIENCY TEST. A close named NEW: must
be a name not already in the burn list. The deck summary line must not take the burned shape "The
record runs from X through Y to Z".

VOICE MODE (scripts/voice_mode.py pick --edition 2026-12-27): {"voice": false, "platforms": [],
"never": ["linkedin", "pinterest"], "reason": "standard voice"}. House voice on every platform.

NUMBER FIRST (owner, December 6th, 2026). The caption's first line carries a hard number from the
claims in its first six words (a dollar amount, count, percent, date or measurement, digits or
spelled out), never a question and never who, what, why, how, where or which. Any opening move
still works if the number lands inside those six words. caption_check.py fails a caption that
doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. The same run also
writes instagram_caption into copy.json, at most 55 words, number first, with the deck's hashtags,
which is the Instagram manifest's title. No caption calls Alaska AI the best, the only, number one
or the most trusted. A bill or section number is a label, not a number ("Part 108", "Section 1205"
don't count), and neither is a year standing alone.

THE HONEST LINE (locked in selection.md, binding on every word):
- The Part 108 BVLOS final rule (RIN 2120-AL82) cleared OIRA review on December 22nd (C01), labelled
  "Consistent with Change" (C02). It is NOT published and NOT in effect (C06). Never call it final
  law, never say it takes effect, never imply a date for publication.
- Nobody says what OIRA changed. "Consistent with Change" is the label only; describe no change.
- 165 days (C04) is derived from July 10th (C03) to December 22nd (C01). Fine to print.
- The missed December 7th statutory deadline is DRONELIFE's claim (C07): credit DRONELIFE by name.
- 1,320 pounds (C12) and 400 feet above ground (C13) are the August 7th, 2025 PROPOSAL's figures
  (C08): always "the draft's" or "the proposal's"; the final may differ.
- The Alaska clause is 2025 proposal language (C09 to C11): it cited Section 1205 (the FAA must weigh
  how far Alaska is not served by modes other than aviation), said the rule "could, if adopted,
  affect intrastate aviation in Alaska", and asked whether it should apply differently in Alaska.
  Whether the final keeps any Alaska distinction is unknown until publication. Quote only what a
  claim's verbatim field carries.
- The grant (S14) never names Alaska. Its Alaska stake is eligibility and the cost share: only
  governments can apply and Tribal governments are among them (C22, in its own words; "state, local"
  lives in C22's notes, so don't list them), up to 75 percent federal share on request (C21) against
  50 percent by default (C20). $9 million (C15), up to 15 projects (C16), $250,000 to $4.5 million
  (C17, C18), due February 19th, 2027 at 5 p.m. Eastern (C19), awards expected April 5th, 2027 (C24),
  opened December 21st (C14). Never say the notice omits or ignores Alaska (that claim is killed).
- No jobs, money or power-bill stake for S13, and no figure on Alaska's road-less share, community
  counts or air dependence exists in the claims. Invent none.
- The deck's thesis, if it helps you: the rule speaks to Alaska in "if"; the grant speaks in "by".
- Dates: "December 22nd", "July 10th", "December 7th", "December 21st" (no year, this year);
  "August 7th, 2025", "February 19th, 2027", "April 5th, 2027" keep theirs.

House laws (caption_check.py hard fails): no em or en dashes, no colons (clock times excepted), no
semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters",
"pattern", "patterns", under 6.2 commas per 100 words, ordinal month-first dates, hook under 140
chars, 300 to 900 chars total, exactly the 3 canonical hashtags from brand.yaml as the final line,
no links, no sources, no credits, close on a real debatable question.

RETURN (as your final message, plain text, nothing else; the main session saves it verbatim to the
path your own brief names):
1. CAPTION, the full post copy including the hashtag line.
2. DECK_SUMMARY_LINE, one sentence that appears in the caption verbatim, describes what the slides
   show for a screen reader, and is neither the hook nor the closing question.
3. INSTAGRAM_CAPTION, at most 55 words before the hashtags, number first, the one fact a reader
   would repeat, then the 3 hashtags.
4. CAPTION_META, opening_move / structure / closing_move as named on the menus, hook_type in a few
   words, first 8 words.
5. CLAIMS USED, claim-id per sentence.

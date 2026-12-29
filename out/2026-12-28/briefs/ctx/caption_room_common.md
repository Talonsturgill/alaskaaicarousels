# Caption room, run 2026-12-28 (Carousel No.147), shared rules for both directors

Read, in this order (paths only, all absolute under /home/user/alaskaaicarousels):
- knowledge/CAPTION_CRAFT.md (menus, banned furniture, voice)
- config/brand.yaml (voice, banned_words, banned_phrases, the 3 canonical hashtags, deck_summary_line)
- out/2026-12-28/claims.json (the lead is S12, doe-bulk-power-rule-alaska: use ONLY C86 to C110; C01 to C85 are other stories and stay out)
- out/2026-12-28/storyboard.md (what the 9-slide deck argues, slide by slide; the deck header's Thesis and Honesty bullets)
- out/2026-12-28/selection.md, sections "Reopened for the DOE bulk-power system rule" (why this story, the UPDATE of No.54) and "Phase 5 synthesis"
- out/2026-12-28/caption_burns.txt (the burn list, verbatim from caption_check.py --burns)
- the last 8 entries of ledger/captions.json (the ledger is current through 2026-12-27, No.146)
- runs/2026-09-09/copy.json (No.54, the deck this one updates: do not reuse its hook or close)

FORBIDDEN TONIGHT (from the burn list): opening move not QUOTE FIRST, COLD NUMBER, TIMELINE COLLAPSE,
LEDGER TALLY, CONTRADICTION or SCENE; structure not Q AND A, BRAID or THE FIELD YEAR; close not
PREDICTION; first four words not any in the burn list. A close named NEW: must be a name not already
in the burn list.

VOICE MODE (scripts/voice_mode.py pick --edition 2026-12-28): {"voice": false, "platforms": [],
"reason": "standard voice"}. House voice on every platform.

NUMBER FIRST (owner, December 6th, 2026). The caption's first line carries a hard number from the
claims in its first six words (a dollar amount, count, percent, date or measurement, digits or
spelled out), never a question and never who, what, why, how, where or which. Any opening move
still works if the number lands inside those six words. caption_check.py fails a caption that
doesn't, and the upload helper refuses it on LinkedIn, Facebook and TikTok. The same run also
writes instagram_caption into copy.json, at most 55 words, number first, with the deck's hashtags,
which is the Instagram manifest's title. No caption calls Alaska AI the best, the only, number one
or the most trusted. A bill or section number is a label, not a number ("964.2" doesn't count).

THE HONEST LINE (locked by the fact-checker and the showrunner; break none):
- It is a PROPOSED rule (filed December 28th, published December 29th). Never call it final, in
  effect or law.
- The SI and large language model sentences (C95, C96, C97) are in the rule's PREAMBLE. Write
  "DOE says in the proposal", never "the regulation says" or "the rule's text requires".
- SI is spelled out by DOE as "Super Intelligence" and is not defined. Never gloss SI as "artificial
  intelligence" as if DOE said so; if you explain it as AI, attribute the reading as ours.
- C95 is "may qualify" (an SI application built into control systems that directly performs or
  materially governs grid equipment). C97 is "would not be within scope MERELY because" it processes
  grid information. Keep both hedges. Never say LLMs are exempt outright.
- Comments are due "60 days after publication" (C100). NEVER print a calendar date for the deadline
  (February 27th was killed as arithmetic). No Federal Register page cite and no docket number. The
  webinar is January 27th, 2027 at 2 p.m. Eastern (C101): next calendar year, so the year stays.
- AEA's Alaska Intertie OPERATES at 138 kV (C109), about twice the 69 kV floor (C90). AEA also calls
  it a 345 kV line (C110), but never write "built for" or "designed for" 345 kV.
- The rule covers transactions initiated after August 26th (C93) and sets no requirements for gear
  acquired or installed before then (C94). Never imply existing Railbelt equipment must come out.
- No Alaska utility has said anything about this rule. Invent no reaction, no cost to ratepayers
  and no list of affected Alaska equipment. The local stake is the definition (Alaska is now named)
  and the Intertie's voltage.
- EO 14421's definition does not NAME Alaska (C91). Never say the order "left Alaska out" or
  "excluded" it.
- Penalties (C106) are a proposed section, "up to". Leave them out of the caption.
- The data center lines (C98, C99) are conditional: behind-the-meter backup is out only when it
  serves on-site needs and performs no grid function, and location alone decides nothing.
- Dates "December 29th", "August 26th", "September 9th", "January 27th, 2027". No year on this-year
  dates. Ordinal, month first.

House laws (caption_check.py hard fails): no em or en dashes, no colons (clock times excepted), no
semicolons, straight quotes, no emojis, "can't" never "cannot", never "gap", "gaps", "matters",
"pattern", "patterns", under 6.2 commas per 100 words, ordinal month-first dates, hook under 140
chars, 300 to 900 chars total, exactly the 3 canonical hashtags from brand.yaml as the final line,
no links, no sources, no credits, close on a real debatable question.

You are a leaf agent: never spawn agents. Your tools are Read only.

RETURN (as your final message, plain text, nothing else; the main session saves it verbatim to
out/2026-12-28/caption_room/director-<n>.md):
1. CAPTION, the full post copy including the hashtag line.
2. DECK_SUMMARY_LINE, one sentence that appears in the caption verbatim, describes what the slides
   show for a screen reader, and is neither the hook nor the closing question. Not the burned shape
   "The record runs from X through Y to Z", and no meta "make up the slides" close.
3. INSTAGRAM_CAPTION, at most 55 words before the hashtags, number first, the one fact a reader
   would repeat, then the 3 hashtags.
4. CAPTION_META, opening_move / structure / closing_move as named on the menus, hook_type in a few
   words, first 8 words.
5. CLAIMS USED, claim-id per sentence.

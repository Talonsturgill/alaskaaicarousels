# Brief, caption-critic, run 2026-12-27 (Carousel No.146), Phase 6 step 3

You judge the caption room's two candidates for the lead faa-part108-bvlos-oira (S13) with the drone
inspection grants (S14), deck "The Sheet Over the Land", 9 slides. You are a leaf agent: never spawn
agents. Your tools are Read only. Your final message is your JSON verdict and nothing else; the main
session saves it verbatim to
/home/user/alaskaaicarousels/out/2026-12-27/caption_room/critic-1.json
and the copywriter reads it from there, so it must parse as JSON on its own (no prose, no fences).

READ (all absolute paths):
- Candidate A: /home/user/alaskaaicarousels/out/2026-12-27/caption_room/director-1.md
  (QUOTE FIRST / Q AND A / PREDICTION; brief /home/user/alaskaaicarousels/out/2026-12-27/briefs/6-2-caption-director-1.md)
- Candidate B: /home/user/alaskaaicarousels/out/2026-12-27/caption_room/director-2.md
  (LETTER FRAME / COUNTDOWN / FORK; brief /home/user/alaskaaicarousels/out/2026-12-27/briefs/6-2-caption-director-2.md)
- The rules both directors wrote under, the burns included (No.145's COLD NUMBER / BRAID / WHO DECIDES
  are forbidden by hand because the ledger lacks No.145):
  /home/user/alaskaaicarousels/out/2026-12-27/briefs/ctx/caption_room_common.md
- /home/user/alaskaaicarousels/knowledge/CAPTION_CRAFT.md
- /home/user/alaskaaicarousels/ledger/captions.json (the last 12 entries) and
  /home/user/alaskaaicarousels/runs/2026-12-26/caption.txt (No.145, not yet in the ledger)
- /home/user/alaskaaicarousels/out/2026-12-27/caption_burns.txt
- /home/user/alaskaaicarousels/out/2026-12-27/claims.json (C01 to C25 only; check every fact against
  its claim's verbatim field and notes; nothing on the `killed` list)
- /home/user/alaskaaicarousels/out/2026-12-27/selection.md ("Locked notes for the room and copy")
- /home/user/alaskaaicarousels/out/2026-12-27/storyboard.md (deck header and each slide's COPY)
- /home/user/alaskaaicarousels/config/brand.yaml (copy rules, banned_words, banned_phrases; it has
  no canonical hashtag list, only `hashtags_exactly: 3`, niche over broad, so the directors' niche
  tags are allowed)

MACHINE LINT, already run by the phase runner (scripts/caption_check.py with --ledger
ledger/captions.json and each candidate's own --deck-summary). Both PASS with no fails and no warns:
- A: PASS, 865 chars, hook 105, 7 commas, 0.84 per 100 chars (budget 1.05), hashtags #BVLOS #Part108
  #AlaskaAviation, deck summary found verbatim. Report:
  /home/user/alaskaaicarousels/out/2026-12-27/caption_room/check-1/caption_report.json
- B: PASS, 866 chars, hook 86, 7 commas, 0.84 per 100 chars (budget 1.05), hashtags #Part108 #BVLOS
  #AlaskaAviation, deck summary found verbatim. Report:
  /home/user/alaskaaicarousels/out/2026-12-27/caption_room/check-2/caption_report.json
- Instagram captions, words before the hashtags: A 50, B 45 (cap 55). Both open on a number.
The lint passing settles the house-rule mechanics only. Your five bars (anti-template, furniture,
committed craft, true and specific, house rules) are yours to judge, hard. Check THE HONEST LINE in
the common brief word by word: nothing may call the rule final law or in effect, describe what OIRA
changed, present the 2025 proposal's figures as the final's, or say the grant names or omits Alaska.

ONE FIX MUST BE MECHANICAL. The copywriter carries the winner byte for byte and may only apply your
fix literally, so give any fix as exact text: `fix_find` is a string that occurs exactly once in the
winner's CAPTION section as saved, `fix_replace` its replacement. The result must still pass every
house rule (no colons, dashes or semicolons, under 900 chars, hook under 140, number in the first
six words, ordinal dates, no banned words, under 1.05 commas per 100 chars) and must keep the
winner's deck summary line verbatim unless your fix replaces that line, in which case return the new
line in `deck_summary`. The same for the Instagram caption (`ig_fix_find` / `ig_fix_replace`, or
empty strings). No fix needed: empty strings.

Return ONLY this JSON (the agent file's schema plus the fields above):
{ "winner": "A|B|neither",
  "verdicts": { "A": { "passes": true, "fails": [""] }, "B": { "passes": true, "fails": [""] } },
  "one_fix": "the single most important change to the winner, in words, or empty",
  "fix_find": "", "fix_replace": "",
  "ig_fix_find": "", "ig_fix_replace": "",
  "deck_summary": "the winner's deck summary line exactly as it will appear in the final caption",
  "caption_meta": { "opening_move": "", "structure": "", "closing_move": "", "hook_type": "", "first_8_words": "" },
  "if_neither": "the move and structure to reassign, with one sentence why, or empty" }

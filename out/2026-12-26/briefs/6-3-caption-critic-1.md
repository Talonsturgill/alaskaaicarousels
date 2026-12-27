# Brief, caption-critic, run 2026-12-26 (Carousel No.145), Phase 6 step 3

Lead: bsee-sems-ot-cyber-rule, deck "The Annunciator Ledger", 7 slides. Judge the caption room's two
candidates and return ONLY the JSON your agent file names, plus a `deck_summary` field holding the
winner's deck summary line verbatim. You are a leaf agent with Read only: never spawn agents.

CANDIDATES (each file holds caption, deck summary line, instagram_caption, caption_meta, claims used)
- A = /home/user/alaskaaicarousels/out/2026-12-26/caption_room/director-1.md
  (COLD NUMBER / COUNTDOWN / WHO DECIDES)
- B = /home/user/alaskaaicarousels/out/2026-12-26/caption_room/director-2.md
  (QUOTE FIRST / Q AND A / FORK)

READ (absolute paths under /home/user/alaskaaicarousels)
- out/2026-12-26/briefs/ctx/caption_room_common.md (the rules both directors wrote under: the
  honest line, NOT AI, "would", no year on the audit shares, forbidden moves tonight)
- knowledge/CAPTION_CRAFT.md (menus, banned furniture)
- out/2026-12-26/caption_burns.txt (burn list, verbatim from caption_check.py --burns)
- the last 12 entries of ledger/captions.json
- out/2026-12-26/claims.json, claims C09 to C23 only (read every note, C20 and C22 above all)
- out/2026-12-26/storyboard.md (what the 7 slides show, to check each deck summary line)
- config/brand.yaml (voice, banned_words, banned_phrases; it has `hashtags_exactly: 3` and NO
  canonical tag list, and the last ledger entries record none, so story-specific tags are fine)

MACHINE LINT, run by the phase runner before judging (reports in
out/2026-12-26/caption_room/lint/: caption_report-{1,2}.json, gate-{1,2}.txt, meta_and_words.txt)
- caption_check.py --ledger ledger/captions.json --deck-summary "<line>": A PASS (866 chars, hook
  103, 7 commas, 0.84 per 100 chars of 1.05 budget, 0 fails, 0 warns). B PASS (869 chars, hook 117,
  7 commas, 0.84 per 100, 0 fails, 0 warns). Both under the 900 ceiling by a narrow margin.
- caption_meta graded against the ledger windows (caption_check.caption_meta_hits): A PASS, B PASS.
  Note for the anti-template bar: FORK (B's close) shipped 2026-12-24 and 2026-12-16, two of the
  last six closes; it clears only the one-entry window.
- caption_gate.py linkedin: both exit 0, no blocks. Its one fix on both joins the opening lines so
  the first 250 characters read as one paragraph. On B that join pulls the first question, "What
  would operators have to do?", into the opening paragraph, so the Q AND A's first beat no longer
  stands on its own line as posted. Judge B's structure as it will actually post.
- caption_gate.py instagram on each instagram_caption: both exit 0. BUT the word count by
  caption_gate.caption_words (the 55-word Instagram cap, hashtags excluded) is A 47, B 57. B's
  Instagram caption is OVER the 55-word owner cap and must lose at least 2 words if B wins.
- style_lint.py (prose colons) on caption and instagram_caption: all four clean.
- C20 verbatim reads "only 27% ... in the past 3 years" with a lower-case "only". B quotes it with a
  capital "Only" at sentence start; decide whether that is an acceptable quotation.

WHAT TO RETURN
Your agent file's JSON (winner A|B|neither, verdicts, one_fix, if_neither) with `deck_summary` added.
If B wins, `one_fix` must cover the Instagram word count or name it as the one fix. The main session
saves your final message verbatim to out/2026-12-26/caption_room/critic.json.

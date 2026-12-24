# Caption-critic brief: run 2026-12-23 (carousel No.141), Phase 6 step 3

Repo: /home/user/alaskaaicarousels. You judge the caption room's two candidates for tonight's deck (lead: NOAA
AFSC deep learning seabed map of the Gulf of Alaska, featured December 22nd). Your agent file sets the five
bars and the JSON you return. Default is dissatisfaction.

## Candidates (A = candidate-1, B = candidate-2), saved verbatim from the directors
- A: /home/user/alaskaaicarousels/out/2026-12-23/captions/candidate-1.md (CONTRADICTION + INVERTED PYRAMID, close STAKE)
- B: /home/user/alaskaaicarousels/out/2026-12-23/captions/candidate-2.md (THE ABSURD DETAIL + ZOOM, close WHO DECIDES)
Each file holds the caption, its DECK SUMMARY LINE, META, CLAIMS map, an INSTAGRAM caption and a FIT note.

## Machine checks already run (do not redo; judge what the machine can't)
`caption_check.py --ledger ledger/captions.json --deck-summary "<line>"` on each caption as it would post:
- A: PASS, 881 chars, hook 118, no fails, no warns. Report: out/2026-12-23/captions/checks/candidate-1.report.json
- B: PASS, 880 chars, hook 103, no fails, no warns. Report: out/2026-12-23/captions/checks/candidate-2.report.json
Instagram captions: A 52 words, B 45 words (cap 55), both number first. Both sit near the 900 cap, so a fix you
ask for must not add length without cutting.

## Read, in this order
1. /home/user/alaskaaicarousels/knowledge/CAPTION_CRAFT.md (laws, banned furniture, menus)
2. /home/user/alaskaaicarousels/out/2026-12-23/briefs/inputs/caption_burns.txt (verbatim `caption_check.py --burns`:
   burned openings, structures, closes, every NEW: name, last twelve first-four-words)
3. /home/user/alaskaaicarousels/out/2026-12-23/briefs/inputs/captions_recent6.json (last six ledger entries); the
   full ledger is /home/user/alaskaaicarousels/ledger/captions.json if you need the last twelve shapes
4. /home/user/alaskaaicarousels/out/2026-12-23/claims.json, claims C01 to C10 only. Check every figure and its
   wording against the claim, value or verbatim field. KILLED, never printed: the five class substrate list, and
   the 18 to 200 kHz range attributed to NOAA (the range belongs to the study, C07; B prints it as "The study's
   full model heard 18 to 200 kHz", so rule on whether that attribution holds). "Gravel" is in no claim.
   Single-page facts are attributed softly. Precision is "about 94 percent" / "about 78 percent", the error
   "about 12 percent", the resolution "finer than 30 meters".
5. /home/user/alaskaaicarousels/out/2026-12-23/storyboard.md, the deck header and each slide's COPY (the deck
   argues: print the error on the map, trust sand and mud, treat a rock call as a lead). Flag any caption line
   that duplicates slide text verbatim, and check each deck summary line describes what the deck really holds.
6. /home/user/alaskaaicarousels/config/brand.yaml (voice, banned_words, banned_phrases, hashtags)

## Owner rules to hold both to
NUMBER FIRST (number in the first six words, never a question or who/what/why/how/where/which opener); no brand
claims; voice_mode is false (house voice everywhere); dates ordinal month first, year dropped; "can't" never
"cannot"; never "gap", "matters", "pattern"; no colons, semicolons, em or en dashes; the close a real, debatable
question that is not bolted on; the deck summary line is not the hook and not the question.

## Output (you have Read only)
Return ONLY your agent file's JSON, including the separate `deck_summary` field for the winner (verbatim as it
will appear in the caption after your fix) and your one fix written as exact replacement text. If you name
"neither", say which director to re-run and with what reassignment. The main session saves your reply
verbatim to /home/user/alaskaaicarousels/out/2026-12-23/captions/critic.md.

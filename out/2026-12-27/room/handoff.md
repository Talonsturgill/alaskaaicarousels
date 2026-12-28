# Handoff, 2026-12-27 deck Reel, SCRIPT stage done (velocity-producer, script)

## Done and locked (drafts, unsigned)
- out/2026-12-27/room/brief_draft.json: proposition, viewer, payoff_frame, mandatories, target_runtime_s 34,
  claims C01 to C15, C19 to C22 (quotes verbatim from claims.json `verbatim`), fact_check left empty for the signer.
- out/2026-12-27/room/beats_draft.json: six beats, links BUT, BUT, THEREFORE, THEREFORE, BUT (no AND THEN), payoff_frame.
- out/2026-12-27/narration.json: six lines, 90 words (16/13/14/17/13/17), pause_before_s 0.7 on the last line,
  hook_options 3, hook_who "Alaska's" (tokenizer keeps the possessive, so "Alaska" fails H3), hook_stake "clause",
  claims_per_line. No fact_check field (signer adds it). `reel_voice.py --lint ... --film` is clean.

## Narration as written
1. One hundred sixty five days in review, Alaska's clause in the federal drone rule is unknown.
2. But the White House finished reviewing the FAA drone rule December twenty second.
3. Still, the final text isn't published or in effect, so nobody can read it.
4. So we read the twenty twenty five draft, which said it could affect intrastate aviation in Alaska.
5. That's why the FAA asked if the rule should apply differently inside Alaska.
6. But drone grants have a date, governments, Tribal ones included, apply by February nineteenth, twenty twenty seven.

## Next
`director_room.py status 2026-12-27` prints: round `brief`, producer writes brief.json, fact-checker signs every claim,
`submit EDITION brief brief.json`. So: fact-checker signs brief_draft.json (fact_check.by, signed = all claim ids) and
narration.json (fact_check {by, lines_sha256, open_flags}); a runner submits brief then beats; a NEW build producer
does steps 3 onward (voice --measure, submit voice, plan).

## Open notes for the signer and build
- Line 1 "Alaska's clause in the federal drone rule" means the 2025 proposal's Alaska section (C09, C10); line 1 says
  it is unknown, line 4 names it as the draft's. Signer may prefer other wording; any change must keep "Alaska's"
  and "clause" in the first 9 words.
- Line 5 "That's why" follows the FAA's own "FAA, therefore, specifically requests comments" (C11).
- Line 6: the grants never mention Alaska; spoken stake is eligibility only (C22). Federal share, if on screen, is
  UP TO 50 percent unless waived (C20), request up to 75 percent (C21).
- Pace risk: 90 words; at 160 wpm that is about 33.8 s plus pauses, near the 35 s cap. If the measured take runs long,
  cut "final" from line 3 or "we read" from line 4; do not speed up.
- No pronunciations added (FAA in the house table is assumed; check it is read F A A at measure).
- Never touched out/2026-12-27/slides/.

## Gemini takes
0 of 18 spent for this post (none spent in this stage).

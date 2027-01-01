# Handoff, 2026-12-31 deck Reel, SCRIPT stage (velocity-producer-1)

## Done and locked (unsigned, awaiting the fact-checker)
- `out/2026-12-31/room/brief.json`: proposition, viewer, payoff_frame, mandatories, target_runtime_s 32,
  claims C35 C37 C41 C44 C48 C50 C23 C27 with source_url and verbatim quote. `fact_check` NOT written
  (the producer can't sign). NOT submitted: `submit brief` needs `fact_check {by, signed, open_flags: []}`.
- `out/2026-12-31/room/beats.json`: six beats, BUT, BUT, THEREFORE, BUT, THEREFORE. Submit after the brief.
- `out/2026-12-31/narration.json`: six lines, 92 words, lint `--film` clean. claims_by_line
  [C48],[C35],[C50],[C41,C44],[C23,C27],[C37]. hook_who "Fairbanks", hook_stake "data center" (both
  inside the first 13 syllables). pause_before_s 0.7 on the last line. No pronunciations added.
- lines_sha256 (scene_plan.sha_of): 80f34785669d7fb80694231c835c791d7855315280caee903fd5a734eaebcfcc
- Estimated read (5.2 syl/s, 0.4 s a comma, 0.3 s gaps, 0.7 s payoff pause): about 33.3 s, about 167 wpm.
  Under the 35 s cap by about 1.7 s; if the measure runs long, cut "so far" (line 2) first.

## Next step (`director_room.py status` prints)
producer writes brief.json ... fact-checker signs every claim, `submit 2026-12-31 brief brief.json`.
Order: fact-checker adds `fact_check` to brief.json and submits it; `submit 2026-12-31 beats beats.json`;
fact-checker adds `fact_check {by, lines_sha256, open_flags: []}` to narration.json; build producer starts at step 3.

## Notes for the fact-checker
- Line 1 follows C48's verbatim ("23 is support of the moratorium or against data centers"), OR kept whole.
  "Fairbanks data center comments" = the written public comments in the borough's staff presentation.
- Line 2 "only introduced it, in revised form on December seventeenth" = C35. No vote claimed.
- Line 3 follows C50 ("last updated in 2005, prior to growing demand from artificial intelligence"); "its plan" = the comprehensive plan.
- Line 4 = C44 end date with C41's title ("Moratorium On Land Use Permits For Large Scale Data Centers"); "would" because it is not adopted.
- Line 5 attributed to Raven Radio (C27 outlet "KCAW Raven Radio", "approved a year-long ban on first reading"); date from C27/C23. Never final, no tally.
- Line 6 = C37 ("Advance to January 14, 2027 for Public Hearing"), Assembly record.
- Not used: C38, C42/C43 thresholds, 50,000, five amendments, Hall, Petersburg, the governor.

## Gemini takes left
0 spent in this stage; 18 left for this post (carried takes in out/paid/carried/ untouched).

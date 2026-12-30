# Handoff, 2026-12-29-velocity-2 (Sitka Ordinance 2026-32), after the SCRIPT stage

## Done and locked
- Room: out/2026-12-29-velocity-2/room/ (init velocity, round cap 2 shown by status, deadline set at 10:10Z).
- brief.json submitted and signed (C01 to C17, fact_check by fact-checker 4.6-5-fact-checker-2), out/velocity/2026-12-29-velocity-2/brief.json.
- beats.json submitted (5 beats, BUT / THEREFORE / THEREFORE / BUT), with a picture note per beat and the safe-box check.
- narration.json written, `reel_voice.py --lint ... --film` clean, 82 words, lines 15/16/18/17/16, pause_before_s 0.7 on the last line,
  hook_who "homes", hook_stake "one hundred to three hundred homes", claims_by_line. lines sha_of 446525e1d756ed069b2896bcfa59f965be8807e0560a5d1dec57dc5b9bad1d47.
  Syllable estimate (calibrated on tonight's velocity-1 and -3 takes): about 29.1 s, about 170 wpm; "homes" starts near 2.3 s, "AI" near 5.9 s.
- sign_brief.md: the fact-checker's brief.

## Next step (`director_room.py status` prints)
Round voice: fact-checker signs narration.json (fact_check {by, lines_sha256, open_flags []}); then the BUILD producer voices it ONCE
(`deck_reel.py --film ... --measure --copy copy.json --out ...`) and `submit 2026-12-29-velocity-2 voice narration.json result.json`.

## Picture plan the build must carry (also in brief.json mandatories and beats.json)
- Captions ON in both cuts, burned spoken-word captions, synced and true to the voice.
- Every label, caption line, number and stamp inside the platform safe box in BOTH cuts (9:16 and the kit's square or 4:5); run the safe-box check on each cut; stamps inside their borders.
- NEVER run `director_room.py cut` to release a file the judge has not scored: every cut goes through the room's scoring.
- Map labels only from assets/geo/ak-gazetteer.json via scripts/geo_check.py (Sitka gnis 1414736); the map is code; unlike velocity-1: no transmission network art, no bus graph.
- Lessons from tonight's judged films: no bar lengths the claims don't give; figures at 35 percent of the frame or more with hands doing the word; nothing half empty.
- On screen numbers only those spoken (1 MW, 100 to 300, 12 months, Jan. 12) plus the Dec. 29 agenda card; 11 of 16 and 4 to 0 stay in captions.

## Open notes for the fact-checker
L0 drops "conservatively"/"high-demand" and says "draft law"; L1 "a rush to build" paraphrases "spurred rapid growth"; L2 "could" carries the hypothetical (no Sitka data center proposed);
L4 "the Assembly has the last word" and "January twelfth" (2027, spoken without year). Spoken copy never says took up, passed, voted or ban.

## Gemini takes
0 spent in this stage (reel_voice.spent: 0 for the post, 38 for the run); plan at most 11 for this film (5 lines = 5 takes).

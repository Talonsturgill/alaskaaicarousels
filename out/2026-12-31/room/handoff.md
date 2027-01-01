# Handoff, 2026-12-31 deck Reel, BUILD stage (velocity-producer-2), STOPPED at the voice lock

## Done
- Measured the signed six lines ONCE: `deck_reel.py --film --measure` (6 paid takes, booked under tag 2026-12-31).
  Output `out/2026-12-31/film/measure.json`; takes result `out/2026-12-31/film/takes_result.json`.
  Seconds 6.66, 5.06, 6.27, 5.24, 6.07, 5.23 (34.53 s of takes, length_s 36.58, 89 timing words).
- `submit 2026-12-31 voice out/2026-12-31/narration.json out/2026-12-31/film/takes_result.json` REFUSED:
  "A11: the takes read at 147 words a minute; the voice locks only at 160 to 185. Voice the lines again
  (reel_voice asks for about 170), never time-stretch". Per the brief, no re-voice was run.
- Room still at round `voice` (status `next` unchanged). Nothing else was written; slides/ and art untouched.
- Sheet correction: PRODUCER_KIT says L3 95 words applies to velocity, but `reel_voice.py --lint --film`
  enforces it on any lane (a 98-word draft failed it here).

## Why it read slow
Sulafat read 4.3 to 4.8 syllables a second; the lines carry 1.79 syllables a word (L1 135 wpm, L3 153,
L5 148). Cutting words doesn't help; the fix is fewer syllables per word and more short words.

## Proposed lines (need a new fact-checker signature; lint --film clean, 95 words)
File: `out/2026-12-31/film/narration_proposed.json` (pause_before_s last line 0.6, fact_check removed).
Lines 1, 2 unchanged (cached, free). Lines 3 to 6 new (4 paid takes).
1. Twenty-three of twenty-four written Fairbanks data center comments backed the moratorium or opposed data centers.
2. But so far the borough has only introduced it, in revised form on December seventeenth.
3. Still, the borough says its plan was last updated in two thousand five, before AI demand grew.  [C50]
4. So its pause on land use permits for large data centers would run through June thirtieth, twenty twenty-eight.  [C41, C44]
5. Yet Raven Radio says Sitka approved a year-long ban on first reading, on December twenty-ninth.  [C23, C27]
6. Then it is set for a public hearing at the Fairbanks assembly on January fourteenth.  [C37]
lines_sha256 of these: 9bbdba723e6681ccdd4d64a0f1c1afa27117c88b5d18678ec64721de8e5bdffe
Estimate: 163.7 wpm, length 34.97 s at 4.6 syl/s; 159.3 wpm at 4.4 syl/s (margin is thin; if the
orchestrator wants more margin, cut "land use" from line 4 or "written" is NOT cuttable per the brief).
Fact notes: line 3 "before AI demand grew" paraphrases C50 "prior to growing demand from artificial
intelligence" and adds C50's "2005"; line 4 "pause on land use permits" = C41's title; line 5 adds only a comma.

## Next
1. Fact-checker signs the proposed lines (brief `out/2026-12-31/briefs/6-6-fact-checker-pace-resign.md`),
   writing `fact_check {by, lines_sha256, open_flags: []}` into out/2026-12-31/narration.json.
2. A build producer re-measures once (same command, `--copy out/2026-12-31/copy.json --out out/2026-12-31/film/x`),
   rebuilds takes_result.json from the output ({ok, voice, takes[{line,file:null,seconds,model}]}), and
   `submit voice`; then the plan, preflight, stills, animatic, per `director_room.py status 2026-12-31`.
   No stills exist yet (no stills index).

## Gemini takes
This checkout: 6 spent for 2026-12-31 (12 left for the post). Velocity worktree: 21 spent
(velocity-1 7, -2 9, -3 5). Night total 27 of 60; the proposal costs 4 more (31).

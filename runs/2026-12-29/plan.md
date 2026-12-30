# Plan, run 2026-12-29 (carousel No.148)

Run date 2026-12-29 (Anchorage; firing woke 2026-12-30 06:05 UTC, 21:05 AKST, a Tuesday night).
run_guard: CLEAR (topics 147 entries, next No.148, last shipped 2026-12-28). Checkpoint restore:
fresh run (prune failed on a proxy 403, exits 0, run carries on). Effort: medium (CLAUDE_EFFORT,
matches settings). model_guard.py: passed clean (main session), nothing moved. Queued assignment:
none (prompts/NEXT_RUN.md absent). Weekly machine pass: not due (last 2026-12-27, 3 days ago, due at
7; 174 items queued, 0 repeat offenders). Bootstrap restored unpublished paid Gemini takes from the
2026-12-12 run into out/paid/carried/: reuse them before paying for new ones.

## Top 5 instincts (confidence >= 0.7), inject into every subagent brief

1. Regenerate generated blocks at the last render (0.99): a gate_status block pasted into a run
   record goes stale the moment another round runs.
2. AK.grainTile returns a data URL, not a canvas (0.99): use it as a repeating CSS background on a
   DOM div at overlay 0.05 to 0.12, never through createPattern (that throws and no PNG renders).
3. fitExtent fits the smaller dimension (0.99): a projection onto one axis sets its extent on that
   axis explicitly, never through a one pixel tall fitExtent box.
4. akengrave needs akcolor loaded first (0.99): load assets/js/akcolor.js before akengrave.js.
5. machine-qa-is-not-taste (0.99): never treat a machine_qa PASS as composition approval; the pixel
   critics judge composition, hierarchy and collision at full size and thumb size.

## Variety constraints (from ledger/artwork.json; forbidden this run)

- Hero structures (last 4): THE FIELD YEAR TIME-SLICE (144), THE ANNUNCIATOR LEDGER (145), THE
  SHEET OVER THE LAND (146), THE LINE ACROSS THE SHORT DAY (147).
- Atmospheres (last 3): NIGHT-SHIFT ISA-101 GREY (145), BERING SEA-SMOKE (146), THE SHORT DAY, BLUE
  HOUR TO STARLIGHT (147).
- Continuity devices (last 2): camera (146), palette-arc (147).
- Hook archetypes (last 3): THE SHARE OF A WHOLE, LIT (145), THE NAMED QUESTION (146), THE WORD
  WRITTEN IN (147).
- Palette families (last 3): HMI GREY AND SIGNAL OXIDE (145), SEA-SMOKE NAVY AND SNOW RELIEF, ONE
  GOLD TRIM (146), BLUE HOUR COBALT, LOW-SUN SNOW, ONE GOLD WORD (147).
- Type pairings (last 2): Instrument Serif + Archivo variable + JetBrains Mono furniture (146);
  Fraunces display + Space Grotesk support, JetBrains Mono on brand fixtures (147).

## Variance dials (provisional; Phase 5 may move them to fit the story, never back to 3/3/4)

Recent: 143 2/4/2, 144 4/3/5, 145 3/4/1, 146 5/2/3, 147 3/3/4.
This run: design_variance 2, visual_density 5, type_temperature 2. A restrained, dense, cool deck
after 147's warm mid one: one disciplined system carrying more verified specifics per frame (small
multiples, ledgers, counted marks), with cool neutral type.

## Seasonal Alaska context (for scouts)

- Holiday lull: December 24th to January 1st. Tuesday the 29th and Wednesday the 30th are working
  days; Thursday the 31st and Friday January 1st are thin. Lead freshness window (five days) opens
  December 24th; any story on or after December 15th. Year-end roundups are leads, never primary
  events.
- Legislature: the 35th Legislature convenes January 19th, 2027; prefiled bills release in early
  January (first prefile release usually the first or second Friday). AI bills and the bill
  tracker move then.
- Executive: the governor's FY2028 budget and capital list were released December 15th; the
  Legislature takes them up in January. The governor's AI promises page has its nightly check.
- Energy: deep winter Cook Inlet gas demand (cold snaps drive CINGSA withdrawals); FERC Cook Inlet
  LNG scoping comments due January 15th, 2027 (covered by No.143); DOE's bulk-power rule (No.147)
  comment window open, webinar January 27th.
- Fisheries: Bering Sea pollock A season and Gulf groundfish open January 20th; Bering Sea crab
  winter seasons; NPFMC meets in February.
- Dark and cold: just past the solstice; Utqiagvik in polar night until about January 22nd; aurora
  season; ice roads and North Slope winter exploration opening; Bering sea ice advancing.
- PFD 2027 applications open January 1st. Iditarod starts in March, Yukon Quest in February.
- Military: winter training at JBER, Eielson and Fort Wainwright.
- Federal: year-end Federal Register rush before January 1st; EO 14434 wording, so every federal AI
  query also runs "Super Intelligence".
- Recent decks already took: NMFS drone seal surveys (142), Cook Inlet LNG FERC scoping (143), UAF
  seismic permafrost paper (144), BSEE offshore OT cyber rule (145), FAA Part 108 and DIIG grants
  (146), DOE bulk-power rule names Alaska (147). The 30 day topic ledger binds.

## Lesson carried forward (for selection, Phase 4)

No.147's lead came late from velocity sweep 3 after selection sat at NO LEAD, and the three owed
velocity posts were not made that night. Scouts should sweep wide early (state agencies, UA,
utilities, tribal and Native corporation news, courts, borough assemblies) and not only the
Federal Register. Tonight's lead still needs a stake an Alaskan can name on the cover.

## STANDING WEAKNESS (trend_check.py --window 10, pasted verbatim)

```
TREND -- generated by scripts/trend_check.py over the last 10 scored run(s), 2026-12-15 to 2026-12-28.

REPEAT OFFENDERS (criterion, times it was the weakest, mean, last worked on)
  'worked' is a text match over ledger/upgrades.json prose, so it can UNDER-report:
  an upgrade that fixed a criterion without naming it reads as 'never'. Check before acting.
  weakest  3/10  mean 7.52   last 8.0    Artwork craft and genuine detail        worked 2026-12-27 (1 run(s) ago)
  weakest  2/10  mean 7.43   last 8.5    Legibility and platform fitness         worked never (never)  <-- STALE
  weakest  2/10  mean 7.7    last 7.5    Story arc and swipe momentum            worked 2026-07-30 (127 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.6    last 8.0    Insight density and factual weight      worked 2026-09-06 (95 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.65   last 8.0    Copy                                    worked 2026-09-29 (75 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.9    last 8.5    Alaska authenticity and local relevanc  worked 2026-12-26 (2 run(s) ago)

HARD FAILS (0 of 10 run(s) carried one)
  none in this window

DEFECT CLASSES THAT KEEP SHIPPING (present in the final machine_qa)
   4 run(s)  warns:top-loaded composition                          latest 2026-12-23
   4 run(s)  warns:busy art under text                             latest 2026-12-27
   4 run(s)  warns:ragged display line                             latest 2026-12-28
   3 run(s)  warns:outside safe zone                               latest 2026-12-27
   2 run(s)  warns:contact shadow                                  latest 2026-12-26
   2 run(s)  warns:axis census                                     latest 2026-12-27

SCORE, most recent runs
  12-17 9.16  12-22 8.01  12-23 8.56  12-24 8.08  12-25 8.57  12-26 8.13  12-27 8.82  12-28 8.89
```

## The ONE standing weakness this run attacks: story arc and swipe momentum

It was No.147's weakest criterion (7.5), it is 2 of 10 in the window, and it has not been worked on
since July 30th (127 runs). Legibility was attacked last night and rose to 8.5; artwork craft was
worked two nights ago. This run attacks the arc in the plan and the dossiers, not in repair:

1. Every frame pays one new verified fact. No frame recaps an earlier one (No.147's 07 list recapped
   04 and 05). The storyboard names, frame by frame, the one fact that is new on it.
2. Every frame is linked to the next by BUT or THEREFORE, written in storyboard.md, and the last
   line of each frame leaves an open question the next frame answers (edge-tease in words, not only
   in the art).
3. A keepable list or recap frame, if there is one, leads with its one new fact so it earns its
   swipe.
4. The turn (the frame where the story changes direction) is named in the storyboard and sits no
   later than frame 4 of 9.
5. Art craft holds its gains: the craft cycle, if owed, goes deep on the one flattest frame
   (No.145 and No.146 retros), and art changes stop one round before the cap so the shipped fix is
   read (No.147 retro).

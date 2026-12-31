# Plan, run 2026-12-30 (carousel No.149)

Run date 2026-12-30 (Anchorage; firing woke 2026-12-31 about 06:05 UTC, 21:05 AKST, a Wednesday
night). run_guard: CLEAR (topics 148 entries, next No.149, last shipped 2026-12-29). Checkpoint
restore: fresh run (prune failed on a proxy 403, exits 0, run carries on). Effort: medium
(CLAUDE_EFFORT, matches settings). model_guard.py: passed clean (main session). Queued assignment:
none (prompts/NEXT_RUN.md absent). Weekly machine pass: not due (last 2026-12-27, 4 days ago, due at
7; 176 items queued, 0 repeat offenders). Bootstrap: first try failed on a pip hash mismatch for
playwright 1.63.0 (a transient download, cleared by a `--no-cache-dir` reinstall), second run
clean. It restored unpublished paid Gemini takes from the 2026-12-12 run into out/paid/carried/:
reuse them before paying for new ones.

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

Under 0.7 but learned this week and on point tonight (context, not injected as instincts):
third-dem-map-deck-costs-variety (0.45), craft-cycle-fix-composition-not-texture (0.4),
last-fix-gets-a-reader (0.4), parallel-runners-own-render-dirs (0.5).

## Variety constraints (from ledger/artwork.json; forbidden this run)

- Hero structures (last 4): THE ANNUNCIATOR LEDGER (145), THE SHEET OVER THE LAND (146), THE LINE
  ACROSS THE SHORT DAY (147), THE HUNDRED WATERLINES (148).
- Atmospheres (last 3): BERING SEA-SMOKE (146), THE SHORT DAY, BLUE HOUR TO STARLIGHT (147),
  RAKING LIGHT ON AN ENGRAVED PLATE (148).
- Continuity devices (last 2): palette-arc (147), motif: the gold waterline (148).
- Hook archetypes (last 3): THE NAMED QUESTION (146), THE WORD WRITTEN IN (147), THE RATE ON A NEW
  BASE (148).
- Palette families (last 3): SEA-SMOKE NAVY AND SNOW RELIEF, ONE GOLD TRIM (146), BLUE HOUR COBALT,
  LOW-SUN SNOW, ONE GOLD WORD (147), ENGRAVER'S SILVER ON PLATE BLACK, ONE GOLD WATERLINE (148).
- Type pairings (last 2): Fraunces display + Space Grotesk support, JetBrains Mono on fixtures
  (147); Manrope variable + JetBrains Mono (148).
- STANDING VARIETY ORDER (No.148 scored Variety vs ledger 6): 146, 147 and 148 all shipped a navy
  or near-black ground, a DEM Alaska relief map and one gold accent line. Tonight breaks the medium
  and the palette, not only the hero name: no navy or plate-black ground, no DEM relief statewide
  map as the hero, no single gold accent line or word. A map may appear where the story needs one
  (geo_check binds), never as the deck's carrier.

## Variance dials (provisional; Phase 5 may move them to fit the story, never back to 2/5/2)

Recent: 144 4/3/5, 145 3/4/1, 146 5/2/3, 147 3/3/4, 148 2/5/2.
This run: design_variance 4, visual_density 2, type_temperature 4. After 148's restrained, dense,
cool plate: one bold, airy, warm deck, a big object or scene per frame with room around it, and
warm humanist type. A light ground is welcome.

## Seasonal Alaska context (for scouts)

- Holiday lull: December 24th to January 1st. Wednesday the 30th is a working day; Thursday the
  31st is thin and Friday January 1st is a holiday. Lead freshness window (five days) opens
  December 25th; any story on or after December 16th. Year-end roundups are leads, never primary
  events. The Federal Register publishes Wednesday the 30th and Thursday the 31st, not January 1st.
- January 1st effective dates: state and federal rules and statutes that take effect on the 1st
  (Alaska regulations, new fee years such as the observer fee covered by No.148) are dated events
  still ahead and can carry a lead with a concrete number.
- Legislature: the 35th Legislature convenes January 19th, 2027; prefiled bills release in early
  January (first prefile release usually the first or second Friday). AI bills and the bill
  tracker move then.
- Executive: the governor's FY2028 budget and capital list were released December 15th; the
  Legislature takes them up in January. The governor's AI promises page has its nightly check.
- Energy: deep winter Cook Inlet gas demand (cold snaps drive CINGSA withdrawals); FERC Cook Inlet
  LNG scoping comments due January 15th, 2027 (No.143); DOE's bulk-power rule (No.147) comment
  window open, webinar January 27th; CIPLink funding (No.140).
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
  (146), DOE bulk-power rule names Alaska (147), NMFS observer fee and EM AI review (148). The 30 day
  topic ledger binds.

## Lesson carried forward (for selection, Phase 4)

Two holiday nights in a row found thin landscapes (No.147's lead came late from velocity sweep 3;
No.148's velocity ladder replaced two of three posts). Scouts sweep wide early (state agencies, UA,
utilities, tribal and Native corporation news, courts, borough assemblies, school districts,
January 1st effective dates) and not only the Federal Register. Tonight's lead still needs a stake an
Alaskan can name on the cover.

## STANDING WEAKNESS (trend_check.py --window 10, pasted verbatim)

```
TREND -- generated by scripts/trend_check.py over the last 10 scored run(s), 2026-12-16 to 2026-12-29.

REPEAT OFFENDERS (criterion, times it was the weakest, mean, last worked on)
  'worked' is a text match over ledger/upgrades.json prose, so it can UNDER-report:
  an upgrade that fixed a criterion without naming it reads as 'never'. Check before acting.
  weakest  3/10  mean 7.52   last 7.5    Artwork craft and genuine detail        worked 2026-12-27 (2 run(s) ago)
  weakest  2/10  mean 7.38   last 7.5    Legibility and platform fitness         worked never (never)  <-- STALE
  weakest  2/10  mean 7.7    last 8.0    Story arc and swipe momentum            worked 2026-07-30 (128 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.6    last 8.0    Insight density and factual weight      worked 2026-09-06 (96 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.65   last 6.0    Variety vs ledger                       worked 2026-11-27 (22 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.8    last 8.0    Alaska authenticity and local relevanc  worked 2026-12-26 (3 run(s) ago)  <-- STALE

HARD FAILS (0 of 10 run(s) carried one)
  none in this window

DEFECT CLASSES THAT KEEP SHIPPING (present in the final machine_qa)
   5 run(s)  warns:ragged display line                             latest 2026-12-29
   3 run(s)  warns:busy art under text                             latest 2026-12-27
   3 run(s)  warns:top-loaded composition                          latest 2026-12-23
   2 run(s)  warns:contact shadow                                  latest 2026-12-26
   2 run(s)  warns:axis census                                     latest 2026-12-27
   2 run(s)  warns:tiny-text                                       latest 2026-12-23

SCORE, most recent runs
  12-22 8.01  12-23 8.56  12-24 8.08  12-25 8.57  12-26 8.13  12-27 8.82  12-28 8.89  12-29 8.53
```

## The ONE standing weakness this run attacks: artwork craft and genuine detail

It tops the window (weakest 3 of 10, mean 7.52) and sat at 7.5 again last night, where a craft
cycle that re-textured frames 6, 7, 8 and 3 bought no points. Last night's own weakest criterion,
Variety vs ledger 6, has the same root: three decks of navy DEM relief with a gold line. This run
attacks both in the plan and the dossiers, not in repair:

1. A new medium for the carrier. The hero is a real object, place or instrument from the story,
   drawn at true detail and true scale (its own parts, labels and materials from the sources), not
   a statewide DEM map and not a navy ground. The storyboard names the medium and why it is not
   146 to 148's.
2. Composition before texture. Every dossier names the frame's one focal mass, where it sits (no
   top-loaded frames, no empty half) and what fills the other half. A craft cycle, if owed, fixes
   composition first on the one flattest frame (craft-cycle-fix-composition-not-texture).
3. Genuine detail is counted. Each frame's dossier lists at least three specific, sourced visual
   details (a part number, a real place name, a measured size) the art draws, each tied to a claim
   id or a geo source.
4. Text sits on calm ground. No busy art under text (3 of 10 runs): every text block has a planned
   quiet field, and display lines are set by hand to avoid the ragged display line warn (5 of 10).
5. Art changes stop one round before the cap so the shipped fix is read (last-fix-gets-a-reader).
   Two art runners never share a render dir (parallel-runners-own-render-dirs).

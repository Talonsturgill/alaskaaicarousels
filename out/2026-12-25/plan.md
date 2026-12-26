# Run plan, 2026-12-25 (carousel No.144)

Scheduled night run, Christmas night in Anchorage (UTC date 2026-12-26). Run date is the Anchorage
date, 2026-12-25: `run_guard.py --run-date 2026-12-25` printed CLEAR and `runs/2026-12-25/` does not
exist. Last shipped run: 2026-12-24 (No.143).
Missed nights: NONE. `run_guard.py` on the UTC date listed "2026-12-25" as a missed night only because
it counts from the last shipped run up to the UTC date, and 2026-12-25 is tonight's own Anchorage
date. The older December holes (12-09, 12-11 to 12-14, 12-18 to 12-21) predate the last shipped runs
and were reported by those runs; nothing between 2026-12-24 and tonight is missing.
Effort in effect: medium (`CLAUDE_EFFORT=medium`, `.claude/settings.json` effortLevel medium, the
owner's December 9th model lock). Model guard: clean, nothing put back. No `prompts/NEXT_RUN.md`.
Checkpoint: `run_checkpoint.py restore 2026-12-25` printed "fresh run" (nothing restored).
`run_checkpoint.py prune` was refused (git push HTTP 403), the same as last night; the run carries on.
Bootstrap: complete; paid Gemini takes from carousels-2026-12-12T061454Z restored to
`out/paid/carried/` (REUSE before paying for new takes).
Weekly machine pass: not due (last pass 2026-12-24, due at 7 days; 0 repeat offenders queued).

Timing: tonight's velocity posts and the deck land in the December 26th windows.
`post_windows.py` and `human_pace.py` decide the slots as always.

## Ledgers and knowledge (paths, read by the agents that need them)

- Ledgers: `ledger/topics.json` (143 entries), `ledger/artwork.json`, `ledger/captions.json`,
  `ledger/instincts.json`, `ledger/upgrades.json`, `ledger/docket.json`.
- Knowledge: `knowledge/CAROUSEL_CRAFT.md`, `knowledge/DESIGN_DOCTRINE.md`,
  `knowledge/SLIDE_DOSSIER_SPEC.md`, `knowledge/TECHNIQUE_LIBRARY.md`, `knowledge/FIELD_NOTES.md`
  (newest lessons: the 2026-12-24 craft refresh, No.143 retro and weekly pass, at the file's end).
- Config: `config/brand.yaml`, `config/sources.yaml`, `config/scoring_rubric.yaml`.

carousel_no = 143 entries in topics.json + 1 = 144.

## 30-day dedupe window (since 2026-11-25), stories already told

No.124 Alaska Railroad / AIDEA Houston; No.125 FNSB planning commission; No.126 USFWS IHA; No.127
NMFS 2027 observer ADP; No.128 Alaska stroke-triage AI; No.129 DEED / Insight Public Sector checkbook;
No.130 H.R. 2347 cleared Congress; No.131 Troopers / Closure Intelligence; No.132 Chugach Beluga River
Unit to Hilcorp; No.133 DOH RFP 2026-1600-0073; No.134 H.R. 2347 signed, sec. 2117; No.135 DOT&PF RFI
2527H198; No.136 PSMFC EM update to NPFMC; No.137 RCA U-26-030 Chugach LNG; No.138 AIDEA G26-17
Houston withdrawal; No.139 JBER Herrera sentencing; No.140 Cook Inlet Powerlink / FY2028 capital
list; No.141 NOAA AFSC deep learning seabed sonar; No.142 NMFS Hilcorp ringed seal ITR (drone
surveys); No.143 FERC scoping notice, Cook Inlet LNG Project (PF26-11).

No.143's retro flagged that its lead carried no AI or data center claim. Tonight's lead should carry
a real AI, data or computing stake on its own facts, not only an energy adjacency.

## Top 5 instincts (confidence >= 0.7), inject into every subagent brief

1. Never treat a machine_qa PASS as composition approval; the pixel critics judge composition,
   hierarchy and collision at full size and thumb size.
2. A generated block pasted into a run record goes stale the moment another round runs: regenerate
   gate_status lines at the LAST render, never hand-write them.
3. AK.grainTile returns a data URL, not a canvas: grain is a DOM layer (repeating CSS background,
   overlay, opacity 0.05 to 0.12) over the graded art canvas, never a createPattern canvas fill.
4. Load assets/js/akcolor.js before akengrave.js, always (AKC is not defined otherwise).
5. d3 fitExtent preserves aspect: a projection onto one axis fits normally, then remaps that axis
   explicitly.

## Variety constraints (hard, from ledger/artwork.json)

Forbidden hero structures (last 4): THE CORRECTED CHART (140), THE SCALE DESCENT (141),
THE CRANE SHOT ON ONE ROAD (142), THE STUDY MODEL ON A SECTION PLINTH (143).
Forbidden atmospheres (last 3): the ping pool (141), spring glare (142), the model room, one raking
north lamp (143).
Forbidden continuity devices (last 2): the gold-topped marker stake, long shadow from one sun and one
crane move (142); the route rail engraved on the plinth edge, the steel to white material arc and the
01 to 09 camera bookend (143).
Forbidden hook archetypes (last 3): THE ERROR BAR FIRST (141), THE ALTITUDE FIRST (142),
THE COUNT OF A THING NOT BUILT (143).
Forbidden palette families (last 3): SEDIMENT UNDER SOUND (141), SNOWBLIND AND SHADOW BLUE (142),
STUDY WHITE ON INLET SLATE (143).
Forbidden type pairings (last 2): Fraunces (opsz 144, wght 560, SOFT 0) + Space Grotesk 500 +
JetBrains Mono 500 (142); Archivo variable display at wdth 112 + JetBrains Mono 500, no serif (143).
By habit: JetBrains Mono has carried the mono line on every one of the last four decks, and three of
the last four were dark grounds (141, 143 dark; 142 light snow; 140 light paper), so a different mono
voice or no mono, and either ground, read as variety.

## Variance dials (recent: 143 2/4/2, 142 4/2/4, 141 3/2/3, 140 5/3/4)

design_variance 4, visual_density 3, type_temperature 5. A bold structure after No.143's calm one, a
mid-density frame that still fills every third (below), and the warmest type of the fortnight
(type_temperature 5 has not run in the last four; the last two cool decks read clinical).

## Seasonal Alaska context (for scouts)

Christmas Day night, four days past the winter solstice: about five and a half hours of light in
Anchorage, polar night in Utqiagvik until late January. State and federal offices were closed
December 25th (a Friday) and December 26th is a Saturday, so nothing new publishes from state or
federal offices until Monday the 28th. Look for notices, RFPs, intents to award, checkbook entries,
court filings and Federal Register items dated December 21st to 24th, plus
year-end federal actions (agency AI use-case inventories, DOE, NOAA, DoD, FAA drone and BVLOS items).
Go deep on primary sources, not wide on news: the last two nights found every beat thin. The 35th
Legislature convenes in mid-January 2027 (verify the date before citing it), with prefiled bills
released in early January; the new administration's first weeks and the governor's FY2028 budget and
capital list (December 15th) are live. Cook Inlet gas at winter peak demand. Bering Sea pollock A
season opens January 20th; NPFMC meets in February. Military winter training at JBER, Eielson and
JPARC. University of Alaska between semesters. Year-end "AI in Alaska 2026" retrospectives are not a
lead on their own: a lead needs a dated primary event within 5 days.

## Standing weakness (scripts/trend_check.py --window 10)

```
TREND -- generated by scripts/trend_check.py over the last 10 scored run(s), 2026-12-06 to 2026-12-24.

REPEAT OFFENDERS (criterion, times it was the weakest, mean, last worked on)
  'worked' is a text match over ledger/upgrades.json prose, so it can UNDER-report:
  an upgrade that fixed a criterion without naming it reads as 'never'. Check before acting.
  weakest  4/10  mean 7.24   last 7.0    Artwork craft and genuine detail        worked 2026-11-11 (31 run(s) ago)  <-- STALE
  weakest  2/10  mean 7.38   last 7.0    Legibility and platform fitness         worked never (never)  <-- STALE
  weakest  2/10  mean 7.6    last 7.0    Story arc and swipe momentum            worked 2026-07-30 (123 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.6    last 7.0    Copy                                    worked 2026-09-29 (71 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.85   last 7.0    Alaska authenticity and local relevanc  worked 2026-11-02 (40 run(s) ago)  <-- STALE

HARD FAILS (0 of 10 run(s) carried one)
  none in this window

DEFECT CLASSES THAT KEEP SHIPPING (present in the final machine_qa)
   5 run(s)  warns:top-loaded composition                          latest 2026-12-23
   3 run(s)  warns:ragged display line                             latest 2026-12-23
   3 run(s)  warns:busy art under text                             latest 2026-12-17
   2 run(s)  warns:contact shadow                                  latest 2026-12-16
   2 run(s)  warns:the ground ends inside the picture              latest 2026-12-22
   2 run(s)  warns:tiny-text                                       latest 2026-12-23

SCORE, most recent runs
  12-08 8.03  12-10 8.37  12-15 8.71  12-16 8.38  12-17 9.16  12-22 8.01  12-23 8.56  12-24 8.08
```

THE ONE WEAKNESS THIS RUN ATTACKS: artwork craft, now the weakest criterion in 4 of the last 10 runs
(up from 3) and No.143's art held at 7 through three scoring rounds. The two latest causes, both in
FIELD_NOTES: a named engineering object built as box geometry first and only reaching its real type
by round 3 (No.143 slide 04's anchor), and repairs no critic ever saw because the review room hit its
cost cap after pixel round 1 on December 22nd, 23rd and 24th. How, tonight:
1. FIRST BUILD IS THE REAL THING. Every Phase 5 dossier names the largest object on each frame by its
   real make or type and lists the real parts it must show (from a fetched reference), and Phase 7
   builds that form on the first pass. A primitive stand-in never renders.
2. GROUND AND THIRDS. Every object that meets the ground uses AKT.contactShadow (shipped in the
   December 24th weekly pass) or a tight multiply contact gradient, base flush with the ground line;
   every dossier states by y range what fills each third of the frame, with a dead lower third filled
   by overlapping near elements, not one big prop (top-loaded composition is still the most repeated
   defect class, 5 runs).
3. SELF-CHECK BEFORE EVERY RE-SCORE. Because the cap keeps arriving after pixel round 1, the build
   looks at every repaired frame at full size and at 432 px before any re-score (No.143 instinct),
   and the first draft is written to pass on its own.
The storyboard's `## CRAFT PLAN` lists these three checks per frame. The 28 px type floor stays.

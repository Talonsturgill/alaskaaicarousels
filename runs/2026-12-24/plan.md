# Run plan, 2026-12-24 (carousel No.143)

Scheduled night run, fired 2026-12-25 06:02 UTC (Christmas Eve, about 9 p.m. Anchorage). Run date is
the Anchorage date, 2026-12-24: `run_guard.py --run-date 2026-12-24` printed CLEAR and
`runs/2026-12-24/` does not exist. The owner's extra daytime run this morning began under this date
and was re-dated to 2026-12-22 (shipped as No.142, PR #722) precisely to leave tonight's slot free.
Effort in effect: medium (`CLAUDE_EFFORT=medium`, the repo setting).
Model guard: "every agent runs on Opus 5.5 medium", exit 0, nothing put back. `.claude/settings.json`
effortLevel medium, CLAUDE_CODE_SUBAGENT_MODEL claude-opus-5-5 with FORCE on (no top-level model key).
No `prompts/NEXT_RUN.md` queued.

CHECKPOINT WARNING. `run_checkpoint.py restore 2026-12-24` brought back 564 files from
`claude/checkpoint-2026-12-24`. They are the MORNING run's work from before it was re-dated (its
research, claims and a selection of the NMFS Hilcorp ringed seal rule, which then shipped as No.142).
Resuming from them would repeat No.142, so they were moved aside, unread as inputs, to
`out/stale-checkpoint-2026-12-24-morning/`. This is a fresh run from Phase 0. The checkpoint branch
still holds those stale files (prune and branch pushes were refused with HTTP 403), so a re-fire's
restore could bring stale files back where tonight's run has not yet written one: check any restored
file's date and carousel_no (No.142 means stale) before using it.
Bootstrap: complete; paid Gemini takes from carousels-2026-12-12T061454Z restored to
`out/paid/carried/` (REUSE before paying for new takes).

Timing: tonight's velocity posts and the deck land in Christmas Day windows (December 25th).
`post_windows.py` and `human_pace.py` decide the slots as always.

## Ledgers and knowledge (paths, read by the agents that need them)

- Ledgers: `ledger/topics.json` (142 entries), `ledger/artwork.json`, `ledger/captions.json`,
  `ledger/instincts.json`, `ledger/upgrades.json`, `ledger/docket.json`.
- Knowledge: `knowledge/CAROUSEL_CRAFT.md`, `knowledge/DESIGN_DOCTRINE.md`,
  `knowledge/SLIDE_DOSSIER_SPEC.md`, `knowledge/TECHNIQUE_LIBRARY.md`, `knowledge/FIELD_NOTES.md`.
- Config: `config/brand.yaml`, `config/sources.yaml`, `config/scoring_rubric.yaml`.

carousel_no = 142 entries in topics.json + 1 = 143.

## 30-day dedupe window (since 2026-11-24), stories already told

No.123 Petersburg moratorium update; No.124 Alaska Railroad / AIDEA Houston; No.125 FNSB planning
commission; No.126 USFWS IHA; No.127 NMFS 2027 observer ADP; No.128 Alaska stroke-triage AI;
No.129 DEED / Insight Public Sector checkbook; No.130 H.R. 2347 cleared Congress; No.131 Troopers /
Closure Intelligence; No.132 Chugach Beluga River Unit to Hilcorp; No.133 DOH RFP 2026-1600-0073;
No.134 H.R. 2347 signed, sec. 2117; No.135 DOT&PF RFI 2527H198; No.136 PSMFC EM update to NPFMC;
No.137 RCA docket U-26-030 Chugach LNG; No.138 AIDEA G26-17 Houston withdrawal; No.139 JBER Herrera
sentencing; No.140 Cook Inlet Powerlink match / FY2028 capital list; No.141 NOAA AFSC deep learning
seabed sonar (Gulf of Alaska); No.142 NMFS final rule FR Doc. 2026-26056, Hilcorp ringed seal ITR
with drone-assisted surveys (shipped this morning under 2026-12-22).

Already worked today by the morning run and NOT a lead tonight without a new development: ProPublica
GCI part two (dedupe LIKELY DUPLICATE No.72/No.101), Petersburg Ord. 2026-24A (velocity pool),
agency_watch candidates (empty this morning). RCA comments on U-26-030 / U-26-031 closed December
23rd; CIPLink prequalification answers were due December 22nd: either only as an explicit UPDATE.

## Top 5 instincts (confidence >= 0.7), inject into every subagent brief

1. Apply grain as a small repeating tile (AK.grainTile), never a full-frame feTurbulence rect.
2. Never treat a machine_qa PASS as composition approval; the pixel critics judge composition,
   hierarchy and collision at full size and thumb size.
3. Before rendering, sanity-check long serif/body copy line counts against any fixed-position labels,
   bars or plates; DOM text overlaps pass machine QA but fail the eye.
4. A generated block pasted into a run record goes stale the moment another round runs: regenerate
   gate_status lines at the LAST render, never hand-write them.
5. A constraint you cannot point at is a constraint you invented: there is no context, token or
   remaining-budget gate in this routine.

## Variety constraints (hard, from ledger/artwork.json)

Forbidden hero structures (last 4): THE SUSPENDED LEAF (139), THE CORRECTED CHART (140),
THE SCALE DESCENT (141), THE CRANE SHOT ON ONE ROAD (142).
Forbidden atmospheres (last 3): chart-table daylight (140), the ping pool (141), spring glare (142).
Forbidden continuity devices (last 2): the gold 30 m cell growing at true scale with next-frame
footprints (141); the gold-topped marker stake, long shadow from one sun and one crane move (142).
Forbidden hook archetypes (last 3): THE MEASURED HOLE (140), THE ERROR BAR FIRST (141),
THE ALTITUDE FIRST (142).
Forbidden palette families (last 3): FOUR PLATES ON CHART BUFF (140), SEDIMENT UNDER SOUND (141),
SNOWBLIND AND SHADOW BLUE (142).
Forbidden type pairings (last 2): Fraunces (SOFT 60) + Archivo (wdth 92) + JetBrains Mono 500 (141);
Fraunces (opsz 144, wght 560, SOFT 0) + Space Grotesk 500 + JetBrains Mono 500 (142).
By habit: Fraunces displayed on 139, 141 and 142, so a non-Fraunces display face reads as variety;
No.142 was a light snow ground after mostly dark ones, so either ground is open.

## Variance dials (recent: 142 4/2/4, 141 3/2/3, 140 5/3/4, 139 2/2/2)

design_variance 2, visual_density 4, type_temperature 2. A calm, disciplined structure after two
bold ones, a FULL frame (density 4, the first above 3 in five decks) because tonight attacks dead
zones and top-loading (below), and cool type after two warm 4s.

## Seasonal Alaska context (for scouts)

Christmas Eve night, three days past the winter solstice: about 5h29m of light in Anchorage, polar
night in Utqiagvik until about January 22nd. The thinnest news night of the year: state offices
closed December 25th, so look for notices, RFPs, intents to award, checkbook entries and court
filings dated December 22nd to 24th, year-end federal actions (Federal Register, agency AI use-case
inventories, DOE, NOAA, DoD), and anything that publishes on the 24th itself. The morning run found
every beat thin and only two lead-eligible items, both now spent, so scouts should go deep on primary
sources rather than wide on news. The 35th Legislature convenes January 19th, 2027, with prefiling in
early January; the governor's FY2028 budget and capital list came out December 15th. Cook Inlet gas at
winter peak demand. Bering Sea pollock A season opens January 20th; NPFMC meets in February.
Military winter training at JBER, Eielson and JPARC. University of Alaska between semesters.

## Standing weakness (scripts/trend_check.py --window 10)

```
TREND -- generated by scripts/trend_check.py over the last 10 scored run(s), 2026-12-05 to 2026-12-23.

REPEAT OFFENDERS (criterion, times it was the weakest, mean, last worked on)
  'worked' is a text match over ledger/upgrades.json prose, so it can UNDER-report:
  an upgrade that fixed a criterion without naming it reads as 'never'. Check before acting.
  weakest  3/10  mean 7.29   last 7.5    Artwork craft and genuine detail        worked 2026-11-11 (30 run(s) ago)  <-- STALE
  weakest  2/10  mean 7.38   last 7.0    Legibility and platform fitness         worked never (never)  <-- STALE
  weakest  2/10  mean 7.65   last 7.5    Story arc and swipe momentum            worked 2026-07-30 (122 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.55   last 7.5    Variety vs ledger                       worked 2026-11-27 (16 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.65   last 8.5    Copy                                    worked 2026-09-29 (70 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.85   last 8.0    Alaska authenticity and local relevanc  worked 2026-11-02 (39 run(s) ago)  <-- STALE

HARD FAILS (0 of 10 run(s) carried one)
  none in this window

DEFECT CLASSES THAT KEEP SHIPPING (present in the final machine_qa)
   5 run(s)  warns:top-loaded composition                          latest 2026-12-23
   4 run(s)  warns:busy art under text                             latest 2026-12-17
   3 run(s)  warns:tiny-text                                       latest 2026-12-23
   3 run(s)  warns:ragged display line                             latest 2026-12-23
   2 run(s)  warns:outside safe zone                               latest 2026-12-15
   2 run(s)  warns:art touching glyphs                             latest 2026-12-23

SCORE, most recent runs
  12-07 8.35  12-08 8.03  12-10 8.37  12-15 8.71  12-16 8.38  12-17 9.16  12-22 8.01  12-23 8.56
```

THE ONE WEAKNESS THIS RUN ATTACKS: artwork craft, through its most repeated symptom, the dead and
top-loaded frame. Artwork craft is the most frequent weakest criterion (3 of 10) and was No.142's
weakest (8.01 total): the scorer named a defocused empty bottom third on 01, an empty top 45 percent
on 06, a dead bottom 25 percent on 08, a floating object with no contact shadow, and a hero object
(the drone) that read as a generic default rather than the real thing. Top-loaded composition is now
the most repeated defect class (5 runs). How: every Phase 5 dossier names, per frame, what fills each
third of the frame by stated y ranges (no third left as empty ground or sky), seats every object on
the ground with a contact shadow, and models the largest named object from a real reference (the
actual make, its real parts) instead of a generic shape. The storyboard's CRAFT PLAN lists those
three checks per frame, and Phase 8 treats a top-loaded or empty-third WARN as a fix, not a ship-past.
The 28px type floor from No.142's plan stays (tiny-text and ragged display lines still ship).

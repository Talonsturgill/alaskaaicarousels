# Run plan, 2026-12-24 (carousel No.142)

EXTRA DAYTIME RUN. The owner fired this run by hand on the morning of December 24th (about 10 a.m.
Anchorage), outside the usual night schedule, on holiday double usage. The regular night run for
2026-12-23 already shipped No.141. The owner said any "already ran today" or schedule guard is to be
passed, not obeyed. None has fired so far: `run_guard.py` printed CLEAR for 2026-12-24, so the run
date is 2026-12-24 and `runs/2026-12-22/` does not exist. Effort in effect: medium
(`CLAUDE_EFFORT=medium`, the repo setting; noted for the Gmail editor notes).
Model guard: ran clean before this step. No `prompts/NEXT_RUN.md` queued.
Checkpoint restore: fresh run. Checkpoint prune: push refused (HTTP 403), carried on.
Bootstrap: complete; paid Gemini takes from carousels-2026-12-12T061454Z restored to
`out/paid/carried/` (REUSE before paying for new takes).

Timing note for later phases: this run's velocity posts and the deck land in daytime windows on
December 24th and 25th (Christmas Eve and Day), so `post_windows.py` and `human_pace.py` decide the
slots as always; the run does not hold posts for the night.

## Ledgers and knowledge (paths, read by the agents that need them)

- Ledgers: `ledger/topics.json` (141 entries), `ledger/artwork.json`, `ledger/captions.json`,
  `ledger/instincts.json`, `ledger/upgrades.json`, `ledger/docket.json`.
- Knowledge: `knowledge/CAROUSEL_CRAFT.md`, `knowledge/DESIGN_DOCTRINE.md`,
  `knowledge/SLIDE_DOSSIER_SPEC.md`, `knowledge/TECHNIQUE_LIBRARY.md`, `knowledge/FIELD_NOTES.md`.
- Config: `config/brand.yaml`, `config/sources.yaml`, `config/scoring_rubric.yaml`.

## 30-day dedupe window (since 2026-11-24), stories already told

No.123 Petersburg moratorium update; No.124 Alaska Railroad / AIDEA Houston; No.125 FNSB planning
commission; No.126 USFWS IHA; No.127 NMFS 2027 observer ADP; No.128 Alaska stroke-triage AI;
No.129 DEED / Insight Public Sector checkbook; No.130 H.R. 2347 cleared Congress; No.131 Troopers /
Closure Intelligence; No.132 Chugach Beluga River Unit to Hilcorp; No.133 DOH RFP 2026-1600-0073;
No.134 H.R. 2347 signed, sec. 2117; No.135 DOT&PF RFI 2527H198; No.136 PSMFC EM update to NPFMC;
No.137 RCA docket U-26-030 Chugach LNG; No.138 AIDEA G26-17 Houston withdrawal; No.139 JBER Herrera
sentencing; No.140 Cook Inlet Powerlink match / FY2028 capital list; No.141 NOAA AFSC deep learning
seabed sonar (Gulf of Alaska, December 22nd feature).

Note: RCA comments on U-26-030 / U-26-031 closed December 23rd at 5 p.m., and CIPLink cable
prequalification answers were due December 22nd. Either is a story only as an explicit UPDATE with
a material new development.

## Top 5 instincts (confidence >= 0.7), inject into every subagent brief

1. A generated block pasted into a run record goes stale the moment another round runs: regenerate
   gate_status lines at the LAST render, never hand-write them.
2. AK.grainTile returns a data URL, not a canvas: grain is a DOM layer (CSS background, overlay,
   opacity 0.05 to 0.12) over the art canvas, never a createPattern fill.
3. d3 fitExtent preserves aspect: a one-axis projection fits normally, then remaps that axis.
4. assets/js/akengrave.js needs akcolor.js loaded before it, always.
5. A machine_qa PASS is not composition approval: pixel critics judge composition, hierarchy and
   collision at full size and thumb size.

## Variety constraints (hard, from ledger/artwork.json)

Forbidden hero structures (last 4): THE LIFTED PARCEL (138), THE SUSPENDED LEAF (139),
THE CORRECTED CHART (140), THE SCALE DESCENT (141).
Forbidden atmospheres (last 3): cold transmitted light (139), chart-table daylight (140),
the ping pool (141).
Forbidden continuity devices (last 2): camera over one chart plus edge-tease with locator inset
(140); the gold 30 m cell growing at true scale with next-frame footprints (141).
Forbidden hook archetypes (last 3): THE SENTENCE AND ITS RAW MATERIAL (139), THE MEASURED HOLE
(140), THE ERROR BAR FIRST (141).
Forbidden palette families (last 3): NIGHT VELLUM (139), FOUR PLATES ON CHART BUFF (140),
SEDIMENT UNDER SOUND (141).
Forbidden type pairings (last 2): Instrument Serif + Bricolage Grotesque + JetBrains Mono 400 (140);
Fraunces (SOFT 60) + Archivo (wdth 92) + JetBrains Mono 500 (141).

Also avoid by habit: four of the last five decks were dark grounds; a light or daylight ground is
open and would read as variety.

## Variance dials (recent: 4/3/2, 2/2/2, 5/3/4, 3/2/3)

design_variance 4, visual_density 2, type_temperature 4. A bold structure after a middle 3, a
sparse frame because tonight attacks legibility (below), and a warm type temperature after the 3.

## Seasonal Alaska context (for scouts)

Christmas Eve, three days past the winter solstice: about 5h29m of light in Anchorage and polar
night in Utqiagvik until about January 22nd. A very thin news cycle: state offices close for the
December 25th holiday, so look for notices, RFPs, intents to award and checkbook entries posted
before the break, year-end federal actions (NDAA follow-through, agency AI use-case inventories,
DOE and NOAA notices), and court filings dated December 22nd to 24th. The 35th Legislature's first
session convenes January 19th, 2027, with bill prefiling in early January; the governor's FY2028
budget and capital list came out December 15th. Cook Inlet gas at winter peak demand (gas watch
shows restrictions active). Bering Sea pollock A season opens January 20th; NPFMC next meets in
February. Iditarod is in March. Military: winter training at JBER, Eielson and JPARC. PFD already
paid in October. University of Alaska is between semesters.

## Standing weakness (scripts/trend_check.py --window 10)

```
TREND -- generated by scripts/trend_check.py over the last 10 scored run(s), 2026-12-04 to 2026-12-23.

REPEAT OFFENDERS (criterion, times it was the weakest, mean, last worked on)
  'worked' is a text match over ledger/upgrades.json prose, so it can UNDER-report:
  an upgrade that fixed a criterion without naming it reads as 'never'. Check before acting.
  weakest  3/10  mean 7.37   last 7.5    Artwork craft and genuine detail        worked 2026-11-11 (29 run(s) ago)  <-- STALE
  weakest  2/10  mean 7.58   last 7.0    Legibility and platform fitness         worked never (never)  <-- STALE
  weakest  2/10  mean 7.7    last 7.5    Story arc and swipe momentum            worked 2026-07-30 (121 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.5    last 7.5    Variety vs ledger                       worked 2026-11-27 (15 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.75   last 8.5    Copy                                    worked 2026-09-29 (69 run(s) ago)  <-- STALE
  weakest  1/10  mean 7.9    last 8.0    Alaska authenticity and local relevanc  worked 2026-11-02 (38 run(s) ago)  <-- STALE

HARD FAILS (0 of 10 run(s) carried one)
  none in this window

DEFECT CLASSES THAT KEEP SHIPPING (present in the final machine_qa)
   5 run(s)  warns:busy art under text                             latest 2026-12-17
   4 run(s)  warns:top-loaded composition                          latest 2026-12-23
   3 run(s)  warns:outside safe zone                               latest 2026-12-15
   3 run(s)  warns:tiny-text                                       latest 2026-12-23
   2 run(s)  warns:ink law                                         latest 2026-12-23
   2 run(s)  warns:art touching glyphs                             latest 2026-12-23

SCORE, most recent runs
  12-06 8.58  12-07 8.35  12-08 8.03  12-10 8.37  12-15 8.71  12-16 8.38  12-17 9.16  12-23 8.56
```

THE ONE WEAKNESS THIS RUN ATTACKS: legibility and platform fitness. It was No.141's weakest
criterion (7.0), it has never been the subject of an upgrade, and three of the classes still
shipping are legibility defects: tiny-text (No.141 shipped map labels at 18px and 22px),
top-loaded composition (4 runs, latest No.141) and outside safe zone. How: every Phase 5 dossier
sets a type floor of 28px for any reader-facing string, map labels included (only a string marked
`data-decorative` with a stated reason may go below 24px), places each frame's text mass in the
middle or lower two thirds by stated y coordinates so no frame is top-loaded, and states each
block's quiet field so busy art never sits under text. The storyboard checks every frame at thumb
size (the 1080 frame read at about 360px wide) before code is written. Phase 8 treats a tiny-text,
top-loaded or safe-zone WARN as a fix, not a ship-past.

## RE-DATED

Owner, December 24th: the extra run must not block tonight's run. Run date is 2026-12-22 (an open slot). Deck only: no velocity, roundup or agency lane.

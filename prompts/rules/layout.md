# Where everything in this repository lives

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

## Layout

- `prompts/` — routine_instructions.md (master prompt) + ROUTINE_PROMPT.txt
  (trigger pointer) + NEXT_RUN.md when a story is queued for the next run
  (Phase 0 step 0 reads it, the ship step archives it into runs/).
- `knowledge/` — the studio brain: CAROUSEL_CRAFT (platform science),
  DESIGN_DOCTRINE (visual standard), TECHNIQUE_LIBRARY (80+ named
  techniques), SLIDE_DOSSIER_SPEC (planning format), FIELD_NOTES (living
  lessons).
- `config/` — brand.yaml (voice + constellation tokens), sources.yaml,
  scoring_rubric.yaml, gaswatch_model.json (Gas Watch demand coefficients,
  kept as data so a refit is a data change and never a code change).
- `ledger/` — topics.json (dedupe), artwork.json (variety engine),
  captions.json (caption variety engine, enforced by the Phase 6 room),
  instincts.json (self-improvement), upgrades.json (automation-change
  trail: Phase 12's machine upgrades, surfaced in every dated Gmail draft;
  each set reverts as one `upgrade(<date>):` commit), docket.json (the
  public Alaska AI Docket, maintained in Phase 3.5), alerts.json (the
  no-repeat ledger for auto-sent subscriber emails). Committed state;
  updated every run. Plus gaswatch.jsonl (Cook Inlet Gas Watch, one
  append-only line per day, written by its own workflow and NOT by a run) and
  gaswatch_eia.json (monthly EIA figures behind the model cross check) and
  watch.json (the docket watch queue, written by cron and read by Phase 3.5;
  a candidate in it is a lead, never a record) and agency_watch.json (the
  agency AI sweep of state notices and the checkbook, written by
  agency-watch.yml four times a day and never by a run, read in Phase 3.5
  step 6) and agency_ai.json (the verified agency AI record behind
  /agency-ai/, edited by a run only after reading the source) and power.json (Alaska retail
  electricity price by sector, written monthly by cron and never by a run) and
  power_utility.json (what each Alaska utility charges, annual from Form
  EIA-861, written by cron and never by a run; it is a DIFFERENT CADENCE from
  power.json and the two are never blended or subtracted, because one is
  monthly and near current and the other is a year that ended).
- `.claude/agents/` — scout, fact-checker, treatment-director, copywriter,
  pixel-critic, flow-critic, scorer, upgrade-engineer (Phase 12 machine
  upgrades), phase-runner (does each phase's work so the main session only
  directs, December 17th, 2026). scout, pixel-critic and upgrade-engineer name `claude-opus-5-5`
  in their frontmatter and the rest inherit the session model, which is also
  Opus 5.5 (owner, 2026-12-09: Opus 5.5 medium everywhere, never Fable).
- `.claude/skills/carousel-engine/` — render + QA + assembly harness
  (SKILL.md documents the slide contract).
- `assets/` — committed fonts (8 families), art libraries (noise, AK3D
  software-3D, Zdog, d3, topojson), true-lon/lat Alaska geodata, places
  gazetteer.
- `scripts/` — gmail_draft.py, caption_check.py, docket_alerts.py (sends
  at most one Buttondown subscriber email per run for live docket events,
  after posting the same alert to the Telegram channel first;
  SKIPs the email without BUTTONDOWN_API_KEY), site_build.py (builds the
  whole public site into docs/: home, docket, archive + per-deck pages,
  services, the Bottleneck Scanner at scan/ + its homepage section
  (backend lives in the alaska-ai-scanner repo; never remove them),
  about; validates ledger/docket.json and lint-gates every page), and
  docket_build.py (shared library: projection, docket components, gates —
  site_build imports it), and gaswatch_collect.py (Cook Inlet Gas Watch
  collector, run by .github/workflows/gaswatch.yml, never by a routine run;
  `--self-test` is hermetic and gates every scheduled collection), and
  gaswatch_pagecheck.py (the routine's daily read-only once over of the
  published page, exit 2 for attention and never 1, so it cannot abort a run), and
  gaswatch_eia.py (the monthly EIA cross check, own workflow, keyless bulk
  pull; it is what checks the demand model against observed consumption), and
  ask_answers.py (the docket ask box's answer engine, built into the page so a
  question is answered in the reader's own browser with nothing sent anywhere;
  it ships the index, the entity vocabulary, the four smart views and 500 plus
  catalogued questions, each paired with the route that answers it. It answers
  everything the live list shows while a reader TYPES, free and instant and
  sending nothing. SUBMITTING is a different thing and costs money: pressing
  enter or the arrow calls the model every time, on the docket page and on the
  homepage both. That changed on 2026-08-15 because routing a submit to the
  engine's top hit is what made the written lane unreachable, the engine having
  SOME match nearly always. The ARCHIVE lane is still a no-match link only.
  Typing sends nothing and the page says so; the buttons DO send, and the page
  says that too, above them, before the press. Never weaken either statement
  without changing what the code actually does), and
  power_collect.py (what Alaskans pay for electricity, monthly from EIA's
  keyless bulk file back to 2001, on .github/workflows/power.yml; it exists
  because the RCA would be the obvious source and rca.alaska.gov answers a bot
  with a 403. It publishes a measurement and NEVER a forecast or a cause, and
  its self test fails the build if either appears in the output), and
  power_panel.py (the Current Power Costs panel on the GAS WATCH page, not the
  docket; it holds both the renderer and the numeral authorisation that renderer
  needs, in one module, because the two shipped in separate files once and the
  daily page check went red on prices EIA had measured), and
  site_signoff.py (the daily once over of EVERY published page, run by the
  routine in Phase 3.6; it reads the BUILT directory and never the builder,
  because a build gate only ever proves the builder was right at the moment it
  ran, and the failure that actually happens here is the build that never
  happened. It checks nothing rendered empty, no template leakage, no dead
  internal link or sitemap entry, the house voice in the bytes that shipped,
  and above all that the CURRENT value in each cron-written ledger is on the
  page that publishes it. Exit 2 for attention and never 1, so it cannot abort
  a run. Every check carries its own remedy, printed under any failure and
  returned in --json, because Phase 3.6 exists to REPAIR what it finds and not
  to forward complaints; collectors use isolated maintenance and only another
  repo's surface is report-only. docs/videos/ and docs/awesomeproposal/ are not this
  repo's to sign off and are skipped, with the count of what was skipped
  printed), and
  power_utility.py (what each Alaska utility charges, annually from Form EIA-861
  on .github/workflows/power-utility.yml; it exists because a state average is
  the wrong shape for "is my bill going up" when the cheapest and dearest
  utilities are five to one apart, and it reads the boroughs each one serves out
  of EIA's own service territory file rather than asserting them), and
  docket_watch.py (the docket's eyes, a keyless daily sweep of the Alaska
  Legislature's BASIS and the Federal Register into ledger/watch.json, which is
  a QUEUE OF CANDIDATES and never the docket itself; runs on
  .github/workflows/docket-watch.yml and not as a routine phase, for the same
  reason the gas watch does not), and
  ask_corpus.py (the published corpus the ask box's worker checks answers
  against, structured for machine checking and never for a model to read), and
  ask_pack.py (the same record rendered as prose for the written answer lane,
  a pure function of ask_corpus.build() so there is no second source of truth;
  its size ceiling is a HARD build gate because every token is paid on every
  question, and raising it is a decision and not a fix for a red build).
- `tests/` — ask_engine.mjs, the ask box's browser suite. It asks every
  catalogued question in a real page and reads the answer back out of the DOM,
  because that engine writes prose at read time where no build-time lint can
  reach it. Needs a built site, `SITE=/tmp/site node tests/ask_engine.mjs`.
- `docs/` — the public Alaska AI site, published by GitHub Pages
  (.github/workflows/pages.yml) on every merge to main that touches it:
  https://alaskaaihq.com/ (GitHub Pages, custom domain)
- `docs/videos/` — HARD GUARD. docs/videos/index.html is a static
  passthrough (never template, lint, or regenerate it) and
  docs/videos/videos.json is external data owned by publish_feed.py in
  the alaska-ai-weekly repo, appended to daily — never write, reformat,
  or delete either from this repo's builds or routine runs.
  site_build.py only emits the VIDEOS nav link and the sitemap entry
  for the page, and copies both files verbatim when building into a
  fresh out dir.
- `examples/demo-deck/` — 4 engine-proof slides exercising SVG filter
  atmospheres, d3 cartography, generative flow fields, and software 3D.
  PLUMBING references, not style templates.
- `out/` — per-run scratch (gitignored). `runs/` — shipped artifacts,
  merged to main each run (stable raw URLs for the email).

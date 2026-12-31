# Brief: deck Reel, BUILD stage (velocity-producer, lane deck), run 2026-12-30 (No.149)

Repo `/home/user/alaskaaicarousels` (the run checkout). A velocity runner and two velocity producers work in
`/home/user/velocity-worktree`: touch nothing there and nothing under out/velocity/. Never publish, commit or push.

## Read first (paths only)
- Handoff: `out/2026-12-30/room/handoff.md` (its "Signed" section at the end is current). Edition `2026-12-30`,
  lane `deck`, room `out/2026-12-30/room/` (never init again). `python3 scripts/director_room.py status 2026-12-30`
  prints the next step (round brief).
- `.claude/agents/velocity-producer.md` steps 1 (submits only), 3 and 4, with `--lane deck` wherever it says velocity.
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture" and "The order that spends least"; `knowledge/PRODUCER_KIT.md`
  sections 1, 2, 5, 6, 7 (`grep -n '^#' knowledge/PRODUCER_KIT.md`). Never read the tools' source beyond a 40-line look.
- Facts ONLY from `out/2026-12-30/claims.json` S01 (S01-C01 to S01-C18, claims_check PASS 84/84). The deck's plan
  `out/2026-12-30/storyboard.md` (deck header "Honesty" binds the film word for word; the slide dossiers are the art
  source); the angle and LIMIT 1 and LIMIT 2 in `out/2026-12-30/selection.md`.

## Steps in this stage
1. In `room/brief.json` set S01-C18's `quote` to the claims.json S01-C18 verbatim and drop its `status` key (ids and
   signature unchanged), then `submit 2026-12-30 brief out/2026-12-30/room/brief.json` and `submit ... beats
   out/2026-12-30/room/beats.json`.
2. Write `out/2026-12-30/room/copy.json` (`document_title`, `deck_summary_line`) beside narration.json, voice the
   signed lines ONCE (`deck_reel.py --film x --measure --copy out/2026-12-30/room/copy.json --out x`), `submit voice`.
3. Plan against `room/voice_timing.json`, `scene_plan.py validate`, `video_kit.py music --plan ... --lane deck
   --edition 2026-12-30 --voice ...`, validate again. Run `film_preflight.py` too (not required on the deck lane,
   but the panel scores what it measures). Stills of every shot, fix, then the WHOLE animatic (`video_kit.py
   render` + `video_kit.py voice --lane deck --no-log`), your own sound and motion checks, `submit plan`, `submit
   animatic`. The deck lane has a room look on the animatic (panel naive-viewer, critic-swipe, critic-craft,
   fact-checker, then the judge): STOP there.

## The signed script (do not change a word)
narration.json fact_check lines_sha256 `0e5405b6c619729de6db28fda3d96b01f10fc32d0ed9c5c657743851624eb63b`, open_flags
[]. Line 3 is now "Yet one describes an open source deep learning framework built to hear endangered beluga whales."
A changed word voids the signature. If the measure runs past 35 s, the handoff's first cut is in line 2, which needs
a new sign-off: report it rather than change it.

## Budget and caps
- Gemini: 18 paid takes for this post, 60 for the run shared with the two velocity films, 0 spent so far. On exit 5
  keep the locked lines and fix the picture.
- Three review rounds for the deck Reel (read `round_cap` from `status`), two re-voices at most. Before any review
  round past the first the orchestrator runs `python3 scripts/run_cost.py review-room --run-dir out/2026-12-30`;
  "AT CAP" ships the best version. The deck's flow critic holds a reserve, so the room can cap three points early.

## The look (each film tonight looks different; this one is the deck's)
SILT NOON, THE CHAIN OF CUSTODY. The deck's own world in motion: a warm mid-key documentary of real things at hand
scale. Grounds warm silt #2E2A24 to L* 38, never navy, never plate black, never light; paper, manila tags, the
beluga and ice carry the light values. One steel desk under one light (overhead and high angles onto the decision's
pages, the clip on page 4, the field book and box), the water world at the mooring (ILLUSTRATIVE, never called the
study's), and the surface world on the Anchorage shore looking west-northwest. The tag twine (#8A5A3C, restrained,
never crossing text) can carry one shot into the next. Grade about `{"warmth": 0.07, "vignette": 0.45, "grain": 0.05,
"bloom": 0.3}`. No map, no DEM relief, no single gold line or word. Props that fit: `notice` for the decision with
its fifteen cited publications as rows (highlight the beluga paper's row as one of fifteen, never singled out by
DNR), `counter` 15, `stamp`. The velocity films tonight are a low-sun tundra field documentary (velocity-1) and a
cold subzero night yard (velocity-3): stay warm and hand-scale.

## Locks
Never say or show that DNR judged, weighed, reviewed or rejected the beluga paper or "AI"; "will strengthen future
decisions" and "retained and reviewed" cover all of ADF&G's material together. Never "the sales go ahead", never
"January 19th", "2028" or the notice number. S01-C18 is softened: "never uses the words", nothing wider. House
rules on every on-screen string: no dashes, ordinal dates without the year, straight quotes, "can't", never gap,
matters or pattern.

## Sharing the CPU (4 cores; the deck's slides render in this checkout at the same time)
- Your engine is your own copy, `out/2026-12-30/engine/video-engine` (npm ci already done): install your
  custom components (`V0<Name>.tsx`, in `out/2026-12-30/room/custom/`) there with `video_kit.py install --engine
  out/2026-12-30/engine/video-engine --custom out/2026-12-30/room/custom`. Never use the worktree's engine.
- Every FULL render takes the shared film render lock and runs niced at concurrency 2:
  `flock /tmp/alaska-film-render.lock nice -n 10 python3 scripts/video_kit.py render ... --concurrency 2`.
  Stills `nice -n 10`, a few frames a call. A render longer than the Bash timeout runs in the background with ONE
  blocking wait sized to it, never a loop of short sleeps.

## STOP
After `submit animatic` succeeds (round room), write `out/2026-12-30/room/handoff.md` (done and locked with file
names; the stills index path `.../stills/index.json` for the panel and the judge; the animatic path and sha256; the
next step `status` prints and its `panel`; open notes; Gemini takes left; anything a caption writer must not claim)
and end with at most ten lines. You never write a reviewer's note, a score or film_review.json.

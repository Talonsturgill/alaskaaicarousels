# Automation retro, run 2026-12-31 (No.149)

`machine_due.py --date 2026-12-31`: exit 1, the weekly pass is not due (last pass December 27th, 4 days ago, due at 7). 179 items queued (4 added tonight, 4 raised to repeat 1, 0 at repeat 2), so steps 2 to 4 of Phase 12 do not run tonight. The pass is weekly. What follows is the deviation walk, the in-run fixes for what broke in this run, and what was queued.

## Top repeat offender (trend_check --window 10)

Artwork craft and genuine detail, weakest on 4 of 10 runs, mean 7.6, tonight 8 after a craft cycle (7 to 8). It was last worked December 27th (3 runs ago) and trend_check marks it STALE. Tonight it is queued for the weekly pass, which is due January 3rd. Deferred because a daily run fixes only what broke in it. Tonight's art cleared at 8 after one craft cycle, so nothing in the engine broke. To tackle it the pass needs the week's critic and scorer notes, which `week_digest.py` collects. The shipping QA warns that keep recurring are top-loaded composition (4 runs, tonight on 06) and ragged display line (5 runs). Story arc and swipe momentum is second (2 of 10, last worked July 30th) and stays queued as the 2026-12-28 item.

## The four films as released (the room's records)

All four were released at the round cap. None passed the bar of 85 with no hard fail.

- velocity-1: 85, hard fail T1 (cut 2: numbers split across caption cards, line l2).
- velocity-2: 77, no hard fail (cut 2). Its first cut failed A9 and T5; the released cut fails none.
- velocity-3: 82, hard fail A7 (round 3: the hit sound on the s2 total stamp).
- deck Reel: 68, hard fails T1, T4 and T5 (cut 1: the last caption under the credit plate, the June 30th header past x 900, the REVISED tab and the Sitka stamp contrast).

## Review spend over the cap

`run_cost.py report`: review agents took $30.18 of $216.89 in the transcripts, 14 percent against the owner's 10 percent cap. From `by_agent` in runs/2026-12-31/cost.json:

- video-judge $18.30 (9 spawns, the four films' plan and cut scores);
- pixel-critic $5.71 (8 spawns, 2 deck rounds);
- scorer $2.09 (2 spawns, before and after the craft cycle);
- critic-craft $1.20, critic-swipe $0.72, naive-viewer $0.51 and room-moderator $0.48 (the deck Reel's first look);
- caption-critic $0.62 and flow-critic $0.55.

The judge is most of it. Nine judge scores for four films is what the cap of three rounds allows, and the room's review_now stop is the check that holds it.

## Deviations, phase by phase (run_state.json and HANDOFF.md)

- Wake: December 30th had no run. The session that fired for it (carousels-2026-12-31T060459Z) paid for 13 Gemini outputs and published nothing. Its outputs went to out/paid/carried/. run_guard named the night at wake. Recorded in the queue as a done item: the missed-nights report and paid_outputs carry already exist, so the machine owes nothing new.
- Selection and velocity Phase 1: velocity-3's first pick (Glacial Lake-Bench) was killed by the fact-checker because it had no Alaska number. Its replacement (the Alaska Airlines year in review) was picked as five parallel things. Round 1 of that film hard-failed D9 at 68, and three fact-checkers refused every But, So, Yet and Now put in to join the items. FIXED IN-RUN at the pick (below).
- Phase 6 and 7, deck Reel room: the reviewer briefs put `premortem` and `agent` inside each note, so the room refused the fact-checker's notes. The cause was PRODUCER_KIT's notes section. FIXED IN-RUN (kit and agent) and QUEUED (director_room).
- Phase 4.6, velocity films:
  - velocity-2's first cut hard-failed T5 at 73 because the kit's ILLUSTRATION tag was drawn at 16 px. It also failed A9.
  - velocity-3 round 1 failed A9 and D9. Round 2 failed T4 during the s7 tilt.
  - velocity-1 failed T5 on ghosted year labels, and several of its cuts opened on an empty stage.
  - velocity-2 shipped RELEASED AT CAP at 77/85, and its film_review.json fails no_slideshow and polish (the gate did not refuse it).
  - The same T5, T4 and empty-stage-cut faults reached the judge on all four films, and film_preflight checks none of them (see the catch below).
- Render: a two-worker render (`--concurrency 2`) of velocity-1 kept the last caption card on every other frame from 935 on. sound_check and motion_check both passed it. The main session caught it by eye and moved every film to 1 worker. A checker was written in the session scratchpad. FIXED IN-RUN as scripts/frame_flicker.py. Wiring it into motion_check is QUEUED, because the films were still rendering from motion_check.
- Music: A9 on velocity-2 and velocity-3. The cause is `video_kit.py music` passing `--key-at` whenever the plan sets hook_answered_at_s. Raised in the queue (2026-12-17 item, now repeat 1). PRODUCER_KIT documents the hand route.
- Phase 8: the review room hit its cap at 10.4 percent after 2 pixel rounds. The craft cycle ran as round 3 of 5. No defect.
- Phase 11: ledger/captions.json was missing No.148, which was backfilled from runs/2026-12-29. docket_alerts and prune_runs are deferred until the Reel ships (by design, not a defect).

## Which preflight check would catch the T5, T4 and empty-stage faults

None does today: film_preflight scores the plan and its animatic, and T4 and T5 are render-only. The catch is a `film_preflight --animatic` frame probe. Queued on the 2026-12-27 render-only item, now repeat 1. It has two parts:

1. A text audit per frame. `video_kit.py still --text-audit` asks the rendered DOM for every text element's font size, fill and bounding box. It samples every 0.25 s and the middle and last frame of each move. It fails:
   - T4 on any box outside x 120 to 900, y 240 to 1248, which would have caught velocity-3's f0425;
   - T5 on letters under 48 px (velocity-2's tag);
   - T5 on contrast under 4.5 to 1 against the pixels under the box (velocity-1's f0327 and f0356).
2. An empty-stage probe. It compares each shot's first 0.3 s with the shot's peak frame and fails a cut whose content is under about a third of the peak (velocity-1's f0215, f0288 and f0513, and velocity-2's t_18.23).

## In-run fixes (what broke tonight, this PR)

- Kit tag: PlanFilm.tsx TAG_PX 48 (main session). New `tests/kit_tag_verify.py` reads the Tag component and checks T5 (48 px) and T4 (plate x 504 to 900, y 252 to 318). It fails a 20 px reconstruction and checks that PRODUCER_KIT states the same box in both places. It runs in upload-post-contract.yml. The queue item from 2026-12-26 is closed.
- PRODUCER_KIT.md: the tag box (former lines 267 and 426), and the notes file shape. Corrections from out/2026-12-31/room/handoff.md, HANDOFF.md and the velocity handoffs:
  - render with 1 worker, then frame_flicker;
  - the engine path in a shell variable for `still`, and `--log=verbose` for a silent render failure;
  - the `--key-at` music route, and the ban on re-snapping after rounding;
  - whole-frame starts, and a duplicate name breaking every edition's bundle;
  - pronunciations sit outside the line sha;
  - 18-word lines before signing;
  - list scripts fail D9;
  - the opening-motion figure.
- `scripts/frame_flicker.py` with `--self-test` (in CI). Tonight's files give 90 hits on the bad render, 1 on the clean one and 2 on velocity-3's square cut. It fails above 5 hits.
- `velocity.py pick-check`: pick.md carries a `Chain:` line. The check refuses a chain that is mostly AND THEN, and refuses a Story or Format that lists more than four parallel things. It refuses tonight's velocity-3 pick. It is in the self-test and wired into prompts/velocity_routine.md Phase 1.
- `.claude/agents/fact-checker.md`: `agent` and `premortem` are keys of the file, whatever a brief shows. The model line is unchanged.

## Queued (knowledge/MACHINE_QUEUE.md)

- Added:
  - render flicker: wire it into motion_check, default concurrency 1, the kit Captions cause;
  - room notes shape: director_room lifts or prints the shape;
  - lint versus preflight 18-word line;
  - missed night December 30th, recorded and done.
- Raised to repeat 1:
  - render-only hard fails (the probe above);
  - music ending A9 (`--key-at`);
  - deck film list script (the deck Reel still has no pick-check).
- Closed: the 2026-12-26 kit tag item.

## Patch list, applied after the films were released (Phase 12, before the merge, commit 067d67816)

Each patch has its own test, and none loosens a gate.

1. motion_check.check() runs frame_flicker.check() and fails a film over 5 stale frames. The self-test writes a stale-caption film and expects a flicker fail, with the clean and coded films passing. The released deck Reel, tall and square, has 1 hit.
2. video_kit.py render defaults to 1 worker (RENDER_WORKERS), with a self-test check.
3. director_room submit notes lifts one uniform per-note premortem and agent to the file. Notes that disagree are refused, and the refusal prints the file shape. Both cases are in the self-test.
4. video_kit.py music: when the keyed drop fades (real_ending false), it picks again without `--key-at` (with `--no-log`, the same track) and takes the real ending when it fits. Three self-test cases. deck_reel's own beat_cut is unchanged, so the queue item stays open for the deck path.
5. reel_voice lint --film runs film_preflight's one_fact_per_sentence test: a sentence over 18 words or with more than 2 number runs fails. The room's voice round is unchanged, so a paid voice is never stalled.

PRODUCER_KIT states each change.

## Queued after the patches (the owner rules both sides, so no side is picked)

- velocity_publish.py finds the square only as `<tall>_square.mp4`. It should read the room's `released.square`: velocity-1 needed hardlinks.
- The X series third photo segment clashes with the one-still-in-five rule. format_mix refused x-3 as still number 2 of the last 5, and the helper refuses it as text because segment 3 takes photos. Recorded as a clash for the owner. No side is picked.

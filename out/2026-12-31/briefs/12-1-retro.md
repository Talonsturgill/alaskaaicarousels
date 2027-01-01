# phase-runner: run 2026-12-31, phase_12.md, everything up to but not including the merge (step 5)
PR #757 is open and ready. Films are still being made: the deck Reel (this checkout, out/2026-12-31/film) and velocity-1 and -3 (/home/user/velocity-worktree). While they render, don't edit video-kit/, scripts/director_room.py, scene_plan.py, video_kit.py, deck_reel.py, sound_check.py or motion_check.py. Write those changes up in HANDOFF.md as a patch list for the next runner.
1. `machine_due.py`. If the weekly pass is due, write the upgrade-engineer's brief and return SPAWN. It carries the same limit on film files.
2. Retro, queue and instincts as the phase says. Items this run owes:
   - Kit tag was 20 px against the 48 px rule (fixed in PlanFilm.tsx). Owed: a self-test for the tag's size, and PRODUCER_KIT.md lines 267 and 426.
   - PRODUCER_KIT.md corrections in every out/2026-12-31*/room/handoff.md, out/2026-12-31/HANDOFF.md and the velocity handoff.md files.
   - Two-worker renders left stale caption frames. The working check is /tmp/claude-0/-home-user-alaskaaicarousels/f7e24208-4972-52f0-8171-aca8c10a4c32/scratchpad/flicker.py (90 hits on the known bad render, 0 or 1 on clean ones). Put it in motion_check.py with a test, once films are done.
   - Scripts with five parallel items fail D9 whatever the join words, and fact-checkers refuse the false ones. Catch that at the pick, before a film is built.
   - The fact-checker note files keep missing `agent` and `premortem`, so the room refuses them. Fix the agent's instructions or the brief template.
   - The same T5, T4 and empty-stage-cut faults reached the judge on all four films. Say which preflight check would catch them.
   - December 30th had no run. Record it.
3. CI on PR #757: fix a real failure at its cause. Never skip a test. Never change a model setting.
Commit and push to tsturg/amazing-newton-ufosnd. No model names in anything pushed. Don't merge, don't publish, don't run docket_alerts. HANDOFF, checkpoint.

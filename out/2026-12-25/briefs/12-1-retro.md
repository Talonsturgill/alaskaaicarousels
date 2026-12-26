# Brief: phase-runner, Phase 12 steps before the PR. Run 2026-12-25, No.144
Read `prompts/run/phase_12.md`, `out/2026-12-25/HANDOFF.md`, `out/2026-12-25/run_state.json`. Phases 0 to 11 are done and pushed.
1. Do the steps up to, not including, opening and merging the PR (step 5). Ask `scripts/machine_due.py`; if the weekly pass is due, write the upgrade-engineer brief and return SPAWN. If not due, only fix what broke in this run, small and verified, and queue the rest where the phase file says.
2. What broke tonight, for the queue (check each before writing it down; keep each to a line or two):
   - voice takes and `deck_reel.py --measure` use different cache keys, so about 11 takes were paid twice.
   - the 95-word script limit overruns the slot at Sulafat's real pace; about 84 fits.
   - fact-checker sign-off briefs for line 1 must state the voice gate's rule (hard number in the first 6 words, who and stake by 3 s).
   - video_kit music defaults to --lane velocity; --no-log mixes ignore the logged track; music_log has no replace command.
   - `cut` without --score counts as a review round; the spend cap can release a film whose film_review the publish gate then refuses.
   - resubmitting a plan after a cap release puts the room back and needs notes, debate and a new score.
   - `review-room` needs --run-dir to see flow_review.json; film_preflight crashes on brief.json's bare claims list.
   - judge briefs should always carry a square stills index and check the ILLUSTRATION tag in both crops.
   - `velocity.py owed` without --now reads the wrong Alaska day after midnight there.
   Fix at the root only those that are small and safe, each with its self-test run. Another agent is using director_room.py, reel_voice.py, deck_reel.py and video_kit.py right now for the Reel: do NOT edit those four, queue them.
3. Never change a model setting, CLAUDE.md, .claude/ settings, a gate's threshold or a review cap. No test skipped.
4. Commit and push the run branch. Don't open the PR, publish or draft the email.
Ten lines or fewer.

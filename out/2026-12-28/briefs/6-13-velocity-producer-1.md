# Deck Reel 2026-12-28, pass 3 (after the judge's plan score). Owner is waiting: one clean pass.
Repo /home/user/alaskaaicarousels, edition 2026-12-28, lane deck. Kit sheet knowledge/PRODUCER_KIT.md. State: room/handoff.md and `python3 scripts/director_room.py status 2026-12-28`. Locks of briefs/6-10 and 6-12 still hold (voice locked, no words changed, no takes spent).
1. Submit the judge's score: out/2026-12-28/briefs/results/reel_room1_video-judge_plan.json (submit_score, whatever command `status` prints). Never edit the score.
2. You are the director for the fixes. Read every failing item and its evidence in that file. Hard fails first:
   - A9: end on the track's real ending (`real_ending` true), choosing the music start so the real end lands at the film's end. If this track can't do that at this length, pick another from the rotation through deck_reel.py and music_log.py.
   - T5: "60 DAYS" at 90 px or more. The ILLUSTRATION badge at 48 px or more, or remove it if no rule requires it (say which rule you checked).
   Then: name the draft federal rule on screen in the first 1.5 s (a page headed DRAFT FEDERAL RULE beside the 69 kV readout answers hook_test and sound_off_ease as far as pictures can), Super Intelligence shown large on its word so a muted viewer gets the subject, camera moves separated from the action by more than 6 frames, exactly one payoff hold and it is the longest, J or L cuts where the plan allows, the reader visibly writes or drop that verb from the plan, a closing frame that matches frame 0.
   Items only new spoken words could fix (stake_line, one_fact_per_sentence, the b2 to b3 link) stay: say so in the plan notes.
3. validate, preflight, `submit plan` (or replan step status asks for), rebuild kit and animatic, look at full-size stills of every shot, `submit animatic`, rebuild stills/index.json with current stills only.
4. Write briefs/reel-room-video-judge-2.md: same as reel-room-video-judge-1.md, result file briefs/results/reel_room2_video-judge_plan.json, neutral wording, no hint of what score is hoped for.
5. Update the final render and `cut` commands in room/handoff.md.
Don't touch slides, slides_src, render or assets/js. Never publish, commit or push. Report at most eight lines.

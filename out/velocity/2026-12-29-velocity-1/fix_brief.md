# Fix stage, 2026-12-29-velocity-1. Repo root /home/user/velocity-worktree. Lane velocity.
Read handoff_build.md, cut_score.json, film_review.json (judge look 1 on cut/film.mp4, about 74, hard fail T4) and the PRODUCER_KIT.md sections you need.
Voice, script and claims stay locked; no Gemini takes. Fix the picture:
1. T4 hard fail: every label inside the safe box in the frame AND the square at every frame (SPREADS/PREADS f0520, STAYS, ONE LINE OUT f0440). Sweep all frames, not only these.
2. clean_lettering: the stamp never crosses "POSTED DECEMBER 27TH"; no arm over ANOTHER SITE (5.33 s); the credit never covers PRELIMINARY in the square.
3. polish: no long tube arms (4.0, 5.33 s); a hand does the stamping (30.67 s).
4. adds_beyond_words at 11.2 to 12.5 s; the AUROC ruler gets its 1.0 end only if the claims support it, else label it plainly; entrances_fit in s5b (move the camera or call it E1);
   recurring_job (the planner sets the 800-bus card); j_l_cuts (sound leads or trails at 22.19 and 29.09 s). stake_line only in the picture, from signed claims.
Then validate, preflight, `submit plan`/`submit animatic` if the room asks, render cut/film2.mp4, film2_square.mp4 and film2_voiceonly.mp4, sound and motion checks on all three.
Do NOT run `director_room.py cut`: the earlier unscored run spent round 1 and the next one is the cap. Look at full-size frames of both cuts before you stop.
Put full-size frames f####.png (every 35 frames, plus 10 from the square under judge2/square/) in cut/judge2/, run `video_kit.py index --dir` on each folder, and make cut/square_sheet2.jpg.
Never touch /home/user/alaskaaicarousels or velocity-3. Never publish, commit or push. At most ten lines back, with file names, sha256 and anything still weak.

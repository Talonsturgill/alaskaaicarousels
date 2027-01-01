# handoff: 2026-12-31-velocity-1 (wildfire spread models), FIX after cut 1 done, waiting for the judge (cut 2, the last round)

Room: round `render`, review_round 1, round_cap 2, revoices 1 (the count the room shows). Beats resubmitted (new payoff_frame), voice re-locked from the same takes (same voice sha c9285c36..., no Gemini take), plan submitted and validated clean, animatic measured (preflight 97) and the room moved straight to render. `approved` exits 0. Gemini: 7 paid takes used for this post, so 11 left. Track: shaggy_haggard_edn ("Edn"), music_log "kept".

Done and locked (out/velocity/2026-12-31-velocity-1/):
- scene_plan.json (built by build/make_plan2.py). New hook question: "What counts more in calling tomorrow's fire edge, the model or the fire's own history?", answered at 16.32 s. The cast is the models only, all E1. key_idea_metaphors gives three candidates and notes gives the reason for the pick.
- build/custom/V1Fire.tsx: a Balance component (left pan burn history, right pan the 64 cells) in s1, s7, s8 and s13. s8 rewires the cells on the raised pan. Carries are drawn at 7.11, 9.55, 10.85, 13.68, 17.05, 21.71, 26.82 and 30.8 s. The s6 years are hidden until lit. Darker reds for contrast. The s13 card fades without dropping into the credit.
- build/film.json: 'License.' ends at 32.83 so the last caption ends before the 33.0 s credit.
- build/silent_c2.mp4 (1 worker), then build/silent_c2b.mp4 (the last 9 frames spliced in from single-frame stills by build/tools/capfix.py). flicker.py shows 1 isolated hit at frame 488 (the designed shake). The caption band matches fresh stills at every card change, with no stale cards in this render.
- Cut 2: velocity-1_film_c2.mp4 295e29d0d1833b7e190de36171ea33cf3b2e9637572158891775bf8147df5d21; velocity-1_square_c2.mp4 (window 168:1080) 4cec684c08c0c376765944500bf2e2e0ebc56b7a5400c66d0276c60c0593fc3c; velocity-1_voiceonly_c2.mp4 c101a241501c6633eec8c705eeeb343f41eaf7e0f22b1c5b30dd8939ebcf180a. Sound and motion pass on all three.
- cut_stills_c2/index.json (80 frames). pin_art.png is the new balance hero. pin.jpg was re-composed with the title "Alaska wildfire study finds fire history outweighs model design", 64, "trained fire spread models, free to reuse".
- Cut 1 is kept under its own names: velocity-1_film.mp4, square, voiceonly, cut_score.json, film_review.json, cut_stills/. Cut 1's plan, kit, tsx, film.json, pin and handoff are in build/c1/.
- Judge brief: /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-9-judge-velocity-1.md (it has the `cut` command).

Next: the judge scores cut 2 (to a new file, e.g. cut_score_c2.json). Then the orchestrator runs `director_room.py cut ... --score` as written in the judge brief. This is the round cap, so the room releases the better cut.
Open notes: links_but_therefore, stake_line and one_fact_per_sentence come from the signed words and can't be fixed in the picture. The caption chunker splits "one thousand / one hundred fifteen" across two cards.
Never claim: any accuracy figure, 50 m tiles, the ablations, the Alaska share of the 1,115 fires, that an agency uses these models, that the authors are from Alaska, that anyone reproduced the results, or that the models were "trained on" all 1,115 fires. The study is a Canada and Alaska benchmark, not Alaska alone.

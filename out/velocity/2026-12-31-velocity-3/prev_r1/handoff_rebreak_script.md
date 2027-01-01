# handoff: 2026-12-31-velocity-3 (Alaska Airlines 2026 review), REBREAK SCRIPT stage done (brief 4.6-7), STOPPED for the fact-checker

Room: out/2026-12-31-velocity-3/room/. Round `beats` (status: attempt 2, review_round 1, round_cap 2, revoices 1 used).
The next cut is the LAST one. Round 1 scored 68 (hard fails A9 ending, D9 "and then" story); its files are in
prev_r1/ (old narration.json, beats.json, the round 1 build handoff with the map declaration and screen rules).

## Done (not locked, not signed)
- narration.json: five lines, 73 words (16, 17, 13, 13, 14), one story (cargo stake, who decides, the airline's
  AI is for support, maintenance finds issues sooner, employees decide). Chat figure dropped. hook_who "Alaska"
  (word 1), hook_stake "cargo" (word 4), number at word 6. pause_before_s 0.7 on line 5. fact_check left empty.
  sha_of(lines) = 26abe2d9bbaf3c19de85b5ef176089bf11b89c5a009b65ea82531baadaf92d15
- Lint `reel_voice.py --lint ... --film`: clean, 73 words. film_problems: none. opener_problems: none.
- Preflight on a stub plan (no voice): links_but_therefore, one_fact_per_sentence, three_metaphors, stake_line and
  hook_concrete_noun all pass; only plan items (effects, music, length) are open, as expected.
- beats.json: five beats THEREFORE, BUT, THEREFORE, BUT, each with why_link; key_idea "The AI finds, the people
  decide" with three candidate pictures (A highlighter beam plus stamping hand, B two-key console, C workbench
  clock), pick A with a written reason. Copy `key_idea_metaphors` into scene_plan.json (three_metaphors, S8).
- Fact-checker brief: /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-7-fact-checker-velocity-3.md,
  ruling to signoff4.json.

## Next
1. The fact-checker rules (signoff4.json). If it refuses a line, put its exact replacement in, re-lint, recompute
   sha_of(lines), update beats.json summaries to match.
2. Write fact_check {by, lines_sha256, open_flags: []} into narration.json, then `director_room.py submit
   2026-12-31-velocity-3 beats beats.json` (status prints beats).
3. Build: voice once (line 5 is cached, lines 1 to 4 are four paid takes), submit voice, plan, music, preflight 92.

## For the build stage (the judge took these last time)
- MUSIC, A9 hard fail: pick a track whose REAL ending lands on the last line. Plan music.real_ending true, no
  skip_s into the middle and no fade of a mid section. If the logged track can't end there, pick one that can
  (length near the film plus the hold), and write "real ending" in music.ending. edits_on_downbeats true.
- STORM on line 2 (pilots, route intelligence): the storm cell must visibly CROSS the dashed planned route, and
  the new route bends around it. Last time the cell sat below the line (verb_objective_obstacle failed). Put the
  weather in the cockpit shot too, or don't name it there.
- STAMP in the payoff: opaque fill, nothing of the rows showing through it.
- MECHANIC: arms attached to shoulders in every frame, hands on the end of the arms (no floating fist or glove).
- Pairs must mean (pairs_mean failed): cut from cargo to the question on a carry (the cargo crate becomes the
  iPad route, or the plane on the map becomes the plane on the iPad), and from line 3 to line 4 with the same
  log or tablet continuing.
- Hook test: "who makes the final call" is spoken at about 6 s now; put a question label or the empty DECIDED BY
  box on screen by line 2 so the muted viewer sees the question too.

## Limits (unchanged)
Both airlines together for the cargo, no fuel savings, no percent, "its planes" never means planes in Alaska,
"the airline says" on its own claims, no hub or airfield named, no logo or livery. The chat assistant is no
longer in the film: no chat figure on screen or in the caption's lead.

## Gemini takes
10 spent for this post (8 left), 26 in the run (34 left). This stage paid none.

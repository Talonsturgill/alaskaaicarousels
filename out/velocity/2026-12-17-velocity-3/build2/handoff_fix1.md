# handoff: 2026-12-17-velocity-3, FIX stage 1 (beats + narration) done, STOP for the fact-checker

## Done and locked
- beats.json rebroken and submitted (`submit beats` exit 0, 5 beats, BUT / THEREFORE / BUT / THEREFORE). Old beats kept as beats_cut1.json.
- narration.json rewritten, fact_check removed (lines changed), lint clean (81 words). Signed cut-1 script kept as narration_signed_cut1.json. Cut-1 build handoff kept as handoff_build_cut1.md.
- copy.json unchanged (it quotes no narration line; its "About $46 million" still holds).
- Nothing voiced. Room: round voice, review_round 2 of 3, revoices used 1 of 2, deadline 2026-12-18T10:16:04Z.

## Next step (`director_room.py status 2026-12-17-velocity-3`)
- Fact-checker signs narration.json (`fact_check {by, lines_sha256}`). Then fix stage 2: voice ONCE at 160 to 185 wpm (`deck_reel.py --film ... --measure --copy copy.json --out ...`), `submit 2026-12-17-velocity-3 voice narration.json result.json`, replan, animatic, render, cut.
- Voice-timing trap from cut 1 (see handoff_build_cut1.md open notes): get result.json from the measure takes without a second paid voicing if at all possible.

## New lines (link word, claim ids)
1. (hook) "Nearly forty six million dollars for Alaska state IT servers adds not one new dollar for AI." C06 (45,958.1 thousand), C07 + C13 (the whole 291.1 increase is salary 260.1 + AlaskaCare 31.0), C12. hook_who "Alaska state IT", hook_stake "forty six million dollars", both inside the first nine words; "no AI" lands near 5 s.
2. BUT "But every new dollar on that line goes to state worker salaries and their health care." C13, C14.
3. THEREFORE "So across all four parts of the state IT office, no new change names AI or automation." C12 (scoped to the four OIT components' FY2028 change records).
4. BUT "Still, every one of these numbers sits in the governor's proposed budget, not a final one." C01, C03.
5. THEREFORE, payoff, pause_before_s 0.7 "So Alaska lawmakers take up the whole plan when their session opens on January nineteenth." C05.
- Dropped: February 17th amended budget and "thirtieth day of session" (C02, C04). The payoff is now the January 19th session (who decides: lawmakers; when: January 19th). "Nearly" is said so the voice agrees with the exact on-screen $45,958,100.
- hook_options[1] "Nearly forty six million dollars runs Alaska state IT servers, and not one new dollar buys AI." [2] "Forty six million dollars for Alaska state IT servers next year, with no new dollar for AI."

## Key idea metaphor (one, for the next plan's key_idea_metaphors.chosen)
- The empty AI row: a blank "AI OR AUTOMATION" row in the change-record table. Reason: it IS the finding (C12 is an absence in the records), so the picture shows the evidence instead of a figure of speech. Drop the sliver and the calendar as metaphors; the sliver may stay as plain data for line 2 only.

## Fix list for the next producer (judge, cut 1; stills in judge1/ and reel.mp4.sheet.jpg)
- A9 / downbeats_real_ending: the track's real ending must land on the last frame (`video_kit.py music` writes real_ending; pick or trim so `real_ending: true`), not "Night Owl" faded under the last 1.9 s.
- A1: the judge cited -14 LUFS; code is authoritative, sound_check.py v3 targets -16 LUFS for narrated video and cut 1 measured -16.0 (pass). Keep -16. Conflict logged in out/2026-12-17/automation_retro.md.
- T4 safe area: footer y 1385 to 1480, FROM OMB BUDGET RECORDS tag y 158 to 200, FIGURES IN THOUSANDS y 225 to 275, calendar text x 57 to 965 all sit outside. All text inside x 120 to 900, y 240 to 1248.
- T5 type size: row text, "Change Record Detail", FY28 folder label (about 28 to 30 px) to 48 px; key numbers to 90 px.
- adds_beyond_words: every shot adds something beyond its words (cut 1's s9 DAY 30 label never rendered; that line is gone now).
- sound_off_ease: exact dollars on screen ($45,958,100 and $260,100, not "$260.1" under a distant IN THOUSANDS); no arithmetic left to a muted viewer.
- verb_objective_obstacle: cut 1's s10 "waits beside its open AI row" was idle; give the cast a verb, objective and obstacle that oppose each other.
- hook_test Q4: frame 0 already shows the number or a motion, never a plain labelled chart.
- AI tells (film_review.json): lettering collisions at 5.5 s (FIGURES IN THOUSANDS box) and 25.0 s (folder over the tag); background stripes through calendar numerals at 21 to 22.5 s; square cut pillarboxed with about 62 px black bars each side (render a true square composition); frame 0 with no number.
- three_metaphors: one metaphor, the empty AI row (above), with the reason written into the plan.

## A caption writer must not claim
- AI absent from the whole state budget (C12 = four OIT components' FY2028 change records only); any AI position for the governor; vacancy deletions (C16, C17) tied to AI; any total budget figure; February 17th as "the next step" (February 2nd comes first); "taxpayer" money (fund sources not split in claims).
- Say "about $46 million", "nearly $46 million" or "$45,958.1 thousand" ($45,958,100), never another rounding.

## Gemini takes left
- reel_voice.spent: 5 post, 32 run. 13 paid takes left for this post, 28 for the run. 1 re-voice left.

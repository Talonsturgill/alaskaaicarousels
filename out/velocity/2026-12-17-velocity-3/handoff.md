# handoff: 2026-12-17-velocity-3, BUILD stage done (velocity-producer), STOP for the judge

## Done and locked
- Voice locked (room round moved voice > plan > animatic > render > cut). voice_sha 6a7a6ffb..., 30.11 s voiced, 162 wpm, last-line pause 0.7.
  Locked takes: build/voicejob/result.json and build/voicejob/takes/*.wav (copied into .tmp/reel-voice by build/sync_takes.py, see notes).
- scene_plan.json (this folder, also room/scene_plan.json): 10 shots, 31.5 s, validate PASS 0 notes, film_preflight 100/92 pass, plan_sha 3fa177df...
- Kit: build/kit.json (one hidden ledger scene whose chip events mark each shot peak), custom shot build/custom/V3Film.tsx (installed into the engine clone's src/kit/custom). Builders: build/make_plan.py, build/frame_align.py.
- Animatic: build/animatic.mp4 (sound pass, motion pass, preflight pass); room skipped the look (velocity) and `approved` exited 0.
- Released cut: reel.mp4 (31.5 s, 1080x1920), reel_square.mp4, voice stem reel.mp4.voice.flac, contact sheets reel.mp4.sheet.jpg and reel_square.mp4.sheet.jpg. Sound pass (-16.0 LUFS, voice 16.8 dB over music), motion pass (6 compositions, dominant 38 percent), transcript match 0.914.
- `director_room.py cut` run WITHOUT --score: no hard fails, the only fix is JUDGE (cut_round 1, review_round 1).
- Pinterest: pin_art.png (wordless chart: four bars, teal sliver, empty dashed AI row), pin.jpg (title "Alaska state IT office budget adds no AI for FY2028", number $45,958.1K, label "state IT servers and licenses, FY2028", kicker "OMB change records"). Route from pinterest_route.py: link https://alaskaaihq.com/, board null ("no page matches better").

## Next step (`director_room.py status 2026-12-17-velocity-3`)
- "fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores reel.mp4 (sha 81dbb00e...) and its square (sha d1f59db5...) and reviews THE AI TELLS and pin.jpg in one look.

## Track
- "Night Owl" by Broke For Free (bff_night_owl, 127.7 bpm, skip 51.44 s), bed to the last frame (no real ending). Credit: Music "Night Owl" by Broke For Free (Free Music Archive) / Licensed under CC BY 3.0. Pinterest silent.

## Narration as spoken (signed, sha bc3e514e...)
1. Forty six million dollars pays Alaska's state IT office for servers and licenses in the new budget.
2. But every new dollar on that line goes to state worker salaries and their health care.
3. So across the IT office's four budget parts, not one new change names AI or automation.
4. Still, this plan isn't final, and Alaska lawmakers open the session that takes it up January nineteenth.
5. Then on February seventeenth, the thirtieth day of session, the governor's amended budget is due.

## Map declaration
- None. The film draws no map and labels no place.

## Shots (word-keyed)
s1 chart, servers bar flares on "million", $45,958.1 THOUSAND on "dollars" | s2 OMB page insert, highlighter on "servers", FIGURES IN THOUSANDS, RELEASED DECEMBER 15TH stamp | s3 bar tip, NEW sliver glows on "dollar" | s4 SALARY $260.1 on "salaries", ALASKACARE $31.0 on "health" | s5 four change-record cards, fourth on "four" | s6 magnifier down eight rows, NONE stamp on the empty AI OR AUTOMATION row on "AI" | s7 cover, red pen circles PROPOSED on "final" | s8 calendar DEC 15, JAN 19, FEB 17, folder lands on Jan 19 on "nineteenth" | s9 hop to Feb 17 on "seventeenth", DAY 30 OF SESSION | s10 payoff: chart again, AMENDED BUDGET DUE FEB 17, empty AI row pulses on "amended", loops to frame 0.

## Open notes
- On-screen figure is $45,958.1 THOUSAND (the claim's exact value), not "$46 million": film_preflight refused "$46 MILLION" with "FACT: s1 label '$46 MILLION' shows 46, which no claim or spoken line carries" (it does not read "forty six" as 46). The judge may weigh voice "forty six million" against screen "45,958.1 thousand".
- The three smaller OIT bars are drawn to scale from C08, C09, C10 (claims.json, not in the brief's claim list) with no numbers on them.
- Voice timing mismatch, for the kit sheet: `deck_reel.py --measure` voiced takes of 6.13/5.15/6.21/6.04/5.42 s into .tmp/reel-voice; `voice_takes.py <job>` (run to get result.json for `submit voice`) then voiced a fresh set into the job folder with the same digests but 5.50/4.81/6.18/6.05/5.82 s, and the room locked those. `video_kit.py prep` read the cache and refused ("line l1 runs 6.13s from 0.15s, past its end_s 5.65"). Fixed by copying the locked takes into the cache (build/sync_takes.py; old cache files kept in build/old_cache). The sheet should say how to get result.json from the measure takes without a second voicing.
- `video_kit.py voice` refused "line 5 needs 6.1s, its scene gives 5.7s" at length 31.01; plan length_s raised to 31.5 (1.4 s tail after the last word).
- Kit tag set to "" and the component draws its own 48 px "FROM OMB BUDGET RECORDS" tag plus a source footer below the square window, because the kit tag rendered well under 48 px.

## A caption writer must not claim
- That AI is absent from the whole state budget (C12 covers the four OIT components' FY2028 change records only), or that the governor took any AI position.
- That the vacancy deletions (C16, C17) are tied to AI. No total budget figure. That February 17th is the next step (February 2nd, the supplemental, comes first).
- Say "about $46 million" or "$45,958.1 thousand", never another rounding.

## Gemini takes left
- reel_voice.spent: 5 post, 32 run (run includes other editions). 13 left for this post by the ledger. The voice_takes.py job probably paid 5 more run takes (the run count went from 8 to 13 while it ran) that the post ledger does not show. No re-voice used (2 left).

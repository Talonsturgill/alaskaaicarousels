# handoff: 2026-12-17-velocity-3, FIX stage 2 (voice, replan, render, cut 2) done, STOP for the judge

## Done and locked
- Voice: one measure pass (`deck_reel.py --film x --measure`), 4 paid takes (line 2 was cached). result.json built FROM those cached measure takes (build2/make_result.py), whisper_words.json from faster-whisper on the same files ("$46" split into forty/six). No voice_takes.py, so no second voicing and cache and locked takes agree.
- Re-voice 2 of 2 used, with NO new Gemini take: the whisper lock set each line's end_s at its last word, 0.16 to 0.42 s before the take ends, and `video_kit.py prep` refused every line ("line l1 runs 6.48s from 0.15s, past its end_s 6.29"). The same takes were re-locked with each line's last word end set to its take's end. voice_sha 1cc291dd..., 29.97 s, about 165 wpm. FOR THE KIT SHEET: `--words` lock and prep's end_s check disagree; prep also aligns its own word times (up to 0.48 s later than whisper on line 1), so the custom shot keys to the locked whisper times (build2/custom/V3Times.ts) and each kit chip event carries the offset_s that moves prep's time onto them (build2/make_times.py).
- Plan: scene_plan.json (old one is scene_plan_cut1.json), 12 shots, 31.4 s, validate PASS 0 notes, film_preflight 100/92 (also with the animatic), plan_sha b2750b04... Builder build2/make_plan2.py, kit build2/kit.json, custom shot build2/custom/V3Ledger.tsx + V3Times.ts (installed into the engine clone).
- key_idea_metaphors.chosen: the empty AI OR AUTOMATION row, reason written into the plan (it IS the finding, C12). It is the cast's protagonist (objective: win one new FY2028 dollar for AI; obstacle: every new dollar goes to salary and AlaskaCare); it reaches for the new money (s3), holds out its slot as pay fills (s5), rises into the scan and comes up empty (s7), sits empty inside the plan (s11), pulses under the session date (s12).
- Animatic build2/animatic.mp4 (sound pass, motion pass, dominant 35 percent) submitted; room skipped the look; `approved` exit 0.
- Released cut: reel.mp4 (sha 8172ac03..., 31.4 s, 1080x1920), reel_square.mp4 (sha 10fa1671..., 1080x1080), voice stem reel.mp4.voice.flac (and reel_square.mp4.voice.flac), contact sheets reel.mp4.sheet.jpg and reel_square.mp4.sheet.jpg, pin.jpg (pin_art.png). Both cuts: sound pass, motion pass. Measured -15.9 LUFS integrated, true peak -3.3 dBTP, voice 17 to 18 dB over music. Transcript match 0.927.
- `director_room.py cut` (no --score) exit 0, no hard fails, only fix JUDGE. Because this was review round 3 of 3, the room recorded "released_at_cap": true with this cut and moved to round "passed" with total 0: the judge's score has not been taken. The judge must still score this cut (and may compare cut 1).
- Cut 1 kept: reel_cut1.mp4 (+ .checks.json, .reel.json, .voice.flac, .sheet.jpg, .sfx.json), reel_square_cut1.*, pin_cut1.jpg, pin_art_cut1.png.

## Next step (`director_room.py status 2026-12-17-velocity-3`)
- round "passed": "a passing verdict (or the round cap release of the best cut ...) is recorded; the video may go to the upload helper". The video-judge still scores reel.mp4 and reel_square.mp4 and reviews THE AI TELLS and pin.jpg in one look.

## Fix list, how each item was met
- A1: -15.9 LUFS (sound_check target -16 for narrated video).
- A9: track bff_night_owl "Night Owl" (Broke For Free), skip 161.5 s, real_ending true; its real ending lands on the last frame (no fade). 10 of 11 cuts on beat.
- T4: every text drawn inside x 140 to 880, y 260 to 1100; kit captions at y 1130 to 1234; tag hidden; no footer, no source tag, no IN THOUSANDS label.
- T5: all text 48 px or larger; key numbers 90 to 100 px (s1, s2, s5, s8, s12). NOT FINAL stamp 84 px (a word, not a number).
- Screen and voice numbers: REFUSED BY THE GATE as written. film_preflight (and submit animatic) refuse "$45,958,100", "$291,100", "$260,100", "$31,000" and "$0": "FACT: s2 label 'FY2028 GOVERNOR $45,958,100' shows 45,958,100, which no claim or spoken line carries" (the room's claims are the brief's, in thousands; C07 is not in the brief either). So the screen shows the claims' exact values with the unit on the number, never a separate label: "$45,958.1 THOUSAND DOLLARS", "SALARY $260.1 THOUSAND", "ALASKACARE $31.0 THOUSAND", "$45,958.1K" in s8, and NONE for the AI row. No total increase is shown. For the kit sheet / orchestrator: the fix list and the FACT gate conflict; a brief claim carrying the dollar form would let the next film show $45,958,100.
- hook Q4: frame 0 shows $45,958.1 THOUSAND DOLLARS, the gold bar already filling and the dashed AI row with marching dashes; the bar fills on "million".
- No collisions checked on stills of every shot (build2/stills, build2/sheetA/B/C.jpg); the background is two soft glows, no stripes; s12's date tile fades out before the opening title fades back in (loop).
- Square: a true 1080x1080 crop of the film window y 180 to 1260 (deck_reel.square_cut(y=180, h=1080)), no side bands; the tool's banded version is build2/reel_square_bands.mp4. For the kit sheet: `video_kit.py voice --square-out` always takes y 70 to 1290 and pads 62 px bands each side.

## Track
- "Night Owl" by Broke For Free (bff_night_owl, 127.7 bpm, skip 161.5 s, real ending). Credit: Music "Night Owl" by Broke For Free (Free Music Archive) / Licensed under CC BY 3.0. Pinterest silent.

## Narration as spoken (signed, lines_sha256 38eed084...)
1. Nearly forty six million dollars for Alaska state IT servers adds not one new dollar for AI.
2. But every new dollar on that line goes to state worker salaries and their health care.
3. So across all four parts of the state IT office, no new change names AI or automation.
4. Still, every one of these numbers sits in the governor's proposed budget, not a final one.
5. So Alaska lawmakers take up the whole plan in the session that opens on January nineteenth.

## Map declaration
- None. The film and the pin draw no map and label no place.

## Pinterest
- pin.jpg: title "Alaska state IT office budget adds no AI for FY2028", number $45,958.1K, label "state IT servers and licenses, FY2028", kicker "OMB change records"; art pin_art.png (wordless: gold servers bar, three slate bars to scale from C08 to C10, empty dashed AI row). Route (pinterest_route.py): link https://alaskaaihq.com/, board null ("no page matches better").

## A caption writer must not claim
- That AI is absent from the whole state budget (C12 = the four OIT components' FY2028 change records only); any AI position for the governor; the vacancy deletions (C16, C17) tied to AI; any total budget figure; February 17th as "the next step" (February 2nd comes first); "taxpayer" money.
- Say "about $46 million", "nearly $46 million" or "$45,958.1 thousand", never another rounding. January 19th written "January 19th".

## Gemini takes left
- reel_voice.spent: 9 post, 36 run. 9 left for this post, 24 for the run. Re-voices 2 of 2 used.

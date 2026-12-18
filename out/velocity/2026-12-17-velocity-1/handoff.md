# handoff: 2026-12-17-velocity-1, FIX stage (picture only, after the cap) done, STOPPED for the video-judge

## FIX stage (2026-12-18): cut 3, picture only
- New cut: `reel.mp4` sha256 a41327aef47da00a6cbe3f8e680db2acc8791293ec21c783724b392574624fb6, `reel_square.mp4` sha256 ca74b8546fcc59fce2f1eff7f775c8b8cee24a102b723efd0d6b5f399b476c0d, stem `reel.mp4.voice.flac`, sheets `reel.mp4.sheet.jpg` / `reel_square.mp4.sheet.jpg`. Silent picture `build/reel_fix_silent.mp4` from `build/film_fix.json` (film_remix.json with `kit.tag: ""`, everything else identical) and `build/custom/V1Film.tsx` (copied alone into the engine's src/kit/custom; no install, no npm). Old component kept as `build/V1Film_cut2.tsx.bak`.
- Unchanged: narration, voice (sha 9b3b83e2, 0 Gemini takes), plan (neither scene_plan.json touched), music (reel.mp4.reel.json: bed_offset_seconds 203.42, real_ending true, credit Music "Spark" by Vexento ... CC BY 4.0).
- Checks: both checks.json carry the NEW shas; sound and motion pass on both (-16.0 LUFS, true peak -2.9 dBTP, voice over music 16.5 dB, 13 cuts / 12 compositions, live motion median 0.080 vertical, 0.114 square). `director_room.py cut` (no --score): no hard fails, transcript match 0.968, square passes; only fix JUDGE. `geo_check.py check map.json`: OK.
- ROOM NOTE (read this): the cut ran at review_round 4 past the cap 3, so the room logged THIS unscored cut as "released at the round cap" (round passed, total 0, sha a41327ae...). The judge must score it. If it scores below cut 2's 58, restore the `_cut2` files to their names (then cut 2's sha f52dfba1... and its verdict match again) and record that verdict; the room's last event will still name a41327ae until a `cut` is run on the restored file.
- Fallback files: cut 2 (released, scored 58): reel_cut2.mp4, reel_square_cut2.mp4 and sidecars reel_cut2.mp4.{checks.json,reel.json,room.json,sfx.json,sheet.jpg,voice.flac}, reel_square_cut2.mp4.{checks.json,reel.json,sheet.jpg,voice.flac} (copied by build/keep_cut2.py). Cut 1: the *_cut1 files, untouched.
- Square: `video_kit.py voice --square-out` always pillarboxes (deck_reel square_filter scales the window y 70 to 1290 into the square with blurred side bars; no flag changes it). For a true square, `build/true_square.py` re-cut reel_square.mp4 from reel.mp4 as a plain crop of y 196 to 1276 (holds the slug from y 246 and the kit captions to y 1234 with 40 px or more each side), audio copied; then `cut --square` checked it. For the sheet: the square tool has no true-square mode.

### Fixed, item by item (frames checked on full 1080x1920 frames of reel.mp4 at 2 fps in build/fix_check/v, square at 1 fps in build/fix_check/sq, stills in build/fix_stills*)
1. T4: kit tag hidden (`kit.tag ""`); my own slug top-left: ILLUSTRATION (50 px) x 120 to 556, y 246 to 312, and VIA JUNEAU INDEPENDENT (50 px) x 120 to 896, y 320 to 386, on every frame (26.0 s checked: text ends x 817). DATA CENTERS? card now x about 130 to 590 (3.0 s). HOUSE AND / SENATE and EXECUTIVE / BRANCH are two-line chips inside x 147 to 893 incl. the truck (15.0 s). JANUARY calendar x 140 to 440 (34.0 s). JUNEAU label x 672 to 880 (26.0 s). $500 MILLION tag x 132 to 895, text 178 to 848. N compass moved to x 780.
2. T5: every word I draw is 50 px or more (Chip default 50, two-line where long); $500 MILLION 94 px; the page heading is three stacked words DATA / CENTER / RULES at 62 px on the page and is drawn only when the page is at scale 0.79 or more (on screen 49 to 118 px); a smaller page carries no words. s5 shows DATA CENTER RULES as a 50 px banner over the map (11.0 s). North Slope note is SHADING / ILLUSTRATIVE, 50 px light on a dark chip beside the shading (28.0 s). Payoff page heading about 50 px, uncropped (34.0 s). The notepad writing is 52 px.
3. AI tells. clean_lettering: s1 location chip is two lines (GOVERNOR'S HOUSE / JUNEAU) on the lectern front below the face, s2 shows it above the house and fades; snow is drawn under all labels. JUNEAU sits left of and below its pin over the Gulf with a dark halo, pin and label unchanged as points (map.json unchanged, geo OK). s13 bubbles land above his head between the calendar and the page, never on the heading. no_generic_people: s9 redrawn as two seated men in profile facing each other across a table, on chairs, the governor in a lighter slate suit with a rim line against a warm wall, whole ties, drawn hands with fingers (Person hands are now drawn hands everywhere). s13: he holds the page up beside his face with his right hand; face visible through the payoff hold (34.0, 35.5 s). polish: s12 ground and mountains widened past the truck (edge columns sampled at 29.5, 30.5, 31.0 s: no dark strips), foreground drifts and spruce fill the lower frame; s9 bubbles float between the two men, the painting is gone (a window sits right, clear of them); bottom of frame filled: s5/s11 sea with the real graticule through akProject, s6 chamber floor and carpet, s9 wainscot, rug and plank floor; square is a true crop.
4. hook_answered: s4 page types DATA / CENTER / RULES from "interested" (7.77 s) and is complete by 8.4 s at about 84 px; s5 opens on the same words as a 50 px banner. verb_objective_obstacle s9: the table holds only an empty dashed outline (no folder). adds_beyond_words s3: the badge reads TUESDAY / PRESS CONFERENCE (C04), the notepad "Governor's House" and "Q: data centers, AI?"; the outlet name is only in the slug now. one_signal_per_word: in s11 the pin and JUNEAU are on the map from the first frame, only the tag lands on "million" (26.0 s).
5. Kept: 1.5 s first change, cuts and beat snap (same plan), E1 entrances, carries (the page's words carry s4 to s5 to s6 to s7 to s8), 6 effects. Loop: last frame is frame 0's house, lectern and press in the same framing, now with the page held, the bubbles and the calendar (as cut 2 had them).

### Still open (not this stage)
- S2 (hard): l5 "Yet he pointed to..." and l6 "So he hopes..." are AND THEN links in the signed words; fixing them needs a re-sign and a re-voice (1 revoice left). Also open for the same reason: stake_line, links_but_therefore, hook_test Q2, length_l3 (35.83 s, needed for the 1.33 s tail after line 6).
- Kit captions are drawn by the kit; a long chunk ("with the Department") can run x 113 to 907, a few px past x 120 to 900. Not mine to move.
- s7: the TBD stamp box's lower corner meets the caption box top near y 1125.

### Next step (`director_room.py status 2026-12-17-velocity-1`)
"a passing verdict (or the round cap release of the best cut: three for velocity, five otherwise) is recorded; the video may go to the upload helper". The video-judge still owes the scored look and the second AI tells round on reel.mp4 a41327ae... (film_review.json rounds 1; velocity_publish wants 2). Compare with cut 2 (58) and keep the better one.

### Gemini takes
0 spent this stage. Post: 7 of 18 spent (11 left). Run: 36 of 60 (24 left). Revoices used 1 of 2.

(Everything below is the remix and build handoffs, still true except where the fix above replaces the picture and the cut shas.)

## REMIX stage (2026-12-18): the released cut lands the track's real ending
- Released (room cut_round 2, review_round 2 of 3): `reel.mp4` sha256 f52dfba19d063e4b4db8c3b0cadc820b6bf45e2570c9ef3d0eda5eff9f8ab4c3, `reel_square.mp4` sha256 656ac72b0fbf619b4e8a3c6d9bd0e4f367568d8a527a53eadeb1c6d71e61ed98, stem `reel.mp4.voice.flac`, sheet `reel.mp4.sheet.jpg`. Same picture (build/reel_silent.mp4), same locked voice (sha 9b3b83e2), plan sha 7949887045299a783c2830dd36233f133b347586a04d7e56322710c2f23f92de unchanged; neither scene_plan.json edited.
- Music block (build/film_remix.json; build/film.json untouched): track vexento_spark ("Spark", Vexento, CC BY 4.0, same credit), skip_s 203.42, fade_s 0.12, real_ending true, drop_at_s null, ending "The track's real ending lands on the last frame.", edits_on_downbeats true. beats/downbeats left as in cut 1 (same grid phase within 0.02 s, per the brief). reel.mp4.reel.json: bed_offset_seconds 203.42, real_ending true, music_log "kept", music "Spark". No --music-skip pass-through needed. Log: build/remix_voice.log.
- Checks: sound and motion pass on both cuts. Vertical: integrated -16.0 LUFS (narrated target -16), true peak -2.9 dBTP, bed first 80% -20.5 / last 20% -23.2 (jump -2.7 dB), voice over music 16.5 dB (mix log 18.0), longest silence 0.0 s, 13 cuts, 12 compositions. `director_room.py cut` (no --score): no hard fails, transcript match 0.968, square passes; the only fix is JUDGE.
- The last 2 s: the voice ends at 34.46 s; the last hit (track ~235.0 s) lands at film ~31.6 s under line 6. Reel momentary: 34.3 s -14.7 (voice), 34.6 -21.2, 34.9 -43.4, 35.3 -41.4, 35.6 -43.9. Source at the same spots (track 237.8 to 239.0): -34.4, -33.7, -34.4, -34.9, -37.5, decaying to -44.4 at 239.6. So the tail is the ending's own decay under the mix gain with a 0.12 s edge fade, no long fade and no mid-note cut-off. Cost: the drop at 8.67 s is gone.
- Fallback, cut 1 (2.04 s fade of a sustained section, real_ending false, sha db72a895...8c95 / 47873fc3...a59): reel_cut1.mp4, reel_square_cut1.mp4, reel_cut1.mp4.voice.flac, reel_square_cut1.mp4.voice.flac, reel_cut1.mp4.checks.json, reel_square_cut1.mp4.checks.json, reel_cut1.mp4.reel.json, reel_square_cut1.mp4.reel.json, reel_cut1.mp4.sfx.json, reel_cut1.mp4.sheet.jpg, reel_square_cut1.mp4.sheet.jpg.
- For the sheet: reel_square.mp4.checks.json was not rewritten by `video_kit.py voice` (it still carries cut 1's square sha 47873fc3); `cut --square` checked the new square itself. Each `cut` run takes a review round: this remix used round 2 of 3.
- Next step (`director_room.py status 2026-12-17-velocity-1`): "fix what the last cut's notes name, render again and run `cut` until it passes"; the video-judge scores reel.mp4 first.
- Gemini takes: 0 spent this stage. Post: 7 of 18 spent (11 left). Run: 36 of 60 (24 left). Revoices used 1 of 2.

(Everything below is the build stage's handoff, still true except where the remix above replaces the music ending and the cut shas.)


(The first build producer's voice-gate handoff is kept in build/handoff_build1_voice_gate.md.)

## Done and locked
- Voice: line 1 voiced once from the signed sign2 line (1 paid take, `.tmp/reel-voice/ca1b549d48565b0b73fd.wav`, 6.16 s, heard match 0.93 with "Juno"). Lines 2 to 6 came from the cached takes. `result.json` and `whisper_words.json` (faster-whisper base.en, same method as before). "centers" starts at 2.89 s with the lead, so H3 clears.
- The voice was locked twice. The first lock (34.13 s) passed, then `video_kit.py prep` refused it: "line l1 runs 6.16s from 0.15s, past its end_s 5.97" (the same on l2, l3, l4 and l6). Whisper ends each line's last word 0.2 to 0.45 s before its take ends. validate holds the plan's end_s to within 0.10 s of the words, and prep wants the take to end by end_s + 0.15. Fix: `revoice --to voice --lines 1` (no new audio, no word changed), then the same takes re-submitted with `whisper_words_tail.json`, where each line's last word ends at its take's end. Locked at 34.50 s, voice sha 9b3b83e2. **Revoices used: 1 of 2.** For the sheet: a `--words` lock and prep disagree whenever whisper ends a line before the take does.
- Also for the sheet: deck_reel's film mix refuses a last line that doesn't end 1.3 s before the film ends ("line 6 needs 5.8s, its scene gives 4.5s"). So the plan's length_s is 35.833 s, a 1.33 s payoff tail after "January" (L1 allows 2.0). The preflight loses length_l3 for it (2 points): estimate 98, pass.
- Plan: `scene_plan.json` (13 shots, built by `build/make_plan.py`), validate clean. Track vexento_spark (Vexento "Spark", CC BY 4.0) from `video_kit.py music`. Cuts snapped, 11 of 12 on the beat. Kit `build/kit.json`. Custom shot `build/custom/V1Film.tsx` plus `V1Times.ts` (word times from the locked voice_timing, written by `build/gen_times.py`), installed in the engine clone with V2Film and V3Film kept.
- Animatic `build/animatic.mp4`: sound and motion pass, preflight 98 with `--animatic`. `submit plan` and `submit animatic` accepted. `approved` exits 0.
- Released cut (round cut, cut_round 1): `reel.mp4` (1080x1920, 35.83 s), `reel_square.mp4` (1080x1080), voice stem `reel.mp4.voice.flac`, contact sheets `reel.mp4.sheet.jpg` and `reel_square.mp4.sheet.jpg`, `pin.jpg` (from `pin_art.png`), `map.json`. `director_room.py cut` (no --score): sound, motion and the square cut all pass, transcript match 0.957, no hard fails. The only fix listed is JUDGE (the cut is unscored).
- Music credit: Music "Spark" by Vexento (auboutdufil.com) / Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video. Pinterest is silent.

## Next step (`director_room.py status 2026-12-17-velocity-1`)
Round cut: the video-judge scores reel.mp4 (contact sheets, frames, transcript and pin) and reviews THE AI TELLS in the same look. Then status says: "fix what the last cut's notes name, render again and run `cut` until it passes".

## Narration as spoken
1. December 15th, Alaska's governor fielded data centers and AI questions, the Juneau Independent reported.
2. So he said he's very interested in legislation regulating data center development in Alaska.
3. But whether it comes from the Legislature or his administration, he said, is still to be determined.
4. So an executive order meanwhile would need a conversation with the Department of Natural Resources, he said.
5. Yet he pointed to a proposed five hundred million dollar data center on the North Slope.
6. So he hopes public and industry voices converge in the legislative session that opens in January.

## Picture (13 shots)
1. The Governor's House porch in snow, with the press in front. This is frame 0 and the payoff frame, so the film loops.
2. The governor catches two question cards: DATA CENTERS? and AI?
3. A reporter's notepad and a Juneau Independent press badge.
4. Overhead on a desk: a blank page headed DATA CENTER RULES.
5. The Alaska map with a ruled grid and a STATEWIDE chip.
6. The Legislature's chamber and the governor's desk (HOUSE AND SENATE, EXECUTIVE BRANCH), with the page swinging between them.
7. A TBD stamp on the page.
8. A dashed EXECUTIVE ORDER folder with a "?".
9. A table with a DNR official.
10. The governor points north.
11. The map from Juneau to the North Slope, with a "$500 MILLION PROPOSED" tag.
12. Public (parkas) and industry (hard hats) raise speech bubbles.
13. The bubbles meet on the page and a calendar shows JANUARY (month only).

"SOURCE: JUNEAU INDEPENDENT" is on every shot, and the ILLUSTRATION tag is on.

## Map declaration (`map.json`, `geo_check.py check` OK)
- Projection: conicEqualArea, parallels [55, 65], rotate [154, 0], center [0, 50], scale K = 1607.2247, translate [0.33899924254783337 K, 0.3729431338859395 K] (map w 920).
- One label: Juneau ("JUNEAU") at local x 828.38, y 324.83 (gazetteer GNIS 1404263, through akProject).
- The North Slope isn't in the gazetteer, so it has no place label. It is shown as shading north of 68.5 N, marked "NORTH SLOPE SHADING IS ILLUSTRATIVE".

## Open notes
- Pin: title "Alaska's governor eyes data center legislation, author still TBD", number "$500 million", label "proposed North Slope data center he cited", kicker "Juneau Independent reports". pinterest_route gives the link https://alaskaaihq.com/ and no board ("no page matches better"). The compose step draws the apostrophe curly.
- Weak spots the judge may mark: the length is 35.8 s (over the 35 s L3 limit), the figures in s9 are small, and the bottom third of the vertical frame is plain background on the map and interior shots.

## Caption writer must not claim
- The $500 million as the project's cost. Only "a proposed $500 million data center" he referenced, attributed.
- That the governor proposes to regulate AI. AI was only in the question.
- "where and how data centers get built".
- Any governor statement or transcript.
- January 19th, or any session date beyond "January".
- AIDEA, budget, OIT or power bills.
- A site location on the North Slope.

## Gemini takes
Post: 7 of 18 spent (11 left). Run: 36 of 60 spent (24 left).

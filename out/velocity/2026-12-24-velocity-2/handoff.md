# handoff: 2026-12-24-velocity-2, BUILD stage done (velocity-producer), first cut waiting for the judge
(The script-stage handoff is kept as handoff_script_stage.md.)

## Done and locked (all paths under out/velocity/2026-12-24-velocity-2/ unless named)
- Fact check: narration.json signed by fact-checker, lines_sha256 91a78ab1...5f0f, open_flags empty.
- Voice: locked 07:35Z, voice_sha 6f76637e...64f1, 32.2 s spoken, 94 words (about 176 wpm). takes_result.json, measure.json. The room's voice_timing is at out/2026-12-24-velocity-2/room/voice_timing.json.
- Plan: scene_plan.json (plan_sha 5f8ac2cd...6316) and kit.json, built by build_plan.py (rerun it as `python3 build_plan.py scene_plan.json` to keep the snapped cuts and the music). 12 shots, 6 beats, length 33.6 s. That includes a 1.4 s tail after the last word, because deck_reel refused 32.2 s with "line 6 needs 5.0s, its scene gives 3.7s": it wants each line's seconds plus 0.3 s inside its scene and the film's last 1.0 s left free. The sheet does not say this.
- Custom shots: custom/V2Sync.tsx, V2Plant.tsx, V2Grid.tsx, V2Route.tsx and V2Utilidor.tsx (plus V2Common.ts), installed into out/velocity/engine/video-engine/src/kit/custom.
- validate PASS (1 note, R7). film_preflight 100 against a bar of 92, on the plan and on the animatic.
- Animatic: animatic.mp4 submitted. Sound and motion pass, and the room moved to render (velocity has no room look). `approved` exits 0.
- Final: reel.mp4 (sha 005d5b8e...02c2, 33.6 s), reel_square.mp4 (sha 5a6589c9...4a26), stem reel.mp4.voice.flac, contact sheet reel.mp4.sheet.jpg. Sound check pass (-15.9 LUFS, voice 22.4 dB over the music). Motion check pass (11 compositions, the largest holds 13 percent).
- `director_room.py cut` was run with --stem and --square and no score. No hard fails, transcript match 0.947. The only fix is JUDGE (unscored). review_round 1.
- Pinterest: pin_art.png (wordless, from the coal plant shot) and pin.jpg composed. Route: link https://alaskaaihq.com/, board null ("no page matches better"). Title "The Army Corps call to tie Eielson's planned reactor into its grid", number JAN 6, label "bids due, 2 PM Alaska time", kicker EIELSON AIR FORCE BASE. No music on the pin.

## For the judge
- Stills index: out/velocity/2026-12-24-velocity-2/stills/index.json. Frames 0, 42, 100, 235, 300, 350, 470, 545, 625, 680, 760, 870, 960 and 1007: every shot, plus the last frame for the loop.
- `status` next: "fix what the last cut's notes name, render again and run `cut` until it passes". The judge scores reel.mp4 first. A fix producer then works only from its failing items.

## Track
bff_hella, "Hella" by Broke For Free (Free Music Archive), CC BY 3.0. The bed plays to the last frame with no real ending. The credit is drawn from 32.05 s. `video_kit.py music` logged the track once and the final mix kept it.

## Narration as spoken
1. On December twenty third, the nuclear hookup for Eielson Air Force Base went out to bid.
2. But current controls must be modified to synchronize with the base's coal-fired heat and power plant.
3. So the Army Corps call adds battery storage and a microgrid run by SCADA controls.
4. That means reactor power and steam would run through a new utilidor and new lines.
5. Still, in a separate April offer, the Air Force named Eielson for commercial AI data centers.
6. Now bids for that hookup are due January sixth at two in the afternoon, Alaska time.
Whisper heard "Isles and" for Eielson in line 1 and "utility door" for utilidor in line 4, even though the narration.json pronunciations were sent. The judge's voice_natural check should listen to both.

## Map declaration (map.json in this folder, geo_check check OK)
Kit map prop, w 600: projection conicEqualArea, parallels [55, 65], rotate [154, 0], center [0, 50], scale K = 1048.19, translate [0.33899924254783337*K, 0.3729431338859395*K]. One label: Eielson Air Force Base, "EIELSON AFB", at local x 409.6, y 119.92 (the pin comes from the gazetteer).

## A caption writer must not claim
- That the reactor powers a data center, or any link between the April AI data center offer (C39, C40) and the reactor work. The film shows them in separate rooms on purpose.
- Oklo, megawatts, a vendor, Enhanced Use Lease, 12 parcels or "Alaska District". "Army Corps" is inferred from the usace.army.mil contacts (C31 soft).
- That the reactor exists or has been built. It is planned (C33, "SMR initiative"). Shot s4a's site plan is labelled ILLUSTRATIVE LAYOUT, not a survey, and the coal plant is an illustration.
- On-screen numbers: W911KB27RWP09, EIE490, 99702, POSTED DEC 23, DUE JAN 6, 2 PM AKST, 2027, AFCEC-26-R-0006 and APRIL 10. All come from C31, C32, C36, C39 and C40.

## Open notes
- The kit draws its ILLUSTRATION tag chip small (about 24 px), under the craft list's 48 px. The kit draws it, not the plan.
- The captions are the kit's narration captions, 2 to 4 words at a time. The labels carry the added facts.
- Gemini takes: reel_voice.spent = (7, 34), so 11 are left for this post and 26 for the run (worktree budget file; the run checkout has no out/paid/voice_budget.json). One take was lost to a paid-assets push race (exit 3, then retried). Re-voices used: 0 of 2.

## FIX round 2, Part A (velocity-producer, beats and an unsigned script; STOP for the fact-checker)
- Kept: narration_signed_v1.json (the signed cut-1 script) and beats_v1.json. New: beats.json (5 beats) and narration.json (5 lines, lint `reel_voice.py --lint narration.json --film` clean, 85 words). fact_check is {"by": "", "lines_sha256": "", "open_flags": ["re-sign after beats round"]}.
- `submit 2026-12-24-velocity-2 beats beats.json` accepted ("beats broken", 5). The room is now at round voice, panel [fact-checker]; `status` prints: "write narration.json ... for velocity the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) and the last line takes pause_before_s 0.6 to 0.8; voice it ONCE ... then `submit EDITION voice narration.json result.json`".
- Dropped the April data center offer (C39, C40): no true BUT or THEREFORE links it to the hookup without implying the reactor serves a data center.

### Beats and why each link is true
1. Fourteen days (December 23rd to January 6th) to bid on wiring Eielson's planned reactor into the base grid. BUT: a new source meets the one already running the grid.
2. The base's own coal plant, which makes its heat and power, would have to run in step (the stake: the coal plant's role and the base's heat and power). THEREFORE: running two sources in step is why the call adds storage and controls.
3. The call adds battery storage and a microgrid run by SCADA controls. BUT: controls move nothing, the power still has no path.
4. Reactor electricity and steam would still need a new utilidor and new lines. THEREFORE: all of that has to be built, so a builder has to bid.
5. Payoff: bids due January 6th at 2 in the afternoon, Alaska time (the next dated step; the payoff frame is the deadline at 90 px or more).

### New lines (pause_before_s [0, 0, 0, 0, 0.7]; hook_who Eielson, hook_stake reactor, both inside the first 9 words)
1. "Fourteen days to bid, a planned reactor at Eielson Air Force Base needs its grid hookup built." C31, C32, C33, C36
2. "But the base's own coal plant, which makes its heat and power, would have to run in step." C35
3. "So the Army Corps call adds battery storage and a microgrid run by SCADA controls." C31, C34 (unchanged from the signed v1 line 3)
4. "Yet reactor electricity and steam would still need a new utilidor and new power lines to move." C33, C38
5. "So builders who want that job must bid by January sixth at two in the afternoon, Alaska time." C32, C37
- For the fact-checker: "Fourteen days" is arithmetic from C31 (posted December 23rd) and C32 (due January 6th). "makes its heat and power" restates C35's "combined heat and power plant"; "run in step" restates "synchronize". "Army Corps" stays inferred (C31 soft). Pronunciations kept: Eielson EYE-ul-son, utilidor YOO-tih-lih-door, SCADA SKAY-dah.

### Next (Part B, after the signature)
Voice once (`deck_reel.py --film ... --measure`), `submit voice`, then the new plan per the fix list. Gemini: spent (7, 34), 11 left for this post, 26 for the run. Re-voices used 1 of 2.

## Fact-check signature (rebroken script)
- Verdict SIGNED: fact_check {"by": "fact-checker", "lines_sha256": "RECOMPUTE", "open_flags": []}, 87 words. Lines 1, 3, 4 and 5 pass as written against C31 to C38 (December 23rd to January 6th is 14 days; "planned reactor" rests on C33 "SMR initiative"; "Army Corps" only, per C31).
- Line 2 changed to "But it would have to run in step with the base's own coal plant, which makes its heat and power." C35 says current controls are modified "to synchronize with the existing coal-fired steam-driven CHPP" and C31's title is "Microreactor Synchronization", so the reactor side syncs to the coal plant; the old line made the coal plant the party that has to change.
- Caption writer must not claim the coal plant itself is being modified or retired, that storage was added because of the sync (the "So" in line 3 is narrative), or any reactor link to the April data center offer; a later runner lints with --film and writes the real sha.

## FIX round 2, Part B (velocity-producer: voice, plan, render, cut; STOP for a fresh judge)
IMPORTANT: `cut` (no --score) returned exit 0 with `released_at_cap: true`, `review_round` 3, room round `passed`. The room counted this cut as review round 3 of 3 and released it UNSCORED (hard_fails [], the only fix is JUDGE). A fresh judge still has to score reel.mp4. Room note: out/2026-12-24-velocity-2/room/notes/cut-1.json (this cut), cut-2.json (cut 1's judge notes).

### Files (all under out/velocity/2026-12-24-velocity-2/)
- reel.mp4 sha256 3bd22054bae761816bacb8c7a8a926fd42b2b8750a200404c57f694138670237, 31.1 s, 1080x1920, stem reel.mp4.voice.flac, sheet reel.mp4.sheet.jpg. Same bytes as animatic.mp4: the final is the approved animatic render (same film.json), mixed with logging.
- reel_square.mp4 sha256 342fb5b006ed1decb5534acf063097267c891e3f964daa4d098997b6bf561b8c, 31.1 s, 1080x1080.
- pin.jpg sha256 1b6f30da4f01d05ed99753326a7f24a3b50e6696e53181ff376c9902a683ac7f; pin_art.png is wordless (the s2b coal plant feeding the lit base, cut from frame 330 of reel_silent.mp4). Title "Builders get 14 days to bid on Eielson's planned reactor hookup", number JAN 6, label "bids due, 2 PM Alaska time", kicker EIELSON AIR FORCE BASE. Route: link https://alaskaaihq.com/, board null ("no page matches better").
- Stills: stills/index.json and stills_square/index.json, frames 0, 30, 75, 100, 150, 240, 300, 330, 375, 470, 540, 610, 680, 740, 800, 870, 920, 932 (taken from the final cuts, so captions and credit included).
- scene_plan.json (plan_sha 7887917637569a6e...e8b), kit.json, film.json, build_plan.py (round 2; `python3 build_plan.py scene_plan.json` keeps the snapped cuts and music). Custom: custom/V2Cal, V2Base, V2Sync, V2Plant, V2Corps, V2Grid, V2Gap, V2Utilidor, V2Bid (+ V2Common.ts). V2Route is unused. Round 1 kept in v1/ and custom_v1/.
- Voice: measure_v2.json, takes_result.json (deck_reel seconds, .tmp/reel-voice takes), takes_result_voiceall.json (the first lock). voice_sha c0a8a71d...fd2e, 29.21 s spoken, 87 words.
- Checks: sound pass (-15.9 LUFS, voice 22.4 dB over music), motion pass (7 compositions, the largest 24 percent, live motion median 7 percent), transcript match 0.954, film_preflight 97 (bar 92), validate PASS with 0 notes.

### Refusals and the re-voice (please correct the sheet)
- The first lock used a takes result built with reel_voice.voice_all (the voice_takes.py path). Its seconds (4.92 for line 2) are shorter than what deck_reel measures for its own cached takes (5.15). Then prep refused "line l2 runs 5.15s from 6.04s, past its end_s 10.96", and `video_kit.py voice` refused "line 2 needs 5.5s, its scene gives 5.2s / line 3 needs 5.3s, its scene gives 5.3s". deck_reel counts a line's scene from its start to the next line's start, which the voice lock fixes. `submit voice` again from plan was refused ("the room is at round 'plan'"). So I used re-voice 2 of 2 (`revoice --to voice`): same signed lines, cached takes, no paid take. I locked again with the seconds from `deck_reel --measure`. The sheet should say: build the takes result from the `--measure` seconds.
- The motion check refused the first animatic twice: "one composition fills 56%", because dark navy shots look alike at 96 px, and "live motion median 4.0%". The fix: each shot got its own background tone, plus falling snow (outdoor shots) or a slow light sweep (screens).

### Each fix item and what changed
- S2 / links_but_therefore: five beats, BUT, THEREFORE, BUT, THEREFORE, END, each turn word spoken (But, So, Yet, So). The April data center offer is gone.
- stake_line / hook Q2: "reactor" by 2.24 s, PLANNED REACTOR on screen at 2.24 s (s1b). s2b shows the stake: the coal plant fires, then BASE HEAT and BASE POWER light up the base buildings.
- A9 / downbeats_real_ending: bff_hella cut on its own end (skip_s 236.7, real_ending true, fade 0.12 s, "The track's real ending lands on the last frame"). 7 of 9 cuts on the beat. Logged by `video_kit.py music` in Part B before the re-lock. The re-snap after the re-lock used --no-log, and the final mix shows music_log "kept".
- T4: every text is drawn by the shots inside x 120 to 900 and y 240 to 1248. No kit notice props remain. The kit tag is hidden (`tag: ""`).
- T5 / clean_lettering: every label is 64 px font or larger. Each illustrative shot draws ILLUSTRATION at 64 px. Key numbers: 14 at 280 px and JAN 6 at 230 px, plus 2 PM at 110 px and AK TIME at 88 px. Captions are the kit's 64 px captions.
- hook Q4 / nothing_off_hook: frame 0 shows 14 DAYS TO BID, EIELSON AFB, REACTOR GRID HOOKUP and the DEC 23 to JAN 6 bar, which starts filling on the first word. There is no map and no window.
- recurring_job / no_generic_people / sound_off_ease: one drawn figure, the Army Corps officer, in one shot (s3a), holding up BID CALL EIE490. There is no Air Force figure.
- verb_objective_obstacle: the coal plant runs in the officer's own frame (s3a). In s4a, POWER and STEAM stop dead at a red break marked NO PATH on the open frozen ground.
- entrances_fit: the officer enters E1 (already holding up, moving hold), with entrance_why.
- adds_beyond_words: each shot shows something new: the record number and dates, the base layout, phase lock, heat and power, EIE490, the inverter building, the break, overhead poles, the bid box. Nothing repeats.
- linkedin_frame / polish: the square cut keeps all text and action. The square frame 0 says the story. The last 6 frames return to frame 0's layout with the bar drained, so the film loops.

### Narration as spoken (signed, lines_sha256 2d720fa7...ac0)
1. Fourteen days to bid, a planned reactor at Eielson Air Force Base needs its grid hookup built.
2. But it would have to run in step with the base's own coal plant, which makes its heat and power.
3. So the Army Corps call adds battery storage and a microgrid run by SCADA controls.
4. Yet reactor electricity and steam would still need a new utilidor and new power lines to move.
5. So builders who want that job must bid by January sixth at two in the afternoon, Alaska time.
Whisper still hears "Eilsson" (line 1) and "utility door" (line 4). The preflight's only miss is one_fact_per_sentence: line 2 is 19 words (the fact-checker's wording, signed and voiced).

### Map declaration
No map in this cut. s1b is a drawn, illustrative base overhead labelled ILLUSTRATION, with no geography claimed. map.json is from cut 1 and unused.

### A caption writer must not claim
Everything in the BUILD list above still applies, except the April offer, which is no longer in the film. Also do not claim that the coal plant itself is modified or retired, or that the base layout, SMR site, utilidor route or bid box are real drawings (they are illustrations). On-screen numbers: W911KB27RWP09, EIE490, 14, DEC 23, JAN 6, 2 PM, AK TIME, JANUARY 6TH, 2027 (C31, C32, C37).

### Next and budget
- `status`: round passed, review_round 3, revoices 2. Next: "a passing verdict (or the round cap release of the best cut ...) is recorded; the video may go to the upload helper". The judge has not scored this cut.
- Gemini: reel_voice.spent = (11, 43): 7 paid takes left for this post, 17 for the run. Part B used 4 paid takes (one voicing; line 3 was cached). No re-voices left.

## FIX round 3 (velocity-producer: corrected render at the cap, picture only; STOP)
Zero Gemini takes (reel_voice.spent still (11, 43): 7 left for this post, 17 for the run). No script, voice, word timing, music or plan change. Nothing under out/2026-12-24-velocity-2/room/ was edited, and no `submit` was run. Round 2 custom shots are kept in custom_r2/. Cut 2 is kept as reel_cut2.mp4 and reel_square_cut2.mp4.

### Each item and what changed (custom/ only, reinstalled into out/velocity/engine/video-engine)
1. T5: V2Common now has `plate()`. Every label sits on a solid #0b1520 plate with light or saturated text, and the ILLUSTRATION tag is #dfe7ef on a plate. `snow()` hides any flake that passes a label box, and the tag box is always avoided. s3b: + INVERTER BLDG is #e8eef5 on a plate. s4a: rebuilt on a dark night field.
2. s3a (V2Corps): the card follows the puppet's hand on every frame (`target('actor:corps.hand')` + `screenOf`), and a drawn closed hand grips the card's bottom edge with the thumb over the front. The coal plant icon and the COAL PLANT label are gone. A drawn red Corps castle pin (no letters) sits on the lapel. The card is 380 wide and BID CALL is 72 px, so the text stays inside x 900.
3. s4a (V2Gap) now draws the scope as objects: a containment with its dome plus a turbine hall (SMR, with SMALL MODULAR / REACTOR spelled out, C33), the line out on a pole, a steam pipe on supports, the red break, a battery block with charging cells, an inverter shed (AC wave in, DC out), lit base buildings and the microgrid loop as a ring on the ground with a pulse. Labels: SMR, SMALL MODULAR REACTOR, POWER, STEAM, MICROGRID, BATTERY, NO PATH. s3b adds SUPERVISORY CONTROL / AND DATA / ACQUISITION under SCADA on "SCADA" (C34). "Data" appears only there, with no server pictured. No other new words.
4. The snow is gone from the type cards (V2Cal, 0 to 1.56 s and 25.56 to 31.1 s). It never crosses a label in s1b, s2b or the cutaway. Motion comes from the bar fill, the slam and each shot's own action.
5. Square: reel_square.mp4 is now a true 1080x1080 crop of the mixed reel.mp4 (window y 200 to 1280, the audio stream copied). Every label and caption is inside it, with no pillar strips or bands. The kit's pillared square is kept as reel_square_kit.mp4 (unused).
6. Lost and still lost (voice and mix locked): voice_natural (Eielson, utilidor), the downbeat grid, the bed at the close, and the hook, link and one-fact items that need new words.

### Measured contrast (99th against 1st percentile luminance inside each label box, new cut frames)
f0470: tag 16.3, + INVERTER BLDG 16.2, MICROGRID 11.5. f0480: SCADA expansion 13.2. f0540: tag 16.4, SMALL MODULAR REACTOR 11.2, POWER 10.7, MICROGRID 11.9, BATTERY 11.6, SMR 11.3. f0375: BID CALL card 15.1 (EIE490 #8a2a1e on #f3efe4 7.5). f0100: EIELSON AFB 16.7, PLANNED REACTOR 11.4. f0330: COAL PLANT 8.4, BASE HEAT 18.4, BASE POWER 13.6. f0680: NEW UTILIDOR 16.8, OVERHEAD 11.2. f0240: IN STEP 11.7. f0000: W911KB27RWP09 6.2. f0740: W911KB27RWP09 13.3. All ratios are to 1.

### Files and checks
- reel.mp4 sha256 f0ff4c07150ce27b0d64d35b20e2cfb171caf13ce1b0601a2af0dbcae82ed19b, 31.1 s, 933 frames, 1080x1920, stem reel.mp4.voice.flac (same locked voice, bff_hella, music_log kept). Sound pass (-15.9 LUFS, voice 22.4 dB over the music). Motion pass (6 compositions, the largest 24 percent, live median 5.75 percent).
- reel_square.mp4 sha256 76d0ad763a2711c1715f9bfe9a87f0bcee978934abb2fe280903ab2664393377, 31.1 s, 933 frames, 1080x1080. Sound pass. Motion pass (the largest 17.7 percent, live median 8.0 percent).
- pin.jpg sha256 1b6f30da4f01d05ed99753326a7f24a3b50e6696e53181ff376c9902a683ac7f. Recomposed with a STRAIGHT U+0027 and it came out byte-identical to the old pin, so the old pin already had the straight character. Manrope, the compose script's title font, draws U+0027 with the same slanted glyph as U+2019 (checked side by side), so it looks curly. The tool can't change that. An alternative with no apostrophe is at pin_alt_no_apostrophe.jpg (sha deac761e...a41), titled "Builders get 14 days to bid on the Eielson planned reactor hookup". The orchestrator picks. Route: link https://alaskaaihq.com/, board null.
- Stills (from the new cuts, frame 0 included): stills/index.json and stills_square/index.json, frames 0, 30, 75, 100, 150, 240, 300, 330, 375, 470, 540, 610, 680, 740, 800, 870, 920, 932.
- `director_room.py cut` (no --score) exited 0, released at the cap, released.sha256 f0ff4c07...d19b = reel.mp4, square 76d0ad76...377. `status`: round passed, cut_round 3, review_round 5, last event sha f0ff4c07...d19b. The new cut is unscored (JUDGE). No geo labels were added, so geo_check was not needed.
- Narration, map declaration and caption limits are unchanged from FIX round 2 Part B. New on-screen words: SMALL MODULAR REACTOR (C33) and SUPERVISORY CONTROL AND DATA ACQUISITION (C34) only.

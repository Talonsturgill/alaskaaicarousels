# Handoff, deck Reel 2026-12-17 (No.140, ciplink-unfunded-share), RENDER AND CUT stage (sixth producer): DONE, cut released

The fifth producer's handoff is kept as work/handoff_build5.md. V140Film.tsx before this stage: work/V140Film_build5_pre_render.tsx.

## Done and locked
- `director_room.py approved 2026-12-17` exited 0. Plan untouched: room/scene_plan.json and reel/scene_plan.json sha256 bd981c4c6c20f7e181c8e30aef8ec67fea0cf801284de476cf7756381054ac76. Voice untouched (voice_sha 73bb5973...b30a). No make_plan, submit plan, submit animatic, revoice or voicing.
- The four gold secured rects in s5, s8, s9, s10 of build/custom/V140Film.tsx are unchanged (diff touches no GOLD rect).
- Render-only changes in build/custom/V140Film.tsx (installed with `video_kit.py install --custom out/2026-12-17/reel/build/custom`):
  1. A7: s1's divider step is keyed to the plan's own `action.peak_s` (2.683 s, via `resolveAt({s: peak_s, offset_s: -0.05})`), not to "needs" + 0.27 in the film's word timing (film.json has "needs" at 2.683, so the old key landed at about 2.95 s). The step now runs from frame 70 to 79 (decel ease), the points are down and still at the segment's far end from frame 78 through the stamp (80.5) and hold until the park at "needs" + 0.77 s. Checked on stills 70 to 89 (work/a7_before/ and work/a7_after/) and on reel.mp4 frames 76, 80, 81.
  2. sound_off_ease: the ANCHORAGE chip in s1 and s11 sits 18 px lower (y ay+40), so the s1 creep no longer pushes its top under the header band (f0125 clean). s11 keeps frame 0's layout.
  3. moving_holds: through the s11 payoff hold (after the pencil lift) the hand drifts 46 px left, 22 px up and the pencil tips 6 degrees with a 4 px sway; no new signal.
- Render: build/reel_silent.mp4 (1031 frames). Voice: `video_kit.py voice` (deck lane, no --lane velocity, no --no-log, no --track or --music).
- **reel.mp4** out/2026-12-17/reel/reel.mp4 sha256 4d138b673078ce9483ccf6eded358355a0d3c9043b2a01ebe79fa9b129b5527b (34.37 s, 1080x1920)
- **reel_square.mp4** out/2026-12-17/reel/reel_square.mp4 sha256 544b9ecfa152e532c02b08966741a54640ea00c98dfdb2baa8f15ec052b8f245
- Stem out/2026-12-17/reel/reel.mp4.voice.flac; contact sheet reel.mp4.sheet.jpg; checks reel.mp4.checks.json and reel_square.mp4.checks.json.
- `director_room.py cut` (no --score) exited 0: the room RELEASED this cut at its cap ("review reached ten percent of the run's spend (owner, December 10th, 2026)"), round passed, review_round 2. It asked for no judge score; the released record shows total 0 and hard [] (no judge looked at this cut).

## Next step (what `director_room.py status 2026-12-17` prints)
"a passing verdict (or the round cap release of the best cut: three for velocity, five otherwise) is recorded; the video may go to the upload helper". Round: passed.

## Measurements (from the .checks.json files and the voice step)
- Sound pass (v3): integrated -16.0 LUFS (target -16 within 1 LU), true peak -1.3 dBTP, LRA 2.3, first second -15.7 LUFS, voice over music 16.7 dB (mix step 18.0 dB), duck -7.8 dB, longest silence 0.0 s, 6 effects. Square identical.
- Motion pass: 10 cuts, 11 compositions [4.5, 2.0, 4.0, 1.5, 3.0, 4.0, 1.5, 3.5, 2.0, 4.0, 4.5] s, dominant 13 percent, live motion median 4.41 percent (mean 5.25), opening first second 4.37 percent, opening median 4.17 percent, no black.

## Stills of the cut
out/2026-12-17/reel/stills/index.json: frames 0, 40, 78, 80, 81, 84, 89, 125, 160, 240, 300, 355, 445, 520, 560, 615, 680, 705, 770, 850, 975, 1000, 1030 (every shot).

## Judge items (room2-video-judge.json)
- Fixed in the render: A7 (points land at the stamp), sound_off_ease's clipped ANCHORAGE (f0125), moving_holds' still payoff hold (f0975 to f1030 now moves). moving_holds' other half (pencil lift and STATE BONDS peak inside one frame at 31.85 s) is plan timing and stays.
- A1: the rule that governs is sound_check v3, -16 LUFS within 1 LU; the cut measures -16.0, so it passes the owner's December 18th rule. The playbook's -14 on A1 is stale (automation_retro.md). Not changed.
- OPEN, P4 (hard, plan field, plan locked): "s11 props_and_labels lists only ITS OWN BONDS, STATE BONDS and a blank row. On screen are also the map strip, ANCHORAGE, ENERGY AUTHORITY COST SHARE, FEDERAL, SECURED, STILL TO BE FOUND, STATE MONEY and USDA AND DOE LOANS, none naming its words. s7 shows the course line, gold fix and 2027 box (f0615), and s8 shows the cropped 2027 slot with its cable (f0705), none of them in their shot's props. The ILLUSTRATION tag on every frame is in no shot's props." For the retro: make_plan should write every carried-over label and the ILLUSTRATION tag into each shot's props_and_labels. Nothing was removed to dodge it.
- OPEN (need words or plan times): hook_test (no why-care in the first 3 s, frame 0 leaves y 850 to 1920 bare), hook_answered (hook_answered_at_s 25.238 on "options", first answer at 26.48 s), links_but_therefore ("Now its options include" is not heard as a turn), adds_beyond_words (s7 cards, s4 NONE FOR THE LINK, s9 repeats s5), one_signal (three signals at 31.85 s in s11), shot_lengths_hold (payoff hold 2.51 s), jl_cuts (cuts sit in voice pauses, picture first). sound_off_ease's middle (s7 cards and s8 date without a subject) also needs plan labels.

## Map declaration
out/2026-12-17/reel/build/map.json unchanged, `geo_check.py check` OK. Projection conicEqualArea parallels [55,65], rotate [154,0], center [0,50], scale 54150, translate [18356.81, 20194.97]. Labels ANCHORAGE, KENAI (gazetteer points), Cook Inlet (area). On screen they are placed by the same transform from those points (strip at scale 0.4 in s1 and s11, full chart at 0.82 to 0.88 in s2). Cable: schematic bowed route, 35.0 statute miles, drawn whole as one uniform magenta line in s1, s2 and s11 only (the coil in s6 stands for it), labelled SCHEMATIC ROUTE, NOT AS SURVEYED in s2. No landfall town.

## Track and credit (as printed by video_kit voice this stage)
Music "Laser Pointer" by Wontolla (auboutdufil.com) / Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video. It carries domains: whoever writes the credit lines strips them (brief). No end card in the film.

## Narration as spoken
Locked lines (unchanged). Heard by the transcript: "Alaska's Energy Authority needs 142.3 million more to build the Cook Inlet Powerlink." / "But the governor's December 15th capitalist carries two energy authority lines and none for the link." / "Still, the authority says it won't wait for the full sun. It aims to lock in a cable plant slot in 2027." / "So firms must turn in their answers by December 22 to pre-qualify for the work." / "Now, its options include more state money and federal loan programs. They also include more of its own bonds and state bonds." ("capitalist" and "sun" are the transcriber's hearing of "capital list" and "sum"; the cut check passed.)

## A caption writer must not claim
No CIPLink link to data centers or AI, no "pair" of cables, no landfall town, no conference time, no derived percent, never "out to bid", "cable makers", "cable suppliers", "installer" or "call for qualifications"; never cite C111 for who responds (the Reel says "firms"); the options list stays open ("include", never "must"); C51 stays an intention ("says", "aims"); C61 only as the December 15th list's content. The route on screen is schematic. Nothing from claims.json "killed".

## Budget
No Gemini take spent this stage: reel_voice.spent('reel') still (14, 19) = 4 takes left this post, 41 this run. Revoices used 1 of 2.

## Sheet note
None refused; the brief's recipe ran as written.

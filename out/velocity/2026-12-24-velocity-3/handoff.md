# handoff: 2026-12-24-velocity-3, BUILD stage done, first cut waits for the judge (velocity-producer, build restart)

Written 2026-12-25 ~08:30Z. Room out/2026-12-24-velocity-3/room/, round `cut`, review_round 1 of 3, revoices 0, deadline 10:24Z.
Nothing was published, committed, pushed or scored. No film_review.json was written.
Older stops are kept in handoff_script_stage.md (script stage) and in git history of this file's previous text (voice block, 07:40Z).

## Done and locked
- Signature checked first: fact_check.by "fact-checker", lines_sha256 049b6da8... = sha_of(lines), open_flags [].
- narration.json: lines untouched. Edited only the things outside the sha: pause_before_s[5] 0.7 -> 0.55; pronunciations now
  "Bretwood Higman" (one entry, first name said as one word), "Billmeier", "Corax", "docks". Lint `--film` clean, 84 words.
- Voice: `deck_reel.py --film --measure` once (measure2.json, 6 paid takes, line 6 also re-taken because its prompt changed), then ONE retry for
  lines 3 and 5 only (measure3.json, 2 paid takes), because their transcript match was under 0.9 (0.86 and 0.77; "Korax", "docs").
  After the retry: line 5 0.85, Corax heard right; line 3 still transcribes "Bret Wood-Higman" (0.86). No more retries (one per line).
- `submit voice` the first time refused A11 alone (148 wpm; L3 and H3 now pass). After the retry, 4 takes were left for the post, under the
  6 lines, so `can_revoice` went false and the room LOCKED THE VOICE OVER BUDGET: 147 wpm, 34.46 s of voice, voice_sha e6333fd7...
  takes_result.json uses the best-matching take per line (the cached ones the final mix uses).
- Plan: scene_plan.json written by gen_plan.py (13 shots, 13 compositions, 5 plan beats with lines 3 and 4 in one beat so every inner link
  carries its turn word), `video_kit.py music` (track bff_caught_in_the_beat, 107.1 bpm, real ending), frame_align.py, validate PASS.
  rebuild.sh re-runs the whole chain. Plan length 35.80 s: deck_reel lays the last line only when the film runs 1.3 s past it (refusal text:
  "line 6 needs 5.2s, its scene gives 3.9s"), so the payoff hold runs 1.34 s past the last word.
- film_preflight: 95 (bar 92), no hard fail; lost pace_pause (147 wpm) and length_l3 (35.8 s).
- Custom shot: custom/V3Slope.tsx (every shot), kit.json (offscreen chip events mark each peak), own 48 px ILLUSTRATION tag (kit tag "").
- Animatic: animatic.mp4, sound pass (21.8 dB), motion pass. `submit animatic` was refused three times by the room's preflight with
  "FACT: s4b label '3D POINT CLOUDS' shows 3, which no claim or spoken line carries" (C09 is not in the brief's signed claims). The label was
  changed to "SURVEY DATA" in the plan and the film, but the room's copy of the plan (round animatic, `submit plan` refused out of round)
  still says "3D POINT CLOUDS"; after the third refusal the room took the film (velocity, no room look). The rendered cut shows SURVEY DATA.
  For the sheet: the room preflights its stored plan, so a label fix after `submit plan` can't clear FACT until the refusal cap.
- Sound for the sheet: six sfx all under the voice pulled the full mix to 15.8 dB voice over music (any gain from -26 to -36); five sfx pass at
  21.8. The rockslide rumble on "collapse" was dropped to ambience.
- Final: reel_silent.mp4 -> reel.mp4 (9:16) and reel_square.mp4, both sound and motion pass, voice 23.0 dB over music, track logged ("kept").
- Pin: pin_art.png (wordless, s6b frame 975 without captions), pin.jpg (title "Alaska town Glacier View lives below a slumping mountain",
  number "130 million", label "cubic yards of unstable rock, one estimate", kicker "ALASKA LANDSLIDE WATCH"). pinterest_route gives link
  https://alaskaaihq.com/, board null.
- `director_room.py cut 2026-12-24-velocity-3 out/velocity/2026-12-24-velocity-3/reel.mp4 --stem out/velocity/2026-12-24-velocity-3/reel.mp4.voice.flac --square out/velocity/2026-12-24-velocity-3/reel_square.mp4`
  (no --score): no hard fails, transcript match 0.94, square verdict recorded, only fix "JUDGE: the video-judge has not scored this cut". cut_out.txt.

## Next step (`status` prints)
- round cut: "fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores reel.mp4 (sha 79d7c510...)
  and reviews THE AI TELLS. Then a fix producer only if it fails.

## For the judge
- Stills: out/velocity/2026-12-24-velocity-3/stills/index.json (15 frames, current film). Contact sheet: reel.mp4.sheet.jpg.
- Shots: s1a slope cross-section, town lights, 130 MILLION CUBIC YARDS lands on "million"; s1b cube-block rock face cracks on "unstable",
  HIGMAN'S ESTIMATE; s2a rock mass slides on "collapse"; s2b overhead road and power line cut by a debris fan, COULD BLOCK THE RIVER, town lights
  out on "utilities"; s3a notebook stamp 2023; s3b geologist kneels by a crack, signal arc on "contacted"; s3c CORAX LLC hangar, BILLMEIER AND
  YOUNG, GEOSPATIAL DATA; s4a two geomorphologists walk up with GPS stakes (caption CONWAY AND MORINO); s4b overhead sensors spread, drone flies
  lanes, SURVEY DATA; s5a Billmeier at the window sketches a dock; s5b dock lid opens on "docks", POWER, CONNECTIVITY, WILDLIFE PROTECTION;
  s6a FAA Part 108 page stamped PROPOSED, NOT YET FINAL; s6b payoff hold on the frame 0 slope, drone lifts and crosses the dashed sight line on
  "beyond", PROPOSED PART 108 stamp, loops to frame 0.
- Known soft spots: on-screen captions are the kit's spoken-word captions; "Bretwood Higman" transcribes as "Bret Wood-Higman" (judge by ear);
  the payoff runs 1.3 s past the last word.

## Narration as spoken
1. Glacier View faces a hundred thirty million cubic yards of unstable rock, by one estimate.
2. But a collapse could destroy its highway access and cut its utilities.
3. So in twenty twenty three, geologist Bretwood Higman contacted Corax, a local data company.
4. Researchers Higman recruited covered the slopes with GPS sensors and flew drone surveys.
5. Still, Corax's Bill Billmeier is interested in remote drone docks near unstable mountains.
6. But the proposed Part one oh eight rule could open routine flights beyond visual line of sight.

## Map declaration
- No map. Every slope, town, road, river and dock drawing is an unlabeled ILLUSTRATION; no place is plotted or labeled, geo_check not needed.

## Caption writer must not claim
- Corax surveys the Narrows; any highway name; "one in 30"; any Billmeier quote; that docks are deployed; that Part 108 is final.
- That Corax or Higman's contact with Corax produced the GPS or drone surveys (C14 is Conway and Morino's work); that 130 million cubic yards
  is a measured or agency figure (Higman's estimate); point clouds or 3D models (C09 is not signed).

## Gemini takes left
- reel_voice.spent('2026-12-24-velocity-3') = (14, 43): 4 left for this post, 17 left in the worktree ledger for the run (the run checkout's
  out/paid/voice_budget.json holds 14 more under its own run id). A re-voice can't be paid (4 < 6 lines): fixes go in the picture.

## FIX round (corrected render at the cap), velocity-producer fix stage, 2026-12-25 ~09:00Z
Picture and sound only. Voice locked (voice_sha e6333fd7...), same track bff_caught_in_the_beat (music_log "kept"), no Gemini take,
no `submit`, nothing under out/2026-12-24-velocity-3/room/ edited. Nothing published, committed, pushed or scored.
Cut 1 kept for reference as reel_cut1.mp4 / reel_square_cut1.mp4; its stills moved to stills_cut1/ and stills_square_cut1/.
Working files changed: custom/V3Slope.tsx (rewritten), gen_plan.py, new keep_cuts.py (puts cut 1's music-snapped shot starts back,
so every cut sits where the room's plan has it, and keys each J-cut ambience 0.3 s early), scene_plan.json, film.json, film_pin.json.
scene_plan validate PASS (one note R7); film_preflight 95, pass, no hard fail (lost only pace_pause and length_l3, locked voice).

1. FACT dock: no dock anywhere on the slope or by the town (frame 0, payoff, pin). The dock exists only in s5a as a stylus sketch on
   Billmeier's tablet and in s5b as a white line drawing on a blueprint sheet tagged CONCEPT SKETCH. The payoff drone lifts above a
   small operator by the town and flies past the end of his dashed sight line (the rule's possibility), no dock.
2. FACT Corax/surveys: s3c is a plain building whose window lights on a contour-line screen, no drone, no painted sign. s4a's teal
   researcher carries a yellow/teal survey drone; s4b shows Conway and Morino from above with the controller and that same yellow drone
   flying lanes (dashed link to the controller). No CORAX text anywhere after s3c until s5a (BILLMEIER, CORAX).
3. P4: every shot's props_and_labels lists each drawn prop ("drawn", text_on_screen "") and each text with its words, tag included.
4. T4: ILLUSTRATION tag now x 130 to 550, y 250 to 314. All labels centred so the box ends by x 900 (COULD BLOCK THE RIVER 48 px at
   x 510, GEOMORPHOLOGISTS at x 510, CONNECTIVITY at x 670), all text between y 250 and 1112 (captions keep the kit box y 1130 to 1234).
5. T5/clean_lettering: smallest text 48 px (tag, labels), key numbers 104 to 110 px (130 MILLION, Part 108, 2023 at 110). FAA letterhead
   and title removed: s6a is a plain page with Part 108, PROPOSED stamp, NOT YET FINAL. CORAX LLC is a plain caption chip, not a sign.
6. no_generic_people: Head component with eyes, brows, nose, mouth, blink. Higman bearded, red beanie. Researchers distinct (teal shell,
   long auburn hair, taller; orange shell, cap, glasses, darker skin, shorter). Billmeier chest-up, white hair and beard, a tablet held
   in both hands at about 1.3 head widths.
7. moving_holds_one_focal: held characters blink on their own clocks; one focal motion each (Higman lifts the phone; Billmeier looks up,
   then the stylus draws). Preflight one_signal_per_word and moving_holds_one_focal pass (labels moved off the actors' peak words).
8. polish: truck shots scale 1.08 and every backdrop overdraws the frame (no edge band); the slide slab has crack lines and boulders, no
   windows; every 9:16 frame's y 1250 to 1920 is composed (snow bank, spruce, boulders outdoors; desk, pencil, ruler, mug indoors;
   map continues in overheads).
9. linkedin_frame: reel_square.mp4 is a plain 1080x1080 crop of reel.mp4 at y 200 to 1280 (ffmpeg crop, audio stream copied), no
   pillarbox and no blurred bands. Frame 0 of both cuts shows 130 MILLION / CUBIC YARDS / HIGMAN'S ESTIMATE over the slope and town.
   For the sheet: `video_kit.py voice --square-out` (deck_reel square_cut) always builds the 956 px pillarbox on blurred bands; the
   square was replaced after it, and reel_square.mp4.reel.json sha256 updated with a square_window note.
10. hook: hook_answered_at_s now 19.087 ("covered"): s4b shows the researchers spreading sensors whose arrows show the slope moving,
   the plan's answer to "who watches". 0.0 to 2.9 s holds only slope, town, rock mass and the number.
11. links: on "But" (6.31) the cube face flashes red and its cracks widen before the cut to the slide; the orange mass outline carries
   through s1a, s1b (orange core), s2a, s3a, s4b, s5a (window), s6b.
12. three_metaphors: chosen = the slope cross-section, with key_idea_metaphors.why written against the other two.
13. adds_beyond_words: SURVEY DATA removed; s4b shows displacement arrows (long red inside the slump outline, short grey outside) and the
   tag THE SLOPE IS MOVING at y 400, clear of the caption. s6a adds a sight-circle diagram (drone outside it) on "rule".
14. pairs_mean: s3c (building, data screen) to s4a (researchers with their own drone) carries nothing of Corax into the surveys;
   s5b blueprint to s6a: the rule page slides up over the concept.
15. sound_off_ease: muted, the number at frame 0, the sensors/arrows, the CONCEPT SKETCH tag and the stamped page carry the change.
16. verb_objective_obstacle: s5a he looks up at the mountain on "Billmeier", then sketches a dock on "interested"; the window shows a
   dashed sight line that stops short of the slump (the obstacle).
17. j_l_cuts: every shot after s1a has an ambience entry at its cut minus 0.3 s (plan). Note for the sheet: the mixer skips ambience
   entries, so the audible J cut is the music bed only.
18. A5: five sfx (hit 2.448, beep 14.062, pop 27.087, stamp 29.986, chime 33.182), never two at once; ambience entries say they duck
   out under every effect.
19. length: 35.80 s kept (plan length, 1074 frames). The tail can't trim: deck_reel lays line 6 only with the 1.3 s past it.

Checks: reel.mp4 sound pass (-16.0 LUFS, voice 22.1 dB over music), motion pass (median 0.0492, dominant 0.139);
reel_square.mp4 sound pass, motion pass (median 0.0813). `cut` (no --score): no hard fails, transcript 0.94, only "JUDGE: not scored".
- reel.mp4 sha256 83c6031610982ef6ab20772efc9b69d4cd872dba385b4f121cafca0c6f013f73, 35.80 s, 1074 frames, 1080x1920
- reel_square.mp4 sha256 373ba85870b1ec6602b8c1d1e9a4d849df1c0ed2817142708d9032a001a4fe55, 35.80 s, 1074 frames, 1080x1080
- pin.jpg sha256 338520666a3ddfd9dec1fc742a965a7eb463af12e5dd20637918b5a86c5afa0b (pin_art.png = film_pin.json frame 1008, no tag,
  no foreground, no stamp, no dock; compose with the brief's number, label and kicker; then an ILLUSTRATION chip drawn at x 655 to 936,
  y 48 to 96 inside the art). pinterest_route: link https://alaskaaihq.com/, board null.
- Stills: stills/index.json and stills_square/index.json (frames 0, 80, 225, 310, 435, 500, 560, 670, 760, 870, 920, 1040, 1073,
  pulled from the new cuts).
- `status`: round passed, cut_round 3, review_round 3 of 3, released sha 83c60316... (= new reel.mp4), square 373ba858..., total 0
  (the judge has not scored this corrected cut).
- Gemini takes: reel_voice.spent = (14, 43), unchanged; 4 left for the post.
- Caption writer must not claim (adds to the list above): a dock exists or stands anywhere (it's a concept sketch); that the operator
  figure in the payoff is anyone real or that such flights happen now.

## FIX round 3 (picture only, render in place), velocity-producer, 2026-12-25 ~09:15Z
Zero Gemini takes (spent still (14, 43)), no voice, script or timing change, no revoice, no `submit`, nothing under room/ edited,
working scene_plan.json and film.json untouched. Only custom/V3Slope.tsx changed. Nothing published, committed or scored.
Cut 2 kept as reel_cut2.mp4 / reel_square_cut2.mp4, its stills in stills_cut2/ and stills_square_cut2/.
1. T4 (s1a): the number panel (new NumCard) is drawn outside the camera push; 130 MILLION at 96 px (key number >= 90), pulse 1.03
   (was 1.06 inside a 1.05 push), box x 205 to 875. Measured on rendered frames 0 to 86: orange text x 225 to 856, box at most
   x 195 to 885 at the pulse peak (frame 74), inside 120 to 900 with 10 px to spare.
2. s6a: the sight diagram was keyed to "rule" (31.48 s), after s6a ends (31.26 s), so it never read. It is now drawn with the page
   (darker navy strokes, 8 px dashed circle, tinted, full pilot figure), the drone flies out of the circle across the shot.
   NOT YET FINAL (a string already in the room's approved plan props, s6a) now enters 0.25 s after the PROPOSED stamp, 64 px white
   on red #B3261E, x 260 to 820, y 997 to 1087, clear of the caption. No new words. See stills/f0920.png.
   Plan note: the working/room plan still times the diagram on "rule" and NOT YET FINAL on "oh"; left as is (no submit at the cap).
3. payoff_frame: the room's plan (from the locked brief) still says "drone docked on its station"; it can't change without
   `submit` at the cap, so it stays stale. The picture has no dock; caption writers follow the must-not-claim list, not that text.
4. Square: reel_square.mp4 built by the kit itself (`video_kit.py voice --square-out`, deck_reel square_cut, pillarbox look) in the
   same pass as reel.mp4, so reel_square.mp4.reel.json was written by the pipeline (its sha256 = the file's). The plain ffmpeg crop
   (y 200 to 1280 of the new reel.mp4) is kept only as reel_square_crop.mp4, not for publishing.
Checks: sound_check and motion_check exit 0 on both (reel.mp4 -16.0 LUFS, voice 22.1 dB over music, motion median 0.0504).
`cut` (no --score): exit 0, no hard fails, transcript 0.94, released at the cap; `status` names released sha dd835cb0... (review_round 4).
- reel.mp4 sha256 dd835cb04695a3ec5e28f089fddc4f8e1c550835b99e73a339b6814a84309ee5, 35.80 s, 1074 frames, 1080x1920
- reel_square.mp4 sha256 854c2d2b0108f099b7bba7713b35bd3380ff0247106720afb82b6baa322b9ce2, 35.80 s, 1080x1080
- pin.jpg unchanged (its art is s6b, untouched): 338520666a3ddfd9dec1fc742a965a7eb463af12e5dd20637918b5a86c5afa0b
- Stills re-extracted from the new cuts: stills/index.json and stills_square/index.json (frames 0, 80, 225, 310, 435, 500, 560,
  670, 760, 870, 920, 1040, 1073). cut log: cut_out3.txt.

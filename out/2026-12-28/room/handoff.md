# handoff, deck Reel No.147 (2026-12-28), SCRIPT stage done

## Done and locked
- room/brief.json submitted and signed (13 claims: C86, C90 to C97, C100, C101, C108, C109; fact_check by fact-checker-1, Phase 3 signing, claims_check PASS 110/110).
- room/beats.json submitted (5 beats: THEREFORE, BUT, BUT, THEREFORE).
- out/2026-12-28/narration.json written, `reel_voice.py --lint out/2026-12-28/narration.json --film` prints `clean, 86 words`.
  Lines 16/18/18/16/18 words, pause_before_s 0.7 on the last line, hook_who "Alaska", hook_stake "transmission lines",
  three hook_options, pronunciations for AEA, DOE, Healy, Intertie, claims_by_line per line.
  NOT YET SIGNED: narration.json has no fact_check block.

## Narration as written
1. Sixty-nine kilovolts puts Alaska transmission lines inside the Energy Department's draft rule to secure the grid. (C90, C86)
2. So AEA says its Intertie between Willow and Healy operates at one hundred thirty-eight kilovolts, twice that floor. (C108, C109)
3. Still, DOE says in the proposal a Super Intelligence application that materially governs grid equipment may be covered. (C95)
4. Yet the draft's own list of definitions never says what DOE means by Super Intelligence applications. (C96)
5. So written comments are due sixty days after the rule's publication, and DOE's public webinar is January twenty-seventh. (C100, C101)

## Next step (director_room.py status)
Fact-checker signs narration.json (`fact_check: {by, lines_sha256, open_flags: []}`), then the BUILD producer voices it once
(`deck_reel.py --film ... --measure --copy copy.json --out ...`) and `submit 2026-12-28 voice narration.json result.json`.

## Open notes
- For the fact-checker: line 4 is about SI but states the regulatory text (C96, definitions), not preamble language, so it
  does not open "DOE says in the proposal"; line 3 opens "Still," then "DOE says in the proposal" (turn word needed in the
  first five words). Line 1 "Sixty-nine kilovolts puts ... inside" compresses "69 kV or more"; line 2's "twice that floor" is C109 arithmetic.
  "may be covered" stands for C95 "may qualify as a covered associated article".
- The August 26th date test (C93, C94) was cut to keep five lines and pace; nothing spoken implies existing gear is touched.
- Pace risk: 86 words over five lines aims at about 32 s; the lock needs 160 to 185 wpm and 35 s at most. If the measure reads slow,
  trim words rather than adding lines.
- Kit sheet refusal note: the brief's lint command `reel_voice.py --lint out/2026-12-28 --film` fails (IsADirectoryError);
  the lint takes the file path `out/2026-12-28/narration.json`.
- Stays out of every string: C106 penalties, C87 to C89 (time, pages, RIN), docket, FR page, deadline date, 345 kV, route or hardware.

## Gemini takes left
0 spent: 18 for this post, 60 for the run (reel_voice.spent('2026-12-28') = (0, 0)).

## SIGNED (phase runner 16, after fact-checker-2)
- narration.json lines 1 to 3 replaced with fact-checker-2's `now` text (briefs/results/deck_reel_script_sign_1.json); 4 and 5 passed. The "Narration as written" above is superseded.
- fact_check {by fact-checker-2, lines_sha256 56d446e4...581c1dc0, open_flags []}; lint --film clean, 87 words. hook_options[0] = new line 1, option 2 hedged ("would sit inside"), hook_stake "Alaska transmission" (H3).
- room/brief.json corrected in place (C95 text, proposition, payoff_frame; fact_check.by fact-checker-2) and beats.json summaries 1 to 3 + payoff_frame aligned; the room is past the brief round, so no resubmit was possible or needed.
- Next: BUILD producer, brief out/2026-12-28/briefs/6-8-velocity-producer-1.md.

## BUILD stage, step 1 (voice), STOPPED on a pace refusal (velocity-producer, build, 2026-12-29)
- Voiced the signed lines once: `deck_reel.py --film x --measure --copy out/2026-12-28/copy.json --out x`, exit 0.
  Takes 6.70 / 6.30 / 8.04 / 6.66 / 7.35 s = 35.05 s (no inner silence over 0.25 s, so the takes are tight).
  Files: out/2026-12-28/room/build/measure.json (heard text), out/2026-12-28/room/build/takes_result.json (the
  lock_voice shape, wavs in .tmp/reel-voice/6454e85d..., d64355f5..., c61b527f..., 67cb4cb2..., and line 1's).
- `director_room.py submit 2026-12-28 voice out/2026-12-28/narration.json out/2026-12-28/room/build/takes_result.json`
  REFUSED, verbatim: "A11: the takes read at 142 words a minute; the voice locks only at 160 to 185. Voice the lines
  again (reel_voice asks for about 170), never time-stretch".
- Also over L3 once A11 clears: length about 0.15 + 35.05 + 3 x 0.30 + 0.70 = 36.8 s, past the 35.0 s cap.
- Per the brief the words are signed, so no word was changed and nothing was re-signed. Room still in round `voice`,
  revoices 0. Plan, music, preflight, animatic NOT started.

## Next step (director_room.py status)
Voice it again at 160 to 185 wpm, then `submit 2026-12-28 voice narration.json result.json`. Re-voicing the SAME
lines returns the cached takes (same 142 wpm, free, useless): the read only changes if the words change.

## Open notes for the orchestrator (a decision is owed)
- Sulafat reads these lines at about 142 wpm though the prompt asks for 182. To lock at 160 wpm inside 35 s with this
  voice's real rate, the script needs about 74 words (now 87): cut about 13 words, mostly from lines 3 and 5
  (18 words each, 8.04 s and 7.35 s). Candidates: line 3 keeps "may qualify, with conditions" (a lock) and trims elsewhere,
  for example "inside grid control systems" to "in grid controls". Line 5 drop
  "written" and "public". Line 1 "the Energy Department's draft grid security rule" could become "DOE's draft grid
  rule" (keep "draft"). Any change needs fact-checker-2 (or another checker) to re-sign lines_sha256, then a new
  voicing of the changed lines only (cached lines stay free).
- Pronunciation: line 2's "Intertie" was heard as "inner tie" (heard_match 0.89) despite the IN-ter-tie guide. Watch it
  in the next take's heard text.
- Engine cloned and installed for the build: out/velocity/engine/video-engine (npm ci done, src/lib/lighting.tsx present,
  /opt/pw-browsers present). No custom components written yet.

## Gemini takes left
5 spent of 18 for this post, 5 of 60 for the run (reel_voice.spent('2026-12-28') = (5, 5)): 13 left for this post.
A full re-voice of five lines costs 5; changing only lines 1, 3 and 5 costs 3.

## BUILD stage done to the room (velocity-producer, build 2, 2026-12-29)
### Done and locked
- Voice LOCKED on the fact-checker-3 lines (sha 3a3084fe...), one voicing, no word changed: takes 5.51 / 5.49 / 5.90 / 4.67 / 5.65 s,
  length 28.97 s, about 162 wpm. Files: room/build/measure2.json (heard text), room/build/takes_result_2.json, room/voice_timing.json
  (voice_sha eeb4ad9b...). Heard: "Healy line" runs together as "Healyline" (heard_match 0.80); "AEA" is said as letters.
- Plan: room/scene_plan.json (= room/build/scene_plan.json), generated by room/build/make_plan.py with room/build/cuts.json; kit
  room/build/kit.json (make_kit.py); custom shot room/build/custom/V147Grid.tsx (installed in out/velocity/engine/video-engine).
  13 shots, every cut on a music beat; validate PASS with 0 notes; film_preflight 100, passes, also with --animatic.
- Music: `video_kit.py music --lane deck --edition 2026-12-28` logged cool_hard_facts (Cool Hard Facts, MacLeod), bed to the last frame.
- Animatic: room/build/animatic.mp4 (30.37 s, silent picture room/build/animatic_silent.mp4, stem animatic.mp4.voice.flac,
  sheet animatic.mp4.sheet.jpg). Sound and motion both pass (live motion median 6.4 percent, dominant composition 21 percent, 7 compositions).
  `submit plan` and `submit animatic` accepted. The room is in round `room`.
- Stills index: out/2026-12-28/room/build/stills/index.json (19 frames across every shot and the last frame).

### Next step (director_room.py status)
First look: naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone (`submit notes ROLE`), the
room-moderator merges and the director answers (`submit debate`). Then resubmit the plan and animatic if notes are accepted, then the video-judge scores.

### The picture (for the panel and the next producer)
Dial (69 kV floor, needle on "Sixty-nine") > Alaska outline drawn on "Alaska" with LINES RATED 69 kV AND UP > DOE official with the
proposed rule page and a DRAFT stamp > Railbelt map push-in, pins on Willow and Healy (gazetteer lon/lat through akProject, no route,
towers or substations), AEA, ALASKA INTERTIE tag > the dial close, gold needle to 138, readout 138 kV and AEA, ALASKA INTERTIE (the brief's
line 2 lock) > the dial wide, two equal spans, TWICE THE FLOOR > official beside a PREAMBLE page headed "DOE says in the proposal",
SI row lit > grid control console under DOE SAYS IN THE PROPOSAL, SI APPLICATION tag drops in, breakers light > MAY QUALIFY, WITH
CONDITIONS > definitions page (Associated article, Bulk-power system, Covered transaction) > empty Super Intelligence row stamped
NOT DEFINED, official shrugs > reader taps a 60 DAYS card, bar fills from publication to day 60 > back on the dial, WEBINAR
JANUARY 27TH (payoff hold, loops to frame 0).
- Map declaration for post.json: map of width 780 at screen origin (150, 360) for s1-b; s2-a scales it 2.3 to 2.55 about the
  Willow-Healy midpoint. Use K = 1746.98335172788 * 780 / 1000 with the kit sheet's conicEqualArea projection; labels WILLOW and HEALY sit
  at their pins (text offset 34 px left, 26 px up).

### Open notes and refusal texts for the kit sheet
- deck_reel.build_film refuses a film whose last line does not end 1.3 s before the film ends ("line 5 needs 6.0s, its scene gives
  4.6s"), but the sheet says the last shot ends at length_s. Fix used: plan length_s = voice length + 1.4 s (30.37), which validate allows
  (L1, at most 2.0 s after the last word). The sheet should say this.
- film_preflight T1 counts a number that ends exactly at a caption chunk boundary as split (bound a < x <= b with b exclusive):
  "at one thirty-eight" followed by another chunk failed; worked around with the chunk "one thirty-eight sits".
- Kit events run on the real word times in film.json, which differ from the syllable estimate in voice_timing.json by up to 0.3 s
  (for example "thirty-eight" is 8.69 real against 8.99 planned). The g138 swing trigger carries offset 0.45 so it lands inside s2-b.
- Caption cards are drawn by the kit from the voice; render-only checks (T1 card timing, T4 text inside x 120 to 900, y 240 to 1248 in every
  move) still need a full-size look on the final render. The papers sway slightly (7 px) and snow drifts on the dark boards for live motion.
- Nothing on screen says covered, final, a deadline date, FR page, docket, RIN, 345 kV, cost or penalties. SI strings are preamble language
  except the definitions page (rule text, C96), which only shows the missing entry.

### Gemini takes left
10 spent of 18 for this post (reel_voice.spent('2026-12-28') = (10, 10)): 8 left for this post, 50 for the run. Revoices 0 used.

## BUILD pass 2, after the first look (velocity-producer, 2026-12-29)
### Done and locked
- `submit debate briefs/results/reel_room1_debate.json` accepted (37 notes). Moderator merge: briefs/results/reel_room1_merge.json.
- Plan: briefs/results/reel_room1_scene_plan.json copied to room/scene_plan.json (copy kept at room/build/scene_plan_room1_given.json),
  then preflight fixes (plan metadata only, no shot, word or cut moved): camera.peak_s moved 0.15 s after the action it follows
  (s1-c 4.45, s2-a 6.70, s2-c 10.75, s3-b 15.62), and `at_s` dropped on labels that are present from the cut or are the shot's own
  action (n1, n1-body, n1-stamp, pin-healy, c138, g69b, cq2, n3-terms, n3-stamp, c60, cdate). Plan sha ebfc454e...; validate PASS (3 notes:
  T6 x2, A8 cuts on turn words not downbeats), film_preflight 97 (94 with --animatic). The given plan read 90 (one_signal_per_word,
  moving_holds_one_focal, downbeats_real_ending); downbeats stays lost on purpose (cuts on So/But/Yet).
- Kit: room/build/make_kit.py -> room/build/kit.json (scene board with one hidden trigger per shot, scene comment with the reader,
  camera room/build/cam_r.json). Official cut. Previous kit/plan kept as make_kit_r0.py, scene_plan_r0.json; previous animatic in room/build/r0/.
- Custom shot room/build/custom/V147Grid.tsx rewritten and installed. f1: s3-a body sentence gone, heading DOE SAYS IN / THE PROPOSAL,
  grey bars, gold highlighter on 'Super'. f2: s1-c reads "Transmission lines rated / 69 kV or more ... Alaska ..." (52 px).
  Every reader-facing string 48 px or more; no page sways; no label crosses another mark (AEA LINE tag moved above HEALY, clear of the
  Canada border line; NOT DEFINED stamp sits inside its own empty slot under the SUPER INTELLIGENCE row); Alaska outline (mainland,
  then the rest east to west) closes at about 2.06 s, before the real 'Alaska' 2.18 s; picture changes on So 5.96, But 11.75, Yet 17.95, So 23.32.
- Animatic: room/build/animatic.mp4 (30.37 s; silent room/build/animatic_silent.mp4; stem animatic.mp4.voice.flac; sheet
  animatic.mp4.sheet.jpg). Sound pass, motion pass (8 compositions, dominant 19.7 percent, live motion median 4.74 percent: close to the 4
  floor, the aurora and snow carry it). `submit plan` and `submit animatic` accepted, "animatic measured".
- Stills: room/build/stills/index.json rebuilt, lists only the 31 current frames (0 to 910). briefs/reel-room-video-judge-1.md names
  no shots or stills, its paths are still right; no edit needed.

### Next step (director_room.py status)
The video-judge scores the plan (briefs/reel-room-video-judge-1.md, `submit score`). Once `director_room.py approved 2026-12-28` exits 0:

```
cd /home/user/alaskaaicarousels
E=out/velocity/engine/video-engine; B=out/2026-12-28/room/build
python3 scripts/video_kit.py install --engine $E --custom $B/custom
python3 scripts/video_kit.py prep --plan out/2026-12-28/room/scene_plan.json --kit $B/kit.json --copy out/2026-12-28/copy.json --out $B/film.json
python3 scripts/video_kit.py render --engine $E --film $B/film.json --out $B/final_silent.mp4 --concurrency 4
python3 scripts/video_kit.py voice --film $B/film.json --silent $B/final_silent.mp4 --copy out/2026-12-28/copy.json \
  --out $B/final.mp4 --lane deck --edition 2026-12-28 --square-out $B/final_square.mp4 --voice-only-out $B/final_voice_only.mp4
python3 scripts/director_room.py cut 2026-12-28 $B/final.mp4 --square $B/final_square.mp4 --voice-only $B/final_voice_only.mp4
```
(`cut` without `--score` runs the sound, motion and transcript checks; the orchestrator re-runs it with the judge's `--score`.)
Before returning the cut, read full-size frames inside every move (s1-c push, s2-a push, s2-c pull, s3-b push) and the last frame for T4.

### Open notes
- Reader in s5-a taps the card on 'write' (kit gesture tap); the kit has no pen prop, so "pen touches down" reads as a hand on the card.
- Real word times run up to 0.3 s off voice_timing.json; 'thirty-eight' (8.69 real) falls before the s2-b cut (8.705), so the needle
  climbs from the cut and lands about 9.1 s. The final MacLeod credit draws from 28.82 s under JANUARY 27TH, clear of it.
- Map declaration unchanged: map width 780 at screen (150, 360) in s1-b; s2-a scales it 2.3 to 2.55 about the Willow-Healy midpoint, now
  placed at screen x 400, y 660 (was 470, 640); labels WILLOW and HEALY 34 px left, 26 px up of their pins.

### Gemini takes left
10 spent of 18 (reel_voice.spent = (10, 10)), none this pass. Revoices 0 used. Track cool_hard_facts, unchanged.

## BUILD pass 3, after the judge's plan score (velocity-producer, brief 6-13, 2026-12-29)
### Done and locked
- `submit score briefs/results/reel_room1_video-judge_plan.json` accepted: 53, hard A9 and T5, released at cap and moved to render. Per the brief the
  plan was fixed and resubmitted anyway (submit plan is allowed from render; it moved back to animatic, then room).
- Plan: room/scene_plan.json = build/scene_plan_r2.json (made by build/fix_plan_r2.py, then `video_kit.py music`), sha 1c272872...; validate PASS
  (2 T6 notes), film_preflight 100, also with --animatic. Judged plan, kit, component and animatic kept in build/r1/.
- A9: `video_kit.py music --lane deck --voice ...` on length 30.95: cool_hard_facts kept (logged track), skip_s 101.55, real_ending true, fade 0.12,
  ending "The track's real ending lands on the last frame.", edits_on_downbeats true (5 of 10 cuts on beats). The mix reports real_ending true.
- T5: 60 DAYS now 150 px "60" and 90 px "DAYS" (s5-a card and s5-b plate); 27TH 92 px. ILLUSTRATION: craft rule 7 (knowledge/VELOCITY_FILM_CRAFT.md,
  "Illustrative is labelled", with rule 6 setting the tag at 48 px or more) requires it, so it stays: kit.tag "" hides the kit's small chip and
  V147Grid draws ILLUSTRATION at 52 px type on a navy plate at x 470 to 902, y 246 to 312 on every frame.
- Frame 0: a page headed DRAFT FEDERAL RULE over a navy plate with gold 69 kV (150/90 px) and a small gauge whose needle locks on the gold floor tick
  on 'Sixty-nine'. Last frame: the definitions page in the same place and size, the 60 DAYS plate exactly where the 69 kV plate sits (loop match).
- s3-a: on 'Super' the highlighter lifts SUPER INTELLIGENCE out of the page at 84 px; s3-b chip reads SUPER INTELLIGENCE.
- Camera moves settle before their action: s1-c push 3.58 to 4.03 (stamp 4.28), s2-a push 5.70 to 6.30 (Willow 6.54), s3-b push 14.60 to 15.15
  (controls 15.42); s2-c now holds still.
- One payoff hold, s5-b (25.31 to 30.95, 5.64 s, the longest shot); s4's hold is a reading hold. L cuts under 'rule' (5.70), 'floor' (11.25),
  'conditions' (17.36); the cut into l5 sits in the 0.7 s pause (no word to cut under).
- Reader: verb is now "taps the comment window card" (no pen prop); the card opens to 60 DAYS with STARTS WHEN PUBLISHED on 'sixty'.
- Left in plan notes as voice-only: stake_line, one_fact_per_sentence (l5), b2 to b3 link.
- Animatic: build/animatic.mp4 (30.97 s, real ending, sound pass, motion pass, dominant 19.4 percent, live motion median 5.1 percent).
  `submit plan` and `submit animatic` accepted ("animatic measured"), round room. Stills: build/stills/index.json holds only the 27 current frames.
- Judge brief: briefs/reel-room-video-judge-2.md, result file briefs/results/reel_room2_video-judge_plan.json.

### Next step (director_room.py status)
The room's look as status names it, then the video-judge scores (`submit score` with reel_room2_video-judge_plan.json). Once
`director_room.py approved 2026-12-28` exits 0:

```
cd /home/user/alaskaaicarousels
E=out/velocity/engine/video-engine; B=out/2026-12-28/room/build
python3 scripts/video_kit.py install --engine $E --custom $B/custom
python3 scripts/video_kit.py prep --plan out/2026-12-28/room/scene_plan.json --kit $B/kit.json --copy out/2026-12-28/copy.json --out $B/film.json
python3 scripts/video_kit.py render --engine $E --film $B/film.json --out $B/final_silent.mp4 --concurrency 4
python3 scripts/video_kit.py voice --film $B/film.json --silent $B/final_silent.mp4 --copy out/2026-12-28/copy.json \
  --out $B/final.mp4 --lane deck --edition 2026-12-28 --square-out $B/final_square.mp4 --voice-only-out $B/final_voice_only.mp4
python3 scripts/director_room.py cut 2026-12-28 $B/final.mp4 --square $B/final_square.mp4 --voice-only $B/final_voice_only.mp4
```
(`cut` without `--score` runs the sound, motion and transcript checks; the orchestrator re-runs it with the judge's `--score`.) Before
returning the cut, read full-size frames inside every move (s1-c 3.6 to 4.0 s, s2-a 5.7 to 6.3 s, s3-b 14.6 to 15.15 s) and the last frame for T4.

### Open notes
- Map declaration unchanged (map width 780 at screen (150, 360) in s1-b; s2-a scales it 2.3 to 2.55 about the Willow-Healy midpoint at screen 400, 660).
- The s2-a push now runs from the cut; at 2.3x the outline runs past the frame's right and top edges (no text there; the tag sits on its own plate).
- Kit sheet: neither section 6 nor the kit offers a tag size; a 48 px tag needs kit.tag "" and a drawn tag in the component. The sheet should say so.

### Gemini takes left
10 spent of 18 (reel_voice.spent = (10, 10)), none this pass. Revoices 0 used. Track cool_hard_facts, unchanged.

## FINAL RENDER brief 6-14, STOPPED at the score (velocity-producer, 2026-12-29)
- `submit notes fact-checker briefs/results/reel_room2_fact-checker.json` accepted (1 note, f3).
- `submit debate briefs/results/reel_room2_debate.json` accepted (director only, no moderator required; f3 accepted, fix named in V147Grid.tsx).
- `submit score briefs/results/reel_room2_video-judge_plan.json` REFUSED, verbatim: "the director accepted notes; resubmit the changed plan (submit plan) before the judge scores".
- Stopped per the brief: scene_plan.json, V147Grid.tsx, renders untouched. Room in round `room`, review_round 1, revoices 0, Gemini 10 of 18 spent.
- Decision owed: the gate needs a plan whose sha moves (for example an s2-b plan note for the f3 readout change), then `submit plan`,
  a new animatic and `submit animatic`, and the judge's score is then on an animatic sha that no longer matches reel_room2_video-judge_plan.json.

## PASS 4, plan fixes and resubmit (velocity-producer, brief 6-15, 2026-12-29)
### Done and locked
- V147Grid.tsx (pass 3 copy at build/r1/V147Grid_pass3.tsx):
  - f3: in s2-b the needle travels 9 frames from the climb frame. The readout shows 69 kV only before the needle moves, is blank while it travels, and shows 138 kV from the frame the needle lands (stills f0261, f0267, f0270).
  - Twice: s2-c sweeps the gold 69 to 138 span in 0.25 s from the cut, and "69 + 69 = 138" (84 px, white 69, then gold) sits above the dial. It is whole by 10.55 s (f0316).
  - T4: DRAFT FEDERAL RULE is set at 56 px and ends near x 825. Every Sheet is now x 110 to 890, the rules end at 870, the highlight and empty rows end at 860, the Console right text ends at 880 and WEBINAR sits on a plate at x 600 to 880. Full-size crops of f0000 and f0928 with lines at x 60 and x 900 show nothing past them.
- Plan (scene_plan.json, plan_sha 57a28052...): s4 runs 17.36 to 23.45, so 'So' (film 23.353) is heard over s4 as a J cut into s5-a. s5-a runs 23.45 to 24.78, and `video_kit.py music` snapped the s5-b cut to the 24.78 downbeat, so s5-b (6.17 s) stays longer than s4 (6.09 s).
  - The reader's tap moved to 'days' (kit.json and make_kit.py), because 'write' now falls after the cut.
  - Captions: s5-a reads "60 days to write in once" and s5-b reads "it's published, webinar January 27th" (T2 limit of 42 characters).
  - b2 link is relabelled AND THEN (the validator allows it). The preflight docks links_but_therefore for it: 95, not 100.
- validate PASS (2 T6 notes); music: cool_hard_facts kept, 5 of 10 cuts on beats, edits_on_downbeats true. Preflight 95, pass.
- Animatic: build/animatic.mp4, 30.97 s, sound pass, motion pass, real ending. The previous animatic is in build/r2/animatic_pass3.mp4.
- `submit plan` accepted ("plan validated"), `submit animatic` accepted ("animatic measured"). The room is in round `room`, review_round 1.
- Stills: build/stills/index.json now lists 33 current frames, including the new f0261, f0267, f0316, f0700, f0704 and f0733.
- Judge brief: briefs/reel-room-video-judge-3.md (the same as -2, with the result file briefs/results/reel_room3_video-judge_plan.json).
### Next step
The video-judge scores (`submit score briefs/results/reel_room3_video-judge_plan.json`), then the render block above once `approved` exits 0.
### Open notes
- stake_line and one_fact_per_sentence (l5) are still voice-only, and the voice is locked.
- The spoken "But" in l3 stays under an AND THEN label.
- Captions drop "public" in the s5-b chunk to fit 42 characters. The burned captions come from the timing cards, not from caption_chunk.
### Gemini takes left
10 of 18 spent, none this pass. No revoices used. Track cool_hard_facts.

## PASS 5, round 3 score, fact fixes, STOPPED at a new plan score (velocity-producer, 2026-12-29)
### Done
- `submit notes fact-checker briefs/results/reel_room3_fact-checker.json` accepted (0 notes). `submit score briefs/results/reel_room3_video-judge_plan.json`
  accepted unedited, "notes" key included: total 77, no hard fails, released_at_cap ("review reached ten percent of the run's spend ..."), round render,
  `approved` exited 0 on plan sha 57a28052....
- The judge's three fact points fixed in V147Grid.tsx (pass 4 copy: build/r3/V147Grid_pass4.tsx) and in the plan (build/fix_plan_r4.py; pass 4 plan
  build/r3/scene_plan_pass4.json):
  (a) s4/s5-b DEFINITIONS lists only BULK-POWER SYSTEM (C90) as a defined term, then two unreadable grey rows. ASSOCIATED ARTICLE is gone.
  (b) SUPER INTELLIGENCE sits on a separate search slip (magnifier, pale blue) lying across the foot of the page, outside the list. It slides up on 'terms',
      a gold scan line runs down the list and lights no row just before 'never', NOT DEFINED strikes the slip on 'never', and the query lights gold on 'Super'.
  (c) s1-c quotes C90's exact words: "...transmission lines rated at 69,000 volts (69 kilovolts) or more located in the contiguous United States, Alaska, ..." (50 px).
- Cheap fixes, no spoken word changed: the s3-b hedge tag lands on 'may' (15.915 s, plan cq at_s) and is up about 1.45 s before the 17.36 cut. In s5-a the
  card ends under its bar (y 725) and STARTS WHEN PUBLISHED sits on its own plate (y 925 to 1065), so the reader's hand shows when she taps on 'days' (f0730, f0740).
- Plan sha 8bb4593f...: validate PASS (2 T6 notes: the exact quote is 17 words, cq2 is 7), film_preflight 95, pass (links_but_therefore only, as before).
  Music, cuts and kit.json unchanged. `submit plan` accepted (round animatic). New animatic build/animatic.mp4, 30.97 s, sha256
  ba447d32df4e2f42735cc99f5c380308eeba0f5444c8306771d8995fc41d4a33. Sound and motion pass, 8 compositions, dominant share 0.194, live motion median 5.0 percent.
  `submit animatic --stem build/animatic.mp4.voice.flac` accepted ("animatic measured"). Previous animatic: build/r3/animatic_pass4.mp4.
- Stills: build/stills/index.json, 37 frames from the new film.json (the old 33 plus 480, 500, 588, 592, 730). Old stills are in build/r3/stills_pass4/.

### Where the room stands (director_room.py status)
Round room, review_round 2, round_cap 2. `approved` exits 1: "the room has not passed this plan (round room)", "scene_plan.json changed after the room
passed it". The room wants the fact-checker's look (`submit notes fact-checker`) and then a video-judge plan score (`submit score`) on animatic sha ba447d32....
Per the brief I stopped here. No plan judge brief was written; briefs/reel-room-video-judge-3.md is the template, with result file
briefs/results/reel_room4_video-judge_plan.json. review_round equals round_cap, so a score with no hard fail should release at cap.

### Next, once `approved 2026-12-28` exits 0 (unchanged render block)
```
cd /home/user/alaskaaicarousels
E=out/velocity/engine/video-engine; B=out/2026-12-28/room/build
python3 scripts/video_kit.py install --engine $E --custom $B/custom
python3 scripts/video_kit.py prep --plan out/2026-12-28/room/scene_plan.json --kit $B/kit.json --copy out/2026-12-28/copy.json --out $B/film.json
python3 scripts/video_kit.py render --engine $E --film $B/film.json --out $B/final_silent.mp4 --concurrency 4
python3 scripts/video_kit.py voice --film $B/film.json --silent $B/final_silent.mp4 --copy out/2026-12-28/copy.json \
  --out $B/final.mp4 --lane deck --edition 2026-12-28 --square-out $B/final_square.mp4 --voice-only-out $B/final_voice_only.mp4
python3 scripts/director_room.py cut 2026-12-28 $B/final.mp4 --square $B/final_square.mp4 --voice-only $B/final_voice_only.mp4
```
### Open notes
- Kit sheet: a plan that changes after a released verdict always goes back through room and score for the deck lane (only velocity skips the room look).
  The sheet says "From plan, render or cut it moves to animatic" but not that `approved` then needs a new score.
- Still open from the judge (voice-locked, not fixable in picture): links_but_therefore (AND THEN under a spoken 'But'), stake_line, one_fact_per_sentence.
  pairs_mean (s2-c to s3-a) is not addressed.
### Gemini takes left
10 of 18 spent (reel_voice.spent = (10, 10)), none this pass. Revoices 0 used. Track cool_hard_facts.

## FINAL RENDER, brief of 2026-12-29 (velocity-producer)
### Done
- `submit notes fact-checker briefs/results/reel_room4_fact-checker.json` accepted (0 notes). `submit score briefs/results/reel_room4_video-judge_plan.json`
  first REFUSED, verbatim: "the judge scores after the debate". I submitted a director-only zero-note debate,
  briefs/results/reel_room4_debate.json (merged [], dropped []), accepted; then the same score file, unedited, accepted: total 74, no hard fail,
  released_at_cap ("the score did not rise (74, best 77)"). `approved 2026-12-28` exits 0 on plan sha 8bb4593f.... scene_plan.json was not changed.
- Render fix, V147Grid.tsx only (pass 5 copy: build/r4/V147Grid_pass5.tsx): the comment card in s5-a now runs from y 360 to 870 (was 725), and a second
  World with an empty set (`SETS['v147blank'] = () => []`, imported from ../sets/sets) is drawn over the card, clipped to x >= 470 and y 300 to 1074.
  That puts the reader's reaching hand on top of the card. Before the fix her hand went up behind the card on the tap (f730 to f732) and hung over
  empty wall at 24.43 s (f733). Now it lands on the card under its bar from f730 to f742 (cut_stills/f0730, f0731, f0733, f0736, f0740).
- Renders (install, prep, render, voice, all as in the block above; prep used cached takes, Gemini still 10 of 18):
  build/final.mp4 sha256 325729504a47e5ea6844f50403dfb4fb8582243ef85b0e832495e528f05d2b22 (30.97 s)
  build/final_square.mp4 sha256 d1da918d0f0319d1edca817aada42d3d62cfeec853fce571be813307e3b38e4e
  build/final_voice_only.mp4 sha256 1704cb26bc79252bdc8f9a7f60aa736a61eddcd5f8938f469894e21f7b21c70b
  Sound and motion pass on all three (final.mp4.checks.json and siblings). Track cool_hard_facts, real ending, credit drawn from 28.82 s,
  -15.9 LUFS, 8 compositions, dominant share 0.194, live motion median 4.97 percent.
- `director_room.py cut 2026-12-28 build/final.mp4 --square build/final_square.mp4 --voice-only build/final_voice_only.mp4` (no --score): exit 0,
  transcript match 0.938, no hard fail, fix JUDGE only. BUT the room released this cut at cap right away ("review reached ten percent of the run's
  spend ...") with total 0, and status now reads round `passed`. The judge's cut score has not been taken. Check whether `cut ... --score` still records a score from `passed`.
- Cut stills index: build/cut_stills/index.json (40 frames pulled from final.mp4: the 37 earlier frames plus 731, 733 and 736). I read a full-size
  frame from every shot and from each move (f0006, 0060, 0115, 0175, 0240, 0270, 0316, 0400, 0445, 0500, 0600, 0733, 0927). No text ran past x 120 to 900.
- Transcript: build/final.transcript.json (heard lines from final.mp4.reel.json plus the film.json word times).

### Refused, for the orchestrator
- Writing briefs/reel-cut-video-judge-1.md was REFUSED by the hook, verbatim: "Only the video-judge writes a score or film_review.json, and only the
  orchestrator starts it. A producer never writes or edits a judge's file." The orchestrator writes it. The facts it needs: video build/final.mp4,
  video_sha256 325729504a47e5ea6844f50403dfb4fb8582243ef85b0e832495e528f05d2b22, stills build/cut_stills/index.json, sheet build/final.mp4.sheet.jpg,
  checks build/final*.mp4.checks.json, transcript build/final.transcript.json, script room/narration.json, plan room/scene_plan.json, claims
  out/2026-12-28/claims.json, result briefs/results/reel_cut1_video-judge.json in the cut format of .claude/agents/video-judge.md (stage "cut", all 27
  items, all 28 HARD ids, no n/a). Word timing is ESTIMATED: voice_timing.json method is syllable_estimate, film.json word times can be up to 0.3 s off
  from it, no forced alignment is recorded, and only the line boundaries are measured from the takes.
### Next
Orchestrator: judge brief, judge, then `director_room.py cut 2026-12-28 out/2026-12-28/room/build/final.mp4 --score out/2026-12-28/briefs/results/reel_cut1_video-judge.json --square out/2026-12-28/room/build/final_square.mp4 --voice-only out/2026-12-28/room/build/final_voice_only.mp4`.
### Open notes
- Kit sheet: a zero-note look still needs a director-only `submit debate` before `submit score`. The sheet does not say so.
- Kit sheet: SETS (../sets/sets) is not on the custom-shot export list. It is the only way to draw actors over a component's own layer.
- Still open from the judge: links_but_therefore (AND THEN under a spoken 'But'), stake_line, one_fact_per_sentence (all voice-locked).
### Gemini takes left
10 of 18 spent (reel_voice.spent = (10, 10)), none this pass. Revoices 0 used.

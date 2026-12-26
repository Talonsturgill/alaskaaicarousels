# handoff, deck Reel 2026-12-25 (No.144), SCRIPT stage done

## Done and locked
- brief submitted: `out/2026-12-25/room/brief.json` (input `brief_in.json`), claims C01 to C07 signed by claims-fact-checker-1, target_runtime_s 30 (voice cap 39 s).
- beats submitted: `out/2026-12-25/room/beats_in.json`, 5 beats, THEREFORE / BUT / BUT / THEREFORE.
- narration: `out/2026-12-25/narration.json`, 5 lines, 85 words, no commas, decimals spelled out, pause_before_s 0.7 on the last line. `reel_voice.py --lint out/2026-12-25/narration.json --film` clean. NOT yet signed (no fact_check block).

## Lines as written (claims)
1. Fairbanks permafrost readings rose zero point one two radians in spring thaw and fell back in refreeze. (C03)
2. Now a paper with two UAF scientists reports that swing from about fifteen months of seismic noise. (C06, C02)
3. But the authors attribute zero point zero six radians to seasonal shifts in where the noise comes from. (C04)
4. Instead they point to changes in the ground itself as the larger cause of that swing. (C04)
5. So the network is set to stay in continuous operation near Fairbanks until September twenty twenty seven. (C05)
hook_who "Fairbanks", hook_stake "permafrost" (both inside the first 9 tokens).

## Next step (`director_room.py status` prints)
Fact-checker signs narration.json (`fact_check {by, lines_sha256, open_flags: []}`), then the build producer voices it ONCE
(`deck_reel.py --film x --measure --copy out/2026-12-25/copy.json --out x`) and `submit 2026-12-25 voice narration.json result.json`.

## Open notes
- Pace risk: the room locks 160 to 185 wpm. Sulafat read 146 to 154 tonight. Lines are 16 to 18 words with no commas to read as fast as she reads; expect about 34 to 36 s, under the 39 s cap. If A11 still refuses, do not re-voice on pace alone with the run near 15 takes: the room locks soft misses when a revoice can't be paid.
- No machine learning in the voice: C07 (preprint) is not used. 0.06 is never compared to 0.12. No sensors, stations or hardware named. No local stake invented.
- Fact-checker points to look at: "Fairbanks permafrost readings" (record: phase of a seismic deployment near Fairbanks studying permafrost); "two UAF scientists" (Whitney and Huettmann, UAF EWHALE Lab); "spring thaw" and "refreeze" only, per C03.
- Gemini takes: 0 spent of 18 for this post (reel_voice.spent = (0, 0)); about 15 left in the run per the orchestrator. Five lines = five takes.


## SIGNED LINES (fact-checker). These replace every earlier list
1. Fairbanks-area permafrost seismic phase rose zero point one two radians in thaw and fell in refreeze.
2. Now a paper with two UAF scientists reports that swing from about fifteen months of seismic noise.
3. The authors attribute zero point zero six radians to seasonal shifts in where the noise comes from.
4. They say changes in the ground itself dominate the signals they observed.
5. The network is set to stay in continuous operation near Fairbanks until September twenty twenty seven.
Already in narration.json with the sha. Locks: 0.06 is never drawn or said as a share of 0.12; the paper compares it with 0.11 to 0.53 rad. The array is near Fairbanks, not in it. Never reword a line.


## BUILD stage, attempt 1 (2026-12-26): STOPPED at submit voice, A11 refusal

### Done
- Voiced the signed lines (unchanged, sha 5c7862c2...). Two voicings were paid by mistake: `voice_takes.py out/2026-12-25`
  (5 takes, budget tag "untagged", files `out/2026-12-25/result.json` + `out/2026-12-25/takes/`, 28.90 s of speech) and then
  `deck_reel.py --measure` (5 more takes, tag "2026-12-25"; its prompt digest differs, so it did not hit the first cache).
  The deck_reel takes are now cached (a second measure was free) and are the ones `video_kit.py voice` will mix, so the
  result to submit is `out/2026-12-25/result_deckreel.json` (seconds 7.07, 6.08, 5.52, 4.08, 5.68 = 28.43 s).
- Heard: line 3 "The author's attribute 0.06 radians to seasonal shifts and where the noise comes from" (whisper heard "and" for "in");
  line 5 "until September, 2027". All lines otherwise match.

### Refusal text (gate is right, the sheet agrees)
`python3 scripts/director_room.py submit 2026-12-25 voice out/2026-12-25/narration.json out/2026-12-25/result_deckreel.json`
REFUSED
  A11: the takes read at 156 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch

Why it can't lock over pace: `can_revoice` is true (revoices 0, room budget left min(18-10, 60-10) = 8 >= 5 lines), so A11
stays a hard refusal. 78 words over 30.18 s (incl. 1.6 s of gaps and 0.15 lead) = 156 wpm; 160 needs length <= 29.40 s.
Trimming the last pause to 0.6 saves only 0.1 s.

### Decision needed from the orchestrator (I did not re-voice, per the brief)
- Option A: authorize a re-voice. Note: same words + same voice + same prompt hits the cache and returns the same audio,
  so a re-voice must change the take (prompt or words) and costs 5 takes. A new wording needs a new fact-check signature.
- Option B: if the run budget across checkouts is treated as spent, the room drops A11 and locks over pace.
- Room is still in round `voice`, attempt 1; nothing after the voice was built.

### Gemini takes
This checkout (run carousels-2026-12-26T060432Z): 10 paid (5 untagged + 5 "2026-12-25"). velocity-worktree
(run carousels-2026-12-26T063721Z): 40. Total about 50 of 60 for the run; this post 10 of 18.

### For the build once the voice locks
Slide art (read only, owned by another runner): `out/2026-12-25/slides/slide-01.html` .. `slide-07.html`. Locks: never draw 0.06 as
a share of 0.12 (paper compares it with 0.11 to 0.53 rad); no cause implied for the September 2027 line; array is near
Fairbanks, not in it; no sensors, stations or hardware drawn; no AI shown.


## LINE 1 CHANGED AND SIGNED (replaces line 1 above)
1. Fairbanks-area permafrost seismic phase rose zero point one two radians in the thaw and then fell back in the refreeze.
Lines 2 to 5 unchanged (cached takes, free). Voice ONLY through deck_reel.py --measure (never voice_takes.py: different cache key, pays twice). One new take expected. Final pause now 0.6. If A11 still misses by a hair, keep the fastest take per line from result_deckreel.json and result.json if the kit can mix them.


## BUILD stage, attempt 2 (2026-12-26): voice LOCKED, plan + animatic SUBMITTED, room is in `room` (panel look owed)

### Done and locked
- Voice: signed lines (sha 09397e66...) voiced once via `deck_reel.py --measure` (1 paid take, line 1; lines 2 to 5 cached).
  Takes result `out/2026-12-25/result_deckreel_v2.json` (7.08, 6.08, 5.52, 4.08, 5.68 s). `submit voice` passed:
  voice_sha f1bca958..., 30.09 s, A11 clean (82 words). Room files: `room/voice_timing.json`, `room/takes_result.json`.
- Plan: `room/scene_plan.json` (generated by `room/gen_plan.py`; regenerate, then rerun `video_kit.py music ... --voice` to snap).
  11 shots, 5 compositions, all custom: V144Map (s1a, s5b), V144Trace (s1b, s1c), V144Paper (s2a, s3a, two plain author
  figures, no likeness), V144Months (s2b), V144Sources (s3b), V144Ground (s4a, s4b), V144Timeline (s5a). Sources in
  `room/custom/`, kit bindings `room/kit.json`, film data `room/film.json`. validate clean, preflight 92 pass.
  plan_sha 05f41e46... Track logged by `video_kit.py music`: humdrm_yakoezi (100 bpm), 7 of 10 cuts on beat.
- Animatic: `room/render/animatic.mp4` (31.5 s, sound pass, motion pass, live motion median 0.042, dominant share 0.254),
  submitted; preflight passed again on it. Contact sheet `room/render/animatic.mp4.sheet.jpg`.
- Engine: own clone at `out/velocity/engine/video-engine` in THIS checkout (velocity-worktree untouched). Custom files installed.

### Next step (`director_room.py status` prints)
Round `room`: this is a DECK lane room, so unlike velocity it wants the panel's first look: naive-viewer, critic-swipe,
critic-craft, fact-checker each `submit notes ROLE` on the animatic, room-moderator merges, director `submit debate`,
then video-judge `submit score`. `director_room.py approved 2026-12-25` exits 1 until then. After approval the build is:
  R=out/2026-12-25/room; E=out/velocity/engine/video-engine
  python3 scripts/video_kit.py install --engine $E --custom $R/custom
  python3 scripts/video_kit.py prep --plan $R/scene_plan.json --kit $R/kit.json --copy out/2026-12-25/copy.json --out $R/film.json
  python3 scripts/video_kit.py render --engine $E --film $R/film.json --out $R/render/final_silent.mp4 --concurrency 2
  python3 scripts/video_kit.py voice --film $R/film.json --silent $R/render/final_silent.mp4 --copy out/2026-12-25/copy.json --out $R/render/final.mp4 --lane deck --edition 2026-12-25 --square-out $R/render/final_square.mp4
  then the pin (wordless pin_art.png, `pinterest_pins.py compose`), then `director_room.py cut 2026-12-25 $R/render/final.mp4 --square $R/render/final_square.mp4` (no --score).

### Open notes
- Refusal text for the kit sheet: `video_kit.py voice` refused the first animatic with "deck_reel: re-time the film so every
  line fits its scene ... line 5 needs 6.0s, its scene gives 4.7s". deck_reel keeps about 1 s after the last scene and 0.3 s
  after the last take, so plan `length_s` must run about 1.4 s past the last word. Fixed: length_s 31.5, s5b holds to 31.5
  (L1 allows 2.0). The sheet does not say this.
- Music: the --no-log animatic mixed "Funk City" (reatch_funk_city), not the logged humdrm_yakoezi the cuts were snapped to.
  Check the track the logged final voice picks; if it differs, rerun `video_kit.py music` with that track logged or note it.
  Credit is drawn from 29.94 s. MacLeod/Reatch credit must go on every platform.
- Whisper hears "refreeze" as "rephrase" (line 1) and "in where" as "and where" (line 3). Transcript match should still clear 0.9;
  if `cut` refuses on it, fix nothing in the words (signed).
- Preflight loses 8 points it can't win back without rewording: links_but_therefore (lines 3 to 5 have no turn word in their
  first five words) and one_fact_per_sentence (line 1 is 20 words). Both are locked by the signature.
- Locks held on screen: 0.06 shown only as a red stamp "0.06 RADIANS / ATTRIBUTED TO NOISE DIRECTION" on the paper, never beside
  0.12; no sensors, stations or hardware drawn (the bearing ring centre says NEAR FAIRBANKS, empty); no AI; the timeline flag for
  September 2027 shows no cause; map pin label NEAR FAIRBANKS at the gazetteer point (GNIS 1401958) via akProject, no kit map props.
  Seasons on screen: SPRING THAW and AUTUMN REFREEZE only (C03). Ground cross section and bearing ring are illustrations (tag on).
- Map declaration (custom map, w 900 at x 90, y 500): K = 1572.285, label NEAR FAIRBANKS anchored at akProject(-147.7163889, 64.8377778).
- Slides in out/2026-12-25/slides/ were read, not edited, and are not used by this film (all shots are custom).

### Gemini takes
This post: reel_voice.spent = (6, 11) after this stage (1 new paid take). Further renders reuse cached takes (free).


## ROOM prep (runner, 2026-12-26): music settled, new animatic submitted, panel briefed

- Music: humdrm_yakoezi and reatch_funk_city are both `lanes: ["velocity"]` tracks. `video_kit.py music` defaults to
  `--lane velocity`, so the plan pick was logged as `velocity 2026-12-25` (a stale append-only entry, left as is), and the
  `--no-log` animatic read no log at all (Funk City, velocity 1's track). Fix: `gen_plan.py`, then `video_kit.py music
  --lane deck --voice room/voice_timing.json` logged `deck 2026-12-25 airport_lounge` (Kevin MacLeod, 130.4 bpm, real
  ending, 5 of 10 cuts on beat). Plan resubmitted, film.json re-prepped, animatic re-rendered and mixed WITHOUT --no-log
  (`music_log: kept`, airport_lounge). The final `video_kit.py voice --lane deck` keeps the same track. Never mix with --no-log.
- Animatic sha dd2a5846..., 31.5 s, sound pass, motion pass, film_preflight 92 (bar 92). Credit from 29.94 s.
- Stills index `room/render/stills/index.json` (22 frames), transcript `room/render/transcript_words.json`.
- Map declaration `room/map.json`: geo_check OK (pin tip at local 606.19, 175.6). The NEAR FAIRBANKS text sits 130 px above
  the tip (about 530 km on this scale): declared at the pin, flagged to the fact-checker.
- Panel briefs: out/2026-12-25/briefs/6-7-{naive-viewer,critic-swipe,critic-craft,fact-checker}-1.md, outputs
  out/2026-12-25/reviews/room-look1-<role>.json. Next: `submit notes ROLE <file>` each, then room-moderator, director debate.


## ROOM DEBATE + REBUILD (velocity-producer as director, 2026-12-26): debate submitted, new plan and animatic submitted

### Done and locked
- Debate: `room/debate_in.json` submitted (accepted, 39 notes). 25 merged items: 19 accept, 4 counter (m1, m3, m11, m12: spoken words locked, fixed in picture), 2 reject on facts:
  m5 (0.06 is compared in the paper with 0.11 to 0.53 rad, never half or a share of 0.12) and the AI half of m3 (abstract names no AI). FACT m24, m25 fixed.
- Plan: `room/scene_plan.json` from `room/gen_plan.py`, plan_sha 7bff989c..., 10 shots, validate PASS (3 notes), film_preflight 92 pass (plan and `--animatic`).
  Music re-snapped with `video_kit.py music --lane deck` (airport_lounge kept, 8 of 9 cuts on beat).
- Compositions (`room/custom/`, old ones archived in `room/custom_v1/` with the v1 plan and kit): V144Ground (s1a, s1b, s1c, s4a, s5a, s5b: the ground cross section near
  Fairbanks, spruce, tussocks, snow, ACTIVE LAYER and PERMAFROST bands, thaw front, seismic waves; camera framed per shot, locked off), V144Paper (s2a), V144Months (s2b),
  V144Field (s3a, authors on the tundra), V144Sources (s3b, overhead). V144Lib.ts holds heard word onsets (faster-whisper on the locked voice) and the film's own captions.
  kit.json: `captions: false` (see open notes), one extra scene event on l1 "refreeze" so s1c has a peak.
- Animatic: `room/render/animatic.mp4`, sha256 3ad6f9ab7becb059ebcfd8efec6e8d666a49c6e381ceded6bbf2f795e11be367, 31.5 s, mixed WITHOUT --no-log
  (music_log kept, airport_lounge), sound pass (-15.9 LUFS, voice over music 22.1 dB), motion pass (9 compositions, dominant 0.206, live motion median 0.053).
  `submit animatic --stem room/render/animatic.mp4.voice.flac` passed ("animatic measured").
- Stills index: `room/render/stills_v2/index.json` (every 1.5 s, f0915 = frame pulled from the MIXED animatic at 30.5 s inside the credit window, f0944 last frame).
  The old index `room/render/stills/index.json` is the first animatic's.

### Which note each change answers
- Frame 0 is the finished hook: ground cross section with PHASE +0.12 RAD curve, THAW up, REFREEZE down, both bands named (H1, H3, H8, m1, m2). Ice glints on "permafrost".
- Real scenes not cards (c8, c10, R4, m15): ground, tundra eye level with authors, tundra from above, journal page, seismogram record. Snow, thaw water, refreeze crystals, waves slow in thawed ground.
- 15 months once (m7, m14): s2b only, MONTH 1 / MONTH 15 labelled from its first frame, 15th fills on "fifteen".
- Bands labelled in every ground shot (m9, n7, P4, P7). Payoff longest (m10, m11): s4a 5.06 s locked off, MAINLY THE GROUND lands on "signals" and holds through s5a
  (about 5.2 s); UNTIL SEPTEMBER 2027 chip shows about 1.8 s, lifts away, curve redraws, last frame = frame 0 (L1, L2, m21).
- FACT f1 (m24): real C01 title whole on the page, Journal of Vibration and Acoustics, Online December 20th. FACT f2 (m25): MacLeod CC BY 4.0 credit readable on
  the mixed frame at 30.5 s (drawn by deck_reel from 29.94 s; the silent-render stills never show it, which is why the first check missed it).
- 11 authors / 2 at UAF (m6): 11 plain figures, two turn gold on "two", "11 AUTHORS", "2 AT UAF", "(University of Alaska Fairbanks)". No EWHALE.
- Figures act (m17 to m19): point at the noise on "attribute", look on "authors", nod on "radians"; one-off breaths and keyed blinks, no timer bob.
- Type (m22, m23, T4, T5): every string at least 48 px inside x 130 to 900, halos for contrast. Captions are the film's own 60 px cards, at most 20 characters.
- Timing (m16): action peaks keyed to heard onsets; plan peak_s uses them (within 0.45 s of voice_timing).

### Open notes
- Refusal-free, but for the kit sheet: the kit's caption cards (`captionCards`, maxChars 34, not 20 as the sheet says) split "zero point | zero six radians" across two
  cards on line 3 (a T1 split the preflight can't see, it checks only caption_chunk). Fixed by `captions: false` and drawing cards in V144Lib with digits ("0.06 radians").
- `video_kit.py music` downbeat snap pulls cuts back to downbeats and undid two retimes; lengths_vary_payoff_hold needs cut times chosen off the snap's reach (6.4, 11.4).
- Remaining preflight losses are locked by the signature: links_but_therefore, one_fact_per_sentence (8 points).
- The judge's plan score is likely the only review round (round_cap 1). Whisper still hears "rephrase" for "refreeze"; words untouched.
- Locks held: 0.06 never beside 0.12, array near Fairbanks, seasons on screen only THAW / REFREEZE (no other season word; "thaws and refreezes yearly" names no season),
  no cause for September 2027, no sensors, stations, hardware or AI drawn, no map in this cut (map.json and geo_check no longer apply).

### Next step (`director_room.py status 2026-12-25`)
Round `room`, animatic measured for plan 7bff989c. Status still prints the first-look text; the debate is done, so next is the video-judge's `submit score` on
`room/render/animatic.mp4`. After approval, the build commands in the BUILD attempt 2 section above (render final, voice --lane deck --square-out, pin, cut without --score).

### Gemini takes
No new takes (reel_voice.spent('2026-12-25') = (6, 11) before and after). Every render reuses the cached locked voice.

## Director note, 09:20Z: review is AT CAP (10.6 percent)
No further judge look on the plan is available now. After the picture fixes, if the room code offers its own cap or best-version release, use that documented path and make the final render. If the code still demands a plan score, stop and report exactly what it says. Never write a score yourself, never edit the gate. The last three phases will grow the run's non-review spend, so the final cut may still get its look.


## PLAN SCORE 1 FIX (velocity-producer, brief 6-7e, 2026-12-26): score submitted, picture fixed, plan + animatic resubmitted, room waits for the judge

### Room state
- `submit score` with `plan_score.json` as written: total 49, hard P4 and T5, released at cap (review spend at ten percent), round went to render.
- I then fixed every picture miss and resubmitted, so per the sheet the room went render -> animatic -> room. `approved` now exits 1 until a fresh judge score.
  status: round `room`, panel [fact-checker], event "animatic measured" for plan cfe5eaba. The cap is already reached on spend, so the next `submit score` releases (or passes) to render.

### Files (sha256)
- `room/scene_plan.json` cfe5eaba10bfc00ac1f458587687d4ccbd615148e3ad4391caebbce592a6cfc6 (validate PASS, 3 notes; film_preflight 92 pass with `--claims out/2026-12-25/claims.json`)
- `room/render/animatic.mp4` 3b82e7c9cd2d96c33ba1bb6498d6d5aced62142055be31032501193e7043efa2, 31.5 s, mixed WITHOUT --no-log (music_log kept, airport_lounge, credit drawn from 29.94 s), sound pass (-15.9 LUFS, voice over music 22.1 dB), motion pass (9 compositions, dominant 0.19, live median 0.052). Stem `animatic.mp4.voice.flac`.
- `room/kit.json` c7da274c... (`tag: ""`: the kit's 22 px chip is off, the components draw their own 48 px ILLUSTRATION chip), `room/film.json` 96559037...
- custom: V144Ground 192edd54..., V144Field f6fe1993..., V144Lib efbcd977..., V144Months bffad06a..., V144Paper dd00b08f..., V144Sources f3e6e661...
- Plan build: `room/gen_plan.py` (28dc9120...), then `video_kit.py music --lane deck --voice room/voice_timing.json`, then `room/post_snap.py room/scene_plan.json` (202de7e5...: sets the cuts the snap can't keep, the s1a/s1b/s3b captions, s3a hold, s3b peak).
- Stills: `room/render/stills_v3/index.json` (23 component stills plus a26.0.png and a30.6.png pulled from the mixed animatic). I looked at each at full size.

### What changed (judge item -> fix)
- P4: VIEW FROM ABOVE removed from V144Sources. SEISMIC NOISE now drawn only in s1b (fades in on "seismic"), s1c, s4a and listed in each of those shots' props (carries "seismic" / "signals"); taken off s1a and s5b because no honest spoken word under s5b carries it (frame 0 and the last frame both lack it, so the loop still matches). 2 AT UAF in s3a props (carries "authors"). s5a no longer lists or draws MAINLY THE GROUND.
- T5: ILLUSTRATION chip 48 px bold at x 130..516, y 140..212 on every shot; snow, specks, bubbles and crystals are not drawn within 30 px of it (s5a included). Key number now "+0.12 RAD" at 96 px gold with "PERMAFROST SEISMIC PHASE" (48 px, the signed words, also the judge's lay anchor for hook_test) above it; NEAR FAIRBANKS above that.
- first_change_1_5s: first cut at 1.06 s (s1a wide -> s1b closer), plus the ice lenses light on "permafrost" and stay lit.
- adds_beyond_words: thaw starts on "rose" (snow stops, layer browns, pools open) and holds while the dot sits at the top; refreeze starts on "fell" and runs through "refreeze" in s1c. Plan wording "which is why" removed.
- pairs_mean: MAINLY THE GROUND lives only in s4a and lifts away from 24.1 s (gone by 24.35 s), before the cut at 24.52 and THE NETWORK KEEPS LISTENING at about 24.6; never with the September 2027 chip.
- sound_off_ease: every ground, field and overhead label sits on an opaque plate; s5a PERMAFROST labels moved into the clear band between the two waves; s4a drops the band subtitles so the swelled waves keep 30 px; ice lenses never drawn in label rows or under the caption; the lower wave is clipped above the caption card; THIS GROUND ring widened to 200 px so its dashes never cross the label.
- verb_objective_obstacle: s2a objective "be counted as two of eleven", obstacle "nine other names on the page". s3a both UAF figures gold, outlined and spaced apart; the second turns its head to the glow on "radians" and nods (second character entry in the plan).
- lengths_vary_payoff_hold: cuts 11.18, 13.48, 17.62, 19.46: s2b 2.3, s3a 4.14 (hold), s3b 1.84, ratio 2.25. Every one of the 9 cuts sits on an airport_lounge beat (1.06, 6.12, 7.96, 11.18, 13.48, 17.62, 19.46, 24.52, 27.74). s3b's source swing now starts with the shot (17.62); voice_timing has "shifts" at 17.73, heard at 17.44.
- links_but_therefore: b4 link relabelled AND THEN (no cause drawn for September 2027).
- three_metaphors: recorded honestly in key_idea_metaphors: no other payoff picture was weighed; the debate killed the map, compass ring and timeline card of the first cut. No invented alternatives.

### Still open
- Locked spoken items stay lost: stake_line, one_fact_per_sentence, links_but_therefore turn words, pace_pause. I did not move the 0.6 s pause: it sits inside the locked voice (voice_sha f1bca958); editing the takes changes the voice sha and voids the plan verdict and every timing. No new Gemini takes (spent ('2026-12-25') = (6, 11) before and after).
- Whisper still hears "rephrase" for "refreeze" and "and where" for "in where"; words untouched.
- Small: MONTH 1 / MONTH 15 in V144Months reach x 120 and 897 (pre-existing, not flagged). Labels fading in over 0.8 s at the end of s5b show falling snow through their plates while they fade in.
- For the kit sheet: `film_preflight.py --claims room/brief.json` reports false FACT hard fails (it wants `{claims: [...]}`; a list crashes it); `out/2026-12-25/claims.json` is the file that works. `video_kit.py music` snaps a 1.4 s first cut to 1.52 (past H8's 1.5), so cuts are re-set after the snap.

### Next step (exact)
Fact-checker look (panel), then the video-judge scores `room/render/animatic.mp4` (sha 3b82e7c9...) and runs `python3 scripts/director_room.py submit 2026-12-25 score <plan_score_2.json>`.
Once `python3 scripts/director_room.py approved 2026-12-25` exits 0:
  R=out/2026-12-25/room; E=out/velocity/engine/video-engine
  python3 scripts/video_kit.py install --engine $E --custom $R/custom
  python3 scripts/video_kit.py prep --plan $R/scene_plan.json --kit $R/kit.json --copy out/2026-12-25/copy.json --out $R/film.json
  python3 scripts/video_kit.py render --engine $E --film $R/film.json --out $R/render/final_silent.mp4 --concurrency 4
  python3 scripts/video_kit.py voice --film $R/film.json --silent $R/render/final_silent.mp4 --copy out/2026-12-25/copy.json --out $R/render/final.mp4 --lane deck --edition 2026-12-25 --square-out $R/render/final_square.mp4
  then sound_check, motion_check (geo_check n/a: no map in this cut), the pin (wordless pin_art.png, `pinterest_pins.py compose`), then
  python3 scripts/director_room.py cut 2026-12-25 $R/render/final.mp4 --square $R/render/final_square.mp4   (no --score)
Nothing committed, pushed or published. Only the Reel's room files were touched.

## FINAL RENDER brief 6-7g (velocity-producer, 2026-12-26): STOPPED at step 1
- `python3 scripts/director_room.py submit 2026-12-25 score out/2026-12-25/room/plan_score_2.json` (file as written) -> exit 1:
  `REFUSED / the judge scores after the debate`
- `python3 scripts/director_room.py approved 2026-12-25` -> exit 1:
  `NOT APPROVED / the room has not passed this plan (round room) / scene_plan.json changed after the room passed it; it goes back through the room / the voice changed after the room passed the plan`
- status: round `room`, review_round 1, round_cap 1, debate_round 0, revoices 0, panel [fact-checker], last event "animatic measured" 09:39:46Z.
- Per brief: no TSX fixes, no render, no plan/animatic resubmit, no score/state/gate edits. Nothing committed. Gemini spend unchanged.
- Next: the room wants the debate step (`submit notes ROLE` by the panel, `submit debate` by the director) before it accepts a score; the orchestrator decides.

## REVOICE brief 6-7j (velocity-producer, 2026-12-26): STOPPED at step 2, signed line 1 fails the voice gate
- Done in the room: `submit notes fact-checker` (4 FACT notes), `submit debate` (`room/debate_look2_in.json`, director only, F1 to F4 accepted with change), `revoice --to voice --lines 1` (revoices 1 of 2, round `voice`, attempt 2).
- `out/2026-12-25/narration.json` now holds signed L1 (deck_reel_l1_sign_2.json), new hook_options, fact_check lines_sha256 77861a61...; locked v1 copy kept in scratchpad only. Room's own room/narration.json unchanged.
- REFUSAL (reel_voice --lint --film, also opener_problems at `submit voice`, hard): "the first spoken line has no hard number in its first 6 words (it opens "At a Fairbanks-area permafrost site, geometric")". Signed B and C fail the same way. deck_reel --measure lints first, so nothing was voiced. Takes spent: 0 (spent stays (6, 11)).
- Lint-clean candidates for the fact-checker (zero at word 6): (1) "Fairbanks-area permafrost geometric phase rose zero point one two radians in the thaw and then fell back in the refreeze." (2) "At a Fairbanks-area permafrost site, zero point one two radians is how far geometric phase rose in thaw and fell in refreeze." (3) "At a Fairbanks-area permafrost site, zero point one two radians is how far geometric phase rose in the thaw, then fell back."
- Labels GEOMETRIC PHASE / OF SEISMIC NOISE and THE AUTHORS are signed. No picture, plan or animatic change made yet (all of step 3 waits for the new word timings).
- Next: fact-checker signs one candidate; then put it in narration.json lines[0] and hook_options[0], recompute lines_sha256, lint, `deck_reel.py --film x --measure --copy out/2026-12-25/copy.json --out x` (1 paid take), `submit 2026-12-25 voice out/2026-12-25/narration.json <result.json>`, then brief 6-7j steps 3 to 5.

## REVOICE 2 brief 6-7l (velocity-producer, 2026-12-26): line 1 voiced, plan + animatic resubmitted, room at round `room`
- Line 1 = signed deck_reel_l1_sign_3.json; narration.json lines_sha256 31de5157..., hook_options/who/stake updated; lint clean (86 words). Voice locked 64a0e6c9..., 32.37 s. Takes: 1 paid (spent (6,11) -> (7,12)); lines 2 to 5 cached.
- Animatic `room/render/animatic.mp4` sha 5e1fe099d8f95d561600f2c46e3e66b9d77c8772328bbe0fa9f31b57ae7676b6, 33.77 s, airport_lounge kept (skip_s 269.52, real ending), sound + motion pass. Plan `room/scene_plan.json` sha 5f2d76243571ed7640ae7564a74dee41cf7ec32d0fb08d44b9a19909a9e85e7c: validate PASS (2 T6 notes), preflight 92 pass. Stills `room/render/stills_v4/index.json` (21 frames, all 10 shots viewed full size).
- Changes: F1 GEOMETRIC PHASE / OF SEISMIC NOISE on s1a, s1b, s5b; F2 figures 2 and 4 lit; F3 THE AUTHORS in s3a (signed label); F4 plan text; T4 tag y 250..322, stacks ~110 px lower, captions y 1150..1254; s3a nod and look-turn dropped; MAINLY THE GROUND on "ground" 23.2 to 26.2 s, gone 26.45 s; SEISMIC NOISE off line 1 (no spoken word carries it); cuts on beats 1.5/7.94/10.24/13.92/15.76/19.91/22.21 (J, "They" 22.04)/26.81/28.65; key_idea_metaphors now records two weighed alternatives. Earlier fixes kept.
- For the kit sheet: `video_kit.py voice` without `--lane deck` picked another track (Funk City with --no-log, humdrm_yakoezi "kept" without); with `--lane deck` it keeps airport_lounge. `video_kit.py music` would re-pick a track, so plan.music was carried and re-gridded in gen_plan.py instead.
- Next: fact-checker look on the animatic, then the video-judge `submit 2026-12-25 score`; after `approved` exits 0, the build commands in the PLAN SCORE 1 FIX section (voice with `--lane deck`). Nothing committed, pushed or published.

## FINAL REEL brief 6-7o (velocity-producer, 2026-12-26): plan released, final cut built, room RELEASED at cap (round `passed`)

### Room
- `submit notes fact-checker notes_in/fact-checker_look3.json` (0 notes); `submit debate debate_look3_in.json` (director velocity-producer, nothing merged, plan stands); `submit score plan_score_3.json` as written -> total 78, no hard fail, `released_at_cap` (review spend cap), round render. `approved` exit 0. Plan and animatic NOT changed or resubmitted (plan 5f2d7624..., voice 64a0e6c9...).
- `cut 2026-12-25 render/final.mp4 --square render/final_square.mp4` (no --score): transcript match 0.943, no hard fail, released at the round cap (review_round 3), status `passed`, next "the video may go to the upload helper". The judge never scored this cut (total 0 in the room record).

### Picture fixes in TSX only (each a difference from the plan; plan file unchanged)
- s1b: PERMAFROST label kept (48 px at y 1106) while "permafrost site" plays, plus five lit ice lenses right of it (LENS1B). Not in s1b's props_and_labels.
- s4a: the lone dash under SEISMIC NOISE removed (no ice lenses in s4a); a second wave in the PERMAFROST band (screen y about 1065) swells with the first; the deep 1060 wave is off in s4a; a small dim gold NOISE SOURCE glow (no text) at the right edge, x 1052 y 610, dimming as the ground swells.
- T4: caption card moved up 15 px to y 1135..1239 on every shot (V144Lib).
- T5: ABOUT 15 MONTHS is now "ABOUT" 52 px + "15 MONTHS" 96 px on one line (x 171..853), bracket and MONTH labels up 8 to 18 px; date chip is "UNTIL" 52 px over "SEPTEMBER 2027" 92 px (letterSpacing -4), chip x 132..892, y 440..630.
- Skipped: the 0.12 pulse/tick move (the tick at 3.65 s is a plan sfx and the pulse already sits with it on the heard number: whisper on the stem hears "0.12" from 2.58 to 3.84 s; the judge read voice_timing's estimated word times, which run about 0.4 s late on line 1), and the glint move to 1.78 s (the glint runs 1.02 to 1.52 s on the heard "permafrost" at 1.16 s; moving it would mean re-rendering the released file). Locked spoken items (stake_line, links_but_therefore, pace_pause) untouched.

### Files (sha256)
- `render/final.mp4` 61bbffacef77fa355eda1bff7895afd08ac5d2b7941b6f92a78c9cb5dac3e340 (33.77 s, 1080x1920), RELEASED
- `render/final_square.mp4` 083f2ba9e03ab86a2cbc1831e86a5e85b49bfe566f82847f3e48789d13bee81e (1080x1080)
- `render/final_silent.mp4` 7f45ec8d..., `render/pin/pin-reel-01.jpg` aaefbc89... (wordless `render/pin/pin_art.png` 393a0c98..., drawn by `pin_art.py`; title "Alaska permafrost near Fairbanks heard in its own seismic noise", number 0.12, label "radians the phase rose in the thaw")
- Stills, 13 frames each covering all 10 shots, every one viewed full size: `render/stills_final/index.json` cb2c8c1b..., `render/stills_final_square/index.json` a36a6aaa... (each frame's sha inside; made by `stills_final.py`). Pre-render stills `render/stills_v5`, `render/stills_v5b`.
- custom: V144Ground 35c31ebd..., V144Lib e3ee7df0..., V144Months 66aa64bd..., V144Field/Paper/Sources unchanged. Pre-fix copy in `custom_v4/`.

### Checks
- sound_check pass on both (-15.9 LUFS, true peak -3.5, voice over music 22.2 dB); motion_check pass on both (7 compositions, dominant 0.294, live median 0.044); geo_check n/a, no map in this cut (stale `map.json` still checks OK); transcript 0.943.
- Track: airport_lounge, confirmed in the voice output (`music_log: kept`). music_log `show`: the latest entry for edition 2026-12-25 is `deck 2026-12-25 airport_lounge` (08:32Z), so nothing recorded. An earlier entry `velocity 2026-12-25 humdrm_yakoezi` (08:07Z) is still in the log, which is append-only.
- Gemini: 0 takes spent, spent('2026-12-25') stays (7, 12).
- Credit line: Music "Airport Lounge" by Kevin MacLeod, licensed under CC BY 4.0, trimmed and mixed for this video.

### Open items
- Nobody has judged this cut. It shipped by the cap release, not by a score.
- Script misses stay lost: no stake line, the b4->b5 AND THEN, no long pause before l4. Whisper hears "rows" for "rose" and "and where" for "in where".
- No ice lenses show in s1a (the label band hides them), so the glint has nothing to sweep until s1b. The s2a paper card's bottom edge sits about 5 px above the raised caption. The drawn end credit (from 32.22 s) carries incompetech.com, from the tooling.
- For the kit sheet: voice_timing.json word times on the revoiced line 1 run about 0.4 s behind the heard audio (permafrost 1.78 vs 1.16, radians 4.36 vs 3.84), so judges reading voice_timing see sync misses that aren't in the audio.

### Next command
None in the room (status `passed`). Publishing goes through the upload helper / orchestrator. Nothing committed, pushed or published.

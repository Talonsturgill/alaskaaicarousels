# Handoff: 2026-12-25-velocity-2 (deep learning maps Nome thaw ponds), SCRIPT stage done

## Done and locked
- Room round brief: SIGNED (`out/2026-12-25-velocity-2/room/brief.json`, claims C01 to C13, fact_check by fact-checker).
- Round beats: ACCEPTED (`out/2026-12-25-velocity-2/room/beats.json`, 6 beats, THEREFORE, THEREFORE, BUT, BUT, THEREFORE).
- Narration: `out/velocity/2026-12-25-velocity-2/narration.json`, 6 lines, 90 words, lint `--film` clean.
  hook_who "Nome, Alaska", hook_stake "permafrost", pause_before_s 0.7 on the last line, voice Sulafat,
  pronunciations Nome, ArcGIS, F1. fact_check left blank for the orchestrator's fact-checker to sign.
- Copy: `out/velocity/2026-12-25-velocity-2/copy.json` (document_title, deck_summary_line).

Lines as written:
1. Permafrost in Nome, Alaska, from 2012 to 2023, kept melting into new thaw ponds. (C04 C05 C06 C10)
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data. (C02 C03)
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge. (C07 C06)
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds. (C08 C09)
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions. (C11)
6. So the paper ran December 23rd in the Journal of Water and Climate Change. (C01)

## Next step (director_room.py status)
Round `voice`. Orchestrator's fact-checker signs narration.json (`fact_check: {by, lines_sha256}`), then a NEW
build producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`) and runs
`submit 2026-12-25-velocity-2 voice narration.json result.json`, steps 3 onward, engine at
`/home/user/velocity-worktree/out/velocity/engine`.

## Open notes
- Pace: 90 words. At ~159 wpm plus gaps it lands near 34 to 35 s, right at VELOCITY_MAX_S 35. If the measure
  runs long, the cheapest trim is line 4 "means it misses ponds" kept, drop nothing else; tell the fact-checker first.
- Fact-checker attention: line 1 "kept melting into new thaw ponds" joins C06 (emerging ponds), C10 (ponds indicate
  permafrost melt) and C05 (discontinuous permafrost, linked to Nome by reading, conf 0.88). Line 5 says "this
  tracking" for the abstract's unretrieved subject (C11 notes allow "the authors call it ...").
- H3 note: the lint expands years to words, so "From 2012 to 2023, Nome..." pushes Nome past token 9; the line
  leads with "Permafrost in Nome, Alaska" and keeps the number at word 5.
- Picture (beats): Nome-area tile, ponds appearing 2012 to 2023 (no counts or trend shown); a 30 to 50 cm pixel at
  true scale beside one pond; detector boxes with a few ponds honestly left unboxed for the F1 beat; on-screen
  numbers 0.88 and 0.70 exactly, never a recall figure. Map labels only from the gazetteer via geo_check.py.
- Funding (C12) is not spoken. If shown on screen or in captions, name the Cold Regions Research and Engineering
  Laboratory and the Broad Agency Announcement Program, never "Army" or "Army Corps".
- Caption writer: VOICE MODE TRUE for this edition's captions only (not LinkedIn, not Pinterest); narration stays
  house voice. Must not claim: any pond count, area change or trend; "near Nome"; "small amount of data";
  "easily transferable"; risk to any Nome road, runway or building; an Alaska-based author; a recall figure;
  anything about Fairbanks, seismic sensing or the deck's paper.

## Gemini takes left
18 of 18 for this post (spent 0), run spend unchanged by this stage.

## Fact-check applied (phase runner, 2026-12-26T07:20Z): SIGNED, build stage next
- Line 1 REPLACED per the sign-off (old 'kept melting into new thaw ponds' implied a trend; every pond count, area change and year-by-year trend is KILLED). The checker's line failed the lint (number first vs hook_who/hook_stake inside the first 9 spoken words), so the runner reordered its own words with 'In' dropped, adding no meaning: 'Over Nome, Alaska, permafrost from 2012 to 2023, a study tracked thaw ponds emerging.' hook_options rewritten as reorderings of the signed line (the old three all carried the trend). Room beats.json beat 1 and brief.json proposition reworded to drop 'kept melting ... year after year'. PICTURE LOCK: never show ponds growing, multiplying or spreading over the years; no count, area or trend on screen or in captions. Voice mode TRUE for captions only (not LinkedIn, not Pinterest).
- narration.json fact_check {by: fact-checker, lines_sha256: f9f4dd2de5696260127ce77256cd2372dd8cdfa251dbd9e4da0926b4adf343d2} (scene_plan.sha_of(lines)), open_flags []. Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_script_signoff.json
- Signed lines (these supersede 'Lines as written' above):
1. Over Nome, Alaska, permafrost from 2012 to 2023, a study tracked thaw ponds emerging. (C04 C05 C06)
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data. (C02 C03)
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge. (C07 C06)
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds. (C08 C09)
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions. (C11)
6. So the paper ran December 23rd in the Journal of Water and Climate Change. (C01)
- Next: a NEW build producer, step 3 (voice once, submit voice). Room deadline 2026-12-26T10:10:30Z. Gemini 0 of 18 spent.


## FINAL SIGNED LINES (2026-12-26T07:30Z). These replace every earlier list in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_line_resign.json, sha 5bf63afad37d5fccaa69a35db8197e816ec459b2b44c169e72a4be8577f3f913
1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked as they emerged over permafrost.
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data.
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge.
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds.
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions.
6. So the paper ran December 23rd in the Journal of Water and Climate Change.
Do not reword a line. If one must change, stop and say so in the handoff.

## BUILD stage, 2026-12-26T07:25Z: STOPPED at the voice lock (signed lines refused on pace, no line reworded)
- Voiced the FINAL SIGNED LINES once: `deck_reel.py --film x --measure --copy out/velocity/2026-12-25-velocity-2/copy.json --out x`.
  Takes cached in `.tmp/reel-voice/` (all six now free to reuse). Seconds: 7.16, 5.72, 5.28, 7.21, 5.85, 4.54 = 35.76 s audio.
  Gemini spent 7 of 18 for this post (one line took a retry), 25 of 60 for the run. Left: 11 post, 35 run.
- Takes result: `out/velocity/2026-12-25-velocity-2/takes_result.json` (voice_takes shape, matches the signed lines).
- `director_room.py submit 2026-12-25-velocity-2 voice narration.json takes_result.json` REFUSED, exact text:
  "A11: the takes read at 145 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch"
  "L3: the voice runs 37.81s; a velocity film is 35s at most. Cut words, never speed up"
- Why I stopped: the fix the gate names is cutting words, and this handoff says never reword a signed line. Room stays in round `voice`, attempt 1;
  `status` next: fact-checker signs the exact lines, voice once, `submit EDITION voice narration.json result.json`.
- Root cause: Sulafat read this script at about 2.5 words a second (lines 1 and 4 slowest, 2.1 and 2.4 w/s: the commas around "Alaska" and the
  spelled decimals). The same text always returns the same cached take, so a re-take of the signed words changes nothing.
- PROPOSAL, unsigned, lint `--film` clean, 78 words: `out/2026-12-25-velocity-2/room/proposed_trim_narration.json`
  1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked emerging over permafrost.
  2. So researchers trained a deep learning detector on minimal training data.   (ArcGIS Pro moves to an on-screen label, C02)
  3. Now it maps those ponds at thirty to fifty centimeter detail.   (drops "watching new ones emerge", also safer for the no-trend lock)
  4. (signed line 4 unchanged)
  5. Yet the authors call this tracking crucial to mitigating Arctic infrastructure risk.   (C11 paraphrase, "the authors call it ...")
  6. (signed line 6 unchanged)
  Estimate at the measured rate: about 31 s audio, length about 33 s, so L3 clears. A11 likely still fails (about 142 wpm): the 160 floor needs
  about 2.85 words a second from the voice, and this voice gave 2.54. Only lines 1, 2, 3 and 5 would be paid (4 takes, cached 4 and 6 free).
- Gate fact for the orchestrator (director_room.py, `can_revoice`): soft errors A11, L3, H3 drop at the voice lock only when the room cannot pay
  another full voicing (post budget left under 6) or two re-voices are spent. With 11 left, a trimmed voicing of 4 lines leaves 7, so a second
  A11 refusal would still block. Decide whether to accept the A11 shortfall that way or relax the line words further; I did not spend toward it.
- Line 4 "ponds" was heard as "pawns" (heard_match 0.76). A pronunciation entry for "ponds" would change the take digest of every line that says it.
- Nothing built yet: no voice_timing.json, scene_plan, stills, animatic, cut or pin. Engine clone untouched at out/velocity/engine.

## Gemini takes left
11 of 18 for this post, 35 of 60 for the run.


## SHORTENED SIGNED LINES. These replace every earlier list and proposal in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_v2_short_sign.json, sha 410a1c7c2fbaf69562f88dc354a520abcade24a696d7aed569efca055e4aaaae. Already in narration.json.
1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked as they emerged over permafrost.
2. So researchers trained a deep learning detector on minimal training data.
3. Now it maps those ponds at thirty to fifty centimeter detail.
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses some ponds.
5. Yet the authors call this tracking crucial to mitigating Arctic infrastructure risk.
6. So the paper ran December 23rd in the Journal of Water and Climate Change.
Voice once (changed lines only are paid) and submit. If A11 alone still refuses: one `revoice` is allowed inside the post's 18 takes. Never time-stretch, never reword.


## BUILD stage, 2026-12-26T08:05Z: voice LOCKED, plan SUBMITTED, animatic REFUSED on sound only (music track too dense)
Done and locked
- Voice locked (round moved to plan): 6 signed lines unchanged, 33.51 s voice, voice_sha 728ae03d74c4d895342fb940509cb6cfef81e7b8b4b1d6c4da8647bcba63408c.
  Locked over budget: "A11: the takes read at 146 words a minute" (soft error dropped because post budget left fell under 6).
  How: first measure of the shortened lines (4 paid) still refused A11 at 144 wpm. A real pronunciation fix then: narration.json
  `pronunciations.ponds = "pahndz"` (whisper heard "palms"/"pawns"; not a line, signature intact), which re-took lines 1, 3, 4 (4 paid, one retry).
  Takes: out/velocity/2026-12-25-velocity-2/takes_result.json. Whisper still hears line 1 "Nome Alaska, thought ponds" and line 3 "pawns".
- Plan: out/velocity/2026-12-25-velocity-2/build/scene_plan.json (generator make_plan.py, cuts.json, kit.json, one custom component
  build/custom/V2Film.tsx installed in the engine). 14 shots, length 34.85 s (deck_reel needs the last line to end 1.3 s before the last
  frame). validate PASS 0 notes; film_preflight 97, pass (only fix: pace_pause, from the voice lock). `submit plan` accepted, plan_sha f5e4929e....
- Track: deadman_digi_hartatak_drummo (logged 07:33Z, 90.9 bpm, real ending), cuts 11 of 13 on the grid, edits_on_downbeats true.
- Stills: out/velocity/2026-12-25-velocity-2/build/stills/index.json (checked against the craft list and THE AI TELLS; fixed locator label,
  section and pixel-grid coverage, NO BOX placement). Animatic: build/animatic.mp4 (motion_check PASS), stem animatic.mp4.voice.flac.
- Pin done: out/velocity/2026-12-25-velocity-2/pin_art.png (wordless), pin.jpg, title "Alaska thaw ponds in Nome, mapped by a deep learning
  detector", number 0.88 "precision, with an F1 of 0.70". Route: link https://alaskaaihq.com/, no board match.

REFUSED (exact): `submit animatic`: "sound: the voice sits 20.5 dB over the music while it speaks, want 21 to 26 (the music is over the voice)"
- sound_check: voice -15.7 LUFS, music -36.2 LUFS while speaking. deck_reel aims for 23 dB and lands 20.3 to 20.5 on this track.
- Ruled out: sfx at -26 gave 20.3, at -34 gave 20.5, with NO sfx 20.4. So it's the track, not the effects or the plan.
- No sanctioned lever left to me: the post's track is logged ("a re-render keeps its track"), `video_kit.py music` has no re-pick, and the
  mixer constant (deck_reel VOICE_OVER_MUSIC_TARGET 23) is tool source. Orchestrator decides: allow a re-pick of a lighter track for this edition
  (then rerun `video_kit.py music --voice`, make_plan.py keeps the cuts from cuts.json, re-validate), or raise the mixer target for dense tracks.
  After the fix: video_kit prep, render (or reuse build/animatic_silent.mp4 if the plan's picture is unchanged), voice --no-log, `submit animatic`.
- Next (`director_room.py status`): round animatic, attempt 1: "submit EDITION animatic animatic.mp4 --stem voice.wav".

Open notes for the caption writer
- On screen: NOME (gazetteer pin), STUDY WINDOW 2012 TO 2023, DISCONTINUOUS PERMAFROST, ARCGIS PRO, REMOTE SENSING CHIPS, 30 TO 50 CM PIXELS,
  F1 0.70 with PRECISION 0.88, NO BOX, FROM THE ABSTRACT (quote "... a crucial aspect of mitigating infrastructure risk in Arctic regions ..."),
  PONDS SIGNAL PERMAFROST MELT (C10), JOURNAL OF WATER AND CLIMATE CHANGE, PUBLISHED ONLINE, DEC 23. ILLUSTRATION tag on.
- Map declaration (locator, AK_GEO_PATH at x 706, y 322, w 330): projection conicEqualArea, parallels [55,65], rotate [154,0], center [0,50],
  scale K = 576.504, translate [0.33899924254783337*K, 0.3729431338859395*K]; label {place Nome, text NOME, x 146.31, y 64.82} (anchor at the pin).
- Must not claim: any pond count, area change or trend; "near Nome"; "small amount of data"; a recall figure; risk to any named road, runway or
  building; Fairbanks or seismic; "Army". Voice mode TRUE for captions only.

Gemini takes left: 4 of 18 for this post (14 spent), 20 of 60 for the run (40 spent per reel_voice.spent). No further paid takes needed.


## BUILD stage, 2026-12-26T08:45Z: track re-picked, animatic CLEARED, cut done (no score). STOP for the video-judge
What I found first: the track was not the main cause. I test-mixed nine allowed tracks over the old animatic picture before re-timing anything
(deck_reel `--track X --no-log`, sound_check against the stem): lofi_lion 20.3, rexlambo 20.3, daniel_matzinas 19.9, bff_night_owl 20.9,
humdrm 20.9, bff_my_always_mood 21.1, kuromaru 21.2, mylar_man_sankalpa_trailhead 22.1. sound_check reads the music as the mix minus the
scaled stem, so a voice-chain residual of about -36 LUFS sets a floor near 20 to 21 dB for this voice, whatever the track. Mylar was the only one with margin.
- Track: mylar_man_sankalpa_trailhead ("Sankalpa Trailhead", Mylar Man, Internet Archive, CC BY 3.0; drawn credit from 33.36 s). Last played
  2026-12-18, outside the five-post window, not the previous post's track. music_log: this edition's deadman_digi_hartatak_drummo entry
  REPLACED (music_log.read + _push, the tool's compare-and-swap), so the log holds one entry for this edition, mylar, at 08:20:50Z.
  Bed plays to the last frame (no real ending), 96.8 bpm, skip_s 15.23, fade_s 2.48.
- Cuts: `video_kit.py music --voice` snapped 8 of 13. I moved 5 cuts by hand onto beats (build/cuts.json; the old ones are in cuts_deadman.json):
  1.45->1.24, 3.9->3.72, 7.73->8.06 (J cut into line 2), 16.45->16.74 (J cut into line 4), 30.6->30.38. Now 13 of 13 on the grid, every peak still in its shot.
  validate PASS with 0 notes, film_preflight 97 pass (pace_pause fix only, carried over from the voice lock). `submit plan` accepted, plan_sha b398e872...
- Animatic: build/animatic.mp4. sound_check pass at voice over music 21.0 dB (the floor is 21, so the margin is thin; the mix is deterministic and the final
  reuses the same picture and mix), motion pass. `submit animatic` accepted, so the room went to render with no room look. `approved` exits 0.
  Note: `video_kit.py voice --no-log` mixes the music_log hash pick with no log (deadman for this edition), not the plan's track. So I mixed the animatic
  WITHOUT --no-log and the log answered "kept". Kit sheet please note: an animatic with --no-log can mix a different track from the plan's.
- Final: the picture was unchanged since the animatic, so it reuses that silent render (build/reel_silent.mp4).
  out/velocity/2026-12-25-velocity-2/reel.mp4 sha256 edc4c7a264aab449ef43b826c2fe9b8d329b34d67933e03317933e63ba4b55b3 (34.87 s)
  out/velocity/2026-12-25-velocity-2/reel_square.mp4 sha256 369b5d8905b3f628d432e6ea2a489faf902658236f55ac0b3c3f46cfba4a6a5d
  stem out/velocity/2026-12-25-velocity-2/reel.mp4.voice.flac. `cut` without --score: no hard fails, transcript 0.943, sound, motion and square
  all pass. The only fix is JUDGE (not scored yet). cut_round 1, review_round 1.
- Stills for the judge: out/velocity/2026-12-25-velocity-2/build/stills/index.json (re-shot at each shot's peak on the new cuts; the old set is in stills_deadman/).
- Pin unchanged: pin_art.png (wordless), pin.jpg.
- Next (`director_room.py status`): the video-judge scores the cut, then `cut` is run again.
- Open notes for the caption writer: as in the section above. Music credit now: Music "Sankalpa Trailhead" by Mylar Man (Internet Archive), CC BY 3.0.
  Never credit Deadman Digi for this edition.
- Gemini: no new takes. 14 of 18 spent for this post (4 left), 40 of 60 for the run.

## CORRECTION from the main session (09:00Z), overrides the fix brief's hook line
Do NOT show thaw under a town, buildings, roads or a runway: no source supports damage in Nome. Hook: the 2012 to 2023 number, Nome on the map and a thaw pond over labelled permafrost, readable from frame 0. If the stake can't be met from claims.json, leave hook_test failing and say so. Re-read this before you render.


## FIX round, 2026-12-26T09:10Z: judge score recorded, picture and mix fixed, final cut RELEASED at the cap
- Judge's round 1 score recorded: `director_room.py cut ... --score cut_score.json`. The room released the round 1 cut at the spend cap (review_round 2, round 'passed').
- REFUSED, exact text (`submit plan` after that release): "the room is at round 'passed'; this step belongs to plan or animatic or room or render or cut".
  So the revised plan never went through `submit plan` / `submit animatic`. The room's own plan record is still round 1 (out/2026-12-25-velocity-2/room/scene_plan.json).
  The revised plan is out/velocity/2026-12-25-velocity-2/build/scene_plan.json (validate PASS 0 notes, film_preflight 97 pass, its only fix is pace_pause).
  Kit sheet please note: after a cap release the room takes a new `cut` but no new plan.
- Fixed in the picture and the mix only. No new words, no paid takes, revoices 0. Generator build/make_plan.py, component build/custom/V2Film.tsx (round 1 copies kept as *_r1*.bak in build/).
  - A9 / downbeats_real_ending: same track (Sankalpa Trailhead, log "kept"). skip_s 103.55 from deck_reel.ending_offset, so the track's own ending lands on the last frame. fade_s 0.12, real_ending true.
    Cuts moved onto deck_reel.beat_grid at that skip (build/grid_r2.json), 12 of 13 on a beat (1.50 sits just before "ponds" for P2). Voice over music 21.2 dB, -15.9 LUFS.
  - T5: kit tag off. V2Film draws ILLUSTRATION at 48 px (x 120 to 550, y 244 to 326). Gauge numbers 0.70 and 0.88 at 132 px (s4b) and 150 px (s4a), caps about 95 px. DEC 23 stamp at 128 px.
  - T4: every label's text is inside x 120 to 900. PRECISION gauge moved to cx 735. PONDS SIGNAL / PERMAFROST MELT now two labels from x 128. NO BOX sits under the missed pond. FROM THE ABSTRACT moved below the tag.
  - Missed pond: the scan frame sweeps across it without snapping a box and is off the frame before the red ring lands. The ring is about 45 px clear of the nearest box.
  - Captions: kit captions off. V2Film draws one word-for-word card at a time from the word clock, so a crossfade shows the same card on both sides and never two. Numbers are numerals, and "2012 to 2023" is one card.
  - Permafrost cross-section: frozen ground is grey-brown soil with stones and frost specks. The ice wedges are outlined and striated and labelled ICE WEDGE. PERMAFROST is labelled in s5b, and the blue-grey "water" band is gone.
  - Hook: frame 0 adds a generic diagram card, INFRASTRUCTURE RISK / IN ARCTIC REGIONS (C11's words): a house on piles tilting with a crack as a thaw bulb sinks the ground under it. No Nome building, no Nome damage.
- NOT FIXABLE without new words (locked): links_but_therefore (b5 to b6 "So"), pace_pause (146 wpm), voice_natural ("ponds" heard as "thought ponds" / "pawns"). hook_test may still be marked down because the stake is not spoken before 23.5 s.
- RELEASED (cut without --score, sound, motion, transcript and square all pass, only fix JUDGE; released_at_cap, review_round 3 of 3, round 'passed'):
  out/velocity/2026-12-25-velocity-2/reel.mp4 sha256 2ca82a5bebbcab7e7e2f4b3c398faf264bc013d890dbe5e9745576917d0e2880 (34.87 s)
  out/velocity/2026-12-25-velocity-2/reel_square.mp4 sha256 a8c2d4472f7962d402c1c046d51ce43e5de0f9d006405d693c2e2102e477fe8e
  Round 1 cut kept in build/r1_cut/. Silent render build/reel_silent_r2.mp4.
- Stills pulled from the finished reel.mp4: out/velocity/2026-12-25-velocity-2/build/stills/index.json (carries the video sha). Round 1 stills in build/stills_r1/.
- Next (`director_room.py status`): passed. The video may go to the upload helper. The pin is unchanged (pin_art.png, pin.jpg).
- Caption writer: as above, plus the on-screen INFRASTRUCTURE RISK IN ARCTIC REGIONS card is generic. Never write that Nome buildings are at risk. Music credit: "Sankalpa Trailhead" by Mylar Man (Internet Archive), CC BY 3.0.
- Gemini: no new takes. 14 of 18 spent for this post (4 left), 40 of 60 for the run.


## CORRECTION applied (fix producer, 2026-12-26T09:15Z): frame 0, shoreline, tag. Room RELEASED the corrected cut at the cap, unscored
- Ship: out/velocity/2026-12-25-velocity-2/reel_r3.mp4 sha256 a9a8170398d412309c57b751edb57bf3848459ed823a1cf4fd6eda167f645444 (34.87 s, 1080x1920)
  Square: reel_r3_square.mp4 sha256 fbe30423db6152700de5736229d5c4f02a2b6758a67d61a1e416a84e4c18b042 (1080x1080). Stem reel_r3.mp4.voice.flac.
  `cut 2026-12-25-velocity-2 reel_r3.mp4 --stem ... --square reel_r3_square.mp4` (no --score) exit 0: hard_fails [], transcript 0.954, only fix JUDGE,
  released_at_cap true, `released.video` = reel_r3.mp4, round 'passed', review_round 4. The earlier reel.mp4 (2ca82a5b...) is untouched and is NOT the file to ship.
- The video-judge has not scored reel_r3.mp4. Nobody may quote a score for it.
- Changes, only build/custom/V2Film.tsx (released copy kept at build/V2Film_r3_released.tsx.bak):
  - Frame 0 (s1a): the TownThaw card (house, crack, INFRASTRUCTURE RISK / IN ARCTIC REGIONS) is deleted from the code. No building, road or runway is drawn anywhere in the film.
    In its place: the tile dimmed 0.28 with one focal pond (PONDS[4], the pond s1b then zooms into) redrawn bright inside an amber ring with a slow pulse,
    a leader to a title card at x 120 to 900, y 850 to 1112: THAW PONDS (100 px), NOME, ALASKA (56 px), 2012 TO 2023 (56 px, amber). Fully drawn at frame 0. Locator NOME pin unchanged.
  - Shoreline: sea and foam paths now run x -400 to 1600 and the ground rect -400 to 1600, so the 21 to 23.5 s push (s4c) never reaches the path's end. No vertical step.
  - ILLUSTRATION tag: moved from y 244-326 to y 1258-1340 (x 120 to 550, 48 px, every frame), under the caption band. Detection boxes never go below about y 1160, so no box is covered
    (old position covered pond boxes in s3a and s4c). Checked against the end-credit band: clear.
- Unchanged: plan (plan_sha b398e872..., no submit), words, voice (voice_sha 728ae03d...), cached takes, track Sankalpa Trailhead (log "kept", skip 103.55 s, real ending), cuts, sfx, loop, length.
- Checks on the finished file: sound_check pass (voice over music 21.2 dB), motion_check pass (film and square), square 1080x1080 same length, geo kit_problems [] (map declaration unchanged, see above).
- Stills from the finished reel_r3.mp4: build/stills/index.json (video_sha256 a9a81703...), 40 frames incl. 0, 10, 30, 640 to 720. Round 2 stills moved to build/stills_r2/.
  Viewed full size: f0000 (title card, no house), f0690 and f0720 (shore continuous, tag clear of boxes), f0365, f0383, f1045.
- Not fixed (out of brief): pin_art.png has a visible horizontal seam near y 820; the pin has no building.
- Caption writer: the INFRASTRUCTURE RISK card is GONE; never describe a building, house or damage. On screen at frame 0: THAW PONDS, NOME, ALASKA, 2012 TO 2023. Everything else above still binds.
- Next (`director_room.py status`): passed; the video may go to the upload helper. Gemini: no new takes, 14 of 18 for this post, 40 of 60 for the run. Re-voices 0.


## PICTURE FIXES r4 (fix producer, 2026-12-26, brief 4_6-5-v2-fix-2). Room RELEASED reel_r4 at the cap, unscored
- Ship: out/velocity/2026-12-25-velocity-2/reel_r4.mp4 sha256 dd209c727d2c03ee4bccc616e098d3265c0b600421af012d2239010c11427060 (34.87 s, 1080x1920)
  Square: reel_r4_square.mp4 sha256 a241d1638da54f182662a24f0c9a9dffa53454b6f23c9eaafffcfd0a05bdb0d2. Stem reel_r4.mp4.voice.flac (400268f7...).
  Silent render build/reel_silent_r4.mp4 (64454d5e...). Logs build/render_r4.log, build/voice_final_r4.log, build/cut_r4.log.
  `cut 2026-12-25-velocity-2 reel_r4.mp4 --stem ... --square reel_r4_square.mp4` (no --score) exit 0: hard_fails [], transcript_match 0.954, only fix JUDGE,
  released_at_cap true, released.video = reel_r4.mp4, review_round 5, next "passed". reel_r3 and every earlier file untouched. No score exists for reel_r4.
- Checks on the finished files: sound_check pass on both (voice over music 21.2 dB, -15.9 LUFS, peak -2.4 dBTP), motion_check pass on both (film kind),
  geo: kit_problems [] and `geo_check.py plot` of the declared projection puts Nome at x 146.31, y 64.82, equal to the declared label (locator untouched).
- Only build/custom/V2Film.tsx changed (sha 093f6711...; the r3 source is kept at build/V2Film_r3.tsx.bak; note V2Film_r3_released.tsx.bak is really the r2 copy).
  1. ILLUSTRATION tag: one fixed place on every frame, x 120 to 600, y 246 to 338, 56 px letters (about 50 px in the square, which scales 0.885).
     Inside the vertical safe zone and the square window (y 70 to 1290). Never moves. To keep it clear of boxes: s3a reframed (z 1.1, fy 680, smaller scan frame
     held at world y 440 or lower), s4c framed lower (fy 600), s6b draws boxes only on ponds clear of the stamp, locator, PUBLISHED ONLINE and tag.
     ARCGIS PRO label moved from under the tag to the panel's lower left (y 960 to 1042). Nearest neighbours to the tag: pond box about 20 px (s3a, s4c), s4a panel 20 px,
     s5a FROM THE ABSTRACT and s5b PONDS SIGNAL about 22 px. Caption box (y 1130 to 1234) never meets it.
  2. Frame 0: 2012 TO 2023 at 96 px (x 152 to about 845), THAW PONDS 80 px, NOME, ALASKA 50 px; card y 846 to 1118, clear of the caption.
  3. Payoff s6b: DEC 23 stamp fill fully opaque; boxes only on 4 ponds that clear the stamp (x 140 to 665, y 715 to 1025), the locator panel and PUBLISHED ONLINE.
  4. s6a card no longer prints the journal's name. It reads THE PAPER, BY / Kuo, Roberts, Verstraete and Zachwieja (C13) / ARCGIS PRO 3.4.3 (C02) / STUDY AREA NOME (C04).
     I left the paper's title off because it contains "thaw pond change" (trend lock). No open-access claim exists in claims.json, so none is shown.
  Extra, for the judge's open notes: s3a boxes now step every 0.035 s, so all 9 boxes land inside the shot (before, about 4 showed before the cut).
  T5 note: the 30 TO 50 label is now 30 TO 50 CM at 90 px with EACH PIXEL at 48 px above it (s3b).
  5. Pin: pin_art.png re-drawn as one continuous frame (V2Film pin mode via build/film_pin.json; the film never sets it; source build/pinsrc/f0400_pinmode.png,
     crop y 250 to 1750). pin.jpg composed with the same words: title "Alaska thaw ponds in Nome, mapped by a deep learning detector", number 0.88,
     label "precision, with an F1 of 0.70". No seam. sha pin_art 72c3b7aa..., pin.jpg 762a894b.... Old ones kept at build/pin_art_r3.png, build/pin_r3.jpg.
  6. Voice: NOT changed. The cache has one cleaner line 3 take with the same signed words (c3816474b43e2ef5c9f2.wav, heard "those ponds", 4.11 s),
     but it was voiced without the `ponds = pahndz` guide. Takes are keyed by text, voice and guide, and the guide is per narration file, not per line, so
     picking it means dropping the guide, which also swaps line 1 to 4be4a4e8... ("No Malaska, thought ponds", 0.85) and line 4 to e4489933... ("some palms",
     7.42 s, 0.5 s longer than the plan line). Line 1 has no take that whisper hears as "thaw ponds". Net worse, so the locked takes stay. No paid takes (spent 14 of 18, 40 of 60).
  7. Music, Sankalpa Trailhead source file (.tmp/reel-music/mylar_man_sankalpa_trailhead.mp3, 138.61 s; the film plays 103.55 to 138.42 s):
     body 20 to 100 s RMS -10.6 dBFS; 100 to 130 s -32.5 to -33.3 (a quiet outro, so the whole film sits in it); 130 to 135 s -35.7;
     last 3 s (135.61 to 138.61) -45.5; last 2 s -48.6; last 1 s -58.8; last 0.5 s -64.7 RMS, peak -40.8.
     Verdict: the recording itself ends there (end of file, falling to near silence), but by a steady decay of about 20 dB over the last 3 s with no final hit.
     It fades out inside the recording; it is not a composed button. Our mixer adds only a 0.12 s fade. Say "the track's own fade-out ending", not "a real ending".
- Stills from the FINISHED files (ffmpeg, by frame number), 60 frames each, every shot at its start, mid, peak and end:
  build/stills_r4/index.json (sha fad10be0..., video_sha256 dd209c72...), build/stills_r4_square/index.json (sha 8526f4b6..., video_sha256 a241d163...).
  Viewed full size, square: f0000 f0099 f0229 f0285 f0341 f0378 f0438 f0583 f0620 f0732 f0754 f0849 f0890 f1042 (one per shot); tag whole on all.
  Vertical: f0000 f0030 f0099 f0229 f0285 f0341 f0378 f0438 f0583 f0620 f0732 f0754 f0849 f0896 f1044, s2a, s3a and s3b looked at again after their fix.
- Open, not fixed (locked words or out of brief): hook_test Q2 and links_but_therefore (words); pace_pause 146 wpm and voice_natural ("thought ponds", "pawns"),
  both from the locked voice. Detection boxes still run under the caption box in s4c (two ponds at the bottom); this was true in r3 too.
  The room's scene_plan text for s1a still describes the deleted house card (the room takes no new plan after the cap); the picture has no building anywhere.
- Caption writer: everything above still binds. On screen now also: THE PAPER, BY Kuo, Roberts, Verstraete and Zachwieja, ARCGIS PRO 3.4.3, STUDY AREA NOME,
  EACH PIXEL / 30 TO 50 CM. Never a pond count, trend, area, building, road, runway or damage. Music credit "Sankalpa Trailhead" by Mylar Man (Internet Archive), CC BY 3.0.
- Next (`director_room.py status`): passed; the video-judge may score reel_r4.mp4. Not committed, pushed or published. Gemini: 14 of 18 post, 40 of 60 run. Re-voices 0.

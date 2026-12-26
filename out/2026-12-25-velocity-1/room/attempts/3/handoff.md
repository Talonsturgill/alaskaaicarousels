# Handoff: 2026-12-25-velocity-1 (DMV at-home test, Amendment One UPDATE), SCRIPT stage done

## Done and locked
- Brief signed (round brief): `out/2026-12-25-velocity-1/room/brief.json` (input `brief_in.json`), claims C01 C03 C04 C06 C07 C10 C14 C15, fact_check by fact-checker, target_runtime_s 32.
- Beats broken (6 beats, BUT/THEREFORE): `out/2026-12-25-velocity-1/room/beats.json` (input `beats_in.json`).
- Narration: `out/velocity/2026-12-25-velocity-1/narration.json`, 6 lines, 94 words, lint `--film` clean, pause_before_s 0.7 on the last line, hook_who "Alaskans testing at home", hook_stake "fail", pronunciations {"DMV": "D M V"}. fact_check left blank for the fact-checker.
- Copy: `out/velocity/2026-12-25-velocity-1/copy.json` (document_title "The Second Flag", deck_summary_line).

Lines as written:
1. Two violations and Alaskans testing at home fail the DMV test, the state wrote December 23rd. (C04, C01)
2. Yet the state wrote that the watching is more AI recorded versus a human person. (C06)
3. So a photo is taken every twenty five to thirty seconds while you answer the questions. (C03)
4. Still, in this update the state says a person can review why you were disqualified. (C07)
5. Now the state counts nine thousand six hundred forty five online tests in twenty twenty six. (C10)
6. So the next step is January 4th, 2027, when bids to run these tests are due. (C14)

## Next step (director_room.py status)
Round `voice`. The orchestrator's fact-checker signs narration.json (`fact_check: {by, lines_sha256}`). Then a NEW build producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`), `submit voice`, then steps 3 onward with the engine at `/home/user/velocity-worktree/out/velocity/engine`.

## Open notes
- Build: visual idea from pick.md, one test session as a strip of frames (photo every 25 to 30 s), a warning flag on the first, a red second flag on the second (automatic failure), then the dotted human review loop on line 4 ("can", a possible review, never drawn as reviewing every flag). Payoff hold on a January 4th, 2027 bid deadline card. On-screen 9,645 must read "in 2026", never "all of 2026".
- Never draw or write face matching, facial recognition or a face scan box; the state's words are "AI assisted monitoring photos" (C02) and "static images" (C07 notes). Mouse leaving the screen (C05) is a monitored parameter only, not a violation.
- The 25 to 30 second photo is the state's description of the current process (Q40).
- Caption writer: say it is an update of December 18th's "The Blank Row" (8,939 tests in 2025 then). "can review", never will/must. No accuracy figure quoted to the state (at most "the amendment sets no accuracy figure for the monitoring"). "Confidence level report" is the bidder's wording (state said yes). Killed: legacy data contents, one-hour results, KBA, infraction counts. Old deadline December 29th. story_guard override is OWED before publish (command in pick.md).
- Line 1 says the state "wrote" (written answers in Amendment One); never attribute to a named official.

## Gemini takes left
0 of 18 spent for this post, 0 of 60 for the run (reel_voice.spent -> (0, 0)).

## Fact-check applied (phase runner, 2026-12-26T07:20Z): SIGNED, build stage next
- Signed as written by the fact-checker (no replacements, no copy fixes). claims_per_line added from the sign-off.
- narration.json fact_check {by: fact-checker, lines_sha256: bd04ba3a040b2e5397903e4fe2e8c5af159f5ae21be1490e88c5c1306b39056d} (scene_plan.sha_of(lines)), open_flags []. Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_script_signoff.json
- Signed lines (these supersede 'Lines as written' above):
1. Two violations and Alaskans testing at home fail the DMV test, the state wrote December 23rd. (C04 C01)
2. Yet the state wrote that the watching is more AI recorded versus a human person. (C06)
3. So a photo is taken every twenty five to thirty seconds while you answer the questions. (C03)
4. Still, in this update the state says a person can review why you were disqualified. (C07)
5. Now the state counts nine thousand six hundred forty five online tests in twenty twenty six. (C10)
6. So the next step is January 4th, 2027, when bids to run these tests are due. (C14 C16)
- Next: a NEW build producer, step 3 (voice once, submit voice). Room deadline 2026-12-26T10:10:30Z. Gemini 0 of 18 spent.

## BUILD stage done (build producer, 2026-12-26T08:00Z): cut is with the video-judge

### Done and locked
- Voice: the six signed lines, Sulafat, cached takes from one `deck_reel.py --measure` pass. Locked at attempt 3 (two re-voices spent, **0 left**, no new Gemini take paid for either one): `out/2026-12-25-velocity-1/room/voice_timing.json`, voice_sha 833a6194..., 33.04 s of voice, word times from faster-whisper (`build/words2.json`).
- Plan: `out/velocity/2026-12-25-velocity-1/build/scene_plan.json` (built by `build/make_plan.py`, plan_sha f94cefe5...), 13 shots, 34.45 s, validate clean, preflight 100 (with the animatic too), all 12 cuts on Funk City beats. Kit: `build/kit.json`. One custom component draws every shot: `build/custom/V1Film.tsx`, installed into the engine.
- Animatic: `build/animatic.mp4` measured, room moved to render; `approved` exit 0.
- Cut: `out/velocity/2026-12-25-velocity-1/reel.mp4`, sha256 789d3cb8f494f4e44c971c5e7d4773d567dda8ce38bb480ad97a2be442fa3be9, 34.47 s. Square: `reel_square.mp4` (sha 53737f4d...). Stem: `reel.mp4.voice.flac`. `director_room.py cut` without --score ran clean: sound, motion and square checks pass, transcript 0.98, no hard fails. The only fix left is JUDGE.
- Track: "Funk City" (reatch_funk_city), logged in the music log, credit drawn on the last seconds (exact text in reel.mp4.reel.json `credit`). The bed plays to the last frame because the track is too short for its real ending.
- Stills for the judge: `out/velocity/2026-12-25-velocity-1/stills/index.json` (18 frames, frame 0 to 1033). Motion sheet: `reel.mp4.sheet.jpg`.
- Pin: `out/velocity/2026-12-25-velocity-1/pin_art.png` (wordless, flags on the photo strip) and `pin.jpg`, titled "Alaska DMV home tests fail on a second flag, watched more by AI", number 9,645, label "online DMV tests in 2026". Route: https://alaskaaihq.com/ (pinterest_route: no page matches better, no board).
- Map declaration: none, the film has no map. The kitchen window shows generic snowy peaks and spruce under the ILLUSTRATION tag, with no place label.

### Next step (director_room.py status)
Round `cut`, review_round 1: "fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores reel.mp4 and reviews THE AI TELLS next.

### Open notes
- Spoken as heard: "Two violations and Alaskans testing at home fail(ed) the DMV test, the state wrote December 23rd." Whisper hears "failed" and "why you are disqualified" on lines 1 and 4. Transcript match is still 0.98, and the room passed it.
- On screen: AT HOME DMV TEST, FAIL, AMENDMENT ONE, the quoted C04 sentence "the second violation is an automatic failure.", DEC 23, WEBCAM, STILLS, NOT VIDEO (C07 notes, "Static images"), WARNING, AUTOMATIC FAILURE, NEW IN AMENDMENT ONE, NOT TO SCALE, 9,645 KNOWLEDGE TESTS, IN 2026, DEC 29 OLD BID DEADLINE (C15), BIDS DUE JAN 4 2027, 2 PM ALASKA TIME (C14). No face box, no face matching. The review loop is dotted, so it reads as possible, never as a review of every flag.
- The picture has no rolling counter: 9,645 lands whole.
- Caption writer: everything in the SCRIPT notes above still binds ("can review", "in 2026", no named official, the story_guard override is owed, it updates "The Blank Row"). Don't say "now" about the warning-then-fail rule. It is the state's description of the current process (Q40). What is new in Amendment One is the review answer and the January 4th, 2027 deadline.
- Captions are the film's own short phrases from each shot's caption_chunk, drawn by V1Film, with kit captions off because the kit split "nine thousand six" across cards.
- Gate notes for the kit sheet. (1) `voice_takes.py` re-voices a job folder instead of reusing the cache: it paid 6 run takes under the "untagged" tag and wrote takes whose lengths differ from the cached ones. The sheet should say: build the takes result.json from `.tmp/reel-voice/<digest>.json` seconds. (2) `video_kit.py prep` spreads words by syllables and runs up to 0.7 s late against whisper, so `build/patch_timing.py` puts the room's locked word times into film.json after every prep. (3) `deck_reel --film` needs the film to run 1.0 s past the last take's end plus 0.3 s ("its scene gives" refusal), so plan.length_s is 34.45, 1.41 s after the last word. (4) `video_kit.py voice` takes `--film film.json --silent video.mp4`. The sheet's table reads as though --film is the video. (5) Render concurrency is capped at 4 cores.

### Gemini takes left
6 of 18 spent for this post (12 left). The run stands at 40 of 60 across all editions, and that includes the 6 "untagged" takes the voice_takes call paid. Re-voices left: 0, so any fix to the spoken words has to be made in the picture.

# handoff: 2026-12-30-velocity-1, BUILD stage stopped at the voice lock (worktree /home/user/velocity-worktree)

## Status
- Room round: voice (unchanged). `director_room.py status` next: voice the lines and `submit EDITION voice narration.json result.json`.
- Brief, beats and the signed narration.json are unchanged (lines_sha256 5f6e20ab...b8 still matches; pronunciations back to {}).
- Takes result for the signed lines: out/velocity/2026-12-30-velocity-1/voice/result.json (cached takes, .tmp/reel-voice/*.wav).

## The gate refused the signed script (the gate is right; the fix needs words, so a new sign-off)
`director_room.py submit 2026-12-30-velocity-1 voice out/velocity/2026-12-30-velocity-1/narration.json out/velocity/2026-12-30-velocity-1/voice/result.json`:
```
REFUSED
  A11: the takes read at 155 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
  L3: the voice runs 36.23s; a velocity film is 35s at most. Cut words, never speed up
  H3: hook_who "Alaska's" is not in the words said by 3 seconds (missing ["alaska's"]); move it into the hook
```
Sheet correction: the sheet's lint says H3 passes on "the first 9 tokens" without timing, but at the voice lock the 385,000 alone takes 2.24 s of speech (whisper), so "Alaska's" (token 8) starts at 3.47 s. `--lint --film` clean does not mean H3 passes at submit voice.

## Measured takes (seconds, Sulafat)
L1 7.49 (one re-roll with a pronunciation guide read 8.07, worse), L2 5.56, L3 5.63, L4 5.88, L5 5.09, L6 4.53. Speech 34.18 s; lead 0.15 + gaps 4 x 0.30 + pause 0.70 = 36.23 s.
Lines 2 to 6 read at about 171 wpm; line 1 (the spoken number plus the comma list) reads at about 140 and drags the film under 160.

## What passes (for the orchestrator and fact-checker)
- Only line 1 must change (lines 2 to 6 stay cached and free). Constraints: number run in the first 6 words; "Alaska" and "soil" said by about 2.9 s into the take; line 1 take at most about 6.2 s; with pause_before_s 0.6 on the last line (preflight floor 0.53, agent file 0.6 to 0.8) the film is 0.15 + L1 + 26.69 + 1.8 s.
- Candidate (14 words, Alaska and soil before the number): "Alaska and Canada soil, over three hundred eighty-five thousand readings, now share one dataset." (fact-checker: "Canada" for "northwestern Canada").
- Caveat: even at 6.0 s for line 1, wpm is about 158; A11 needs line 1 read at about 160 wpm or faster. If the re-voiced line 1 still reads slow, the room drops A11, L3 and H3 only when it can no longer re-voice (budget left under 6 or 2 re-voices spent), so plan on at most two paid tries of the new line 1, then lock.
- Then: re-lint (`reel_voice.py --lint ... --film`), fact-checker re-signs lines_sha256, a build producer re-voices with `deck_reel.py --film x --measure --copy out/velocity/2026-12-30-velocity-1/copy.json --out x`, rebuilds voice/result.json from the cached takes (match `line` in .tmp/reel-voice/*.json), and submits voice. Everything after (plan, music, preflight, stills, animatic, render, voice, pin) is not started.

## Gemini takes
- spent('2026-12-30-velocity-1') = (7, 14): 11 left for this post (one spent tonight on the line 1 re-roll), 46 left for the run.

## Locks (unchanged)
Never SMALTv2, AI or machine learning about this paper, Alaska author names, affiliation count; 61 authors not shown; S02-C04 and S02-C05 attributed; stake is land. No cut, no render, no pin exist yet: a caption writer must not claim a film for this edition.

## 2026-12-31 ~08:57Z, build producer (4.6-5g): ROUND 2 REBUILT TO THE STOP (no `cut` run; room round: render, approved; round_cap 2)
Done and locked
- Round 1 cut kept in out/velocity/2026-12-30-velocity-1/final_r1/ (reel, square, pin, pin_art, side files, plan, film, kit, custom).
- beats.json (6 beats: BUT, BUT, THEREFORE, AND THEN, THEREFORE) submitted. Voice: all 6 re-signed lines voiced once (6 paid takes; line 3 was not word for word, so not cached). Locked with whisper words (voice/words.json; line 1 "18" written as "Eighteen", line 5 null because of the spoken number): 30.21 s, voice_sha 47f7cc26...
- Plan: make_plan_r2.py writes scene_plan.json and kit.json; validate PASS, preflight 95 (only links_but_therefore lost: line 5 opens "And now", a signed word, so b4 to b5 is AND THEN). Length 32.2 s (under 35). Cuts snapped 10 of 10 on the beat.
- custom/V1Field.tsx rewritten (round 1 copy in final_r1/custom and custom_r1keep/). Story: s1-a technician at her one spot (frame 0) > s1-b crane up, 18 flags land > s2-a pull back, everything outside the 18 rings goes dark, UNMEASURED GROUND (the obstacle) > s3-a radar swath lights the flags it crosses > s3-b symmetric radar plane seen from below crosses, she looks up AT it on "overhead" > s4-a THE AUTHORS SAY, radar estimate bar tuned to the ground reading > s4-b symmetric satellite, pixel grid fills > s5-a soil column fills, OVER 385,000 lands on "thousand" > s5-b dataset sheet, PUBLISHED DECEMBER 30TH stamp lands exactly on "dataset" (stamp sfx at the same frame, 24.054 s) > s6-a satellite map tile drops onto her probe on "maps" > s6-b back to frame 0's framing, MAP PIXEL and HER READING level, check on "checked", 5.3 s payoff hold, settles to frame 0.
- Judge's list fixed: no globe and no land shape anywhere (no map drawn); plane and satellite built from one half and its mirror; every label a 48 to 96 px cream on near-black plate; kit tag off and the film draws its own 48 px ILLUSTRATION pill; sfx 5 (tick, whoosh, hit, stamp, chime) each on its action frame; nothing crosses a plate (swath faded out under the top plate, plane kept below the NASA plate and above her head, probe and feet kept above the caption rect); count shown only from "thousand" and held into s5-b; entrances E1 with whys.
- Animatic measured (preflight, sound, motion) and `approved` exits 0.
- Final: reel.mp4 sha256 0baf5289b50a5060f8d1a7b53c23ccedc62244429ab7fda53b1a5ce8bd403be2 (32.2 s)
  reel_square.mp4 sha256 35c4c818422fbf32952d2add7af36c1abe944cbd8a5eec522188abf07c926454 (window 168:1080)
  reel_voiceonly.mp4 (Pinterest, voice only) sha256 b841487ec7ec96e84ee4f97f0e4d2f26043cd6fd5f4553f6c4d6b2805ca3df96
  voice stem reel.mp4.voice.flac sha256 49b422ec5c828bb9ee97f9418c0a9c1dd5a105afe08d3e6054dbf4f12f61dd83
  pin.jpg sha256 40612118d55cd58899c36c9b252e0594086bf62802251c319ef6c3c5f2460c1a (pin_art.png wordless s3-b frame 385, plane over the technician; title "Alaska and northwest Canada soil readings, now one open dataset", 385,000+ SOIL READINGS)
- My checks: sound_check and motion_check PASS on tall and square (voice over music 21.9 dB, -15.9 LUFS, live motion 0.068), voice-only cut PASS. T1: first card "Eighteen field teams" at 0.2 s; the deck_reel credit overlay starts at 30.13 s (credit_from = spoken end - 0.1, fixed by the tool) and covers the "on it." card for its last ~2 frames. T4: all text inside x 120 to 900, y 250 to 1248.
- Stills index: out/velocity/2026-12-30-velocity-1/stills_r2final/index.json (21 frames, every shot, moves, last frame).
- Track: from_the_dust_soryntheria_vip ("Soryntheria VIP", From The Dust, CC BY 4.0), the post's logged play (music re-run with --no-log for the new length).

Next (orchestrator, with the judge's score):
python3 scripts/director_room.py cut 2026-12-30-velocity-1 out/velocity/2026-12-30-velocity-1/reel.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-30-velocity-1/reel.mp4.voice.flac --square out/velocity/2026-12-30-velocity-1/reel_square.mp4 --voice-only out/velocity/2026-12-30-velocity-1/reel_voiceonly.mp4

Narration as spoken: "Eighteen field teams measured how wet the ground is in Alaska and northwest Canada, for years. But that only tells you about the spots where they stood. Yet many of those readings line up in place and time with NASA radar flights overhead. So the authors say they can check and tune what planes and satellites see from above. And now over three hundred eighty-five thousand readings sit in one open dataset. So satellite maps of Alaska's wet ground can be checked against people who stood on it."
Map declaration: none. No map, globe or coastline is drawn; the wide shots are moss and ponds with no place.
Gemini: spent (14, 32): 4 paid takes left for this post, 28 for the run. Revoices 2 of 2 used.
Caption writer must not claim: SMALTv2, AI or machine learning about this paper, Alaska author names, affiliation count; 61 authors not shown; S02-C04 stays "the authors say"; the technician, flags, plane, swath, satellite, pixel values and bars are ILLUSTRATION (not the real ABoVE aircraft, not real sites or values); 18 is teams, not sites; no years in digits.
Sheet corrections: (1) `submit voice --words` takes null for a line whose whisper words carry digits ("385" ",000") and falls back to the syllable estimate for it; (2) deck_reel's credit overlay starts at spoken end minus about 0.1 s whatever the tail length, so a longer tail does not clear the last caption card; (3) `video_kit.py music --no-log` re-grids the logged track for a new length without a new play.

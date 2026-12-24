# Handoff: 2026-12-23-velocity-2 (BUILD stage done, first cut waiting for the video-judge)

## Done and locked
- narration.json signature checked: lines_sha256 d4b83324... matches sha_of(lines). No change made.
- Voice locked, using revoice 1 of 2 (see notes): voice_sha 145cb9b9..., 30.54 s, 86 words, about 170 wpm.
  Files: room/voice_timing.json, room/takes_result.json, and the takes file out/velocity/2026-12-23-velocity-2/result_film.json.
- Plan: out/velocity/2026-12-23-velocity-2/scene_plan.json (12 shots, 5 lines), built by build/gen.py. The kit is
  built by build/kit_gen.py into kit.json. Custom shot custom/V2Stack.tsx is installed in out/velocity/engine/video-engine.
  validate passes (R7 note only). film_preflight scores 97 (only downbeats_real_ending is lost, see the music note).
- Room: plan validated, animatic build/animatic2.mp4 measured, `approved` exits 0.
- Final cut: out/velocity/2026-12-23-velocity-2/film.mp4 (31.94 s, sound pass, motion pass, voice 22.1 dB over the music).
  Square cut film_square.mp4, voice stem film.mp4.voice.flac, contact sheet film.mp4.sheet.jpg.
- `director_room.py cut` ran without --score: cut_round 1, no hard fails, transcript match 0.942. The only fix left is JUDGE.
- Judge stills: out/velocity/2026-12-23-velocity-2/judge_stills/index.json (20 frames, 0 to 957).
- Pinterest: pin_art.png (wordless) and pin-01.jpg composed. Title "Alaska asks outside law firms how they use generative AI",
  number 20, label "pages, the cap on each firm's reply", kicker "Alaska Department of Law". pinterest_route gives
  alaskaaihq.com with no board match.

## Next step (status prints)
"fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores film.mp4
(sha 870edfcb3f3120a1c36ae47f7c5b59e372ad1f984e37ed2109b76344eda87ce4) and reviews THE AI TELLS.

## Track
aries_beats_chill_trap ("Chill Trap" by Aries Beats, CC BY 4.0), logged once by `video_kit.py music`, skip_s 144.64.
The credit is drawn on screen from 28.93 s.

## Open notes (for the sheet and the fix producer)
- voice_takes.py voices with a different prompt digest from deck_reel and video_kit prep. It spent 5 untagged run takes, and
  its seconds (6.1, 6.49, 5.43, 5.05, 5.57) differed from the takes the film mixes (5.71, 6.8, 6.46, 4.67, 5.15). Prep refused
  with "line l2 runs 6.8s ... past its end_s". I re-locked with a result.json built from `deck_reel --measure` (cached, no paid
  take), which used revoice 1. The kit sheet should say to build result.json from --measure and never run voice_takes.py.
- deck_reel refuses a film whose last line has less than 1.3 s after it ("line 5 needs 5.5s, its scene gives 4.1s", because the
  last scene ends at total - 1.0). The plan's length_s is the voice length plus 1.4 s, held on the payoff. The sheet doesn't say this.
- sound_check wants the voice 21 to 26 dB over the music (the sheet says 15 to 24). The sfx are set to gain_db -28.
- Music: at the picked skip of 207.06 the track's 12 s outro fade sat under the end of the film, and the logged final mix failed
  at 16.7 dB. I moved the skip back 40 bars to 144.64 (same beat phase) and set real_ending false, so preflight drops
  downbeats_real_ending (3 points). The `--no-log` animatic mix used wontolla_laser_pointer, not the plan's track, so the
  animatic never tests the real bed.
- The final `video_kit.py voice` (no --no-log) reports music_log "kept". That log lives on a branch the tool pushes on its own;
  I ran no git command.
- Look risks for the judge: actors stand in front of low office furniture, and in wide framing their feet seem to stand on it,
  so person shots are medium close. The kit's ILLUSTRATION chip is small (the kit default) and touches the tops of the notices.
- Captions are the kit's spoken-word cards. The caption_chunk text is in the plan only.

## Caption writers must not claim
That the State will or won't hire firms that use AI, any new AI policy (the form is "Revised February 2024"), a contract award,
or anything beyond the questions asked. The on-screen "Issued December 23rd", "Form revised February 2024" and "Civil Division"
come from V02, V17 and V18.

## Gemini takes left
Post: 5 of 18 spent (13 left). Run: 37 of 60 at last read (5 of those are untagged, from voice_takes.py). Revoices left: 1.

# handoff_fix: 2026-12-29-velocity-3, FIX stage (round 2) STOPPED before `cut` (the orchestrator runs it with the judge's score)

## Done
- Script, claims and voice unchanged (lines_sha256 a14438806cae..., voice ebc57e38...). No revoice: 14 of 18 takes spent, 0 of 2 revoices.
- voice_natural: line 1's take (.tmp/reel-voice/22fb7c27c0c9e41ac721.wav) was transcribed again with faster-whisper base.en and small,
  beam 1 and beam 5: all four heard "Alaska quakes put six models". Only the multilingual base model hears "puts" (p 0.50 on that word).
  The "s" is the start of "six". So it is Whisper's mistake and the take is fine.
- Picture rebuilt: custom/V3*.tsx (the cut 1 files are in cut1_archive/), build_plan.py -> scene_plan.json, kit.json captions true.
  T1: captions are word-synced on every spoken frame. T4: every label is set with textLength and clamped to x 120 to 900, y 240 to 1248.
  ILLUSTRATION sits at y 257 to 292. Stamps go from scale 1.1 to 1 and their words are set to the border's width. No text sits inside a camera push.
  FACT: there are no bars. Cards sit one fixed step below the line (California) or above it (Alaska). The ROC numbers 0.7634 and 0.7689 appear for PRIMARY MODEL only.
  The baseline label reads PAPER'S BASELINE everywhere.
  Fill: the figures are about 430 px tall, on California or Alaska ground. Below the square, the tall frame shows ground, the six watching, or a seismograph strip.
  Square: --square-window 168:1080 is 1:1, with no side bars.
- validate PASS (notes T6 x2, R7). preflight 97 (only pace_pause). submit plan -> submit animatic (cut2/animatic2.mp4) -> approved exit 0.
- Sound and motion pass on film2, film2_square and film2_voiceonly. music_log "kept" (cipher2, no new play).

## Files (cut2/)
film2.mp4 f58d3e36f63c99ab6a82910830fd58efef57b94ad5867639a3308bdb3647851e
film2_square.mp4 402030a1f526b7b87535aecbc92ca1700e2c686b093c5455419b4000460cefe9
film2_voiceonly.mp4 b539686e34762fe708afb49f6d91ee1004774f3cfb94c7f3175802f214919e5e
judge2/index.json (31 frames, every 35 plus f0983), judge2/square/index.json (10), square_sheet2.jpg

## Next
The orchestrator: `director_room.py cut 2026-12-29-velocity-3 out/velocity/2026-12-29-velocity-3/cut2/film2.mp4 --score <judge cut_score.json>
 --voice-only out/velocity/2026-12-29-velocity-3/cut2/film2_voiceonly.mp4 --square out/velocity/2026-12-29-velocity-3/cut2/film2_square.mp4`

## Still weak
pace is 159 wpm and line 5 holds several facts (both are script problems, locked). The deck_reel credit type is under 48 px.
The loop's last frame keeps the stamp and the AI note over the frame-0 map. Faces are blank pictograms.
In s1b the raised arms frame the heads.
Refusal noted: `video_kit.py voice` needs `--film film.json --silent silent.mp4`. The sheet's table reads as if --film took the video.
`motion_check --sheet` takes a path.

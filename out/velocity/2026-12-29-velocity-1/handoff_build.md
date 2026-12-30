# handoff_build 2026-12-29-velocity-1 (BUILD stage done, STOPPED for the video-judge)

## Done and locked
- narration.json: the six signed lines unchanged, fact_check.lines_sha256 =
  63633b38032ce1cdd76fe4af67ac2c13550c5f6a2ac4680f64c9ab36a1723163, pause_before_s last line 0.6 (others 0).
  Lint clean, 95 words.
- Voice: measured once (measure2.json), voice_job3/result.json built from the .tmp/reel-voice cache,
  `submit voice` LOCKED at 33.70 s, 170 wpm (60*95/33.55). Take seconds 6.99, 3.49, 5.75, 4.67, 6.33, 4.52.
- Plan: build/scene_plan.json (generator build/gen.py, cuts build/cuts.json, kit build/kit.json, film build/film.json).
  validate PASS (notes T6, P2 s1c, R7). Preflight 97 (bar 92, only one_fact_per_sentence lost: signed lines 1 and 5
  are 19 words). Plan length 35.0 s (deck_reel needs the last take + 0.3 + 1.0 s tail; 29.18 + 4.52 + 1.3 = 35.0).
  `submit plan` (plan_sha d8684fae...) and `submit animatic` (cut/animatic.mp4) passed; `approved` exits 0.
- Music: lfm_cant_stop_my_feet "Can't Stop My Feet !" (Loyalty Freak Music, CC0), real ending on the last frame,
  fade_s 0.12, skip 149.4 s, 9 of 9 cuts on the beat grid. Logged once by `video_kit.py music`; later runs "kept".
- Custom shots: custom/V1Kit, V1Table, V1Hand, V1Bars, V1Over, V1Guess, V1Shrug, V1Score, V1Mesh (engine-v1 only).
  Own 48 px ILLUSTRATION tag drawn in every shot (kit tag hidden, the kit's chip is about 22 px).
- No map anywhere (geo_check n/a, map declaration: none).

## The cut for the judge (use these, not reel.mp4)
- cut/film.mp4  sha256 9f69a5dc1d5c1fc6b6256661fd68536f1c2924597a43a001a956adce2ae67372 (35.0 s, 1080x1920)
- cut/film_square.mp4  sha256 d701f75fdd683572c714a5bf70940b2f0a8d6d8e35315ce08dbb10848169243e (1080x1080, sidecar .reel.json)
- cut/film_voiceonly.mp4  sha256 428d7a85e67cdf74f49b40222bffad295f5870d2a176e5bbbc2176079b5f1e7e (Pinterest/voice only)
- Frame sheet cut/film.mp4.sheet.jpg, full stills cut/stills_final/, plan stills build/stills*/.
- Checks: sound pass (-16.0 LUFS, TP -1.8, voice over music 22.4 dB), motion pass (live median 0.045, 10 compositions,
  dominant 17 percent), square and voice-only pass, preflight 97 with --animatic film.mp4.
- Exact cut command for the orchestrator:
  python3 scripts/director_room.py cut 2026-12-29-velocity-1 out/velocity/2026-12-29-velocity-1/cut/film.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-29-velocity-1/cut/film.mp4.voice.flac --voice-only out/velocity/2026-12-29-velocity-1/cut/film_voiceonly.mp4 --square out/velocity/2026-12-29-velocity-1/cut/film_square.mp4
- cut/reel.mp4 (sha 01ec7c0a...) is the first render. I ran `cut` on it once without a score (transcript 0.937, no hard
  fails, JUDGE only). After that I faded the "ON THE MODEL GRID" label and dimmed the table at line 3's "But", so no
  Railbelt-model picture carries a label under the machine learning line, and re-rendered as film.mp4. I did not run
  `cut` a second time. Status now: round cut, review_round 1, round_cap 2 (it read 3 at init; not changed by me).

## Pin and captions
- pin_art.png (wordless), pin-01.jpg (compose passed, title "Alaska grid model finds siting benefit varies nearly threefold",
  kicker MODEL BASED ON THE RAILBELT, no number). pinterest_route gives link https://alaskaaihq.com/, no board.
- captions/<platform>.txt for linkedin, instagram, facebook, tiktok, x, threads, bluesky, telegram, youtube (first line is
  the title), pinterest. velocity.py copy-check OK, caption_gate no blocks and no fixes on all ten, style_lint clean.
  The captions have no music credit line and the gate didn't ask for one. The credit is drawn in the film's last
  1.45 s. The publishing runner should confirm whether the house credit rule also wants it in the captions.

## Open notes
- 6 extra paid takes: running voice_takes.py on a new job folder (voice_job2) voiced the lines again into its own
  takes folder instead of reusing .tmp/reel-voice. They went to the "untagged" bucket (run 32 -> 38). Unused.
- Captions must not claim: the real Railbelt network or utility data, which grid the 0.61 used, 0.94 on the Railbelt,
  author affiliations, a site count, a best site, that anyone uses the work, or "coin flip".
- copy.json unchanged (document_title, deck_summary_line).

## Gemini takes
Post tag 12 of 18 (6 first voicing, 6 this voicing). Run file 38 of 60 in the worktree's budget (velocity-3 14,
untagged 12, this 12), plus the deck's 11 not shown here.

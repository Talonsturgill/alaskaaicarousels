# handoff: 2026-12-31-velocity-2, FIX round 1 done, STOPPED for the judge (room round: render, cut round 2 next)

## Done and locked
- Round 1 judged cut recorded (`cut ... --score cut_score.json`, review_round 1). The room escalated to beats because of links_but_therefore and one_fact_per_sentence; that spent one revoice (revoices 1 of 2). Re-submitted the same beats.json and the same narration/takes (voice_work/result.json, --words voice_work/words.json): voice_sha unchanged, ebc12912...30ba7fe, no paid take. Gemini: 9 of 18 post, 26 of 60 run.
- Plan: scene_plan.json, plan sha 8562068c3a909ed08c9c72976aa162f7a574de6040adc124e91a6b430b544ee8, 16 shots, 35.6 s. validate clean, preflight 98 (only fix length_l3). Animatic build/animatic2.mp4 accepted, `approved` exits 0. Round 1 sources kept as build/*.r1.*.
- Music: same logged track (lofi_lion_tame_the_beast, "Tame The Beast", Lofi Lion, CC BY 4.0), music_log "kept". `video_kit.py music` passes --key-at (the hook answer) and picks the drop cut (skip 32.96, real_ending false). I wrote plan.music from `deck_reel.py --music-plan 35.600 --no-log` without --key-at instead: skip 136.0, fade 0.12, real_ending true, with its beats. make_plan.py snaps every cut onto that grid (peaks kept inside), then rounds to whole frames. Do NOT run `scene_plan.py snap` in place afterwards: it puts cuts back on unrounded beats and prep refuses "-1 frames".
- Fixes: A9 real ending; T5 kit.tag "" and V2Film draws ILLUSTRATION at 68 px type (caps 50 px measured), every Label at 68 px or more, 10 PAGES 96 px; hook frame 0 = bright city + small paper (title drawn as bars) + 10 PAGES; s3-a plain gabled splat houses with the water rising through them from the cut; loop: flood drains, paper settles, 10 PAGES back, last frame matches frame 0.
- Final cut: reel.mp4 sha256 cb673ad70a98647efb9c09a250b3207562eaeec368c3d43e010e368afd50abbb; reel_square.mp4 (window 168:1080) sha256 7ec302aff2c2a486fa963608b86b08c00c56f219d2e7755f5c0e26fbf515bc93. sound_check and motion_check pass on both. Round 1 cut kept in build/r1/.
- Stills: stills/ (40 full-size frames of the new cut, index.json). Pin: pin.jpg (= pin-01.jpg), same title and number, hero cropped 0,0.2,1,1.
- Judge brief: /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-5-judge-velocity-2b.md

## Next (`director_room.py status`: render round, then `cut`)
The orchestrator runs the video-judge, then:
`python3 scripts/director_room.py cut 2026-12-31-velocity-2 out/velocity/2026-12-31-velocity-2/reel.mp4 --square out/velocity/2026-12-31-velocity-2/reel_square.mp4 --score out/velocity/2026-12-31-velocity-2/cut_score_2.json --stem out/velocity/2026-12-31-velocity-2/reel.mp4.voice.flac`
Rebuild: build/make_plan.py, validate, preflight, `video_kit.py install --custom custom`, prep to build/film.json, build/retime.py, render (concurrency 2), voice with --square-out and --square-window 168:1080.

## Open notes (for the retro)
- length_l3 can't pass with the locked takes: last take 4.97 s from 29.31 s + 0.3 + 1.0 (deck_reel film tail) = 35.56 s floor. Only a re-voice of a shorter line 6 gets to 35.0.
- The kit's tag chip draws letters near 16 px, under T5's 48 px; gate passes it. Kit fix belongs in the queue.
- `video_kit.py music` always passes --key-at, so a drop cut beats a real ending even when a real ending fits; the judge fails that A9.
- links_but_therefore and one_fact_per_sentence stay failed in the signed words.
- No town named or mapped, no map declaration. Icons and the CUT OFF route are illustration. The film never says AI and never claims the game is public.

# Handoff, 2026-12-31 deck Reel No.149, RENDER stage (brief 7-6), STOPPED for the judge's cut score (last round)

## Done and locked (2027-01-01)
- `approved 2026-12-31` exited 0. The plan is untouched (room/scene_plan.json sha 5d032506...7b00). Words, voice and track are unchanged, with no Gemini take spent (still 11 on this post).
- The judge's picture fixes, all in film/custom/V149Block.tsx (sha 254801b2...d821). The copy before this stage is film/round3/V149Block_pre_render.tsx.
  - T4: the s7b 2005 and NOW labels are drawn outside the pull back and held inside x 124 to 896. Measured left edge x 128 to 136.
  - T5: the INTRODUCED stamps in s4 and s11b use ink #8A1A12 on a clean paper label. Measured 6.1:1 in s4 and 8.1:1 in s11b.
  - s2 and s10: the pins show from the shot's first frame and fall onto their words. The s2 fall is 180 px so it misses the header.
  - s11: the push now runs 1.0 to 1.15 with a decel.
  - s6: COMPREHENSIVE PLAN is two columns on the spine.
  - s13: the hearing tile is 330 px tall, as in s12, and the page lands on top.
  - A caption-band repaint layer: the first two 1-worker renders (silent_final, silent_final2) had a stale caption border alternating at f0404 to f0407. It came from the browser, the stills were clean, and flicker.py caught it. The third render fixed it.
- Render: film/silent_final3.mp4 (1 worker, sha b641c60c...). flicker.py gives 1 hit, frame 108, the known s3 unpack.
- Voiced with `video_kit.py voice --lane deck --edition 2026-12-31 --square-out --voice-only-out` (logged, no --no-log):
  - film/reel_final.mp4, sha 0d90785d5f75c8e7bf112355ece65262e4c1ec1a6b2ffa58fc67d03767ecf260
  - film/reel_final_square.mp4, sha 0a37b7b0d4dda05e6b75425ad384e7f98d94b9c139dc317db1b748d74d092177
  - film/reel_final_voiceonly.mp4, sha 9a7287b7150f5a66ef5ea79de0fb46ec6763be7ebad4ad3d2b75fa0e65c3d95a
  - Sound and motion pass on all three, and each checks.json matches its sha.
- Pin: film/pin/pin-01.jpg, with the wordless hero film/pin/pin_art.png taken from the last frame. Title "Alaska's Fairbanks data center pause heads to a January 14th hearing", number 23 of 24.
- Cut stills: film/stills_cut/index.json has 59 frames from reel_final.mp4 (every shot's first, peak and last frame, the first and last second, and the fix frames). The sheet is film/stills_cut_sheet.png.
- The judge's brief is briefs/7-7-judge-cut.md. It gives the score file room/cut_score.json and the film review file out/2026-12-31/film_review.json, and it marks this as the last round.

## Next
1. The orchestrator runs briefs/7-7-judge-cut.md (video-judge).
2. Then it runs once: `python3 scripts/director_room.py cut 2026-12-31 /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4 --score /home/user/alaskaaicarousels/out/2026-12-31/room/cut_score.json --square /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_square.mp4 --voice-only /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final_voiceonly.mp4 --stem /home/user/alaskaaicarousels/out/2026-12-31/film/reel_final.mp4.voice.flac`

## Open notes
- WRONG plan phrases that no caption may use:
  - b2 summary "so no vote has happened despite that record". C35 gives introduction only, and C38's 7 to 0 vote is unverified for this item either way.
  - s9 action.verb "extrudes from the hearing to its end date". No claim ties the pause's start to the January 14th hearing.
  - Both are left in place because changing them would change the approved plan hash. The screen never shows either.
- Captions must not claim:
  - That Fairbanks passed, adopted or voted on the ordinance.
  - Anything that splits the 23 of 24.
  - Any Sitka date other than the December 29th first reading (KCAW), or that it is final.
  - That Sitka caused the Fairbanks hearing.
  - That the pause starts at the hearing.
- Sheet correction: remotion's sequential render can reuse a stale buffer under the caption card when nothing beneath it changes. `video_kit.py still` does not show it, and flicker.py on the render does.
- Picture faults still open: none from the 7-6 list. Plan-text items (links, metaphors, entrances, one signal per word) need a plan change and are left.

---
# Handoff, 2026-12-31 deck Reel No.149, ROUND 2b (fix producer answering the fact-checker's second look), STOPPED for the judge's plan score

## Done and locked (2027-01-01)
- f6: s11's dashed bar now reaches tick 12 at about 27.1 s (it finishes 0.08 s after "year" starts) and holds there to the cut at 27.43 s. All 13 ticks are birch on every frame. Shown in stills f0816, f0820 (27.35 s) and f0822.
- f7: s9 in the plan now reads "a post marked IF ADOPTED" and "would run through June 30th, 2028 if adopted". Nothing says the January 14th hearing starts it or that it runs eighteen months. The screen is unchanged.
- f8: s11b's purpose and adds, and the b5 summary, now give only what the claims say (Sitka: first reading approved December 29th, per KCAW, not final. Fairbanks: introduced December 17th, public hearing January 14th). "Not yet voting", "already voted" and any ranking are gone from make_plan.py, scene_plan.json and room/debate.json. room/beats.json never had them. The room's own copy at notes/round-0/debate.json was left as submitted. The stamps are unchanged.
- s12: the January strip is bigger and centred (14 tiles, 48 px wide and 40 px deep, hearing tile rising to 330 px, a 76 by 94 page). s10: the map is lit, with a lighter sea and land and a snow coastline from frame 1, and the KCAW credit sits on a dark chip.
- Component film/custom/V149Block.tsx, with the round 2 copy in film/round2/V149Block_r2.tsx. It is installed on the shared engine. film.json got the new plan and kit in place (the starts and music are unchanged), so no prep ran and no take was spent. The spend is still 11 on this post.
- validate passes with 0 fails and 0 notes. Preflight scores 98 with the animatic (pass). `submit plan` passed (plan_sha 5d0325060bd2a71e8c2b264ac04602c3a78d65d42ded9b4dfb2cf14ed47b7d00).
- Animatic: film/animatic_a3.mp4, sha256 d64a1fc33635cf20dfaf74876d71d343c40f7c2f7a613f676cbd0b467f3728ca. The silent render film/silent_a3.mp4 used 1 worker, and the voicing used `--lane deck --no-log`. Sound passes (-16.0 LUFS, voice 22.4 dB over the music) and motion passes. `submit animatic` passed and the room is at `room`, round_cap 1.
- flicker.py: 1 hit at frame 108. It is the s3 tile unpack at the s2 to s3 cut, not a caption frame, and it is identical in silent_a2.
- Stills: film/stills_r3/index.json (34 frames) and the overview film/stills_r3_sheet.png. briefs/7-4-judge-plan.md is updated with the new hashes and paths and says round_cap is 1.
- No `submit debate` was run. The room did not ask for one (score needs only the existing debate), and a debate submitted after the plan would set needs_replan on the current sha. f6, f7 and f8 are answered in the plan itself.

## Next
1. The orchestrator runs briefs/7-4-judge-plan.md (`submit score`). With round_cap 1, that score releases the plan to render.
2. `approved` → render (`video_kit.py render ... --concurrency 1`, after waiting for any render on the shared engine) → flicker.py → `voice --lane deck --edition 2026-12-31 --square-out ...` (no --no-log) → pin → `cut` with the judge's score.

---
# Round 2 handoff (kept)
# Handoff, 2026-12-31 deck Reel No.149, ROUND 2 (fix producer as director), STOPPED for the fact-checker's second look and the judge's plan score

## Round 2, done and locked (2027-01-01)
- Debate: room/debate.json (46 of 46 notes answered, 0 dropped). `submit debate` accepted. Every A and B item is fixed. Two items are countered: n4/s1 (the ILLUSTRATION tag stays on every shot because every shot is drawn illustration, per craft items 6 and 7) and s7/n10 (honest beat links, with the Then link kept as sequence). Two are rejected: s5 (stake words in the first 3 s; the voice is locked and the header already carries the stake) and s11 (L3).
- Plan: film/scene_plan.json built by film/make_plan.py, 15 shots (s11 split into s11 and s11b at 27.43 s, s2 now starts at 1.51 s), length 36.3 s. validate: 0 hard fails, 0 notes. Preflight 98, with and without the animatic. `submit plan` passed (plan_sha b86df9b069e25ae3a0fba111c0cde1f36c29961fc4ac1a0aef8dfbf084b3cebd).
- Component: film/custom/V149Block.tsx rewritten. The round 1 copies are in film/v1_backup/. Kicker and Head enforce a 48 px floor in code. Top text starts at y 392 so it clears the kit's tag chip at y 252 to 318.
- Animatic: film/animatic_a2.mp4, sha256 2ec757dbabba65b8f468a2b7e28c1f0f5f10ba320af0820a4796126bd4adff51. Silent render film/silent_a2.mp4, voiced with `--lane deck --no-log`. Sound and motion pass (opening motion 4.05 percent). `submit animatic` passed and the room is at round `room`.
- Stills: film/stills_r2/index.json (31 full-size frames, every shot), overview film/stills_r2_sheet.png.
- map.json now declares the s2 map at w 860 (Fairbanks 579.25,167.79 and Sitka 771.48,338.74). `geo_check.py check` returns OK.
- Item 25, length: 36.3 s is the floor. The last take runs 30.65 + 4.33 = 34.98 s and the voice tool needs 0.30 + 1.0 s of tail, which gives 36.28 s, rounded up to a frame. length_l3 stays lost (2 points) unless the voice changes. L1 is met at 1.32 s after the last word.
- The voice, its words and its lock are unchanged. No takes were spent in round 2; the spend is still 11 on this post.

## Next
1. The orchestrator runs briefs/7-4-fact-checker.md, then `submit 2026-12-31 notes fact-checker room/notes_in/fact-checker.json`.
2. Then it runs briefs/7-4-judge-plan.md (`submit score`).
3. On pass: `approved` → render (`video_kit.py render ... --concurrency 2`, after waiting for any running render on the shared engine) → `voice --lane deck --edition 2026-12-31 --square-out ...` (no --no-log) → `cut` with the judge's score.

## Open notes for round 2
- Weak spots: s12's January strip sits small and low, and s10 is a dark, mostly empty close map before the pin lands.
- Sheet correction: the first animatic_a2 render failed motion in the opening ("median 2.7% in the first 3 seconds, want 3%"), because a static 23 OF 24 band over a gentle push is too still. A stronger push in s1 and s2 and more motes fixed it.
- Captions must not claim: Fairbanks passed or voted on anything (the pause would run only IF ADOPTED); anything that splits C48; any Sitka date other than the Dec 29th first reading; that Sitka caused the Fairbanks hearing.

---
# Round 1 handoff (kept)
# Handoff, 2026-12-31 deck Reel No.149, BUILD stage (velocity-producer-3), STOPPED at the room's first look

## Done and locked
- Hash check before voicing: sha_of(narration.json lines) = 1b29742c...cd5e = fact_check.lines_sha256. Lint `--film` clean, 93 words.
- Measured once (`deck_reel.py --film --measure`): 5 paid takes plus 1 cached. Seconds 6.51, 5.06, 5.82, 5.45, 5.86, 4.33. Output is in `out/2026-12-31/film/measure2.json`, takes in `film/takes_result.json`.
- `submit voice` PASSED. voice_sha f8e25708...d565, length 34.98 s, about 160 wpm. The voice is locked (`room/voice_timing.json`).
- Plan: `out/2026-12-31/film/scene_plan.json`, built by `film/make_plan.py`, with snapped starts in `film/starts.json`. It has 14 shots over 6 beats, is 36.4 s long and sets `kit.json` so every shot uses the `V149Block` component.
  - validate: PASS, with 3 R1 notes.
  - preflight: 98 with the animatic. Its only miss is length_l3, because the locked voice needs the take plus 1.3 s of tail, which puts the film past 35 s.
- Music: `video_kit.py music --lane deck` picked and logged **Autumn Day** (Kevin MacLeod). It has a real ending and 10 of 13 cuts land on the beat.
- Custom shot: `out/2026-12-31/film/custom/V149Block.tsx`, installed into the shared engine `/home/user/velocity-worktree/out/velocity/engine/video-engine` (the only engine on the machine; the other editions' files are kept).
- film.json: made by prep, then re-timed to the locked words with `film/retime.py` (max drift was 0.34 s). Re-run retime after every prep.
- Animatic: `out/2026-12-31/film/animatic_a1.mp4`, sha256 089077887a14c7574480238cdc7a1784c4c79b29a2b2bae4b61da7c7ac42dc3a.
  - Silent render: `film/silent_a1.mp4`, voiced with `--lane deck --no-log`.
  - Sound check: pass (-16.0 LUFS, voice 22.4 dB over the music).
  - Motion check: pass (12 compositions, largest 13.7 percent).
- `submit plan` passed (plan_sha 11848d8c...). `submit animatic` passed. Round is now `room`.
- Stills index: `out/2026-12-31/film/stills2/index.json` (16 frames, with every shot covered). Overview sheet: `film/stills_sheet.png`.
- Map declaration for geo_check: `out/2026-12-31/film/map.json` (Fairbanks and Sitka from the gazetteer, map w 940; `geo_check.py check` OK).

## Next (as `director_room.py status 2026-12-31` prints)
First look. The orchestrator starts four reviewers from these briefs, each naming the stills index:
- `out/2026-12-31/briefs/7-1-naive-viewer.md`
- `out/2026-12-31/briefs/7-1-critic-swipe.md`
- `out/2026-12-31/briefs/7-1-critic-craft.md`
- `out/2026-12-31/briefs/7-1-fact-checker.md`

It submits each reviewer's notes from `room/notes_in/<role>.json` with `submit 2026-12-31 notes <role>`. Then the room-moderator merges them (`briefs/7-2-room-moderator.md`). A fix producer answers as director (`submit debate`), changes the plan for every accepted note, and submits the plan and a new animatic. The video-judge then scores (`submit score`), then `approved`, render, `voice --lane deck --edition 2026-12-31 --square-out ...` (no --no-log), and `cut` with the judge's score.

Rebuild loop after any change:
1. `python3 film/make_plan.py`
2. `scene_plan.py snap`, only if starts move
3. `video_kit.py install --engine <engine> --custom film/custom`
4. `prep`
5. `python3 film/retime.py`
6. `render --concurrency 2`
7. `voice --lane deck --no-log`

## Open notes
- Sheet corrections:
  - `video_kit.py still` passes through the hook only when the engine path is in a shell variable. The literal path inside a longer command tripped the source-read hook.
  - Two custom-file failures show up only as "the plan can't render" with no reason. Run `npx remotion still ... --log=verbose` to see the reason.
    - Shot starts that are not on a whole frame give "leave 1 frames between them". make_plan now rounds starts to frames.
    - A name that is declared twice in a custom file breaks the bundle for every edition on the shared engine.
- The screen says "moratorium" and never prints "pause". Line 1's shots carry FAIRBANKS DATA CENTER MORATORIUM from frame 0 and PROPOSED DATA CENTER MORATORIUM from 2.94 s.
- Captions must not claim:
  - That Fairbanks passed, adopted or voted on the ordinance. It is introduced and set for hearing on January 14th, after the January 7th committee.
  - Anything that splits the 23 of 24. They are 23 WRITTEN comments that "supported the moratorium or opposed data centers", kept whole.
  - Anything on Sitka beyond a first reading credited to Raven Radio (KCAW): no tally and never final.
  - The AI demand curve and the permit cards are marked illustrative on screen.

## Gemini takes
- This checkout has spent 11 on 2026-12-31 (6 earlier, 5 now), which leaves 7 for this post.
- The velocity worktree has spent 23 (velocity-1 7, velocity-2 9, velocity-3 7).
- Night total: 34 of 60. No re-voice has been used (2 are left).

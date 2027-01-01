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

Generated from source on 2026-12-17, with the refusals producers met since added by each run's Phase 12 (last 2026-12-31, each checked against the script it names). If a gate refuses something this sheet allows, the gate is right: report the refusal text in handoff.md.

# PRODUCER_KIT

Paths are relative to the repo unless they name the engine clone.

Sources covered.

- `scripts/director_room.py`
- `scripts/scene_plan.py`
- `scripts/film_preflight.py`
- `scripts/reel_voice.py` (lint, opener_problems, film_problems, spent, budget)
- `scripts/caption_gate.py` (number_first, as used by opener_problems)
- `scripts/deck_reel.py` (`--film`, `--measure`, `--music-plan`)
- `scripts/video_kit.py` (install, prep, timing, still, index, render, voice, music)
- `scripts/voice_takes.py` (the takes result.json shape)
- `scripts/geo_check.py` (kit_problems, map declaration)
- `scripts/sfx_kit.py`, `scripts/motion_check.py`, `scripts/sound_check.py`
- `scripts/pinterest_pins.py` (compose)
- `video-kit/src/core.ts`, `PlanFilm.tsx`, `World.tsx`, `rig.ts`, `Puppet.tsx`, `cast.json`, `sets/sets.tsx`, `props/props.tsx`, `custom/index.ts`
- Engine `video-engine/src/lib/akgeo.tsx` (akProject, AK_GEO_BOX, akHeight)

---

## 1. Commands

Edition ids for velocity are `<Alaska date>-velocity-1`, `-2`, `-3`. An id must match `[A-Za-z0-9][A-Za-z0-9._-]{0,80}`. The room lives in `out/<edition>/room/` (root overridden by `DIRECTOR_ROOM_ROOT`). Story files live in `out/velocity/<edition>/` (narration.json, claims.json, copy.json).

### director_room.py

| Command | Args | Exit |
|---|---|---|
| `init EDITION --lane velocity` | lane is one of velocity, deck, agency, roundup, recut, oneoff, film | 0, prints status |
| `submit EDITION brief FILE` | | 0 and status JSON, or 1 and `REFUSED` plus reasons |
| `submit EDITION beats FILE` | | same |
| `submit EDITION voice narration.json result.json [--words W.json]` | exactly two files | same |
| `submit EDITION plan scene_plan.json` | | same |
| `submit EDITION animatic VIDEO [--stem VOICE.wav]` | | same |
| `submit EDITION notes ROLE FILE` | orchestrator side | same |
| `submit EDITION debate FILE` | you write this as director | same |
| `submit EDITION score FILE` | judge side | 0 on pass or cap release, else 1 |
| `status EDITION` | | 0, prints JSON |
| `approved EDITION` | | 0 only when cleared to render |
| `revoice EDITION --to voice\|beats\|brief --why "..." [--lines N]` | `--lines` defaults to all | 0 or 1 |
| `cut EDITION VIDEO --score cut_score.json [--stem S] [--transcript T] [--voice-only V]` | transcript is JSON `{text}`, a word list `[{word}]`, or plain text. Never run it without the judge's `--score` (section 2, cut) | 0 on pass or cap release, else 1 |
| `verdict VIDEO` | | 0 `pass`, 1 `NO VERDICT` |

`status` prints round, attempt, debate_round, cut_round, review_round, round_cap, revoices, suspicious, panel and a `next` text that names the next step. `round_cap` can print 2 (or 1) on a velocity film, not 3: section 2, Constants.

### reel_voice.py

- `python3 scripts/reel_voice.py --lint out/velocity/<edition>/narration.json --film` prints `clean, N words` and exits 0, or prints problems and exits 1. `--lint` takes the narration.json path as its value (`--lint FILE --film`), never a bare flag. Without `--film` the film rules (L3, H3) are skipped.
- `scripts/voice_takes.py` caches takes in its job folder's own `takes/`, not in `.tmp/reel-voice`, so pointing it at a NEW folder voices every line again and pays for each one (December 29th: 6 takes wasted, booked "untagged"). Reuse the job folder that already holds the takes, or take the seconds from `deck_reel.py --measure`, which reads the shared cache.
- `reel_voice.spent(tag)` returns `(post_takes, run_takes)` read from `out/paid/voice_budget.json[run_id][tag]`. `run_id` is `PAID_RUN_ID` if set, else the contents of `out/paid/RUN_ID`. The tag is the narration folder name, which is the edition for `out/velocity/<edition>/narration.json`.
- Budget. 18 paid takes per post (`TAKES_PER_POST`), 60 per run (`TAKES_PER_RUN`), 3 attempts per line. Takes already in `.tmp/reel-voice/<digest>.wav` are free (digest is sha256 of voice and prompt, first 20 hex). The room computes `voice_budget_left = min(18 - post, 60 - run)`.
- Exit codes when voicing. 5 is budget spent (`BUDGET_EXIT`), 3 is no voice available.

### deck_reel.py (voicing and measuring)

- `python3 scripts/deck_reel.py --film <any path> --measure --copy out/velocity/<edition>/copy.json --out <any path>`. `--out` is required even with `--measure` (argparse error, exit 2, without it). Nothing is written. narration.json must sit beside copy.json. It lints first (SystemExit with the problem), then voices each line (cached takes free) and prints `{"lines":[{"line","seconds","heard"}]}`.
- Exit 5 with `GEMINI BUDGET SPENT`, exit 3 with `NO VOICE`.
- `--music-plan SECONDS --edition E --lane L [--no-log]` prints the chosen track's beat grid. `video_kit.py music` calls this for you. `--lane` is required here, in a `--film` mix and in `video_kit.py music` and `voice` (2026-12-28; it defaulted to velocity, so deck Reels logged under velocity). `--no-log` reads the post's logged track and writes nothing.
- `--square-of TALL.mp4 --square-out SQ.mp4 [--square-window Y:H]` cuts the LinkedIn square from a film deck_reel already voiced and sealed, in any window (default 70:1220, at least 1080 rows inside the film), and writes `SQ.mp4.reel.json` from the film's facts. It pays no voice and logs no music. `--square-window` also works with `--film --square-out` and `video_kit.py voice --square-out`. Never cut a square by hand: a square with no sidecar of its own is refused on LinkedIn, X and Telegram.
- A window of exactly 1080 rows is cut 1:1 with no blurred side bars; a taller window (the default 1220) is scaled down and gets blurred bars at the sides. `--square-window 168:1080` (rows 168 to 1248) keeps the T4 safe zone and the caption rect y 1130 to 1234 whole with no bars (December 29th, velocity-3).
- A plan `music.fade_s` of 0 means no fade (a 20 ms declick); only a missing fade_s takes the 2.2 s default.
- A wrong play in the music log is corrected, never pushed by hand: `python3 scripts/music_log.py replace --lane L --edition E --track T` (the post played T) or `music_log.py drop --lane L --edition E` (a play filed under the wrong post).
- `--voice-only-out V.mp4` with `--film` writes the Pinterest cut in the same run (2026-12-27): the silent film under the voice stem `<out>.voice.flac`, no music, sfx or credit, sound and motion checked, `<V>.reel.json` on a pass. Before that it wrote nothing in film mode. Never run `--film` a second time to get a cut: every run without `--no-log` picks a track and logs a music play (December 27th logged a stray play that way, and the log has no correction). `video_kit.py voice` passes `--voice-only-out` through.

### The takes result.json for `submit voice`

`lock_voice` reads `{"ok": true, "voice": "<voice>", "takes": [{"line", "file", "seconds", "model"}]}`. This is the shape `scripts/voice_takes.py` writes. Rules from the code.

- `ok: false` refuses with its `reason`.
- One take per narration line, same order. `take.line` must equal the narration line exactly.
- `seconds` must be above 0 for every spoken line. `file` is recorded as the line's `take` and may be null.

### scene_plan.py

- `lock --narration N.json --takes result.json [--words W.json] [--lead 0.15] [--gap 0.30] --out voice_timing.json`. The room runs this for you on `submit voice`.
- `validate PLAN --voice voice_timing.json [--json]`, or `validate PLAN --voice narration.json result.json`. Exit 0 pass, 1 fail, 2 unreadable.
- `snap PLAN --voice ... [--out]` moves cuts onto the music grid (rules in section 5).
- `schema [--write]` prints the plan JSON schema.

### film_preflight.py

`python3 scripts/film_preflight.py --plan scene_plan.json --timing voice_timing.json [--narration narration.json] [--animatic VIDEO] [--claims claims.json]`. Prints estimate, bar, pass, measured_points, hard, fixes, unchecked. Exit 0 on pass, 1 on fail. `--claims` takes the run's claims.json, the room's brief.json (its `text`/`quote` claims) or a bare list (2026-12-25).

### video_kit.py

FPS 30. | Subcommand | Args | Does |
|---|---|---|
| `install` | `--engine <clone>/video-engine [--custom DIR]` | Copies `video-kit/src` to `<engine>/src/kit`, keeps every file already in `src/kit/custom` that the kit itself does not ship, copies `DIR/*.tsx` and `DIR/*.ts` (not index.ts), rewrites `custom/index.ts`, writes `src/kit-index.ts`. Refuses an engine without `src/lib/lighting.tsx`. Never touches Root.tsx. |
| `prep` | `--plan P --kit K --copy C --out film.json` | Voices (exit 5 budget, 3 no voice), checks, writes film.json `{plan, kit, timing{lines[{line_id,start_s,end_s,words[{w,s,e}]}]}, visemes, loudness, starts}`. Kit comes from `--kit`, else `plan.kit`. |
| `timing` | `--film film.json` | Prints the line and word times. |
| `still` | `--engine E --film F --frames 0,90 --out DIR` | Writes `fNNNN.png` and `index.json`. Put the engine path in a shell variable (`E=<clone>/video-engine`, then `--engine "$E"`): the literal path inside a longer command tripped the source-read hook (December 31st). When a custom file breaks, this and render only say the plan can't render: run `npx remotion still ... --log=verbose` in the engine to see why. |
| `index` | `--dir DIR [--film F]` | Indexes stills. |
| `render` | `--engine E --film F --out V.mp4 [--concurrency 1]` | Muted h264, crf 18. One worker is the default (since December 31st): never raise it for a cut that ships. On December 31st two workers on the shared engine left every other frame from 995 on holding the last caption card (velocity-1), and `python3 scripts/frame_flicker.py V.mp4` found 90 stale frames where the one-worker render had 0. motion_check now runs frame_flicker on every video and fails a film with more than 5 stale frames. |
| `voice` | `--film film.json --silent silent.mp4 --copy C --out OUT --lane L --edition E [--no-log] [--square-out SQ.mp4] [--square-window Y:H] [--voice-only-out VO.mp4]` | `--film` is prep's film.json (it reads `starts` and the plan), `--silent` is the silent render. Runs deck_reel `--film` with the plan's line starts and sfx (`sfx_kit.events_from_plan`). `--no-log` only for animatics. |
| `music` | `--plan P --edition E [--lane velocity] [--voice voice_timing.json] [--no-log]` | Picks and logs a track, rewrites plan.music, snaps cuts with `--voice`. |

`prep` refuses when any of these hold.

- Narration line count differs from the plan's line count, or a plan line's text differs from its narration line (bare compare).
- A take ends later than the plan line's `end_s + 0.15`.
- A shot lacks `purpose` or `camera.angle`, names a scene neither in the kit nor covered by a `component`, has its action peak outside `[start, start + duration)`, the first shot is not at frame 0, or there is a frame gap.
- Any timer key in the kit.
- `geo_check.kit_problems` (section 6, maps).
- A kit event keyed to a word the line does not say, or a repeated word without `occurrence`.

Two timing traps around `prep` (December 29th, deck Reel No.148).

- Take versus line span. prep lays each take at the plan line's `start_s` and refuses when the take runs past `end_s + 0.15` ("line l1 runs 5.77s from 0.15s, past its end_s 5.73"), while validate holds `end_s` to the last word's end within 0.10. A take with trailing air longer than the word span can't meet both where it sits. Move the line's `start_s` earlier (validate allows 0.10 off the locked words) so the take ends inside `end_s + 0.15`.
- Word drift. prep times words with its own energy alignment of each take, not the room's locked word times, and it drifted up to 0.79 s from the heard onsets ("buyers" 3.26 s against 2.87 s). The picture, the visemes and the captions follow film.json. After EVERY prep, compare `video_kit.py timing --film film.json` against `room/voice_timing.json` `words` (placed at each plan line's start) and re-time film.json's words where they drift, before any still or render.
- Every line needs `take + 0.30 s` before the next line's start, and the last line needs `take + 0.30 s + 1.0 s` (about 1.3 s) before the film's end, or `voice` refuses "line N needs Xs, its scene gives Ys" (deck_reel film mode: each scene ends at the next start, the last at length minus 1.0 s). L1 also wants the last shot to end at most 2.0 s after the last word, so plan a tail of 1.3 to 2.0 s.

### Other scripts

- `python3 scripts/motion_check.py VIDEO [--kind film] [--sheet SHEET.jpg] [--no-record]`. `--sheet` takes a file path (default `<video>.sheet.jpg` when left out); a bare `--sheet` is an argparse error. Exit 0 pass, 1 fail, 2 unreadable.
- `python3 scripts/sound_check.py VIDEO [--voice STEM] [--narration N.json] [--voice-only] [--no-record]`.
- `python3 scripts/geo_check.py plot --projection '<json>' --place Kenai [--place ...]`, and `geo_check.py check map.json`.
- `python3 scripts/pinterest_pins.py compose --hero pin_art.png --title "..." [--number N] [--number-label L] [--kicker K] [--crop x0,y0,x1,y1] --out pin.jpg`.
- `python3 scripts/pinterest_route.py <edition>` gives the pin's link and board.

---

## 2. director_room

Rounds run in this order. brief, beats, voice, plan, animatic, room, render, cut, passed. Each submit refuses outside its round.

Constants. BAR 85. Round cap 3 for velocity and the deck Reel (`ROUND_CAPS`). DEBATE_CAP 3. REVOICE_CAP 2. PREFLIGHT_TRIES 3. `ROOM_HOURS["velocity"] = 3.0` sets `deadline_utc` at init. Past the deadline the cap drops to the current review round (at least 1). Once review has spent ten percent of the run (or the deck flow critic's reserve applies, three points under), the cap drops to the current review round but never under the lane floor, 2 for velocity, so `status` prints `round_cap 2` (December 29th, velocity-1 and -3). Read `round_cap` from `status`, never from this line. PACE_WPM 160 to 185. VELOCITY_MAX_S 35.0.

### init

Creates the room, sets lane, round `brief`, and the deadline.

### submit brief

Required. `proposition` (exactly one sentence), `viewer`, `payoff_frame`, `target_runtime_s` (15 to 60), `claims` (each `{id, text, source_url, quote}`), `fact_check {by, signed: [claim ids], open_flags}`.

- Every claim id must be in `fact_check.signed`.
- `open_flags` must be empty.
- `fact_check.by` must differ from `brief.producer`.
- `mandatories` is shown in the next text and self-test but not checked.

Writes brief.json, moves to beats.

### submit beats

- 5 to 8 beats. Each has a one-sentence `summary`, a non-empty `traces_to`, and, for every beat but the last, `link_to_next` in BUT, THEREFORE or AND THEN.
- No two AND THEN in a row. More than half AND THEN is D9.
- `payoff_frame` is required.

### submit voice

Inputs are narration.json, the takes result.json and optional whisper words.

- `reel_voice.lint` and `opener_problems` on the lines (section 3).
- Velocity. `fact_check.by` must not be empty, `director` or `producer`, and `fact_check.lines_sha256` must equal `scene_plan.sha_of(lines)`. `fact_check.open_flags` must be empty. A changed line needs a new signature.
- `hook_options` has 3 or more entries and `lines[0]` is one of them.
- `lock_voice` must succeed (section 5).
- A11. `wpm = 60 * words / (length_s - lead_s)` must be 160 to 185. Re-voice, never time-stretch.
- `length_s` at most `target_runtime_s * 1.3`.
- Velocity. L3 `length_s <= 35`, and `reel_voice.film_problems` with word times.
- When no re-voice is left (`can_revoice` false), the soft errors A11, L3 and H3 are dropped and the voice locks over budget.

Writes narration.json, takes_result.json, voice_timing.json, records the voice sha, moves to plan.

`lines_sha256` one-liner.

```
python3 -c "import json,sys;sys.path.insert(0,'scripts');import scene_plan;print(scene_plan.sha_of(json.load(open('out/velocity/E/narration.json'))['lines']))"
```

`sha_of` is sha256 of `json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`.

### submit plan

Allowed in round plan, room, render or cut. Runs `scene_plan.validate` against the room's voice_timing.json (its voice sha must match the locked voice). Writes `notes/plan_validate.json`. Any hard fail refuses. On success writes `room/scene_plan.json` and records `plan_sha`. From plan, render or cut it moves to animatic and resets the debate. From room it stays in room, and the changed plan then needs a new animatic.

### submit animatic

- One animatic per plan sha (`this plan's animatic is already measured` otherwise).
- Sound check (with `--stem` if given) and motion check failures refuse.
- Duration within 0.5 s of `plan.length_s`.
- Velocity. `film_preflight.check(plan, timing, narration, video, claims)` must pass, with claims built from the brief's claims as `{value: text, verbatim: quote}`. After 3 preflight refusals the room takes the film anyway.

Writes animatic.json, moves to room.

- An animatic is always the WHOLE film: render every frame of the plan's `length_s` (a partial or sampled render fails the 0.5 s duration rule) and run sound and motion on it yourself before you submit.
- The first animatic the room accepts for a plan sha is the one it keeps. A second render of the same plan, even a repaired one, is refused ("already measured"), and room/animatic.json keeps the first sha (December 29th: the deck Reel's overflowing-tag animatic stayed on record). Check full-size stills of the animatic before you submit it, or change the plan (its sha) to measure again.

### notes (reviewers write them, for reference)

The file is `{"agent": "<role>", "premortem": "...", "notes": [...]}`: `agent` and `premortem` sit at the top of the file beside `notes`, never inside a note (December 31st: briefs that put them in each note got the fact-checker's file refused twice, "each reviewer writes a premortem first"). Since then, when every note carries the same `premortem` and `agent` and the file has none, the room lifts them to the file, and notes that disagree are refused with the file shape printed. Each note has `id`, `rubric`, `where`, `evidence` and `note`. A note's `rubric` must be one id the room knows, or the whole file is refused: a playbook id (a letter H, S, P, C, M, R, A, T, L or D and its number, such as H2, P4, T4, D2), FACT, LAW<n>, HOUSE, or a rubric key from the table below (hook_test, pace_pause...). "detector 2" is read as D2 and "P2 (clarity)" as P2; a word such as "clarity" or a critic's own numbering (c2, c14) is refused. The fact-checker's notes must each carry `rubric: "FACT"`, or the file is refused ("the fact checker's notes are FACT flags only"). On the first look, if every reviewer returns zero notes, the critics rerun with `strict: true` (suspicious agreement).

### submit debate (you write it as director)

```json
{"moderator": "...", "director": "...",
 "merged": [{"note_ids": ["critic-craft:n1"], "response": "accept", "change": "..."},
            {"note_ids": ["naive-viewer:n2"], "response": "reject", "reason": "..."},
            {"note_ids": ["critic-swipe:n3"], "response": "counter", "change": "..."}],
 "dropped": [{"note_id": "role:id", "why": "..."}],
 "decision_log": "..."}
```

- moderator and director must differ. A later look with no notes needs only `director`.
- Every note is answered in `merged` or `dropped`. `reject` needs `reason`, `accept` and `counter` need `change`.
- FACT notes cannot be rejected or dropped. `decision_log` is required.
- When the debate says the plan changes (`needs_replan`), submit the changed plan, then its animatic, before the score.
- An accepted or countered note always needs a changed plan before `submit score` (2026-12-27): the room refuses the score with "the director accepted notes; resubmit the changed plan (submit plan) before the judge scores", an unchanged plan resubmitted does not clear it (same `plan_sha`), and `submit animatic` on an unchanged plan says the animatic is already measured. Write the accepted change into scene_plan.json (a shot, a plan note, the music credit text) so its sha moves, then `submit plan` and `submit animatic`.

### submit score

The judge is not the director or the moderator. Every rubric item is `{pass: bool, evidence}` (evidence required when false). Every hard-fail id is marked clear, fail or n/a. n/a is allowed only for RENDER_ONLY ids (A1 A3 M1 T1 T4 T5 D4) at the plan stage.

- Pass is no hard fail and total at least 85. It moves to render.
- Plateau release. No hard fail, and the score did not rise, or every lost point is upstream with no re-voice left. It sets `released_at_cap` and moves to render. Reaching the round cap does the same.
- Upstream failures escalate, and 3 debates escalate.

HARD ids. H1 H2 H3 S2 P1 P2 P4 P7 C1 C2 C4 M1 A1 A2 A3 A5 A7 A9 T1 T2 T4 T5 L1 D1 D2 D4 D9 FACT.

Where a failing id routes. FACT to brief. S1 to S5, D9, links_but_therefore, stake_line, one_fact_per_sentence, three_metaphors to beats. A11, A12, H4, pace_pause, hook_concrete_noun to voice. H2, A7 and every T id to retime. Other A ids, effects_count_reason and downbeats_real_ending to remix. Everything else to plan.

### Rubric (100 points)

| id | pts | id | pts | id | pts |
|---|---|---|---|---|---|
| hook_test | 8 | adds_beyond_words | 6 | lengths_vary_payoff_hold | 4 |
| hook_concrete_noun | 3 | no_static_line_over_3s | 4 | half_cuts_carry | 4 |
| hook_answered | 3 | one_signal_per_word | 3 | ambient_quarter | 4 |
| first_change_1_5s | 3 | pairs_mean | 4 | j_l_cuts | 3 |
| nothing_off_hook | 3 | sound_off_ease | 3 | effects_count_reason | 4 |
| links_but_therefore | 5 | verb_objective_obstacle | 5 | downbeats_real_ending | 3 |
| stake_line | 3 | entrances_fit | 3 | pace_pause | 3 |
| one_fact_per_sentence | 3 | recurring_job | 3 | loops_to_frame_0 | 3 |
| three_metaphors | 4 | moving_holds_one_focal | 4 | length_l3 | 2 |

### approved

Exits 0 only when round is render, cut or passed, the plan verdict passed or was released at cap, the plan sha and voice are unchanged since that verdict, and validate is still clean.

### revoice

Allowed from plan, animatic, room, render or cut. Needs `--why`, fewer than 2 re-voices so far, and Gemini budget left at least `--lines` (default every line). Archives the attempt and returns to the target round.

### cut

`cut EDITION VIDEO --score cut_score.json`.

- Sound check, motion check, duration within 0.5 s of the plan.
- Transcript match at least 0.9 (`reel_voice.match`, faster-whisper or the takes' heard text).
- `score.video_sha256` must equal the video's sha256. No score gives a JUDGE fix.
- Never run `cut` without the judge's score. Since December 30th (36965fa9d) a scoreless run spends no review round and its cut is never the one released at the cap, but it still adds a cut record and tells you nothing the checks below don't. On the December 29th run a scoreless check run spent a round (round_cap 2, so the next look was already the cap) and its unjudged cut, with a clipped card, outranked a judged 80-point cut. Run sound_check and motion_check yourself, hand the cut to the orchestrator, and let `cut` run once, with `--score`.
- `--voice-only V` also checks that music-free cut (sound with voice_only, motion, within 0.3 s of the length).
- `--square S` checks the square cut (sound, motion, within 0.3 s of the length) and records its verdict with the film's. Pass it on every velocity cut: LinkedIn, X and Telegram post the square cut and the helper refuses a file with no verdict of its own (December 16th, 2026).
- Passes, or at the round cap releases the best cut (fewest hard fails, then fewest fixes, then most points, then latest).
- Writes `<video>.room.json`. Exit 0 on pass or cap release.
- The producer never writes the judge's brief or score for the cut: the PreToolUse hook refuses it ("Only the video-judge writes a score or film_review.json, and only the orchestrator starts it"). Stop after the render, put the stills index, the cut paths and their sha256s and the exact `cut` command in handoff.md, and return. The orchestrator writes the cut brief and runs `cut` with the judge's file.

### Before the first cut: the render-only hard fails (2026-12-27)

T1, T4, T5, A1, A3, M1 and D4 are n/a at the plan and are scored for the first time on the cut, so the plan's 98 says nothing about them. On December 27th the deck Reel's plan scored 98 and its only cut carried two hard fails nobody had looked for, and at the round cap it shipped with both. Check these on full-size frames of the final render before you return it.

- T1 captions. kit.json `captions` must be `true` on every lane's film (it is the default, and the example in section 6 sets it). With `captions: false` no `caption_chunk` reaches the cut, the caption rect y 1130 to 1234 is empty on every frame, and the judge fails T1 for the whole narration. Look at a still in each line: the card is there, it matches the voice, the first card shows within 2 frames of the first word and the last runs to the last word, and no map label or prop sits under the rect.
- T4 text inside x 120 to 900, y 240 to 1248 on EVERY frame, moves included. A hold that is in bounds can still carry text out of them: the loop back to frame 0, an exit off the top, a card lifted to its next spot, a camera push. On December 27th the grant card's '2027, 5 P.M. EASTERN' line crossed above y 240 during the 34.8 to 35.4 s loop move (f1050). Any text that leaves the frame fades out before it crosses the safe line, or moves out sideways under a cut. Take stills inside every move (at least its middle frame and the last frame of the film), not only on the holds, and read each text box's top and side edges off them.
- The tag chip (`kit.tag`, default ILLUSTRATION) has 48 px letters on a plate at x 504 to 900, y 252 to 318, on every frame (it was 20 px letters until December 31st, when the judge hard-failed velocity-2's first cut on T5; tests/kit_tag_verify.py holds it). Keep other text out of that box. A component that draws its own tag sets `kit.tag` to `""` and draws its letters at 48 px or more.

---

## 3. narration.json

```json
{"lines": ["...", "..."],
 "hook_options": ["<line 1>", "<alt>", "<alt>"],
 "hook_who": "...", "hook_stake": "...",
 "pause_before_s": [0, 0, 0, 0.7],
 "fact_check": {"by": "<fact-checker agent>", "lines_sha256": "<sha_of(lines)>", "open_flags": []},
 "voice": "Sulafat", "pronunciations": {}}
```

- `lines` are strings, one per spoken line, in order.
- `hook_options` has at least 3 entries, and `lines[0]` is one of them.
- `hook_who`, `hook_stake` are required by `--film`.
- `pause_before_s` is a list by line index or `{"<i>": seconds}`. Clamped 0 to 1.2. It only lengthens the 0.30 s gap. pace_pause needs at least 0.53 s before the last line.
- `voice` defaults to Sulafat. `pronunciations` add to the house pronunciation table. They sit outside `sha_of(lines)`, so a respelling can re-take one slow line without a new signature (December 31st, velocity-2: "framework": "FRAYM-wurk" took line 4 from 6.36 s to 6.08 s and cleared A11's 160 words a minute).
- Keep each signed line at 18 words or fewer with at most 2 number runs. `lint --film` fails a sentence over 18 words or with more than 2 number runs (the preflight's one_fact_per_sentence test, since December 31st). Run it before signing: after the signature the only fix is a new signature and a paid take (December 31st, velocity-3).
- A script that lists separate items (a year in review: chat, pilots, maintenance, cargo) fails D9 whatever the join words, and the fact-checker refuses a But or So that joins items the source lists separately. Tell one chain; the pick says it in its `Chain:` line (`velocity.py pick-check`).
- `fact_check` is required for velocity (section 2).

### lint (every lane)

- No `—`, `–`, `:` or `;`, no spaced ` - `, no `--`.
- No word "pattern" or "patterns".
- No "not X, it's Y" construction (NOT_X_ITS_Y).
- No follow or subscribe line ("follow" or "subscribe" with more, daily, every day, weekly, stories or updates).
- At most 30 words a line. At most 175 words in all.

### opener_problems

- Line 1 is not a question. It must not end with `?` or start with who, what, why, how, where or which.
- A hard number in the first 6 words of the opening, cut at the first sentence end. Spelled numbers count. An identifier after section, bill, HB and the like does not. A bare year counts only after in, by, since and similar, after a month, or at the very start. "one" does not count after no, any or every, or before "of".

### film_problems (with `--film` and at `submit voice`)

- More than 95 words fails L3.
- H3. Every content token (stopwords removed) of `hook_who` and of `hook_stake` must be spoken in the window. With timing, the window is words starting by `lead + 3.0` s (3.15 s). Without timing, it is the first 9 tokens.

Tokenizing. Lowercase, `%` becomes " percent", `$` dropped, commas inside digits dropped, ordinal suffixes stripped.

### Limits at the voice lock (velocity)

160 to 185 wpm over `length_s - 0.15`. `length_s` at most 35 and at most `target_runtime_s * 1.3`. Preflight `length_l3` wants 20 to 35 s.

---

## 4. film_preflight

Pass is `estimate >= 92` and no hard fail. The estimate starts from the RUBRIC points. These VIEWER_ONLY items always count as passing: hook_test, nothing_off_hook, adds_beyond_words, pairs_mean, sound_off_ease, verb_objective_obstacle, entrances_fit, recurring_job, half_cuts_carry (39 points). The 61 measured points below can lose at most 8.

| id | pts | Fails when |
|---|---|---|
| hook_concrete_noun | 3 | No number run in the first 6 words of line 1. |
| hook_answered | 3 | No visual event within 0.1 s of `hook_answered_at_s`. |
| first_change_1_5s | 3 | The plan's H8 fails (section 5). |
| links_but_therefore | 5 | An inner beat link is not BUT or THEREFORE, or the next beat's first line lacks its turn word in its first 5 words. BUT needs one of but, yet, still, instead, except, only, until, now. THEREFORE accepts so, therefore, that's why, which means, that means, now, then, because of that, as a result, and so, or a BUT word. |
| stake_line | 3 | Any H3 problem from `reel_voice.film_problems`. |
| one_fact_per_sentence | 3 | A sentence with more than 2 number runs or more than 18 words. |
| three_metaphors | 4 | `plan.key_idea_metaphors` (or `plan.metaphors`) has fewer than 3 candidates (a list, or a dict with `candidates`), and `notes` does not say "three ... ways/metaphors/pictures/options/candidates" or "weighed three". |
| no_static_line_over_3s | 4 | Any gap over 3 s (over 4 s after 10 s) between marks. Marks are 0, length, shot starts and visual events. |
| one_signal_per_word | 3 | Two visual events from different sources within 0.12 s. A shot's action and its characters are one source. Labels count only with `text_on_screen` and `at_s`. |
| moving_holds_one_focal | 4 | Same test as one_signal_per_word. |
| lengths_vary_payoff_hold | 4 | Any 10 s window (starting at 0, 5, 10, ...) with 3 or more shot starts has max duration under 2 times min, or no shot's `hold` contains "payoff". |
| ambient_quarter | 4 | R5 fails. |
| j_l_cuts | 3 | A shot whose `scene` or `framing` differs from the previous starts within 0.08 s of a line start with no word spoken within 0.05 s of the cut. Start the new picture under a word. |
| effects_count_reason | 4 | Effects (not ambience, ambient, room tone or bed) outside 4 to 8 per 45 s (scaled to length), any without `why`, or A5 or A7 fails. |
| downbeats_real_ending | 3 | No `music.downbeats`, under half the cuts within 2 frames of a beat or downbeat, no `real_ending: true` and no "real ending" in `music.ending`, or `edits_on_downbeats` not true. |
| pace_pause | 3 | Pace outside 160 to 185 wpm, or the gap before the last line under 0.53 s. |
| loops_to_frame_0 | 3 | L2 fails, or with `--animatic` the last and first frames differ by more than 28. |
| length_l3 | 2 | Length outside 20 to 35 s. |

Hard fails (any one fails the preflight).

- Every hard fail from `scene_plan.validate`, reported as `plan: ...`.
- M5. One composition holds more than 40 percent of the animatic (with `--animatic`).
- FACT. A number in `text_on_screen` that is neither spoken nor in claims. Claims file shape is `{"claims": [{"value", "verbatim", "claim"}]}`. twice, double and half count as 2, thrice and triple as 3. Only digits count as spoken: a line that says "five" does not clear a label "5" unless a claim carries the digit, so spell the number on screen (FIVE EM PROJECTS, not 5 EM PROJECTS; December 29th).
- T1. A caption card splits a number across two cards within a line.

---

## 5. scene_plan.json

Constants. LEAD 0.15 s, GAP 0.30 s, TOL 0.10 s, PEAK_HARD 0.5 s, PAUSE_MAX 1.2 s. One frame is 1/fps.

### lock_voice (what voice_timing.json holds)

Words are spread across each take by syllable weight (0.8 pause weight after `.!?`, 0.5 after `,;:`), or taken from `--words`. Line 1 starts at 0.15. Each line occupies `seconds` of its take. The next starts after 0.30 s, or after `pause_before_s[i]` when larger. Output `{kind: "voice_timing", version: 1, voice_sha256, locked_utc, voice, narration_sha256, pauses, takes_sha256, lead_s, gap_s, method, lines: [{index, text, start_s, end_s, take, seconds}], words: [{w, norm, start_s, end_s, line, i}], length_s}`. `length_s` is the last word's end.

### Schema

Fields are required unless marked optional. An empty string counts as missing. An empty list is fine.

Plan. `film_id`, `edition`, `fps` (24 or more), `proposition`, `payoff_frame`, `hook_question`, `hook_answered_at_s`, `voice {sha256 (64 hex), optional timing, lead_s, gap_s}`, `stake {words, on_screen_s, shot_id}`, `protagonist {cast_id, named_in_line, objective, obstacle}`, `cast [{cast_id, role, named_in_line, named_words}]`, `beats`, `music`, `ending {last_line_id, loops_to_frame_0}`, `length_s` (above 0). Optional `planned_utc`, `notes`, plus `key_idea_metaphors` read by the preflight.

Beat. `beat_id`, `summary`, `link_to_next` (string or null), `lines`.

Music. `track_id`, `in_at_frame` (int, must be 0), `ending`, `edits_on_downbeats` (bool). Optional `bpm`, `skip_s`, `real_ending`, `title`, `beats`, `downbeats`. Let `video_kit.py music` write it.

Line. `line_id`, `text`, `start_s`, `end_s`, `accent_word`, `accent_word_s`, `claim_ids` (strings), `shots` (at least 1).

Shot. `shot_id`, `start_s`, `duration_s` (above 0), `purpose`, `what_the_viewer_sees`, `what_it_adds_beyond_the_words`, `action {who, verb, peak_s, peak_word}`, `characters`, `props_and_labels`, `camera`, `carry_into_next_cut`, `transition`, `sound`, `caption_chunk`. Optional `framing`, `scene`, `hold`, `removed_and_why`, `ambient`.

Character. `cast_id`, `acts_on_words`, `verb`, `peak_s`, `objective`, `obstacle`, `entrance` (E1 to E6). Optional `pose_card_meaning`, `entrance_why`, `eyeline`, `pose_swaps [{at_s, on_word, pose}]`.

Prop or label. `id`, `carries_words`. Optional `text_on_screen`, `at_s`.

Camera. `angle` (wide, medium, close, insert, reverse, overhead, pov), `move`, `motivated_by`. Optional `easing`, `peak_s`.

Sound. `type`, `what`, `at_s`, `why`. Optional `duration_s`, `kind`, `gain_db`.

### validate, hard rules

- LAW1. `voice.sha256` equals the locked voice sha. `planned_utc`, if given, is not earlier than `locked_utc`.
- P1. Each line's tokens are the next voice words in order. Line `start_s` and `end_s` within 0.10 of its words. Unique line ids. No voice word left over. Every line has a shot. Shots tile end to end within 0.05 s with unique ids. A shot starts within `[first word of its line - 0.6, last word end)`. The last shot ends at `length_s` within 0.05.
- P2. The accent word's first token is in the line and `accent_word_s` is within 0.10 of it. `action.peak_s` is inside the shot (one frame slack). `peak_word`'s first token is spoken under the shot (0.25 s pad) and within 0.5 s of `peak_s` (over 0.3 is a note). A shot holding `accent_word_s` has its action peak within 0.5 of it.
- PURPOSE. `purpose` has at least 4 tokens.
- P5. `what_it_adds_beyond_the_words` has a non-stop token absent from the line text.
- C1. `action.verb` is not banned. Banned verbs are appear(s), is/are/was/were/being/gets shown, shown, stand(s/ing), slide in/on/across/into, is/are present, idle(s). SLIDESHOW fails when `who` is a whole image (camera, frame, image, picture, background, backdrop, scene, slide, shot, whole X, everything, canvas, still, photo) or the verb is a whole-image move (slide, zoom, pan, push in, pull back or out, drift, ken burns, scale, fade, pose swap, swaps, crossfade).
- R4. No three shots in a row with the same `camera.angle`.
- M1. `easing` "linear" on a camera, character or label.
- M4. `camera.motivated_by` required.
- C4. No timer keys anywhere in a shot (then_at, at_fraction, swap_at_fraction, swap_fraction, at_pct, pose_at, timer).
- C2. `cast_id` is in `plan.cast`. Its `named_in_line` is not after this line. Its `named_words` are spoken in that line. `acts_on_words` is spoken under the shot.
- C1 (characters). Verb not banned or whole-image. `objective` and `obstacle` present. `peak_s` inside the shot and within 0.5 s of its `acts_on_words`.
- C3. Entrance in E1 to E6 (not E1 and no `entrance_why` is a note). A character in the previous shot re-entering with E2, E4, E5 or E6 fails.
- C4 (pose swaps). `at_s` within 0.1 of `on_word` spoken under the shot (over 2 frames is a C5 note). More than 2 swaps is a C6 note.
- P4. A prop's `carries_words` is spoken in the line or under the shot.
- HOUSE. `text_on_screen` and `caption_chunk` have no dashes, no banned words and no voice-mode disclosure. Labels over 6 words are a T6 note.
- T2. `caption_chunk` at most 42 characters and at most 20 characters per second of shot.
- A7. An sfx needs `at_s` and `why` and lands within 2 frames of a visual event (shot start, action peak, camera peak, character peak, pose swap, label `at_s`). ambience, ambient, room tone and bed are exempt.
- A5. Two sfx overlapping while the voice speaks (default duration 0.4 s). A6 note aims for 4 to 8 per 45 s.
- H2. The first word by 0.3 s.
- A2. `music.in_at_frame` present and 0.
- A9. A `music.ending` that says "fade" without "real ending".
- H1. The first shot does not open on black, fade in, logo, title card, an empty backdrop, stage or scene, or "waiting for", has no fade transition, and its characters enter E1 or E3.
- H3. `stake.words` spoken and ending by 3.0 s. `stake.on_screen_s` at most 3.0. `stake.shot_id` names a shot starting before 3.0.
- S2. The last beat's link is END or empty. Inner links are BUT, THEREFORE or AND THEN. No two AND THEN in a row. More than half AND THEN is DETECTOR9.
- L1. `ending.last_line_id` is the last line. The last shot has no outro (end card, follow, subscribe, fade to black, logo card, like and follow, thanks for watching). It ends at most 2.0 s after the last word.
- R2. With 4 or more shots, the longest is at least 2 times the shortest.
- H8. A visual event in `(first shot start + half a frame, 1.5]`, or the first shot ends by 1.5 s with more shots after it.
- R5. Ambient shots at most 1 in 4. A shot is ambient when `ambient: true`, or it has no characters or props and its action `who` is sky, clouds, water, sea, snow, landscape, backdrop, mountains, trees, aurora, light, weather, wind, horizon, ambient or similar.
- L2. The last shot shares a cast id, a prop id, or a non-stop token between the first shot's sees and adds and `ending.loops_to_frame_0` plus the last shot's sees plus `carry_into_next_cut`.

Notes only. H4 generic hook (big news, breaking, here's what, you won't believe, did you know, let's talk). H5 `hook_answered_at_s` outside (3, length]. S1 beats outside 5 to 8. L3 length outside 20 to 60. R1 a shot over 3 s before 10 s, or over 4 s, without `hold`. R3 no hold. R7 one transition on more than 60 percent of 5 or more cuts. A8.

### video_kit.py music and snap

`music` (with `--lane`, required) sets `track_id`, `title` (rewritten on every pick; a `credit` written for an older track is dropped), `in_at_frame: 0`, `bpm`, `skip_s`, `real_ending`, `beats`, `downbeats`, and `ending` to "The track's real ending lands on the last frame." or a bed-to-last-frame text. It sets `edits_on_downbeats` false only if absent. With `--voice` it snaps. Snap moves each cut to a downbeat within 0.25 s, else a beat within 0.15 s, keeps every shot at least 0.5 s with its peaks inside, never adds a hard fail, and sets `edits_on_downbeats` true when on-beat cuts are at least half the cuts. Validate again after it.

- When the plan has `hook_answered_at_s`, `music` keys the track's drop on the answer with `--key-at`, and when that cut fades (`real_ending` false, an A9 hard fail) it picks again without `--key-at` and takes the real ending whenever it fits the length (since December 31st; velocity-2 that night: skip 136.0, real_ending true). Check `real_ending` in plan.music after `music`. Round snapped starts to whole frames; a `scene_plan.py snap` in place afterwards puts cuts back on unrounded beats and prep refuses "-1 frames".
- Shot starts that are not on a whole frame fail with "shots A and B leave 1 frames between them". A name declared twice in one custom file breaks the bundle for every edition on the shared engine, not only yours.

### TEST_TAKES

`scene_plan.py` carries a self-test voice. TEST_NARRATION is "Ninety thousand tons of salmon came aboard." and "A crew once counted it by hand." TEST_TAKES are 2.6 s and 2.0 s (a.wav, b.wav). `example(timing)` builds a valid 2-line, 4-shot plan from them. Use it as the reference for field shapes. `video-kit/sample/scene_plan.json` does not pass validate (angle "front", missing voice, stake, cast, edition, fps), so read it only for kit bindings.

---

## 6. The kit for custom shots

Frame 1080 x 1920 at 30 fps. Keep action and captions inside y 90 to 1270. Captions draw 64 px in the rect y 1130, height 104, cards at most 20 characters. The tag chip (`kit.tag`, default ILLUSTRATION, `""` hides it) has 48 px letters, x 504 to 900, y 252 to 318. The square cut takes the window y 70 to 1290.

### kit.json

```json
{"scenes": {"deck": {"set": "office", "set_args": {},
   "actors": [{"id": "d", "cast": "deckhand", "x": 380, "facing": 1, "speaks": false, "emotion": "worried"}],
   "props": [{"id": "n", "type": "counter", "x": 700, "y": 600, "args": {"to": 90000, "label": "TONS"}}],
   "events": [{"prop": "n", "act": "count", "at": {"line": "l1", "word": "tons"}},
              {"actor": "d", "gesture": "point", "at": {"line": "l1", "word": "salmon"}, "target": "prop:n.center"}]}},
 "shots": {"s1-a": {"scene": "deck", "subject": "actor:d.chest"},
           "s1-b": {"scene": "deck", "component": "V1Haul"}},
 "captions": true, "tag": "ILLUSTRATION",
 "grade": {"warmth": 0.07, "vignette": 0.5, "grain": 0.05, "bloom": 0.45}}
```

- `At` is `{line, word, occurrence?, offset_s?}` or `{s, offset_s?}`. `resolveAt` throws on a word the voice does not say. Never key to fractions or frame counts (`then_at`, `at_fraction`, `fraction`, `delay`, `stagger`, `at_frame`, `frac` throw).
- PropEvent `{prop, act, at, until?, args?}`. ActorEvent `{actor, gesture, at, hold_s?, target?, side?: near|far, to_x?}`.
- ActorSpec `{id, cast, x, y?, facing?: 1|-1, scale?, speaks?, emotion?, look_at?, from_s?, to_s?}`. PropSpec `{id, type, x, y, z?, scale?, args?}`.
- ShotKit `{scene?, angle?, subject?, camera?: CamKey[], match?, component?, events?}`. A shot's binding is `kit.shots[shot_id]`. `subject` and `target` are `prop:<id>[.<anchor>]` or `actor:<id>[.face|head|chest|hand|feet|medium]`.
- CamKey `{at?, framing?, subject?, dx?, dy?, zoom?, roll?, focus?, aperture?}`.
- Every shot must have a peak from its scene's events (scene events plus every `shots.*.events` of that scene) inside its cut frames, or the render throws "has nothing acting inside it". A custom shot counts too. `shot.scene` defaults to the first kit scene.
- Lens comes from the plan shot's `framing` (default medium). FRAMINGS zoom: extreme wide 0.8, wide 1.0, medium wide 1.35, medium 1.75, medium close 2.3, close 3.0, extreme close 4.2, insert 3.4, overhead 1.0.
- Render view comes from `kit.angle`, else `camera.angle`. `overhead` and `reverse` change the view, anything else is front. `kit.angle` "low" or "high" shifts the camera 170/zoom px. Plan `camera.angle` must stay in the validate enum.
- `camera.move` words drive the move. push, dolly in, creep. pull, reveal. truck, track, slide. crane up, crane down. pan. tilt up, tilt. arc, orbit. rack. Anything else drifts. slow, creep, drift and hold run the whole shot.
- Shots under 6 frames, gaps, the first shot not at frame 0, peaks outside shots, or frames off `length_s` by more than 1 throw.

### Set, cast, gestures

- Set `office` is the only set. `set_args` easel_x 740, easel_y0 610, easel_y1 1280, easel_w 500. Depth layers z 0.3, 0.8, 1, 1.32. Actors stand on z 1.
- Cast. `reader` (the recurring reader of the record), `deckhand` (marine work only), `official` (the agency that acts, no real likeness), `trainee` (the workforce), `engineer` (roads, bridges, sensors, field work, no office scenes). An unknown cast id or prop type throws.
- Emotions include neutral, worried, smug, angry.
- Gestures. point, reach, holdup, shrug, nod, turn, walk (`to_x`, 170 px/s), react, talk, present, tap, lean, headshake, look. Timing antic 4, strike 6, release 12, settle 10 frames.

### Props and acts

| type | args | acts (act args) | anchors |
|---|---|---|---|
| notice | ref, title, subtitle, rows[], wrap_row | cascade, highlight {row}, mark {row, tab}, stamp {x, y, rot, text, sub}, dim {except}, ripple {except}, open {row, text} | center, top, rowN, rowN.end, rowN.mid, slot. Width 440. |
| counter | to, from (default 1), digits, label | count | center |
| chip | text, fill | show | center, top |
| gauge | min, max, value, label | swing | center, top |
| map | w (default 420) | draw, pin {place, label?} | center |
| machine | color | run | center, top |
| clock | start_s, minute, hour, r | none | center, top |
| mug | color | none | center, top |

An act named for a type that lacks it is refused by the kit self-test. Overhead views need `args.overhead {x, y, rot, s}` on props.

### Maps

- The map prop draws Alaska with `AK_GEO_PATH` at scale `w / 1000`. Its origin is the top-left. Its height is `akHeight(w)` (box 1000 x 537.8).
- `draw` traces the coast with `EASE.inOut` and fills over its last 15 percent.
- Pins. Put each pin in the scene's own `events` (not `shots.*.events`, which geo_check does not resolve) as `{"prop": "<map id>", "act": "pin", "at": {...}, "args": {"place": "Kenai"}}`. `place` must be a name in `assets/geo/ak-gazetteer.json`. Never type lon or lat. `prep` fills lon, lat and `label` (the gazetteer name unless you set `label`). A typed point more than 6 km off is refused.
- A `chip` whose text is a gazetteer place in a scene with a map is refused. Use the pin's `label`.
- In a custom shot, place points with `akProject(lon, lat, {x, y, w})` from `../../lib/akgeo`, which returns screen px for a map drawn at `x, y` with width `w`. Take lon and lat from the gazetteer, never by hand or from `AK_TOWNS` (approximate). If the post shows a map, its `map` declaration for `geo_check` must reproduce akProject. For a map of width `w` at local origin, use `K = 1746.98335172788 * w / 1000` and

```json
{"projection": {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "center": [0, 50],
                "scale": K, "translate": [0.33899924254783337 * K, 0.3729431338859395 * K]},
 "labels": [{"place": "Kenai", "text": "KENAI", "x": 0, "y": 0}]}
```

with each label's x and y in the map's local px (screen minus the map's x, y). `geo_check.py plot --projection '<json>' --place Kenai` prints the exact point. A label is off when more than 6 km and more than 4 px away. An area place's label must sit inside the area.

### Custom shot components

- Name `V<n><Name>.tsx` (your edition's number), default export a React component. Keep them in your own folder and run `video_kit.py install --engine <clone>/video-engine --custom <your dir>`. Install keeps every other edition's custom files and registers each `.tsx` by its file stem. Bind with `"component": "V1Haul"` in `kit.shots[shot_id]`. An unknown name throws.
- Props passed: `{film: FilmData, shot: NShot, frame, cam: Cam, scene: RScene}`. `frame` is the film frame. `shot` has `shot_id, line_id, from, dur, framing, angle, move, transition, plan, kit, scene, peak`. The grade, tag and captions are drawn over your component.
- Installed path is `<engine>/src/kit/custom/`, so import `../core`, `../World`, `../props/props`, `../Puppet`, `../rig`, and `../../lib/akgeo`, `../../lib/lighting`.
- Useful exports. core: `FPS, W, H, clamp, clamp01, lerp, h01, seedOf, bezier, EASE {standard, decel, accel, inOut}, settle, sec, wordTime, resolveAt, toScreen, framingOf, FRAMINGS, CAM0`. World: `World, CAST, BASE, resolveScene, propCtx, propPoint, actorAt, target, depthOf, mirrorX, screenOf`, type `RScene`. props: `PROPS, PROP_ACTS, actProgress, actsOf, SERIF, MONO`. Puppet: `Puppet, INK`.
- The shot still needs a kit scene event peaking inside it, and its plan shot still passes every validate rule.

Minimal shot, built only from those exports.

```tsx
import React from 'react';
import {EASE, H, W, clamp01, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V1Haul: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const hit = resolveAt({line: shot.line_id, word: 'tons'}, film.timing);
  const k = EASE.standard(clamp01((frame - hit) / sec(0.4)));
  return (
    <>
      <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={140} y={700} width={800 * k} height={12} fill="#c0392b" />
      </svg>
    </>
  );
};
export default V1Haul;
```

---

## 7. Sound, motion and Pinterest

### motion_check (every Reel judged as film, version 3)

Samples 2 fps at 96 px. Fails when any holds.

- Fewer than 3 compositions held at least 1.5 s.
- One composition over 50 percent of the video. The preflight's M5 is stricter at 40 percent on the animatic.
- Median live motion (after pan and zoom removal) under 4 percent.
- First frame black (mean under 14 and std under 6).
- Under 2 percent of the frame moving in the first second.
- Median live motion over the first 3 s under 3 percent. A cut counts as change. A static band of text over a gentle push reads about 2.7 percent and fails (December 31st, deck Reel animatic a2); a stronger push and moving particles cleared it.

Writes `<video>.sheet.jpg` and records into `<video>.checks.json`.

### sound_check

- Integrated loudness -16 LUFS for a narrated video, -14 with no narration, plus or minus 1 LU. True peak at most -1 dBTP.
- First second at least -30 LUFS (skipped for voice-only), so music starts at frame 0.
- No silence (momentary under -40 LUFS) longer than 1.2 s, except in the last 2.5 s.
- The music bed in the last 20 percent at most 6 dB over the bed in the first 80 percent.
- With `--voice` stem. The stem must match the mix, and the voice sits 21 to 26 dB over the music while it speaks (deck_reel.py aims for 23). Sound effects count as music while the voice speaks: at the default gain they can pull the mix under 21 (No.141 measured 20.5 dB at -18 and 22.4 dB at gain_db -26 on every sfx).
- With `--narration`. Narration words over voiced seconds is 1.3 to 4.2 words a second.
- No audio track fails outright.

`<video>.checks.json` clears a video only when its sha256 matches, both `sound_check` and `motion_check` verdicts are pass, motion `kind` is film with version at least 3, and the sound verdict was run on the full mix (not voice-only).

### sfx

`sfx_kit` kinds are whoosh, hit, stamp, tick, pop, chime, rumble, drop, riser, paper, beep, splash. The kind is guessed from `what` (default pop) unless the sound entry sets `kind`. Level -18 dB, override with `gain_db`. ambience, ambient, room tone and bed entries are skipped by the mixer.

### Pinterest pin

`pinterest_pins.py compose` writes a 1000 x 1500 JPEG (quality 90) from a wordless `pin_art.png`. It refuses when any holds.

- Title empty or over 70 characters.
- `—`, `–`, `;` or `:` in the title, number, number label or kicker.
- Title does not fit 3 lines at 58 px or larger (sizes 88 down to 58).
- Number does not fit at 120 px or larger (230 down to 120).
- Number label wraps past two lines.
- Words take more than 62 percent of the pin.
- Title contrast over the art under 7:1.
- Title under 30 px when the feed shows the pin 564 wide.
- `--crop` is not four fractions.

Side margins 64 px. The bottom 110 px holds only the alaskaaihq.com mark. Pins carry no music.

# Deck Reel room 2026-12-26 (lane deck), handoff after the SCRIPT stage

## Done and locked
- `out/2026-12-26/room/brief.json`, submitted and signed (claims C10, C11, C12, C13, C20, C22; fact_check.by = Phase 3 claims fact-checker). 10 mandatories, frame-0 motion first.
- `out/2026-12-26/room/beats.json`, 6 beats (BUT, THEREFORE, THEREFORE, BUT, THEREFORE), submitted. Room round is now `voice`.
- `out/2026-12-26/narration.json`, 6 lines, 88 words (14 to 16 a line), `pause_before_s` 0.7 on the last line, hook_who "active drilling rigs", hook_stake "rigs audited" (both inside the first 9 tokens), 3 hook_options, pronunciations OCS "O C S" (plus SEMS, BSEE, ANCSA, which are not said). `reel_voice.py --lint out/2026-12-26/narration.json --film` prints `clean, 88 words`.
- Not yet signed: no `fact_check` key in narration.json.

Lines as written:
1. Twenty seven percent of active drilling rigs were audited in three years, Interior says. (C20)
2. But fifty percent of the rigs had never been audited at all, the rule says. (C20)
3. Now the proposed rule would require operators to assess their operational technology cybersecurity risk. (C10, C12)
4. So the hardware and software that control platform equipment come under it, none of it AI. (C12, C13)
5. Still, Alaska appears in one audit clause for exploratory drilling on the Arctic OCS. (C22)
6. So comments go to the Marine Minerals Administration by February twenty second, twenty twenty seven. (C11)

## Next step (from `director_room.py status 2026-12-26`)
The orchestrator's fact-checker signs narration.json (`fact_check: {by, lines_sha256, open_flags: []}`). Then a NEW build producer voices it ONCE (`deck_reel.py --film x --measure --copy out/2026-12-26/copy.json --out x`) and runs `submit 2026-12-26 voice narration.json result.json`.

## Open notes for the fact-checker and the build producer
- Line 1 says "were audited" for C20's "had received a SEMS audit" (matches the copy cover "audited in three years"). No year on either share. 23 never named.
- Line 4 says "control" for C12's "monitor and control"; "come under it" rests on C13 (OT hardware and software inside the integrity program). This is the one "not AI" statement.
- Line 5 says "appears in one audit clause", not "only": C23 (ANCSA consultation) is also in the rule but is not in the film.
- Line 6: comments go to MMA per C11's verbatim. The docket on screen is MMA-2026-0174; the date on screen "February 22nd, 2027".
- Pace: 88 words. At Sulafat's about 159 wpm plus gaps this lands about 33 to 35 s; VELOCITY_MAX_S is 35 and the lock needs 160 to 185 wpm, so ask for 170 or more. If the measure runs long, cut "at all" from line 2 (still 13 words) before anything else.
- Frame 0 must already move: annunciator windows lighting, 27 gold, then the oxide half as line 1 lands (mandatories, item 1). No rig, platform or labeled place as the subject.

## Gemini takes
0 spent of 18 for this post (reel_voice.spent = (0, 0)). None spent in this stage.

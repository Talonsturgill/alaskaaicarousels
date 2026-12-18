# handoff: 2026-12-17-velocity-1 (governor-data-center-regulation), SCRIPT stage done

## Done and locked
- Room initialized (lane velocity). `brief.json` submitted and accepted (claims C04 C05 C07 C09 C10 C11 C12 C01 C02, fact_check by fact-checker). `beats.json` submitted and accepted (6 beats, THEREFORE/BUT alternating). Room round is now `voice`.
- `narration.json` written: 6 lines, 94 words (15/14/17/17/16/15), hook_who "Alaska's governor", hook_stake "data centers" (spoken by word 9), pause_before_s 0.7 on the last line, 3 hook_options. `reel_voice.py --lint ... --film` prints `clean, 94 words`.
- `copy.json` written (document_title, deck_summary_line).
- NOT yet signed: narration.json has no `fact_check` block. The orchestrator's fact-checker adds `fact_check {by, lines_sha256, open_flags: []}` over these exact lines.

## Lines as written (claim ids)
1. December 15th, Alaska's governor was asked about data centers and AI, the Juneau Independent reported. (C04, C05)
2. So he said he's very interested in legislation regulating data center development in Alaska. (C07)
3. But whether it comes from the Legislature or his administration, he said, is still to be determined. (C07)
4. So an executive order meanwhile would need a conversation with the Department of Natural Resources, he said. (C09)
5. Yet he pointed to a proposed five hundred million dollar data center on the North Slope. (C10)
6. So he hopes public and industry voices converge in the session that opens January 19th. (C12, C01)

## Next step (`director_room.py status` prints)
Fact-checker signs the exact lines, then the build producer voices ONCE with Sulafat (`deck_reel.py --film x --measure --copy out/velocity/2026-12-17-velocity-1/copy.json --out x`) and runs `submit 2026-12-17-velocity-1 voice narration.json result.json`.

## Open notes
- H3 timing: "data centers" are words 8 and 9 of line 1, about 2.7 to 3.0 s with lead; should clear the 3.15 s window at 160+ wpm. If the lock refuses H3, move "data centers" earlier in line 1 (one re-voice of line 1 only).
- Left out on purpose (caption writer may use only with attribution): C06 moratorium (outlet's characterization), C08 a couple of legislators, C13 donations from employees of a California-based AI company (Juneau Independent), C14 subhead "AI regulation". Killed: "where and how data centers get built", governor proposing to regulate AI, any governor statement or transcript, the publish timestamp, $500 million as a fact about the project.
- No power claim exists in claims.json; the brief's viewer line mentions power as a stake only. Do not put power bills on screen or in voice.
- No AIDEA, budget or OIT anywhere (velocity-2 and velocity-3 own them).
- Picture ideas (pick.md): governor at a podium answering reporters, a bill labelled "data center regulation" between a Legislature desk and the administration stamped "TBD", a DNR door for the executive order, a North Slope map pin (gazetteer) with "$500 million, proposed" attributed, a calendar to January 19th.

## Gemini takes
Spent for this post 0 of 18; run 13 of 60. No take used in this stage.

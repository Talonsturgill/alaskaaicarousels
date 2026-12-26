# Handoff: 2026-12-25-velocity-1 (DMV at-home test, Amendment One UPDATE), SCRIPT stage done

## Done and locked
- Brief signed (round brief): `out/2026-12-25-velocity-1/room/brief.json` (input `brief_in.json`), claims C01 C03 C04 C06 C07 C10 C14 C15, fact_check by fact-checker, target_runtime_s 32.
- Beats broken (6 beats, BUT/THEREFORE): `out/2026-12-25-velocity-1/room/beats.json` (input `beats_in.json`).
- Narration: `out/velocity/2026-12-25-velocity-1/narration.json`, 6 lines, 94 words, lint `--film` clean, pause_before_s 0.7 on the last line, hook_who "Alaskans testing at home", hook_stake "fail", pronunciations {"DMV": "D M V"}. fact_check left blank for the fact-checker.
- Copy: `out/velocity/2026-12-25-velocity-1/copy.json` (document_title "The Second Flag", deck_summary_line).

Lines as written:
1. Two violations and Alaskans testing at home fail the DMV test, the state wrote December 23rd. (C04, C01)
2. Yet the state wrote that the watching is more AI recorded versus a human person. (C06)
3. So a photo is taken every twenty five to thirty seconds while you answer the questions. (C03)
4. Still, in this update the state says a person can review why you were disqualified. (C07)
5. Now the state counts nine thousand six hundred forty five online tests in twenty twenty six. (C10)
6. So the next step is January 4th, 2027, when bids to run these tests are due. (C14)

## Next step (director_room.py status)
Round `voice`. The orchestrator's fact-checker signs narration.json (`fact_check: {by, lines_sha256}`). Then a NEW build producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`), `submit voice`, then steps 3 onward with the engine at `/home/user/velocity-worktree/out/velocity/engine`.

## Open notes
- Build: visual idea from pick.md, one test session as a strip of frames (photo every 25 to 30 s), a warning flag on the first, a red second flag on the second (automatic failure), then the dotted human review loop on line 4 ("can", a possible review, never drawn as reviewing every flag). Payoff hold on a January 4th, 2027 bid deadline card. On-screen 9,645 must read "in 2026", never "all of 2026".
- Never draw or write face matching, facial recognition or a face scan box; the state's words are "AI assisted monitoring photos" (C02) and "static images" (C07 notes). Mouse leaving the screen (C05) is a monitored parameter only, not a violation.
- The 25 to 30 second photo is the state's description of the current process (Q40).
- Caption writer: say it is an update of December 18th's "The Blank Row" (8,939 tests in 2025 then). "can review", never will/must. No accuracy figure quoted to the state (at most "the amendment sets no accuracy figure for the monitoring"). "Confidence level report" is the bidder's wording (state said yes). Killed: legacy data contents, one-hour results, KBA, infraction counts. Old deadline December 29th. story_guard override is OWED before publish (command in pick.md).
- Line 1 says the state "wrote" (written answers in Amendment One); never attribute to a named official.

## Gemini takes left
0 of 18 spent for this post, 0 of 60 for the run (reel_voice.spent -> (0, 0)).

## Fact-check applied (phase runner, 2026-12-26T07:20Z): SIGNED, build stage next
- Signed as written by the fact-checker (no replacements, no copy fixes). claims_per_line added from the sign-off.
- narration.json fact_check {by: fact-checker, lines_sha256: bd04ba3a040b2e5397903e4fe2e8c5af159f5ae21be1490e88c5c1306b39056d} (scene_plan.sha_of(lines)), open_flags []. Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_script_signoff.json
- Signed lines (these supersede 'Lines as written' above):
1. Two violations and Alaskans testing at home fail the DMV test, the state wrote December 23rd. (C04 C01)
2. Yet the state wrote that the watching is more AI recorded versus a human person. (C06)
3. So a photo is taken every twenty five to thirty seconds while you answer the questions. (C03)
4. Still, in this update the state says a person can review why you were disqualified. (C07)
5. Now the state counts nine thousand six hundred forty five online tests in twenty twenty six. (C10)
6. So the next step is January 4th, 2027, when bids to run these tests are due. (C14 C16)
- Next: a NEW build producer, step 3 (voice once, submit voice). Room deadline 2026-12-26T10:10:30Z. Gemini 0 of 18 spent.

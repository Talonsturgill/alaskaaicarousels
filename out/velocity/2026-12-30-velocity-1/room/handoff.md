# handoff: 2026-12-30-velocity-1, SCRIPT stage done (worktree /home/user/velocity-worktree)

## Done and locked
- Room: out/2026-12-30-velocity-1/room/ (init --lane velocity; brief signed, 6 claims S02-C01..C06; beats broken, 6 beats BUT/THEREFORE/THEREFORE/BUT/THEREFORE). Files: brief.json, beats.json, state.json.
- Script: out/velocity/2026-12-30-velocity-1/narration.json (6 lines, 93 words, 13 to 17 a line, pause_before_s 0.7 on the last line, hook_who "Alaska's", hook_stake "soil", 3 hook_options, voice Sulafat, voice_mode false). `reel_voice.py --lint ... --film` prints "clean, 93 words".
- copy.json beside it (document_title, deck_summary_line).

## Lines (claim per line)
1. Over three hundred eighty-five thousand soil readings, Alaska's and northwestern Canada's, now sit in one new dataset. (C02) [reworded after the script stage; hook_who "Alaska's", hook_stake "soil"; lint --film clean, 93 words]
2. But it took eighteen field teams, from two thousand five to two thousand twenty-four, to gather them. (C02, span from C02 notes / C01 title)
3. Now many of those readings line up in place and time with NASA radar flights overhead. (C03)
4. That's why the authors say it can calibrate and check airborne and satellite remote sensing algorithms. (C04, attributed)
5. Yet the authors say its use reaches past radar, to tuning Earth system models. (C05, attributed; "tuning" glosses parametrization)
6. So on December 30th, Scientific Data published it, open for anyone to read. (C01; "open for anyone to read" rests on the CC BY 4.0 license in C01 notes)

## Signed (2026-12-31 07:07Z)
- narration.json fact_check {by: fact-checker, lines_sha256: 5f6e20ab5937679e59c7a913d9350c983c16829f014ca70e96c0a07f59a514b8, open_flags: []}; sha_of(lines) matches. Lines 2 to 6 unchanged from the script stage. Any change to a line voids this and needs re-lint and re-sign.

## Next
- Then build producer, step 3: `deck_reel.py --film x --measure --copy out/velocity/2026-12-30-velocity-1/copy.json --out x`, then `director_room.py submit 2026-12-30-velocity-1 voice ...` (status `next` is the voice round).
- Engine clone ready: out/velocity/engine/video-engine (npm ci done).

## Open notes
- H3 lint uses the first 9 tokens; "eighty-five" splits into two, so who/stake had to sit in words 7 and 8, the script stage wrote "Alaska soil readings, and northwestern Canada's"; the signed line 1 is "soil readings, Alaska's and northwestern Canada's" (who and stake still inside the first 9 tokens, lint clean). Line 1 keeps "Over" (claim says over 385,000).
- Fact-checker judgment calls: line 6 "open for anyone to read" (CC BY in C01 notes), line 5 "tuning" for parametrization, line 3 "radar flights" for airborne SAR acquisitions. If any is refused, drop "open for anyone to read" first.
- Never: SMALTv2, AI/machine learning, Alaska author names, affiliation count. 61 authors (C06) not used in the voice.
- Picture ideas: field probe in tundra, radar plane track overhead, counter landing on 385,000, satellite algorithm check, publication stamp December 30th. Stake is land; who sentence in pick.md is framing only.

## Gemini takes
- Spent (post, run): (0, 0). 18 left for this post. No take spent in this stage.

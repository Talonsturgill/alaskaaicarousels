# handoff: 2026-12-31-velocity-3 (Alaska Airlines 2026 review), BUILD stage stopped on the pace (brief 4.6-3)

Room: out/2026-12-31-velocity-3/room/, round `voice`, nothing submitted this stage (status `next` still asks for the voice).

Done this stage (out/velocity/2026-12-31-velocity-3/):
- Signed narration.json (sha 683b6c8c...2fd7, matching `sha_of(lines)`, lint --film clean, 75 words) measured once with `deck_reel.py --film --measure`. Lines 1, 2, 5 came from the cache; lines 3 and 4 were paid (2 takes).
- takes_result.json rebuilt from the cache digests for the signed lines: 10e6215875e09cd9f26a, ba22570d3df69c66b460, 144c16961a3b66137abb, 6b0e7e62b6eb238829d6, 26473a5050cd632c13ba (all in .tmp/reel-voice). Seconds 5.28, 7.00, 5.64, 5.43, 4.39.
- beats.json summaries now match the signed lines word for word (beat 2 "Together ...", beat 3 "... on their iPads", beat 4 "The airline's ... also ... find"). Links are still BUT / THEREFORE / THEREFORE / BUT. The room's locked beats are untouched.
- links_but_therefore: three fact-checkers refused "But", "So", "Yet" and "Now" on lines 2 to 4 because the source lists these as separate items. We accept losing those 5 points. No false join goes back in.

Why it stopped: the pace. `scene_plan.py lock` on these takes gives length_s 29.39, so 60*75/29.24 = 153.9 wpm, under the room's 160 to 185 (A11). `submit voice` would refuse it. Per the brief, no re-voice: here is a proposal.
The cause: lines 1, 2 and 5 alone run at 158 wpm counting the gaps (48 words in 18.17 s), so lines 3 and 4 can't lift the film to 160 unless they are read faster than about 177 wpm. Lines 3 and 4 were read at 149 and 144 (words of 1.8 syllables each: "intelligence", "maintenance", "recurring"). The voice holds about 4.3 to 4.5 syllables a second, so the words need fewer syllables each, and the lines need more words to spread the fixed 1.5 s of gaps.

PROPOSAL (lines 1 and 5 unchanged and cached; 3 paid takes, 11 left for the post). Linted clean with --film, 81 words, sha_of(lines) 37fcb3565fad135cf6b9e23b14e073a4cdc1b3652c67b1b1f720ea034ea80ff6. Scratch copy (fact_check blank): /tmp/claude-0/-home-user-alaskaaicarousels/f7e24208-4972-52f0-8171-aca8c10a4c32/scratchpad/prop2/narration.json
2. The two airlines moved sixty nine point seven million pounds of cargo to, from and within Alaska. [C08; "Together," is cut, which also cuts the comma pause the voice put after it. "The two airlines" refers back to line 1, which names Alaska and Hawaiian, so it still credits both carriers.]
3. And since July, the pilots who fly for Alaska have had AI powered route intelligence on their iPads. [C03; "pilots who fly for Alaska" = "Alaska pilots", the airline's pilots network wide, never pilots in the state; "And" only adds, it claims no cause or contrast.]
4. And the crews who maintain its planes also use AI to find recurring aircraft issues sooner. [C04 C05; "its" = Alaska, the airline named in line 3; "crews who maintain its planes" = "maintenance teams"; no date, no sequence word.]
Estimate (4.3 to 4.43 syllables a second on the new lines, line 2 about 6.35 s): length about 29.5 to 29.9 s, 164 to 166 wpm. If the fact-checker refuses "crews who maintain its planes", the fallback for line 4 is "And the airline's maintenance teams also use AI to find recurring aircraft issues sooner." That comes out at about 160 to 161 wpm, too close to pay for, so only use it if the new line 3 measures fast.
pause_before_s stays 0.6 on line 5.

Next: the orchestrator's fact-checker signs the proposal (or a better one) in narration.json. Then a build producer re-measures (only lines 2 to 4 are paid), rebuilds takes_result.json from the digests (sha256 of "Sulafat\n" + reel_voice.prompt_for(line, {}), first 20 hex), checks the pace with `scene_plan.py lock ... --out <scratch>` BEFORE submitting, runs `director_room.py submit 2026-12-31-velocity-3 voice out/velocity/2026-12-31-velocity-3/narration.json out/velocity/2026-12-31-velocity-3/takes_result.json`, brings beats.json summaries into line, and goes on to plan, render and cut.
Screen rules still bind: never a percent for "nearly half", the chat never labelled AI, the chat never shown as Alaska-only, cargo always both airlines together, attribute to the airline, no fuel savings number, no hub or airfield named, no airline logo, livery or tail face.

Gemini takes: 7 spent for this post (11 left), 23 in the run (37 left).

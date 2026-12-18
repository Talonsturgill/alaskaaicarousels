# Brief: velocity-producer, SCRIPT stage (rewrite for pace), DECK REEL (lane deck), run 2026-12-17, edition 2026-12-17 (Carousel No.140, ciplink-unfunded-share)

You are the `velocity-producer` (/home/user/alaskaaicarousels/.claude/agents/velocity-producer.md is your method; do the SCRIPT stage only, narration step, then STOP). This is the nightly deck's Reel, not a velocity post: the room is lane deck, so leave `--lane velocity` off every command. Zero Gemini takes in this stage.

Why you exist: the second build producer voiced the signed lines and the room refused the voice, verbatim:
`REFUSED  A11: the takes read at 147 words a minute; the voice locks only at 160 to 185.`
The main session chose a denser re-signed script. You rewrite lines 2 to 5 so the COUNTED pace clears 160, the fact-checker re-signs, then a new build producer voices it.

Read (run every command from /home/user/alaskaaicarousels):
- out/2026-12-17/reel/handoff.md FIRST (the per-line measurements and why one-line rewording can't reach 160).
- out/2026-12-17/reel/narration.json (the signed lines), out/2026-12-17/reel/sign.json and sign2.json (claim ids and evidence per line), out/2026-12-17/reel/beats.json (the five submitted beats; keep one line per beat, same order, so the beats stay valid).
- out/2026-12-17/claims.json, only C44 C45 C47 C48 C49 C50 C51 C61 C78 and the "killed" list, which binds.
- knowledge/PRODUCER_KIT.md section 3 (`grep -n '^#'` it: `submit voice`, `opener_problems`, `film_problems`, the voice-lock limits) and knowledge/VELOCITY_FILM_CRAFT.md "The script".

The pace math (A11 = 60 x counted words / (length_s - 0.15), must be 160 to 185):
- Line 1 stays EXACTLY as signed, so its cached take is free: "Alaska's energy authority needs $142.3 million for the Cook Inlet power link." (13 counted words, 6.73 s, 116 wpm). hook_options[0], hook_who "Alaska's energy authority" and hook_stake "needs $142.3 million" stay as they are. The dollar figure is said ONCE, in line 1; no other line says a dollar amount.
- Gaps are fixed at about 1.6 s (0.3 x 3 plus the last line's 0.7). With line 1 as is, lines 2 to 5 together must carry about 60 to 80 counted words AND read near 190 to 200 wpm, the way line 2 read at 201. At 180 wpm no word count passes. So: four lines of 16 to 18 words each, total for the five lines 80 to 90 (95 is the L3 ceiling), each line one or two plain sentences of short, common, one or two syllable words.
- What read slow and must go: the comma list in line 5 (140 wpm), long Latinate words ("prequalification", "general obligation", "information"), stacked nouns, and commas generally. Short declarative sentences in the speaker's natural rhythm read fastest.
- Spelled dates count more words than digits but whisper writes digits, and the voice gate's match floor is 0.7 per line (L4 matched 0.78 with "December twenty second"). Prefer "December 22nd" and "2027" in digits unless the line's match stays safe; never spell a dollar number.

The same claims, nothing added, nothing dropped (each line keeps its claim ids from sign.json):
- Line 2 (BUT, C61 C78): the governor's December 15th capital budget list has two energy authority lines and none for the link. C61 only as that list's content, never a permanent absence.
- Line 3 (STILL, C51): the authority says it won't wait and aims to lock in cable factory capacity in 2027. An intention ("says", "aims"), never a fact.
- Line 4 (SO, C44 C45): cable suppliers and installers must answer the authority's call by December 22nd. It is a prequalification and request for information. Never "out to bid", "cable makers", "call for qualifications" or "bid". You may say it plainly (for example "answer the authority's first call for suppliers") only if C44/C45's verbatim supports the plain word; the fact-checker decides.
- Line 5 (NOW, C50): the options the authority lists, as plain prose with no comma list and the list kept OPEN ("include", "could", never "must" or "the only"): more state money, federal loans, and more bonds (its own bonds and general obligation bonds). Short sentences are fine. Keep pause_before_s 0.7 on this line.
- Keep the BUT / STILL / SO / NOW logic between lines. Never: any CIPLink link to data centers or AI, a "pair" of cables, a landfall town, a conference time, a derived percent, a stretch of water or part of the cable as "the unfunded part", anything in "killed". No dashes, colons or semicolons, no "gap", "matters" or "pattern", "can't" never "cannot", straight quotes, "December 22nd" style, no year 2026.

Write:
- out/2026-12-17/reel/narration.json: the new lines 2 to 5 (line 1 untouched), hook_options unchanged (lines[0] among them), voice Sulafat, pronunciations as needed. Move the current `fact_check` block into a new key `fact_check_superseded_2` with "why": "lines 2 to 5 rewritten for A11 pace, needs a fresh sign", and remove `fact_check` (leave `fact_check_superseded` as it is). Record the new `scene_plan.sha_of(lines)` in handoff.md for the signer.
- Lint until clean: `python3 scripts/reel_voice.py --lint out/2026-12-17/reel/narration.json --film`. Print the counted word count per line and the total.
- Do NOT touch out/2026-12-17/reel/copy.json, sign.json, sign2.json, result.json, the room files, out/2026-12-17/copy.json, copy_room/, or any Phase 7 art file. Do not submit anything to the room (it stays round voice, attempt 1, 2 re-voices left).

Budget: review is AT CAP (`run_cost review-room` 10.4 percent), room round_cap 1. Gemini spend is booked under tag "reel": `reel_voice.spent('reel')` = (8, 13), so 10 takes left for this post and 47 for the run. A rewrite of four lines costs four takes at the build; write it to pass the first time. Do NOT run scripts/voice_takes.py at any stage (it ignores the measure cache and paid 5 unused takes tonight).

STOP: rewrite out/2026-12-17/reel/handoff.md (keep its "Caption writer must not claim" section and the budget section; add the new lines with claim ids per line, the counted words per line and total, the new lines_sha256, your expected wpm reasoning, and a note for the build producer: voice once with `deck_reel.py --film x --measure --copy out/2026-12-17/reel/copy.json --out x`, build result.json from the .tmp/reel-voice cache, never voice_takes.py). End with at most ten lines naming your files. The orchestrator's fact-checker signs the lines next. Never voice, publish, commit, push or start agents.

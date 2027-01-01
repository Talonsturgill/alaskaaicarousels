# handoff: 2026-12-31-velocity-2, BUILD stage STOPPED at the voice gate (needs a new fact-checker signature)

## Done and locked
- narration.json lines match fact_check.lines_sha256 d77410aca49f3bcfd061aa9f192ed87772a8b5008fcce20823ffbc0b4fa353d8 (recomputed). Lint `clean, 92 words` with --film.
- beats.json (b1, b2, b4, b6 summaries, b1 traces_to) and copy.json deck_summary_line brought into line with the signed lines.
- narration.json pause_before_s on the last line set from 0.7 to 0.6. This field is outside the sha. It buys pace.
- All six signed lines voiced once (Sulafat). Takes are in .tmp/reel-voice (cached, free to reuse): 5.48, 5.38, 5.48, 6.36, 5.31, 4.97 s.
- voice_work/: measure.json, result.json (takes result for `submit voice`), words.json (faster-whisper base word times per line), and words.py (the script that rebuilds both from the cache: `python3 out/velocity/E/voice_work/words.py E <dir>`).
- `submit voice` NOT run. Room round is still `voice`, with 0 revoices used.

## Why it stopped (dry run of `scene_plan.py lock` plus `reel_voice.film_problems`, the same tests `submit voice` runs)
1. H3: "city" ends at 3.45 s (whisper) or 3.56 s (syllable), against 3.0 s. Its onset is 3.11 s. Gate text: `H3: hook_who "Kuskokwim River city" is not in the words said by 3 seconds (missing ['city']); move it into the hook`. The cause is line 1's comma after "pages". It holds a 0.42 s breath (0.86 to 1.28 s in the take).
2. A11 pace: 92 words over 34.74 s is 159.6 wpm (158.3 on syllable timing). The room locks only 160 to 185. With the 0.6 pause it is about 160.0, which is too thin to trust.
3. L3: 35.03 s on syllable timing. The limit is 35. It passes at 34.74 with the whisper words.
All three clear with one change to line 1. The voice gate allows no change to the lines without a new signature.

## Next
1. The orchestrator's fact-checker re-signs line 1. Proposal A, recommended. It is the signer's own fallback ("drop River, register hook_who Kuskokwim city") with the comma removed:
   "In ten pages a flood-threatened Kuskokwim city becomes a game built for browser play." (14 words, C05 C10 C08)
   Estimate: "city" ends about 2.9 s. 91 words over about 34.0 s is about 160.5 to 161 wpm.
   Proposal B keeps "River": "In ten pages a flood-threatened Kuskokwim River city becomes a browser game." (13 words). "city" ends about 3.0 s, which is borderline.
   After signing, set lines[0], hook_options[0] = lines[0], hook_who ("Kuskokwim city" for A), and fact_check.lines_sha256 to the new sha_of(lines).
2. Build producer: voice it (one paid take, line 1 only; lines 2 to 6 come from the cache). Then run `python3 out/velocity/2026-12-31-velocity-2/voice_work/words.py 2026-12-31-velocity-2 <dir>`. Whisper prints each line twice, and the script keeps the first copy. Check the H3, wpm and length dry run, then `submit voice narration.json result.json --words words.json` and continue with step 3.

## Open notes
- Never name or map a specific town. The source says only "a city on the Kuskokwim River". No game results. Name only the first two framework components. CARE appears only as a subject tag.
- "heard" mishears line 3 as "author's" (match 0.93). It's harmless.
- Gemini takes: 6 spent for this post, 11 for the run. 12 left for the post.

# handoff: 2026-12-17-velocity-1 (governor-data-center-regulation), BUILD stage STOPPED at the voice gate (H3)

## Done
- Voiced the signed lines once (Sulafat, gemini-3.1-flash-tts-preview): `deck_reel.py --film x --measure`, exit 0. Takes (cached, free to reuse) in `.tmp/reel-voice/`; seconds 6.35 / 5.47 / 5.10 / 5.21 / 4.98 / 5.55. Per-line reel_voice.match 0.93 / 1.0 / 1.0 / 1.0 / 0.81 / 1.0, whole 0.958 (line 1 heard "Juno", line 5 heard "$500 million": both above the 0.7 floor).
- `result.json` (takes result, voice_takes shape) and `whisper_words.json` (faster-whisper base.en word times per take; line 5 null because "$500" is one token, so it falls back to the syllable estimate).
- Locked length would be 34.46 s, 165 wpm, pause 0.7 before line 6: everything passes EXCEPT H3.

## Refusal (the gate is right; quoted for the sheet)
`director_room.py submit 2026-12-17-velocity-1 voice narration.json result.json --words whisper_words.json`:
  REFUSED  H3: hook_stake "data centers" is not in the words said by 3 seconds (missing ['centers']); move it into the hook
Measured: "data" starts 3.13 s, "centers" 3.37 s (lead 0.15 included; window ends 3.15 s). Every whisper model (base, base.en, small, small.en) puts "centers" at 3.37 to 3.47 s; the syllable estimate puts it at 3.62 s. The TTS holds about 1 s after "December 15th,".
Room is still in round `voice`, attempt 1, revoices 0. Nothing locked, no plan, no render.

## Changed line, NEEDS A FRESH SIGN before it is voiced (I did not voice it)
- `narration_proposed.json` = the signed narration with line 1 only changed, hook_options[0] set to it, fact_check removed:
  1. "December 15th, Alaska's governor addressed data centers and AI, the Juneau Independent reported." (C04, C05)
  "addressed" replaces "was asked about" (C05: "was also asked about his stance on data centers and AI"; C07 is his answer). Lint `--film` clean, 93 words. lines_sha256 to sign: 9bac7c289542bdaa6326b9584f25ee727fd73f3091777bb9c6dc86b1d175fab7.
  Estimated "centers" start about 3.0 s (saves about 0.35 s); still close. If the fact-checker prefers other words, keep "data centers" by word 6 and "Alaska's governor" by word 4.
- Lines 2 to 6 are unchanged and signed; their takes are cached (free). Re-voicing costs line 1 only (1 to 3 takes).

## Next step
Fact-checker signs narration_proposed.json's lines; the phase runner copies it over narration.json (drop `proposed_change`, add fact_check). Then a build producer reruns the measure (only line 1 is paid), rebuilds result.json and whisper_words.json the same way, and `submit 2026-12-17-velocity-1 voice narration.json result.json --words whisper_words.json`. `director_room.py status` still prints the voice-round next (write narration, sign, voice once, submit voice).

## Open notes (unchanged from the script stage, see handoff_script_stage.md)
- Never "January 19th" on screen or voice; a calendar shows January only. No AIDEA, budget, OIT, power bills, governor quote card, "AI data centers", or AI regulation by the governor. $500 million only as "proposed", attributed.
- Caption writer must not claim: the $500 million is the project's cost, the governor proposes to regulate AI, "where and how data centers get built", any date for the session beyond January.

## Gemini takes
Post 6 of 18 spent (12 left); run 31 of 60 spent (29 left).

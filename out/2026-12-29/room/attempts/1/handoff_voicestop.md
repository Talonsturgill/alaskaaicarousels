# Handoff, deck Reel No.148 (edition 2026-12-29, lane deck), BUILD stage STOPPED at the voice lock

## Status
Room `out/2026-12-29/room` is still at round `voice`. Nothing is planned or rendered. The voice does NOT lock:
`director_room.py submit 2026-12-29 voice out/2026-12-29/narration.json out/2026-12-29/room/takes_result_draft.json`
is refused with this text:

    REFUSED
      A11: the takes read at 155 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch

With whisper word times (`--words`) it reads 157. The fix the room will take is a script change, and that changes
words, so per the brief I STOPPED for the fact-checker.

## Done and locked
- `out/2026-12-29/narration.json`: lines unchanged, signed sha 4e4a41a0...5331 still matches, lint clean (91 words).
  Changes I made, none of them words: `pause_before_s[5]` 0.7 to 0.6 (still in 0.6 to 0.8), and
  `pronunciations: {"AI": "say the two letters, A I, crisply"}` (it made new takes of lines 4 and 5; keep it, or the
  cached takes below change).
- Takes, cached in `.tmp/reel-voice/` (re-measuring is free): 5.66, 5.02, 5.14, 6.31, 6.16, 5.08 s.
  `out/2026-12-29/room/takes_result_draft.json` is the result.json for `submit voice` (ok, Sulafat, six takes).
- H3 is fine: "buyers" starts at about 2.83 s (whisper) or 3.10 s (syllable estimate), both by 3.15.

## Why it misses, measured
- Gemini reads this script at about 2.6 words a second. Speech plus the room's gaps comes to about 35.0 s, and 160 wpm
  for 91 words needs 34.27 s or less. That means about 0.8 s less speech.
- More takes don't fix it. Line 4 came out at 6.35, 6.31 and 6.93 s on three takes (one with a guide asking for no
  breath, now reverted). Line 5 came out at 6.19 and 6.16 s. Rate depends on the pauses and syllables in the words, not on the take.
- Fewer words at the same rate leave wpm unchanged. The fix is fewer pauses or fewer syllables per word:
  - line 1: 0.42 s breath at "buyers," (drop the comma, or the comma after "percent")
  - line 4: 0.82 s breath at "intelligence," plus heavy words ("mentions", "artificial intelligence", "Aleutian")
  - line 5: the slowest line at 2.4 words a second ("artificial", "deployment", "monitoring")
  Lines 2 (3.2 words a second) and 6 (3.0) are already fast enough.

## Next step
1. The fact-checker re-words lines 1, 4 and/or 5 with the same claims (C03 C06 C01 C05 / C72 / C65 C69) and re-signs
   `fact_check.lines_sha256`. Keep 13 to 18 words a line and "buyers" by 3.15 s.
2. A build producer re-measures (`deck_reel.py --film x --measure --copy out/2026-12-29/copy.json --out x`; only
   changed lines cost takes), rebuilds takes_result_draft.json for the new lines (match `.tmp/reel-voice/*.json` by
   line text and seconds), runs `submit voice`, then does build steps 2 and 3 of brief 6-6.
`director_room.py status` next: "write narration.json ... voice it ONCE ... then `submit EDITION voice narration.json result.json`".

## Open notes
- voice_natural risk: whisper hears "Aleutian Islands" as "illusion islands" in every take of line 4, although
  PRONOUNCE already guides uh-LOO-shun. A re-word that keeps the name should go to the judge's ear.
- Whisper hears "billed" as "build" in line 1 (heard match 0.73). Captions must carry "BILLED".
- Plan notes from the script stage still stand (waterline open, boxed halibut H&G / sablefish round weight, rings payoff,
  loop to 1.65 percent, no "AI" on the price card, gazetteer places only).
- The script stage handoff is kept at `out/2026-12-29/room/handoff_script.md`.

## Gemini takes
9 of 18 used for this post (9 of 60 for the run). 9 left. A full re-voice of six lines costs 6.

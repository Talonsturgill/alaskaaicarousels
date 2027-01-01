# handoff: 2026-12-31-velocity-3 (Alaska Airlines 2026 review), SCRIPT stage done

Room: out/2026-12-31-velocity-3/room/, round `voice`. Brief signed (claims C01 C02 C03 C04 C05 C08, by fact-checker) and beats (5, BUT / THEREFORE / THEREFORE / BUT) submitted and locked.

Files in out/velocity/2026-12-31-velocity-3/:
- brief.json, beats.json (locked in the room).
- narration.json: 5 lines, 75 words, `reel_voice.py --lint --film` clean, opener_problems clean, pause_before_s last line 0.6, hook_options 3, hook_who "Alaska guest", hook_stake "nearly half of guest questions", claims_by_line one list per line. NOT yet signed: no fact_check block.
- copy.json: document_title, deck_summary_line.

Lines (sha_of(lines) = 332d4d4932de6c810b880b88333c48964316b12efcf52e4ecf8c5f8c8ac81934):
1. Nearly half of guest questions in Alaska and Hawaiian's web chat got resolved, the airline says. [C01 C02]
2. But together the two airlines moved sixty nine point seven million pounds of Alaska cargo. [C08]
3. So the review turns to AI, and pilots have had route intelligence on their iPads since July. [C03 C04]
4. Now maintenance teams use AI to find recurring aircraft issues sooner than before. [C04 C05]
5. But employees still review the results and make the final decisions, the airline says. [C05]

Next: the fact-checker signs narration.json (`fact_check: {by, lines_sha256, open_flags: []}`). Then the build producer voices once (`deck_reel.py --film x --measure --copy .../copy.json --out x`) and `submit voice`.

Open notes for the fact-checker and build:
- The chat assistant is never called AI in the voice. Line 3 says "the review turns to AI" (C04) and leaves route intelligence unlabelled, although C03's verbatim says "AI-powered"; the brief said route tools are not called AI in their own sentences, so it was kept conservative.
- "Alaska cargo" stands for C08's "to, from and within Alaska", credited to both airlines together. "More than" is not claimed.
- Pace estimate: about 117 syllables, about 23 s of speech at 5.2 syll/s, so roughly 170 to 180 wpm. If the lock comes in over 185, lengthen a line with short words (it needs a new signature). Alaska is at syllable 10 of line 1, about 2.1 s.
- Pronunciation: iPads, Hawaiian's. Listen for both.
- Screen: never a percent, never the chat labelled AI, never Alaska-only, no fuel savings number, no hub or airfield named.

Gemini takes: 0 spent for this post (18 left), 16 spent in the run (44 left).

# Fact-checker brief: sign the shorter deck Reel lines (2026-12-28)
The signed narration read too slowly for the room, so the lead rewrote it in shorter words. No one has checked these words.
Read: out/2026-12-28/room/narration_v2_unsigned.json (the lines and the three hook_options), out/2026-12-28/claims.json (C86, C90 to C97, C100, C101, C108, C109) and your predecessor's result out/2026-12-28/briefs/results/deck_reel_script_sign_1.json. All paths are under /home/user/alaskaaicarousels.
Rule source (read both halves, offset 0 and 100000, only if a wording needs it): https://www.federalregister.gov/public-inspection/raw_text/202/626/453.txt
Judge each line as a listener would hear it. Points the lead is unsure of:
1. "power lines" for transmission lines, and "new draft federal grid rule".
2. "the state's line" for the AEA Intertie, "at one thirty-eight" with no attribution or unit spoken. The screen will carry "138 kV, AEA".
3. "the draft says some Super Intelligence tools built into grid controls may count too, with conditions" for C95, which is preamble language ("may qualify as an associated article").
4. "never says what Super Intelligence means" (C96).
5. "sixty days to write in once it's published" (C100) and the webinar date (C101).
If a line fails, give a replacement at most as long, in short words: long words are why the first version was refused. Keep the opening words "So", "But", "Yet", "So" and a number in the first six words of line 1.
Write out/2026-12-28/briefs/results/deck_reel_script_sign_2.json: {"signs": true|false, "lines": [{"n", "verdict": "pass|replace", "now", "why", "claims"}], "hook_options": [same shape], "final_lines": [the five lines you sign, exactly], "open_flags": []}.

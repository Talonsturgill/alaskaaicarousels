# handoff, deck Reel 2026-12-25 (No.144), SCRIPT stage done

## Done and locked
- brief submitted: `out/2026-12-25/room/brief.json` (input `brief_in.json`), claims C01 to C07 signed by claims-fact-checker-1, target_runtime_s 30 (voice cap 39 s).
- beats submitted: `out/2026-12-25/room/beats_in.json`, 5 beats, THEREFORE / BUT / BUT / THEREFORE.
- narration: `out/2026-12-25/narration.json`, 5 lines, 85 words, no commas, decimals spelled out, pause_before_s 0.7 on the last line. `reel_voice.py --lint out/2026-12-25/narration.json --film` clean. NOT yet signed (no fact_check block).

## Lines as written (claims)
1. Fairbanks permafrost readings rose zero point one two radians in spring thaw and fell back in refreeze. (C03)
2. Now a paper with two UAF scientists reports that swing from about fifteen months of seismic noise. (C06, C02)
3. But the authors attribute zero point zero six radians to seasonal shifts in where the noise comes from. (C04)
4. Instead they point to changes in the ground itself as the larger cause of that swing. (C04)
5. So the network is set to stay in continuous operation near Fairbanks until September twenty twenty seven. (C05)
hook_who "Fairbanks", hook_stake "permafrost" (both inside the first 9 tokens).

## Next step (`director_room.py status` prints)
Fact-checker signs narration.json (`fact_check {by, lines_sha256, open_flags: []}`), then the build producer voices it ONCE
(`deck_reel.py --film x --measure --copy out/2026-12-25/copy.json --out x`) and `submit 2026-12-25 voice narration.json result.json`.

## Open notes
- Pace risk: the room locks 160 to 185 wpm. Sulafat read 146 to 154 tonight. Lines are 16 to 18 words with no commas to read as fast as she reads; expect about 34 to 36 s, under the 39 s cap. If A11 still refuses, do not re-voice on pace alone with the run near 15 takes: the room locks soft misses when a revoice can't be paid.
- No machine learning in the voice: C07 (preprint) is not used. 0.06 is never compared to 0.12. No sensors, stations or hardware named. No local stake invented.
- Fact-checker points to look at: "Fairbanks permafrost readings" (record: phase of a seismic deployment near Fairbanks studying permafrost); "two UAF scientists" (Whitney and Huettmann, UAF EWHALE Lab); "spring thaw" and "refreeze" only, per C03.
- Gemini takes: 0 spent of 18 for this post (reel_voice.spent = (0, 0)); about 15 left in the run per the orchestrator. Five lines = five takes.


## SIGNED LINES (fact-checker). These replace every earlier list
1. Fairbanks-area permafrost seismic phase rose zero point one two radians in thaw and fell in refreeze.
2. Now a paper with two UAF scientists reports that swing from about fifteen months of seismic noise.
3. The authors attribute zero point zero six radians to seasonal shifts in where the noise comes from.
4. They say changes in the ground itself dominate the signals they observed.
5. The network is set to stay in continuous operation near Fairbanks until September twenty twenty seven.
Already in narration.json with the sha. Locks: 0.06 is never drawn or said as a share of 0.12; the paper compares it with 0.11 to 0.53 rad. The array is near Fairbanks, not in it. Never reword a line.


## BUILD stage, attempt 1 (2026-12-26): STOPPED at submit voice, A11 refusal

### Done
- Voiced the signed lines (unchanged, sha 5c7862c2...). Two voicings were paid by mistake: `voice_takes.py out/2026-12-25`
  (5 takes, budget tag "untagged", files `out/2026-12-25/result.json` + `out/2026-12-25/takes/`, 28.90 s of speech) and then
  `deck_reel.py --measure` (5 more takes, tag "2026-12-25"; its prompt digest differs, so it did not hit the first cache).
  The deck_reel takes are now cached (a second measure was free) and are the ones `video_kit.py voice` will mix, so the
  result to submit is `out/2026-12-25/result_deckreel.json` (seconds 7.07, 6.08, 5.52, 4.08, 5.68 = 28.43 s).
- Heard: line 3 "The author's attribute 0.06 radians to seasonal shifts and where the noise comes from" (whisper heard "and" for "in");
  line 5 "until September, 2027". All lines otherwise match.

### Refusal text (gate is right, the sheet agrees)
`python3 scripts/director_room.py submit 2026-12-25 voice out/2026-12-25/narration.json out/2026-12-25/result_deckreel.json`
REFUSED
  A11: the takes read at 156 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch

Why it can't lock over pace: `can_revoice` is true (revoices 0, room budget left min(18-10, 60-10) = 8 >= 5 lines), so A11
stays a hard refusal. 78 words over 30.18 s (incl. 1.6 s of gaps and 0.15 lead) = 156 wpm; 160 needs length <= 29.40 s.
Trimming the last pause to 0.6 saves only 0.1 s.

### Decision needed from the orchestrator (I did not re-voice, per the brief)
- Option A: authorize a re-voice. Note: same words + same voice + same prompt hits the cache and returns the same audio,
  so a re-voice must change the take (prompt or words) and costs 5 takes. A new wording needs a new fact-check signature.
- Option B: if the run budget across checkouts is treated as spent, the room drops A11 and locks over pace.
- Room is still in round `voice`, attempt 1; nothing after the voice was built.

### Gemini takes
This checkout (run carousels-2026-12-26T060432Z): 10 paid (5 untagged + 5 "2026-12-25"). velocity-worktree
(run carousels-2026-12-26T063721Z): 40. Total about 50 of 60 for the run; this post 10 of 18.

### For the build once the voice locks
Slide art (read only, owned by another runner): `out/2026-12-25/slides/slide-01.html` .. `slide-07.html`. Locks: never draw 0.06 as
a share of 0.12 (paper compares it with 0.11 to 0.53 rad); no cause implied for the September 2027 line; array is near
Fairbanks, not in it; no sensors, stations or hardware drawn; no AI shown.


## LINE 1 CHANGED AND SIGNED (replaces line 1 above)
1. Fairbanks-area permafrost seismic phase rose zero point one two radians in the thaw and then fell back in the refreeze.
Lines 2 to 5 unchanged (cached takes, free). Voice ONLY through deck_reel.py --measure (never voice_takes.py: different cache key, pays twice). One new take expected. Final pause now 0.6. If A11 still misses by a hair, keep the fastest take per line from result_deckreel.json and result.json if the kit can mix them.

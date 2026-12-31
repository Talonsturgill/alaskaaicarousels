# handoff: 2026-12-30-velocity-1, BUILD stage stopped at the voice lock (worktree /home/user/velocity-worktree)

## Status
- Room round: voice (unchanged). `director_room.py status` next: voice the lines and `submit EDITION voice narration.json result.json`.
- Brief, beats and the signed narration.json are unchanged (lines_sha256 5f6e20ab...b8 still matches; pronunciations back to {}).
- Takes result for the signed lines: out/velocity/2026-12-30-velocity-1/voice/result.json (cached takes, .tmp/reel-voice/*.wav).

## The gate refused the signed script (the gate is right; the fix needs words, so a new sign-off)
`director_room.py submit 2026-12-30-velocity-1 voice out/velocity/2026-12-30-velocity-1/narration.json out/velocity/2026-12-30-velocity-1/voice/result.json`:
```
REFUSED
  A11: the takes read at 155 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
  L3: the voice runs 36.23s; a velocity film is 35s at most. Cut words, never speed up
  H3: hook_who "Alaska's" is not in the words said by 3 seconds (missing ["alaska's"]); move it into the hook
```
Sheet correction: the sheet's lint says H3 passes on "the first 9 tokens" without timing, but at the voice lock the 385,000 alone takes 2.24 s of speech (whisper), so "Alaska's" (token 8) starts at 3.47 s. `--lint --film` clean does not mean H3 passes at submit voice.

## Measured takes (seconds, Sulafat)
L1 7.49 (one re-roll with a pronunciation guide read 8.07, worse), L2 5.56, L3 5.63, L4 5.88, L5 5.09, L6 4.53. Speech 34.18 s; lead 0.15 + gaps 4 x 0.30 + pause 0.70 = 36.23 s.
Lines 2 to 6 read at about 171 wpm; line 1 (the spoken number plus the comma list) reads at about 140 and drags the film under 160.

## What passes (for the orchestrator and fact-checker)
- Only line 1 must change (lines 2 to 6 stay cached and free). Constraints: number run in the first 6 words; "Alaska" and "soil" said by about 2.9 s into the take; line 1 take at most about 6.2 s; with pause_before_s 0.6 on the last line (preflight floor 0.53, agent file 0.6 to 0.8) the film is 0.15 + L1 + 26.69 + 1.8 s.
- Candidate (14 words, Alaska and soil before the number): "Alaska and Canada soil, over three hundred eighty-five thousand readings, now share one dataset." (fact-checker: "Canada" for "northwestern Canada").
- Caveat: even at 6.0 s for line 1, wpm is about 158; A11 needs line 1 read at about 160 wpm or faster. If the re-voiced line 1 still reads slow, the room drops A11, L3 and H3 only when it can no longer re-voice (budget left under 6 or 2 re-voices spent), so plan on at most two paid tries of the new line 1, then lock.
- Then: re-lint (`reel_voice.py --lint ... --film`), fact-checker re-signs lines_sha256, a build producer re-voices with `deck_reel.py --film x --measure --copy out/velocity/2026-12-30-velocity-1/copy.json --out x`, rebuilds voice/result.json from the cached takes (match `line` in .tmp/reel-voice/*.json), and submits voice. Everything after (plan, music, preflight, stills, animatic, render, voice, pin) is not started.

## Gemini takes
- spent('2026-12-30-velocity-1') = (7, 14): 11 left for this post (one spent tonight on the line 1 re-roll), 46 left for the run.

## Locks (unchanged)
Never SMALTv2, AI or machine learning about this paper, Alaska author names, affiliation count; 61 authors not shown; S02-C04 and S02-C05 attributed; stake is land. No cut, no render, no pin exist yet: a caption writer must not claim a film for this edition.

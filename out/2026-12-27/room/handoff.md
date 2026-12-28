# Handoff, 2026-12-27 deck Reel, BUILD stage stopped at PACE (velocity-producer, build)

## Done
- Voiced the signed lines ONCE: `deck_reel.py --film x --measure --copy out/2026-12-27/copy.json --out <scratch>/x.mp4`.
  6 paid takes spent (post 6 of 18, run 6 of 60). 12 takes left for this post. Takes cached in .tmp/reel-voice/
  (0eac47de63a6eaf5a958, c0b515375f2816d4eb04, 05f7ac98f814d46aa4ef, 81640f0d8a000e30522a, d4a62eb0ae735f07e144,
  a476727a92c072ac1bcd), so any line left unchanged re-voices free.
- Takes result built: out/2026-12-27/reel/takes_result.json (shape `{ok, voice, takes[{line,file,seconds,model}]}`).
- Dry lock (scratch only, room untouched): `scene_plan.py lock` gives length_s 35.44, 94 words,
  wpm = 60*94/35.29 = 159.8. FAILS L3 (length over 35.0) AND A11 (under 160 wpm). NOT submitted. Room still at `voice`.
- No plan, stills, music or animatic yet (nothing to plan against before the voice locks).

## Measured seconds per line (start to end in the dry lock)
1. 6.54 s (0.15 to 6.69)  heard "165 days in review, Alaska's clause from the draft drone role faces an unknown fate."
2. 4.32 s (6.99 to 11.31)
3. 5.16 s (11.61 to 16.77)
4. 5.66 s (17.07 to 22.73)  heard "interest state" for intrastate (whisper; the take sounds right per heard_match 0.88)
5. 4.73 s (23.03 to 27.76)
6. 6.98 s (28.46 to 35.44, after the 0.7 pause)

## Why simple trims barely help (arithmetic for the signer)
Sulafat reads these lines at about 169 wpm inside the takes (0.355 s a word); the five 0.30 s gaps, the 0.15 lead and the
last pause cost 1.9 s more. Removing an average word cuts length but also lowers wpm, because the gaps stay. With the last
pause at 0.6, any trim of average words lands near 160.2 wpm, a margin of a fraction of a wpm. A trim must therefore cut
syllables faster than it cuts words, and the last pause should drop from 0.7 to 0.6 (pause_before_s is not part of
lines_sha256, so that alone needs no new signature, but it can't fix length alone: 35.34 s).

## Proposed trims (one per long line; pick one, re-sign, then a build producer voices it)
- RECOMMENDED, line 1 (18 to 16 words): "One hundred sixty five days in review, Alaska's clause from the draft drone rule is unknown."
  Cuts about 3 syllables (about 0.75 s) for 2 words. Estimate with last pause 0.6: length about 34.6 s, about 160.3 wpm.
  Keeps the number first and "Alaska's" and "clause" in the first 9 words. hook_options[0] must be updated to match.
- Alternative, line 3 (16 to 15 words): drop "final" ("Still, the text isn't published or in effect, so the public can't read it yet.").
  Estimate about 35.0 s at pause 0.6 (marginal on L3); it fits only with the last pause at 0.55 (preflight allows 0.53,
  the agent file asks 0.6 to 0.8). Not recommended alone.
- Alternative, line 6 (17 words, 6.98 s, the longest take): no trim found that keeps the date, governments and Tribal.
- Do NOT cut words from both line 1 and line 3: three removed words drop wpm under 160 again (needs about 1.07 s saved, gets about 1.05).
Risk: a new take of the changed line varies a few percent. If the re-voiced lock still misses by a hair, the room's
`revoice` (2 left) is the lever; when no re-voice is left the room drops A11 and L3 and locks anyway.

## Next
`director_room.py status 2026-12-27` prints round `voice`: narration.json voiced at 160 to 185 wpm, then
`submit EDITION voice narration.json result.json`. Order: fact-checker re-signs the trimmed lines (new lines_sha256),
set pause_before_s[5] to 0.6, lint `--film`, then a build producer runs `deck_reel.py --measure` again (1 paid take for
the changed line; the other five are cached), rebuilds reel/takes_result.json, checks the pace, `submit voice`, and plans.
Panel after `submit animatic`: naive-viewer, critic-swipe, critic-craft, fact-checker.

## Open notes still holding (from the script stage)
- Line 1 "Alaska's clause ... draft drone rule" is the 2025 proposal's Alaska section (C09, C10); line 4 names it as the draft's.
- Line 5 "That's why" follows the FAA's own "FAA, therefore, specifically requests comments" (C11).
- Line 6: the grants never mention Alaska; the stake is eligibility only (C22). On screen: federal share UP TO 50 percent
  unless waived (C20), request up to 75 percent (C21).
- FAA was read as F A A in the takes (heard "FAA").
- Never touched out/2026-12-27/slides/.

## Track, stills
None yet (no plan). Stills index will be out/2026-12-27/reel/stills/index.json.

## Gemini takes
6 of 18 spent for this post (6 of 60 for the run); 12 left.

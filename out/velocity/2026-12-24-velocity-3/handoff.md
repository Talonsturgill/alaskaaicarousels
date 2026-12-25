# handoff: 2026-12-24-velocity-3, BUILD stage BLOCKED at the voice lock (velocity-producer, build)

Written 2026-12-25 ~07:40Z. Room out/2026-12-24-velocity-3/room/, round still `voice`, revoices 0, deadline 10:24Z.
No plan, animatic, render or cut exists yet. Nothing was published, committed or scored.
The script stage's handoff (with the fact-check notes) is kept in handoff_script_stage.md.

## What happened
- The fact-checker's signature on the six lines was valid (sha b5d95013...).
- Voiced once with `deck_reel.py --film --measure` (6 paid takes): out/velocity/2026-12-24-velocity-3/measure.json.
  Seconds per line 7.37, 5.49, 7.79, 5.87, 7.04, 4.90 (38.46 s of speech).
- Takes file: out/velocity/2026-12-24-velocity-3/takes_result.json (built from the cached take .json files).
- `director_room.py submit 2026-12-24-velocity-3 voice narration.json takes_result.json` REFUSED:
  - A11: the takes read at 140 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
  - L3: the voice runs 40.51s; a velocity film is 35s at most. Cut words, never speed up
  - H3: hook_stake "hundred thirty million" is not in the words said by 3 seconds (missing ['thirty', 'million']); move it into the hook
- `velocity.py ladder --event gate_refused` said: rebuild, fix exactly what the gate refused. The fix is fewer words,
  which changes signed lines, and a build producer can't sign. So this stage stops here.
- Names as heard: "Bret Wood-Higman" (wrong), "Billmeyer" (close), line 4 heard without its last word "surveys".

## Proposed fix (UNSIGNED, needs the fact-checker)
- The signed six lines are kept in out/velocity/2026-12-24-velocity-3/narration_signed_v1.json.
- out/velocity/2026-12-24-velocity-3/narration.json now holds a shorter script, `fact_check.by` empty and one open flag.
  Lint `--film` clean, 84 words. Pronunciations added (Higman, Billmeier, Corax, Bretwood; not part of the sha).
  1. Glacier View faces a hundred thirty million cubic yards of unstable rock, by one estimate. (C04; "million" starts near 2.7 s, so H3 clears; "by one estimate" carries C04's hedge)
  2. But a collapse could destroy its highway access and cut its utilities. (C05, "cut" for "interrupt")
  3. So in twenty twenty three, geologist Bretwood Higman contacted Corax, a local data company. (C03, C02 "based in Glacier View")
  4. So his team covered the slopes with GPS sensors and flew drone surveys. (C14, "his team" = researchers Higman recruited, not Corax)
  5. Still, Corax's Bill Billmeier is interested in remote drone docks near unstable mountains. (C11, "remote drone docks" for "remotely operated drone docking stations")
  6. But the proposed Part one oh eight rule could open routine flights beyond visual line of sight. (unchanged, its take is cached and free)
- Estimated length at the measured pace: about 34.6 s (under 35). Line 6 read at 196 wpm; the slow lines were the
  number, name and long-word lines, which is what was cut.

## The A11 gate, for the sheet and the orchestrator
- Gemini Sulafat reads these scripts at about 140 to 147 wpm, so cutting words can't get A11 (160 to 185) to pass.
  The room drops A11, L3 and H3 only when `can_revoice` is false: revoices at 2, or Gemini budget left smaller
  than the line count (velocity-1 locked "over budget" this way at 13 takes spent). Here: 6 spent now; the proposal
  voices 5 new lines (line 6 cached), 11 spent, 7 left, which is still at least 6 lines, so A11 will refuse again
  unless the takes come in at 160 or more. The sheet does not say this; please decide (a seventh line, or accept
  that the lock needs left under the line count) before the next build producer spends.

## Next step (`director_room.py status` prints)
- "write narration.json ... the fact-checker signs the exact lines first ... voice it ONCE ... then `submit EDITION voice narration.json result.json`".
- Fact-checker signs narration.json (sha_of(lines), open_flags []), then a build producer starts at step 3 again.

## Picture notes kept for the build
- Map: only "Matanuska River" is in the gazetteer; Glacier View and the Narrows can't be plotted labels. Use a river-only map or an unlabeled slope drawing marked ILLUSTRATION, and run geo_check on any map.
- C06 (the river) and C12 (power, connectivity, wildlife protection at a dock) may be picture labels.

## Caption writer must not claim
- Corax surveys the Narrows; any highway name; "one in 30"; any Billmeier quote; that docks are deployed; that Part 108 is final.

## Gemini takes left
- reel_voice.spent('2026-12-24-velocity-3') = (6, 26): 12 left for this post, 34 left in the run (worktree ledger; the run checkout has no voice_budget.json yet).

## Fact-check signature (short script)
- Verdict PASS after one edit. Lines 1, 2, 3 and 5 match C04 ("by one estimate" carries the estimate hedge, "faces" fits C07's mountain above the town), C05 ("could" kept, no highway name), C03/C02 and C11 (an interest, not a deployment, not a quote). Line 6 untouched. fact_check.by signed, lines_sha256 "RECOMPUTE" until a runner lints `--film` and writes the real sha.
- Line 4 changed from "So his team covered..." to "Researchers Higman recruited covered the slopes with GPS sensors and flew drone surveys." (13 words both ways, script stays 84). "So" right after the Corax contact made the sensors and drone surveys read as that contact's result, and no claim says the C14 work (Conway and Morino, NatGeo) followed from it or involved Corax. The new wording is C14's own and matches the v1 signed line. Line 4 needs a new take.
- Caption writer must not claim that Corax or Higman's Corax contact produced the GPS or drone surveys, that the 130 million cubic yards is a measured or agency figure (it is Higman's estimate), or that the drone docks exist; plus every item in "Caption writer must not claim" above.

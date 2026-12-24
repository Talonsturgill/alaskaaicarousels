# caption-critic (run 2026-12-22, No.142, Phase 6 step 3)

Judge the caption room's two candidates and pick a winner, per your agent file. You can't write
files; your final message is the JSON your agent file specifies, nothing else.

Read these files yourself (paths, nothing pasted):
- out/2026-12-22/briefs/6-2-caption-shared.md (the room's shared brief: story, extra ledger burns, claim cautions, house rules; every caution there binds your verdict)
- out/2026-12-22/caption_candidates/1.json = candidate A (assigned SCENE / ZOOM / PREDICTION, see briefs/6-2-caption-director-1.md)
- out/2026-12-22/caption_candidates/2.json = candidate B (assigned THE ABSURD DETAIL / Q AND A / WHO DECIDES, see briefs/6-2-caption-director-2.md)
- Machine results, caption_check.py run with --ledger ledger/captions.json and each candidate's own --deck-summary:
  - out/2026-12-22/caption_candidates/check/1.report.json: A FAILS one gate, "HOOK: first line 157 chars > 140 mobile fold" (the linter reads A's whole first paragraph, three sentences, as the hook). Everything else clean, 0.7 commas per 100 words.
  - out/2026-12-22/caption_candidates/check/2.report.json: B PASSES, hook 83 chars, 875 chars total, 0.48 commas per 100 words.
  A machine fail is fixable as your one_fix if A otherwise wins; it is not by itself a loss.
- out/2026-12-22/briefs/_shared/caption_burns.txt (the burn table) and ledger/captions.json, last 12 entries. Two shipped runs missing from the ledger (2026-12-17 MAP MOVE/BRAID/PRICE, 2026-12-23 CONTRADICTION/INVERTED PYRAMID/STAKE) are listed in the shared brief; count them as burned.
- out/2026-12-22/claims.json (check every fact and each claim_ids_used entry against the claim text; C17 is the dogs claim, C16 the cadence claim)
- out/2026-12-22/storyboard.md and out/2026-12-22/selection.md (killed claims stay out of copy)
- knowledge/CAPTION_CRAFT.md and config/brand.yaml

## Storyboard changes since the directors wrote (judge the deck summary lines against these)
- The "drone shadow" continuity device is DROPPED (physically impossible at a 9 degree sun), even where storyboard.md still lists it. The continuity devices are now the marker stake, the long shadows from one sun, the crane camera move, and one scale shared by slides 04 and 05.
- Slide 05's honesty tag will read `DISTANCES TO SCALE. SEAL AND MARKER ENLARGED`.
- So a deck summary line must not promise the drone, seal or marker themselves "drawn to scale". Distances, buffers and the altitude band drawn to scale are fine. Flag any line that overpromises, and give the rewording in one_fix if it is the winner's.

## Specific things to check
- C16 wording: only that the Marine Mammal Commission asked for surveys at least once every three days and the final rule keeps them weekly. Nothing that makes NMFS call every third day impracticable. B places "NMFS also rejected sniffing dogs as impracticable" (C17) right after the cadence line; judge whether a reader would read "impracticable" back onto the cadence.
- C05 altitude only, no reference surface. C07 people find the seals, never software. Never 69, no 65 + 4 sum, takes are legal counts not deaths.
- Each deck summary line names what the deck contains and matches what it will show (A promises "NMFS's two legal take counts", B "the legal take count": check the storyboard shows them).
- No year on December 22nd; "December 22nd, 2031" keeps its year.

Return ONLY the JSON object from your agent file (winner "A", "B" or "neither"), and add a key
`"deck_summary"` holding the winner's deck summary line exactly as it must ship (reworded if your
one_fix changes it).

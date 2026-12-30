# handoff 2026-12-29-velocity-1 (script stage done)

## Done and locked
- Room initialised (lane velocity). brief.json submitted (14 claims, all signed in fact_check), beats.json submitted (5 beats, links BUT, BUT, BUT, BUT). Room round: voice.
- narration.json written, lint `--film` clean, 86 words, 6 lines, pause_before_s 0.7 on line 6. hook_who "Railbelt", hook_stake "blackout". claims_by_line set.
- lines_sha256 (unsigned yet): c4c9cbe2442fd612577e04d7dbe179db9e90e3feec62a2383c9f41d8f1e710eb
- Fact-checker sign-off brief: /home/user/alaskaaicarousels/out/2026-12-29/briefs/4.6-4-fact-checker-1.md

## Next step (director_room.py status)
Fact-checker signs narration.json (fact_check {by, lines_sha256, open_flags: []}). Then a NEW build producer voices it ONCE
(`deck_reel.py --film x --measure --copy copy.json --out x`; copy.json does not exist yet and must sit beside narration.json),
then `submit voice narration.json result.json`.

## Open notes
- status prints round_cap 2 after beats (init printed 3); the build producer should check it.
- Line 1 says "a Railbelt model" (lint needs a number in 6 words, "threefold" is not counted; H3 needs Railbelt and blackout by 3.15 s). Fact-checker rules on it.
- Pace risk: 86 words at Sulafat's ~159 wpm plus gaps lands near 34 s; A11 wants 160 to 185 wpm and L3 35 s at most. If the measure reads slow, trim, don't add.
- Picture notes for the build: acting characters (a grid planner placing a new site on the model grid, an ML forecaster reading a meter that stops near 0.61 between chance 0.5 and the 0.71 ceiling); 0.94 only on its own separate 800-bus grid card; PRELIMINARY on screen at the payoff; the map labels no network extent; no DOE, 69 kV, Intertie or Willow to Healy art; keep apart from velocity-3's map framing and palette; labels 48 px or more; music ends on the track's real last bar.
- Caption writers must not claim: the real Railbelt network or utility data, which grid the 0.61 used, 0.94 on the Railbelt, affiliations, a site count or best site, a utility or the RCA using it, "published", "coin flip", "three times".

## Gemini takes
0 spent of 14 planned (post cap 18). reel_voice.spent: (0, 0) in the worktree (its RUN_ID differs; the deck's 11 are not shown).

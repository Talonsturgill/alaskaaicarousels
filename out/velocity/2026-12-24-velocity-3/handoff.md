# handoff: 2026-12-24-velocity-3, SCRIPT stage done (velocity-producer)

## Done and locked
- Room: out/2026-12-24-velocity-3/room/ (init 2026-12-25T07:24Z, lane velocity, deadline 3 h from init). Round now `voice`.
- brief.json (out/velocity/2026-12-24-velocity-3/brief.json): submitted, signed claims C02 C03 C04 C05 C06 C07 C11 C12 C13 C14, fact_check.by "fact-checker", open_flags empty.
- beats.json: six beats, links BUT, THEREFORE, THEREFORE, BUT, BUT; submitted.
- narration.json: six lines, 94 words (L3 cap 95, so any edit must not add words), lint `--film` clean, opener_problems clean, film_problems clean. hook_who "Glacier View" (words 2 to 3), hook_stake "hundred thirty million" (words 6 to 8). pause_before_s 0.7 on line 6. `line_claims` set.
- copy.json: document_title, deck_summary_line.

## Lines as written (unsigned)
1. Above Glacier View, an estimated hundred thirty million cubic yards of unstable rock loom over the town. (C04, C07)
2. But a collapse could destroy the community's highway access and interrupt its essential utilities. (C05)
3. So in twenty twenty three, geologist Bretwood Higman contacted Corax, a Glacier View aerial imaging company. (C03, C02)
4. Now researchers Higman recruited have covered the slopes with GPS sensors and flown drone surveys. (C14)
5. Still, Corax's Bill Billmeier is interested in remotely operated drone docking stations near unstable mountains. (C11)
6. But routine flights beyond visual line of sight depend on the proposed Part one oh eight rule. (C13)

lines_sha256 (scene_plan.sha_of): d86c0016a63f1d8fd8ec91763a9a40b2b203d94b3584d8d595838e9b08491611

## Next
- Fact-checker signs narration.json: `fact_check {by: "<fact-checker>", lines_sha256: <sha above>, open_flags: []}`. A changed line needs a new sha.
- Then build producer: `deck_reel.py --film x --measure --copy out/velocity/2026-12-24-velocity-3/copy.json --out x`, then `submit 2026-12-24-velocity-3 voice ...`.
- `director_room.py status 2026-12-24-velocity-3` next text: write narration.json ... the fact-checker signs the exact lines first ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`.

## Open notes for the fact-checker
- Line 1 "loom over the town": C07 places Glacier View below the slumping mountain. If too strong, "sit above the town" keeps the count.
- Line 1 says "an estimated hundred thirty million" (no "one") so the number lands inside the first six words; hedge is "estimated" per C04.
- Line 2 never names the highway (C05 verbatim "the community's highway access").
- Line 3 "aerial imaging company" follows NatGeo's "aerial imaging and geospatial data company" (C02 says geospatial data acquisition company). It does not say Corax surveys the Narrows.
- Line 4 credits the GPS sensors and drone surveys to researchers Higman recruited (C14, Conway and Morino), not Corax.
- Line 5 is Billmeier's interest (C11), not a deployment, and not a quote.
- Line 6 "depend on the proposed Part one oh eight rule" rests on C13 (proposed, BVLOS context paraphrased); the FAA is not named.
- C06 and C12 are signed in the brief but not spoken; the picture may use C06 (the river) and C12 (power, connectivity, wildlife protection at a dock) as labels.
- Map: only "Matanuska River" is in assets/geo/ak-gazetteer.json. Glacier View and the Matanuska Narrows are NOT, so neither can be a plotted map label; the build needs another way to show the place (an unlabeled slope drawing marked ILLUSTRATION, or a river-only map).
- Pronunciations to watch at voicing: Higman, Billmeier, Corax.

## Gemini takes left
reel_voice.spent('2026-12-24-velocity-3') = (0, 0) in the worktree: 18 for this post. No take spent.

## Fact-check signature
- NOT SIGNED. Every fact is approved, but lint and sha_of were not run because this session had no shell. fact_check.by is empty and open_flags says what to run.
- Lines changed: L3 "aerial imaging company" became "geospatial data company" (C02 verbatim; "aerial imaging" was only in a NatGeo paraphrase). L6 became "But the proposed Part one oh eight rule could open routine flights beyond visual line of sight." ("depend on" went past C13, which says routine BVLOS "could open" opportunities.) Each line is 16 words, the script is now 93 words, and L1, L2, L4 and L5 are unchanged.
- sha: d86c0016... is out of date. Compute the new one with scene_plan.sha_of after lint --film is clean, then sign.

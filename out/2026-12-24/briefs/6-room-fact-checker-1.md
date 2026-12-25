# Brief: fact-checker, sign the deck Reel narration, edition 2026-12-24 (lane deck, before any paid take)

You are the `fact-checker` (`.claude/agents/fact-checker.md`). Work in the run checkout
`/home/user/alaskaaicarousels`. You have no shell: verify and, only where a line is wrong, edit lines.
A phase runner lints (`reel_voice.py --lint --film`) and recomputes the hash after you. No web fetch is
needed: C24 to C30 were verified by tonight's Phase 3 fact-check.

Read only:
1. `out/2026-12-24/narration.json` (six lines; the producer's claim map is in the handoff).
2. `out/2026-12-24/claims.json`, claims C24 to C30 only (each `claim` and `verbatim`).
3. `out/2026-12-24/room/handoff.md` ("Narration as written" and "Open notes").

Check every number, name, date and verb tense in every line against the claim's verbatim:
- Line 1 (C27): "up to thirty", "about two hundred fifty acres", seafloor, "would". Keep the hedges.
- Line 2 (C24): FERC scoping, "import plan" vs "planned import project", notice dated December 16th.
- Line 3 (C26): "already stands" vs "the existing Osprey Platform", "about two miles off the West Foreland".
- Line 4 (C29): six existing pipelines reused, three subsea and three onshore.
- Line 5 (C28): about 7.7 miles of new 12-inch onshore pipe ("would be built").
- Line 6 (C25, C27): "still only planned" is fair only as C27's "would"; comments close 5 p.m. Eastern,
  January 15th (said "five p.m. Eastern, January fifteenth").
- Out of bounds anywhere: 8-inch or 6-inch sizes, mileposts, C30's acreages summed or explained, AI,
  data centers, JBER, Chugach, Railbelt supply, gas prices.

If a line must change, edit only its text: keep 13 to 18 words, keep the first line opening with a number
in its first six words, keep `pause_before_s` on the last line, and say it for the ear (numbers spelled
out). Spoken lines take no dashes, colons or semicolons, never "gap", "matters" or "pattern", "can't"
never "cannot".

Then write narration.json `fact_check`:
- Lines unchanged: `{"by": "fact-checker", "lines_sha256": "6c59a0b96ebfac4688917825bf039e9a8090e35c15e910f7b199b45a0a04d675", "open_flags": []}`
  (that is `scene_plan.sha_of(lines)` for the lines as they stand now).
- Any line changed: `{"by": "fact-checker", "lines_sha256": "RECOMPUTE", "open_flags": [], "changed_lines": [<1-based numbers>]}`.
  The runner hashes and lints. If a line can't be made true, leave it, put the reason in `open_flags`.

Append three lines to `out/2026-12-24/room/handoff.md` under "## Fact-check signature" (signed or not,
lines changed, the sha or RECOMPUTE). Spend no Gemini take. End with a report of at most ten lines.

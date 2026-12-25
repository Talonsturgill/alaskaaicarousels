# handoff: 2026-12-24-velocity-2, SCRIPT stage done (velocity-producer)

## Done and locked
- Room: out/2026-12-24-velocity-2/room/ (init 2026-12-25T07:24Z, lane velocity, deadline 3 h from init).
- brief.json (out/velocity/2026-12-24-velocity-2/brief.json): submitted, claims C31 C32 C33 C34 C35 C36 C38 C39 C40, fact_check.by "fact-checker", open_flags empty.
- beats.json: six beats, links BUT, THEREFORE, THEREFORE, BUT, BUT; submitted (first try refused "S1 b6: a beat is one sentence of cause" because "2 p.m." read as two sentences; fixed to "2 in the afternoon"). Room now at round `voice`.
- narration.json: six lines, 92 words, `reel_voice.py --lint --film` clean (opener and H3 clean: hook_who "Eielson", hook_stake "nuclear", both in the first 9 words). pause_before_s 0.7 on the last line. line_claims per line. pronunciations for SCADA, utilidor, Eielson.
- copy.json: document_title, deck_summary_line.
- fact_check in narration.json is still EMPTY: the fact-checker signs.

## Lines as written (unsigned), with claims
1. On December twenty third, the nuclear hookup for Eielson Air Force Base went out to bid. (C31, C33, C36)
2. But new controls must synchronize with the base's existing coal-fired heat and power plant. (C35)
3. So the Army Corps call adds battery storage and a microgrid run by SCADA controls. (C31, C34)
4. That means reactor power and steam would run through a new utilidor and new lines. (C33, C38)
5. Still, in a separate April offer, the Air Force named Eielson for commercial AI data centers. (C39, C40)
6. Now bids for that hookup are due January sixth at two in the afternoon, Alaska time. (C32, C37)

lines_sha256 (scene_plan.sha_of): 0dbb7b2c25584099fee0240aac2fd06d4d0ad7d9103369d12e5d258257b58134

## Next
- Fact-checker signs narration.json: `fact_check.by` (not empty, not director/producer), `lines_sha256` as above, `open_flags` empty. Any changed line needs a new sha and a re-lint.
- Build producer: `deck_reel.py --film x --measure --copy out/velocity/2026-12-24-velocity-2/copy.json --out x`, then `submit 2026-12-24-velocity-2 voice ...`.
- `director_room.py status 2026-12-24-velocity-2` next: "write narration.json for the ear with three hook_options ... the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`".

## Open notes for the fact-checker and caption writer
- C37 (time zone) is used in line 6 ("Alaska time") and line_claims, but is NOT in brief.json's signed list (brief was submitted before it was added). claims.json has it verified; if the checker wants the list exact, drop ", Alaska time" from line 6 (then re-sha, re-lint).
- "Army Corps" (lines 3, C31 soft) is inferred from the record's usace.army.mil contacts. Never "Alaska District".
- Line 1 "nuclear hookup ... went out to bid" = solicitation for infrastructure delivering nuclear-generated electricity and steam (C33); the record names no reactor vendor. No Oklo, no megawatts.
- Line 4 "reactor power and steam" condenses C33's "nuclear-generated electricity and industrial steam"; "new lines" condenses C38's "underground and overhead electrical distribution lines". "would run" keeps it prospective.
- Line 5 says "in a separate April offer" on purpose: the AI data center offer (C39, posted April 10th per C40) is never tied to the reactor. Caption writers must not say the reactor powers data centers, nor use Enhanced Use Lease or 12 parcels. C41 to C43 are not used in the voice.
- Line 2 "existing coal-fired heat and power plant" expands CHPP (C35 note).
- Pace: 92 words should measure about 31 to 34 s; if the measure runs over 35 s, cut "Alaska time" from line 6 first (needs a new signature).

## Gemini takes left
reel_voice.spent('2026-12-24-velocity-2') = (0, 0): 18 for this post. No take spent.

## Fact-check signature
- NOT SIGNED. Line 2 changed (FACT) to "But current controls must be modified to synchronize with the base's coal-fired heat and power plant." because C35 verbatim reads "modification of current controls", not "new controls" (16 words, total now 94). Line 6 line_claims remapped to [C32] alone (C32 already says 2 p.m. Alaska time), so every id is on brief.json's signed list. Lines 1, 3, 4, 5, 6 pass as written.
- Lint and sha NOT run: the fact-checker session had no shell tool. The old sha 0dbb7b2c25584099fee0240aac2fd06d4d0ad7d9103369d12e5d258257b58134 is void for the new line 2. open_flags in narration.json records this.
- To close it, run `reel_voice.py --lint ... --film` and `scene_plan.sha_of` on the new lines, then the fact-checker signs {"by": "fact-checker", "lines_sha256": "<new sha>", "open_flags": []}. No Gemini take spent.

# handoff, 2026-12-16-velocity-3 (stage 1 done, stopped before any paid take)

## Done
- Room opened: `python3 scripts/director_room.py init 2026-12-16-velocity-3 --lane velocity` (room in `out/2026-12-16-velocity-3/room/`, round `brief`). Status printed `round_cap: 1` at init (review_round 0); the sheet says velocity cap is 3. Flag for the orchestrator if it stays 1 after the brief.
- `out/velocity/2026-12-16-velocity-3/brief.json`: written, NOT submitted. `fact_check` is blank (`by: ""`, `signed: []`) because only the orchestrator's fact-checker may sign. Claims carried: C01 to C08, C11 to C15 (C09, C10 unused). C05's quote is trimmed to "chatbot modes to users under the age of 13" so the misprinted adjective never travels.
- `out/velocity/2026-12-16-velocity-3/beats.json`: six beats, links BUT, BUT, THEREFORE, THEREFORE, THEREFORE, payoff_frame set. NOT submitted (the room is in round brief).
- `out/velocity/2026-12-16-velocity-3/narration.json`: six lines, 89 words, `reel_voice.py --lint ... --film` prints `clean, 89 words`. pause_before_s 0.7 on the last line. No fact_check block yet.
- `out/velocity/2026-12-16-velocity-3/copy.json`: title, summary line, one cover slide (for deck_reel `--copy`).
- Voice mode (`voice_mode.py pick`): voice true on instagram, facebook, tiktok, youtube, threads, bluesky, telegram, x (loosest x); never linkedin or pinterest. For the copy agent.
- Gemini takes: 0 spent for this post, 0 for the run (`reel_voice.spent` = (0, 0)). 18 left.

## Narration (lines and claims)
1. One billion dollar order gives Alaska parents Gemini controls for kids under thirteen. (C01, C07, C03)
2. Until now, the FTC says, Google turned Gemini on by default for children under thirteen. (C03)
3. Yet Google gave parents and schools no adequate notice and got no consent, the FTC alleges. (C04)
4. So the FTC calls it the largest penalty ever under the children's privacy rule. (C02)
5. Now the order requires a Search for kids under thirteen without any chatbot modes. (C05)
6. Then, in the coming months, Google says the choice belongs to Alaska schools and parents at home. (C14, C15, C13, C12)

hook_who "Alaska parents" (words 5 to 6), hook_stake "Gemini controls" (words 7 to 8). Current `sha_of(lines)` = `09cdf82493c3e4e0c05475bc57ad53730e93883162bdbe039e46922f600fc5df`.

## For the fact-checker (open questions I want ruled on)
- Line 1 and line 6 put "Alaska" on national facts (the order's parental controls; Google's "K-12 schools worldwide" and parents at home). Nothing says any Alaska district uses Gemini. If "Alaska schools" in line 6 is too far from "K-12 schools worldwide", the safe swap is "schools, Alaska's included,".
- Line 6 "the choice belongs to" follows C15 (schools) and C13 (parents "do the same"), attributed to Google, future tense via "in the coming months".
- Line 5 says "kids under thirteen" for C05's "users under the age of 13".
- Deletion (C08) is not spoken; if the picture uses it, it says children's Gemini data with exceptions, never "all".

## Next steps (in order)
1. Orchestrator's fact-checker signs brief.json `fact_check {by, signed: [every claim id], open_flags: []}` (by not the producer), then `python3 scripts/director_room.py submit 2026-12-16-velocity-3 brief out/velocity/2026-12-16-velocity-3/brief.json`, then `submit ... beats out/velocity/2026-12-16-velocity-3/beats.json`.
2. Fact-checker signs narration.json: `"fact_check": {"by": "<fact-checker>", "lines_sha256": "<sha above, recomputed if a line changes>", "open_flags": []}`.
3. Voice once: `python3 scripts/deck_reel.py --film x --measure --copy out/velocity/2026-12-16-velocity-3/copy.json --out x` (6 paid takes), write the takes result.json, `submit voice`. Check pace lands 160 to 185 wpm and under 35 s; at 89 words it should be about 32 to 33 s.
4. Then stage 3 (plan). Picture idea for the planner: a child's Search screen with a Gemini toggle drawn ON (line 2), an envelope to parents and a school with no letter in it (line 3), the record penalty as a ledger stamp at exactly $1 billion (line 4), the under-13 Search with chatbot panels sliding out (line 5), hands flipping the switch to off as the payoff hold, looping to frame 0. Label drawn screens ILLUSTRATION; draw no real Google logo.

## Caption writers must not claim
Any Alaska district uses Gemini; the source's misprinted adjective; the order bars higher prices or retaliation; the vaping test claims; quotes from Samuels, Steyer or Koul; that Google admitted the charges (they are FTC allegations, settled); that the school option is live now; deletion of "all" children's data.

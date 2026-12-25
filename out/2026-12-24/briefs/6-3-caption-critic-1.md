# Brief: PHASE 6 step 3, caption-critic (1 of 1)

Run 2026-12-24, Alaska.Ai carousel No.143, lead ferc-cook-inlet-lng ("Not Built Yet"). You judge the
caption room's two candidates. Read every file below yourself; nothing is pasted here. Return ONLY
the JSON your agent file specifies (winner A|B|neither, verdicts, one_fix, if_neither), plus a
`deck_summary` field carrying the winner's deck-summary line verbatim (with your fix applied if it
touches that line).

## The candidates (A = candidate-1, B = candidate-2)
- A: `out/2026-12-24/captions/candidate-1.md` (JSON: LEDGER TALLY + PUNCH THEN PROOF, close FORK)
- B: `out/2026-12-24/captions/candidate-2.md` (JSON: THE ABSURD DETAIL + COUNTDOWN, close WHO DECIDES)
- Machine lint already run on both: `scripts/caption_check.py --ledger ledger/captions.json
  --deck-summary <each line>` PASS with zero fails and zero warns. Reports:
  `out/2026-12-24/captions/lint/candidate-1.report.json` (838 chars, hook 99) and
  `out/2026-12-24/captions/lint/candidate-2.report.json` (827 chars, hook 105). Do not re-litigate
  what the lint proved; judge what it can't (template shape, committed craft, truth, the question).

## Read
- `.claude/agents/caption-critic.md` is your contract (five bars, all must pass).
- `out/2026-12-24/briefs/_shared/caption_burns.txt`: the burn table (`caption_check.py --burns`),
  verbatim. Every move, first-four-words and NEW: name it lists is spent.
- `ledger/captions.json`: the last 12 entries (anti-template bar).
- `knowledge/CAPTION_CRAFT.md` and `config/brand.yaml` (voice, banned_phrases, banned_words).
- `out/2026-12-24/claims.json`: claims C24 to C30 ONLY. Facts outside them fail bar 4. Figures in a
  claim's `notes` (8-inch, 6-inch, mileposts 0.0/2.0/11.2) are not claims and must not appear.
- `out/2026-12-24/storyboard.md`: deck header and each slide's COPY block, so the deck-summary line
  describes what the slides really show.
- `out/2026-12-24/briefs/6-2-caption-director-1.md`: the laws both directors wrote under.

## Story locks to hold both candidates to
- No AI, data center, JBER, Chugach, Railbelt supply or gas price tie (no claim supports one).
- C30's two acreage figures as FERC gives them (C30 says land AND seabed), never summed or explained.
- The single ask is a scoping comment by 5 p.m. Eastern, January 15th (C25). Notice dated
  December 16th (C24).
- Check every "exists" / "only" / "still on paper" sentence against C26 to C29 word by word.
- Voice mode is false (house voice). Number first in the first six words.

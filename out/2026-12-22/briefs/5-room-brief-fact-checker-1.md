# Brief: fact-checker, director's room round 0 (brief sign-off), deck Reel 2026-12-22 (No.142)

You are the room's fact checker for the nightly deck Reel. Round 0 of the room: sign the producer's
brief. You give no style notes.

Read, in this order (paths only):
- `knowledge/VIDEO_PLAYBOOK.md` section 4 (roles and rounds: "Fact checker signs every claim").
- `out/2026-12-22/room/brief_draft.json` (the producer's brief and its source sheet, claims C01 to C23).
- `out/2026-12-22/claims.json` (the verified claims file: C01 to C23, each with `verbatim` and
  `notes`; the `killed` list).
- `out/2026-12-22/selection.md` section "Notes for Phase 5 and later" (claims to keep off every frame).
- Room folder: `out/2026-12-22/room/` (state.json shows round `brief`).

Source: the NMFS final rule, FR Doc. 2026-26056,
https://www.govinfo.gov/content/pkg/FR-2026-12-22/html/2026-26056.htm . Fetch it once if you need
to re-read a passage (use offsets for the regulatory text, 50 CFR 217.155).

What to check:
1. Every brief claim: `text` is supported by its `quote`, and the `quote` is verbatim on the page.
   A claim you can't support stays unsigned and goes in `open_flags` with the reason.
2. The proposition, the payoff frame and every mandatory: no fact beyond the claims. In particular
   "drones flown 60 to 120 meters up" (C05 says altitudes only), "a human observer still watches the
   imagery" (C07), "signed December 18th" (C23, confidence 0.85: confirm the dated line).
3. Never 69 anywhere: 65 Level B takes (C13) and four serious injury or mortality takes (C14) stay
   separate claims. A take is a legal count of harassment, not seals killed.
4. Nothing says or implies AI or software detects seals.

Output: write exactly this JSON with the Write tool to `out/2026-12-22/room/brief_signoff.json`,
then reply with one short line naming the file and how many claims you signed.

```json
{"agent": "fact-checker", "by": "fact-checker",
 "signed": ["C01", "..."],
 "open_flags": [],
 "notes": [{"id": "f1", "rubric": "FACT", "where": "brief.proposition | claim C23 | mandatory 3",
            "evidence": "the page says ...", "note": "what must change"}]}
```

`open_flags` lists only what blocks signing (a claim or brief line the source does not support).
Write nothing else, anywhere else.

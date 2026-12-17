# handoff 2026-12-16-velocity-2 (stage 1 done, STOP before any paid take)

## Done (files in out/velocity/2026-12-16-velocity-2/)
- Room opened: `director_room.py init 2026-12-16-velocity-2 --lane velocity` (room at out/2026-12-16-velocity-2/room/, round `brief`). Status printed round_cap 1 at init; check it before the review stage.
- voice_mode pick: standard voice ("voice": false, reason "standard voice").
- narration.json: 5 lines, 87 words, lint `--film` clean. hook_who "Fairbanks", hook_stake "data center" (both said in words 1 to 8). pause_before_s 0.7 on the last line. Three hook_options. `line_claims` maps each line to claim ids.
- copy.json: document_title, deck_summary_line.
- brief.json: written, NOT submitted. Its `fact_check` is empty ({by: "", signed: [], open_flags: [awaiting]}) because no fact-checker signature on the claims came with the brief, and the producer can't sign it.
- beats.json: 5 beats, BUT, THEREFORE, BUT, THEREFORE, payoff b5. NOT submitted (the room is at `brief`).

## Narration lines (sha_of(lines) = 2709408b362749d44ac7f1d4caa4c13c206a7ca998ac77d90a58f073065c7cfc)
1. Five megawatts drawn by a Fairbanks data center would block its land use permit under a proposed moratorium. (C07, C01)
2. Yet the ordinance says the borough plan was last updated in two thousand five, before growing AI demand. (C10)
3. So it also covers data centers over forty thousand square feet, or with five megawatts generated onsite. (C06, C08)
4. Still, the ban would be temporary, through June thirtieth, twenty twenty eight, unless the Assembly extends it. (C09)
5. Now it is on the Assembly's December seventeenth agenda, with a public hearing scheduled for January fourteenth. (C02, C05)

## Next (in order)
1. Orchestrator's fact-checker signs brief.json `fact_check` {by, signed: [C01..C11], open_flags: []}, then `director_room.py submit 2026-12-16-velocity-2 brief out/velocity/2026-12-16-velocity-2/brief.json`, then `submit ... beats .../beats.json`.
2. Fact-checker signs narration.json `fact_check: {by, lines_sha256: <sha above>, open_flags: []}`.
3. Then voice once: `deck_reel.py --film x --measure --copy out/velocity/2026-12-16-velocity-2/copy.json --out x` (5 paid takes), write the takes result.json, `submit voice`.

## Open notes
- Committee of the Whole January 7th (C04) is not in the voice (a third date would break one fact a sentence and the 95 word cap). Put it on screen as a label on the payoff calendar and in the captions, as scheduled.
- Planning Commission 11 to 0 (C11) is not in the voice; a caption may use it ("voted 11 to 0 to recommend approval", no date).
- Pace risk: 87 words plus 1.6 s of gaps. At Sulafat's ~159 wpm the A11 pace (160 to 185 over length minus 0.15) may land just under 160. If measured short of 160, trim a word or two per line before submit voice (needs a new signature), not after.
- Caption writers must not claim: that the ordinance was introduced or passed (only on the December 17th agenda), that it affects the power grid or bills (not in claims), any date of the Planning Commission vote, sponsor first names, or that it covers existing data centers.

## Gemini takes
Post 0 of 18 spent, run 0 of 60 (reel_voice.spent). 18 left for this post.

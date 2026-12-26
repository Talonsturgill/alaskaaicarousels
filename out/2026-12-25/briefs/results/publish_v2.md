# publish_v2: 2026-12-25-velocity-2 (deep learning maps Nome thaw ponds)

Command: velocity_publish.py publish --edition 2026-12-25-velocity-2 --reserve carousel -> exit 0, sent 10, read back ok 10, X slot velocity_2 (live count 5 -> 6 of 10). No alert.
Preflight: shas checked (reel_r4.mp4 dd209c72..., reel_r4_square.mp4 a241d163...). publish resolved reel_r4 itself (room cut-5 released_at_cap). Manifests: reel_r4.mp4 x6, reel_r4_square.mp4 on LinkedIn, X, Telegram, pin.jpg on Pinterest. No reel.mp4 or reel_r3. copy-check OK; credit matches reel_r4.mp4.reel.json (Sankalpa Trailhead, Mylar Man, CC BY 3.0, no web address per precedent). story_guard check: clear on all 10, no override owed. Separate dry run (manifests --video/--square + send --dry-run) passed all 10. Review gate clear (film_review rounds 2).

| platform | status | job_id | request_id | lands (UTC) | read-back |
|---|---|---|---|---|---|
| youtube | ACCEPTED | ec85edb6a9774ca89af5e76be14aac95 | 57c0a8b82af348af92b385fcf7ab07aa | 2026-12-26T20:45:00Z | ok |
| telegram | ACCEPTED | cf18e6ae5bd7459cb268589aabe5fe8c | 44cb00b4482941c8977cbb4a7afcaca2 | 2026-12-26T21:00:00Z | ok |
| bluesky | ACCEPTED | c7bd3769750f4497835d5d53b6d2bf5b | 118d29b3a1c342029483edd98247449e | 2026-12-26T22:30:00Z | ok |
| instagram | ACCEPTED | bb5010a60e6f4372aad07ca8fa1c3798 | 810f6dee7a144ecbbdf2316acac2f34d | 2026-12-26T22:30:00Z | ok |
| pinterest | ACCEPTED | e8f7010a0f4f4abbbe1b577eb184f28a | 4fac88083d4647bbb1bd8cb09afe8f2d | 2026-12-26T23:00:00Z | ok |
| x | ACCEPTED | 61dc410d0b2743efb62e34709748fdba | 64c73233adcf44758d65a4a179b1159a | 2026-12-26T23:15:00Z | ok |
| facebook | ACCEPTED | d5cb70a8c95b438bb5e8c4563367995d | 15addbd7cf6d44fb90ee2ec977e97ea8 | 2026-12-26T23:30:00Z | ok |
| linkedin | ACCEPTED | 17fd6c130861440eac4e6f7a09177cec | 8fb7dc7311c243789e14a4f2098ea08e | 2026-12-27T00:15:00Z | ok |
| threads | ACCEPTED | c19812db593342409eab86452a37581b | effc8fce5df6419b9039e5a162e86759 | 2026-12-27T00:15:00Z | ok |
| tiktok | ACCEPTED | 2b858537fd8a4f09b1c53d5e7d10aa04 | a377d8b5663a4cffa777d8c54bba508b | 2026-12-27T01:15:00Z | ok |

Ledger: velocity.py record --post out/velocity/2026-12-25-velocity-2/post.json -> recorded. made_by: velocity-producer room / copy agent 4_6-6-copy-2; film_review path; track mylar_man_sankalpa_trailhead; map declaration (Nome, conicEqualArea) included; released_at_cap names reel_r4 as unscored, with voice_natural and the 146 wpm pace open and the lettering/square/pin/card fixes not re-judged.
owed --now 2026-12-26T08:00:00Z: alaska_date 2026-12-25, owed 3, recorded 3, missing []. velocity.py log --outcome published written.
Music log (latest per edition): v1 reatch_funk_city, v2 mylar_man_sankalpa_trailhead, v3 calmant (an older v3 bff_simple_hop entry stays, append-only).
Wrap: commit b5838c05c on claude/velocity-2026-12-25 (ledger/velocity.json, ledger/story_guard.json), PR #729 ready, checks guard/offline-contract/ledgers/model-lock green, merged to main as c8af0760.

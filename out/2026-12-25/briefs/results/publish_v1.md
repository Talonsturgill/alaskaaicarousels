# publish_v1: 2026-12-25-velocity-1 (DMV Amendment One update)

Command: velocity_publish.py publish --edition 2026-12-25-velocity-1 --alert deadline:2027-01-04 --reserve carousel -> exit 0, sent 10, read back ok 10, X slot velocity_1.
Preflight: shas checked (reel_r3.mp4 cb85cf4a..., reel_r3_square.mp4 581752ea...); story_guard override present in ledger/story_guard.json; review gate clear (film_review rounds 2); separate dry run (manifests --video/--square + send --dry-run) passed all 10. Manifests: reel_r3.mp4 x6, reel_r3_square.mp4 x3 (LinkedIn, X, Telegram), pin.jpg on Pinterest. No reel.mp4.

| platform | status | job_id | request_id | lands (UTC) | read-back |
|---|---|---|---|---|---|
| pinterest | ACCEPTED | 4dba80d96b2f4b6cbc7e01164c0bb785 | 5485df0ccd324fd2a3998a641b756ff1 | 2026-12-26T20:00:00Z | ok |
| instagram | ACCEPTED | 3a81cbde9fc34513914c128b24901388 | 76caf6aecfb94549801aba085e716f2e | 2026-12-26T17:45:00Z | ok |
| telegram | ACCEPTED | 9fb42ee173eb42ae9b4ba2c296fb35c8 | edc56fbc5e9f44ff85eb2da7ca533b91 | 2026-12-26T09:21:47Z (alert, posted now) | ok |
| youtube | ACCEPTED | 4dca58a8d0a746f0b6f3e846ea1052e9 | 53dc3f77d1af481696a58dcb62df5117 | 2026-12-26T14:30:00Z | ok |
| x | ACCEPTED | 43db56120fb84cbaa163d185e8e66d9e | 4cdf77782e3c43f38eb33a1960fffa22 | 2026-12-26T14:15:00Z | ok |
| tiktok | ACCEPTED | 9f904d3b6b054473ba63b75aed328d2e | 3e7af1a60377405bb6c26f1284b3e05f | 2026-12-26T20:30:00Z | ok |
| linkedin | ACCEPTED | 79ddcbf1e29f46c0a47764178486ce25 | 3932a56fd457429dac52b61952c4486b | 2026-12-26T16:45:00Z | ok |
| bluesky | ACCEPTED | ee78e19ac3e14b049f581cf0981695cf | b5712d59bf264431afb4a3c2af62870c | 2026-12-26T21:15:00Z | ok |
| facebook | ACCEPTED | 6886cb18d0454a5188dbd96325728189 | c28f2dd9a4bd4ee59458ccf934fbdedd | 2026-12-26T19:30:00Z | ok |
| threads | ACCEPTED | 79d9904fc44547a9b5b8a3e19885e6ef | da42bdb6f0ed45a789c4ec3d8a581f6a | 2026-12-26T16:45:00Z | ok |

Ledger: velocity.py record --post out/velocity/2026-12-25-velocity-1/post.json -> recorded (made_by: velocity-producer room / copy agent 4_6-6-copy-1; film_review path; track reatch_funk_city; shipped file unscored, released at cap). Uncommitted in worktree: ledger/velocity.json, ledger/story_guard.json (Wrap commits).
Note: velocity.py owed with no --now reads Alaska date 2026-12-26 and reports Dec 26 editions; at the Wrap pass --now inside the Dec 25 Alaska day.

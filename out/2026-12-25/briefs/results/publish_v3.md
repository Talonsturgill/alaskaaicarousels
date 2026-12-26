# publish_v3: 2026-12-25-velocity-3 (White House memo cites an Alaska case, SOMBER)

Command: velocity_publish.py publish --edition 2026-12-25-velocity-3 --reserve carousel -> exit 0, sent 10, read back ok 10, X slot velocity_3. No alert.
Preflight: shas checked (reel_r3.mp4 f0dbc921..., reel_r3_square.mp4 7634d903...); publish's own manifests resolved to the same r3 files (reel_r3.mp4 x6, reel_r3_square.mp4 on LinkedIn, X, Telegram, pin.jpg on Pinterest). No reel.mp4. Review gate clear (film_review rounds 2). Separate dry run (manifests --video/--square + send --dry-run) passed all 10.
Pre-publish 1: no signed lock forbids naming the offence in captions (locks ban image wording, victims, the 15 to 20 years; spoken line 4 leaves it out by choice). Added one sentence from C14, "The plea was to attempted production and trafficking of child sexual abuse material.", to linkedin, facebook, telegram, youtube; C14 keys added to copy_claims.json. copy-check OK, style_lint clean, caption_gate no blocks or fixes. Backups: scratchpad v3bak.
Pre-publish 2: story_guard override re-recorded (what: "...cites the District of Alaska Herrera case in footnote 7"; why as briefed). Pre-publish 3: no caption says the memo is dated; all say "reported December 22nd".

| platform | status | job_id | request_id | lands (UTC) | read-back |
|---|---|---|---|---|---|
| bluesky | ACCEPTED | 96f0df6f37fc4e06bd4130d82007ec8c | 27c6c111059d44dfa2e6acfdd35c3172 | 2026-12-27T04:30:00Z | ok |
| facebook | ACCEPTED | aa2d3ecd39e848d49a6ae1cfae6a5bff | 172005d380294ae188841f0707bba8f3 | 2026-12-27T02:30:00Z | ok |
| instagram | ACCEPTED | d527ca09fa6f4b0299b022a2e2316825 | 8cf6858ce640453daad02d7c67af6317 | 2026-12-27T00:45:00Z | ok |
| linkedin | ACCEPTED | 036dc2a133d745db94f7cb7992bbfeac | 28efd22ba171427e8368ccc4878d7f21 | 2026-12-27T01:30:00Z | ok |
| pinterest | ACCEPTED | 89fa7a4614054bddaa4f2471a0a547a9 | bec5fa69b74242c8810952aea0c8c7dd | 2026-12-27T01:00:00Z | ok |
| telegram | ACCEPTED | 53bbae29e4ce4039abde61fff07b21bd | 4d21d8aadb9440439a64f6f67b115326 | 2026-12-27T03:15:00Z | ok |
| threads | ACCEPTED | fcc1f24d8b92428bac969121649fbf01 | cdf810bb66ba4873a4eaa15ace345cbc | 2026-12-27T02:00:00Z | ok |
| tiktok | ACCEPTED | 23b3cc7027794ca99bab7c739386b6e4 | b5787238018b4188aa2b94a76730a3e6 | 2026-12-27T02:45:00Z | ok |
| x | ACCEPTED | 9b631c5480ed4bdd8c8e8b13cddf58bc | 4a2cc3f91d43477f9cc39caf774851fe | 2026-12-27T04:30:00Z | ok |
| youtube | ACCEPTED | 7278d61a91ab41e1ae10f89f228a7d9e | 29b971d1c2834c4699b57ec6425e29bd | 2026-12-26T23:30:00Z | ok |

Ledger: velocity.py record --post out/velocity/2026-12-25-velocity-3/post.json -> recorded (first try refused "who has a colon", who reworded). made_by: velocity-producer room / copy agent 4_6-6-copy-3; film_review path; track calmant; shipped file unscored, released at cap. Uncommitted in worktree: ledger/velocity.json, ledger/story_guard.json (Wrap commits).

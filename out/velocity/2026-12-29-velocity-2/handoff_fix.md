# 2026-12-29-velocity-2 fix handoff (round 2, the last judged cut)

Stage done: FIX in the picture. Narration word for word, voice sha 4788f721... unchanged, 0 Gemini takes spent, revoice not used.
Room walked forward from the escalation: beats resubmitted, voice resubmitted (same narration and takes, same sha), plan 67dfb7e4... (validate PASS, 0 hard, 4 notes; preflight 97), animatic measured, `approved` exits 0, round render.
`cut` NOT run. Nothing published or committed. No other edition touched.

## Changes (custom/ and build_plan.py; round-1 copies in the scratchpad were temporary)
- V2Parts: arm solver with `elbow: 'low' | 'hang'` (elbow always hangs below the shoulder, forearm foreshortens on a counter) and `tip` (the fingertip, not the wrist, lands on the target).
- s1a/s5b V2Street: notice reads SITKA DRAFT LAW / DATA CENTER PAUSE from frame 0; she stands at x 880, arms hang straight; she reaches in an arc and flips a larger switch whose toggle goes up, turning green, on "homes"; HEAT, LIGHT, POWER removed. s5b: the notice prints FINAL READING over JAN. 12, her fingertip lands on the 12 on "twelfth" as the ring draws (solid to the last frame); the big FINAL READING tag that ghosted is gone.
- s1b V2Block: the 1 MW block drops toward the camera (scale 1.3 to 1), never crossing 100 TO 300 HOMES; SITKA DRAFT LAW / DATA CENTER PAUSE held from the cut (2.3 s). FINDING B dropped.
- s2b V2Paused (new; V2Build no longer bound): the coded Alaska map, coast tracing, gold pause pins drop on Houston ("growth") and Petersburg ("building"), PAUSES ADOPTED, NO SITKA PROJECT NAMED, pushing 0.94 to 1.0 about Sitka into s3a. Source C15. map.json now declares Houston and Petersburg; geo_check OK.
- s4a/s4b V2Clerk: low elbows; s4b clerk smaller (scale 1.5), ring and MONTHS moved up and right, print at 0.6 of the form, the stamp settles low to the right after "power", never near MONTHS.
- s2a V2Page: resident 50 px lower, bun clear of the square's top edge.

## Attribution fix (after the round-2 render, same round)
- s2b V2Paused: the source line SPONSORS' MEMO (mono 48 px, ice, plated) seats with PAUSES ADOPTED on "data" as one group and holds to the cut (about 2.3 s); PAUSES ADOPTED moved to y 632, NO SITKA PROJECT NAMED to y 732, clear of HOUSTON and the caption card, inside the square window.
- Plan: s2b gets prop lbl-memo, its what_the_viewer_sees and what_it_adds now credit the sponsors' memo (C15), and line l2's claim_ids are C06, C15. The b4 summary and s4b's what_it_adds no longer say the draft sets the 12 months: they credit the sponsors' memo (C05). Plan sha 2a02f7b3..., validate PASS (0 hard, 4 notes), preflight 97, new animatic measured, `approved` exits 0. 0 Gemini takes, music_log "kept".
- Not fixable in the picture: the signed line l4 says "it would pause ... for twelve months", and that 12 months is C05 (the memo). The screen's 12 MONTHS carries no draft attribution.

## Files (out/velocity/2026-12-29-velocity-2/)
- reel.mp4 fe5fd655ef9a6e1ff28d0df9beed024491ffce8e7fe3b55c75f88a19b9034dc3 (29.3 s; sound pass, motion pass; music_log "kept", no second play logged)
- reel_square.mp4 a556dee35ff31c9705b2868651ad1436cdb805e2afd8c3e7372e26eea07f98a7 (window 330:1080; sound pass, motion pass)
- reel_voice_only.mp4 0b60b31785a01e97decf1b8c66c5abb8d48d947072ad94668fd3288edb115017 (voice-only sound pass, motion pass)
- pin-01.jpg unchanged (e9344189...), it shows none of the changed shots.
- judge2/ (every 35 frames) and judge2/square/ (every 88), both indexed; square_sheet.jpg refreshed; judge2_brief.md.
- render/silent.mp4, render/animatic.mp4 (no-log). Track romos_helios, unchanged.

## Refusal to note for the sheet
- The PreToolUse hook refuses even a plain `cp film_review.json film_review_round1.json` by a producer, and a room checkpoint already holds round 1, so nobody makes that copy; judge2_brief.md no longer asks for it.

## Cut command (orchestrator, with the judge's file)
python3 scripts/director_room.py cut 2026-12-29-velocity-2 out/velocity/2026-12-29-velocity-2/reel.mp4 --score out/velocity/2026-12-29-velocity-2/cut_score2.json --stem out/velocity/2026-12-29-velocity-2/reel.mp4.voice.flac --voice-only out/velocity/2026-12-29-velocity-2/reel_voice_only.mp4 --square out/velocity/2026-12-29-velocity-2/reel_square.mp4

## Still weak (honest)
- one_fact_per_sentence is in the signed lines (l1, l4, l5) and can't change: 3 points stay lost.
- The puppet arms are thick and simple; s4b's stamp forearm rises from a low elbow.
- s2b's map sits in the middle third with dark sea above it.
- Captions must not claim: a vote, a pass or a ban; any Sitka data center proposal; homes losing power. Houston and Petersburg only as "the draft notes they recently adopted temporary moratoriums".

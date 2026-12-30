# 2026-12-29-velocity-2 build handoff (Sitka Ordinance 2026-32)

Stage done: BUILD (voice, plan, animatic, render, voice with log, square, voice-only, pin, captions).
`director_room.py cut` was NOT run (orchestrator runs it with the judge's file). Nothing published, committed or pushed.

## Room
- round: render. Plan sha (room) 0dba9464...; animatic measured, `approved` exits 0.
- Voice locked, voice_sha 4788f72157b2410452fd6ed3c5efa31f260878f6cafdea6ceade8b058c0e6cd0, 27.94 s.
- narration.json unchanged (signed, sha 37e7f91d...). Revoices used 0.
- Gemini: 5 paid takes this film (run 43 of 60), all further voicing from cache.

## Files (out/velocity/2026-12-29-velocity-2/)
- reel.mp4 841f575143b13721647d3ca0df367b01718c1822b3f0a2c79689d8b10e58811a (29.3 s, sound pass, motion pass)
- reel_square.mp4 f6ae0981958e12903e1a1a3fd63fe5131d7d783b8155ed074a343d1a1c5de0c4 (window 330:1080, sound pass, motion pass)
- reel_voice_only.mp4 fbc0f922d15cd01662f6166ff19a24a89ae341f2ca0461e14017119f620b1f80 (Pinterest, voice-only check pass)
- pin-01.jpg e9344189a1740019aa6962b708d1835fd2e2b82589f694c1db9c5237ef6b640a, pin_art.png (wordless, hydro island homes)
- captions/*.txt (linkedin, facebook, instagram, tiktok, x, threads, bluesky, telegram, youtube, youtube_title, pinterest, pinterest_title): copy-check OK, caption_gate no blocks, voice_mode check clean, style_lint clean, story_guard clear. Voice mode ON (all but LinkedIn and Pinterest).
- map.json: geo_check OK (map at x -260, y 560, w 1200, K = 1746.98335172788*1.2; SITKA label at local 1076.48, 472.66, the pin point; zoom 1.22 about that point).
- judge/f####.png every 35 frames + index.json; judge/square/ every 88 frames + index.json; square_sheet.jpg.
- render/animatic.mp4 (no-log animatic), render/silent.mp4.

## Track
romos_helios ("Helios" by Romos, CC BY 4.0), real ending, logged (music_log kept). Credit drawn at 27.79 s and in every caption except Pinterest.

## Cut command for the orchestrator
python3 scripts/director_room.py cut 2026-12-29-velocity-2 out/velocity/2026-12-29-velocity-2/reel.mp4 --score <judge file> --stem out/velocity/2026-12-29-velocity-2/reel.mp4.voice.flac --voice-only out/velocity/2026-12-29-velocity-2/reel_voice_only.mp4

## Weak spots (honest)
- Clerk (s4a/s4b): arms read as stiff with wide elbows; s4b stamp arm rises behind the MONTHS tag after the stamp.
- Vertical cut below y 1410 is scenery only (yard, desk drawers, water) because the square window is 330:1080.
- s2b (data center build) and s3a/s3b (map, hydro) have no person; resident carries s1/s2a/s5b, clerk s4, member s5a.
- Preflight 97: one_fact_per_sentence lost on signed line 1 (can't change).
- Square cut: s2a resident's bun touches the top edge.

## Caption writers must not claim
The Assembly took a vote, passed or banned anything; any Sitka data center proposal exists; homes lost power. Attribute findings to the draft ordinance. 4 to 0 and 11 of 16 only with October 21st and the Planning Commission.

# Brief: video-judge, PHASE 5 deck Reel room, PLAN score on the rebuilt animatic (run 2026-12-17, edition 2026-12-17)

You are `video-judge` (/home/user/alaskaaicarousels/.claude/agents/video-judge.md). Stage: "plan" (plan and animatic, the gate to the final render). You did not plan this film. Score once and end.

Room state: round room, attempt 2, round_cap 1 (review cost is over cap), so this score is the room's last look: the room releases at your score. That changes nothing about how you score: when in doubt the answer is no, and your failing items become the director's fix list for the render.

Read:
- /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md sections 7, 8 (the rubric, all 27 items and every hard fail id) and 9 only
- Scene plan (11 shots, 34.36 s, validate PASS): /home/user/alaskaaicarousels/out/2026-12-17/room/scene_plan.json
- Voice timing (locked voice, 32.37 s, 92 words): /home/user/alaskaaicarousels/out/2026-12-17/room/voice_timing.json
- Narration as locked (line 4 re-voiced on the fact-checker's fallback): /home/user/alaskaaicarousels/out/2026-12-17/reel/narration.json
- Beats: /home/user/alaskaaicarousels/out/2026-12-17/room/beats.json
- The first look's accepted notes and the director's answers (what this rebuild was meant to fix): /home/user/alaskaaicarousels/out/2026-12-17/reel/review/room1-debate.json
- Stills index (read it FIRST; 16 full-size frames, 0.0 s to the last frame, each with the words under it; any size, edge or detail you score names the frame file you read it from): /home/user/alaskaaicarousels/out/2026-12-17/reel/build/stills/index.json
- Contact sheet (order and rhythm only, never a size): /home/user/alaskaaicarousels/out/2026-12-17/reel/build/animatic.mp4.sheet.jpg
- Measured animatic checks (sound: -16.0 LUFS integrated, true peak -1.3 dBTP, voice 16.7 dB over music; motion: 11 compositions, dominant 13 percent, live motion median 4.49 percent, opening 4.28 percent): /home/user/alaskaaicarousels/out/2026-12-17/room/animatic.json and /home/user/alaskaaicarousels/out/2026-12-17/reel/build/animatic.mp4.checks.json
- Map declaration (schematic route, labels from the gazetteer): /home/user/alaskaaicarousels/out/2026-12-17/reel/build/map.json

Context: a code-drawn nautical chart of upper Cook Inlet with a schematic cable route and a dollar bar; no characters, so judge C rules against the props that act (brass dividers, drafting hand and pencil, capital-list slip, revision cloud, parallel rule, clamp, answer cards, tray). The animatic is the real voice and the real music bed ("Laser Pointer" by Wontolla, CC BY 4.0) at -16 LUFS, so A1 can be read from the measured animatic. Known open items you check on their merits, not excused: the stake "needs $142.3 million" ends at 4.0 s in the locked voice (H3), and the payoff hold is 2.51 s after the last word.

Hard fail ids: n/a only for A3, M1, T1, T4, T5 and D4 at this stage (A1 is measured on this animatic; check it).

Write your JSON (the agent file's schema exactly: "judge": "video-judge", "stage": "plan", all 27 items with pass and evidence, every hard fail id in hard_checked, each fail also in hard_fails; do not total points) with the Write tool to:
/home/user/alaskaaicarousels/out/2026-12-17/reel/review/room2-video-judge.json

Read only the files named here. Write only that JSON; never edit, render, voice, submit, commit or publish, never spawn agents, and never touch the deck slides or anything under /home/user/alaskaaicarousels/out/2026-12-17/slides, /home/user/alaskaaicarousels/out/2026-12-17/render or /home/user/alaskaaicarousels/out/2026-12-17/final. Your final message is one line: the file path and your headline.

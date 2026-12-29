# Deck Reel 2026-12-28, BUILD pass 2 (after the first look). Owner is waiting: one clean pass.
Repo /home/user/alaskaaicarousels, edition 2026-12-28, lane deck. Kit sheet: knowledge/PRODUCER_KIT.md. History: out/2026-12-28/room/handoff.md, original brief briefs/6-10-velocity-producer-1.md (its locks and house rules still hold).
1. `python3 scripts/director_room.py submit 2026-12-28 debate out/2026-12-28/briefs/results/reel_room1_debate.json` (moderator's merge: results/reel_room1_merge.json).
2. Copy results/reel_room1_scene_plan.json to room/scene_plan.json, `submit ... plan`.
3. Rebuild the kit, V147Grid.tsx and the animatic to that plan exactly. Voice is locked: no words changed, no Gemini takes spent, same track.
   - Fact flags f1 and f2 must be visibly fixed on the cards.
   - Text a viewer must read is 48 px or larger, no sway on documents being read, no label overlapping another mark, picture change on each So/But/Yet word, Alaska outline complete before 2.2 s.
   - Look at full-size stills of every shot yourself before submitting, and fix what is wrong there.
4. `submit ... animatic`, rebuild stills/index.json so it lists only current stills, append to room/handoff.md.
Stop there: a fresh video-judge scores the plan with briefs/reel-room-video-judge-1.md. If that brief names shots or stills that no longer exist, correct those names in it.
Build so the approved plan can go straight to the final render: write the exact final render and `cut` commands (including the voice-only Pinterest cut) into handoff.md.
Don't touch slides, slides_src, render or assets/js. Never publish, commit or push. Report at most eight lines.

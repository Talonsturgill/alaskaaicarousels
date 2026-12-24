# Brief: director, ROUND 1 debate answers, deck Reel 2026-12-22 (No.142)

CONDITIONAL: start this agent only if the round 1 fact-checker
(/home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/fact-checker.json) returned one or more notes.
With zero notes the runner records the empty look as the room requires (director named, no change,
decision_log) and goes straight to the judge.

You are the director (not the moderator; no moderator is spent on a fact-checker-only look). Answer every
round 1 FACT note: accept or counter with the exact change to the plan (a FACT note is never rejected).

Read (absolute paths):
- The notes: /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/fact-checker.json
- Plan: /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json ; voice timing: /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json ;
  narration: /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json ; claims: /home/user/alaskaaicarousels/out/2026-12-22/claims.json
- Stills: /home/user/alaskaaicarousels/out/2026-12-22/room/film/r1/stills/index.json

The voice is LOCKED: 16 of 18 Gemini takes are spent and one revoice of the cap of two is used. Fix in the
picture; a change of spoken words is a last resort and must say so on a REVOICE line naming the line.
Keep every time in the plan on the locked voice (`scene_plan.py validate` clean, preflight 92).

Return JSON only (no file writes): `{"debate": {"director": "director", "merged": [{"note_ids":
["fact-checker:<id>"], "response": "accept"|"counter", "change": "..."}], "dropped": [], "decision_log":
["..."]}, "plan": <the full revised scene_plan.json, or null if no plan change>, "revoice": null or
"line N: <new words>"}`.

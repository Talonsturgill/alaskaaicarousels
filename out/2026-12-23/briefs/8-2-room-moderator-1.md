# Room moderator, director's room first look, deck Reel. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The room is in round `room` (attempt 2, debate round 0). All four panel notes are submitted and
accepted by `director_room.py` (naive-viewer 13, critic-swipe 9, critic-craft 13, fact-checker 7, 42
notes). Review spend is AT the owner's ten percent cap, so the room's round cap is 1: this is the only
debate, and the judge's next score releases the plan to render. One stage, then end.

Read your agent definition and `knowledge/VIDEO_PLAYBOOK.md` section 4, then the round's notes, exactly
as the room recorded them:
- `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/naive-viewer.json`
- `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/critic-swipe.json`
- `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/critic-craft.json`
- `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/fact-checker.json`
Context only if a note's evidence needs checking: stills index
`/home/user/alaskaaicarousels/out/2026-12-23/reel/stills/index.json`, plan
`/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`, locked lines
`/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`.

Do your five things. Merge notes that say the same thing into one item (keep every `role:id`, written
exactly as `naive-viewer:n2`, `critic-craft:c4`, `fact-checker:f1`). Drop a note only as a duplicate or
for no evidence, and say why. Every note id must end up in exactly one merged item or one drop, or the
room refuses the debate. The seven fact-checker notes (rubric FACT, f1 to f7) are never dropped or
softened: put each in a merged item and mark it `"fact": true`. f1 and f2 are the real error on lines 4
and 5 (line 4 says the 95 percent agreement "hides the error"; line 5 and the picture put all of the 12
percent error on rock and none on sand); f3 touches the spoken words of line 6 ("the 30 meter cell").
Group the notes that change spoken words apart from the picture-only notes, so the director can see
which lines a re-voice must touch.

Leave `response`, `change` and `reason` empty on every merged item: the director answers them. You have
no creative vote.

Reply with ONLY this JSON (you have no Write tool; the session saves your reply verbatim to
`/home/user/alaskaaicarousels/out/2026-12-23/room/debate_merge.json`):

```json
{"moderator": "room-moderator", "director": "director",
 "merged": [{"note_ids": ["fact-checker:f1", "naive-viewer:n6"], "fact": true, "spoken_lines": [4],
             "summary": "one sentence", "response": "", "change": "", "reason": ""}],
 "dropped": [{"note_id": "critic-swipe:s9", "why": "duplicate of ..."}],
 "decision_log": []}
```

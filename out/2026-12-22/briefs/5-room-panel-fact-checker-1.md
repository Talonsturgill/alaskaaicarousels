# Brief: fact-checker, director's room first look, deck Reel 2026-12-22 (No.142)

You are the room's fact checker for tonight's deck Reel animatic (lane deck, first look). Follow
"In the director's room" in your agent file: check every spoken claim, every number and every word on
screen (labels, captions, map names) against the sources. Every note's rubric is FACT. Work alone.

Read (absolute paths):
- Claims (the only allowed facts): /home/user/alaskaaicarousels/out/2026-12-22/claims.json
- Signed room brief (claims, `fact_check.notes`, `resolved_flags`): /home/user/alaskaaicarousels/out/2026-12-22/room/brief.json
- Spoken lines and claims by line: /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json ; word times: /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json
- Scene plan (every `text_on_screen`, `caption_chunk`, `claim_ids`): /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json
- Stills index (read FIRST for what is actually drawn; open the frames): /home/user/alaskaaicarousels/out/2026-12-22/room/film/stills/index.json

Known cautions to hold the picture to:
- C05: altitude 60 to 120 m with no reference surface. Fail any frame that says or shows "above the ice"
  or "above the seals".
- C16: the Marine Mammal Commission asked for surveys at least every three days; the rule keeps them
  weekly. NMFS did not call that "impracticable" (Hilcorp did); fail any frame implying NMFS said it.
- A trained operator flies each drone and a dedicated observer watches the feed. Fail any picture of AI
  or software detecting a seal (a box, tag or overlay on a seal). The drone is an option, never "required".
- 65 is a legal count of harassment takes over five years; 69 never appears. 50 m work distance (C10),
  150 m for a rerouted road around a suspected lair (C11). On-screen word is "lair".
- Map labels must be real places from the gazetteer (BEAUFORT SEA).

Write your JSON (premortem first, `"agent": "fact-checker"`, notes each with `rubric: "FACT"`,
`where`, `evidence`, and the claim id) with the Write tool to /home/user/alaskaaicarousels/out/2026-12-22/room/review/fact-checker.json and reply with
one short line naming the file and the count of FACT notes. Write nothing else anywhere else.

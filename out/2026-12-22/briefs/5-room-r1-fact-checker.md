# Brief: fact-checker, director's room ROUND 1 look, deck Reel 2026-12-22 (No.142)

Start only after the round 1 animatic is accepted (`director_room.py status 2026-12-22` says round
`room`, panel ["fact-checker"]). The full panel read this film once (round 0); every later look is the
fact checker alone, then the judge. Follow "In the director's room" in your agent file: check every
spoken claim, every number and every word on screen against the sources. Every note's rubric is FACT.
Work alone.

Read (absolute paths):
- Claims (the only allowed facts): /home/user/alaskaaicarousels/out/2026-12-22/claims.json
- Signed room brief: /home/user/alaskaaicarousels/out/2026-12-22/room/brief.json
- Spoken lines (line 1 revoiced for your round 0 flag f1) and claims by line: /home/user/alaskaaicarousels/out/2026-12-22/room/narration.json ;
  word times: /home/user/alaskaaicarousels/out/2026-12-22/room/voice_timing.json
- Revised scene plan: /home/user/alaskaaicarousels/out/2026-12-22/room/scene_plan.json
- Stills index (read FIRST for what is actually drawn; open the frames): /home/user/alaskaaicarousels/out/2026-12-22/room/film/r1/stills/index.json
- Your round 0 notes and the director's answers: /home/user/alaskaaicarousels/out/2026-12-22/room/attempts/1/notes/round-0/ and
  /home/user/alaskaaicarousels/out/2026-12-22/room/review/debate.json

Confirm your three round 0 flags are fixed in the frames, not only in the plan: f1 (line 1 now says the
band as "sixty to one hundred twenty meters up", no surface), f2 (no locator inset, pin or place label
anywhere), f3 (survey passes drawn as plain bands, no drone icon). Then hold every frame to:
- C05: altitude 60 to 120 m with no reference surface; fail "above the ice" or "above the seals".
- C16: the Commission asked for at least every three days; the rule keeps weekly. NMFS did not call that
  "impracticable" (Hilcorp did). The new labels COMMISSION ASKED, EVERY 3 DAYS, NMFS FEDERAL RULE and
  NMFS SAID NO must each be supported by a claim id.
- A trained operator flies each drone and a dedicated observer watches the feed. Fail any picture of AI
  or software detecting a seal (box, tag or overlay on a seal). The drone is an option, never "required".
- 65 is a legal count of harassment takes over five years; 69 never appears. 50 m work distance (C10),
  150 m for a rerouted road around a suspected lair (C11). On-screen word is "lair".

Write your JSON (premortem first, `"agent": "fact-checker"`, `notes` a list, each note with `id`,
`rubric: "FACT"`, `where`, `evidence` and the claim id; an empty list if nothing is wrong) with the Write
tool to /home/user/alaskaaicarousels/out/2026-12-22/room/review/r1/fact-checker.json and reply with one short line naming the
file and the count of FACT notes. Write nothing else anywhere else.

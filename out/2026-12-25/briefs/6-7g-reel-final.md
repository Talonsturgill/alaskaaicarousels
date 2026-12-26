# Brief: velocity-producer (deck lane), FINAL render of the deck Reel, edition 2026-12-25
Repo /home/user/alaskaaicarousels. Read the last section of `out/2026-12-25/room/handoff.md` (build commands), then `out/2026-12-25/room/plan_score_2.json`.
1. `python3 scripts/director_room.py submit 2026-12-25 score` with plan_score_2.json exactly as written. It fails; the handoff says the review cap then sends the room to render. Check that `approved` exits 0. If it doesn't, stop and report the exact message. Never edit a score, state file or gate. Do NOT resubmit the plan or animatic: that puts the room back and there is no judge left.
2. Then make these fixes in the picture (the TSX), keeping the plan file unchanged, and list every place the film differs from the plan in the handoff:
   - T4: ILLUSTRATION tag to y 250 to 322 on every frame, everything below shifted about 110 px, still clear of captions and the bottom safe zone, and fully inside the LinkedIn square crop.
   - Label PERMAFROST SEISMIC PHASE becomes two lines, GEOMETRIC PHASE / OF SEISMIC NOISE (s1a, s1b, s5b). +0.12 RAD stays 90 px or more.
   - s2a: light the two UAF authors in their true places in the author order (check C06 in out/2026-12-25/claims.json yourself, the judge says 2nd and 4th).
   - s3a: drop the second figure's nod at 16.04 s.
   - s4a: MAINLY THE GROUND lands on "ground" (21.02 s), holds to 24.4 s, and is never up with the network line or the date.
   - s3b to s4a: move the cut to 19.92 s only if the plan file and room allow it, else leave it.
3. Final build with the handoff's commands: render, voice with --square-out, pin (deck lane), then sound_check, motion_check on both files, geo_check, room `cut` WITHOUT --score.
LOCKED: words, voice takes, track, no new Gemini spend. Fact locks: 0.06 rad never beside, half of or subtracted from 0.12; near Fairbanks, not in it; no AI claim; no cause for September 2027; no hardware or station positions.
4. View full-size frames of every shot in both shapes. Write stills indexes for both with each file's sha. Append to the handoff: files, shas, checks, music credit line (track, artist, licence, no web address), open items, next command. The deck slides are being changed by another agent: touch only the Reel's files. Don't commit, push or publish.
Reply in ten lines or fewer.

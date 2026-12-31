# Deck Reel BUILD, third pass at the voice lock (2026-12-30, lane deck)
Read out/2026-12-30/briefs/5-4b-velocity-producer-1.md in full (it still binds, including where to STOP), then
out/2026-12-30/room/handoff.md, both "BUILD stage" sections. You start at the voice lock.
- Lines 4 and 6 were reworded and room/narration.json is signed (sha 494b8ccf...). 96 words. The 95-word lint line is velocity only
  (director_room.py checks it only for lane velocity) and the deck lane isn't bound by it. Keep the pronunciations and the 0.55 pause.
- Voice lines 4 and 6 only (2 takes, one retry each at most); 1, 2, 3 and 5 stay cached. Submit voice. Never time-stretch or trim takes to pass.
  A NO VOICE exit 3 while another film saves takes is worth one retry after 20 s.
- If it locks, carry on through plan and animatic to the 5-4b stop. If not, record per-line seconds and stop.
- Line 4 now says "all four pages": the picture may show four pages with the words absent, never DNR weighing the paper.
Append to handoff.md, return at most ten lines.

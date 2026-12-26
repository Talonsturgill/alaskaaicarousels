# Brief: velocity-producer, SCRIPT stage, edition 2026-12-25-velocity-2 (deep learning maps Nome thaw ponds)

Read `/home/user/alaskaaicarousels/out/2026-12-25/briefs/ctx/velocity_script_common.md` first and follow it.
Edition `2026-12-25-velocity-2`, lane velocity, worktree `/home/user/velocity-worktree`.
Story, stakes, who: `out/velocity/2026-12-25-velocity-2/pick.md`. Facts: `out/velocity/2026-12-25-velocity-2/claims.json` (C01 to C13, all PASS).

## Locks (from claims notes and pick.md; break none)
- Abstract only. No pond count, pond area change or year-by-year trend (killed). Say "2012 to 2023" (C06).
- "minimal training data" (C03), never "a small amount". "in Nome, Alaska" (C04), never "near Nome".
- Precision 0.88 (C08) is always paired with F1 0.70 (C09) and an honest line that the detector still misses
  ponds. Never state a recall figure.
- Infrastructure: only as the authors' framing for Arctic regions (C11, "the authors call it ..."). Never claim
  risk to any Nome road, runway or building (killed), and never "easily transferable" (killed).
- Funding: name the Cold Regions Research and Engineering Laboratory and the Broad Agency Announcement
  Program (C12). Never "Army" or "Army Corps" (killed). No author is Alaska-based (C13 notes); don't imply one.
- Tonight's DECK lead is a Fairbanks permafrost seismic paper with no AI: never mention Fairbanks, seismic
  sensing or that paper. Different place, method and source.
- Map labels only from `assets/geo/ak-gazetteer.json` through `scripts/geo_check.py` (build stage); in the
  beats, plan a Nome-area tile with ponds over the years and a 30 to 50 cm pixel at true scale (C07).
- Voice mode is TRUE for this edition's captions only (not LinkedIn or Pinterest); the narration stays the
  standard house voice. Note that in handoff.md for the caption writer.

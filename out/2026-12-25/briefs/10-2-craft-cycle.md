# Brief: phase-runner, Phase 10 after the scorer, then the ONE owed craft cycle. Run 2026-12-25, No.144
Read `prompts/run/phase_10.md` (or the file that holds Phase 10) and the last entries of `out/2026-12-25/HANDOFF.md`. The scorer's report is saved verbatim at `out/2026-12-25/score_report.json` (8.18 against 8.0 at round 3, art 7). Never edit its scores.
1. Run ship_gate and follow what it says about the craft cycle.
2. Do the craft cycle on `artwork_weakest_frames` in this order: 05 (skim ice must read as black ice, not open water), 04 (ground under the wedges), 02 (translucent wedge, reflected water), 06 (empty mid plane, saplings), 01 (spruce boughs). Use the report's fixes. Keep whatever already works; if a frame comes out worse than before, restore it. Look at each at full size and 432 px.
3. Same pass, small truth and legibility fixes:
   - 04's guard tag "TWO FIGURES FROM THE PAPER, NOT ONE SPLIT" is the deck's key caveat: set it at 28 px or more with full contrast, and separate the two wedges enough that 0.06 can't be read as half of 0.12.
   - first comment: the preprint is "background for slide 5" only.
   - caption "from one array": reword so it doesn't count arrays, within the signed facts; rerun caption_check and caption_gate.
   - keep art off the alaskaaihq.com fixture on 02, 03, 04.
   Fact locks: 0.06 never related to 0.12; near Fairbanks; no AI claim about the paper.
4. Re-render, qa, copy_sync, aggregate, plan_drift, tonal_arc, assemble. Record the craft cycle the way the gate wants it, honestly: art_after comes only from a fresh scorer, never from you.
5. Write the brief for a fresh scorer (`out/2026-12-25/briefs/10-3-scorer-2.md`, blind to the old score), commit, push. Return `SPAWN: scorer <path>`.
The film agents are working in out/2026-12-25/room and the velocity worktree: don't touch those. Ten lines or fewer.

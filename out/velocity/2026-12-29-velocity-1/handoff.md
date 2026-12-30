# handoff 2026-12-29-velocity-1 (FIX stage, round 1 notes, STOPPED for the judge; `cut` NOT run, per fix_brief)
Earlier stages: handoff_script.md (script), handoff_build.md (build).

## Done and locked
- Voice, script and claims are the same as before (lines_sha256 63633b38...). No Gemini takes: spent('2026-12-29-velocity-1') stays at (12, 38).
- Plan: build/scene_plan.json, made by build/gen.py (round-1 copies are saved as *_round1.*). validate PASS (notes T6, P2, R7). Preflight 97 (bar 92), --animatic film2.mp4 included.
- Cuts (build/cuts.json): s1c 5.63, s3a 11.61, s5a 22.50, s6 29.40. These are J cuts, so the turn words Still and But lead the new pictures. 7 of 9 cuts are still on the beat grid.
- Cut: cut/film2.mp4 sha256 cc531cdae6beb2804edf9b266c3e7539fefedd9005118273e57485da4cef996e
  cut/film2_square.mp4 9e436bd4c46e53c80f6b2404970afc6ff1b18081c06684269db2552e8d3fc60b
  cut/film2_voiceonly.mp4 fdc59941e52d0ca0dee3dab161e4a9054fb946e0f28e238625f12dc33042ed71
  sound_check and motion_check pass on all three. Music is lfm_cant_stop_my_feet; music_log "kept", so no new play was logged.
- Judge frames: cut/judge2/f####.png (every 35 frames plus f1049) and cut/judge2/square/ (10 frames), with an index.json in each. Square sheet: cut/square_sheet2.jpg.

## What changed (custom/*.tsx)
- T4: the s3b cards are placed by an arm solver inside x 120 to 900. ONE LINE OUT is centred at x 680. The notebook title and NEARLY THREEFOLD are smaller. The ruler ends at x 840, with 1.0 PERFECT drawn right-aligned at x 895.
- Lettering: the s6 card is redrawn. The PRELIMINARY stamp lands at the top of the card, above CONFERENCE PAPER / POSTED DECEMBER 27TH, and never touches them. The card leaves at 33.25 s, before the credit appears, so nothing sits under the credit in the tall cut or the square.
- Arms: the long tube arms are gone. In s1b the planner leans in from behind the table, with shoulder, elbow and hand. s1c has no hand. s2 shows the planner from straight above (head, shoulders, a jointed arm that pulls back on a foreshortened path). In s5a his hand slides the 800-bus card in. s6: the authors' hand, in a grey sleeve with an elbow, holds a rubber stamp, presses on "early", lifts and leaves sideways.
- Stake, shown only in the picture: small houses on the spurs go dark with the stretch on "blackout" in s1a and light back up when the block is placed in s1b.
- 11.2 s: the cut now lands at 11.61, and the ML model and its board switch on at "machine". s4 title: PREDICTION SCORE / AUROC. 1.0 PERFECT comes from claim C14.
- Plan text: s5b entrance is E1. Each cast member has its own objective and obstacle. The planner's role now covers setting the grids down. New cast entry: authors (l6, "the authors"), who do the stamping, so the planner keeps his own job.

## Next step
Room status: round cut, review_round 1, round_cap 2, next "render again and run cut". I did not run `submit plan` or `submit animatic`, because the room did not ask for them. room/scene_plan.json is still the round-1 plan, and build/scene_plan.json is the plan this cut was made from.
The orchestrator runs: director_room.py cut 2026-12-29-velocity-1 out/velocity/2026-12-29-velocity-1/cut/film2.mp4 --stem out/velocity/2026-12-29-velocity-1/cut/film2.mp4.voice.flac --voice-only out/velocity/2026-12-29-velocity-1/cut/film2_voiceonly.mp4 --square out/velocity/2026-12-29-velocity-1/cut/film2_square.mp4 (add --score after the judge reads it).

## Open notes
- Caption cards for long chunks, e.g. "spread, it does only" and "Still, on a separate", run about x 100 to 925. They were not flagged in round 1, but they are the kit's captions and sit outside the safe box.
- The houses are illustrative. Captions must not claim homes or customers count, or anything else round 1 listed.
- The pin (pin-01.jpg) has not changed.

## Gemini takes
Post 12 of 18. Run file 38 of 60.

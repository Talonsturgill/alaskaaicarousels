# handoff: 2026-12-31-velocity-1 (wildfire spread models), PRE-JUDGE fix done, waiting for the judge

Room: round `render`, cut_round 0, revoices 0. Nothing was submitted to the room in this fix. The plan, words, voice and track (shaggy_haggard_edn, music_log "kept") are unchanged. No Gemini takes were spent.

Done (all in out/velocity/2026-12-31-velocity-1/):
- Kit reinstalled with the 48 px ILLUSTRATION tag (PlanFilm TAG_PX 48, plate y 252 to 318, x about 505 to 900). I waited for the other film's render to finish before each install.
- build/custom/V1Fire.tsx changes:
  - s2: the NEXT DAY EDGE label moved to baseline y 1058 (leader ends at y 1000), clear of the Aleutians. The brief said 25.9 s, but the label is in s2, at about 3.5 to 4.2 s.
  - s7: the balance now tips the burn pan DOWN on "outweighs" (lerp -5 to -15). Before, it tipped UP, which showed the opposite of the line. PAST DAYS OF BURN label moved to baseline 392.
  - s10: the code window drifts from y 345 to 325 (it used to drift to 310, into the tag). CHECKPOINTS label follows it.
  - s11: the top network nodes moved from y 330 to 372 (they used to sit inside the tag's x range).
- Text sizes checked in full frames: every word is 48 px or more. Labels are 48 to 56, the release record 48 to 60, captions 64, the credit 50 (deck_reel Archivo condensed), the tag 48. Every camera scale is 1 or more.
- RENDER BUG FOUND: with --concurrency 2 the engine left stale frames. Every other frame from frame 995 to the end kept the last caption "License." (it showed as a ghost under the credit in the old cut), plus s13 frames from 936. A render with --concurrency 1 is clean and matches the stills. The cut uses build/silent_final.mp4, rendered with 1 worker. The bad render is kept as build/silent_c2_flicker.mp4. The kit or engine should be looked at (Captions returns null once the last card ends).
- video_kit voice produced the film, square and voice-only cuts. sound_check and motion_check pass on all three and the checks sidecars match the sha256 values.
  - film 8a9d25bbeea74d8be91d4806b5a7655fb59a96178410f0906475560dbf74650a
  - square f53778cb2cac665dd5d67876d6a183352aa39721a41015a50ee0872974aeef01
  - voice-only 38cccc4b041f92fffb14baaeed5d8bcf6b227a385d2c1592b07b08443df7a390
- Pin re-composed. It is byte-identical in pixels to the last one (pin.jpg).
- cut_stills/ resampled: 53 frames covering every shot's first and last second, with the index rebuilt. The old sets are in build/cut_stills_r0 and build/cut_stills_flicker.
- Judge brief /home/user/alaskaaicarousels/out/2026-12-31/briefs/4.6-3-judge-velocity-1.md updated: new sha256 values, the absolute stills index path, and a pre-judge fix section.

Next: the judge scores the cut. Then the orchestrator runs `director_room.py cut ... --score` as written in the judge brief.
Open notes: the music credit starts at 33.0 s while the last caption runs to about 33.12 s, so they overlap for 0.1 s. Line 2 carries three numbers in the signed text (one_fact_per_sentence).
Never claim: 50 m tiles, the slope/EVI/LAI ablations, the Alaska share of the 1,115 fires, that any agency uses these models, that the authors are from Alaska, that anyone can reproduce the results, or that the models were "trained on" all 1,115 fires.
Gemini takes left: 13 for this post.

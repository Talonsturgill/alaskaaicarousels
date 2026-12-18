# Handoff, deck Reel 2026-12-17 (No.140, ciplink-unfunded-share), REBUILD stage (fifth producer): STOPPED at the room's look on the new animatic

Previous handoffs: work/handoff_build4.md (fourth producer), work/handoff_build3.md. The fourth build's files are kept in work/ (make_plan_build4.py, V140Film_build4.tsx, kit_build4.json, scene_plan_build4.json, animatic_build4/, stills_build4/).

## Done and locked
- Re-voice 1 of 2 used (`revoice --to voice --lines 4`, why fact-checker:f1). `deck_reel.py --film x --measure` once: line 4 paid 1 take, lines 1, 2, 3, 5 cached. result.json rebuilt from the cache with work/build_result.py. Voice LOCKED: voice_sha 73bb5973...b30a, 32.37 s, 92 words.
  | line | seconds | take |
  |---|---|---|
  | 1 | 6.11 | 8031333f41a98f900a06.wav |
  | 2 | 5.38 | 398ebf4136b1642a56dc.wav |
  | 3 | 6.77 | c75cf35a1ab835a80ff9.wav |
  | 4 | 4.79 | 5adae01bf30c423fd438.wav (new) |
  | 5 | 7.67 | eff565036de35f112b69.wav |
  Line 4 heard: "So firms must turn in their answers by December 22 to pre-qualify for the work." (firms, December 22nd, prequalify all right.)
- Plan VALIDATED and submitted: out/2026-12-17/reel/scene_plan.json, plan_sha 8c054967...701b, 11 shots, 34.36 s, validate PASS 0 notes. Built by build/make_plan.py (now 11 shots, char() takes objective and obstacle, links BUT BUT THEREFORE BUT END, summ[3] = the signed b4 summary, kit tag ""). Cuts: s1 0.0, s2 4.41, s3 6.29, s4 10.617, s5 12.15, s6 15.22, s7 19.16, s8 20.679, s9 24.15, s10 26.194, s11 29.79.
  Music: `video_kit.py music --voice` kept **wontolla_laser_pointer** ("Laser Pointer" by Wontolla, CC BY 4.0, skip 238.54 s, real ending on the last frame). Its snap put s4 inside "authority" and s10 inside "include"; work/unsnap.py moved those two back to word onsets (debate: no cut inside a word). 5 of 10 cuts stay on beats. Re-run make_plan with `--keep-cuts` from now on (it keeps these cuts and the music).
- film_preflight (with --animatic): PASS, estimate 97. Only fix left: stake_line (hook_stake "needs $142.3 million" ends at 4.0 s in the locked voice; cannot change without words).
- Animatic: out/2026-12-17/reel/build/animatic.mp4 (+ .voice.flac stem, .checks.json, .sheet.jpg, silent animatic_silent.mp4). Sound pass: -16.0 LUFS, TP -1.3 dBTP, voice over music 16.7 dB, 6 effects. Motion pass: 11 compositions [4.5, 2.0, 4.0, 1.5, 3.0, 4.0, 1.5, 3.5, 2.0, 4.0, 4.5] s, none over 4.5, dominant 13 percent, live motion median 4.49 percent, opening 4.28 percent. `submit plan` and `submit animatic` accepted (round room, attempt 2).
- Stills of every shot: out/2026-12-17/reel/build/stills/ (index.json), frames 0, 40, 81, 89, 125, 180, 300, 355, 445, 560, 615, 705, 770, 870, 975, 1030; half-size crops of y 200 to 1300 in build/look2/. Frames 81 and 89 show $142.3 MILLION, the bracketed cost share and the dividers before 3.0 s.

## Next step (what `director_room.py status 2026-12-17` prints)
Round room, attempt 2: "first look: naive-viewer, critic-swipe, critic-craft and fact-checker ... then video-judge scores (`submit score`)". `approved` exits 1 (round room). Those are separate agents; I stopped here.
After approval, render and cut (paths current):
1. `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-17/reel/build/custom`
2. `python3 scripts/video_kit.py render --engine out/velocity/engine/video-engine --film out/2026-12-17/reel/build/film.json --out out/2026-12-17/reel/build/reel_silent.mp4`
3. `python3 scripts/video_kit.py voice --film out/2026-12-17/reel/build/film.json --silent out/2026-12-17/reel/build/reel_silent.mp4 --copy out/2026-12-17/reel/copy.json --out out/2026-12-17/reel/reel.mp4 --edition 2026-12-17 --square-out out/2026-12-17/reel/reel_square.mp4` (deck lane: no --lane velocity; no --no-log)
4. `python3 scripts/director_room.py cut 2026-12-17 out/2026-12-17/reel/reel.mp4 --stem out/2026-12-17/reel/reel.mp4.voice.flac --square out/2026-12-17/reel/reel_square.mp4` (no --score)
If the plan changes: `python3 out/2026-12-17/reel/build/make_plan.py --keep-cuts`, `scene_plan.py validate ... --voice out/2026-12-17/room/voice_timing.json`, then `video_kit.py prep --plan out/2026-12-17/reel/scene_plan.json --kit out/2026-12-17/reel/build/kit.json --copy out/2026-12-17/reel/copy.json --out out/2026-12-17/reel/build/film.json`, a new animatic, `submit plan`, `submit animatic`.
Sheet correction: PRODUCER_KIT's video_kit table says `voice --film V.mp4 --silent`; the CLI takes `--film film.json --silent <silent.mp4>` (`--silent` needs a value).

## The picture (shots)
s1 0.0 wide: frame 0 = the stake. Chart strip (whole magenta cable, ANCHORAGE), dollar bar FEDERAL (ink) / SECURED (gold, legend swatch) / empty dashed segment, $142.3 MILLION 96 px under it, the drafting hand holding brass dividers at the segment's left end. ENERGY AUTHORITY COST SHARE bracket and a pencil leader to the cable draw on "energy"; the dividers step across the segment on "needs" (points land 2.68 s, stamp), then park off the label; STILL TO BE FOUND on "more". Creep 1.00 to 1.035.
s2 4.41 overhead: full chart, ANCHORAGE, KENAI, Cook Inlet on "Inlet", SCHEMATIC ROUTE, / NOT AS SURVEYED (upper left, lower left is taken by KENAI and the cable), cable glows on "link".
s3 6.29 insert: FY2028 PROPOSED CAPITAL PROJECTS slip drops on "governor's" (paper sfx), ENERGY AUTHORITY rows type on "list", two rows light gold on "two".
s4 10.617 medium: pull back, sepia cloud rings the empty row on "none", NONE FOR THE LINK on "link".
s5 12.15 close: empty segment ($142.3 MILLION inside) over the parallel rule; AUTHORITY prints on the rule on "authority"; the hand draws the course line under and past the segment on "wait"; the segment outline pulses on "full".
s6 15.22 insert: kraft calendar band, dashed slot with the magenta coil; THE AUTHORITY'S AIM on "aims"; the hand pushes the brass clamp shut on "lock" (click); CABLE PLANT CAPACITY on "plant"; 2027 at 120 px on the first "twenty"; slot stays dashed; course line runs into the slot.
s7 19.16 pov: sheet tilted (rotateX 32 to 25 degrees, perspective 1400 px) on the walnut table; course line from the gold fix to the 2027 slot; RESPONDENT and RESPONSE cards at the lip of the AUTHORITY tray drop in on "turn" (drop sfx).
s8 20.679 close: gold fix on the course, empty $142.3 MILLION segment kept at the top, DECEMBER 22ND 90 px stamps on "22nd" (stamp), course inks on toward the 2027 slot on "prequalify". Slow push in.
s9 24.15 insert: big empty segment, the hand (2x) sets its pencil on the far end on "options" (hook_answered_at_s).
s10 26.194 medium: pencil leaders from the segment to STATE MONEY on "state" and USDA AND DOE LOANS on "federal".
s11 29.79 wide, frame 0's framing and layout, no camera move: leaders to ITS OWN BONDS on "own" and STATE BONDS, pencil lifts at 31.85 s (chime), blank dashed row under the list; hold 2.51 s to the last frame.
Below y 1270 the frame is bare paper on every shot; the ILLUSTRATION tag is drawn at 48 px at x 120, y 244 to 304 on a bare paper header row; no watermark, kit tag "".
Light: s2, s4, s6, s8 and s10 sit 9 percent darker (further from the table lamp). Without it motion_check found 1 cut in 10 (the bare paper bands are 37 percent of the frame), so each setup changes the light as well as the scale.

## Where I departed from the debate, and why
- Payoff hold 2.51 s, not 3.0: L1 in validate refuses a length more than 2.0 s after the last word (32.37 + 2.0), so length is 34.36, not voice end + 2.7. The pencil lifts on the second "state" (31.85 s), not on the last "bonds" (that would leave 2.2 s). Craft minimum is 2.5 s.
- 11 shots, not 10: line 5 needs three shots so no composition runs over 4.5 s (s9 insert, s10 medium, s11 wide). s1 ends at "build" (4.41) for the same reason.
- s9 is not a 2.2x zoom of the sheet and s3 is not 2.5x: at those scales the 48 px text runs outside x 120 to 900 or clips. s9 and s10 are their own close compositions of the same segment; s4 is 0.84 to 0.80 so the slip's 60 px type stays 48 px.
- SECURED is a gold legend swatch on the STILL TO BE FOUND row: at 48 px the word does not fit the 121 px gold length, and the layout gives it no other row.
- Right-aligned text ends at x 886 so the s1 creep (to 1.035) keeps it inside 900.

## Map declaration
out/2026-12-17/reel/build/map.json unchanged, `geo_check.py check` OK. Projection conicEqualArea parallels [55,65], rotate [154,0], center [0,50], scale 54150, translate [18356.81, 20194.97]. Labels ANCHORAGE, KENAI (gazetteer points), Cook Inlet (area). On screen they are placed by the same transform from those points (strip at scale 0.4 in s1 and s11, full chart at 0.82 to 0.88 in s2). Cable: schematic bowed route, 35.0 statute miles, drawn whole as one uniform magenta line in s1, s2 and s11 only (the coil in s6 stands for it), labelled SCHEMATIC ROUTE, NOT AS SURVEYED in s2. No landfall town.

## Track and credit (as printed by deck_reel)
Music "Laser Pointer" by Wontolla (auboutdufil.com) / Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video. It carries domains: whoever writes the credit lines strips them (brief). No end card in the film.

## Narration as spoken
1. Alaska's energy authority needs $142.3 million more to build the Cook Inlet power link.
2. But the governor's December 15th capital list carries two energy authority lines, and none for the link.
3. Still, the authority says it won't wait for the full sum. It aims to lock in a cable plant slot in twenty twenty seven.
4. So firms must turn in their answers by December 22nd to prequalify for the work.
5. Now its options include more state money and federal loan programs. They also include more of its own bonds and state bonds.

## Open notes
- Every on-screen number is in claims.json: 142.3 (C49), FY2028 (C78, C61), 19 (C61), 2027 (C51), December 22nd (C44). The 206.5 and 64.2 figures are gone; the bars stay in proportion to C47, C48, C49.
- Motion margins are thin (live median 4.49 percent against 4.0, s1 to s2 and s3 cuts measured well above the cut bar). A rebuild that removes camera moves or the per setup light can fail motion_check.
- PREFLIGHT stake_line stays failed (3 points) because the stake words end at 4.0 s in the locked voice.

## A caption writer must not claim
No CIPLink link to data centers or AI, no "pair" of cables, no landfall town, no conference time, no derived percent, never "out to bid", "cable makers", "cable suppliers", "installer" or "call for qualifications"; never cite C111 for who responds (the Reel says "firms"); the options list stays open ("include", never "must"); C51 stays an intention ("says", "aims"); C61 only as the December 15th list's content. The route on screen is schematic. Nothing from claims.json "killed".

## Budget
`reel_voice.spent('reel')` = (14, 19): 4 takes left this post, 41 this run. Revoices used 1 of 2. The animatic voicing paid nothing.

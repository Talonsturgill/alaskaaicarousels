# Handoff, deck Reel 2026-12-17 (No.140, ciplink-unfunded-share), BUILD stage (fourth producer): STOPPED at the room's panel look on the animatic

Previous handoff (build 3 and the phase runner's update) is kept at work/handoff_build3.md.

## Done and locked
- Voice LOCKED (round voice passed). `deck_reel.py --film x --measure` once: lines 1 and 3 paid 2 takes, lines 2, 4, 5 cached.
  result.json rebuilt from the cache with work/build_result.py (replaces the sign3 result). voice_sha 9103e752bbdb...cde7, 33.9 s, 95 words.
  | line | seconds | take |
  |---|---|---|
  | 1 | 6.11 | 8031333f41a98f900a06.wav |
  | 2 | 5.38 | 398ebf4136b1642a56dc.wav |
  | 3 | 6.77 | c75cf35a1ab835a80ff9.wav |
  | 4 | 6.32 | 793cefe950f178138444.wav |
  | 5 | 7.67 | eff565036de35f112b69.wav |
  Heard: "...142.3 million more to build the Cook Inlet Powerlink." / "...December 15th capitalist carries..." / "...the full sun... in 2027." / "...December 22 to pre-qualified..." / line 5 exact. Room accepted the takes.
- Plan VALIDATED and submitted: out/2026-12-17/reel/scene_plan.json (plan_sha 93c94d93...a05f), 10 shots, 35.2 s, scene_plan validate PASS 0 notes.
  Built by out/2026-12-17/reel/build/make_plan.py (writes scene_plan.json, build/kit.json, build/custom/V140Times.ts; `--keep-cuts` keeps the snapped cuts and music).
- Music: `video_kit.py music` picked and logged **wontolla_laser_pointer** ("Laser Pointer" by Wontolla, CC BY 4.0), real ending on the last frame, skip 237.7 s, 9 of 9 cuts on beats.
  Length went 33.9 to 35.2 s because deck_reel needs line 5's take + 0.3 s + 1.0 s tail; I re-ran `music ... --no-log` for the new length and it kept the same track.
- film_preflight: PASS, estimate 95 (with --animatic too). Fixes left: stake_line (voice_timing puts "million" at 3.54 to 4.0 s, so hook_stake "needs $142.3 million" ends at 4.0 s; film.json's own alignment has "needs" at 2.68) and length_l3 (35.2 s > 35). plan.stake.words is "Alaska's energy authority needs" because H3 in validate refused the full stake (said by 3.997 s).
- Animatic: out/2026-12-17/reel/build/animatic.mp4 (+ .voice.flac stem, .checks.json, .sheet.jpg). Sound pass: -16.0 LUFS, TP -1.6 dBTP, voice over music 16.8 dB. Motion pass: 6 compositions, dominant 21 percent, live motion median 7.1 percent, opening 5.4 percent.
  `submit plan` then `submit animatic` accepted: room is now round `room`, attempt 1.
- Stills of every shot: out/2026-12-17/reel/build/stills/ (index.json), frames 0,100,180,290,355,445,555,625,770,880,1055; half-size copies and contact sheets in build/look/.

## Next step (what `director_room.py status 2026-12-17` prints)
round room: "first look: naive-viewer, critic-swipe, critic-craft and fact-checker each write notes alone (`submit notes ROLE`), room-moderator merges and the director answers (`submit debate`) ... then video-judge scores (`submit score`)".
This lane is deck, so the room DOES take a panel look on the animatic (the velocity skip does not apply). `director_room.py approved 2026-12-17` exits 1 (NOT APPROVED: round room). Those are separate agents; I stopped here. After approval: render (build/film.json is current), `video_kit.py voice --film out/2026-12-17/reel/build/film.json --silent <reel_silent.mp4> --copy out/2026-12-17/reel/copy.json --out out/2026-12-17/reel/reel.mp4 --edition 2026-12-17 --square-out out/2026-12-17/reel/reel_square.mp4` (note: --film is film.json, --silent is the mp4), then `director_room.py cut 2026-12-17 out/2026-12-17/reel/reel.mp4 --stem out/2026-12-17/reel/reel.mp4.voice.flac --square out/2026-12-17/reel/reel_square.mp4` without --score.
Render recipe: `python3 scripts/video_kit.py install --engine out/velocity/engine/video-engine --custom out/2026-12-17/reel/build/custom` then `video_kit.py render --engine out/velocity/engine/video-engine --film out/2026-12-17/reel/build/film.json --out out/2026-12-17/reel/build/reel_silent.mp4`. If the plan changes: `python3 out/2026-12-17/reel/build/make_plan.py --keep-cuts`, validate, `video_kit.py prep --plan out/2026-12-17/reel/scene_plan.json --kit out/2026-12-17/reel/build/kit.json --copy out/2026-12-17/reel/copy.json --out out/2026-12-17/reel/build/film.json`.

## The picture (shots)
s1 0.0 dollar scale under a chart strip with the whole cable; dividers open across the empty segment on "needs", $142.3 MILLION lands, STILL TO BE FOUND on "more". s2 4.78 wide chart of upper Cook Inlet, Cook Inlet label, cable glows on "link". s3 6.66 the FY2028 proposed capital projects slip drops on the chart, AEA rows type in, two rows light gold on "two". s4 10.42 sepia revision cloud rings the empty row, NO CIPLINK LINE on "none". s5 12.30 AEA parallel rule and pencil draw the PROCUREMENT course past the empty segment on "wait", chart window below. s6 15.59 cable plant time band, magenta coil in a dashed reserved slot, brass clamps on "lock", AEA'S AIM dead reckoning mark, SUBMARINE CABLE MANUFACTURING CAPACITY, 2027 on "seven". s7 19.35 chart pushed in, CABLE SUPPLIER and INSTALLER answer cards travel in. s8 21.23 cards drop into the AEA tray, gold fix DECEMBER 22ND, EXPRESSION OF INTEREST, THEN A LIMITED RFP. s9 26.40 insert on the empty segment, OPTIONS INCLUDE, STATE CAPITAL APPROPRIATIONS, USDA AND DOE LOAN PROGRAMS. s10 30.63 payoff hold (4.6 s, no camera move) on frame 0's framing, AEA BONDING AUTHORITY, GENERAL OBLIGATION BONDS, a blank dashed row keeps the list open.
Below the square window (9:16 only) the chart continues and drifts slowly: that drift is what carries the motion check.
Effects (6): stamp on $142.3, paper on the slip, click on "lock", drop into the tray, stamp on 22nd, chime on the payoff.

## Map declaration
out/2026-12-17/reel/build/map.json, `geo_check.py check` OK. Projection conicEqualArea parallels [55,65], rotate [154,0], center [0,50], scale 54150, translate [18356.81, 20194.97] (akProject with the map at x -19257.32, y -9275.43, w 30996.29).
Labels: ANCHORAGE, KENAI (gazetteer points), Cook Inlet (area, inside its extent). Relief and coast from assets/geo/ak-cookinlet-dem in the same projection (build/chart.py). The cable is a schematic bowed route between the west shore south of Beluga and the east shore north of Nikiski, 35.0 statute miles of arc, 100 percent over water (build/cable.py), drawn whole as one uniform magenta line on every chart view, labelled SCHEMATIC ROUTE, NOT AS SURVEYED. No landfall town is labelled.

## Open notes
- MUSIC CREDIT: the rotation picked Wontolla, not Kevin MacLeod. The credit deck_reel writes is: Music "Laser Pointer" by Wontolla (auboutdufil.com) / Licensed under CC BY 4.0, creativecommons.org/licenses/by/4.0 / Trimmed and mixed for this video. It contains domains, so whoever writes credit lines must strip them per the brief. The film itself has NO end card (L1 refuses an outro), so there is no end card frame to check; the credit is in <video>.reel.json only.
- The money is only on the dollar scale; the cable is never partitioned or coloured by money. Every number on screen is in claims.json: 206.5, 64.2 (C47, C48), 142.3 (C49), FY2028 and Round 19 (C61), 2027 (C51), December 22nd (C44).
- The kit's ILLUSTRATION tag sits over the chart near Anchorage on chart shots (it is fixed by the kit).

## A caption writer must not claim
No CIPLink link to data centers or AI, no "pair" of cables, no landfall town, no conference time, no derived percent, never "out to bid", "cable makers" or "call for qualifications"; the options list stays open ("include", never "must"); C51 stays an intention ("says", "aims"); C61 only as the December 15th list's content, never a permanent "unfunded". The route on screen is schematic.

## Narration as spoken
1. Alaska's energy authority needs $142.3 million more to build the Cook Inlet power link.
2. But the governor's December 15th capital list carries two energy authority lines, and none for the link.
3. Still, the authority says it won't wait for the full sum. It aims to lock in a cable plant slot in twenty twenty seven.
4. So cable suppliers and installers must turn in their answers by December 22nd to prequalify for the work.
5. Now its options include more state money and federal loan programs. They also include more of its own bonds and state bonds.

## Budget
`reel_voice.spent('reel')` = (13, 18): 5 takes left this post, 42 this run. Revoices 0 used (2 left). The animatic voicing paid nothing.

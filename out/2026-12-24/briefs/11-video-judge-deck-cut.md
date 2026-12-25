# Brief: video-judge, the deck Reel's final cut, edition 2026-12-24 (carousel No.143)

Filled by a phase runner 2026-12-25 from `out/2026-12-24/room/handoff.md` (RENDER section, "FINAL MIX DONE"),
`director_room.py status 2026-12-24` and sha256sum / ffprobe on disk.

## What this cut is
The deck Reel for the Cook Inlet LNG scoping story (FERC docket PF26-11-000, comments close January 15th). The room
released this cut at its round cap ("review reached ten percent of the run's spend") with total 0 and the fix
"the video-judge has not scored this cut": NO JUDGE HAS LOOKED AT IT. Your score is that missing score.
The last plan score (66, hard fails A7, T4, T5, `out/2026-12-24/room/panel/look-2/plan_score.json`) was for an
earlier plan. You are a fresh judge: judge the frames in front of you, never that score and never the producer's
claims. What the producer says it fixed after that score (verify each on the frames; a claim not on screen is a no):
- A7: all six effects keyed to one clock and re-measured at 0 frames offset (drop f23, hit f68, stamp f188,
  tick f460, stamp f788, chime f946; `film/final.sfx.json`, `film/a7_animatic.json`).
- T4: the s3-b caption split into "off the" (15.39 to 15.72 s) then "West Foreland." (15.72 to 17.02 s), inside
  x 120 to 900; check f0460, f0465, f0470 and f0500.
- T5: in s2-a the COOK INLET locator stays 56 px and leaves before NOTICE OF SCOPING prints; check f0180, f0188, f0194.
- Built pipelines in steel (f0606, f0652); s5-a steel stubs held in frame (f0690, f0704); payoff unit yaws on its
  chains and returns to 0 on the last frame so the loop meets frame 0.

## Known losses (score them honestly as seen and read; a known loss is still a no if it fails; never round up)
- Length: the cut runs 35.467 s (1064 frames) against the 35.0 s deck cap. The plan's length_s is 35.46.
- Music: the log picked "Cattails" by Kevin MacLeod, which has no real ending (real_ending false); the bed fades
  3.0 s to the last frame. Score A9 / the ending item as it is.
- Cuts on beat: Cattails' grid (76.9 bpm) lands only 3 of 11 cuts (5.32 to 5.46, 14.84 to 14.82, 20.96 to 21.06).
  The plan's music block still names silent_partner_vhs and its grid; that is stale, the mix is Cattails.
- The drawn credit box (from 33.98 s to the end) touches the bottom of the LAYOUT SCHEMATIC label in both cuts, and
  the last frame carries the credit that frame 0 doesn't, so the loop seam shows it (f1030, f1063, both cuts).
- The voice is LOCKED (plan b9e9d760, voice 1e6f9a1c); no re-voice is possible. Score pace and line items as heard
  in the files.
- You can't hear audio. Judge sound items from `reel.mp4.checks.json` (sound pass, -15.9 LUFS, TP -1.8, voice
  22.4 dB over music, longest silence 0.0), `film/final.sfx.json`, `room/narration.json`, `room/voice_timing.json`
  and the transcript (`film/reel.mp4.transcript.json`, match 0.957), and say in each sound item's evidence that it
  was read from those files, not heard.

## Read first (by path, never a folder; all under /home/user/alaskaaicarousels)
1. Rubric: `knowledge/VIDEO_PLAYBOOK.md` section 8 (line 474 on: the hard fail ids and the scored items exactly as
   your agent file lists them), section 7 (slideshow detector), section 9 (failure examples).
2. STILLS INDEX, 9:16: `out/2026-12-24/film/stills/index.json` (34 full-size 1080x1920 frames from reel.mp4: 0 23 28
   45 68 74 148 180 188 194 226 330 378 408 432 444 460 465 470 500 553 606 652 690 704 750 788 798 898 946 960 990
   1030 1063, each with its line and words).
3. STILLS INDEX, square: `out/2026-12-24/film/stills_square/index.json` (the same 34 frame numbers, 1080x1080, read
   out of reel_square.mp4, files f0000.png to f1063.png in `out/2026-12-24/film/stills_square/`). Judge edges,
   labels and captions inside the square on its own frames.
4. Contact sheets (order and rhythm only, never a size): `out/2026-12-24/film/reel.mp4.sheet.jpg`,
   `out/2026-12-24/film/reel_square.mp4.sheet.jpg`. If a sheet and the stills disagree, trust the stills and say so.
5. The pin: `out/2026-12-24/film/pin.jpg` (read its title, number, labels and any chip off the image).
6. Words and timing: `out/2026-12-24/room/narration.json`, `out/2026-12-24/room/voice_timing.json`,
   `out/2026-12-24/film/scene_plan.json` and `out/2026-12-24/room/scene_plan.json`, `out/2026-12-24/film/cuts.json`,
   `out/2026-12-24/film/text_boxes.json`.
7. Checks: `out/2026-12-24/film/reel.mp4.checks.json`, `out/2026-12-24/film/reel_square.mp4.checks.json`,
   `out/2026-12-24/film/reel.mp4.transcript.json`, `out/2026-12-24/room/notes/cut-1.json`,
   `out/2026-12-24/film/a7_animatic.json`, `out/2026-12-24/film/map.json`, `out/2026-12-24/film/map_last.json`.
8. Facts: `out/2026-12-24/claims.json` (the film's claims are C24 to C30), `out/2026-12-24/room/brief.json`
   (proposition, payoff_frame, mandatories), and `out/2026-12-24/room/handoff.md` (RENDER section and
   "FINAL MIX DONE" only).
9. THE AI TELLS: `prompts/velocity_routine.md`, from `### THE AI TELLS` to the next `##` heading only.

## Check every string and every picture element against the claims
Go still by still, 9:16 then square then the pin. List every on-screen string (caption card, label, number, date,
stamp, docket, mileage, acreage, credit) and every picture element that asserts something (the Osprey Platform, the
floating unit, anchors and their count or spread, subsea and onshore pipe runs, new pipe, the map and its labels,
documents and stamps). Each must trace to C24 to C30 in `out/2026-12-24/claims.json` with its exact value
(PF26-11-000; January 15th 5 p.m. Eastern; about 2 miles off the West Foreland; up to 30 drag-embedment anchors over
about 250 acres; about 7.7 miles of 12-inch pipe, milepost 3.7 to 11.4; three subsea lines of about 2 miles and three
onshore of about 1.7 miles; 421 and 534 acres) or be plainly marked as a model, schematic or illustration. A string
or element that doesn't trace is a FACT fail, named by frame file. A number on screen that differs from the voice or
the claim fails `numbers_match`.

## The film must not claim (from brief.json mandatories; any frame, caption or pin that does is a FACT fail)
- Any 8-inch or 6-inch pipe size, mileposts 0.0, 2.0 or 11.2, or a metering station.
- The C30 acreage spoken (it may be on screen only if traced).
- Anything about AI, data centers, JBER, Chugach, Railbelt supply or gas prices.
- A map label for the Osprey Platform. Every map label must come from `assets/geo/ak-gazetteer.json` and sit where
  the place is.
- The docket number spoken (PF26-11-000 is on screen only); that the project is approved, built or final (it is at scoping).

## The files you score
- `out/2026-12-24/film/reel.mp4`, SHA-256 `3e53ec405eaac88b7fddcb43c972d8fa80a5a2516dbe34ddffb481303fa51098`
  (35.467 s, 1080x1920, 30 fps, 1064 frames). Put that exact value in `video_sha256`.
- `out/2026-12-24/film/reel_square.mp4`, SHA-256
  `5f408e2f7bce0b04e862a94bcda2a99dd9e0019a07b6a6eb80a36997d57a4a98` (35.467 s, 1080x1080, 30 fps, 1064 frames).
- `out/2026-12-24/film/pin.jpg`, SHA-256 `a4094807b3b96c967dc6b013bf30b59feee5dbba44d97e360b4d4d4c4a5debc9`.
- Credit on the picture from 33.98 s: Music "Cattails" by Kevin MacLeod / incompetech.com, CC BY 4.0, trimmed.

## Section 8, item by item
Every scored item `{"pass": true|false, "evidence": "..."}`, each no with a second or a plan field; every size,
edge or detail names the frame file it was read off (a size is read off a full frame, never a sheet cell). Every
hard fail id `clear` or `fail` (no `n/a` at the cut stage), each fail also in `hard_fails` with `id`, `where` and
`evidence`. When in doubt, no. Do not total: the room computes it.

## THE AI TELLS
All ten names (`story_specific`, `no_slideshow`, `clean_lettering`, `no_generic_people`, `true_geography`,
`numbers_match`, `voice_natural`, `captions_earned`, `linkedin_frame`, `polish`) `pass` or `fail` on the frames of
both cuts and the pin, never `n/a`, each fail with a note naming the second or the file. A tell that fails also
fails its matching rubric item. `rounds` is 1. The room is already at its cap, so record every open item in `notes`.

## Write exactly these two files (Write tool, nothing else anywhere)
- `/home/user/alaskaaicarousels/out/2026-12-24/film/cut_score.json`
  (`{"judge": "video-judge", "stage": "cut", "video_sha256": "3e53ec40...51098 in full", "items": {...},
  "hard_checked": {...}, "hard_fails": [...]}`). This is the file the orchestrator passes to
  `director_room.py cut --score`; the posting gate (`upload_post_rest.upload()` and `mcp_publish_guard.py`, through
  `director_room.verdict_problems`) reads only the verdict that command writes to
  `out/video_checks/room_verdicts.json` and `out/2026-12-24/room/state.json`, by SHA-256.
- `/home/user/alaskaaicarousels/out/2026-12-24/film/film_review.json`
  (`{"reviewer": "video-judge", "rounds": 1, "checks": {...10...}, "notes": {...}}`), the AI tells record for the
  run report.

Don't touch anything else: not the films, stills, sidecars, the room, `out/2026-12-24/slides`, `render`, `final`
or `copy.json`. Reply with one short line naming both files and the headlines (items failed, hard fails, tells
failed).

# handoff: 2026-12-24-velocity-3, BUILD stage done, first cut waits for the judge (velocity-producer, build restart)

Written 2026-12-25 ~08:30Z. Room out/2026-12-24-velocity-3/room/, round `cut`, review_round 1 of 3, revoices 0, deadline 10:24Z.
Nothing was published, committed, pushed or scored. No film_review.json was written.
Older stops are kept in handoff_script_stage.md (script stage) and in git history of this file's previous text (voice block, 07:40Z).

## Done and locked
- Signature checked first: fact_check.by "fact-checker", lines_sha256 049b6da8... = sha_of(lines), open_flags [].
- narration.json: lines untouched. Edited only the things outside the sha: pause_before_s[5] 0.7 -> 0.55; pronunciations now
  "Bretwood Higman" (one entry, first name said as one word), "Billmeier", "Corax", "docks". Lint `--film` clean, 84 words.
- Voice: `deck_reel.py --film --measure` once (measure2.json, 6 paid takes, line 6 also re-taken because its prompt changed), then ONE retry for
  lines 3 and 5 only (measure3.json, 2 paid takes), because their transcript match was under 0.9 (0.86 and 0.77; "Korax", "docs").
  After the retry: line 5 0.85, Corax heard right; line 3 still transcribes "Bret Wood-Higman" (0.86). No more retries (one per line).
- `submit voice` the first time refused A11 alone (148 wpm; L3 and H3 now pass). After the retry, 4 takes were left for the post, under the
  6 lines, so `can_revoice` went false and the room LOCKED THE VOICE OVER BUDGET: 147 wpm, 34.46 s of voice, voice_sha e6333fd7...
  takes_result.json uses the best-matching take per line (the cached ones the final mix uses).
- Plan: scene_plan.json written by gen_plan.py (13 shots, 13 compositions, 5 plan beats with lines 3 and 4 in one beat so every inner link
  carries its turn word), `video_kit.py music` (track bff_caught_in_the_beat, 107.1 bpm, real ending), frame_align.py, validate PASS.
  rebuild.sh re-runs the whole chain. Plan length 35.80 s: deck_reel lays the last line only when the film runs 1.3 s past it (refusal text:
  "line 6 needs 5.2s, its scene gives 3.9s"), so the payoff hold runs 1.34 s past the last word.
- film_preflight: 95 (bar 92), no hard fail; lost pace_pause (147 wpm) and length_l3 (35.8 s).
- Custom shot: custom/V3Slope.tsx (every shot), kit.json (offscreen chip events mark each peak), own 48 px ILLUSTRATION tag (kit tag "").
- Animatic: animatic.mp4, sound pass (21.8 dB), motion pass. `submit animatic` was refused three times by the room's preflight with
  "FACT: s4b label '3D POINT CLOUDS' shows 3, which no claim or spoken line carries" (C09 is not in the brief's signed claims). The label was
  changed to "SURVEY DATA" in the plan and the film, but the room's copy of the plan (round animatic, `submit plan` refused out of round)
  still says "3D POINT CLOUDS"; after the third refusal the room took the film (velocity, no room look). The rendered cut shows SURVEY DATA.
  For the sheet: the room preflights its stored plan, so a label fix after `submit plan` can't clear FACT until the refusal cap.
- Sound for the sheet: six sfx all under the voice pulled the full mix to 15.8 dB voice over music (any gain from -26 to -36); five sfx pass at
  21.8. The rockslide rumble on "collapse" was dropped to ambience.
- Final: reel_silent.mp4 -> reel.mp4 (9:16) and reel_square.mp4, both sound and motion pass, voice 23.0 dB over music, track logged ("kept").
- Pin: pin_art.png (wordless, s6b frame 975 without captions), pin.jpg (title "Alaska town Glacier View lives below a slumping mountain",
  number "130 million", label "cubic yards of unstable rock, one estimate", kicker "ALASKA LANDSLIDE WATCH"). pinterest_route gives link
  https://alaskaaihq.com/, board null.
- `director_room.py cut 2026-12-24-velocity-3 out/velocity/2026-12-24-velocity-3/reel.mp4 --stem out/velocity/2026-12-24-velocity-3/reel.mp4.voice.flac --square out/velocity/2026-12-24-velocity-3/reel_square.mp4`
  (no --score): no hard fails, transcript match 0.94, square verdict recorded, only fix "JUDGE: the video-judge has not scored this cut". cut_out.txt.

## Next step (`status` prints)
- round cut: "fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores reel.mp4 (sha 79d7c510...)
  and reviews THE AI TELLS. Then a fix producer only if it fails.

## For the judge
- Stills: out/velocity/2026-12-24-velocity-3/stills/index.json (15 frames, current film). Contact sheet: reel.mp4.sheet.jpg.
- Shots: s1a slope cross-section, town lights, 130 MILLION CUBIC YARDS lands on "million"; s1b cube-block rock face cracks on "unstable",
  HIGMAN'S ESTIMATE; s2a rock mass slides on "collapse"; s2b overhead road and power line cut by a debris fan, COULD BLOCK THE RIVER, town lights
  out on "utilities"; s3a notebook stamp 2023; s3b geologist kneels by a crack, signal arc on "contacted"; s3c CORAX LLC hangar, BILLMEIER AND
  YOUNG, GEOSPATIAL DATA; s4a two geomorphologists walk up with GPS stakes (caption CONWAY AND MORINO); s4b overhead sensors spread, drone flies
  lanes, SURVEY DATA; s5a Billmeier at the window sketches a dock; s5b dock lid opens on "docks", POWER, CONNECTIVITY, WILDLIFE PROTECTION;
  s6a FAA Part 108 page stamped PROPOSED, NOT YET FINAL; s6b payoff hold on the frame 0 slope, drone lifts and crosses the dashed sight line on
  "beyond", PROPOSED PART 108 stamp, loops to frame 0.
- Known soft spots: on-screen captions are the kit's spoken-word captions; "Bretwood Higman" transcribes as "Bret Wood-Higman" (judge by ear);
  the payoff runs 1.3 s past the last word.

## Narration as spoken
1. Glacier View faces a hundred thirty million cubic yards of unstable rock, by one estimate.
2. But a collapse could destroy its highway access and cut its utilities.
3. So in twenty twenty three, geologist Bretwood Higman contacted Corax, a local data company.
4. Researchers Higman recruited covered the slopes with GPS sensors and flew drone surveys.
5. Still, Corax's Bill Billmeier is interested in remote drone docks near unstable mountains.
6. But the proposed Part one oh eight rule could open routine flights beyond visual line of sight.

## Map declaration
- No map. Every slope, town, road, river and dock drawing is an unlabeled ILLUSTRATION; no place is plotted or labeled, geo_check not needed.

## Caption writer must not claim
- Corax surveys the Narrows; any highway name; "one in 30"; any Billmeier quote; that docks are deployed; that Part 108 is final.
- That Corax or Higman's contact with Corax produced the GPS or drone surveys (C14 is Conway and Morino's work); that 130 million cubic yards
  is a measured or agency figure (Higman's estimate); point clouds or 3D models (C09 is not signed).

## Gemini takes left
- reel_voice.spent('2026-12-24-velocity-3') = (14, 43): 4 left for this post, 17 left in the worktree ledger for the run (the run checkout's
  out/paid/voice_budget.json holds 14 more under its own run id). A re-voice can't be paid (4 < 6 lines): fixes go in the picture.

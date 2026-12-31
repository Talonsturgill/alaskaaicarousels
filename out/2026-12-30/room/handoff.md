# Handoff, deck Reel 2026-12-30 (No.149), lane deck, SCRIPT stage done

Producer: velocity-producer-1. Stage ended at the fact-checker's STOP. Nothing was submitted or voiced.

## Done (in out/2026-12-30/room/)
- brief.json: proposition (one sentence), viewer, payoff_frame, mandatories (LIMIT 1, LIMIT 2 and the deck's
  Honesty bindings), target_runtime_s 34, claims S01-C01 to S01-C17 with source_url and quote, and the NEW
  proposed claim S01-C18 ("The DNR decision's text never uses the words AI, artificial intelligence, machine
  learning or deep learning", source the signed decision PDF, attachment 166054). It is an absence claim with no
  verbatim: the fact-checker signs it from a read of all four pages. The deck's slide 04 needs it signed either way,
  and narration line 4 uses it.
  `fact_check` is a placeholder (by "", signed [], one open flag). The fact-checker fills it and clears open_flags.
- beats.json: six beats, THEREFORE, BUT, BUT, THEREFORE, THEREFORE, each traced to claim ids, plus payoff_frame.
- narration.json: six lines, 90 words. `reel_voice.py --lint ... --film` prints clean. Last line pause 0.7 s.
  hook_who "Fish and Game", hook_stake "Cook Inlet beluga" (both inside the first nine tokens). AI is spoken as "A I".
  lines sha_of = 7887d4bbcc3169d76bde1892902305cee21bc05d78846e3e2ddb9276eb09c2d5 (scene_plan.sha_of(lines)).

## Narration as written
1. One Fish and Game comment carried Cook Inlet beluga science into a state lease decision. (S01-C01, C06, C07)
2. So the decision lists fifteen publications cited in it, from journal papers to a federal review. (C08, C07 notes, USFWS review)
3. Yet one is an open source deep learning framework built to hear endangered beluga whales. (C09 title, C10)
4. Still, the decision itself never uses the words AI, machine learning or deep learning. (C18, proposed)
5. Instead the director wrote that the whole comment will strengthen future decisions, but justifies no supplement. (C12, C03)
6. So it's retained, and reviewed when the state drafts its next Cook Inlet finding. (C13)

## Next (`director_room.py status 2026-12-30` prints round brief)
1. The orchestrator's fact-checker signs brief.json (`fact_check {by, signed: [S01-C01..S01-C18], open_flags: []}`)
   and narration.json (`fact_check {by, lines_sha256, open_flags: []}`), then
   `director_room.py submit 2026-12-30 brief out/2026-12-30/room/brief.json` and `submit ... beats ...beats.json`.
2. The build producer voices the signed lines once (deck_reel.py --film --measure, with a copy.json beside
   narration.json) and goes on from step 3 with `--lane deck`.

## Open notes
- Pace risk: 90 words should measure about 32 to 34 s. If the measure runs past 35 s, cut "from journal papers to a
  federal review" in line 2 first. Changing a line voids the signature.
- Line 5's "the whole comment" carries LIMIT 2 (one answer to all of ADF&G's material). Line 6's "it" is the comment.
  The picture must not show DNR picking out the beluga card.
- The script never says "go ahead", "January 19th", "2028", Castellote, Paine or Susitna. No pronunciations are needed
  beyond "AI".
- A caption writer must not claim that DNR judged, reviewed or rejected the AI paper, or that the sales go ahead.

## Gemini takes
0 spent for this post, 0 for the run (reel_voice.spent). 18 left for the post, 60 for the run.

## Signed (orchestrator's fact-checker, 2026-12-31 07:11Z to 07:12Z)
- brief.json fact_check {by: fact-checker, signed S01-C01..S01-C18, open_flags []}. S01-C18 is now in out/2026-12-30/claims.json (verified from the rendered images of all four pages of attachment 166054, needs_softening true: say "never uses the words", nothing wider); claims_check PASS 84/84. The room brief's S01-C18 `quote` still holds the old PROPOSED placeholder and a `status` key: copy claims.json's S01-C18 verbatim into `quote` and drop `status` before `submit brief` (ids and signature unchanged).
- Line 3 was reworded by the checker: "Yet one describes an open source deep learning framework built to hear endangered beluga whales." Lines 1, 2, 4, 5, 6 unchanged. narration.json fact_check {by: fact-checker, lines_sha256: 0e5405b6c619729de6db28fda3d96b01f10fc32d0ed9c5c657743851624eb63b, open_flags: []}, matches sha_of(lines); lint --film clean, 90 words. The old sha 7887d4bb... is void.

## BUILD stage, velocity-producer-1, 2026-12-31 (stopped at the voice lock)

### Done and locked
- brief.json: S01-C18 `quote` set to claims.json S01-C18's verbatim ("Adaptive Acoustic Monitoring for Endangered
  Cook Inlet Beluga Whales in Complex Soundscapes"), `status` dropped, ids and signature unchanged. `submit brief`
  passed (18 claims), `submit beats` passed (6 beats). Room round is now `voice`.
- copy.json written beside narration.json (document_title, deck_summary_line from out/2026-12-30/copy.json).
- Voiced ONCE (`deck_reel.py --film x --measure --copy out/2026-12-30/room/copy.json --out x`), exit 0. Takes copied
  to out/2026-12-30/room/takes/l1..l6.wav, result file out/2026-12-30/room/takes_result_in.json (shape for
  `submit voice`; the cache digests are 5f6640fb, 087d95fa, a8664d83, 91a52a40, d8caab14, fbd61db2 in .tmp/reel-voice).
  Take seconds 5.01, 5.44, 6.03, 5.55, 5.86, 5.15 = 33.04 s. Takes are tight (no lead or tail air at -40 dB).

### The refusal (the gate is right)
`director_room.py submit 2026-12-30 voice out/2026-12-30/room/narration.json out/2026-12-30/room/takes_result_in.json`:
  REFUSED  A11: the takes read at 155 words a minute; the voice locks only at 160 to 185. Voice the lines again
  (reel_voice asks for about 170), never time-stretch
Locked timing would be 0.15 lead + 33.04 takes + 4 x 0.30 gaps + 0.70 last pause = 35.09 s, 90 words, 154.6 wpm.
L3 (35 s) is velocity only and does not bind the deck lane; A11 does.

### Why the line 2 cut does NOT fix it (decision needed, not taken)
Sulafat read these takes at 163 wpm inside the takes; the fixed 2.05 s of lead, gaps and pause pulls it to 155.
Cutting words at the same reading rate LOWERS the ratio (cutting "from journal papers to a federal review": about
83 words over about 33.0 s, about 151 wpm). To lock at 160 the six takes must total 31.85 s or less (1.2 s, 3.6
percent faster). Ways out, each the orchestrator's call:
1. Fewer, longer lines (five lines saves one 0.30 s gap and short-line slowness) plus a faster read: new words, new
   fact-check signature, about 5 paid takes.
2. A fresh read of the same signed lines: identical words and prompt are cached and return the same takes, so a
   new take needs a changed prompt. A `pronunciations` entry in narration.json is outside lines_sha256 (the
   signature holds) and changes the prompt of every line it touches. Line 1 needs one anyway: whisper heard
   "cook and lit blue gas" for "Cook Inlet beluga" (heard_match 0.87). E.g. "Cook Inlet": "cook IN-let",
   "beluga": "beh-LOO-gah" re-voices lines 1, 3 and 6 (3 takes). The pace gain is a gamble (Sulafat medians about
   159 to 163 when asked for 170 to 182); all six re-voiced costs 6 of the 11 left.
3. Last-line pause 0.70 to 0.55 (outside the sha, preflight floor 0.53) buys only 0.15 s (155.4 wpm): not enough alone.
I did not spend a second voicing: the brief says report rather than change, and a blind re-voice may not clear 160.

### Next
`director_room.py status 2026-12-30` prints round `voice` (submit voice). Nothing planned, rendered or installed.
Engine out/2026-12-30/engine/video-engine untouched; out/2026-12-30/room/custom/ not created.

### Gemini takes
reel_voice.spent('room') = (7, 7) (six lines, one retry; the tag is the narration folder name, "room").
11 left for this post, 53 for the run.

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI; that the sales go ahead; January 19th, 2028 or the
notice number; anything wider than "the decision never uses the words".

## BUILD stage continued, velocity-producer-1, 2026-12-31 (brief 5-4c): A11 still refuses, STOPPED for new words

### Done
- narration.json: `pronunciations` now {"AI": "A I", "Cook Inlet": "cook IN-let", "beluga": "buh-LOO-guh"};
  last-line pause 0.70 to 0.55 (lint floor 0.53). Lines untouched, sha_of(lines) still equals the signed
  0e5405b6...24eb63b, `reel_voice.py --lint --film` clean, 90 words.
- Re-voiced lines 1, 3 and 6 only (3 paid takes; 2, 4, 5 cached). New takes copied to
  out/2026-12-30/room/takes/l1_v2.wav, l3_v2.wav, l6_v2.wav (cache 75ac01d5, afd5d66b, 88fd109f); old l1..l6.wav kept.
  Result file out/2026-12-30/room/takes_result_v2.json.
- `submit 2026-12-30 voice out/2026-12-30/room/narration.json out/2026-12-30/room/takes_result_v2.json`:
  REFUSED  A11: the takes read at 157 words a minute; the voice locks only at 160 to 185.
  Per the brief: no time-stretch, no audio trim, no more takes. Round is still `voice`.

### Measured seconds per line (current best takes)
| line | words | seconds | words/s | heard |
|---|---|---|---|---|
| 1 | 15 | 5.18 (was 5.01) | 2.90 | "fishing game ... cook and lit beluga" (respelling did not fix "Inlet") |
| 2 | 16 | 5.44 | 2.94 | clean |
| 3 | 15 | 5.38 (was 6.03) | 2.79 | clean |
| 4 | 14 | 5.55 | 2.52 | clean (slowest per word, "A I" spelled out) |
| 5 | 16 | 5.86 | 2.73 | clean |
| 6 | 14 | 5.23 (was 5.15) | 2.68 | clean |
Takes 32.64 s; length 0.15 + 32.64 + 4 x 0.30 + 0.55 = 34.54 s; 60 x 90 / 34.39 = 157.0 wpm. To lock at 160 with
90 words the takes must total 32.0 s or less (0.64 s faster). Cutting a word helps only if it is spoken longer
than 0.38 s.

### Proposed rewording (needs the fact-checker's signature; same claims, LIMIT 1 and LIMIT 2 kept)
- Line 4 (S01-C18, keeps "never uses the words", nothing wider; "But" keeps the BUT turn and drops the comma pause):
  "But the decision's own text never uses the words AI, machine learning or deep learning." (15 words, was 14)
- Line 5 (S01-C12, C03; "the whole comment" keeps LIMIT 2), drop the mid-line comma pause and the filler "that":
  "Instead the director wrote the whole comment will strengthen future decisions but justifies no supplement." (15 words, was 16)
- Re-voicing 4 and 5 costs 2 takes (line 4's new words carry the "AI" guide only). If the checker prefers fewer
  gaps, merging two lines into one saves 0.30 s of gap with the words unchanged, but also needs a new signature.

### Next
Fact-checker signs new lines (new lines_sha256), then a build producer voices lines 4 and 5, `submit voice` with
the l1_v2/l2/l3_v2/l6_v2 takes, and carries on to plan and animatic per brief 5-4b. `status` prints round `voice`.
Nothing planned, rendered or installed.

### Gemini takes
reel_voice.spent('room') = (10, 10). 8 left for this post, 50 for the run.

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI; that the sales go ahead; January 19th, 2028 or the
notice number; anything wider than "the decision never uses the words".

## BUILD stage, velocity-producer-1, 2026-12-31 (brief 5-4e): VOICE LOCKED
- Signed lines sha 494b8ccf... (96 words). Voiced lines 4 and 6 only (2 paid takes), 1, 2, 3, 5 cached.
  New takes takes/l4_v3.wav (6.72 s, cache 462cb2cd), takes/l6_v3.wav (4.61 s, cache 32d1c05b). Result file
  takes_result_v3.json (l1_v2, l2, l3_v2, l4_v3, l5, l6_v3). `submit voice` passed: voice_sha 8be3aef5..., 35.09 s,
  about 165 wpm. Round is now `plan`. Gemini: reel_voice.spent('room') = (12, 12), 6 left for the post, 48 for the run.
- Whisper still hears "cook and lit" in line 1 (cached take, heard_match accepted by the gate).
- Planned, voiced animatic submitted (same session, brief 5-4e), STOPPED at the deck lane's room look.

### Plan and animatic (velocity-producer-1, 2026-12-31)
- out/2026-12-30/room/make_plan.py writes scene_plan.json and kit.json from voice_timing.json (re-run it after any
  plan edit; it keeps the logged music block). 14 shots, 6 beats, 36.6 s, 13 compositions, dominant share 0.11.
  Custom component out/2026-12-30/room/custom/V0Chain.tsx (all shots, drawn in SVG; installed in
  out/2026-12-30/engine/video-engine). Kit binds every shot to V0Chain, with a chip mark per shot on its peak word.
- Track: as_i_figure, "As I Figure" (Kevin MacLeod), 80 bpm, logged by `video_kit.py music --lane deck`; snapped, 10 of 13
  cuts on beats; the track is too short for its real ending (the bed plays to the last frame).
- `scene_plan.py validate` PASS (0 hard, 7 notes: T6 long labels, R1 s1-b 3.1 s, R7 all cuts). `film_preflight.py`
  with --animatic 98/92 PASS (only length_l3 lost: 36.6 s against 35, set by the locked voice).
- film.json words were re-timed to faster-whisper onsets after prep (out/2026-12-30/room/whisper_words.json,
  retime_film.py): run `python3 out/2026-12-30/room/retime_film.py` after EVERY prep, before stills or render.
- Animatic: out/2026-12-30/room/animatic.mp4, sha256 b48068c043d0f05dd2ef73bbdeb3b89adbe18626db5270ed741f652077599ed0
  (silent out/2026-12-30/room/animatic_silent.mp4, stem animatic.mp4.voice.flac). sound pass (-15.9 LUFS, voice over
  music 21.9 dB, near the 21 floor), motion pass (live median 0.061). `submit plan` passed (plan_sha 0c5c7724...),
  `submit animatic` passed. Stills index for the panel and the judge: out/2026-12-30/room/stills/index.json (16 frames,
  one per shot plus frame 0 and the last frame, from the final component).
- Next (`status`): round `room`, panel naive-viewer, critic-swipe, critic-craft, fact-checker (then moderator, debate,
  judge). round_cap 3, revoices 0 used.

### Open notes for the room
- Look: flat warm vector documentary (steel desk, paper, manila, twine, silt water); not photoreal.
- s2-b: the list's rows track past the bottom of the paper onto the desk band. s4-b: 0.7 s of empty desk before the
  AI slip lands. s6-a: the box label is small. Captions are the kit's word captions, not caption_chunk.
- Voice over music 21.9 dB is close to the 21 floor; sfx run at gain_db -26 already.
- Whisper hears "cook and lit" in line 1 (cached take).

### Narration as spoken (locked)
1 One Fish and Game comment carried Cook Inlet beluga science into a state lease decision. 2 So the decision lists
fifteen publications cited in it, from journal papers to a federal review. 3 Yet one describes an open source deep
learning framework built to hear endangered beluga whales. 4 Still, you can read all four pages and not find the
words AI, machine learning or deep learning. 5 Instead the director wrote that the whole comment will strengthen
future decisions, but justifies no supplement. 6 So it stays on file for review when the state drafts its next Cook
Inlet finding.
No map in the film (no map declaration).

### Gemini takes
reel_voice.spent('room') = (12, 12): 6 left for this post, 48 for the run. Plan, stills and animatic paid nothing.

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI; that the sales go ahead; January 19th, 2028 or the
notice number; anything wider than "the decision never uses the words". The mooring and spectrogram are illustrative.

## REPLAN after the panel, velocity-producer-1, 2026-12-31 (brief 5-4g): STOPPED before `score`
- Debate: out/2026-12-30/room/debate.json, `submit debate` accepted (21 merged: 18 accept, 3 counter, 0 reject;
  director velocity-producer-1, decision_log written). Voice locked, not re-voiced.
- Pictures replanned (make_plan.py, custom/V0Chain.tsx rewritten, installed in out/2026-12-30/engine/video-engine):
  13 shots, 36.5 s. Underwater beluga + illustrative mooring at frame 0, surface stake, low angle on the decision,
  over the reader's shoulder (count 15), eye-level rows, the card in the paper's own words, underwater detector,
  overhead four pages, ONE search-card build, the clip closing on "whole" for the first time, stamp that lifts clear,
  file shelf box (drop on "file"), the same box's lid closing on "drafts" with a 3.25 s payoff hold.
  Kit chip hidden (`tag: ""`); ILLUSTRATION drawn by the component at 48 px. Every label centred on x 510, inside
  x 120 to 900, at least 48 px. retime_film.py now runs each word to the next onset (no caption holes).
- Length: the debate said 36.0 s; prep/voice needs the last take + 1.3 s, so the plan is 36.5 s (1.41 s tail).
- validate PASS (0 hard; note R7). Snapped: 12 of 12 cuts on beats, track as_i_figure (logged earlier, not re-logged).
  Preflight with --animatic 95/92 PASS (lost loops_to_frame_0 3, length_l3 2).
- `submit plan` passed, plan_sha e3c3655d...; `submit animatic` passed.
  Animatic out/2026-12-30/room/animatic2.mp4, sha256 a5fcc656aa66cb3c71b6293850daac15554d4b653f4542a613658c5845195df6
  (silent animatic2_silent.mp4, stem animatic2.mp4.voice.flac). Sound pass (-15.9 LUFS, voice over music 21.8 dB),
  motion pass (live median 0.062, 12 compositions, dominant 0.151). 6 effects.
- Stills index out/2026-12-30/room/stills/index.json: f0000, f0030, f0040, f0045, f0060, f0090, one or more per shot,
  f0651 (21.7 s caption check), f1094 (last). The old stills are kept in stills_v1/.
- Next (`status`): round room, panel [fact-checker], then video-judge `submit score`. round_cap 3, revoices 0.
- Gemini: spent('room') (12, 12): 6 left for this post; nothing paid in this stage.

### New on-screen strings and claim ids
ILLUSTRATION (house tag) | ONE FISH AND GAME COMMENT (C06, C07) | ILLUSTRATIVE MOORING (illustrative label) |
COOK INLET / OIL AND GAS LEASE SALES (C04) | ENDANGERED (C09 title) | DIVISION OF OIL AND GAS, Decision (C01) |
FISH AND GAME tag (C07) | LISTED IN THE DECISION, 15 PUBLICATIONS, CITED IN THE COMMENT (C08) |
Marine Mammal Science (C09) | ONE OF FIFTEEN (C08) | an open source / deep learning / framework (C10) |
THE PAPER'S OWN WORDS (C10) | BELUGA CALL, ILLUSTRATIVE, NOT STUDY DATA (illustrative labels) | THE DECISION (C01) |
IN THE DECISION'S TEXT, AI, MACHINE LEARNING, DEEP LEARNING, NOT FOUND (C18) |
DIRECTOR, DIVISION OF OIL AND GAS (C02) | "will strengthen future decisions" (C12) | NO SUPPLEMENT,
TO THE FINAL BEST INTEREST FINDING (C03) | NEW BEST INTEREST FINDING, RETAINED AND REVIEWED (C13).

### Open notes
- Loop: the last frame (closed box) does not match frame 0 (water); preflight loses loops_to_frame_0.
- Whisper still hears "fishing game" and "cook and lit" in line 1 (cached take).
- Flat warm vector look, not photoreal. The s2-a reader is a silhouette, not a kit cast member.

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI, or picked it out; that the sales go ahead;
January 19th, 2028 or the notice number; anything wider than "the decision never uses the words". The mooring,
spectrogram and beluga calls are illustrative.

## REVOICE line 1 and REPLAN after the judge's look 1, velocity-producer-1, 2026-12-31 (brief 5-4j): STOPPED before `score`
- Paperwork: `submit notes fact-checker panel/fact-checker-2.json` accepted (1 FACT). `submit debate debate2.json` accepted
  (f1 accepted: the lid reads RETAINED FOR REVIEW). decision_log lists every failing item and hard fail of
  panel/plan_score_r1.json. That look counts as review round 1 of 3 (`status` still prints review_round 0).
- Re-voice 1 (`revoice --why "stake and oil and gas are never spoken" --lines 1`): narration_v4.json copied over narration.json
  (old locked file kept as narration_v3_locked.json). Line 1 voiced once, 1 paid take (cache d625abd9), no retry. Takes
  l1_v4, l2, l3_v2, l4_v3, l5, l6_v3 (takes_result_v4.json). `submit voice` passed, about 165 wpm.
- Re-voice 2, no paid take: the same takes relocked with heard word times (`--words whisper_words_v4.json`, faster-whisper
  base, one list per line), so the plan, the captions and the judge's numbers use the words where they are spoken
  (look 1's T1 came from syllable estimates). Voice sha a2c01e55..., method whisper, last word 35.47 s. 0 re-voices left.
- REFUSAL TEXT for the sheet: whisper-locked line ends sit before the take's end, and prep refuses a take past
  end_s + 0.15 ("line l1 runs ...s from ...s, past its end_s"). Line 1's take carried 0.49 s of silence and a click
  after the last word (-51 to -72 dB, then -38 dB). I trimmed that tail from the cached take (5.79 s to 5.30 s, 30 ms fade;
  originals kept as takes/l1_v4_untrimmed.wav and takes/l1_v4_untrimmed.cache.json). No spoken audio removed, no stretch.
  Line starts moved inside the 0.10 tolerance (6.16, 11.93, 17.62, 24.65) so every take ends inside end_s + 0.15 and
  still gets take + 0.30 s before the next line.
- Plan (make_plan.py rewritten, old make_plan_r1.py, scene_plan_r1.json, kit_r1.json kept): 14 shots, 37.0 s, cuts at
  1.5 / 3.75 / 6.0 / 9.0 / 12.0 / 13.5 / 17.25 / 19.5 / 24.75 / 26.25 / 29.25 / 30.75 / 33.0, lengths 1.5 to 5.25 s.
  Frame 0 shows the whole beluga with WHAT WILL THE STATE DO WITH IT?, the comment folder sinks in on "comment" (one
  signal, no ping, no mooring). Surface plate shows the stake, the beluga back arcs on "belugas". Wet folder lands on
  the decision. The drawer plate shows 15 cards lighting up. Two cards are ticked. ONE OF FIFTEEN turns to show the
  paper's title. The hydrophone gets its own beat (mooring plate, ILLUSTRATIVE). Overhead four pages, then one search card
  (ARTIFICIAL INTELLIGENCE added, pages swept, dark red NOT FOUND). The director's drawn hand signs. The clip closes on
  "whole" (hook answer, 26.34 s). The stamp lifts clear of a plain gloss. The folder is lowered on its twine into the box.
  The lid closes with RETAINED FOR REVIEW while a beluga glides past the window behind (the loop object). The silhouette is gone.
  Labels add rather than repeat. All labels sit between y 340 and 1110, x 120 to 900, 48 px or more, and the ILLUSTRATION tag
  sits at y 250 to 320. Scene sound: ambience entries carry the four place changes (L at 1.5, 3.75, 17.25; J before 13.5
  and 30.75). 6 sfx.
- Beats in the plan: b2 to b3, b3 to b4 and b4 to b5 are BUT ("Yet", "Still", "Instead"), b1 and b5 are THEREFORE, and the
  summaries are rewritten for the new line 1 (room beats.json unchanged).
- Music: same logged track as_i_figure (no new log play). `video_kit.py music --no-log --voice` with hook_answered_at_s
  26.34 gives real_ending true, fade 0.12, 13 of 13 cuts on beats.
- validate PASS (0 hard; notes T6 x2, R7). Preflight with --animatic 95/92 PASS (lost loops_to_frame_0 pixel test 3,
  length_l3 2: 37.0 s set by the locked voice plus the 1.3 s tail).
- `submit plan` passed (plan_sha f23a7495...), `submit animatic` passed (round room).
  Animatic out/2026-12-30/room/animatic3.mp4, sha256 87e871d609835d8c5468cc40ffa3f53474d01e4804405ed5e3b246e7898e996d
  (silent animatic3_silent.mp4, stem animatic3.mp4.voice.flac). Sound pass (-15.9 LUFS, voice over music 22.3 dB, real
  ending), motion pass (live median 0.052, 13 compositions, dominant 0.149).
- Stills index out/2026-12-30/room/stills/index.json, 19 frames: f0000, f0012, f0030 (1 s), f0060 (2 s), f0090 (3 s),
  one or more per shot, f1109 (last). Earlier stills are in stills_r2/ and stills_v1/.
- Custom component out/2026-12-30/room/custom/V0Chain.tsx (plates in custom/plates, installed to the engine's
  public/v0plates). retime_film.py now maps film words onto voice_timing (run it after every prep).
- Next (`status`): round room, panel [fact-checker], then video-judge `submit score`. round_cap 3, revoices 2 (none left).
- Gemini: reel_voice.spent('room') = (13, 13): 5 left for this post.

### Narration as spoken (locked)
1 One comment put endangered Cook Inlet belugas in front of a state oil and gas lease decision. 2-6 unchanged.

### New on-screen strings and claim ids
WHAT WILL THE STATE DO WITH IT? (a question, no claim) | FISH AND GAME (C07) | COOK INLET AREAWIDE (C01) |
DIVISION OF OIL AND GAS, 2027 LEASE SALES, Decision (C01) | NEW ADF&G PUBLICATIONS (C07) | Marine Mammal Science (C09) |
ONE OF FIFTEEN (C08) | ADAPTIVE ACOUSTIC MONITORING (C09 title) | ILLUSTRATIVE, NOT STUDY DATA; BELUGA CALL (illustrative) |
THE DECISION (C01) | PAGES ONE TO FOUR, THE DECISION'S TEXT, AI, ARTIFICIAL INTELLIGENCE, MACHINE LEARNING, DEEP LEARNING,
NOT FOUND (C18) | HALEY PAINE, DIRECTOR (C02) | ALL FIFTEEN, ONE ANSWER (C08, C12) | NO SUPPLEMENT (C03) |
NO UPDATE TO THE 2018 FINAL FINDING (C03, C14) | NEW BEST INTEREST FINDING (C13) | RETAINED FOR REVIEW (C13).

### Open notes
- The fact-checker should read NO UPDATE TO THE 2018 FINAL FINDING (C03 plus C14; C03 covers both areawide findings,
  and the label names the Cook Inlet one) and ALL FIFTEEN, ONE ANSWER (C12 covers "the information ADF&G provided").
- The plates (deck renders) are lighter and more photoreal than the drawn shots. The surface sky is light.
- The preflight's pixel test still says the last frame is not like frame 0. The shared object is the beluga.

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI, or picked it out. That the sales go ahead. January 19th,
2028 or the notice number. Anything wider than "the decision never uses the words". That the comment was already reviewed
(it is retained for review). The mooring, the sound picture and the beluga calls are illustrative.

## FIX after the judge's look 2, velocity-producer-1, 2026-12-31 (brief 5-4l): STOPPED before `score`
- Room record: `submit score panel/plan_score_r2.json` tried first and REFUSED, exact text: "REFUSED / the judge scores
  after the debate". Then `submit notes fact-checker panel/fact-checker-3.json` accepted (2 FACT), `submit debate debate3.json`
  accepted (f1, f2 accepted; decision_log answers every failing item and hard fail of plan_score_r2.json). This look is review
  round 2 of 3. Voice, words and music locked: no Gemini take, no revoice (reel_voice.spent('room') still (13, 13)).
- Fixes. FACT: s2-a band PUBLICATIONS / FISH AND GAME CITED (S01-C08); s5-c gloss NO SUPPLEMENT TO / EITHER FINAL FINDING
  (S01-C03), 2018 and S01-C14 dropped from label and line 5 claims. P4: the plates' blank tags painted out
  (custom/plates/v0_surface_clean.jpg floe tag replaced with ice; v0_mooring_clean.jpg foot sunk in silt murk). Whales: every
  beluga is a render of the deck's belugaLive (read only; rendered in a scratch page, four fluke phases
  custom/plates/v0_bel_0..3.png, 1040 x 294), head, eye, melon and ridge readable. s1-b: it surfaces head first at a waterline
  y 1100. C1/D2: s3-b far beluga removed. C2: s6-b window and whale removed; s6-b ends on the closed box, the FISH AND GAME
  tag on the lid and RETAINED / FOR REVIEW in frame 0's band rect (x 150 to 870, y 940 to 1100): the loop is the tag and the
  band. Beluga fields: s1-a "flicks its flukes and veers down" / "keep swimming its own water on course" / "a strange folder
  sinks into its path"; s1-b "surfaces to breathe" / "take a breath at the surface" / "ice floes crowd the open water".
  hook_answered_at_s 29.9 ('supplement', the stamp). key_idea_metaphors.why_chosen written. A5: every trailing or leading
  ambience plays alone with voice and music. Box label THE NEXT FINDING (was NEW BEST INTEREST FINDING). Tag widened, grommet
  clear of the type. T2: retime_film.py now moves card first words at most 2 frames and holds each line's last word into the
  silence; tools/cards.py (replica of the kit chunker) shows all 36 cards at or under 20 cps.
- length_l3: 37.0 s is set by the locked voice (last word 35.47 s plus prep's 1.3 s tail) and stays.
- Plan: make_plan.py (old make_plan_r2.py, scene_plan_r2.json, kit_r2.json, custom_V0Chain_r2.tsx.bak, retime_film_r2.py,
  film_r2.json kept). validate PASS (0 hard; notes T6 s1-a question, R7). Preflight with --animatic 95/92 PASS (lost
  loops_to_frame_0 pixel test 3, length_l3 2). `submit plan` passed, plan_sha 8101549a...; `submit animatic` passed.
- Animatic (final quality, usable as the film): out/2026-12-30/room/animatic4.mp4, sha256
  cd2c4602907f3dc81a53d03780baaf9499b7f9285ff487bfbc94b93e0df5406b (silent animatic4_silent.mp4, stem animatic4.mp4.voice.flac).
  Sound pass (-15.9 LUFS, voice over music 22.3 dB, real ending), motion pass (live median 0.053, 12 compositions, dominant 0.162).
- Stills: out/2026-12-30/room/stills/index.json, 21 frames (f0000 ... f1109, adds f0250 s2-a band, f1009 lid). Look 2's stills
  are in stills_look2/.
- Pipeline after any plan edit: make_plan.py, validate, install (`video_kit.py install --engine out/2026-12-30/engine/video-engine
  --custom out/2026-12-30/room/custom`, and copy custom/plates/* to the engine's public/v0plates), prep, retime_film.py, stills.
- Next (`status`): round room, then video-judge `submit score` (review round 3 of 3). revoices 2 used, none left.

### New on-screen strings and claim ids
PUBLICATIONS / FISH AND GAME CITED (S01-C08) | NO SUPPLEMENT TO / EITHER FINAL FINDING (S01-C03) | THE NEXT FINDING (S01-C13) |
FISH AND GAME lid tag (S01-C07) | RETAINED / FOR REVIEW band (S01-C13). Unchanged: WHAT WILL THE STATE DO WITH IT? (question),
COOK INLET AREAWIDE (C01), DIVISION OF OIL AND GAS, 2027 LEASE SALES, Decision (C01), Marine Mammal Science (C09), ONE OF
FIFTEEN (C08), ADAPTIVE ACOUSTIC MONITORING (C09), ILLUSTRATIVE, NOT STUDY DATA; BELUGA CALL (illustrative), THE DECISION (C01),
PAGES ONE TO FOUR, THE DECISION'S TEXT, AI, ARTIFICIAL INTELLIGENCE, MACHINE LEARNING, DEEP LEARNING, NOT FOUND (C18),
HALEY PAINE, DIRECTOR (C02), ALL FIFTEEN, ONE ANSWER (C08, C12), NO SUPPLEMENT (C03). Gone: NEW ADF&G PUBLICATIONS,
NO UPDATE TO THE 2018 FINAL FINDING, NEW BEST INTEREST FINDING, the lid's RETAINED FOR REVIEW tag (now the band).

### Open notes (not fixed)
- The kit's caption chunker still splits "endangered Cook | Inlet belugas" (the plan can't set card breaks).
- The preflight pixel test still says the last frame is unlike frame 0 (water versus shelf); the shared object and band are
  the loop the viewer reads.
- s1-c: the wet folder's FISH AND GAME tag sits just above the caption rect at about y 1090 to 1125 (f0150).
- s6-b hold reads "2.9 s"; the band lands at 33.95 s, so the hold is 3.05 s.
- Whisper hears "beligas" in line 1 (cached take).

### A caption writer must not claim
DNR judged, weighed, reviewed or rejected the beluga paper or AI, or picked it out. That the sales go ahead. January 19th,
2028 or the notice number. That the fifteen are Fish and Game's own papers (they are publications it cited). That the 2018
finding was never supplemented. That the comment was already reviewed (it is retained for review). The mooring, the sound
picture and the beluga calls are illustrative.

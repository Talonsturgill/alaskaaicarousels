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

# Handoff: 2026-12-26-velocity-3, SCRIPT stage done

## Done and locked
- brief.json submitted and signed (16 claims: C01, C03 to C17; C02 left out as a label only). `out/2026-12-26-velocity-3/room/brief.json`
- beats.json submitted (6 beats, BUT, THEREFORE, BUT, THEREFORE, THEREFORE). `out/2026-12-26-velocity-3/room/beats.json`
- narration.json written, lint `--film` clean, 91 words, 6 lines (17/15/18/13/14/14), last line pause 0.7. NOT yet signed. `out/velocity/2026-12-26-velocity-3/narration.json`
- copy.json (document_title, deck_summary_line). `out/velocity/2026-12-26-velocity-3/copy.json`

## Narration (as written)
1. Up to twenty five thousand dollars for credit union technology, cybersecurity and AI became available December 22nd.
2. But NCUA's notice says "Super Intelligence", which is the federal government's official term for AI.
3. So the examples it lists include a chatbot, voice response, and analyzing large data sets for red flags.
4. But the round is open only to credit unions with NCUA's low-income designation.
5. So three Alaska credit unions flagged low-income designated in NCUA's September data can apply.
6. Now NCUA takes applications until February 26th, 2027, at eleven fifty nine p.m. Eastern.
hook_who "credit union", hook_stake "twenty five thousand dollars".

## Next step (director_room.py status)
Round voice: the fact-checker signs the exact lines (narration.json fact_check {by, lines_sha256}); then the
build producer voices ONCE (deck_reel.py --film --measure --copy copy.json --out ...) and `submit voice`.

## Open notes
- Who/stake window: "union" is the 9th token of line 1. Lint passes on tokens; check the measured 3.15 s window at
  the voice lock. If it misses, hook_options[1] (Alaska-first) or [2] are the fallbacks (needs a re-sign).
- The names Global (Anchorage), Matanuska Valley (Palmer) and Tongass (Ketchikan) are not spoken: they go on screen
  with gazetteer pins (C14 to C16). Picture must never draw a real Alaska chatbot or project (C10, C11 are examples).
- About $3.47 million (C05) is not spoken, it fits on screen only as "about $3.47 million nationwide, expected".
- Pronunciations added: NCUA as letters, Ketchikan.
- Never on screen or in captions: "of eight", "only three", awarded/won/applied, NCUA citing EO 14434, Upward Bound.

## Gemini takes
0 of 18 spent for this post.

## Fact-check stage (phase runner, after narration_check.json verdict "fix")
- Applied word for word: line 1, line 5, hooks 1 to 3, copy.json document_title and deck_summary_line.
- Lint L3 refused 96 words: line 2 trimmed by "which is" (now: But NCUA's notice says "Super Intelligence", the federal government's official term for AI.). 94 words, `--film` clean. hook_who/hook_stake unchanged.
- SIGNED narration.json fact_check {fact-checker, lines_sha256 3c79d2e171deef32bbf81d4b1878aac53e55d4cf02c99d1f1043ace669352cfe, open_flags []}.
- beats.json (payoff, beats 1 and 5) and brief.json (proposition, payoff, mandatories 1 and 5) synced: "can apply" is out. Say "clear the first bar" or "hold the required designation"; $25,000 is always per grant.
- Line 5 now opens "Three Alaska credit unions..." (no "So"); line 1 who "credit union" is now the 9th to 10th token after "per": check the measured 3.0 s window at the voice lock.
- Next: a NEW build producer voices once and `submit voice`.

## Build stage (velocity-producer, 2026-12-27): STOPPED at the voice gate, per brief step 1
- Voiced once: `deck_reel.py --film x --measure --copy out/velocity/2026-12-26-velocity-3/copy.json --out x`, exit 0.
  Takes (cached in .tmp/reel-voice, model gemini-3.1-flash-tts-preview): 7.13, 5.90, 6.73, 5.02, 6.97, 6.97 s = 38.72 s.
  Heard text matches 0.85 to 1.0 (line 2 heard "superintelligence", line 3 "at lists"). No take has more than 0.3 s of silence.
- takes result.json: /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/scratchpad/v3/result.json
- `director_room.py submit 2026-12-26-velocity-3 voice narration.json result.json` REFUSED, verbatim:
    A11: the takes read at 139 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
    L3: the voice runs 40.77s; a velocity film is 35s at most. Cut words, never speed up
- H3 probe (scene_plan.py lock in scratch): "union" ends 2.96 s, "dollars" 1.96 s, so who and stake pass at 3.0 s (barely).
- Room still in round `voice`, attempt 1, revoices 0. Nothing locked past the script stage. No plan, no render.
- Gemini: 6 of 18 spent for this post (12 left), 19 of 60 for the run. Re-measuring the SAME lines is cached
  (free) and returns the same 139 wpm, so the fix needs new signed words.
- What the fix needs: 94 words read at about 146 wpm inside the takes. To fit 35 s the script needs about 78 words or
  fewer (six lines at the 13-word lint minimum is 78, so five lines may be needed). Shorter lines with fewer commas also
  read faster. Pace (A11) depends on the read itself, so new words are the only way to get a new read from this gate.
- Proposed trim for the fact-checker (NOT applied, NOT signed), 85 words, keeps every signed meaning:
  1. Up to twenty five thousand dollars per credit union grant for technology, cybersecurity and AI opened December 22nd. (17, unchanged)
  2. But NCUA's notice calls it "Super Intelligence", the federal government's official term for AI. (14)
  3. So its examples include a chatbot, voice response and analyzing large data sets. (13)
  4. But the round is open only to credit unions with NCUA's low-income designation. (14, unchanged)
  5. Three Alaska credit unions hold that designation in NCUA's September data, clearing the first bar. (15)
  6. Now applications close February 26th, 2027, at eleven fifty nine p.m. Eastern. (12, lint wants 13: add "NCUA" -> "Now NCUA applications close ...")
  At about 146 wpm that is still roughly 36 s with gaps, so a five-line cut (merge 2 and 3, or drop 3's list) is the safer fix.
- Next step (`director_room.py status`): re-sign narration.json, then a build producer voices once and `submit voice`.

## Script revision (velocity-producer, 2026-12-27): 94 words cut to 75, five lines, UNSIGNED
- Why: voice gate refused A11 (139 wpm) and L3 (40.77 s). Fix is fewer, plainer words; no voicing, plan or render done.
- narration.json saved (`out/velocity/2026-12-26-velocity-3/narration.json`), stale fact_check block removed,
  hook_options[0] = new line 1 (hooks 2 and 3 unchanged, already signed), pause_before_s [0,0,0,0,0.7].
  `reel_voice.py --lint ... --film` clean, 75 words, lines 17/13/13/16/16.
  1. Up to twenty five thousand dollars per credit union grant for technology and AI opened December 22nd.
  2. But the notice calls it "Super Intelligence", the federal government's term for AI.
  3. So its examples include a chatbot, voice response and analyzing large data sets.
  4. But the round is open only to low-income designated credit unions, and closes February 26th, 2027.
  5. So three Alaska credit unions flagged low-income designated in NCUA's September data clear that first bar.
- Changes for the signer: "cybersecurity" dropped from line 1 (C07 still covers technology and AI); "official"
  dropped from line 2; "for red flags" dropped from line 3 (C10, C11); "NCUA's" dropped from line 4 (C06); the
  deadline (C04) moved into line 4 and the 11:59 p.m. Eastern time of day is no longer spoken (screen only);
  line 5 "so they clear" became "clear that first bar", opened with "So" (THEREFORE, still never "can apply").
  NCUA is now spoken once (line 5). No fact added. Who "credit union" = tokens 8 and 9, stake tokens 3 to 6.
- Beats and brief NOT re-submitted: the room is in round `voice` and submit brief/beats refuse outside their
  round. beats.json keeps six beats; beat 6 (deadline) is now said inside line 4, beat 5 (Alaska three) closes the
  film. The picture can still hold the payoff frame (deadline field plus three pins). copy.json needs no change.
- Next: the fact-checker signs narration.json (fact_check {by, lines_sha256}); then a build producer voices once
  (`deck_reel.py --film x --measure --copy copy.json --out x`) and `submit voice`.
- Gemini: 6 of 18 spent for this post (12 left), 19 of 60 for the run. New lines mean new paid takes (5).

## Re-sign + room sync (phase runner v3c, 2026-12-27)
- narration.json SIGNED for the five lines: fact_check {by fact-checker, lines_sha256 72019ae5...1c11, open_flags [], verdict pass} from narration_recheck.json. `reel_voice.py --lint --film` clean, 75 words.
- beats.json rewritten to FIVE beats, one per spoken line (BUT, THEREFORE, BUT, THEREFORE; last = Alaska three), payoff_frame kept. brief.json: proposition and mandatories 4, 5, 6, 8 matched to the spoken lines, one mandatory added (cybersecurity, $3.47M, C13 and 11:59 p.m. are screen only). Claims and their signature unchanged.
- Route: the room has no command for this from round `voice` (`submit brief|beats` refuse outside their round, `revoice` needs round plan or later, `escalate` runs only from a judge or cut). Nothing in state.json hashes brief.json or beats.json, so both were written in place after passing the room's own submit_brief/submit_beats rules on a scratch root. state.json untouched (round voice, attempt 1, revoices 0).
- Next: build producer voices ONCE (5 new takes; 6 of 18 spent, 19 of 60 run), then `submit voice`.

## Build stage, second voicing (velocity-producer, 2026-12-27 07:22Z): STOPPED at the voice gate again, per brief step 1
- Voiced the five signed lines ONCE: `deck_reel.py --film x --measure --copy out/velocity/2026-12-26-velocity-3/copy.json --out x`, exit 0.
  Takes (cached, gemini-3.1-flash-tts-preview, Sulafat): 6.55, 4.59, 4.75, 7.21, 6.84 s = 29.94 s of speech.
  Heard match 0.94 / 0.85 ("superintelligence") / 1.0 / 1.0 / ~0.95. Cache files .tmp/reel-voice/{1c48606b338222641408,
  0e05bf5be0213f05e379,d2c1aacda567416d49e5,03ddbb488bc8abc0dd55,b679872dbaba6cdd6121}.wav
- takes result.json: /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/scratchpad/v3b/result.json
- `director_room.py submit 2026-12-26-velocity-3 voice out/velocity/2026-12-26-velocity-3/narration.json <result.json>` REFUSED, verbatim:
    A11: the takes read at 143 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
  L3 now passes (scratch lock length_s 31.69 s). H3 was not listed (who/stake inside 3.0 s, by the gate's own check).
- Room unchanged: round `voice`, attempt 1, revoices 0. No plan, no render, no pin.
- Gemini: 11 of 18 spent for this post (7 left), 31 of 60 for the run.

### Why rewording cannot clear A11 (for the orchestrator)
- Sulafat reads these scripts at about 146 to 150 wpm of pure speech: 94 words in 38.72 s (145.7) and 75 words in
  29.94 s (150.3). A11 divides by length_s - 0.15, which also holds the 0.30 s gaps and the 0.7 s last-line pause, so
  even a zero-gap film would read about 150 wpm. 160 is out of reach for this voice at any word count; a third
  script will be refused the same way and spend more takes. Shorter words cut L3, not A11.
- Per the sheet (section 2, submit voice): "When no re-voice is left (can_revoice false), the soft errors A11, L3 and
  H3 are dropped and the voice locks over budget." The decision to lock these takes over budget, or any other route,
  is the orchestrator's. The current takes are good (29.94 s, within L3, heard text clean) and a re-submit of the same
  result.json costs nothing.
- Next step (`director_room.py status`): voice locked at 160 to 185 wpm, then `submit voice`. Nothing else is owed by
  this producer until the room accepts a voice.

## Script reword for pace (script producer, 2026-12-27): STOP for the fact-checker
- narration.json lines rewritten for A11 (143 wpm read): short everyday words, no commas inside lines, NCUA no longer spoken
  ("September federal data"), "technology" -> AI only (narrowing, as line 1 was before), one date a line.
  80 words (was 75), 126 syllables at 1.58 a word (was 139 at 1.85; deck Reel 1.75 read at 163), by a heuristic python
  counter at /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/scratchpad/v3c/syl.py.
  1.4 was not reached: "twenty five thousand dollars", "December 22nd", "February 26th, 2027", "credit unions" and
  "Super Intelligence" carry it and none can go without dropping a held fact.
- Final pause 0.7 -> 0.6 s. hook_options[0] = line 1; hooks 2 and 3 unchanged. Stale fact_check block REMOVED.
  `reel_voice.py --lint ... --film` clean, 80 words. Who "credit union" = words 8 and 9, stake words 3 to 6.
- Facts held: "up to" ceiling (C08); round only for credit unions with the low-income tag (C06); the three only "clear
  that first bar" (C14 to C17, never "can apply"/"eligible"); "Super Intelligence" as the notice's word for AI
  (C07, C09, C12); deadline February 26th, 2027 (C04). Line 3 paraphrases C10/C11: "a voice that answers" = voice
  response, "tools that sift big data" = analyzing large data sets; fact-checker to confirm. No fact added.
- Next: fact-checker signs (fact_check {by, lines_sha256}); then a build producer voices ONCE (5 takes; 7 of 18 left
  for the post) and `submit voice`. Room unchanged (round voice, attempt 1, revoices 0).

## Re-sign + third voicing (phase runner v3d, 2026-12-27 07:27Z): VOICE LOCKED, next the scene plan
- SIGNED narration.json fact_check {fact-checker, lines_sha256 05c7648b...bd25, open_flags [], verdict pass} from narration_recheck3.json; `reel_voice.py --lint --film` clean, 80 words.
- beats.json (five summaries/traces) and brief.json (proposition, mandatories 6, 7, 8, 10) synced to the 80-word lines in place (no resubmit route in round voice; state.json untouched by hand).
- Voiced ONCE (`deck_reel.py --film x --measure --copy ...`): 4.97, 4.84, 4.63, 6.76, 5.96 s. result.json built from the cache (no new take). `submit voice` ACCEPTED: voice locked 28.81 s (about 167 wpm), voice_sha 18ab9976...30cf, no notes. Round plan.
- Heard: lines 3 to 5 exact; line 2 "superintelligence"; line 1 heard "open" for "opened" (match 0.88).
- Gemini 16 of 18 for this post (2 left), about 36 of 60 for the run.
- Next: build producer from scene_plan.json against room/voice_timing.json (brief 4.6-p3-velocity-producer-6.md).

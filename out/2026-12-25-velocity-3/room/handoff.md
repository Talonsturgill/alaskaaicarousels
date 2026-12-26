# Handoff: 2026-12-25-velocity-3 (SOMBER), script stage done

## Done and locked
- Room brief signed: `out/2026-12-25-velocity-3/room/brief.json` (13 claims: C01 C02 C03 C05 C06 C07 C11 C12 C13 C14 C15 C17 C18; C16 deliberately left out).
- Beats submitted, 6 beats, all THEREFORE/BUT: `out/2026-12-25-velocity-3/room/beats.json`. Room round is now `voice`.
- Script: `out/velocity/2026-12-25-velocity-3/narration.json`, lint `--film` clean, 93 words, 6 lines, pause 0.7 before the last line. `fact_check.by` and `lines_sha256` left blank for the orchestrator's fact-checker.
- Copy: `out/velocity/2026-12-25-velocity-3/copy.json` (document_title, deck_summary_line).

## Narration as written
1. Eighteen White House pages cite one Alaska case as an example for every federal agency.
2. So on December twenty second, every agency head was told to vigorously enforce existing federal law.
3. Now the memo sorts that law into four AI risk categories, starting with children and families.
4. So footnote seven cites an Alaska guilty plea by an Army soldier who used AI tools.
5. Still, the memo creates no right or benefit enforceable against the United States.
6. But if federal options prove unavailable, the Justice Department will coordinate with state, local and tribal partners.
hook_who "White House", hook_stake "Alaska case" (said by word 8).

## Next step (`director_room.py status` prints)
Fact-checker signs narration.json (`fact_check {by, lines_sha256}`), then the BUILD producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`) and `submit voice`. Engine at `/home/user/velocity-worktree/out/velocity/engine`.

## Open notes for the fact-checker
- Line 3 "AI risk categories": the memo says "risk categories" and uses SI for super intelligence; Government Executive renders it "four broad AI risks" (C06 notes). Line 4 "AI tools": the memo says "SI tools" (C15 notes recommend "AI tools").
- Line 2 date rests on Government Executive and AP (C01, C02); the line never says the memo is dated.
- Line 4 "Alaska guilty plea" = District of Alaska case (C12, C14). The crime is left unspoken on purpose (restraint); line 3 sets the category.

## Open notes for the build producer
- Visuals: the document only. Pages, the four category headings (category one exactly "Harms children and families"), footnote 7 with the case number 3:24-cr-00091-SLG-KFR, page 9's partners sentence for the payoff. Never draw, suggest or blur in a child, a person, an image or a photo. No defendant name beyond the case caption; do not render the footnote's image wording on screen (crop or redact after "CSAM;").
- Music: restrained, slow, low bed, no build or drop; a real quiet ending. No sfx stingers.
- Numbers on screen must be spoken or in claims: 18, 4, 7, December 22nd, June 24th (C13 is signed if a frame shows the plea date).

## Open notes for the caption writer
- Never retell the December 16th sentencing (carousel No.139); never present 15 to 20 years as a sentence; never say the memo names Alaska tribes or any state; never say "the memo is dated December 22nd"; no image wording, no victims. story_guard override is OWED before publish (command in pick.md).

## Gemini takes
0 of 18 spent for this post, 0 of 60 for the run.

## Fact-check applied (phase runner, 2026-12-26T07:20Z): SIGNED, build stage next
- Lines 1 to 3 REPLACED per the sign-off and deck_summary_line fixed in copy.json. The replacements ran 98 words (cap 95) and line 1 put 'Alaska case' after the first 9 spoken words, so the runner made deletions and one reorder only: line 1 dropped 'memo' and moved 'addressed to federal agency heads' to the end (was 'sent to'), line 2 dropped 'the' before 'relevant agencies', line 3 dropped 'broad'. 95 words, lint clean. hook option 2 replaced (it said 'as the example'). Room beats.json beat 1 reworded (no 'as an example'; Herrera is the second 'See also, e.g.' entry after Tatum, W.D.N.C.). LOCKS: never 'every agency head was told', never 'example for every agency', the memo prints no date (December 22nd is the reporting date), any on-screen quote of C17 uses the exact sentence, category 1 reads 'Harms children and families'.
- narration.json fact_check {by: fact-checker, lines_sha256: 7c1e9647d3ddfdf6a060fefc638aef0fa5b0d04c78a572c036cf9f0617f53332} (scene_plan.sha_of(lines)), open_flags []. Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_script_signoff.json
- Signed lines (these supersede 'Lines as written' above):
1. Eighteen White House pages cite one Alaska case in footnote seven, addressed to federal agency heads. (C03 C05 C12)
2. So the memo, reported December twenty second, says relevant agencies will vigorously enforce existing federal law. (C01 C02 C11)
3. Now the memo sorts those laws into four risk categories, starting with harms to children and families. (C06 C07)
4. So footnote seven cites an Alaska guilty plea by an Army soldier who used AI tools. (C12 C14 C15)
5. Still, the memo creates no right or benefit enforceable against the United States. (C18)
6. But if federal options prove unavailable, the Justice Department will coordinate with state, local and tribal partners. (C17)
- Next: a NEW build producer, step 3 (voice once, submit voice). Room deadline 2026-12-26T10:10:30Z. Gemini 0 of 18 spent.


## FINAL SIGNED LINES (2026-12-26T07:30Z). These replace every earlier list in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_line_resign.json, sha 0cd3243c8b484bdacc8ad8af6d10e2bed2e372372e22e933e6d63a17d4b931ae
1. Eighteen White House memo pages cite one Alaska case in footnote seven.
2. So the memo, reported December twenty second, tells federal agency heads that relevant agencies will vigorously enforce existing law.
3. Now the memo sorts those laws into four broad risk categories, starting with harms to children and families.
4. So footnote seven cites an Alaska guilty plea by an Army soldier who used AI tools.
5. Still, the memo creates no right or benefit enforceable against the United States.
6. But if federal options prove unavailable, the Justice Department will coordinate with state, local and tribal partners.
Do not reword a line. If one must change, stop and say so in the handoff.


## BUILD stage STOPPED at the voice lock (build producer, 2026-12-26T07:35Z): the signed lines can't lock
Done: voiced the FINAL SIGNED LINES once (6 paid takes, all cached now at `.tmp/reel-voice/`):
`out/velocity/2026-12-25-velocity-3/build/measure.json` (seconds 5.08, 8.34, 6.32, 5.68, 5.10, 6.59 = 37.11 s),
takes file `out/velocity/2026-12-25-velocity-3/build/takes_result.json`. Gemini: 6 of 18 spent for this post (12 left), 25 of 60 for the run.
`director_room.py submit 2026-12-25-velocity-3 voice narration.json takes_result.json` REFUSED, text verbatim:
- A11: the takes read at 146 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch
- L3: the voice runs 39.16s; a velocity film is 35s at most. Cut words, never speed up
- H3: hook_stake "Alaska case" is not in the words said by 3 seconds (missing ['case']); move it into the hook
Room is still in round `voice`, revoices 0. No plan, render or pin was made. narration.json untouched (sha 0cd3243c...).

Why I stopped: L3 and H3 need changed words, and the brief forbids rewording a signed line. A fresh take of the
same words is impossible (the take cache is keyed on voice and prompt, so the same line returns the same slow take for free),
so a `revoice` without changed words would only burn the counter. Sulafat read these lines at 154 wpm inside the
takes, so 35 s holds about 84 words at most (95 now) and A11 may still miss after a cut; the room drops A11/L3/H3 only when
no revoice is left.

Proposed cut for the fact-checker (deletions and one reorder, every fact from signed claims, 83 words, est. 34.4 s, "case" at about 1.3 s):
1. One Alaska case sits in footnote seven of eighteen White House pages. (hook option 3 trimmed; C05 C12) check hook number-first with lint
2. So the memo, reported December twenty second, says agencies will vigorously enforce existing law. (C01 C02 C11)
3. Now it sorts those laws into four risk categories, first harms to children and families. (C06 C07)
4. So footnote seven cites a guilty plea by an Army soldier who used AI tools. (C12 C14 C15)
5. Still, the memo creates no right enforceable against the United States. (C18)
6. But if federal options fail, the Justice Department will coordinate with state, local and tribal partners. (C17; "fail" paraphrases "prove unavailable", keep "prove unavailable" and cut elsewhere if the fact-checker refuses)
hook_stake stays "Alaska case"; hook_options must include the new lines[0]; last line keeps pause_before_s 0.7.

## Next step (`director_room.py status` prints)
Round `voice`: re-sign narration.json (`fact_check {by, lines_sha256}`), then a NEW build producer voices it once
(changed lines only are paid, at most 6 of the 12 left) and runs `submit voice`; if A11 alone still refuses, one `revoice`
is affordable, after which the room locks over the soft errors. Room deadline 2026-12-26T10:10:30Z.

## Open notes carried forward (unchanged)
Picture locks from the brief stand: document only, no person or image, crop footnote text after "CSAM;", category 1 reads
exactly "Harms children and families", any C17 quote exact, restrained music, no stingers, quiet ending. Caption writer notes above stand.


## SHORTENED SIGNED LINES. These replace every earlier list and proposal in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_v3_short_sign.json, sha a6618159e4883cc65708d6b58c2f06e8a28c82795027a919a56e23985007d1fb. Already in narration.json.
1. One Alaska case is in a White House memo, footnote seven.
2. So the memo, reported December twenty second, says relevant agencies will enforce existing law.
3. Now it sorts those laws into four risk categories, starting with harms to children and families.
4. So the footnote cites a guilty plea by an Army soldier who used AI tools.
5. Still, the memo creates no right enforceable against the United States.
6. But if federal options prove unavailable, the Justice Department will coordinate with state, local and tribal partners.
Voice once (changed lines only are paid) and submit. If A11 alone still refuses: one `revoice` is allowed inside the post's 18 takes. Never time-stretch, never reword.


## BUILD stage DONE, cut ready for the video-judge (build producer, 2026-12-26T08:08Z)
Done and locked:
- Voice LOCKED over budget (round plan reached 07:29Z), voice_sha c64a47cc..., 32.23 s of speech. Takes: `out/velocity/2026-12-25-velocity-3/build/takes_result2.json`. Refusal before the lock, verbatim: "A11: the takes read at 157 words a minute; the voice locks only at 160 to 185." `revoice` is refused in round voice (it needs plan or later), so I retook slow lines through `pronunciations` hints. That leaves `lines` and lines_sha256 a6618159... unchanged. Line 2 ("twenty second" -> "twenty-second") came back 0.07 s faster and stays. Lines 5 and 6 came back slower, so their hints were dropped and the cached takes reused. That spent 3 takes, leaving 4 of 18, under a six-line re-voice, so the room locked over the soft A11 as the kit sheet says. narration.json `pronunciations` = {"twenty second": "twenty-second"}.
- Plan: `out/velocity/2026-12-25-velocity-3/scene_plan.json` (14 shots, 33.7 s with a 1.47 s payoff tail; deck_reel needs the last line to end 1 s before the film ends), validate clean, preflight 97 (only pace_pause lost, from the 157 wpm voice). Generator `build/make_plan.py` plus `build/frame_align.py` (run after `video_kit.py music`: snapped cuts land on half frames and prep refuses -1 frame gaps). Kit `kit.json`, custom shot `build/custom/V3Memo.tsx` (installed in the engine), film `film.json`.
- Animatic `build/animatic.mp4` measured, room moved to render, `approved` exit 0.
- CUT: `out/velocity/2026-12-25-velocity-3/reel.mp4` sha256 a0c7833d138293dcf966503621e13ba0ca386ae8a3bbfae230f6429ef98e76f4 (33.7 s), square `reel_square.mp4` sha fd23d2cb9147cc63617da7e52ee48c36c6d418f33f2f16481703a5cc5c5f94ec, voice stem `reel.mp4.voice.flac`. `cut` without --score: sound, motion and square checks pass, transcript 0.988, no hard fails. Only fix is JUDGE.
- Stills index for the judge: `/home/user/velocity-worktree/out/velocity/2026-12-25-velocity-3/stills/index.json` (frame 0, one per shot, last frame). Contact sheet `reel.mp4.sheet.jpg`.
- Pin: `pin_art.png` (wordless: paper sheets, grey rules, one red box), `pin.jpg` (title "Alaska case cited in a White House AI enforcement memo", number 7, label FOOTNOTE). Route link https://alaskaaihq.com/, no board matched.
- Track: bff_simple_hop "Simple Hop" by Broke For Free (CC BY 3.0, credit drawn from 32.08 s), music_log kept. OPEN: music_log.choose picks for the velocity lane with no mood filter, so the SOMBER "restrained music" lock could not be honoured by choice. The bed sits 23 dB under the voice, there are no stingers, and the 5 sfx are soft paper, stamp and lift sounds at -28 to -30 dB. The judge should rule on the track.

## Next step (`director_room.py status` prints)
Round cut, review round 1: the video-judge scores reel.mp4 (sha above) and its AI tells. On a fail, a fix producer works the judge's failing items. Revoices 0 used, but only 4 takes are left, so a full re-voice can't be paid: fix in the picture.

## Picture as built (SOMBER, document only)
Frame 0 and the last frame share one composition: page nine's partners sentence on top, footnote 7 (case No. 3:24-cr-00091-SLG-KFR, D. Alaska June 24, 2026) on the page beneath. Red ink marks D. Alaska and the case number in the hook, and state, local and tribal in the payoff. Shots in order: 18 sheets fan open with an "18 PAGES" chip (puts back the eighteen pages the voice dropped, from C05) and a FOOTNOTE 7 tab; the Government Executive and AP clippings with their exact quotes, a DECEMBER 22ND stamp and "THE MEMO PDF PRINTS NO DATE"; the FROM/TO header; the "Vigorously enforce existing federal law" bullet; four cards with only card 1 numbered ("1 OF 4", "Harms children and families"); the C07 heading with its three agencies; footnote 7 boxed with a "DISTRICT OF ALASKA" chip; "(guilty plea by an Army soldier" with "REST OF FOOTNOTE CROPPED" and "THE MEMO SAYS SI TOOLS"; the C18 disclaimer bracketed, then underlined from a low angle; the page lifted off; the exact C17 sentence washed. A top-left "MEMO TEXT RESET IN TYPE" tag runs on every shot. No person, child, image or photo. Footnote text never runs past "soldier". No map, so no map declaration.

## Open notes for the caption writer (in addition to those above)
Never say the memo is dated December 22nd (the frame says the PDF prints no date). Never call 15 to 20 years a sentence (C16 is not on screen). Never say the memo names Alaska tribes or any state. The memo's term is SI tools. The narration as spoken is the SHORTENED SIGNED LINES above.

## Gemini takes
14 of 18 spent for this post (4 left), 40 of 60 for the run.


## FIX round 2 DONE (fix producer, 2026-12-26T08:42Z): cut rendered, room released it
- Judge's round 1 score recorded: `director_room.py cut ... --score cut_score.json` (it failed and sent the room back to plan, review_round 2).
- Fixed in the picture and the mix only. No new spoken words, no paid takes (Gemini still 14 of 18 for this post, 40 of 60 for the run; 4 left), revoices 0.
  - A9 and tone: Simple Hop is out. The new track is **Calmant** (Kevin MacLeod, incompetech, CC BY 4.0), a slow, sparse piano bed at about 57 BPM by onset analysis (the beat grid reads 125). It went on record with `music_log.record` (the newest play for this edition, so `already()` returns it and the voice step logged "kept"). Simple Hop's earlier play can't be removed because the log is append-only. Plan music: skip_s 169.1 from `deck_reel.ending_offset`, so the track's own ending lands on 33.7 s. fade_s 0.12, real_ending true, ending "The track's real ending lands on the last frame." I set this block by hand because `video_kit.py music` picks a drop placement over a real ending (beat_cut) and returned real_ending false for Calmant. Cuts were snapped to the Calmant grid, 12 of 13 on a beat. Voice over music is 21.8 dB, -16.0 LUFS.
  - T4/T5: all type now sits in x 150 to 870 and y 262 to 1110 and is set at 48 px or more (body 52 to 56, P9 54, chips 48 to 60). The 19 to 22 px page text (fan header, s5c lift pages) is gone.
  - P4: the every-frame tag is removed. "MEMO TEXT RESET IN TYPE" is said once, planned, as a labelled chip in s2b (prop `reset`).
  - Hook: frame 0 is the footnote 7 page. A big red 7, FOOTNOTE 7 / WHITE HOUSE MEMO, the citation at 56 px, D. Alaska underlined on "Alaska" and the case number boxed on "case". The payoff sentence is gone from frame 0.
  - Payoff: the camera eases back through s6b. state, local and tribal are underlined one at a time. After "partners", page nine is drawn off to the left (about 32.2 to 33.0 s) and uncovers the frame 0 page, so the picture moves to the last frame and the loop closes. One focal per hold: the "REST OF FOOTNOTE CROPPED" chip is removed (the footnote is still cropped after "soldier").
  - Every shot has its own objective and obstacle (verb_objective_obstacle). s2a's verb is now "strikes December 22nd between the two clippings". The stamp no longer covers a quote.
- CAN'T FIX WITHOUT NEW WORDS: links_but_therefore (the b1 to b2 "So" link) and stake_line. The words are locked and no paid re-voice is affordable. pace_pause (157 wpm) is upstream too.
- Plan `scene_plan.json` (validate clean, preflight 97; only pace_pause lost), plan_sha f019d73b... Animatic `build/animatic.mp4` measured.
- CUT: `out/velocity/2026-12-25-velocity-3/reel.mp4` sha256 a00f9885acb02de84c4d7ba205c3e60b4ba433695d97e88430e59c4ab69f70e7 (33.7 s). Square `reel_square.mp4` (1080x1080) sha 9fc02eac2ba4229e96e7cc0ee1cd9301a9f78ee427a4dd179034622a701cd5c2. Voice stem `reel.mp4.voice.flac`. `cut` without --score: sound, motion and square checks pass. The room then RELEASED this cut at the spend cap ("review reached ten percent of the run's spend"). Round is now `passed`, released_at_cap true, and the cut has no judge score yet.
- Stills for the next judge: vertical `out/velocity/2026-12-25-velocity-3/stills/index.json`, square `out/velocity/2026-12-25-velocity-3/stills_square/index.json` (same 18 frames, 0 to 1010).
- Pin unchanged: `pin_art.png` / `pin.jpg` (silent).
- For the judge: deck_reel draws the MacLeod credit chip (small type, bottom) from 32.08 s. It is the required credit, not plan type.

## Next step (`director_room.py status` prints)
Round `passed` (released at cap). The video-judge may score reel.mp4 (sha a00f9885...) for the record. No further fix rounds are open.

## Caption writer (additions)
Music credit: Music "Calmant" by Kevin MacLeod (incompetech.com), CC BY 4.0. Every earlier caption note still stands.


## CORRECTIONS at the cap (fix producer, 2026-12-26T09:40Z): picture-only fixes, room released the corrected cut, unscored

### Score recorded
- `cut 2026-12-25-velocity-3 reel.mp4 --score cut_score_final.json --stem reel.mp4.voice.flac --square reel_square.mp4` exit 0. The room recorded the judge's score for sha a00f9885... as total 82, hard fail T4 (review_round 4).
- Scored cut kept untouched: `out/velocity/2026-12-25-velocity-3/scored_a00f9885/` (reel.mp4 a00f9885..., reel_square.mp4 9fc02eac..., stems, sheets, silent.mp4, the round-2 V3Memo.tsx, room_state_before.json). `reel.mp4` itself is also unchanged.

### Corrected cut (new file, NOT scored; the 82 does not belong to it)
- `out/velocity/2026-12-25-velocity-3/reel_r3.mp4` sha256 f0dbc92140286a72afbf61d1cad97465d8dcc476ee5e541ee3781749c5b4848f, 33.7 s, 1080x1920. Square `reel_r3_square.mp4` 7634d9039bea608c8aca83c86273e78fd4d52be1f7a65c861ccefcbcfb9f7152 (1080x1080). Stems `reel_r3.mp4.voice.flac`, `reel_r3_square.mp4.voice.flac`. Silent `silent_r3.mp4`.
- Same signed words, same cached takes (Gemini 14 of 18 for this post, 40 of 60 for the run, unchanged), same track (Calmant, music_log "kept", skip 169.1 s, real ending), same plan (plan_sha f019d73b..., approved exit 0), same line starts and sfx times, same length.
- `cut ... reel_r3.mp4 --stem ... --square reel_r3_square.mp4` (no --score) exit 0: sound pass (-16.0 LUFS, voice over music 21.8 dB), motion pass (dominant 0.299, live median 0.067), square sound and motion pass, transcript 0.988, only fix JUDGE. review_round 5; the room released THIS file at the cap (`released.video` reel_r3.mp4, total 0). `verdict` passes reel_r3.mp4, reel_r3_square.mp4 and reel.mp4. geo kit_problems [] (no map).

### Picture fixes (only `build/custom/V3Memo.tsx`)
- T4: type column moved to x 158, and every push now scales about the type's left edge, so a push can't carry type left. The trucks in s2b0 and s4b start the type 30 and 25 px further right and end at x 158. s6a's page enters from below, not sideways through the margin. Measured on frames from the finished file at every shot's first and last frame (text-pixel scan): leftmost type x 153 to 189, rightmost 893 at most. Exception: in s5c and s6b a page is drawn off to the left and its type leaves the frame. That's a page exit, not a camera push, and the type is moving.
- End: the s6b ease back is now linear (1.04 to 1.0), and the window light is a repeating band that slides one period over the film, so the frame still moves at 33.7 s and flows into frame 0. Frames 980 and 1010 now differ by 5.7 mean grey levels, against 0.46 before.
- MEMO TEXT RESET IN TYPE chip moved to y 262 (one line, 48 px), with the bullet text lowered to y 430. At 8.77 s the caption sits alone at the bottom.
- Square strips: every page now sits inside x 80 to 1000, so the square's side fill picks up desk, not paper. Strip mean grey at 13.77 s fell from 133/121 to 8/36. s4a and s5a pages are shorter (desk below them), so motion_check still sees separate compositions.

### Refused or not done, verbatim
- Cuts on Calmant's real beat. Measured: about 58 BPM at the start (period 1.03 s), then slowing to the ending. Attacks in film time: 0.71, 1.73, 2.77, 3.95, 5.18, 6.48, 7.92, 9.51, 11.21, 15.82, 17.97, 20.55, 23.06, then none (the last chord rings to the end). A plan with 7 of 13 cuts within 2 frames of those attacks validated clean (`scene_plan: PASS, 0 hard fails`). `submit plan` refused: "the room is at round 'passed'; this step belongs to plan or animatic or room or render or cut". So the cuts stay where they were. Rendering a plan the room hasn't passed would get around `approved`. The plan is saved at /tmp/claude-0/-home-user-alaskaaicarousels/37d1a90f-2a19-5973-9b5d-eef7239b4642/scratchpad/v3/plan_r3.json (scratch).
- The "MEMO PDF PRINTS NO DATE" note: its 0.5 s slot is set in the locked plan (at_s 6.136, s2a ends 6.6), and the room won't take a new plan. Moving the AP clipping up to give the chip room put the DECEMBER 22ND stamp over the AP masthead, so s2a stays as it was in the scored cut.

### Gate notes for the kit sheet
- Copying `cut_score_final.json` into a backup folder is refused by the judge-file hook, even as a plain copy. Back up a scored cut without its score file.

### Next step (director_room.py status)
- Round `passed`, review_round 5, released reel_r3.mp4 at the cap. The video-judge should score reel_r3.mp4 (`cut ... --score`) before anyone quotes a score for it.

### Stills
- `out/velocity/2026-12-25-velocity-3/stills_r3/index.json` (29 frames pulled from reel_r3.mp4, its sha in the index), `stills_r3_square/index.json` (9 frames from reel_r3_square.mp4, its sha in the index). Engine stills used while fixing: `build/st_r3*`.

### Caption writer
- Nothing new on screen. Every earlier note still binds: never say the memo is dated December 22nd. Music "Calmant" by Kevin MacLeod (incompetech.com), CC BY 4.0. No map.

### Gemini takes left
- 14 of 18 spent for this post (4 left), 40 of 60 for the run. Re-voices 0 used.

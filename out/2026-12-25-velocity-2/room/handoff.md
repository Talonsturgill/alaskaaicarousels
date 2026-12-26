# Handoff: 2026-12-25-velocity-2 (deep learning maps Nome thaw ponds), SCRIPT stage done

## Done and locked
- Room round brief: SIGNED (`out/2026-12-25-velocity-2/room/brief.json`, claims C01 to C13, fact_check by fact-checker).
- Round beats: ACCEPTED (`out/2026-12-25-velocity-2/room/beats.json`, 6 beats, THEREFORE, THEREFORE, BUT, BUT, THEREFORE).
- Narration: `out/velocity/2026-12-25-velocity-2/narration.json`, 6 lines, 90 words, lint `--film` clean.
  hook_who "Nome, Alaska", hook_stake "permafrost", pause_before_s 0.7 on the last line, voice Sulafat,
  pronunciations Nome, ArcGIS, F1. fact_check left blank for the orchestrator's fact-checker to sign.
- Copy: `out/velocity/2026-12-25-velocity-2/copy.json` (document_title, deck_summary_line).

Lines as written:
1. Permafrost in Nome, Alaska, from 2012 to 2023, kept melting into new thaw ponds. (C04 C05 C06 C10)
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data. (C02 C03)
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge. (C07 C06)
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds. (C08 C09)
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions. (C11)
6. So the paper ran December 23rd in the Journal of Water and Climate Change. (C01)

## Next step (director_room.py status)
Round `voice`. Orchestrator's fact-checker signs narration.json (`fact_check: {by, lines_sha256}`), then a NEW
build producer voices it ONCE (`deck_reel.py --film ... --measure --copy copy.json --out ...`) and runs
`submit 2026-12-25-velocity-2 voice narration.json result.json`, steps 3 onward, engine at
`/home/user/velocity-worktree/out/velocity/engine`.

## Open notes
- Pace: 90 words. At ~159 wpm plus gaps it lands near 34 to 35 s, right at VELOCITY_MAX_S 35. If the measure
  runs long, the cheapest trim is line 4 "means it misses ponds" kept, drop nothing else; tell the fact-checker first.
- Fact-checker attention: line 1 "kept melting into new thaw ponds" joins C06 (emerging ponds), C10 (ponds indicate
  permafrost melt) and C05 (discontinuous permafrost, linked to Nome by reading, conf 0.88). Line 5 says "this
  tracking" for the abstract's unretrieved subject (C11 notes allow "the authors call it ...").
- H3 note: the lint expands years to words, so "From 2012 to 2023, Nome..." pushes Nome past token 9; the line
  leads with "Permafrost in Nome, Alaska" and keeps the number at word 5.
- Picture (beats): Nome-area tile, ponds appearing 2012 to 2023 (no counts or trend shown); a 30 to 50 cm pixel at
  true scale beside one pond; detector boxes with a few ponds honestly left unboxed for the F1 beat; on-screen
  numbers 0.88 and 0.70 exactly, never a recall figure. Map labels only from the gazetteer via geo_check.py.
- Funding (C12) is not spoken. If shown on screen or in captions, name the Cold Regions Research and Engineering
  Laboratory and the Broad Agency Announcement Program, never "Army" or "Army Corps".
- Caption writer: VOICE MODE TRUE for this edition's captions only (not LinkedIn, not Pinterest); narration stays
  house voice. Must not claim: any pond count, area change or trend; "near Nome"; "small amount of data";
  "easily transferable"; risk to any Nome road, runway or building; an Alaska-based author; a recall figure;
  anything about Fairbanks, seismic sensing or the deck's paper.

## Gemini takes left
18 of 18 for this post (spent 0), run spend unchanged by this stage.

## Fact-check applied (phase runner, 2026-12-26T07:20Z): SIGNED, build stage next
- Line 1 REPLACED per the sign-off (old 'kept melting into new thaw ponds' implied a trend; every pond count, area change and year-by-year trend is KILLED). The checker's line failed the lint (number first vs hook_who/hook_stake inside the first 9 spoken words), so the runner reordered its own words with 'In' dropped, adding no meaning: 'Over Nome, Alaska, permafrost from 2012 to 2023, a study tracked thaw ponds emerging.' hook_options rewritten as reorderings of the signed line (the old three all carried the trend). Room beats.json beat 1 and brief.json proposition reworded to drop 'kept melting ... year after year'. PICTURE LOCK: never show ponds growing, multiplying or spreading over the years; no count, area or trend on screen or in captions. Voice mode TRUE for captions only (not LinkedIn, not Pinterest).
- narration.json fact_check {by: fact-checker, lines_sha256: f9f4dd2de5696260127ce77256cd2372dd8cdfa251dbd9e4da0926b4adf343d2} (scene_plan.sha_of(lines)), open_flags []. Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_script_signoff.json
- Signed lines (these supersede 'Lines as written' above):
1. Over Nome, Alaska, permafrost from 2012 to 2023, a study tracked thaw ponds emerging. (C04 C05 C06)
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data. (C02 C03)
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge. (C07 C06)
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds. (C08 C09)
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions. (C11)
6. So the paper ran December 23rd in the Journal of Water and Climate Change. (C01)
- Next: a NEW build producer, step 3 (voice once, submit voice). Room deadline 2026-12-26T10:10:30Z. Gemini 0 of 18 spent.


## FINAL SIGNED LINES (2026-12-26T07:30Z). These replace every earlier list in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_line_resign.json, sha 5bf63afad37d5fccaa69a35db8197e816ec459b2b44c169e72a4be8577f3f913
1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked as they emerged over permafrost.
2. So researchers trained a deep learning detector in ArcGIS Pro on minimal training data.
3. Now it maps those ponds at thirty to fifty centimeter detail, watching new ones emerge.
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses ponds.
5. Yet the authors call this tracking a crucial aspect of mitigating infrastructure risk in Arctic regions.
6. So the paper ran December 23rd in the Journal of Water and Climate Change.
Do not reword a line. If one must change, stop and say so in the handoff.

## BUILD stage, 2026-12-26T07:25Z: STOPPED at the voice lock (signed lines refused on pace, no line reworded)
- Voiced the FINAL SIGNED LINES once: `deck_reel.py --film x --measure --copy out/velocity/2026-12-25-velocity-2/copy.json --out x`.
  Takes cached in `.tmp/reel-voice/` (all six now free to reuse). Seconds: 7.16, 5.72, 5.28, 7.21, 5.85, 4.54 = 35.76 s audio.
  Gemini spent 7 of 18 for this post (one line took a retry), 25 of 60 for the run. Left: 11 post, 35 run.
- Takes result: `out/velocity/2026-12-25-velocity-2/takes_result.json` (voice_takes shape, matches the signed lines).
- `director_room.py submit 2026-12-25-velocity-2 voice narration.json takes_result.json` REFUSED, exact text:
  "A11: the takes read at 145 words a minute; the voice locks only at 160 to 185. Voice the lines again (reel_voice asks for about 170), never time-stretch"
  "L3: the voice runs 37.81s; a velocity film is 35s at most. Cut words, never speed up"
- Why I stopped: the fix the gate names is cutting words, and this handoff says never reword a signed line. Room stays in round `voice`, attempt 1;
  `status` next: fact-checker signs the exact lines, voice once, `submit EDITION voice narration.json result.json`.
- Root cause: Sulafat read this script at about 2.5 words a second (lines 1 and 4 slowest, 2.1 and 2.4 w/s: the commas around "Alaska" and the
  spelled decimals). The same text always returns the same cached take, so a re-take of the signed words changes nothing.
- PROPOSAL, unsigned, lint `--film` clean, 78 words: `out/2026-12-25-velocity-2/room/proposed_trim_narration.json`
  1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked emerging over permafrost.
  2. So researchers trained a deep learning detector on minimal training data.   (ArcGIS Pro moves to an on-screen label, C02)
  3. Now it maps those ponds at thirty to fifty centimeter detail.   (drops "watching new ones emerge", also safer for the no-trend lock)
  4. (signed line 4 unchanged)
  5. Yet the authors call this tracking crucial to mitigating Arctic infrastructure risk.   (C11 paraphrase, "the authors call it ...")
  6. (signed line 6 unchanged)
  Estimate at the measured rate: about 31 s audio, length about 33 s, so L3 clears. A11 likely still fails (about 142 wpm): the 160 floor needs
  about 2.85 words a second from the voice, and this voice gave 2.54. Only lines 1, 2, 3 and 5 would be paid (4 takes, cached 4 and 6 free).
- Gate fact for the orchestrator (director_room.py, `can_revoice`): soft errors A11, L3, H3 drop at the voice lock only when the room cannot pay
  another full voicing (post budget left under 6) or two re-voices are spent. With 11 left, a trimmed voicing of 4 lines leaves 7, so a second
  A11 refusal would still block. Decide whether to accept the A11 shortfall that way or relax the line words further; I did not spend toward it.
- Line 4 "ponds" was heard as "pawns" (heard_match 0.76). A pronunciation entry for "ponds" would change the take digest of every line that says it.
- Nothing built yet: no voice_timing.json, scene_plan, stills, animatic, cut or pin. Engine clone untouched at out/velocity/engine.

## Gemini takes left
11 of 18 for this post, 35 of 60 for the run.


## SHORTENED SIGNED LINES. These replace every earlier list and proposal in this file
Sign-off: /home/user/alaskaaicarousels/out/2026-12-25/briefs/results/velocity_v2_short_sign.json, sha 410a1c7c2fbaf69562f88dc354a520abcade24a696d7aed569efca055e4aaaae. Already in narration.json.
1. Nome, Alaska, thaw ponds from 2012 to 2023 were tracked as they emerged over permafrost.
2. So researchers trained a deep learning detector on minimal training data.
3. Now it maps those ponds at thirty to fifty centimeter detail.
4. Still, an F1 of zero point seven against zero point eight eight precision means it misses some ponds.
5. Yet the authors call this tracking crucial to mitigating Arctic infrastructure risk.
6. So the paper ran December 23rd in the Journal of Water and Climate Change.
Voice once (changed lines only are paid) and submit. If A11 alone still refuses: one `revoice` is allowed inside the post's 18 takes. Never time-stretch, never reword.

# Handoff, deck Reel No.148 (2026-12-29), attempt 2, BEATS AND SCRIPT, STOPPED for the fact-checker

## Status
Room round `voice`, attempt 2, revoices 1 of 2 used. Beats submitted (6 beats, accepted). narration.json holds the
new script, UNSIGNED (`fact_check.by` empty, one open flag). Next: the fact-checker signs per
`briefs/6-7-fact-checker-1.md`, writing `room/factcheck_signoff3.json`; the main session writes
`fact_check {by, lines_sha256, open_flags: []}` into narration.json. Then the build producer voices once
(`deck_reel.py --film x --measure --copy out/2026-12-29/copy.json --out x`) and runs `submit 2026-12-29 voice ...`.

## Done and locked (files)
- `room/beats.json` (submitted). The old one is `room/beats_attempt1.json`.
- `narration.json` (new, lines_sha256 674f6e9224d1f5ce9fe4e022609a1f0baa9477961709696e17633dd59ebc808c). Old signed
  script kept as `narration_signed_v1.json`.
- Lint `reel_voice.py --lint out/2026-12-29/narration.json --film`: clean, 91 words.
- Syllable estimate, with no paid call: `film/voice_timing_estimate_attempt2.json`, length 33.42 s, 164 wpm, "buyers"
  at 2.94 s (H3 window 3.15). Preflight on a scratch plan with the new lines: links_but_therefore,
  one_fact_per_sentence, stake_line, pace_pause and hook_concrete_noun all pass. The only misses are picture items
  from the shifted old shots.

## The script (estimated seconds)
1. 0.15 to 5.95, NEW: One point six five percent, charged to Alaska buyers, is the twenty twenty seven observer fee.
2. 6.25 to 11.39, KEPT (cached): But the bill waits, with invoices going out by January fifteenth, twenty twenty eight.
3. 11.69 to 16.69, NEW: Still, that money is what pays for observers and electronic monitoring in partial coverage.
4. 16.99 to 21.49, NEW: Yet in the fee's federal notice, the only AI stands for the Aleutian Islands.
5. 21.79 to 27.74, KEPT (cached): So the artificial kind is a project in a different NMFS plan on AI tools for monitoring video.
6. 28.34 to 33.42, KEPT (cached), pause 0.6: But it's one of five projects NOAA intends to support, pending availability of staff resources.
Links: BUT, BUT (Still), BUT (Yet, the turn from electronic monitoring to the notice's only AI being a place), THEREFORE, BUT.
Three paid takes needed (lines 1, 3, 4). Gemini 11 of 18 used, 7 left, so 4 spare for retries.
hook_who "Alaska buyers", hook_stake "charged". Prices ($9.05, $2.33) are no longer spoken.

## Shots for the build (the plan must be rebuilt against the new voice; `build_plan2.py` holds the old shots)
- Carry over, re-timed: s1-a (frame 0, 1.65 PERCENT, value bar, sliver on "percent"); s1-b (dock, buyers), with the
  INVOICED card moved to "charged" and the 2027 STANDARD PRICES sheet dropped or turned into "OBSERVER FEE, 2027" on
  "twenty twenty seven". s3-a (year line, FEES DUE) and s3-b (catch the invoice) now sit under line 2, so they move
  from about 11.4 s to about 6.2 s. s4-a and s4-b (notice search, AI = ALEUTIAN ISLANDS on the chain) stay on line 4.
  s5-a, s5-b, s6-a and s6-b stay on lines 5 and 6 (cached takes, so the measured times in
  `film/film_measured_timing.json` for lines 5 and 6 hold, shifted by about minus 0.07 s, to be re-measured).
- Change: s2-a and s2-b (the halibut and sablefish prices on the scale) lose their words. Re-use the scale and dock
  for line 3: an observer at the scale on "observers" and an EM unit on "electronic monitoring" (EM is the plan's word
  for video, never "cameras" on screen, C69), with the invoice money visibly going to them on "pays". Never draw money
  or a line from the fee toward any AI element.
- The turn (links_but_therefore): on "Yet" the EM label lifts and the frame-0 search bar drops onto the fee notice
  page, so the AI search grows out of the monitoring the fee pays for. Line 4 no longer says "subarea"; the type-out
  may still read AI = ALEUTIAN ISLANDS SUBAREA (C72's verbatim).
- Prices may appear only as table rows on the notice page with their weight basis, never per pound and never spoken
  over.

## Picture fixes still owed (from score-plan-1 and panel2-fact-checker)
- T5: every label 48 px or more, key dates (JANUARY 15TH, 2028, FEBRUARY 15TH, 2028) 90 px or more, all inside the
  780 px safe width; shorten labels (ROUND WEIGHT, H&G WEIGHT, ALASKA-WIDE once).
- A9: music back-timed so the track's real last bar lands on the last frame, no fade (`fade_s` 0), `real_ending: true`.
  Covert Affair is already logged for this post: re-time with skip_s from the track's end, never re-run `video_kit.py music`.
- s5-a: the official is already in place (E1), holding the plan, and sets it down on "project".
- s5-b: the tilt peak moves off the highlight (finish by 25.6 or peak after 26.6 on the old times, 6 frames clear at least).
- s3-a: one motion at a time (the buyer's check on "bill", the band on "waits", 7 frames apart).
- s4-a: on "AI" only the footnote "AI" lights gold; the bar outline and result change earlier (on "only") or stay neutral.
- f6: "1 MATCH" becomes "1 MEANING" on every findbar (frame 0 and the loop frame too), s4-a reads "1 MEANING, IN
  FOOTNOTES", the s4-a verb is "jumps to the footnote", hook_question "What does "AI" stand for in the fee notice?". No
  hit count anywhere, and no "TABLE 1" unless the fact-checker signs it.
- f7: the gold AI ring is the fifth and last (rightmost) ring in s6-a and s6-b, landing on "five".
- Loop: a hard match cut from the payoff hold to frame 0, no dim and no crossfade.
- Every map label carries its gazetteer id (ALEUTIAN ISLANDS, C72) in `film/map_chain.json`; geo_check again.
- Housekeeping: write measured accent times into the plan (accent_word_s), and every beat including the last needs
  `link_to_next` in the plan schema (the scratch preflight refused an empty one on b6; beats.json has "" for b6, as the
  room accepted).

## Open notes
- Whisper risk: "fee's federal notice" and "charged" replace "fee notice" and "billed". Check the transcript at the voice.
- The music credit card from about 33.3 s sits over the payoff's last second; time it after the hold or off the clause.
- Gemini takes left: 7 for this post (49 for the run).

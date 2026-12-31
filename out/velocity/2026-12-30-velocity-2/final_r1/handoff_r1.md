# handoff: 2026-12-30-velocity-2, BUILD stage done, waiting for the judge (Snap teen safety settlement)

Worktree /home/user/velocity-worktree. Nothing committed, pushed or published. The script stage handoff that was here is
kept at out/velocity/2026-12-30-velocity-2/work/handoff_script_stage.md.

## Done and locked
- brief and beats submitted (fact-checker's signatures), voice locked from cached takes:
  29.91 s, 87 words, 175 wpm, voice sha 8d1a6e446d35c319d170a6bc82065743fed6d0568932f0445423505b7e8c44e8.
  Takes result out/velocity/2026-12-30-velocity-2/voice/result.json (.tmp/reel-voice/*.wav).
- Plan out/velocity/2026-12-30-velocity-2/scene_plan.json (sha256 014a45be...9238949), 10 shots, 31.5 s, built by
  work/make_plan.py, then `video_kit.py music --no-log` and work/frame_align.py. validate PASS (notes R1 x3, R7).
  Preflight with the animatic: 97, no hard fails. One lost item: one_fact_per_sentence, because signed line 5 has
  19 words (the gate allows 18). That is in the signed script; I did not change words.
- Component custom/V2Phone.tsx (one component draws every shot), kit.json (kit tag "", 48 px ILLUSTRATION drawn at
  x 130 to 530, y 250 to 316). Installed into the shared engine under flock.
- film.json word times re-timed to room/voice_timing.json (work/retime_film.py, drift up to 0.57 s fixed). The last word's
  end is set to 29.52 s so the last caption card clears at 29.73 s, before the drawn credit at 29.76 s.
- Room: `submit plan` accepted; animatic anim/animatic.mp4 (sha 88b31feb...) submitted ONCE and accepted, round
  `render`, `approved` exits 0, round_cap 2, revoices 0 of 2.

## Final files (same silent render as the animatic; reel.mp4 is byte-identical to it)
- out/velocity/2026-12-30-velocity-2/reel.mp4 sha256 88b31febe9505c694b50a4b3b089752acf41e7e07bfacedd1e80f56d04aeae7e
- out/velocity/2026-12-30-velocity-2/reel_square.mp4 sha256 585a3d42814b988bbd1be1871826865cf2987f067af2c3bb203fcbb80cd0c712 (window 168:1080)
- out/velocity/2026-12-30-velocity-2/reel_voiceonly.mp4 sha256 5227ddb8eb94684f6f2ee53e6acc833afd3b0eb47a54f5bc1864332067081892
- All three show sound_check pass and motion_check pass (film v3) in their .checks.json. 31.5 s, -16.0 LUFS, voice over music 22.3 dB.
- pin.jpg sha256 a0a9a18146cba56d00f46ad570a2c63564bab889b9b85cbb11362768f4866c2a (hero pin_art.png e27bc235... = frame 0
  with no words; title "Alaska's share of Snap's teen safety settlement", number $1,690,455.26, label "to Alaska's treasury over
  eight years", kicker "Snap settlement").
- Stills: stills/ (plan stills), anim/fr/ (animatic frames), sheets work/sheet2.jpg and work/sheet4.jpg.

## Next (what `status` prints): `cut`, run ONCE by the orchestrator with the judge's score
```
python3 scripts/director_room.py cut 2026-12-30-velocity-2 out/velocity/2026-12-30-velocity-2/reel.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-30-velocity-2/reel.mp4.voice.flac --voice-only out/velocity/2026-12-30-velocity-2/reel_voiceonly.mp4 --square out/velocity/2026-12-30-velocity-2/reel_square.mp4
```

## Track
"Stay With Me" by Rexlambo (rexlambo_stay_with_me), logged once by `video_kit.py music`. The final voice run printed music_log
"kept". The bed plays to the last frame because the track is too short for its real ending. The credit is drawn from 29.76 s.

## Narration as spoken
1. Alaska's treasury is due one point six nine million dollars from Snap, paid over eight years.
2. But there's a catch for teens, as a predicted age can beat the birth date they typed in.
3. But parents get a check too, as Snap's age prediction models test if they're eighteen or older.
4. Yet the deal says its new nudity check on teen phones may flag a lot by mistake.
5. But courts in each signing state must approve, and the start is set for February first, twenty twenty seven.

## Map
none: no map in this film. Alaska is named in the voice only.

## Picture (for the judge)
- s1-a: the teen's bedroom at midnight, the phone flashes on "treasury", ALASKA'S TREASURY GAINS / FROM SNAP'S SETTLEMENT on "due".
- s1-b: treasury ledger, $1,690,455.26 stamps on "million", eight lines ($208,622.25, then $211,690.43 x7) written in
  from "paid" to "eight", EIGHT YEARLY PAYMENTS on "years" (C03, C04, C05, C06).
- s2-a/b: teen leans in on "catch", AGE RULES WITHIN A YEAR (C09); her plain invented phone UI, the DECIDES chip moves from
  BIRTH DATE TYPED to PREDICTED AGE on "beat", ONLY WHEN THEY DIFFER (C10).
- s3-a/b: parent in the warm hall raises her phone on "check", PARENT OR GUARDIAN; the AGE PREDICTION MODEL needle settles in
  18 OR OLDER on "eighteen" (C11). No face scan is drawn.
- s4-a/b: SETTLEMENT AGREEMENT page, PRIVACY-SAFE, ON-DEVICE FEATURES highlighted, WITHIN 18 MONTHS (C14); photo tiles with a scan,
  the plain gray blurred tile flagged on "flag", fish and snowman flagged on "lot", SIGNIFICANT FALSE POSITIVE RATE (C15).
- s5-a/b: snowy courthouse door, empty approval box drawn on "approve", COURT APPROVAL STILL NEEDED (C18); back to frame 0's
  bedroom, calendar flips to FEB 1 on "February", plate FEBRUARY 1, 2027 (C08), payoff hold to the end, loops to frame 0 (phone glow).
- Effects (4): hit on "million", pop on "beat", beep on "flag", chime on "February".

## Open notes
- Kit sheet corrections: frame-align after the `music` snap (still true). A caption card holds about 0.2 s past its last
  word's `e` in film.json, so ending the last caption before the credit takes setting that word's end about 0.3 s before the
  voiced end.
- Frame 0's calendar shows DEC with a blank grid and the last frame shows FEB 1, so the loop differs only there.

## Caption writers must not claim
The $337M or $350M totals; what Alaska will spend the money on; that the agreement says "AI" or that AI checks ages; that Snap
will scan Alaskan teens' faces; any Angie Kemp quote; that a court has approved it (approval is still needed); a start date
other than February 1st, 2027.

## Gemini
5 paid takes spent for this post (13 of 18 left), 37 spent in the run (23 of 60 left). No re-voice used.

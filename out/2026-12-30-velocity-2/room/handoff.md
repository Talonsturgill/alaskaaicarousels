# handoff: 2026-12-30-velocity-2, FIX stage (round 2) done, waiting for the judge (Snap teen safety settlement)

Worktree /home/user/velocity-worktree. Nothing committed, pushed or published. The round 1 cut and its files are in
out/velocity/2026-12-30-velocity-2/final_r1/ (reel.mp4 88b31feb..., square 585a3d42..., voice-only 5227ddb8..., pin, handoff_r1.md).

## Done and locked
- Same beats resubmitted (work/beats_r2.json = room beats.json). Same signed narration relocked from cached takes: voice sha
  8d1a6e44...e8c44e8, 0 paid takes this round. Gemini: 5 spent for this post (13 of 18 left), 37 in the run (23 of 60 left).
- New plan out/velocity/2026-12-30-velocity-2/scene_plan.json sha256 28e4d59ee2748297f972ea07a3ec757af98586a4b916535f2f0fbb2369263266
  (work/make_plan.py, then `video_kit.py music --no-log`, then work/frame_align.py). validate PASS (notes R7 and R1 only), preflight 97
  with and without the animatic (its one lost item is one_fact_per_sentence in the signed line 5).
- Component custom/V2Phone.tsx rewritten (round 1 copy at work/V2Phone_r1.tsx). Installed into the shared engine under flock.
- Room: `submit plan` accepted, animatic anim2/animatic.mp4 (sha be2aaf59...) submitted ONCE and accepted, round `render`,
  `approved` exits 0. review_round 1, round_cap 2 (the next look is the last), revoices left 1 (status prints 1).

## Final files (reel.mp4 is the animatic's render, byte-identical)
- reel.mp4 sha256 be2aaf5920f1212425e76144fa506f67630609945d24006180e810abd354824f
- reel_square.mp4 sha256 24620d85c89c993d07d2fa478e3c9eae9c348faf453e1ff1e07c2015c6a8e4b5 (window 168:1080; sound and motion run again by
  hand because the voice run left an old checks.json beside it, both pass)
- reel_voiceonly.mp4 sha256 5ee7eff0f0c78c6dd9b776121902bb6154ac18f00f2e3d3ac13945c24485733a
- All three pass sound_check and motion_check (.checks.json). 31.5 s, -16.0 LUFS, voice over music 23.0 dB, 5 effects.
- pin.jpg b251226e82fb9399164d8db5acf04c6551907910b66d8614e30c72a23eb24658, hero pin_art.png a798c56e... (frame 0 with no words).
- Stills: stills2/ (plan stills), anim2/fr/ (animatic every 0.5 s), final_fr/ (cut frames), sheets work/a2sheet.jpg, work/final_a.jpg, work/final_b.jpg.

## Next (what `status` prints): `cut`, run ONCE by the orchestrator with the judge's score
```
python3 scripts/director_room.py cut 2026-12-30-velocity-2 out/velocity/2026-12-30-velocity-2/reel.mp4 --score <judge cut_score.json> --stem out/velocity/2026-12-30-velocity-2/reel.mp4.voice.flac --voice-only out/velocity/2026-12-30-velocity-2/reel_voiceonly.mp4 --square out/velocity/2026-12-30-velocity-2/reel_square.mp4
```

## Track
"Showdown" by Creo (creo_showdown), 73.2 bpm, real ending (real_ending true, fade 0.12 s); its end lands 0.3 s past the last
frame, the voice ends 29.82 s. Swapped through the log with `music_log.py replace --lane velocity --edition 2026-12-30-velocity-2
--track creo_showdown` (the first track after Stay With Me in the picker's own order that has a real ending at 31.5 s); the final
voice run printed music_log "kept". All 9 cuts are on beats (2.91, 7.01, 8.65, 11.93, 13.57, 17.67, 19.31, 23.41, 26.69), edits_on_downbeats true.

## How each judge item was fixed
- C2/D2/hook/nothing_off_hook/first_change: frame 0 is the treasury desk, with the SNAP SETTLEMENT slip carrying $1,690,455.26 already
  moving onto the STATE OF ALASKA TREASURY ledger and landing on "treasury". ALASKA'S TREASURY GAINS lands on "is" (1.72 s) and holds
  to the 2.91 s cut (it can be seen in the cut at 2.0 s). The teen is first seen on "teens" (camera reveal E2 from her phone, which
  takes an alert on "catch"). opening_first_second_motion 0.24 (it was 0.06).
- A9: real ending (above).
- T5: 18 OR OLDER is 96 px; the typed birth date label stays cream on #222C3E (it no longer fades), and an orange strike marks it.
  Every label is 48 px or more, and the key numbers $1,690,455.26 are 90 px.
- no_generic_people and polish: the teen and the parent are drawn again, solid with dark outlines and real faces (eyes, brows, nose,
  mouth). The parent has a dark bob with a gray streak, reading glasses and a red flannel shirt. No light layer is drawn over a body.
  EIGHT YEARLY PAYMENTS is now written into the ledger in red ink under a double rule, clear of the caption.
- FEBRUARY 1ST, 2027: on the plate, the plan label and the caption chunk.
- half_cuts_carry: slip amount to ledger total (cut in), page to lit phone in the same place, phone to phone (teen to parent, E2),
  courthouse snow and paper to treasury window and slip.
- loops_to_frame_0: the payoff now goes back to frame 0's desk (the slip at its start, the plate gone). Only the calendar differs,
  DEC at frame 0 and FEB 1 at the end.

## Open items (not fixable without new words; the brief kept the signed lines)
- links_but_therefore (l3 "But parents get a check too" reads as additive) and one_fact_per_sentence (l5 has 19 words and two facts)
  live in the signed script. One revoice is left, but the brief said the lines and the voice stay.
- room beats.json (resubmitted unchanged, as the brief asked) still has "FEBRUARY 1, 2027" in a beat summary. It is not reader-facing,
  and the room refuses a beats submit outside the beats round.
- Kit sheet corrections: (1) after `video_kit.py voice --square-out`, reel_square.mp4.checks.json can keep the previous square's sha
  and verdicts; run sound_check and motion_check on the new square. (2) `film_preflight.py` takes `--animatic`, not `--video`.

## Narration as spoken (unchanged)
1. Alaska's treasury is due one point six nine million dollars from Snap, paid over eight years.
2. But there's a catch for teens, as a predicted age can beat the birth date they typed in.
3. But parents get a check too, as Snap's age prediction models test if they're eighteen or older.
4. Yet the deal says its new nudity check on teen phones may flag a lot by mistake.
5. But courts in each signing state must approve, and the start is set for February first, twenty twenty seven.

## Map
none: no map in this film. Alaska is named in the voice and on the ledger only.

## Caption writers must not claim
The $337M or $350M totals; what Alaska will spend the money on; that the money arrives on February 1st (that is the agreement's
effective date); that the agreement says "AI" or that AI checks ages; that Snap will scan Alaskan teens' faces; any Angie Kemp quote;
that a court has approved it; a start date other than February 1st, 2027.

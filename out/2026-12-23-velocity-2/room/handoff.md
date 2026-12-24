# Handoff: 2026-12-23-velocity-2 (FIX round 2 done, cut 2 waiting for the video-judge)

## Done and locked
- Narration unchanged (signature d4b83324..., voice_sha 145cb9b9...). No paid take, no revoice used this round.
- Picture rebuilt: every shot is now a custom component, so all lettering is ours (52 px or more, inside x 120 to 900):
  - custom/V2Stack.tsx (s1a, s5b): a solid red 20 from frame 0, with "STATE OF ALASKA seeks lawyers to defend it in court"
    on screen from frame 0 (the hook's Alaskan stake, from V11). Right column PAGE CAP PER FIRM, EXCLUDING ATTACHMENTS.
    Payoff card JANUARY 12 2027, 2 P.M. AKST in full ink, highlighted on "two", inside x 900.
  - custom/V2Doc.tsx (s1c, s2b, s2c, s3b, s4b): the notice, the question, an insert where GENERATIVE AI lands, the client
    file with a clean PRIVILEGED stamp (block comes in and leaves from the right, never over the tag), the terms page with
    a clean NOT BINDING stamp and the V12 wording. The kit tag is off (`tag: ""`). Each component draws its own 52 px
    ILLUSTRATION tag at x 120 to 540, y 96 to 170, clear of all other text.
  - custom/V2Person.tsx (s1b, s2a, s3a, s4a, s5a): kit puppets rendered with a camera set in the component, and the prop
    each one acts on drawn in the same frame. The official presents the State's notice. The lawyer points at "Describe your
    use of technology", reaches and swings the client file shut, and walks to the reply desk. The official looks at the
    TERMS page and shakes his head on "not". Feet are on the floor or behind a desk, never on furniture. All emotions are neutral.
  - build/kit_gen2.py writes kit.json (invisible target chips at the props' world points). build/fix_r2.py patched the plan text.
- Plan: scene_plan.json. Validate passes (only the R7 note). film_preflight scores 100. Plan text is now neutral on gender, and
  all entrances are E3 with reasons that match.
- Music: aries_beats_chill_trap (logged, kept), skip_s 206.28, real_ending true. The outro decays under the payoff hold to the last frame.
  Mix: voice 23.0 dB over the music, sound pass, motion pass.
- Room: submit plan, then submit animatic build/animatic_r2b.mp4 (measured), then `approved` 0, then
  `cut ... --stem ... --square ...` without --score: cut_round 2, no hard fails, transcript 0.942, only JUDGE is left.
- Cut for the judge: out/velocity/2026-12-23-velocity-2/film_r2.mp4
  sha256 5ae89a6d3fa09afc1c8b580d49260a1ffa8a7f47d14c6777396045cad221fc4d. Square: film_r2_square.mp4 (sha 2b5f8f58...).
  Contact sheet: film_r2.mp4.sheet.jpg. Stills: judge_stills_r2/index.json (21 frames, 0 to 957).
  The round 1 cut film.mp4 is kept unchanged for the room's best-cut release.
- Pinterest: pin_art.png and pin-01.jpg from round 1 are unchanged (the judge called the pin clean).

## Next step (status prints)
"fix what the last cut's notes name, render again and run `cut` until it passes". The video-judge scores film_r2.mp4.

## Open notes
- Left as is, by the orchestrator's call: the b2 to b3 link ("Which means each firm is also asked...") is still AND THEN in
  substance. Changing it needs new words, a new signature and paid takes.
- A9 sound fix, for the sheet: at skip 207.06, the track's audible end on the last frame, the final mix fails sound_check
  ("the voice sits 16.7 dB over the music while it speaks, want 21 to 26"). The bed is at about -60 LUFS for the last second,
  and the stem-minus-mix reading then counts voice as music. Two beats earlier (206.28), the outro's own decay fills the hold
  (-15 down to -54 LUFS from 30.5 to 31.9 s) and the mix passes at 23.0 dB. deck_reel reports real_ending true. The beat grid
  is unchanged. Downbeats moved by two beats, so 2 of 11 cuts now sit on downbeats (9 of 11 on beats).
- The `--no-log` animatic mix still uses wontolla_laser_pointer, not the post's logged track.
- Gaps in the sheet: the Puppet props are not in it. World accepts any Cam, and `{cx, cy, zoom}` at z 1 maps world to screen as
  `540 + zoom*(x - cx)`. An actor's `y` is its feet: about 1500 on the office floor, and the puppet stands about 550 px tall.
- The run's paid-take count went from 37 to 42 during this round, from other editions. This post is still at 5.

## Caption writers must not claim
That the State will or won't hire firms that use AI, any new AI policy (the form is "Revised February 2024"), a contract award,
or anything beyond the questions asked. On-screen facts: Issued December 23rd (V02), 20 pages excluding attachments (V08),
outside counsel for tort and employment claims in court (V01, V11), e-discovery tools, matter management systems and generative AI (V03),
does not commit the department to award a contract (V12), Form rev. Feb 2024 (V17), January 12 2027 and 2 P.M. AKST (V05, V06).
"INFO ONLY" on the s4a page paraphrases V12 ("not a solicitation for a binding offer").

## Gemini takes left
Post: 5 of 18 spent (13 left). Run: 42 of 60. Revoices left: 1.

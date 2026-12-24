# Handoff: 2026-12-23-velocity-2 (FIX round 3 done; the room released film_r3.mp4 at the cap)

## Done and locked
- Narration unchanged, still signed. No paid take and no revoice (post 5 of 18, run 42 of 60, 1 revoice left).
- T4: every component draws the ILLUSTRATION tag at y 244 to 314 (x 120 to 540). All lettering now sits in y 240 to 1248:
  documents start at y 340 (push 1.03 about y 720), the stack heading is at baselines 386/460/530, the person notices start at
  y 350, and nothing is drawn under the captions (y 1130 to 1234). custom/V2Stack.tsx, V2Doc.tsx, V2Person.tsx.
- s3b: the stamp block is shorter and slides in and out level with the stamp line (blockY 0), so it never crosses the file text.
- s5b: the deadline card slides in from the right and no longer passes over "defend it in court".
- s5a: the reply desk is waist high (top y 1000, front panel to 1344); the easel is off that set (kit `easel_x` 2600, build/kit_gen3.py).
- Plan (build/fix_r3.py): person shots are E1 with matching reasons, framings name the real lens (medium wide or medium), and
  music.edits_on_downbeats is false with edits_note (9 of 11 cuts on beats, 2 on downbeats). Validate passes; preflight 97.
- Room: submit plan, then submit animatic build/animatic_r3.mp4, then approved 0. Final mix aries_beats_chill_trap, skip 206.28,
  real_ending true, voice 23.0 dB over music, sound and motion pass on both cuts.
- Cut: out/velocity/2026-12-23-velocity-2/film_r3.mp4 (sha 1e62cb16...), square film_r3_square.mp4 (sha 3eaf667c...).
  `cut` without --score: only the JUDGE item is open, and the room released film_r3 at the cap ("review reached ten percent of
  the run's spend"). Stills: stills_r3/, stills_r3b/.
- Pin: pin-01.jpg recomposed with no apostrophe: number label "pages, the reply cap for each firm".

## Next step (status prints)
passed (released at the cap). The judge has not scored film_r3.

## Open notes
- b2 to b3 ("Which means each firm is also asked...") is still AND THEN in substance. Fixing it needs new words.
- The `--no-log` animatic mix uses wontolla_laser_pointer, not the logged track.

## Caption writers must not claim
Same as round 2: that the State will or won't hire firms that use AI, any new AI policy, a contract award, or anything beyond
the questions asked.

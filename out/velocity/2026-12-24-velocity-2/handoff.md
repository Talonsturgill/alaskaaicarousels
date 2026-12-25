# handoff: 2026-12-24-velocity-2, BUILD stage done (velocity-producer), first cut waiting for the judge
(The script-stage handoff is kept as handoff_script_stage.md.)

## Done and locked (all paths under out/velocity/2026-12-24-velocity-2/ unless named)
- Fact check: narration.json signed by fact-checker, lines_sha256 91a78ab1...5f0f, open_flags empty.
- Voice: locked 07:35Z, voice_sha 6f76637e...64f1, 32.2 s spoken, 94 words (about 176 wpm). takes_result.json, measure.json. The room's voice_timing is at out/2026-12-24-velocity-2/room/voice_timing.json.
- Plan: scene_plan.json (plan_sha 5f8ac2cd...6316) and kit.json, built by build_plan.py (rerun it as `python3 build_plan.py scene_plan.json` to keep the snapped cuts and the music). 12 shots, 6 beats, length 33.6 s. That includes a 1.4 s tail after the last word, because deck_reel refused 32.2 s with "line 6 needs 5.0s, its scene gives 3.7s": it wants each line's seconds plus 0.3 s inside its scene and the film's last 1.0 s left free. The sheet does not say this.
- Custom shots: custom/V2Sync.tsx, V2Plant.tsx, V2Grid.tsx, V2Route.tsx and V2Utilidor.tsx (plus V2Common.ts), installed into out/velocity/engine/video-engine/src/kit/custom.
- validate PASS (1 note, R7). film_preflight 100 against a bar of 92, on the plan and on the animatic.
- Animatic: animatic.mp4 submitted. Sound and motion pass, and the room moved to render (velocity has no room look). `approved` exits 0.
- Final: reel.mp4 (sha 005d5b8e...02c2, 33.6 s), reel_square.mp4 (sha 5a6589c9...4a26), stem reel.mp4.voice.flac, contact sheet reel.mp4.sheet.jpg. Sound check pass (-15.9 LUFS, voice 22.4 dB over the music). Motion check pass (11 compositions, the largest holds 13 percent).
- `director_room.py cut` was run with --stem and --square and no score. No hard fails, transcript match 0.947. The only fix is JUDGE (unscored). review_round 1.
- Pinterest: pin_art.png (wordless, from the coal plant shot) and pin.jpg composed. Route: link https://alaskaaihq.com/, board null ("no page matches better"). Title "The Army Corps call to tie Eielson's planned reactor into its grid", number JAN 6, label "bids due, 2 PM Alaska time", kicker EIELSON AIR FORCE BASE. No music on the pin.

## For the judge
- Stills index: out/velocity/2026-12-24-velocity-2/stills/index.json. Frames 0, 42, 100, 235, 300, 350, 470, 545, 625, 680, 760, 870, 960 and 1007: every shot, plus the last frame for the loop.
- `status` next: "fix what the last cut's notes name, render again and run `cut` until it passes". The judge scores reel.mp4 first. A fix producer then works only from its failing items.

## Track
bff_hella, "Hella" by Broke For Free (Free Music Archive), CC BY 3.0. The bed plays to the last frame with no real ending. The credit is drawn from 32.05 s. `video_kit.py music` logged the track once and the final mix kept it.

## Narration as spoken
1. On December twenty third, the nuclear hookup for Eielson Air Force Base went out to bid.
2. But current controls must be modified to synchronize with the base's coal-fired heat and power plant.
3. So the Army Corps call adds battery storage and a microgrid run by SCADA controls.
4. That means reactor power and steam would run through a new utilidor and new lines.
5. Still, in a separate April offer, the Air Force named Eielson for commercial AI data centers.
6. Now bids for that hookup are due January sixth at two in the afternoon, Alaska time.
Whisper heard "Isles and" for Eielson in line 1 and "utility door" for utilidor in line 4, even though the narration.json pronunciations were sent. The judge's voice_natural check should listen to both.

## Map declaration (map.json in this folder, geo_check check OK)
Kit map prop, w 600: projection conicEqualArea, parallels [55, 65], rotate [154, 0], center [0, 50], scale K = 1048.19, translate [0.33899924254783337*K, 0.3729431338859395*K]. One label: Eielson Air Force Base, "EIELSON AFB", at local x 409.6, y 119.92 (the pin comes from the gazetteer).

## A caption writer must not claim
- That the reactor powers a data center, or any link between the April AI data center offer (C39, C40) and the reactor work. The film shows them in separate rooms on purpose.
- Oklo, megawatts, a vendor, Enhanced Use Lease, 12 parcels or "Alaska District". "Army Corps" is inferred from the usace.army.mil contacts (C31 soft).
- That the reactor exists or has been built. It is planned (C33, "SMR initiative"). Shot s4a's site plan is labelled ILLUSTRATIVE LAYOUT, not a survey, and the coal plant is an illustration.
- On-screen numbers: W911KB27RWP09, EIE490, 99702, POSTED DEC 23, DUE JAN 6, 2 PM AKST, 2027, AFCEC-26-R-0006 and APRIL 10. All come from C31, C32, C36, C39 and C40.

## Open notes
- The kit draws its ILLUSTRATION tag chip small (about 24 px), under the craft list's 48 px. The kit draws it, not the plan.
- The captions are the kit's narration captions, 2 to 4 words at a time. The labels carry the added facts.
- Gemini takes: reel_voice.spent = (7, 34), so 11 are left for this post and 26 for the run (worktree budget file; the run checkout has no out/paid/voice_budget.json). One take was lost to a paid-assets push race (exit 3, then retried). Re-voices used: 0 of 2.

## FIX round 2, Part A (velocity-producer, beats and an unsigned script; STOP for the fact-checker)
- Kept: narration_signed_v1.json (the signed cut-1 script) and beats_v1.json. New: beats.json (5 beats) and narration.json (5 lines, lint `reel_voice.py --lint narration.json --film` clean, 85 words). fact_check is {"by": "", "lines_sha256": "", "open_flags": ["re-sign after beats round"]}.
- `submit 2026-12-24-velocity-2 beats beats.json` accepted ("beats broken", 5). The room is now at round voice, panel [fact-checker]; `status` prints: "write narration.json ... for velocity the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) and the last line takes pause_before_s 0.6 to 0.8; voice it ONCE ... then `submit EDITION voice narration.json result.json`".
- Dropped the April data center offer (C39, C40): no true BUT or THEREFORE links it to the hookup without implying the reactor serves a data center.

### Beats and why each link is true
1. Fourteen days (December 23rd to January 6th) to bid on wiring Eielson's planned reactor into the base grid. BUT: a new source meets the one already running the grid.
2. The base's own coal plant, which makes its heat and power, would have to run in step (the stake: the coal plant's role and the base's heat and power). THEREFORE: running two sources in step is why the call adds storage and controls.
3. The call adds battery storage and a microgrid run by SCADA controls. BUT: controls move nothing, the power still has no path.
4. Reactor electricity and steam would still need a new utilidor and new lines. THEREFORE: all of that has to be built, so a builder has to bid.
5. Payoff: bids due January 6th at 2 in the afternoon, Alaska time (the next dated step; the payoff frame is the deadline at 90 px or more).

### New lines (pause_before_s [0, 0, 0, 0, 0.7]; hook_who Eielson, hook_stake reactor, both inside the first 9 words)
1. "Fourteen days to bid, a planned reactor at Eielson Air Force Base needs its grid hookup built." C31, C32, C33, C36
2. "But the base's own coal plant, which makes its heat and power, would have to run in step." C35
3. "So the Army Corps call adds battery storage and a microgrid run by SCADA controls." C31, C34 (unchanged from the signed v1 line 3)
4. "Yet reactor electricity and steam would still need a new utilidor and new power lines to move." C33, C38
5. "So builders who want that job must bid by January sixth at two in the afternoon, Alaska time." C32, C37
- For the fact-checker: "Fourteen days" is arithmetic from C31 (posted December 23rd) and C32 (due January 6th). "makes its heat and power" restates C35's "combined heat and power plant"; "run in step" restates "synchronize". "Army Corps" stays inferred (C31 soft). Pronunciations kept: Eielson EYE-ul-son, utilidor YOO-tih-lih-door, SCADA SKAY-dah.

### Next (Part B, after the signature)
Voice once (`deck_reel.py --film ... --measure`), `submit voice`, then the new plan per the fix list. Gemini: spent (7, 34), 11 left for this post, 26 for the run. Re-voices used 1 of 2.

## Fact-check signature (rebroken script)
- Verdict SIGNED: fact_check {"by": "fact-checker", "lines_sha256": "RECOMPUTE", "open_flags": []}, 87 words. Lines 1, 3, 4 and 5 pass as written against C31 to C38 (December 23rd to January 6th is 14 days; "planned reactor" rests on C33 "SMR initiative"; "Army Corps" only, per C31).
- Line 2 changed to "But it would have to run in step with the base's own coal plant, which makes its heat and power." C35 says current controls are modified "to synchronize with the existing coal-fired steam-driven CHPP" and C31's title is "Microreactor Synchronization", so the reactor side syncs to the coal plant; the old line made the coal plant the party that has to change.
- Caption writer must not claim the coal plant itself is being modified or retired, that storage was added because of the sync (the "So" in line 3 is narrative), or any reactor link to the April data center offer; a later runner lints with --film and writes the real sha.

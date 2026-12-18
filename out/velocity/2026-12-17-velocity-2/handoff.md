# handoff: 2026-12-17-velocity-2 (AG review of AIDEA's data center subsidiary)

Stage: BUILD, stopped at step 3 (voice). BLOCKED on the signed line 1: the voice gate cannot pass it.
Needs a fact-checker re-sign of a reworded script (proposal ready below) before any build can continue.

## What happened
- `python3 scripts/deck_reel.py --film x --measure --copy out/velocity/2026-12-17-velocity-2/copy.json --out x`
  exited 3: `deck_reel: NO VOICE (Gemini TTS failed after 3 paid tries (gemini-2.5-pro-preview-tts take heard as 67% of the words)). No film was made; every video has the voice.`
- All three paid takes were of line 1 (cache digest c112a0bd24b5da7a41cb, kept on paid-assets under
  carousels-2026-12-18T065612Z/.tmp/reel-voice/c112a0bd24b5da7a41cb-try{1,2,3}.wav). I pulled them back and
  ran the gate's own whisper on them. The narrator read the line correctly every time; the ASR spelling fails it:
  - try1 6.52s: "$200 million of Alaska State money, committed by ideas board since October, Governor Christomkin says." match 0.67
  - try2 6.77s: "... Governor Chris Tompkins says." 0.67
  - try3 7.81s: "... Governor Christ Tompkins says." 0.67
- Cause (for the kit sheet / gate owner): `reel_voice.match` does not normalise spelled numbers, so
  "Two hundred million dollars" heard as "$200 million" always loses three tokens (two, hundred, dollars);
  AIDEA is always heard as "ideas"; Kreiss-Tomkins is never spelled right. 12 of 18 = 0.67 < ASR_MIN 0.7.
  Retrying the same words would fail the same way, so I spent nothing more.
- The cut gate has the same problem: with five "AIDEA"s, "thirty" (heard 30) and the governor's name, the
  whole-script transcript match estimates 0.875, under the cut's 0.9.
- I did NOT run `velocity.py ladder --event voice_failed` (that makes a photo post; the voice is not dead, a
  gate refused the wording, and a gate refusal never becomes a still).

## Proposed script for the fact-checker (lint `--film` clean, 93 words): `narration_proposed.json`
1. Two hundred million dollars of Alaska state money, committed by AIDEA's board since October, the governor says. (C12, C11; name dropped, "the governor" keeps attribution)
2. But four days in, KTUU reports, AIDEA's Becky Windt Pearson is looking at how decisions were made. (unchanged)
3. So she told the station the agency is working with the Attorney General's Office on that review. ("AIDEA" to "the agency", still the agency per f2)
4. Which means the data center investments of AIDEA's Alaska Data Corporation subsidiary are under review. (unchanged)
5. Yet the review also takes in thirty square miles of state land in Houston. ("the city of" cut for word count)
6. So while it reviews, the agency has pledged to pause all discretionary action. ("AIDEA" to "the agency", "agency action" to "action")
Estimated match with the same whisper behaviour: lines 0.76 / 0.88 / 1.0 / 0.93 / 0.93 / 1.0, whole 0.914.
hook_options[0] is set to the new line 1; hook_who "Alaska" and hook_stake "state money" are unchanged and
inside the first nine words; pause_before_s unchanged (0.7 on line 6). `fact_check` is removed: it needs signing.

## Next step
1. Orchestrator: fact-checker signs `narration_proposed.json` (or its own edit of it), copied over narration.json with
   `fact_check {by, lines_sha256, open_flags: []}`.
2. A build producer re-runs the measure (6 new takes), `submit 2026-12-17-velocity-2 voice ...`, then steps 3 to 7.
`director_room.py status 2026-12-17-velocity-2` still prints round `voice` (write narration.json ... voice it ONCE ... then `submit EDITION voice narration.json result.json`).

## Done and locked (unchanged from the script stage)
- Room initialised, brief (9 claims) and beats (6) accepted; round `voice`.
- narration.json (signed sha f1aa0a1b...1994), copy.json (title per f5), sign.json, claims.json.
- Nothing built: no voice_timing, scene_plan, stills, animatic, render, cut or pin.

## Open notes for the build
- Picture (pick.md): the subsidiary as a folder on a review table, items pulled out one by one; a 14-day calendar.
- Houston only as state land under review (thirty square miles), never tied to data centers. Never "AI data centers".
- Never show $200 million as the amount under review (f5). KTUU's "four days in" is attributed on screen too.
- Check Windt Pearson in `heard` at measure. AIDEA is in the house table (eye-DEE-uh).

## Caption writers must not claim
The $200 million is under review; the Houston parcel is (or is not) a data center site; AI compute; any Department of Law release; a completed pause (it is pledged).

## Gemini takes
Spent 3 for this post (line 1, three tries), run 7 at stop. Left: 15 for this post.

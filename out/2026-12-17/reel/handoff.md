# Handoff, deck Reel 2026-12-17 (No.140, ciplink-unfunded-share), BUILD stage STOPPED at the voice gate

## What happened
- Voiced the signed lines once: `python3 scripts/deck_reel.py --film x --measure --copy out/2026-12-17/reel/copy.json --out x`.
- Exit 3, refusal text verbatim: `deck_reel: NO VOICE (Gemini TTS failed after 3 paid tries (gemini-2.5-pro-preview-tts take heard as 61% of the words)). No film was made; every video has the voice.`
- Cause (line 1, the first line voiced): whisper writes the spoken number as digits, "$142.3 million", so `reel_voice.match` misses "one hundred forty two point three" and "dollars". `match(old line 1, "Alaska's Energy Authority needs $142.3 million for the Cook Inlet Power Link.")` = 0.611, exactly the 61% printed, so the read itself was almost certainly clean. ASR_MIN is 0.7.
- Per the brief, the same words were not retried. Only line 1 was reworded, and the build STOPPED.

## Needs a fresh sign (fact-checker), then the build restarts at brief step 1
out/2026-12-17/reel/narration.json now carries:
- line 1 (and hook_options[0]): "Alaska's energy authority needs $142.3 million for the Cook Inlet power link." (C49, same fact, same attribution, the number in digits so the transcript matches; Gemini still says "one hundred forty two point three million dollars")
- hook_stake: "needs $142.3 million" (hook_who unchanged, "Alaska's energy authority")
- lines 2 to 5 unchanged, word for word, as signed.
- The old signature is moved to `fact_check_superseded` (sha 7830021f..., now stale). A new `fact_check {by, lines_sha256, open_flags}` is needed before any take.
- `reel_voice.py --lint ... --film`: clean, 82 words. The new line 1 matches the whisper form at 1.0. The other lines are predicted at 1.0, 0.83 (2027), 0.83 (December 22nd, pre-qualification) and 1.0, all above 0.7.

## Open notes
- PACE RISK (A11, 160 to 185 wpm, counted on the line's written words): "$142.3" counts as 1 word but is spoken as 7, so the counted total drops from 88 to 82 for the same audio. At about 159 spoken wpm (the craft file's Sulafat figure) the original script was already near or under 160, and this one is lower. If the signer can, trim spoken length (for example a shorter line 2 or 3) rather than add digit forms. A11 refusal sends it to a re-voice (2 left, costs takes).
- BUDGET KEY: the voice budget is keyed by the narration folder name, so this Reel spends under tag `reel`, not `2026-12-17`: `reel_voice.spent('reel')` = (3, 3), `spent('2026-12-17')` = (0, 3). Takes left: 15 this post, 57 this run. The 3 failed takes were not cached (.tmp/reel-voice is empty).
- Nothing built: no takes result, no submit voice, no scene_plan, no stills, no render. The room is still at round `voice`, attempt 1.

## Next step (director_room.py status 2026-12-17)
"... for velocity the fact-checker signs the exact lines first (narration.json fact_check {by, lines_sha256}) ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`". So the fact-checker re-signs line 1, then a build producer runs the brief from step 1.

## Caption writer must not claim
Unchanged from the brief: no CIPLink link to data centers or AI, no "pair" of cables, no landfall town, no conference time, no derived percent, never "out to bid", "cable makers" or "call for qualifications", the options list stays open ("include", never "must"), C51 stays an intention, C61 only as the December 15th list's content.

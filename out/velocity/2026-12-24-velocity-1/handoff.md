# handoff: 2026-12-24-velocity-1, SCRIPT stage done (velocity-producer)

## Done and locked
- Room: out/2026-12-24-velocity-1/room/ (init 2026-12-25T07:17Z, lane velocity, deadline 3 h from init).
- brief.json (out/velocity/2026-12-24-velocity-1/brief.json): submitted and signed, claims C15 C16 C17 C19 C20 C23, fact_check.by "fact-checker".
- beats.json: six beats, links BUT, THEREFORE, BUT, BUT, BUT; submitted, room now at round `voice`.
- narration.json: six lines, 89 words, lint `--film` clean, opener_problems clean, H3 clean (hook_who "Alaska riders", hook_stake "seventy million acres", both inside the first 6 words). pause_before_s 0.7 on the last line. `line_claims` maps each line to its claim ids.
- copy.json: document_title, deck_summary_line.

## Lines as written (unsigned)
1. Alaska riders on seventy million acres of BLM land face a new proposed federal vehicle rule. (C23)
2. But the definition BLM filed December twenty third covers any manned and unmanned motorized vehicle. (C15, C16)
3. That means unmanned and self-driving vehicles are among the machines the proposal addresses. (C17, softened as instructed)
4. Yet the definition lists seven exclusions, from emergency vehicles in use to powered wheelchairs. (C18)
5. Now BLM says it will email about two hundred Alaska Native Corporations to offer consultation. (C19)
6. Still, any Alaskan who rides, flies or works this land can comment until February twenty sixth. (C20)

lines_sha256 of these lines: 1f2ff6030cac18d41398735f42553aad79a863ed791c4f2a58a32ec41d0e02e8

## Next
- Fact-checker signs narration.json: set `fact_check.by` (not empty, not director/producer) and `fact_check.lines_sha256` to the sha above, `open_flags` empty. A changed line needs a new sha.
- Then build producer: `deck_reel.py --film x --measure --copy out/velocity/2026-12-24-velocity-1/copy.json --out x`, then `submit 2026-12-24-velocity-1 voice ...`.
- `director_room.py status 2026-12-24-velocity-1` next text: write narration.json ... fact-checker signs the exact lines first ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`.

## Open notes for the fact-checker and caption writer
- Line 1 pairs "Alaska riders" with C23 (BLM's own count of what it manages); it doesn't say the rule gives the acreage or reaches more of Alaska than any state.
- C18 is not in brief.json's signed claim list (claims.json has it, claims_check PASS); line 4 uses it. If the room wants it in the brief, it can't be added now without a new brief; the fact-checker signs line 4 against claims.json C18.
- Line 4 "emergency vehicles in use" condenses C18's "in emergency use"; the checker may prefer "in emergency use" (15 words, still in range).
- Line 6 "any Alaskan ... can comment" rests on C20 (a public comment period); no claim that BLM must change the rule.
- Never claim the rule changes ANILCA access. Federal Register publication date is December 28th; the filing is December 23rd.
- Pace target 160 to 185 wpm; 89 words should measure about 30 to 33 s.

## Gemini takes left
reel_voice.spent('2026-12-24-velocity-1') = (0, 0): 18 for this post (run total read 0 in the worktree; check the run's out/paid/RUN_ID). No take spent.

## Fact-check signature
- Signed on content, hash pending: every number, name and date in all six lines matches C15 to C20 and C23 verbatim (filed 12-23, comments by February 26th, about 200 ANCs, 70 million acres as BLM's own count, C17 framed as what the proposal addresses, no ANILCA claim); `fact_check.by` is "fact-checker" but `lines_sha256` is empty and one open flag stands.
- Line 4 changed (C18 overstated): now "Yet the definition lists seven exclusions, including emergency vehicles in emergency use and powered wheelchairs." (15 words, C18's own wording; "from ... to" also implied emergency vehicles were the first exclusion, they are item 2 of 7). Lines 1, 2, 3, 5, 6 unchanged.
- sha: the old 1f2ff603... no longer applies; the new lines_sha256 was not computed and `reel_voice.py --lint --film` was not re-run because this session had no shell. Next step: recompute the sha with the room helper, run the lint, write the sha and clear `open_flags`. No Gemini take spent.
- Hash written (phase runner, 07:3x UTC Dec 25): lines_sha256 374c69595816fe392c1b201ee088cb09a53d5bd649419a0016da07a86a283527 (scene_plan.sha_of of the six lines with the fact-checker's line 4), open_flags cleared, `reel_voice.py --lint --film` clean, 90 words. Line 4 checked against C18's claim text (seven exclusions incl. emergency vehicles in emergency use, powered wheelchairs). SIGNED. Build stage may start (steps 3 to 7).

# handoff: BUILD stage done (velocity-producer, build), 2026-12-25 07:55Z. STOP for the video-judge.

## Done and locked
- Voice locked (room round voice -> plan): voice_sha af0f64d6..., voice_timing out/2026-12-24-velocity-1/room/voice_timing.json, 37.28 s of voice, takes_result.json.
  LOCKED OVER BUDGET: the six signed lines read at 145 wpm / 37.28 s (A11 and L3 refusals: "A11: the takes read at 145 words a minute; the voice locks only at 160 to 185 ..." and "L3: the voice runs 37.5s; a velocity film is 35s at most"). Sulafat's speech-only rate on this script is about 152 wpm, so no word cut can reach 160 with the gaps; I re-took the slowest lines (2, 4, 6, then 1, 3) through new pronunciation hints, kept the fastest take per line (only line 4's "exclusions" take is new, so narration.json pronunciations = {"exclusions": "ex-KLOO-zhunz"}; keep it so re-mixes stay cached), and the room locked over budget once a full voicing could no longer be paid. pace_pause and length_l3 (5 points) are lost upstream; no re-voice is possible (budget).
- scene_plan.json (12 shots, 6 beats, plan_sha 95d45de2...), kit.json, custom/V1Ohv.tsx (installed in out/velocity/engine/video-engine/src/kit/custom), gen_plan.py (first draft only; the plan was then snapped by `video_kit.py music` and patched, do not re-run it over the plan). validate clean, film_preflight 95 (pass, fixes only pace_pause and length_l3), plan length_s 38.7 (deck_reel needs last line + 1.3 s; last shot ends 1.42 s after the last word).
- Animatic animatic.mp4 measured (sound, motion, preflight pass), room moved to render, `approved` exit 0.
- Final: film.json, silent.mp4, reel.mp4 (38.7 s, sha 469ed3a5...), reel.mp4.voice.flac (stem), reel_square.mp4 (sha 7aa3e307...), reel.mp4.sheet.jpg, sound and motion pass on both, voice over music 23.0 dB, 6 effects.
- `director_room.py cut 2026-12-24-velocity-1 out/velocity/2026-12-24-velocity-1/reel.mp4 --stem out/velocity/2026-12-24-velocity-1/reel.mp4.voice.flac --square out/velocity/2026-12-24-velocity-1/reel_square.mp4`: checks pass, transcript match 0.978, only fix JUDGE (review_round 1).
- Pin: pin_art.png (wordless, rider, ground robot and drone on the tundra line), pin.jpg (title "Alaska BLM rule would count unmanned vehicles as off highway", number "Feb 26", label "comments close on the BLM vehicle rule"). pinterest_route: link https://alaskaaihq.com/, board null ("no page matches better").

## Next (status prints)
"fix what the last cut's notes name, render again and run `cut` until it passes": the video-judge scores reel.mp4 (sha above) and reviews THE AI TELLS in one look.
Stills index for the judge: /home/user/velocity-worktree/out/velocity/2026-12-24-velocity-1/stills/index.json (19 frames of the final film). Contact sheet: reel.mp4.sheet.jpg.

## Track
punch_deck_walking_in, "Walking In Like You Own The Place" by Punch Deck, CC BY 4.0 (logged, real ending on the last frame). Credit drawn from 37.1 s.

## Narration as spoken (heard)
1. Alaska riders on seventy million acres of BLM land face a new proposed federal vehicle rule.
2. But the definition BLM filed December twenty third covers any manned and unmanned motorized vehicle.
3. That means unmanned and self-driving vehicles are among the machines the proposal addresses.
4. Yet the definition lists seven exclusions, including emergency vehicles in emergency use and powered wheelchairs.
5. Now BLM says it will email about two hundred Alaska Native Corporations to offer consultation.
6. Still, any Alaskan who rides, flies or works this land can comment until February twenty sixth.

## Map declaration
The film draws the Alaska outline (AlaskaOutline from akgeo, x 160, y 290, w 760 in s1a and s6b) with NO labeled places and no BLM boundaries: {"projection": akProject conicEqualArea per PRODUCER_KIT section 6 with K = 1746.98335172788 * 760 / 1000 = 1327.707, "labels": []}. The 70 acreage squares and the 200 dots are illustrative units, not locations ("DOTS ARE ILLUSTRATIVE" on screen).

## A caption writer must not claim
- 70 million acres is BLM's own count of what it manages in Alaska, never the rule's number or "more than any state".
- C17: the proposal cites unmanned and self-driving vehicles among what it addresses; never that they are its reason.
- No ANILCA claim. Filed December 23rd; Federal Register publication December 28th. Comments due February 26th, 2027.
- The exclusions panel names four of the seven (emergency use, official use, qualifying e-bikes, powered wheelchairs); their order is not claimed.

## Gemini takes left
Post: 13 spent, 5 left (no re-voice possible). Run: worktree run carousels-2026-12-25T070606Z reads 34; run checkout carousels-2026-12-25T060517Z reads 14; together 48 of 60.

## Open notes
- Kit sheet: shot `sound` is a LIST of sound entries (the sheet's schema reads as one object); a last beat's `link_to_next` must be "END" (null fails SCHEMA); deck_reel `--film` requires the video to run 1.0 s + 0.3 s past the last line's take, so plan length_s must exceed the voice length (sheet does not say).

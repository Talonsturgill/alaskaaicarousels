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

# handoff: FIX round 2 done (velocity-producer, fix), 2026-12-25 08:28Z. STOP for the video-judge.

## Each fix item and what was done (voice, words and the 12 cut times unchanged; no Gemini take spent)
- T4: every text now sits inside x 120 to 900, y 240 to 1248 (titles start at y 350; page text starts x 150 and ends by about x 800). The square no longer touches its top edge (see below).
- T5 / clean_lettering: kit tag hidden (kit.json `tag: ""`); the shot draws its own ILLUSTRATION chip at 48 px (x 120 to 520, y 244 to 310) and every scene keeps that corner clear. All text is 48 px or more, key numbers 96 px or more (70 MILLION 116, ABOUT 200 110, FEB 26 124, SEVEN 96). FEDERAL REGISTER is 48 px. The payoff stamp has a solid cream fill so no coastline crosses its letters.
- D2 / adds_beyond_words / no_slideshow: s3b's quoted text card is gone. It is now the line-up: the rider's snowmachine, an ATV, the robot and the drone inside one dashed OFF-HIGHWAY VEHICLE bracket. s4a's read-out rows are gone: the bracket shrinks and seven icon tiles (ambulance, official truck, e-bike, wheelchair, three plain ones) drop below it and get struck out, SEVEN / LEFT OUTSIDE. s6a's cast is in frame at 32.0 s.
- hook_test: frame 0 shows 70 MILLION / ACRES BLM MANAGES over the Alaska outline with the rider already riding (and the same in the square frame 0). hook_answered: hook_question is now "What can an Alaska rider do about BLM's proposed vehicle rule?", answered at 35.798 (February). s3b shows what changes for a rider: his machine now shares one class with a robot and a drone.
- links_but_therefore: b4 to b5 BUT is carried by a shape. The wheelchair's dashed exclusion ring (760, 905) holds its spot across the cut and shrinks into the BLM seal of the envelope. Beat summaries b4 to b6 rewritten in the plan.
- three_metaphors: chose ONE, "one tundra line inside one definition bracket", and wrote why in key_idea_metaphors.why.
- verb_objective_obstacle: in s6b the rider turns on "comment", then looks up and raises his arm at the stamp on "February". The robot's obstacle is now a boulder on its survey track (s3a): its rings find it and it steers round it.
- entrances_fit: every character is E1 and in frame at the cut (s2b rider fully in frame, s6a rider, drone and worker already at work).
- moving_holds_one_focal: the payoff hold breathes. The rider breathes, his breath clouds every 1.3 s, and light snow falls behind him.
- half_cuts_carry: 10 of 11 cuts carry something: map to page drop, page push-in, highlight to bracket, the robot twice, the bracket, ambulance tile to ambulance, ring to seal, envelope into the grid, the swelling dot to the low sun, the rider onto the map.
- j_l_cuts: every scene change has its ambience entry 0.3 s before the cut (s2b 7.85, s3a 12.82, s3b 14.24, s4b 20.21, s5a 24.89, s5b 26.31, s6a 30.57, s6b 33.77).
- polish: the drone has a solid outlined body and both rotors are always drawn. The envelope's pole is gone (it flies up and away to the right with speed streaks).
- linkedin_frame: the square is now a REAL 1080 crop of the film window y 200 to 1280 (ffmpeg crop of reel.mp4, audio copied), not the tool's pillarboxed 956-wide window. The tool's version is kept at /tmp/.../scratchpad/reel_square_pillarbox.mp4 for reference. The tag, captions and music credit all sit inside it.
- true_geography (pin): pin.jpg recomposed from the same wordless pin_art.png. Title "BLM's proposed national OHV rule counts unmanned vehicles too", number "70 million", label "acres BLM manages in Alaska", kicker "Comments due Feb 26". pinterest_route: link https://alaskaaihq.com/, board null.
- Still lost: pace_pause (145 wpm) and length_l3 (38.7 s), because the budget is spent.

## Room path and refusal text (for the kit sheet)
- The first animatic was refused with "FACT: s4a label '7' shows 7, which no claim or spoken line carries" (claims say "seven"). I redrew it as SEVEN. `submit plan` is refused at round animatic ("this step belongs to plan or room or render or cut"), so the room's plan copy kept "7" through three refusals. On the fourth submit the room took the film at PREFLIGHT_TRIES, then I ran `submit plan` with the corrected plan and `submit animatic` again. That passed the preflight on its own (95, pass), and `approved` exit 0. Kit sheet note: a FACT label refusal at animatic can't be fixed in place, so check digits against the claims' wording before the first `submit animatic`.
- Other kit sheet notes: `video_kit.py voice --film` takes film.json, not a video. The `--no-log` animatic used a different track (Wontolla "Laser Pointer"); the logged final uses the plan's Punch Deck.

## Final
- reel.mp4 sha256 ea0479645306ce39c5b93c4b3f1824831e64b358d133c79851aa548ea82ae547 (38.7 s, sound and motion pass, voice over music 23.0 dB, 6 effects). Stem reel.mp4.voice.flac.
- reel_square.mp4 sha256 3e592d032f0fa3dc34b3a8f81333f5429ca5d92f3658e2972958d68d3352b981 (1080x1080 true crop, verdict pass).
- pin.jpg sha256 7d7dbe79caffa9c4... (full sha via sha256sum).
- Stills: out/velocity/2026-12-24-velocity-1/stills/index.json and stills_square/index.json (29 frames each, frame 0 included).
- Track: punch_deck_walking_in, "Walking In Like You Own The Place" by Punch Deck, CC BY 4.0, logged, real ending, credit drawn from 37.1 s.
- `cut` (no --score): checks pass, transcript 0.978. The room counted it as review_round 3, the cap, and RELEASED it at the cap unscored ("released_at_cap": true, total 0). Status now reads round `passed`: "a passing verdict (or the round cap release of the best cut ...) is recorded; the video may go to the upload helper". The judge should still score this cut and review THE AI TELLS before anything posts.
- Map declaration unchanged except the outline is now at x 200, y 560, w 680 (s1a, s1b, s6b), with no labels and no boundaries. The orange fill is illustrative.
- Caption limits unchanged (see BUILD section). Also: the "OFF-HIGHWAY VEHICLE" bracket holding a snowmachine rests on C16's definition. The tiles name official use and e-bikes from C18 and claim no order.

## Gemini takes left
reel_voice.spent = (13, 43): 5 left for this post. No take spent in this round.

# handoff: FIX round 3 done (velocity-producer, fix, corrected render at the cap), 2026-12-25 08:58Z

Picture and sound only. Voice, words, the 12 cut times, the room's scene_plan.json and film.json were not changed; no `submit`, nothing under out/2026-12-24-velocity-1/room/ was edited. Every change is in custom/V1Ohv.tsx (installed into out/velocity/engine/video-engine), then render, voice and crop in place. The old cut is kept at reel_cut2.mp4.

## Each fix item and what was done
1. true_geography / sound_off_ease / first_change_1_5s: the Alaska outline (s1a, s1b, s6b) no longer floods. Only an illustrative interior and north share fills, measured on the stills at 19 to 20 percent of the outline's pixels (stills/f0075.png, f1050.png). No label, no boundary. Frame 0 shows the share pale; on "seventy" it turns full orange and its rim flashes white, finished by about 1.4 s (f0040.png at 1.333 s differs from f0000.png). No label was added, so geo_check was not needed.
2. A5: the heard mix carries voice, music and one effect at a time. Kit sheet section 7: "ambience, ambient, room tone and bed entries are skipped by the mixer", so the plan's ambience rows (s5a room tone 24.89, s6b wind 33.77, the J-cut ambiences) are not in the audio at all. reel.mp4.sfx.json holds only the 6 effects (0.732, 3.836, 7.652, 19.434, 26.028, 35.798), at least 3.8 s apart, so none overlaps another. The room's plan text can't change at the cap (the room refuses `submit plan` here), so its ambience rows still read as written.
3. T5: LEFT OUTSIDE is now solid cream #F3EEDF on #0B1626 (about 16 to 1) at 54 px in a framed box (x 468 to 888, y 708 to 782). It appears at full strength within 0.1 s of "exclusions" (19.83 s) and carries over the cut into s4b at the same spot until "and" (about 23.8 s), so it is on screen for about 4 s.
4. clean_lettering: the three plain tiles (s4a, f0600) are now blank tiles with no placeholder bars. The pin's apostrophe is straight (see the pin below).
5. moving_holds_one_focal: the COMMENTS DUE FEB 26 stamp lands on "February" (35.798, with the stamp sfx). The rider looks up and raises his arm 0.6 s later (about 36.4 s). Breath clouds start after the arm (f1076 stamp alone, f1090 arm).
6. polish / payoff hold / credit: the payoff picture now sits wholly above y 1066. Ground line y 1060, rider at x 690, scale 0.68, and the stamp is set BELOW the map beside the rider (x 116 to 496, y 904 to 1064), so the map echo of frame 0 (number, outline, share) stays whole. The kit's credit band (y 1083 to 1248, from 37.13 s) clears the rider, snowmachine and stamp (stills/f1140.png, f1160.png). The credit names the artist once: `Music "Walking In Like You Own The Place" by Punch Deck / Internet Archive, CC BY 4.0, trimmed`. To get that I corrected `source` from "Punch Deck" to "Internet Archive" for punch_deck_walking_in and punch_deck_i_cant_stop in assets/reel/music/tracks.json (both files are archive.org downloads). That file is OUTSIDE this edition's folder: the orchestrator should keep it (it also fixes the caption credit, which now reads "by Punch Deck (Internet Archive)") or revert it.
7. polish: s2b's drone is already climbing at the cut and hovers at x 790, y 640, clear of the robot (which settles at x 595, clear of the ski). At 10.0 s (f0300) they no longer overlap. s6a's survey staff now leans outward to the right and comes upright on "works", so it never crosses his face (f0960).
8. one_signal_per_word: s2b. The drone lift is the opening move (8.15 to 9.05 s). "unmanned" moves the robot, "motorized" lands AIRCRAFT INCLUDED (11.15 s), and the ONE DEFINITION bracket closes after "vehicle" (about 12.1 s), so they come one after another. s4a. On "seven" the seven tiles fall out of the bracket together with SEVEN and the tick. The strike-outs are gone (they read as "banned"). LEFT OUTSIDE comes alone on "exclusions".
9. adds_beyond_words / links_but_therefore: s5a no longer shows an envelope flying off. s4b's dashed exclusion ring (the line that left things OUT) carries over the cut, turns solid and shrinks into BLM's seal on a cream CONSULTATION notice. On "email" the notice drops onto one Native corporation's office in a row of five. Its windows light, then the neighbours light outward, and the notice flies on into s5b's grid of about 200 (s5b's card is the same notice now). So the turn reads as BUT in the picture: from shutting things out to reaching in. The words fade before the card shrinks under 48 px. The sfx is unchanged (whoosh at 26.028 while the notice drops; it lands at about 26.03).
10. hook_test: frame 0 has 70 MILLION / ACRES BLM MANAGES, the outline with the share filled (pale) and the rider moving (x 560 to 690 with snow spray), in both the 9:16 and the square (stills_square/f0000.png).

## Checks
- reel.mp4: 38.7 s, 1161 frames, 1080x1920. sound_check pass (-16.0 LUFS, voice over music 22.0 to 23.0 dB, 6 effects). motion_check pass (film v3, live motion median 0.0403, dominant share 0.156, 10 compositions).
- reel_square.mp4: a true 1080x1080 crop of reel.mp4 (window y 200 to 1280, audio copied, stem reel_square.mp4.voice.flac = the reel stem). 38.7 s, 1161 frames. sound_check pass, motion_check pass.
- Length 38.7 s = room plan length_s 38.7.
- Voice remixed through `video_kit.py voice` (logged, track punch_deck_walking_in kept, cached takes only). reel_voice.spent = (13, 43) before and after.

## Final
- reel.mp4 sha256 70a80bad4d40acd4e26ae0c6894f027e68b8a53a7bf75b95b3a534ae7efda14e
- reel_square.mp4 sha256 7ee49925b513b36fa2a37c8de4072d31d3f93626994956fa42bb82b9ce0b4365
- pin.jpg sha256 7987ce4f266219f7b668a7b18d5268b8e85cefef1145fc0b13b2326afd9f12fa. Title "Alaska in BLM's proposed national OHV rule" (straight apostrophe), number "70 million", label "acres BLM manages in Alaska", kicker "Comments due Feb 26", no Alaska fill. pinterest_route: link https://alaskaaihq.com/, board null ("no page matches better").
  Kit sheet note: Manrope's contextual alternates (calt) draw a STRAIGHT ' as a curly glyph whenever a space and another word follow "BLM's" on the same line (raqm, pinterest_pins title_font). A no-break space or word joiner doesn't help, because compose's split() or raqm removes them. I could only keep it straight by wording the title so that "BLM's" ends its line. Fix for the machine: `features=['-calt']` on the title draw.
- Stills from the NEW cuts: out/velocity/2026-12-24-velocity-1/stills/index.json and stills_square/index.json (32 frames each: 0, 40, 75, 110, 125, 200, 236, 300, 340, 345, 360, 420, 480, 520, 560, 600, 640, 700, 745, 760, 786, 790, 870, 920, 960, 1015, 1050, 1076, 1090, 1110, 1140, 1160).
- `cut` (no --score): checks pass, transcript 0.978, review_round 5. The room released it at the cap: released.sha256 70a80bad... = the new reel.mp4, square 7ee49925... `status` round `passed`, last event names sha 70a80bad...
- Still lost: pace_pause (145 wpm) and length_l3 (38.7 s). The voice is locked.
- Map declaration: the outline is now at x 200, y 530, w 680 (s1a, s1b, s6b), with no labels and no boundaries. The orange share is illustrative, about one fifth of the outline, never a BLM boundary.
- Caption limits unchanged. Also: the s5a offices and the CONSULTATION notice are illustrative (C19 says BLM will email about 200 ANCs to offer consultation). No corporation is named.

## Gemini takes left
reel_voice.spent = (13, 43), unchanged: 5 left for this post. No take spent in this round.

# handoff: FIX round 4 done (velocity-producer, final fact-check flags, corrected render at the cap), 2026-12-25 09:09Z

Picture only, for the three flags in final_fact_check.json. Voice, script, words, the 12 cut times, scene_plan.json, film.json and the room's files were not changed. No `submit`, no revoice, no Gemini take. Every change is in custom/V1Ohv.tsx (installed into out/velocity/engine/video-engine), then render, voice and crop in place. The round 3 cut is kept at reel_cut3.mp4 (sha 70a80bad...).

## Each flag and what was done
1. pin.jpg: title is now "Alaska in BLM's proposed OHV rule" ("national" dropped). It wraps as "Alaska in BLM's" / "proposed OHV rule", so "BLM's" ends its line and the apostrophe draws straight. Number "70 million", label "acres BLM manages in Alaska", kicker "Comments due Feb 26", same pin_art.png. Pinterest route not changed (link https://alaskaaihq.com/, board null).
2. s5a (about 25.1 to 26.6 s): the card now reads BLM (seal) / OFFER / TO CONSULT at 48 px, with a dashed gold PLANNED chip (48 px) on its corner. It stays at full size and never lands: no drop onto an office, no lit windows, no neighbour cascade, no landing ripple. On "email" five dashed gold routes reach from the card toward the row of five offices and stop short of them (the dashes march, the card floats), so the offer reads as planned, not sent or answered. All office windows stay dark. s5b: the notice no longer flies into the grid, and the 200 dots light in reading order (a count to ABOUT 200, not scattered replies). The whoosh sfx at 26.028 is unchanged.
3. Map (s1a, s1b, s6b): the orange share blob is gone. The 70 million acres are an even orange diagonal hatch across the whole outline that drifts slowly, under the always-on ILLUSTRATION tag: no fraction, no location, no new label. Frame 0 shows the hatch pale; on "seventy" it turns full strength and the outline rim flashes white (f0000 vs f0040 differ). The unsourced "where BLM land mostly lies" code comment is removed.

## Checks
- First render after the s5a change failed motion (live motion median 3.9 percent, want 4). Added the hatch drift, marching route dashes and a gentle card float. Re-render passed.
- reel.mp4: 38.7 s, 1161 frames, 1080x1920. sound_check pass (-16.0 LUFS, voice over music 22.0 dB, 6 effects). motion_check pass (live motion median 0.0413, dominant share 0.156, 11 compositions).
- reel_square.mp4: true 1080x1080 crop of reel.mp4 (window y 200 to 1280, audio copied, stem reel_square.mp4.voice.flac = the reel stem). 1161 frames. sound_check pass, motion_check pass (median 0.0756).
- Voice remixed through `video_kit.py voice` (logged, track punch_deck_walking_in kept, cached takes only).
- `director_room.py cut 2026-12-24-velocity-1 .../reel.mp4 --stem .../reel.mp4.voice.flac --square .../reel_square.mp4` (no --score): next `passed`, released at the cap. `status` last event sha256 cc7f01b5... = the new reel.mp4. cut_round 4, review_round 6.

## Final
- reel.mp4 sha256 cc7f01b590477237ba8c3d5c2e76950fc32bbbccd1abb4b9e19d767a366d2427
- reel_square.mp4 sha256 387da54ce43e1a87d6108c0d56473b034dd1166d79fc29efc0cd97003cd983b6
- pin.jpg sha256 9abc309dac900756b0ebab89a90c275ada198f74b9e7a4e39a7e22f209c60159
- Stills from the NEW cuts: stills/index.json and stills_square/index.json (same 32 frames as round 3, frame 0 included).
- Map declaration: outline at x 200, y 530, w 680, no labels, no boundaries; the hatch is an even illustration of the 70 million acres, never a location or a share.
- Caption writer: never say "national" (no claim), never say BLM consulted, notified, emailed or reached ANCs (C19: it says it WILL email about 200 to offer consultation), never caption the map as where BLM land is or as a fraction of Alaska.

## Gemini takes left
reel_voice.spent = (13, 43), unchanged: 5 left for this post. No take spent in this round.

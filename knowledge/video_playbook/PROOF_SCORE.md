# Judge's score. proof-er.mp4, the rural ER recut

Judged December 9th, 2026 against PLAYBOOK.md sections 6, 7 and 8. Clip is 1080x1920, 30 fps, 411 frames, 13.7 s, a recut of seconds 19.8 to 33.5 of the November 19th rural ER film. All times below are clip time (word timestamps minus 19.8 s). Frame numbers count from 0. Measurements were taken with ffmpeg (ebur128, astats, frame extraction) and short Python scripts on the decoded frames and on `public/voice.wav`. Working files are in `/home/user/judge/`.

## Result

| | Points |
| --- | --- |
| Applicable points | 69 of 100 |
| Earned | 26 |
| Scaled to 100 | **38** |
| Scaled to 100 with the sound area left out (sound was not remade) | 44 (26 of 59) |
| Hard fails | **6 (5 measured, plus 1 open fact flag)** |
| Bar to post | 0 hard fails and 85 or more. **Fails the bar** |

Not applicable to an excerpt, and left out of the denominator. Hook H1 to H8 and the hook area (20 points). Ending L1, L2, L3 and the ending area (5). Two more items I also left out, with reasons. "Recurring character used only for its job" (3), because the brand's recurring character does not appear and Dr. Reyes is this film's own character. "Stake line present" (3), because S3 asks whether the whole script names who gains or loses, and a 13.7 s slice cannot show that.

Gate note. No scene plan (`scene_plan.json`) exists for this clip. The only written intent is the comment block at the top of `Proof.tsx`. So the plan-field checks C1, P4 and S2 could only be judged on the render. Under section 4 the room cannot pass a film with no plan, whatever the render scores.

## Hard fails

1. **A1 loudness.** Integrated loudness is -15.9 LUFS. The rule is -14 plus or minus 1 LU, so the floor is -15.0. True peak is -5.0 dBTP, which passes. Measured with ebur128 on the full clip.
2. **A2 music from frame 0.** There is no music anywhere in the clip. The first 33 ms are digital silence (RMS minus infinity). The track is mono (left minus right is exactly zero). In 50 ms windows the speech gaps fall to -56 to -66 dBFS (2.45 to 2.70 s and 6.45 to 6.95 s), and the band under 110 Hz drops by about 45 dB in those gaps, which a music bed would not do. The brief says the audio is the film's finished mix of voice and music. The measurement says it is a dry voice. Because this is an excerpt, frame 0 of the clip is not frame 0 of the film, but a film cut from this audio has no music bed at all and fails A2 wherever its frame 0 falls.
3. **T2 caption chunk length.** The chunk "centers" is on screen from 10.65 to 11.05 s, 0.40 s. The floor is 0.5 s. Every other chunk is between 0.95 and 2.22 s and at most 17.5 characters a second.
4. **T4 safe zone.** Three breaches, measured on full frames.
   - Captions sit at y 1463 to 1524 (glyph box, frames 165 and 357). The rule puts the caption bottom at or above y 1240.
   - The "15 TO 30 MIN" label spans x 146 to 936 and y 1282 to 1369 (frame 165). Right edge over 900 and bottom over 1248.
   - The "173 LEVEL IV" and "22 LEVEL I" numbers start at x 60 to 62 (frame 410). The left limit is 120.
5. **M1 linear easing.** The anticipation squash on Dr. Reyes (`antic` in ShotA, frames 56 to 61) scales the character on a linear interpolation. The rule bans linear easing on any character scale. The visible effect is tiny (1.8% of height over 5 frames) and the fix is one easing argument, but the rule is a code lint and it trips.
6. **Open fact flag, raised by the judge.** The map shows 173 dots on a uniform grid over Texas and lights 22 of them as Level I, chosen by evenly spaced index (`lit` set in `Proof.tsx`). Two problems. The dot positions are invented, so the picture claims a geography that is not real, with lit Level I dots in the far west and the Panhandle at even spacing. And the 22 Level I dots are drawn as a subset of the 173 Level IV dots, which tells the viewer that Level I centers are among the Level IV centers. They are separate designation levels. The fact checker should hold this until the dots come from the real designation list. I did not check the 173 and 22 figures themselves against a source sheet, because none was supplied.

Not on the hard-fail list but visible to every viewer. The whip pan shows black, 73% of frame 78 and more than 25% of frames 76 to 79 (see weakness 5).

Hard fails checked and passed. P1, P2, P7, C2, C4, A3, A5, A7, T1, T5, detector items 1, 2, 4 and 9. C1, P4 and S2 pass on the render only (see the gate note). A9 is an ending item and does not apply to an excerpt.

## Measured timing, picture against words

| Shot | Frames | Length | Words under it | Key action and its peak | Accent word starts | Offset |
| --- | --- | --- | --- | --- | --- | --- |
| A wide, hallway, dolly in | 0 to 77 | 2.60 s | "First she has to decide to transfer." | Pose swap think to present, visible at frame 61 to 62, arm overshoot peak about frame 68 | "transfer" frame 62.1 | swap 0.0 s, arm +0.2 s |
| B close, rack focus | 78 to 132 | 1.83 s | "That decision alone takes" | Eyes glance left frames 94 to 115, forced blink frame 119 | "decision" frame 96.3 | -0.08 s |
| C clock insert | 133 to about 203 | about 2.3 s | "15 to 30 minutes today." | Minute hand to 15, spring peak about frame 147. To 30, peak about frame 168 | "15" frame 138.9, "30" frame 160.5 | +0.27 s, +0.25 s |
| D Texas map | 196 to 410 (wipe 196 to 212) | 6.9 s | "Texas has 173 basic Level Four centers, and only 22 at Level One." | Outline draws 217 to 249. Dots and counter 255 to 275 (half the count by frame 260). 22 recolored 343 to 357, rings 357 to 385 | "Texas" 219, "173" 258.6, "only" 343.5, "22" 356.7 | about 0 s on each |

Every sync point lands inside the 0.3 s window of P2. This is the clip's real strength.

Motion. Cutting's motion index (1 minus the median correlation of frames two apart) is above zero in every 1 s window. The stillest stretch is frames 385 to 410, where the whole frame changes by 0.09 grey levels on average across 26 frames (0.87 s). That is just under the 1 s line in detector item 4, so it passes, narrowly. Frames 282 to 342 change only through the residual camera push (5.3 levels across 2 s) while the voice says "basic Level Four centers".

Voice pace. 29 written words from 0.20 to 13.46 s, about 32 spoken words once "173" is read aloud. That is 131 to 148 words a minute, under the 160 to 185 target. The voice was not remade.

Contrast on the final frame. Dimmed "173" 4.57 to 1, "22" in orange 4.80 to 1, dimmed "LEVEL IV" 4.61 to 1. All pass T5, barely.

## Item by item

### Hook, H1 to H8 and the hook test
Not applicable to an excerpt.

### Story

| Item | Points | Result | Evidence | Why |
| --- | --- | --- | --- | --- |
| S2 hard, no two AND THEN links in a row | hard | Pass | Three sentences, one unstated link | Only one weak link, so not two in a row |
| Every link BUT or THEREFORE | 5 | No | "...15 to 30 minutes today." then "Texas has 173..." at 7.30 s | The jump from decision time to the count of centers is left for the viewer to connect. The voice never says why the count matters to the 30 minutes |
| Stake line present | 3 | N/A | | Whole-script item, a 13.7 s slice cannot show it |
| One new fact per sentence | 3 | Yes | Sentence 1 the decision, 2 the 15 to 30 minutes, 3 the 173 against 22 contrast | The last sentence carries two numbers but one idea, the scarcity of top centers |
| Key idea chose among three metaphors | 4 | No | `Proof.tsx` header lists one visual per line | No written alternatives and no reason for the pick |

Story earned 3 of 12.

### Picture and words

| Item | Points | Result | Evidence | Why |
| --- | --- | --- | --- | --- |
| P1 hard, every phrase has a shot | hard | Pass | Four shots cover 0.20 to 13.46 s | No phrase without a picture, no picture without a phrase |
| P2 hard, action within 0.5 s of accent | hard | Pass | Table above, worst offset +0.27 s | Every key action lands on its word |
| P4 hard, every element carries words | hard | Pass on render | Hallway places "she", clock carries the minutes, map carries the counts, motes and door frame are the parallax layers M6 asks for | No element without a job on screen. Unverified on a plan, none exists |
| P7 hard, sound-off test | hard | Pass | Burned-in captions plus clock wedge and 173 against 22 | A muted viewer learns the decision, the delay and the scarcity |
| Every shot adds something beyond its words | 6 | No | Shot B, 2.60 to 4.43 s. Shot D dot positions | B shows the face named by "she" with a neutral expression and a glance at a clock that is not in the frame, so it restates "decision". D adds a geography that is invented |
| No line over 3 s without a change | 4 | Yes | Longest gap inside the 6.2 s last line is 9.2 to 11.45 s, 2.25 s | Changes on "Texas", "173" and "only" |
| One signal per key word | 3 | No | On "30" (frame 160 to 168) the hand springs, the wedge fills to half and the "15 TO 30 MIN" label rises while the caption already reads "takes 15 to 30". On "22" (343 to 357) the 22 slides in, 151 dots shrink and dim, 22 dots grow and recolor, "173" dims, then rings pulse | Several signals peak together on both key numbers |
| Adjacent pairs carry meaning | 4 | Yes | A to B decision then its weight. B to C decision then its cost in time. C to D time then the scarcity of top centers | Each pair implies cause |
| Sound-off passes with ease | 3 | No | Labels read "LEVEL IV" and "LEVEL I" with no "basic" or "top trauma". The patient never appears | Muted, a cold viewer cannot tell that Level I is the high level or who suffers. It passes, but only through the captions |

Picture and words earned 8 of 20.

### Characters

| Item | Points | Result | Evidence | Why |
| --- | --- | --- | --- | --- |
| C1 hard, line, accent, verb, objective, obstacle | hard | Pass on render | Shot A, verb "gestures to send the patient", objective transfer, obstacle the time cost named in the next line | Fields cannot be read, there is no plan |
| C2 hard, subject or reacting | hard | Pass | "she" is the subject of sentence 1 and owns "that decision" | She is on screen only while the voice is about her |
| C4 hard, pose holds until new information | hard | Pass | One swap at frame 60, word at 62.1. Glance at 94, word at 96.3 | No timed swaps |
| C5, swap within 2 frames with 2 to 4 frames anticipation | | Pass | Anticipation frames 56 to 59, swap 59 to 62 | Not scored, recorded |
| C6, one swap per sentence | | Pass | One swap in sentence 1, one eye change in sentence 2 | Not scored, recorded |
| C10, fills 35% of frame height | | Pass | About 70% in shot A | Not scored, recorded |
| Verb, objective and obstacle make sense together | 5 | No | Shot B frames 78 to 132 | In A they do. In B her only verb is a glance that ends at frame 116, 17 frames before the cut to the clock, so the look never connects to the thing she looks at, and the face shows no obstacle |
| Entrances E1 to E6 and fit | 3 | Yes | A is E1, already thinking at frame 0. B enters on a whip that follows her gesture, an E3 style cut on action | Neither entrance is a slide |
| Recurring character only for its job | 3 | N/A | | The brand's recurring character is not in the clip |
| Moving holds, one focal motion at a time | 4 | No | Moving holds pass (breath 0.5% on a 3.2 s period, sway, blink at frame 119). C11 fails at frames 160 to 168 and 343 to 357 | A text entrance peaks inside 6 frames of the main action on both numbers |

Characters earned 3 of 12.

### Cuts and motion

| Item | Points | Result | Evidence | Why |
| --- | --- | --- | --- | --- |
| M1 hard, no linear easing | hard | **Fail** | `antic` squash on the character, frames 56 to 61 | Character scale on a linear interpolation |
| Detector 4 hard, frozen shots | hard | Pass, narrowly | Stillest run frames 385 to 410, 0.87 s | Under the 1 s line |
| Shot lengths vary, one payoff hold | 4 | Yes | 2.60, 1.83, about 2.3 and 6.9 s. Longest over shortest is 3.8 | The film's payoff is not in the excerpt, so the hold half does not apply |
| At least half of cuts carry something | 4 | Yes | A to B whip follows her hand (frames 70 to 85). C to D the clock hand's sweep wipes in the map (196 to 212). B to C carries only a weak eyeline | Two of three cuts carry motion |
| At most 1 in 4 shots ambient-only | 4 | Yes | Every shot has a subject action | No drift-only shot |
| J or L cuts at scene changes | 3 | No | The one scene change, hallway to map, crosses 6.68 to 7.30 s of near silence (-43 LUFS momentary) | Nothing in the sound leads or carries across the cut |

Not scored but recorded. M6 parallax holds in A and B (hallway, character, door frame and motes). C has two layers and D is flat with no parallax. R7 passes, three cuts and three transition types.

Cuts and motion earned 12 of 15.

### Sound

The sound is the reused film audio and was not remade. It is judged as it is.

| Item | Points | Result | Evidence | Why |
| --- | --- | --- | --- | --- |
| A1 hard | hard | **Fail** | -15.9 LUFS integrated, -5.0 dBTP | 0.9 LU under the floor |
| A2 hard | hard | **Fail** | No music bed, first 33 ms silent | See hard fail 2 |
| A3 hard under 9 LU | hard | Pass by default | No music, so the voice sits more than 40 LU over the bed | Cannot fall under 9 LU when there is no bed. The 12 to 15 LU target is not met either |
| A5 hard, three sources at most | hard | Pass | Voice only | |
| A7 hard, effects in sync | hard | Pass by default | No effects | |
| Effects 4 to 8 per 45 s, each with a reason | 4 | No | Zero effects in 13.7 s. Pro rata 1 to 2 expected | No tick on "15" or "30", no air on the whip |
| Music edits on downbeats and a real ending | 3 | No | No music | |
| Pace 160 to 185 wpm, pause before payoff | 3 | No | 131 to 148 wpm | Slow, and the voice was not remade |

Sound earned 0 of 10.

### Captions and on-screen text

| Item | Result | Evidence |
| --- | --- | --- |
| T1 hard, word for word and within 2 frames | Pass | Each chunk starts on its first word's timestamp, first chunk at frame 6 |
| T2 hard | **Fail** | "centers" chunk 0.40 s |
| T3, no split of a number and its unit | Fails (not hard) | "takes 15 to 30" then "minutes today". "Texas has 173" then "basic Level Four" then "centers" |
| T4 hard | **Fail** | Captions at y 1463 to 1524, label at x 146 to 936 and y 1282 to 1369, map numbers at x 60 |
| T5 hard | Pass | Captions 64 px, numbers 150 px, contrast 4.57 to 4.80 to 1 at worst |
| T6, labels quiet and next to their thing | Fails (not hard) | "15 TO 30 MIN" repeats the caption under it word for word |

### Slideshow detector

| # | Result | Evidence |
| --- | --- | --- |
| 1 hard | Pass | Every shot names its words and lands within 0.3 s |
| 2 hard | Pass | The only character acts on "transfer" and "decision" |
| 3 | Pass | No drift-only shot |
| 4 hard | Pass, narrowly | Stillest run 0.87 s |
| 5 | Pass | Two of three cuts carry motion |
| 6 | Pass | Three cuts, three types |
| 7 | Fail | No sound lead or carry at the map cut |
| 8 | Pass | One hallway, screen direction kept through the whip |
| 9 hard | Pass | Three sentences, one weak link |
| 10 | Pass | Picture changes with every line |
| 11 | Pass | Lengths 1.83 to 6.9 s |
| 12 | Pass | Pairs imply cause |
| 13 | Fail | Label and caption both read while the clock hand moves, frames 160 to 195 |

This clip does not read as a slideshow. It reads as animation with real sync, held back by sound, text placement and a false map.

## The five biggest weaknesses, with the fix for each

1. **The sound is a dry voice with no music, no effects and low loudness.** Measured -15.9 LUFS, silent first frame, gaps down to -66 dBFS, zero effects, 131 to 148 wpm. Fix. Lay a music bed from frame 0, ducked 12 to 15 LU under the voice with a 60 to 120 ms lead before each phrase, normalize the mix to -14 LUFS at or below -1 dBTP, and add two effects with reasons, a soft tick on "15" (frame 139) and "30" (frame 160), and air on the whip (frames 70 to 80). If the voice is remade, render it nearer 170 wpm.
2. **Text breaks the safe zone and the caption rules.** Captions at y 1463 to 1524, the label over y 1248 and x 900, map numbers at x 60, a 0.40 s chunk, and chunk breaks that split numbers from units. Fix. Move the caption block so its bottom sits at or above y 1240 (top near y 1150) and lift the clock and map to make room, set every left edge to x 120 or more, merge "centers" into the previous chunk, and add a chunking rule that never breaks between a number and the next noun.
3. **The map tells a false story.** A uniform grid of 173 invented positions, 22 Level I dots picked by even index and drawn as a subset of the Level IV dots. It shows top trauma care spread evenly across the state, which works against a film about rural distance. Fix. Plot real coordinates from the state trauma designation list, draw Level I as its own set, and spend the 2 s from frame 282 to 342 on the point the words leave out, a line or drive-time ring from one rural ER to the nearest Level I center.
4. **Shot B does not act.** A neutral face for 1.83 s, and the glance meant for the clock ends at frame 116, 17 frames before the cut at 133. Fix. Hold the glance through the cut so the eyeline lands on the clock, or replace B with an insert of her hand on the phone or transfer sheet, and give the face one change (brow knit) on "alone" at frame 110.
5. **Transition and swap artifacts, and stacked signals.** The whip slides the plate off a black backdrop, so frame 78 is 73% black (frames 76 to 79 above 25%). The pose swap is a 3-frame crossfade that shows a double exposure at frames 60 and 61. On "30" and "22" four or five things peak together. Fix. Extend or wrap the hallway plate past the frame so the whip never shows black, swap poses on one frame with the squash carrying the change, cut the "15 TO 30 MIN" label (the caption already says it), and let the "22" label land at least 6 frames after the recolor.

## The three biggest gains over the original cut (left of before-after.mp4)

1. **The person the words name is on screen and acts on her word.** The original held one clock with a cartoon face from frame 7 to 183 (5.9 s) under "First she has to decide to transfer. That decision alone takes..." and "she" never appeared. The recut shows Dr. Reyes thinking, then swapping to a sending gesture on "transfer" at frame 60 to 62 against the word at 62.1.
2. **Every number moves on its word.** In the original the clock wedge was already filled and the bed grid held for 6.6 s (frames 214 to 410) with only a corner chip changing. In the recut the hand reaches 15 and 30 within 0.27 s of each word, the outline draws on "Texas", the dots and counter fill on "173", and the 22 recolor on "only 22".
3. **The cuts carry motion instead of resetting.** The original had three shots and two plain changes. The recut has four shots of 1.83 to 6.9 s joined by a whip that follows her hand and a wipe driven by the clock hand's sweep, and each neighbouring pair implies a cause.

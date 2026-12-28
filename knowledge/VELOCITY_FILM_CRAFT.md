# Velocity film craft: the first draft that scores 85

Written December 10th, 2026, from the first standalone Alaska Velocity night. Three films went through
the director's room. The first plans scored 45, 46 and 55; the best plan reached 78 at round three. All
three posted as stills, and the run paid for 96 Gemini takes. The owner, that night: "the purpose of this
automation is to make a damn video ... The definition of done is amazing videos, nothing less", and
"can score 80 or above even without the reviewers. The reviewers are just icing on the cake."

Every point the judges took is below, with the move that wins it in the first draft. Read this before
the beats. `scripts/film_preflight.py` measures most of it; the room refuses a velocity animatic under 92.

## The budget you work inside (read first)

- **Gemini voice: 18 paid takes a post, 60 a run** (`scripts/reel_voice.py` TAKES_PER_POST, TAKES_PER_RUN).
  Six lines voiced once is six takes. A cached take (same words, same voice) costs nothing. So: get the
  script fact-checked and paced before the first take (below), and change a line only when you must.
  When the budget is spent the voice keeps its locked lines (`reel_voice` exits 5, ladder `budget_spent`
  = keep_voice); the room locks what it has and scores the rest. A spent budget never stops the film.
- **Re-voice twice at most** (`director_room.py revoice`, REVOICE_CAP 2), and only when the budget can pay
  for a full voicing. Otherwise fix the picture.
- **Three review rounds and three hours** (`director_room.py` ROUND_CAPS velocity 3, ROOM_HOURS 3). At the
  cap or the deadline the room releases the best work and it posts. Plan to pass in round one.
- **Lyria and music**: `video_kit.py music` picks and logs the track once; the final mix reuses it (and
  never composes a second Lyria beat for one post).

## The script (round 2): wins hook, story, stake and pace points

1. **Line 1 opens on the number, then the place, then who loses, by 3.0 seconds.** "Around Kodiak Island,
   six hundred seventy nine earthquakes..." names place and count; say who it touches in the same breath
   (hook_who, hook_stake). Never a sensor spec ("Two meter pixels") as the hook: lead with the consequence.
2. **Say it the way the claims say it.** "Under Kodiak homes", "Kodiak residents live right on top",
   "Interior towns losing spruce", "the new board will review the Houston land" were each refused as FACT:
   the source said "across the broader Kodiak region", "Kodiak Island", "river drainages", and no source
   tied the review to the file. A fact-checker agent signs narration.json (`fact_check` with
   `lines_sha256`) BEFORE the first paid take; the room refuses an unsigned velocity script.
3. **Every inner link is BUT or THEREFORE and the voice says it** in the next line's first five words
   (but, yet, still, instead, now / so, that's why, which means). A link that only says "and" or opens on
   a new subject ("The island sits...") fails links_but_therefore.
4. **One fact per sentence**: a count with its window is one fact ("679 in 25 days"); a third number or a
   second clause is not. At most 18 words a sentence.
5. **Pace**: Sulafat reads about 159 words a minute when asked for 170, 139 on lines under ten words.
   Write five lines of 13 to 18 words (85 to 95 words, 30 to 34 seconds). No line under ten words.
   Write numbers as words (the digit form read at 150). The room locks only 160 to 185.
6. **The pause before the payoff**: narration.json `pause_before_s` gives the last line 0.6 to 0.8s (all
   other gaps are 0.3s). That is pace_pause, 3 points nobody could win before.
7. **The payoff answers the hook with something that happened**, never "no action stated". If the record
   ends open, the payoff is the next dated step and who decides it.

## The picture (round 3): wins the picture, character and cut points

1. **No composition over 40 percent of the picture time.** Each beat gets a different place, scale or
   angle (a map, a document close-up, a person acting, a cross-section, a machine at work). One map with
   labels stamped on it for 20 seconds is a slideshow (M5, D1), whatever moves on it.
2. **Every action lands ON its word, not before.** The red-gray wave on "losing", the rupture on "broke",
   the flags on "mountains" and on "towns", the trace on "river". A finished state on the accent word
   scores as a still.
3. **One visual signal per word.** Never peak a camera move, a stamp, a label and a colour change on the
   same word; land the action, then the label on its own word, then the camera.
4. **Show the protagonist acting.** If the story's protagonist is a machine learning model, draw the model
   doing its job on screen for at least two seconds (a reading head stamping ticks, a box snapping onto
   a crown), never a generic stack of neural-net panels (say AI, show neural net).
5. **Numbers on screen equal the voice.** A counter lands on the exact claimed number and holds it; it never
   shows 678, 598 or 19 on the way. A caption never splits a number ("nine earthquakes" under 679).
6. **Labels add what the words do not** (a date, a scale, a place) and never repeat the line. Every label
   and the ILLUSTRATION tag at least 48 px tall at 1920; captions inside x 120 to 900, action and captions
   inside y 90 to 1270 (the LinkedIn square).
7. **Illustrative is labelled.** Dots that are not epicenters, a trace that is not a survey: say so on
   screen in small type, and never let a label imply the drawing is data.
8. **Effects: four to eight per 45 seconds**, each on a visual event with a why (pin drop, stamp, rupture
   rumble, counter tick, chime on the payoff). `scripts/sfx_kit.py kinds` lists them; the kit mixes them.
9. **Cut on the music.** After the plan validates: `video_kit.py music --plan P --lane velocity --edition E --voice
   voice_timing.json` picks and logs the track, writes its beats and downbeats and snaps the cuts.
10. **J cuts at scene changes**: start the new scene 0.15 to 0.3s after its line begins.
11. **Vary shot lengths** (longest at least twice the shortest in every 10 seconds) and name one payoff
    hold of 2.5 seconds or more on the answer before any camera move.
12. **Loop**: the last frame settles into frame 0's framing and state (same map, same marks), no crossfade
    and no labels floating over the wrong layer.

## The order that spends least

brief (claims signed) > beats > narration.json + fact-checker signature > voice once > plan > `video_kit.py
music` (+ snap) > `film_preflight.py` until 92 > animatic > room (orchestrator runs the reviewers) >
render > cut. Every refusal is a fix list; the cap releases the best cut. There is no exit without a film.

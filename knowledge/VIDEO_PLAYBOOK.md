# The video playbook

Texas AI Docket and Alaska AI. Written December 9th, 2026.

This is the plan both video teams work from. A director agent plans every film against it. Two critic agents score the scene plan before anything renders, and score the finished cut before it posts. Every rule says where it comes from. `[S]` means a published source, listed in section 13 and quoted in full in the research files under `knowledge/video_playbook/`. `[R]` means our own reasoning from those sources, a starting value to tune against our retention charts.

In this repository the playbook is the rubric, not reading. `scripts/scene_plan.py` checks a scene plan against the hard fails in section 8 that a plan can show (the voice is locked first, every shot has a purpose and a camera angle, nothing moves on a timer, characters act the words). `scripts/director_room.py` runs the rounds in section 4 with the agents in `.claude/agents/` (director, critic-swipe, critic-craft, naive-viewer, room-moderator, video-judge, and the fact-checker), scores the 100 point rubric item by item, and refuses any cut under 85 or with a single hard fail. Nothing posts without the room's passing verdict for the exact file. The research behind each `[S]` rule is in `knowledge/video_playbook/`.

The owner asked for this on December 8th, 2026, after watching the Texas films.

> "you just, like, have characters sliding on screen that are completely irrelevant to the words being said ... It's like you're trying to smash assets into the story instead of integrating them ... make sure that all of our output goes through, like, an actual, like, producers and directors room where it actually gets planned out. Step by step, scene by scene, and actually critiqued."

> "Why would we do all this trial trial and error when you can just research what works? And then uh, we can adopt that."

## Contents

1. What is wrong now, with evidence
2. The reference. Dream Chase, shot by shot
3. The ten laws
4. The room. Who plans, who critiques, who decides
5. The scene plan template
6. Rules by craft area
7. The slideshow detector
8. The scoring rubric
9. Failure examples
10. Worked example. The December 7th warehouse film, replanned
11. How we know it worked
12. What this playbook does not settle
13. Sources

---

## 1. What is wrong now, with evidence

### The slide is coded on a timer

`video-engine/src/look3/Rig.tsx` (TexasAIDispatch at commit dbb17c1) draws the painted cast. Three things in it produce what the owner saw.

- Every actor enters every shot by sliding in from the side. With no explicit entrance, the side alternates by the actor's place in the list (`i % 2 ? 'right' : 'left'`).
- Entrance delays stagger by list order (`0.12 + i * 0.22` seconds), not by when the voice names the character.
- The pose swap fires at 55% of the shot's length (`then_at ?? 0.55`), whatever word is being spoken.

Nothing in the rig reads the voice track. A character can only land on the right word by accident.

### The plan never says why a character is there

`runs/2026-12-07/storyboard.json` is the warehouse robot film. It has 17 shots over 49.7 seconds.

- The character `inventory-lead-okoro` appears in 13 of the 17 shots.
- The narration never mentions an inventory lead. It talks about Expeditors, the robot, its maker Dane and Dane's press release.
- Every shot's `purpose` and `carry` fields are empty strings.
- The voice opens on a company name ("Expeditors runs a Dallas warehouse"). The stake comes later.

Animation acting has a name for this. Ed Hooks calls a character that only accompanies the narration a "moving illustration" `[S Hooks]`. TV news calls pictures unrelated to the words "wallpaper video" `[S UEN Pressbooks]`. Learning research calls interesting but irrelevant pictures "seductive details". In Harp and Mayer's 1998 experiments, people shown no seductive details were about three times more likely to recall the key points, and the harm was worst at the start of a piece `[S Seductive details, Rey 2012 via PMC6755318]`.

### The cost shows up in retention

From `texas-ai-docket/video-blueprint.md` (TikTok retention, pulled November 13th, 2026).

| Film | Still watching at 3s | Average watch |
| --- | --- | --- |
| Texas, Nov 12 | 48% | 11.5% of runtime |
| Texas, Nov 11 | 26% | 8.8% |
| Alaska, Nov 13 | 74% | 16.8% |

Buffer's median watch time for 30 to 60 second TikToks (1.1M videos, March 2025) is 6.9 seconds `[S Buffer]`. Instagram now scores the skip rate inside the first 3 seconds `[S Social Media Today, Aug 2025]`. Half our Texas audience is gone by second three.

### The root cause

Every studio we studied builds in the same order. The script and voice come first, then the picture for each line. Kurzgesagt says the voiceover "sets the timing for the animation team" `[S Kurzgesagt]`. Johnny Harris writes a two-column script, words on the left and on-screen action on the right `[S Harris, moderate confidence]`. TV news packages are built "write to video", voice track first and pictures laid against the words `[S UEN Pressbooks]`. Pixar cuts story reels with scratch audio before anything is animated `[S frame.io]`.

Our pipeline runs the other way. It starts from the library and looks for somewhere to put the pieces. The fix is order, not more assets.

---

## 2. The reference. Dream Chase, shot by shot

Dream Chase (@dreamchase.ai, 119K followers, read December 8th) is the creator the owner pointed to. The study of the account is in `.task-notes/cmsg_01M4z8ZnjUoMaWCrSz1skqkbKUeWamikSzsxshdVpKitdj/working-notes.md`. Below is a frame-by-frame read of its 11.9M-view Reaper episode, "Not so fast, dear." (35.3 seconds, frames sampled every second, read December 9th in the owner's Chrome).

| Time | What the shot is | The one action in it |
| --- | --- | --- |
| 0s | Granny at her sewing machine, door behind her | She sews. The world is set before the problem arrives |
| 1s | Death in the doorway holding up his robe | He shows the tear |
| 2s | Granny seen through the hole in the robe | The problem framed as a picture. Nobody says "torn" |
| 3s | Over the shoulder, Death offering the robe | He asks without words |
| 4s | Wide. Death standing, granny seated | Geography. Who is where |
| 5s | Granny up, robe lifted overhead | She takes the job |
| 6 to 8s | Dressing screen, Death's skull peeking over it, a spool pops up | The gag. Death waits, undressed |
| 9 to 10s | Close insert, robe on the table, her hand lays a pink flower patch | The fix, shown as an object |
| 11s | Close insert, her feet on the treadle | Process |
| 12s | Close insert, needle running through black cloth | Process |
| 13 to 14s | Skull over the screen, now wearing a pink knitted thing | The gag pays off and escalates |
| 15 to 17s | Granny sewing, screen behind, robe lifted | Work finishing |
| 18s | Robe whips across the lens | The cut is the robe's motion |
| 19 to 23s | Death in the mended robe, granny fussing with it | The one long hold. The payoff gets time, and she keeps acting through it |
| 24s | Door edge sweeps the frame | A wipe on motion |
| 25s | Mirror, granny smiling, Death behind | Reaction |
| 26 to 28s | She brings out red mittens, close on the bone hand and mittens | The gift, as an insert |
| 29s | She wraps a striped scarf on him | Escalation of care |
| 30 to 34s | He steps from her warm gold room into blue snow | Exit as an emotional image |

What it does, measured on that read.

- About 22 shots in 35 seconds, roughly 1.6 seconds each, with one 5 second hold on the payoff.
- Every shot holds exactly one action, by one character or one object, and that action moves the story. No shot exists to show a character.
- Process is told in close inserts (hole, patch, treadle, needle, mittens). The hands and the objects do the explaining.
- Cuts ride motion. The robe swipe and the door edge are the transitions.
- A running gag (the skull over the screen) cuts against the process, so the middle never sags.
- The same two characters return every episode, so the audience arrives already knowing them. The earlier study counted the series at 3.2M to 11.9M views per episode.
- Light tells the feeling. Warm gold inside, cool blue outside.

### How it translates to us

Dream Chase is wordless and uses generated video. We are narrated news, coded from a painted library with no paid video. The translation keeps the grammar and changes the carrier.

- **One shot, one action, and the action is the sentence.** Where Dream Chase has no words, every one of our shots sits under a line of voice and acts that line out.
- **Inserts carry the "how it works" beats.** Our library can draw hands, screens, props, gauges and labels in code. The robot scanning a rack tag is our treadle and needle.
- **Our cast acts through poses swapped on stressed words, camera reveals and props**, because cutouts cannot perform the way generated characters can. Section 6.4 gives the method.
- **One recurring character per brand with a fixed job**, the way Death and granny have fixed jobs. Section 6.4 rule C7.
- **What not to copy.** The wordless format, the photoreal fakery of their CCTV clips, and printed morals on screen. Their one flop in the study (53.7K views) letterboxed a landscape clip and printed the moral as text.

---

## 3. The ten laws

These are the short form. Section 6 has the measurable rules behind each.

1. **Voice first, picture second.** No asset is chosen until the script and the voice track are locked. The library is searched only to fill a visual idea already written against a line. `[S Kurzgesagt, TED-Ed, UEN Pressbooks]`
2. **Every shot acts out the words under it, at the moment they are spoken.** A picture shown while its words are spoken improves learning with an effect size of d 1.31, the largest in Mayer's table. `[S Mayer]`
3. **Nothing on screen without a job.** Each character, prop and label names the words it carries. If it cannot, it is cut. Removing irrelevant material improves learning, d 0.86. `[S Mayer, Seductive details]`
4. **Characters act, never appear.** A character must do something, toward a goal, against something in its way. Characters that gesture and react help (d 0.58). Characters that just sit there add almost nothing (d 0.19). `[S Hooks, Mayer]`
5. **Picture adds what the words leave out.** It shares the sentence's subject and adds who, where, how big or what it looks like. Never "say robot, show robot", and never wallpaper. `[S Tompkins at Poynter, Hicks's third effect]`
6. **Beats link with "but" and "therefore", never "and then".** An "and then" script is what produces slideshow cards. `[S Parker and Stone]`
7. **The stake lands in three seconds.** Frame 0 is already meaningful, music is already playing, and the specific who or number is in words and picture by 3.0 seconds. `[S TikTok creative guidance, Instagram skip rate, Nielsen for Facebook]`
8. **Motion inside the frame, not drift over it.** Subjects act in the shot. Camera moves are motivated by a reveal. Ken Burns himself calls constant drift "mindless, anxious movement". `[S Poynter on Ken Burns, Cutting]`
9. **Sound is half the picture.** Music from frame 0, the voice 12 to 15 LU above the music, sound hits only on meaning, and the track's real ending on the last frame. `[S Torcoli et al., Sound On Sound, Chion, PremiumBeat]`
10. **Nothing renders until the room passes the plan.** A cheap animatic is critiqued by two critics with different goals, the director decides, and a separate judge scores the result against the rubric in section 8. `[S Pixar Braintrust, Du et al., Zheng et al.]`

---

## 4. The room. Who plans, who critiques, who decides

The room runs once per film, before the final render. Every film in a batch gets its own full room, the same as a single film.

### Roles

| Role | Owns | Never does | Basis |
| --- | --- | --- | --- |
| Producer | The brief. One proposition in one sentence, who the viewer is and what they already believe, the payoff frame, mandatories, target runtime. Owns facts and the source sheet | Plans shots | Creative brief practice, TV news producer `[S]` |
| Director | The beat list, the scene plan and the cut. Answers every note. Final decider | Accepts a note only because it was given | Pixar Braintrust, the director decides `[S Catmull]` |
| Timing editor | The voice track, word timestamps, shot lengths, cut points, J and L cuts, music edits. Runs the measured checks | Picks the story | Pixar puts the editor in every pitch `[S frame.io]` |
| Naive viewer | Watches with no context. Marks by timestamp every moment it got confused and every moment it stopped caring | Suggests fixes | Vox script editor notes, test screenings `[S Open Notebook]` |
| Critic A, the swipe-away viewer | Attacks the hook, dead frames, slow beats, anything that gives a reason to leave | Rewrites the plan | Nemeth on real dissent `[S]` |
| Critic B, the craft critic | Attacks every shot against the slideshow detector, the picture-to-words rules and the character rules | Rewrites the plan | Nemeth, Mayer `[S]` |
| Fact checker | Checks every claim, number and name against the source sheet with quotes | Gives style notes | Kurzgesagt source sheets `[S]` |
| Moderator | Runs the rounds, merges duplicate notes, drops notes with no evidence, ends the room on pass or at the cap. No creative vote | Decides creative questions | Catmull protects the room, adaptive stopping `[S Liang et al.]` |
| Judge | Scores the final plan and the final cut against section 8, item by item | Takes part in the debate | Checklist rubrics `[S Zheng et al., Lin et al.]` |

`[R]` The moderator and the director must be different agents. The director needs authority, and the moderator needs to be neutral enough to drop weak notes.

`[S Zheng et al., Panickssery et al.]` AI judges favor whichever version they read first, longer answers, and their own writing. So the judge runs on a different model family from the director where one is available, and any A-or-B comparison is judged in both orders.

### Rounds

| Round | Output | Gate |
| --- | --- | --- |
| 0. Brief | `brief.json` and the source sheet | Fact checker signs every claim |
| 1. Break the story | Five to eight beats, worked backward from the payoff frame, each linked by "but" or "therefore" | Moderator checks every beat traces to the proposition. Two "and then" links in a row fail |
| 2. Script and voice | Script written for the ear, three hook options, TTS voice rendered, word timestamps | Hook test in section 6.1 picks the hook. Runtime within target |
| 3. Scene plan | `scene_plan.json` in the template of section 5, every shot tied to its words and timestamps | Critic B runs the hard fails of section 7 on the plan |
| 4. Animatic | A cheap render with the real voice, real timing, real music, placeholder or low-detail art, and `metrics.json` | Timing editor runs the measured checks |
| 5. Director's cut room | Notes, debate, decision log, rubric score | See below |
| 6. Final render and dailies check | Final cut, rerun of every measured check and the existing sound and picture check, compared shot by shot with the animatic | Any shot that regressed goes back to round 3 |

Round 5 runs in four steps.

1. **Independent notes.** The naive viewer, both critics and the fact checker each watch the animatic alone and write notes framed as a premortem ("this film flopped, why?"). They do not see the director's reasoning. Every note cites a timestamp or a plan field and a rubric item, and is about the work. A premortem improved finding the causes of failure by 30% in the study Klein cites `[S Behavioral Scientist]`.
2. **Debate.** The moderator merges the notes. The director answers each one with accept, reject with a reason, or a counter-proposal. Each critic gets one rebuttal. Moderate disagreement works better than forced disagreement `[S Liang et al.]`.
3. **Decision.** The director decides and logs it. Shots and whole beats may be killed, not only fixed. Pixar sends most of each reel back `[S BU Today]`.
4. **Scoring.** The judge scores the revised plan with section 8.

### Stop conditions

- **Pass.** Every hard fail is clear, the rubric score meets the bar in section 8, and no fact flag is open. The moderator ends the room.
- **Cap.** Three debate rounds at most. Gains flatten by about four rounds `[S Du et al.]`.
- **Escalate, don't polish.** If the cap is hit with hard fails left, go back to round 1 or round 3 and rebreak or replan. Another polish pass on a broken plan is not allowed.
- **Suspicious agreement.** If every reviewer passes the plan in the first round with zero notes, rerun the critics with stricter instructions. Debating agents tend to be too agreeable `[S Du et al.]`.

### What the room costs

`[R]` The room is text plus one cheap animatic render. It spends no image or video generation. The owner's top metric is cost per task with quality held high, so the expensive steps (painting a missing library piece, the final render) happen only after the plan has passed.

---

## 5. The scene plan template

The director fills this in round 3. Critic B and the judge score against it. Every field is required unless marked optional. A shot with an empty required field fails.

```json
{
  "film_id": "texas-2026-12-07",
  "proposition": "One sentence. What the viewer should know or feel at the end.",
  "payoff_frame": "The single image the film builds toward.",
  "hook_question": "The question the hook opens, in one sentence.",
  "hook_answered_at_s": 41.2,
  "protagonist": {
    "cast_id": "robot-tallscan",
    "named_in_line": "s1-l1",
    "objective": "Count every slot before the shift starts.",
    "obstacle": "Racks 38 feet high and a crew moving under it."
  },
  "beats": [
    {
      "beat_id": "b1",
      "summary": "One sentence of cause.",
      "link_to_next": "BUT",
      "lines": [
        {
          "line_id": "s1-l1",
          "text": "Exact voice words, as sent to TTS.",
          "start_s": 0.0,
          "end_s": 2.9,
          "accent_word": "thirty-eight",
          "accent_word_s": 1.6,
          "claim_ids": ["c1"],
          "shots": [
            {
              "shot_id": "s1-a",
              "start_s": 0.0,
              "duration_s": 1.6,
              "framing": "close",
              "what_the_viewer_sees": "The robot's mast already rising past rack labels, tag numbers flicking by.",
              "what_it_adds_beyond_the_words": "How high 38 feet is, against a person-sized door at the bottom.",
              "action": {
                "who": "robot-tallscan",
                "verb": "rises",
                "peak_s": 1.6,
                "peak_word": "thirty-eight"
              },
              "characters": [
                {
                  "cast_id": "robot-tallscan",
                  "acts_on_words": "thirty-eight feet",
                  "verb": "rises and scans",
                  "pose_card_meaning": "working, focused",
                  "entrance": "E1",
                  "objective": "Read the top tag.",
                  "obstacle": "Height."
                }
              ],
              "props_and_labels": [
                {"id": "label-38ft", "carries_words": "thirty-eight feet", "text_on_screen": "38 FT"}
              ],
              "camera": {"move": "crane up", "motivated_by": "Following the mast to the top tag."},
              "carry_into_next_cut": "Mast motion continues upward into the next shot.",
              "transition": "cut on action",
              "sound": [
                {"type": "sfx", "what": "servo whir", "at_s": 0.2, "why": "The machine is the subject."}
              ],
              "caption_chunk": "38 feet up",
              "removed_and_why": "Optional. What the director cut from this shot and why."
            }
          ]
        }
      ]
    }
  ],
  "music": {
    "track_id": "from the rotation log",
    "bpm": 124,
    "in_at_frame": 0,
    "ending": "Real ending lands on the last frame.",
    "edits_on_downbeats": true
  },
  "ending": {
    "last_line_id": "s8-l1",
    "loops_to_frame_0": "How the last frame leads back into the first."
  },
  "length_s": 33.0
}
```

Rules on the template.

- Every voice word belongs to exactly one line, in order. No line has zero shots. No shot has zero lines.
- `action.verb` and every character `verb` come from things a body, face, machine or object does. Banned verbs are "appears", "is shown", "stands", "slides in", "is present", "idles" `[S Hooks]`.
- `what_it_adds_beyond_the_words` cannot restate the line's noun. "A robot" under "the robot" fails `[S Tompkins]`.
- `carry_into_next_cut` names a matched shape, continued motion, held anchor, eyeline or sound bridge, or says "hard cut, topic turn" on purpose `[S School of Motion, continuity editing]`.
- Every sound effect has a `why`. No `why`, no effect `[R from Chion]`.
- A character listed in a shot must name the words it acts on. A character that cannot is removed from the shot, not given a better excuse.

---

## 6. Rules by craft area

Each rule is checkable on the plan, the animatic or the final render. "Hard" means a fail blocks render or post.

### 6.1 The hook (frames 0 to 90 at 30 fps)

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| H1 | Frame 0 is a finished, meaningful image. No black frame, fade-in, logo, title card, or empty backdrop waiting for a character | Grab frame 0. Does it read in a quarter second? **Hard** | Recall starts after 0.25s in feed `[S Facebook IQ via Business Insider]` |
| H2 | Music is playing at frame 0. The first spoken word starts by 0.3s | Stem loudness, word timestamps. **Hard** | Owner rule. TikTok sound-on guidance `[S]` |
| H3 | The specific stake (who, a number, a consequence) is in words and picture by 3.0s | Mute at 3s. Can a cold viewer say what this is about? **Hard** | TikTok 3s proposition and 6s hook. Nielsen for Facebook found 47% of a campaign's value in the first 3s `[S]` |
| H4 | The hook line holds a concrete noun from the story. "Big news in Texas AI" fails | Read the line | MrBeast's guide "Stop telling people what they will be watching and start showing them" `[S]` |
| H5 | The hook opens a question the film answers, and the plan names the second it is answered | `hook_question`, `hook_answered_at_s` | Lumen for TikTok found early suspense raised watch time 16% `[S TikTok Creative Codes]` |
| H6 | No brand or logo before the payoff unless the brand is the story | Frames 0 to 90 | Recall is spent on the brand otherwise `[S]` |
| H7 | Nothing in the first 3s is off the hook. No seductive detail | Critic B names each element's job | Harp and Mayer, harm worst at the start `[S]` |
| H8 | The first visual change comes by 1.5s | Shot list | TikTok says fast early scene changes pull viewers in `[S]`. The 1.5s figure is `[R]` |

**The hook test.** The director writes three hooks. The judge reads only the first 3 seconds of script and looks at frames 0, 15, 45 and 90, then answers four yes/no questions. Any no sends the hook back.

1. What is this about, in one specific sentence?
2. Why would a Texan, or an Alaskan, care, in one sentence that names a stake?
3. What question am I now waiting to have answered?
4. Would frame 0 stop a thumb with the sound off? It must show a face, a big object, a number or motion.

### 6.2 Story spine

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| S1 | Five to eight beats, each one sentence of cause | Beat list | TV writers' room beat boards `[S Script Mag]` |
| S2 | Beats link with BUT or THEREFORE. Two AND THEN links in a row fail | `link_to_next`. **Hard** | Parker and Stone `[S]` |
| S3 | The script says who gains or loses | One line names the stake | Pixar rule 16 `[S]` |
| S4 | Each sentence carries one new fact. No preview lines ("we'll explain why") | Read the script | MrBeast's guide `[S]` |
| S5 | Reveal after setup when the payoff needs context. Show the problem, then the answer | Beat order | Joss Fong at Vox `[S Open Notebook]` |
| S6 | Plain, concrete words. Abstract nouns get a concrete image | Every abstract noun has a picture in its shot | Dual coding, Harris "visual, plain, clear, and concrete" `[S]` |
| S7 | Speak to "you" where the story allows | Script | Mayer personalization, d 1.00 `[S]` |
| S8 | The key idea gets three visual metaphor candidates and a written reason for the pick. Never ship the first idea | Plan notes | Kurzgesagt, TED-Ed, Pixar rule 12 `[S]` |

### 6.3 Picture and words

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| P1 | Every voice phrase has a shot, and every shot has a phrase | Plan coverage. **Hard** | Harris two-column script, A/V script format `[S]` |
| P2 | The shot's key action peaks within 0.3s of its line's accent word | `peak_s` minus `accent_word_s`. **Hard** over 0.5s | Mayer temporal contiguity, d 1.31 `[S]`. Tolerance `[R]` |
| P3 | No line longer than about 3s goes without a visual change | Timeline | Harris "every word must pair with a motion" `[S, moderate]`. 3s is `[R]` |
| P4 | Every on-screen element names the words it carries. Unnamed elements are removed | Plan fields. **Hard** | Mayer coherence, d 0.86. Seductive details `[S]` |
| P5 | The picture shares the sentence's subject and adds one thing the words don't | `what_it_adds_beyond_the_words` | Tompkins at Poynter, the third effect `[S]` |
| P6 | One signal per key word (a push, a colour pop, a pointer or a hit), never several at once | Timeline | Mayer signaling, d 0.70, "sparing use" `[S]` |
| P7 | The sound-off test. Muted, a viewer can tell what changed and who it affects | Watch the animatic muted. **Hard** | Videomaker on narration `[S]` |
| P8 | Adjacent shots mean something together (contrast, cause or scale) that neither says alone | Critic B writes the meaning of each pair | Kuleshov, montage theory `[S]` |

### 6.4 Characters

**Pick the cast from the words, not the library.** A character is cast only when the voice names the role it plays, in the same line or an earlier one. Harris calls this "loading up the icon with motives" `[S, moderate]`. Mayer's pre-training principle (d 0.78) backs naming before acting `[S]`.

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| C1 | Every appearance lists the line it acts on, the accent word, a physical verb, an objective and an obstacle. Any empty field cuts the character from the shot | Plan fields. **Hard** | Hooks's three questions. What is it doing, what does it want, what is in its way `[S]` |
| C2 | A character appears only if it is the subject of the line or visibly reacting to the subject | Plan. **Hard** | Mayer embodiment vs image principle `[S]` |
| C3 | Scenes begin in the middle. The character is already doing something when the shot starts | Entrance is E1 unless the plan says why | Hooks "scenes begin in the middle" `[S]` |
| C4 | A pose holds until the voice gives new information about that character. No timed swaps | Pose swaps line up with accent words. **Hard** | Hooks, play an action until something changes it `[S]` |
| C5 | Each pose swap peaks on an accent word's first frame (within 2 frames at 30 fps), with 2 to 4 frames of anticipation before it | Word timestamps against swap frames | Skwigly on gesture timing. Exposure sheet practice `[S]` |
| C6 | At most one pose swap per sentence, two if the sentence turns on "but" or "instead" | Count | Hooks `[S]`. The count is `[R]` |
| C7 | Each brand has one recurring character with one fixed job, used on the beat that fits that job and nowhere else | Character card | Recurring characters scored 3.8 vs 2.7 stars for celebrity ads in System1's Super Bowl testing `[S Advertising Week]`. Dream Chase's fixed pair `[S own read]` |
| C8 | Every recurring character has a card. Its role, three words of personality, what each pose means, banned uses. Pose choices cite the card | Card exists and is cited | Model sheets `[S]` |
| C9 | A held character is never frozen. Breath 0.5 to 1.5% scale on a 2 to 4s period, a blink every 3 to 5s, no perpetual bobbing | Render | Moving holds `[S]` |
| C10 | The silhouette reads at phone size. The character fills at least 35% of frame height in its key shot | Render | `[R]` from staging principles |
| C11 | One focal motion at a time. A pose swap, a camera push peak and a text entrance never peak within 6 frames of each other | Timeline | Material choreography, "Too much animation ... is distracting" `[S]` |

**The six allowed entrances** `[S comedyforanimators.com, School of Motion, R]`

| Code | Entrance | When |
| --- | --- | --- |
| E1 | Already there, mid-action, moving hold | Default. Most shots |
| E2 | Camera reveal. The camera moves from the scene's subject to the character on the word that names it | Introducing a role ("ER doctors") |
| E3 | Cut on action. Hard cut into a close framing mid-gesture on the stressed word | Punchlines, sudden turns |
| E4 | In-world walk or lean-in from behind a foreground layer (a door, a desk, a crowd), with anticipation and an eased settle | Only when the line is literally about arriving ("regulators stepped in") |
| E5 | Pop with squash from the feet pivot, scale 0.85 to 1.04 to 1.0 | The recurring character's reaction beat |
| E6 | Mask or wipe reveal through a shape or doorway | Moving between places |

A linear slide in from off screen is not on the list. Re-entering a character who was already in the previous shot of the same scene is not allowed. The character carries across the cut.

**How cutouts act.** Our cast are painted cutouts with a handful of poses, not generated performers. Five tools give them acting.

1. **Pose swaps on stressed words** (C4, C5), with squash on the anticipation and a 2 to 6% overshoot settle.
2. **Eyeline.** A character looking at the subject tells the viewer where to look and what the character thinks of it.
3. **Hands and props as inserts.** A close coded insert of the object the character acts on (a tablet, a clipboard, a rack tag), the way Dream Chase uses the treadle and the needle.
4. **The camera reveals the reaction.** Push in to the face on the turn of the sentence, rather than moving the character.
5. **Reaction shots.** On a surprising fact, cut to the person it affects. The reaction often says more than the fact.

### 6.5 Motion and camera

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| M1 | No linear easing on any position, scale or rotation of a character, camera or text. Linear only for opacity under 6 frames and constant background drift | Code lint. **Hard** | Willenskomer "You want all motion to always ease". IBM Carbon `[S]` |
| M2 | Entrances decelerate. `cubic-bezier(0.05, 0.7, 0.1, 1)` or a spring with slight overshoot. Exits accelerate, `cubic-bezier(0.3, 0, 0.8, 0.15)`. On-screen moves use `cubic-bezier(0.2, 0, 0, 1)` | Code | Material 3 motion tokens `[S]` |
| M3 | Two-axis moves travel on an arc | Code | Material 1 "natural, concave arc" `[S]` |
| M4 | Every camera move is motivated by a reveal or by following an action. Moves start on sentence boundaries and travel toward what the voice names | Plan `motivated_by` | Motivated camera movement `[S No Film School]` |
| M5 | At most one shot in four is ambient-only motion (drift or slow zoom with nothing happening) | Classify each shot | Ken Burns on "mindless, anxious movement" `[S Poynter]`. The ratio is `[R]` |
| M6 | Every backdrop has at least three parallax layers. The camera is never fully still for more than 2s | Render | Look v2 blueprint, aerial perspective `[S]` |
| M7 | If moving something communicates nothing, fade it instead | Plan | Apple HIG motion `[S]` |

### 6.6 Cuts and rhythm

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| R1 | No static hold over 3.0s in the first 10s, and none over 4.0s after, unless the director names it as the emotional hold | Timeline | Modern film average shot length under 4s `[S Cutting]`. Thresholds `[R]` |
| R2 | Shot lengths vary. In any 10s window the longest shot is at least twice the shortest. A cut every N seconds fails | Shot list | Cutting's 1/f finding on shot sequences `[S]` |
| R3 | One planned long hold on the payoff | Plan | Dream Chase's 5s mended-robe hold `[S own read]` |
| R4 | Prefer new angles inside a scene (push, insert, reaction) over jumps to a new scene. At most one unrelated scene change per 5s, fewer than 10 per 30s | Count | Lang's lab, more camera changes within one scene raised arousal and memory, unrelated jumps hurt memory `[S]` |
| R5 | Every cut is justified by emotion first, then story, then rhythm. "Keep it moving" alone is rejected | `carry_into_next_cut` and shot reason | Murch's Rule of Six `[S]` |
| R6 | At least half of cuts carry something across (matched shape, motion, anchor, eyeline, sound) unless they are named topic turns | Plan | Match cuts, cut on action `[S School of Motion]`. The half is `[R]` |
| R7 | No single transition type over 60% of cuts. Hard cut for impact or topic turn, dissolve for time, match for equivalence | Count | School of Motion transitions `[S]`. 60% is `[R]` |
| R8 | Scene changes use J or L cuts. The next scene's sound starts a few frames early, or the last scene's carries over | Audio and picture cut frames | Split edits `[S]` |
| R9 | One re-engagement beat between 4 and 8s and one near the middle. A reversal, a number, a consequence or a reaction, landed with a structural change (a close-up, a sound drop, a scale change) | Plan | Retention curves decay first there `[S B research]`. Timing `[R]` |

### 6.7 Sound

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| A1 | Final mix at -16 LUFS integrated for a narrated video, -14 with no narration, plus or minus 1 LU (the targets in `scripts/sound_check.py`). True peak at or below -1 dBTP | ffmpeg ebur128, the same reading as the sound check. **Hard** | Instagram normalizes near -14, TikTok and Shorts play what you send `[S shortformkit, Spotify]`. Narration at -16 is the owner's (December 18th, 2026) |
| A2 | Music in from frame 0, any fade-in 6 frames at most | Stem. **Hard** | Owner rule |
| A3 | Voice sits 12 to 15 LU above the music while speaking, measured in 3s windows. Under 9 LU in any window fails | Separate stems. **Hard** under 9 | AES, Torcoli et al. 2019, 10 LU minimum and 15 LU upper limit `[S]` |
| A4 | Ducking starts 60 to 120 ms before each phrase. No release inside a gap under 700 ms | Gain curve from word timestamps | Sound On Sound, 15 to 20 ms attack and 600 to 700 ms release `[S]`, adapted |
| A5 | While the voice speaks, at most three sources play (voice, music, one effect) | Mix. **Hard** | Murch "Law of Two-and-a-Half" `[S]` |
| A6 | 4 to 8 designed effects per 45s, 3 big hits at most, never more than one effect per 2s over 10s | Effect list | Chion, Mickey-Mousing reads cheap when overused `[S]` |
| A7 | Every effect lands within 1 frame of its visual event and has a written reason tied to meaning | Effect list. **Hard** outside 2 frames | Chion "synchresis" `[S]`. Tolerance `[R]` |
| A8 | Music edits land on downbeats. At 30 fps and 120 BPM a beat is 15 frames and a bar 60 | Edit list | PremiumBeat `[S]` |
| A9 | The last 2s hold the track's real ending, never a fade of a sustained section | Envelope. **Hard** | PremiumBeat on capping tracks `[S]` |
| A10 | Scene changes and big reveals fall on beats, at least 70% of them | Timeline | `[R]` from PremiumBeat |
| A11 | Voice pace 160 to 185 words a minute. A long pause before the payoff line | Word timestamps | BBC R&D, 175 wpm rated about right `[S]` |
| A12 | One capitalized emphasis word per sentence in the TTS script at most. Style prompts stay short | Script | Google Gemini TTS docs, extra prompt text makes the voice drift `[S]` |
| A13 | Fresh track every film, no two films back to back on one track | Rotation log | Owner rule |

### 6.8 Captions and on-screen text

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| T1 | Captions match the voice word for word, run from the first word to the last, and appear within 2 frames of the first word | Alignment. **Hard** | Netflix timed text guide, FCC caption quality `[S]` |
| T2 | At most 20 characters a second, 2 lines, about 20 characters a line at 64 px, at least 0.5s per chunk | Caption file. **Hard** | Netflix `[S]`, adapted `[R]` |
| T3 | No line break splits a name, a number and its unit, or an article and its noun | Caption file | Netflix English guide `[S]` |
| T4 | All text inside x 120 to 900, y 240 to 1248 on a 1080x1920 frame. Captions bottom edge at or above y 1240 | Render. **Hard** | Meta Reels safe zone, bottom 35% `[S]`. TikTok margins third-party `[S, moderate]`. Composite `[R]` |
| T5 | Text at least 48 px. Captions 60 to 72 px. Key numbers 90 px or more. Contrast at least 4.5 to 1 | Render. **Hard** | WCAG G18 `[S]`. Sizes `[R]` |
| T6 | Captions stay quiet. On-screen labels are 1 to 4 words placed next to the thing they name. No text graphic over 6 words that repeats the voice | Render | Mayer redundancy. Yue, Bjork and Bjork 2013 `[S]` |
| T7 | A character holds still while new text appears | Timeline | Motion hierarchy `[S]` |

Why captions at all. Captions raised average view time 12% in Facebook's tests `[S Business Insider]`. Discovery Digital Networks saw 7.32% more views `[S nexttv]`. The often quoted "69% watch muted in public" figure could not be verified from its original survey, so it is not used as a reason here.

### 6.9 Ending and length

| # | Rule | Check | Basis |
| --- | --- | --- | --- |
| L1 | The last line is the payoff. Cut on it. No outro card, no "follow for more", no fade to black | Last 2s. **Hard** | MrBeast "Don't ever signal the end" `[S]`. Owner rule against "follow for" lines |
| L2 | The last frame connects to frame 0 (same object, same character, same framing, or a line that leads into the first) | Frames | Loop replays `[S B research, moderate]` |
| L3 | Default length 20 to 35s while the 3s hold is under 70%. 45 to 60s only for stories with a new fact every 4 to 5s, and only once the 3s hold reaches 70% | Runtime | Buffer, Kuaishou and WeChat data, LinkedIn 7 to 15s completion `[S]`. Thresholds `[R]` |
| L4 | LinkedIn and X cuts state the main point inside 5s | Platform cuts | LinkedIn video guidance `[S]` |

---

## 7. The slideshow detector

Critic B runs this on the plan in round 3, the animatic in round 5 and the final render in round 6. Items 1, 2, 4 and 9 are hard fails `[R]`.

| # | Sign of a slideshow | How to measure | Fix | Basis |
| --- | --- | --- | --- | --- |
| 1 | Visuals picked for the topic, not for the words over them | Does each shot name its words, and land within 0.5s of them? | Show what the sentence says, at that moment | Mayer, write to video `[S]` |
| 2 | A character on screen doing nothing the words describe | Any character whose only action is entering, sliding or idling | Give it the sentence's action, have it look at the subject, or cut it | Seductive details, Hooks `[S]` |
| 3 | Ambient motion only | More than 1 shot in 4 has only drift or zoom | Make the subject act inside the frame | Ken Burns `[S]` |
| 4 | Frozen shots | Cutting's motion index (1 minus the median correlation of frames two apart) near zero for over 1s | Rebuild with live motion, or name the hold | Cutting `[S]` |
| 5 | Every cut is a reset | Over half of cuts carry nothing and are not named topic turns | Match cut, cut on action, held anchor | School of Motion `[S]` |
| 6 | One transition everywhere | One type over 60% of cuts | Choose the transition by the relationship between shots | School of Motion `[S]` |
| 7 | Sound restarts with every scene | No J or L cuts at scene changes | Lead or carry the sound | Split edits `[S]` |
| 8 | No geography | No defined space, screen direction flips | Establish the space once, keep direction | Continuity editing, 180-degree rule `[S]` |
| 9 | Scenes are cards, not causes | Most beat links read "and then" | Rebreak the story | Tufte, Parker and Stone `[S]` |
| 10 | Text is the only thing changing | Caption words vs everything else that moves | Let pictures carry meaning, labels short | Mayer redundancy `[S]` |
| 11 | Uniform shot length | Low spread of shot lengths | Cut to the voice and the music | Murch, Eisenstein `[S]` |
| 12 | Neighbouring shots mean nothing together | The critic cannot state what a pair implies | Pair for contrast, cause or scale | Kuleshov `[S]` |
| 13 | Decoration competes with reading | Things move while text must be read | Fewer simultaneous changes | Motion design practice `[S]` |

---

## 8. The scoring rubric

The judge scores twice. Once on the scene plan and animatic (gate to final render), once on the final cut (gate to posting). Every item is yes or no, and every no cites a timestamp or plan field. Breaking a rubric into yes/no checklist items raised agreement between AI and human raters from 46.4% to 52.2% `[S Lin et al.]`. Notes backed by quoted evidence made judges more accurate (76% vs 54%) `[S Khan et al.]`.

### Hard fails

Any one blocks. H1, H2, H3, S2, P1, P2, P4, P7, C1, C2, C4, M1, A1, A2, A3, A5, A7, A9, T1, T2, T4, T5, L1, detector items 1, 2, 4 and 9, and any open fact flag.

### Scored items (100 points)

| Area | Points | Items, each yes or no |
| --- | --- | --- |
| Hook | 20 | Passes all four hook-test questions (8). Concrete noun in the hook line (3). Question answered at the named second (3). First visual change by 1.5s (3). Nothing off-hook in the first 3s (3) |
| Story | 15 | Every link BUT or THEREFORE (5). Stake line present (3). One new fact per sentence (3). Key idea chose among three metaphors (4) |
| Picture and words | 20 | Every shot adds something beyond its words (6). No line over 3s without a change (4). One signal per key word (3). Adjacent pairs carry meaning (4). Sound-off test passes with ease, not barely (3) |
| Characters | 15 | Every appearance has verb, objective and obstacle that make sense together (5). Entrances from E1 to E6 and fit their use (3). Recurring character used only for its job (3). Moving holds, one focal motion at a time (4) |
| Cuts and motion | 15 | Shot lengths vary, with one named payoff hold (4). At least half of cuts carry something (4). At most 1 in 4 shots ambient-only (4). J or L cuts at scene changes (3) |
| Sound | 10 | Effects 4 to 8 per 45s, each with a reason (4). Music edits on downbeats and a real ending (3). Voice pace 160 to 185 wpm with a pause before the payoff (3) |
| Ending | 5 | Loops to frame 0 (3). Length within L3 (2) |

**Bar to render and to post.** Zero hard fails and 85 points or more. `[R]` Start at 85 and raise it once the owner's ratings of past films show where good begins.

**Calibration.** `[R]` Before the first room runs, the judge scores the December 7th warehouse film and two Alaska films the owner liked. The warehouse film must fail (hard fails C1, C2, C4, P4, detector 2). If it doesn't, the judge's instructions are wrong.

---

## 9. Failure examples

### F1. The slide-in (our December 7th film)
- **Bad.** The inventory lead slides in from the left on the line "The robot's maker, Dane, calls hand counts slow and inconsistent." The voice never mentions an inventory lead.
- **Good.** The line is about hand counts, so show a hand count. A close insert of a clipboard tally being crossed out and redone while a stopwatch overlay runs. If a person is in the shot, the voice has named them first ("Counting by hand means someone on a lift with a clipboard") and their pose swaps to a squint on "inconsistent". `[Hooks, Mayer]`

### F2. Say robot, show robot
- **Bad.** "An onboard AI checks each against the records." A robot glows.
- **Good.** Two columns side by side, what the camera read and what the records say. On "checks", a scan line passes over both and one row turns amber. The picture shows what checking is. `[Tompkins, third effect]`

### F3. The "and then" slideshow
- **Bad.** "It reads racks. And it has lidar. And it makes a list. And it's 25 times faster." Four backdrops with a slow drift each.
- **Good.** "It reads every rack. But it still needs a human. Therefore the crew gets a list, a damaged pallet, an empty bin, a bad label." Each turn is a visual turn. The scan ends, the camera drops to a worker's tablet, three items land on the list one by one on their words. `[Parker and Stone]`

### F4. Late picture
- **Bad.** The voice says "flags anything off" at 24.1s. The flag animation starts at 25.9s as a new shot.
- **Good.** The amber flag pops on the word "flags" at 24.1s, with a soft tick sound on the same frame. `[Mayer, Chion]`

### F5. The scenic cold open
- **Bad.** Frames 0 to 2.5s are a painted Dallas skyline at dusk with a music swell. The voice starts "Expeditors runs a Dallas warehouse".
- **Good.** Frame 0 is the robot's mast already rising past rack tags, "38 FT" beside it, and the first words are about the height. `[H1, H3]`

### F6. Pose on a timer
- **Bad.** A character swaps from neutral to pointing at 55% of every shot, so the point lands on "and".
- **Good.** The character holds one pose with a moving hold through the whole sentence, because nothing new happened to them. The next character gets the only swap, on the stressed word. `[Hooks, C4]`

### F7. Everything at once
- **Bad.** On "twenty-five times more efficient" the camera zooms, a big number slams in, a character pops in and a whoosh plays, all on one frame.
- **Good.** The camera push starts on the sentence boundary. The "25x" lands on "twenty-five" with a single hit. The character's skeptical look comes on the next sentence, "It gives no baseline". `[C11, P6]`

### F8. The outro tax
- **Bad.** The payoff lands at 46s, then 3.6s of a pull-back with no new meaning and a question to the viewer.
- **Good.** End on the payoff picture, cut, and let the last frame match frame 0 (the mast at the top of the rack) so the replay reads as continuous. `[L1, L2]`

### F9. The beautiful irrelevant backdrop
- **Bad.** A gorgeous Hill Country sunset behind a story about warehouse software.
- **Good.** The backdrop places the sentence. The warehouse aisle for the robot, the shift office for the list. `[P4]`

### F10. Polished before checked
- **Bad.** The full render goes straight to the sound and picture check, which can only catch audio and frame problems, so story problems ship.
- **Good.** The animatic goes through the room first. Notes go back to the beat list and the scene plan, then the final render runs. `[Pixar, section 4]`

---

## 10. Worked example. The December 7th warehouse film, replanned

The facts below come only from that run's `vo_script.txt`. This shows the method, not a film to ship. A real run rewrites from the claims sheet, and the fact checker signs every line. The line marked "needs a source" is not in the December 7th claims and would need one.

**Proposition.** A 14-foot robot now counts a Dallas warehouse every day, and the one number its maker brags about has nothing behind it.

**Payoff frame.** The crew lead holding the robot's daily list, three flagged items lit, with the "25x" claim fading behind them.

**Hook question.** Who counts pallets 38 feet up?

**Beats.**

| Beat | Summary | Link |
| --- | --- | --- |
| b1 | Pallets stack 38 feet high and someone has to count them | THEREFORE |
| b2 | A robot does it now, steering around the crew | BUT |
| b3 | Its maker says hand counts were slow and inconsistent | THEREFORE |
| b4 | It reads every slot with cameras, lidar and radio tags, and checks them against the records | BUT |
| b5 | It still hands the crew a list. A damaged pallet, an empty bin, a bad label | BUT |
| b6 | The maker claims 25 times better, with no baseline or sample size | THEREFORE |
| b7 | What you can check is the daily list | (end) |

**Scene plan, short form.** Times assume a 32s cut at about 175 wpm.

| Time | Line | Shot and action | Character use | Carry and sound |
| --- | --- | --- | --- | --- |
| 0.0 to 1.6 | "Somebody has to count every pallet" | Close. Rack tags stacked to the top of frame, a tally mark appears on each, faster than a hand could | None. The racks are the subject | Music in at frame 0. Tally ticks on each mark |
| 1.6 to 3.0 | "thirty-eight feet up." | Crane up the rack to the top tag, "38 FT" lands beside it on "thirty-eight" | None | Camera motion carries up |
| 3.0 to 5.2 | "In Dallas, a robot does it now." | E3 cut on action. The robot's mast mid-rise, scanning the top tag | Robot is the protagonist, named in this line | Servo whir. Mast continues the upward motion |
| 5.2 to 7.6 | "Fourteen feet tall, steering around the crew." | Wide. Robot turns past a picker who steps aside | Picker reacts (eyeline up at the robot) on "around". E1, already walking | Geography established |
| 7.6 to 10.4 | "Its maker calls hand counts slow and inconsistent." | Insert. A clipboard tally crossed out and redone, a stopwatch overlay running | No character. The clipboard is the subject | Pencil scratch on "inconsistent" |
| 10.4 to 13.6 | "Cameras, lidar and radio tags read every slot," | Three fast inserts on the robot, each lights on its word (camera lens, lidar sweep, tag ping) | Robot | Three soft ticks, one per word. Shortest shots in the film |
| 13.6 to 16.6 | "and an onboard AI checks each one against the records." | Split frame. What it read and what the records say, a scan line passes, one row turns amber on "checks" | None | Rising tone under the scan |
| 16.6 to 18.4 | "But it still needs people." | Push in on the picker's face as she looks at her tablet | Picker, named by "people", reacts | Music drops out for one beat (re-engagement) |
| 18.4 to 22.6 | "The crew gets a list. A damaged pallet. An empty bin. A bad label." | Close on the tablet. Each item lands on its words, then cut to each in the rack (pallet, bin, label) | Picker's thumb taps each item | One tap per item. Music returns on the downbeat |
| 22.6 to 25.4 | "The maker says it made counting twenty-five times more efficient." | The "25x" slams onto a press-release page on "twenty-five" | None | One big hit, the only one |
| 25.4 to 28.6 | "It gives no baseline. No sample size." | The "25x" hangs with nothing under it. Two empty boxes labelled "baseline" and "sample" fail to fill | Picker glances at it, skeptical pose on "no" | A dry thud on each empty box |
| 28.6 to 32.0 | "What you can check is the list." | Payoff hold. The picker holds the tablet, three items lit, robot passing behind. Last frame frames the top tag, matching frame 0 | Picker holds, moving hold | Track's real ending on the last frame |

What changed from the December 7th cut.

- The protagonist is the robot, named in the first 5 seconds. The person on screen is "the crew", named by the voice before she acts, and she only reacts or acts on the list.
- No character enters by sliding. The picker is already walking (E1) when we first see her and carries across cuts.
- Every shot has one action tied to a stressed word.
- The process beat (cameras, lidar, tags) is told in inserts, like Dream Chase's treadle and needle.
- The doubt about the "25x" is shown as empty boxes, so muted viewers get it.
- The film is 32 seconds instead of 49.7, in line with L3.

---

## 11. How we know it worked

Pull TikTok, Instagram and YouTube retention for the first seven films made under this playbook per brand, and compare with the November 13th baseline. `[R]` Targets in order.

1. Still watching at 3 seconds of 65% or more on Texas (from 48%), and 75% or more on Alaska.
2. YouTube Shorts "viewed vs swiped away" of 70% or more. In Paddy Galloway's set of 5,400 Shorts, those under 60% rarely did well and the best sat at 70 to 90% `[S]`.
3. Average watch of 21% of runtime or more.
4. Instagram sends per reach rising. Mosseri names watch time, likes per reach and sends per reach as the three ranking signals, with sends weighing more for non-followers `[S]`.

Every retention dip steeper than its neighbours gets a named cause in the room's log, tied to a rule in this playbook, and a change in the next film. That is how the `[R]` thresholds get tuned.

---

## 12. What this playbook does not settle

- **The `[R]` thresholds are starting values.** No controlled study sets "a visual change every N seconds" for vertical video. Tune them against our own retention and the owner's ratings.
- **Kurzgesagt and Vox publish no formal multi-round review**, so the room borrows its structure from Pixar, TV newsrooms and the agent-debate research.
- **Several Harris and Catmull points come from summaries** (podcast summaries, Shortform, Fast Company) rather than the full talk or book. Those are marked moderate in the research files.
- **TikTok's safe-zone margins** come from a third-party measurement of TikTok's templates. Measure each platform's overlay once before trusting the composite box in T4.
- **The rig needs code changes before rules C4, C5 and the entrance list can pass.** The pose swap reads a fraction of the shot, not a word time, and the default entrance is a side slide. This playbook does not change code. It names what the code has to read (`accent_word_s`, `peak_s`, `entrance`) from the scene plan.
- **The Dream Chase read is one episode in full**, plus the earlier study's notes on seven others. The formula held across the Reaper episodes in that study (about 16 shots in 37 seconds, faces in close-up, one symbolic prop, the same cast).

---

## 13. Sources

Full quotes and context are in the five research files. Each file tags every claim as sourced or reasoning.

- `research/A-picture-and-narration.md`. Kurzgesagt, Vox, Johnny Harris, TED-Ed, Pixar's 22 rules, Parker and Stone, Mayer's principles, seductive details, TV news writing.
- `research/B-hook-pacing-retention.md`. TikTok, Instagram, YouTube, Meta and LinkedIn guidance and data. Cutting, Lang, Murch, MrBeast, Paddy Galloway, Buffer.
- `research/C-characters-and-motion.md`. Ed Hooks, Disney's principles, lip and gesture timing, Material, Apple and IBM motion, entrances, recurring characters.
- `research/D-sound-and-captions.md`. Loudness, ducking, Murch, Chion, music editing, TTS, captions, safe zones.
- `research/E-rooms-and-slideshow.md`. Pixar Braintrust, writers' rooms, newsrooms, LLM debate and judging research, Ken Burns, continuity editing, the slideshow detector.

Key primary sources.

- Kurzgesagt process. https://kurzgesagt.org/youtube/
- Mayer, research-based principles for multimedia instruction. https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf
- Seductive details. https://en.wikipedia.org/wiki/Seductive_details
- Ed Hooks, acting vs moving illustrations. https://www.awn.com/blog/acting-vs-moving-illustrations
- Writing a TV news package. https://uen.pressbooks.pub/writingforelectronicmedia/chapter/pkg/
- Al Tompkins on words and pictures. https://poynter.org/?p=979790
- Parker and Stone, NYU. https://thebitterscriptreader.blogspot.com/2011/10/and-then-problem-as-explained-by-south.html
- Pixar's 22 rules. https://gizmodo.com/the-22-rules-of-storytelling-according-to-pixar-5916970
- Pixar Incredibles 2 editorial. https://blog.frame.io/2018/06/18/making-incredibles-2/
- Inside the Braintrust. https://stvp.stanford.edu/wp-content/uploads/sites/3/2024/09/inside-the-braintrust-transcript.pdf
- Pixar story reels. https://www.bu.edu/today/2016/from-sketch-to-screen/
- TikTok Creative Codes. https://ads.tiktok.com/business/library/TikTok_CreativeCodes_May2023.pdf
- TikTok auction ads creative tips. https://ads.tiktok.com/business/library/Auction_Ads_Creative_Tips.pdf
- Instagram retention insights. https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/
- Instagram ranking signals, Mosseri. https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/
- YouTube engaged views. https://support.google.com/youtube/answer/12220281?hl=en
- Buffer TikTok length data. https://buffer.com/resources/longer-tiktoks-get-more-views-data/
- Cutting, Attention and the evolution of Hollywood film. https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803
- Lang, edits and memory. https://scholars.cityu.edu.hk/en/publications/the-effects-of-edits-on-arousal-attention-and-memory-for-televisi/
- Murch's Rule of Six. https://cloud.wikis.utexas.edu/wiki/spaces/rtf318/pages/80022510/Murch+s+Rule+of+Six
- MrBeast production guide. https://www.alexanderjarvis.com/memo-how-to-succeed-in-mrbeast-production/
- Paddy Galloway on Shorts. https://threadreaderapp.com/thread/1646898356419981315.html
- Material 3 motion. https://m3.material.io/styles/motion/overview
- Torcoli et al. 2019, dialogue and music levels. https://salford-repository.worktribe.com/OutputFile/1489990
- Sound On Sound, ducking. https://www.soundonsound.com/techniques/duck-tales
- Murch, Dense Clarity, Clear Density. https://rompus-public.pages.dev/portfolio/dense_clarity_by_walter_murch.pdf
- Chion on synchresis. https://filmsound.org/chion/sync.htm
- PremiumBeat, ending tracks. https://www.premiumbeat.com/blog/cap-your-music-tracks-for-a-smooth-ending/
- Netflix timed text style guide. https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide
- Meta Reels ads safe zone. https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads
- Gemini speech generation. https://ai.google.dev/gemini-api/docs/speech-generation
- Du et al., multiagent debate. https://arxiv.org/pdf/2305.14325
- Liang et al., divergent thinking in debate. https://arxiv.org/html/2305.19118v4
- Zheng et al., judging LLM-as-a-judge. https://arxiv.org/html/2306.05685v4
- Panickssery et al., self-preference. https://www.arxiv.org/abs/2404.13076
- Checklist rubrics. https://arxiv.org/abs/2410.03608
- Khan et al., debate with evidence. https://arxiv.org/html/2402.06782v4
- Nemeth on devil's advocates. https://behavioralscientist.org/stop-playing-devils-advocate-and-other-advice-for-better-decision-making/
- Ken Burns on motion. https://www.poynter.org/news/meaning-motion-ken-burns-and-his-effect
- Recurring characters, System1. https://advertisingweek.com

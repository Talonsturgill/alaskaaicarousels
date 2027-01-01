# ALASKA.AI — VELOCITY LANE (THREE FRESH POSTS A DAY, INSIDE THE NIGHTLY RUN)

## Why this exists (owner, December 5th and 6th, 2026)

On December 5th the owner approved two rounds of one-off posts (AIDEA and STAK, then Kiska and
Mat-Su) and loved them ("let's just run it back"). Their words on format: "I don't know if, like,
the slideshow is really the way to go... you could just make, like, a really good video or just
really good, like, artwork... your call." On December 6th: "great may as well have an automation
that puts 3 posts per day on each brand, ur good at it". This lane is that automation for Alaska
AI. Texas runs its own, in its own repositories, and this lane never touches them.

It is fully autonomous with no review step (owner, November 30th: "There's no human in the loop
here"). It runs inside the nightly Alaska AI Docket routine as PHASE 4.6 of
`prompts/routine_instructions.md`, right after selection and before the film (owner, December 9th,
2026, asked whether the three should run before the film each night: "Yes, move it"), so it reuses
the run's research, credentials and token budget while the run has the most time left. PHASE 4.6
runs it in its own worktree off main and lists the few differences that brings. PHASE 13.6 is the
backstop and runs it again only for an edition still missing. From December 10th, 2026 the Alaska Velocity routine runs this lane first, on its own, through
`prompts/velocity_standalone_routine.md` (owner: "Build them"), so PHASE 4.6 finds the night's three
recorded and goes on to the deck. PHASE 4.6 and 13.6 still make any edition that routine left missing. The posts land in the
next Alaska day's three velocity windows, so the run makes all three at night and they go out
morning, midday and late afternoon.

`scripts/velocity.py` holds the guarantees: edition ids, what is already told, the copy rules, the
live X count and the ledger. A refusal from it is a fix-and-retry, never a reason to edit it.

## NO EXIT FROM THE LOOP (owner, December 9th, 2026)

"I've told you a million times that it is a requirement to put up three quality posts per day. And
you keep on finding like an exit from the loop that does not include getting the job done." A night
is done only when three quality velocity editions are live, or scheduled with a job id for their
day, on every Alaska platform, and recorded with `velocity.py record`. Holding, skipping, logging a
cause and posting zero are never an end state. `scripts/wrap_run.py` refuses (exit 4) every night
with fewer than three recorded, whatever `velocity.py log` says, and `velocity.py owed` exits 1 while
any edition is missing. A cause in the log is a record of what was tried and nothing more.

THE FALLBACK LADDER. Whenever anything fails on an edition, run
`python3 scripts/velocity.py ladder --edition <id> --event <what failed> --detail "<the gate and its words>"`
(add `--platform <p>` for a cap) and do the step it prints. It remembers the edition's earlier events
in `out/velocity/<edition>/ladder.json`.

| what failed | the next step |
|---|---|
| a gate refuses the film, any time (room, preflight, sound, motion, AI tells, a caption gate on the Reel) | fix exactly what it refused and rebuild, then run the same gate again. Never a photo post: the room's three-round cap and three-hour deadline release the best cut, and the AI tells review records its open items at its second round |
| the Gemini budget is spent (`reel_voice`, `video_kit.py prep` or `deck_reel.py` exits 5) | `budget_spent`: keep the locked lines (their takes are cached and free) and fix the picture. Never a photo post |
| the Gemini voice fails (HTTP 402 or 403, no key) | post the story as a photo post, `"fallback": "no_voice"` |
| the film does not render, or the engine or video kit does not build | rebuild (reinstall the kit, stills first, `--concurrency 2`), twice; a third break posts the photo post, `"fallback": "render_failed"` |
| a real platform cap (X budget, YouTube daily limit, Instagram quota) | that platform's copy moves to its next paced slot with `"not_before"` from `velocity.py x-room` (X) or `velocity.py defer` (the rest). It is never dropped and the other platforms post on time |
| the story fails a fact, freshness or repeat check | replace the story with the next verified candidate for the same edition |
| a gate refuses the photo post's copy or image | fix what it named and post. The photo post is the bottom rung and has no exit |

THE PHOTO POST. One strong image drawn for the story (a coded map when it shows places, every place
plotted from `assets/geo/ak-gazetteer.json` through `scripts/geo_check.py`, never painted) and a full
caption written for each platform, format `"art"` with the fallback named in `post.json` and in every
photos manifest, where the helper takes it (`upload_post_rest.py` `VELOCITY_FALLBACKS`). A still photo
post is not a video, so the voice rule does not apply to it. It is not a lesser post either: on
December 7th a plain photo post about the Cook Inlet power link reached 25,177 on Facebook, the best
post of that week. YouTube takes video only and is the one platform it skips. It still passes the AI
tells review, the caption gate and the read-back.

An outage of the publishing route itself (Upload-Post down after real retries) is the one failure no
rung fixes from inside the run. Try the MCP route through the publish guard, retry with backoff, and
keep working inside the turn while the wrap refuses. Never end the run on exit 4.

## THE VIDEO IS THE JOB, AND THE BUDGET IS REAL (owner, December 10th, 2026)

After the first standalone night ended with three stills and 96 paid Gemini takes: "the purpose of this
automation is to make a damn video ... The definition of done is amazing videos, nothing less", "96 Gemini
calls sounds crazy for one automation", and "there is no excuse for failure ... The most important thing
is outputting a video and not wasting my money ... no runaway loops ... Exiting the loops without success
is not an option." What that means in code, so plan for it from the first step:

- **Read `knowledge/VELOCITY_FILM_CRAFT.md` before the beats.** It lists every point the judges took that
  night and the first-draft move that wins it. Each film is made by a `velocity-producer` agent.
- **The Gemini budget** is 18 paid takes a post and 60 a run (`scripts/reel_voice.py`). Cached takes are
  free. The fact-checker signs narration.json before the first take (the room refuses an unsigned velocity
  script), lines run 13 to 18 words so Sulafat reads them at pace, and the voice is paid for once. A spent
  budget exits 5 and keeps the locked voice; it never stops the film.
- **The room** (`scripts/director_room.py`): three review rounds of the cut and three hours a film,
  then the best work is released and posts. `revoice` takes accepted word changes back to the voice without spending a
  judge round (twice at most, only when the budget can pay). A changed plan gets a new animatic inside
  the room. The animatic must clear `scripts/film_preflight.py` (92 on what a machine can measure) and
  the motion check before the room moves to render, three tries, then the room takes it as it stands.
- **The kit now does what the rubric asks**: plan `sound` effects are mixed (`scripts/sfx_kit.py`), the
  track is picked at plan time and the cuts snap to its beats (`video_kit.py music`), and the payoff line
  takes its pause (narration.json `pause_before_s`). The track is cut to the story in code
  (`deck_reel.beat_cut`): the film opens on a beat with the track already in, the track's drop lands
  on the plan's `hook_answered_at_s`, and the last bars hold under the end credit. Set
  `hook_answered_at_s` before `video_kit.py music` runs, since the cut is chosen there.
- **Who runs the room**: a producer agent can't start agents. The orchestrator (the routine's own
  session) runs each film in two producers and two kinds of look (owner, December 17th, 2026: the
  redesign that cut the 30 producers of December 16th). Start a **script** `velocity-producer`
  (brief, beats, narration, lint), run the fact-checker on its narration, then start one **build**
  `velocity-producer` that voices, plans, previews, renders, voices the cut and runs `cut` without a
  score. **A velocity animatic gets no room look** (owner, December 17th, 2026: "Skip it"): it still
  clears the preflight and the motion check, and the room moves straight to render. The judge's first
  look is the finished cut, and in that same look it scores the cut and writes `film_review.json`
  (THE AI TELLS), so a velocity film has no separate pixel-critic pass. Submit the judge's files. A
  failing cut gets a **fix** `velocity-producer` with the judge's failing items, and the judge looks
  again, three rounds at most. Each producer is briefed with the edition, its stage and the last
  producer's `handoff.md`. Never resume a producer or a judge with SendMessage, and run the three
  films' looks as parallel foreground Agent calls (THE COST OF A RUN at the top of
  `prompts/routine_instructions.md`). **A velocity film has no critic panel** (owner, December 17th,
  2026, picking "Judge alone"): never start naive-viewer, critic-swipe, critic-craft, pixel-critic or
  a room-moderator for a velocity film, and `director_room.py` refuses their notes. Every look is the
  fact-checker on the script and the judge on the cut, and the judge's failing items are the fix list.
  When a fact-check debate is needed and the fact-checker flags nothing, submit it yourself
  (`"director": "director"`, an empty `merged`, a decision_log line saying no fact flags) and start no producer for it. Each film gets two judge looks at its cut even
  once review reaches ten percent of the run; its three-hour deadline still releases the best work. The
  producer never writes a reviewer's or the judge's file, and a hook refuses it.
- `tests/test_velocity_no_exit.py` simulates 512 combinations of bad luck (judges and cuts that always
  fail, a preflight that never passes, a spent budget, a passed deadline, notes that want a new voice,
  slow takes, a static animatic) and every one ends in a film the upload helper accepts.

## VIDEO FIRST, EVERY PLATFORM (owner, December 8th, 2026)

"I want, like, video first... here and there is okay." Every velocity post is the voiced
illustrated film unless the voice or the render truly failed or a gate refused it twice: still art
takes `"fallback": "no_voice"`, `"render_failed"` or `"gate_refused"` in the ledger row and its
manifests (THE FALLBACK LADDER above), and `velocity.py record`
refuses a second still in any five velocity posts (`scripts/format_mix.py`). And "No post should
ever. skip platforms": `velocity.py record` refuses a post that is not queued on all ten Alaska
platforms (still art on a fallback may skip YouTube only). Before the Wrap, run
`python3 scripts/platform_coverage.py edition --edition <id>` for each edition and queue whatever
it names. See VIDEO FIRST AND EVERY PLATFORM at the top of `prompts/routine_instructions.md`.

## THE DIRECTOR'S ROOM AND THE EDIT LOOP (owner, December 8th, 2026)

"actual... producers and directors room where it actually gets planned out. Step by step, scene by
scene, and actually critiqued." "I need a bullshit slideshow to never be made. I just want it made
correctly from the get go." "you need to create editing loops. If something fails, it just needs to
get improved until it passes." Every velocity film goes through `scripts/director_room.py` with the
room's agents (`director`, `fact-checker` and `video-judge`; a velocity film has no critic panel,
owner December 17th, 2026), against `knowledge/VIDEO_PLAYBOOK.md`, as THE DIRECTOR'S ROOM AND
THE EDIT LOOP at the top of `prompts/routine_instructions.md` says. Init the room as soon as the
story's claims are in, lock the voice before planning a shot, render only after `approved` exits 0,
and run `cut` until the cut passes or the round cap releases the best cut (`released_at_cap`, the file
named under `released`): three rounds or three hours for a velocity film (owner, December 10th), five for
the nightly lanes (December 9th). The helper refuses a video with neither
for its SHA-256. One room per film, each film its own, never one room for three.
On a velocity edition the edit loop runs inside THE FALLBACK LADDER: a failing cut is fixed and cut
again until it passes or the cap releases the best cut, so the night never ends short and never ends
on a still because a reviewer said no (owner, December 10th, 2026).

## THE BAR (owner, December 7th, 2026)

His words on the call, after the three catch-up posts of that afternoon: "I want every single post
that you do, I don't care if it's big or small... it has to be just brilliantly polished, it can't
just be slop." On how the velocity posts looked: "very like slideshowy, instead of like
illustrative", while the daily film "is like pure illustration of like the actual story". On doing
several at once: "when I give you tasks that include doing multiple posts... your quality drops
like 50%." And on LinkedIn, after a reader commented that people cover data centers "without just
doing AI videos": "if you make videos that just have like AI tells and you don't go the extra mile
for quality, people will fall back on saying, oh, this is AI slop... I'm namely focused on LinkedIn
because that's our hero platform."

So every velocity post gets the depth of a single hero post, and three in a night never means a
third of the care each.

- **Review under ten percent**: before any review round past a film's first look (another cut judge
  look), run `python3 scripts/run_cost.py
  review-room`. "AT CAP" means the best cut ships now; `director_room.py` already releases it on the
  next score. A post is never skipped for it.
- **One agent per post.** Each story gets its own art agent (the film or the art) and its own copy
  agent (every platform's caption), started for that story alone and briefed with its claims.json,
  this section and THE AI TELLS below. The three stories run side by side, never one agent making
  all three. Record both agents' ids in `post.json` as `made_by`.
- **LinkedIn first.** The LinkedIn caption is a reported post, at least 800 characters in three or
  more paragraphs: the number, what it means for Alaska, who decides and when, the AI element, and
  the next date. `velocity.py copy-check` refuses less, and refuses one caption pasted on two
  platforms.
- **Facts checked by research, not memory.** Every number, name and date on screen, in the voice and
  in every caption is in claims.json with its source text (Phase 2). The art agent and copy agent
  read claims.json, never each other's drafts, so a slip in one never spreads.
- **Read back every copy.** After a publish or a schedule, read each platform's caption back from
  the provider (PHASE 13.8 `caption_audit.py run` for helper posts, `get_media` and
  `python3 scripts/mcp_publish_guard.py readback <platform> <file>` for anything sent another way)
  and record `"readback": {"<platform>": "ok"}` for every platform. `velocity.py record` refuses a
  post without it.

### THE AI TELLS

What makes a reader say "AI video". The film or art is reviewed for each one on its rendered frames
by a reviewer that did not make it (for a film, the `video-judge` in the same look that scores the
cut, owner December 17th, 2026; for still art, a `pixel-critic`), and the review is saved as
`out/velocity/<edition>/film_review.json`, `{"checks": {"<name>": "pass" | "fail", ...}, "notes"}`.
A fail is a work order: fix the scene and review again. `velocity.py record` refuses anything but a
pass on every one (`n/a` only for the three motion and voice checks on still art). The names and
their test are `AI_TELLS` in `scripts/velocity.py`:

- `story_specific`: every scene draws this story's own place, thing, document or number, never a
  stand-in that could front any story (a server rack for every data center story is the classic).
- `no_slideshow`: every scene is staged motion with a purpose. No still held under a pan or zoom, no
  text card read aloud.
- `clean_lettering`: every letter is real, spelled right, readable at phone size, never mirrored or
  warped, and never an invented logo or sign.
- `no_generic_people`: a person on screen is drawn for this story with a job to do, never a stock or
  uncanny face, hand or crowd.
- `true_geography`: maps, places, distances and directions match the claims. Every labeled place
  is plotted from `assets/geo/ak-gazetteer.json` (USGS GNIS) through the map's projection
  (`geo_check.py plot`, `AKGeo.place`, a kit pin's `place`), and `post.json`'s `map` carries the
  declaration the record checks. Never ask an image model for a map: the paid guard refuses it.
- `numbers_match`: every on-screen number matches the narration and claims.json.
- `voice_natural`: every name in the narrator's `heard` list is said right and the read sounds like
  a person.
- `captions_earned`: the words on screen add to the voice, never the narration pasted in blocks.
- `linkedin_frame`: the LinkedIn square was checked at feed size and its first frame reads as a
  still.
- `polish`: a stranger scrolling LinkedIn would stop, would not call it AI slop, and it stands beside
  the brand's daily film.

## THE STORY MATTERS (owner, December 9th, 2026)

"make that part of the requirement... the story matters. It's relevance matters. Timing matters."
Each velocity post is a story that matters to people in Alaska now, and that is weighed above
novelty. It touches at least one of their money, their power and energy bills, their jobs, their
schools, their land, their fish and resources, or a local fight they are in (`STAKES` in
`scripts/velocity.py`). Its primary source is dated inside the five day window. It lands on every
platform while Alaskans are online (5 AM to 9 PM Alaska time). The analytics say why: the Alaska
governor story drew 48 views in all and Kodiak 57, abstract policy with no stated local stake,
while a plain photo post on the Cook Inlet power link, about what Alaskans pay for power, reached
25,177 on Facebook on December 7th, the best post of that week. So a low beat lift never steers
the pick away from a local-stakes story: the December 6th scorecard's energy and data centers 0.36
and government policy 0.30 describe stories told without a stake, and `scripts/beat_weight.py`
does not count a low beat against a candidate that names its stakes.

`velocity.py record` refuses a post from December 10th on without all four:
- `"stakes"`: one or more of `money`, `power`, `jobs`, `schools`, `land`, `fish_and_resources`,
  `local_fight`.
- `"who"`: one plain sentence, 40 to 240 characters, on who in Alaska is affected and how, naming
  Alaska, Alaskans or an Alaska place ("Kenai Peninsula and Anchorage households on Chugach and HEA
  pay more for power when Cook Inlet gas runs short.").
- `"source_date"`: the primary source's date, within 5 days of the edition's Alaska date.
- `"lands"`: `{"<platform>": "<UTC time scheduled or posted>"}` for every platform, each inside
  the online hours. The helper's velocity windows all are, and a copy moved for a cap lands inside
  them too (`velocity.py x-room` and `defer`).

## The rules that make this lane safe to run alone

1. **Fresh and Alaska AI.** Each post is a real, recent Alaska story with an AI element (AI built,
   bought, regulated, powered, studied or used in Alaska, or a national AI move with a concrete
   Alaska consequence). Nothing tonight's deck, the day's film, the agency lane or any velocity
   post already told. `velocity.py check`, `dedupe_check.py` and `story_guard.py check` all have to
   pass (SEVEN DAY STORY RULE, owner, December 7th, 2026: no story or topic again within 7 days on
   the same platform, unless a major new development, recorded with `story_guard.py override`).
   The rule is per platform (owner, December 8th, 2026): `story_guard.py check` prints the platforms
   still clear, and a PARTIAL story posts only on those.
2. **Three different stories.** Never two posts on one story, one agency, one company or one
   place on the same day. Spread the beats.
3. **Every fact verified.** Every number, name and date in every caption, slide, frame and spoken
   line is a claim with its source and verbatim text, checked by `claims_check.py`. A story that
   can't be verified is dropped, never softened into a guess.
4. **An illustrated film per story (owner, December 7th, 2026).** Each post is a narrated film
   drawn for its own story in the house engine of the daily film, never slides, never text cards
   and never a still held under a pan. Still art only when a film truly would not serve the story,
   with the reason written down, and then it is illustrated art. See THE BAR below.
5. **Every video has the Gemini voice** (THE VOICE in the daily routine) and a MacLeod track picked
   by `scripts/music_log.py` through `deck_reel.py --lane velocity`, so no two posts in a row share a
   track. Pinterest carries no music, ever (owner, December 3rd).
6. **Copy written for each platform.** Never one caption pasted ten times. The owner's writing
   rules hold for every word: no em dashes, colons or semicolons, about 10 percent fewer commas than
   feels natural, never the word "pattern", never "it's not X, it's Y", and never a follow,
   subscribe or "a new story every day" line ("That makes our publication just seem like an
   automation", December 3rd).
7. **Three every night, enforced in code (owner, December 6th and 7th, 2026).** On December 7th
   the run logged "none, no story cleared the bar" after one thin search pass, and the owner caught
   Alaska posting less than Texas that afternoon. A judgment that a story is weak, thin or not
   strong enough is a self-made limit and never a reason to make fewer than three.
   `velocity.py log` refuses `published` until all three editions are recorded, and records `none`
   or `partial` only with a named cause from `CAUSES` in `scripts/velocity.py`. That record is never
   a pass (owner, December 9th, 2026): `velocity.py owed` exits 1 while any edition is missing, and
   `scripts/wrap_run.py` refuses the night (exit 4) until three are recorded. Every failure goes
   down THE FALLBACK LADDER instead. The quality floor is the facts, never the size of the story:
   every claim verified, a real Alaska AI element, and fresh under the five day and seven day rules
   below.
8. **No repeats inside seven days (owner, December 7th, 2026).** His words on the call: "We should
   not be covering the same story two days in a row ever. I mean, we shouldn't even talk about the
   same thing in a week" and "unless something is massive, like there's not even a, really a
   reason we should be hitting it multiple times... that's just lazy publication." No velocity post
   touches a story or topic any Alaska AI post (deck, film, roundup, agency, velocity, one-off) told
   in the last seven days, unless a major new development happened since (a vote taken, a deal
   signed, a ruling, a new number that changes the story). A follow-up of a smaller step waits.
   `velocity.py check`, `dedupe_check.py` and `story_guard.py check` run on every candidate (see
   Phase 1), and `upload_post_rest.py upload` checks again and refuses a repeat.
9. **Real limits only.** The X cap of 10 posts in a rolling 24 hours is the only cap. Count it live
   with `velocity.py x-room` every time. Never invent a limit, never hold a post on a guess (owner,
   December 5th: "create an outstanding rule to not create limits for yourself").

- VOICE MODE (owner, December 6th, 2026). Before writing copy, run
  `python3 scripts/voice_mode.py pick --edition <this post's edition id>` (add `--somber` for a
  death, disaster or safety story). When it says `voice: true`, write the copy for the platforms it
  lists in the voice described under VOICE MODE AND COMMENT PLAYBOOK in
  `prompts/routine_instructions.md`, loosest on X, never on LinkedIn or Pinterest. In any voice,
  never say or hint how big the newsroom is or how the work gets done, never play the brand down,
  and never use slang. The helper refuses copy that does.

## Phase 0 — Plan (about 2 minutes)

1. `git fetch origin main && git checkout -B main origin/main` (skip this inside PHASE 4.6's
   worktree, which is already a fresh copy of main), then
   `python3 scripts/velocity.py plan`. Each edition is `<Alaska date>-velocity-<n>`. Make every
   edition with `"make": true`, which is every one not yet recorded. A recorded edition is done. An
   edition with `would_post_now` means the run reached the Alaska daytime and its windows passed:
   it is still made and posts now, and the helper's human pace holds each platform 20 minutes
   (YouTube 120) from the last post there, so three never stack. It is never skipped (owner,
   December 9th, 2026). `python3 scripts/velocity.py owed --date <run date>` shows what tonight owes
   (without `--date` it reads the Alaska date of the clock, the next night once Alaska passes midnight).
2. `python3 scripts/upload_post_rest.py connected --repository Talonsturgill/alaskaaicarousels`
   and save it to `out/velocity/connected.json`.
3. `python3 scripts/velocity.py brief --days 21 > out/velocity/told.json` and
   `python3 scripts/dedupe_check.py --scout-brief --date <Alaska date> > out/velocity/told_deck.txt`.

## Phase 1 — One research pass for all three (about 15 minutes)

Read `prompts/VELOCITY_QUEUE.md` first. Entries queued for this run's Alaska date were approved
by the owner and are made first, each still through every check below.

The pool comes first from what this run already found, then from the publication's own trackers,
then from a fresh sweep. Keep going until three stories hold up. There is no search budget for
this lane beyond what three verified stories take.

THE FIVE DAY RULE (owner, December 6th, 2026) holds here exactly as in the daily routine's Phase 2
and Phase 4. Each velocity post is its own lead, so its story's primary event, the dated action at
its primary source (a filing, a vote, a release, a payment, a launch, a publication), falls within
5 days of the Alaska date. A runner-up the deck set aside, a tracker lead or a story the site told
before qualifies only through a new dated action inside those 5 days, and then that action is the
primary event. A repost date, an aggregator's date or a summary date never counts.

- Tonight's selection.md (Runner-up and Considered and set aside) and the run's merged scout
  findings: in PHASE 4.6 `$RUN/out/<date>/selection.md` and `$RUN/out/<date>/scouts/`, in the
  PHASE 13.6 backstop `runs/<Alaska date>/selection.md`. Tonight's deck lead is told and is never a
  velocity story. Most set-aside stories were dropped for the deck's needs (visual
  depth, an update too soon), not because they were not news. A story set aside for "no AI
  element" stays out.
- `python3 scripts/coverage.py leads` for tracker leads nobody told yet, and the agency lane's
  `passed` entries are out.
- The trackers this routine refreshes every day, each a source of dated actions inside five days:
  `ledger/agency_watch.json` (state and borough notices, RFPs, awards and Checkbook Alaska payments
  with an AI element, each with its own date), `ledger/bills.json` (AI bills and their latest
  action), `ledger/gaswatch.jsonl` (Cook Inlet gas and the data center power story) and the
  agency story lane's shortlist. A payment, a notice, an award or a bill action dated in the
  window is a story.
- The state's own civic calendar, every run (owner, December 7th, 2026, after the run missed the
  governor's swearing-in: "That's definitely worthy of a third story"). Read the governor's
  newsroom (gov.alaska.gov/newsroom), the Legislature's press releases and the front pages of
  Alaska Public Media, KTOO, the Alaska Beacon, the Juneau Independent and Alaska's News Source for
  the last 72 hours. A major statewide event (an inauguration, a session opening, the governor's
  budget, an election certified, a disaster declaration, a new commissioner, a first-day order)
  is a candidate whenever it has a sourced AI angle: a stated position on AI, data centers, power
  for compute, state IT or broadband, an order or a budget line. Say in the copy which part is a
  stated position and which is context. An event with no sourced AI angle stays out.
- National and global AI moves with a concrete Alaska consequence count (a federal rule, a
  contract, a model or product release that an Alaska agency, school, hospital, utility, fishery
  or Native corporation uses or must answer to). The Alaska consequence is the angle, sourced.
- Then one fresh sweep for the last 72 hours: first WebFetch every feed that
  `python3 scripts/freshness_gate.py feeds` prints (maritime and science first, they earn the most
  views), then WebSearch as many times as three verified stories take, then WebFetch against the URLs in
  hand (the daily routine's search budget note explains why). Use
  `python3 scripts/fetch_pdf_text.py <url>` for PDFs. Good routes beyond the feeds: Must Read
  Alaska, Fairbanks Daily News-Miner, state and borough press releases, USGS and NOAA Alaska pages,
  the Coast Guard Arctic District newsroom, the Alaska delegation's releases. ADN and Alaska Public
  Media refuse a fetch (config/sources.yaml), so read the primary source their story names.

Rank by (1) what it means for people in Alaska now, named as its stakes (THE STORY MATTERS above:
their money, power and energy bills, jobs, schools, land, fish and resources, or a local fight),
(2) timing, how fresh the primary source is and whether a date is still ahead, (3) how well it can
look and sound, and (4) would an Alaskan send it to a coworker. Novelty comes after all four: a new
kind of AI with no local stake loses to a story about what Alaskans pay. Then weigh the beat (owner,
December 6th, 2026). Score the finalists 0 to 10 on those four, write them to
`out/velocity/candidates.json` in the shape the daily routine's PHASE 4 BEAT WEIGHT gives (`id`,
`headline`, `summary` with the lead number, `editorial`, `verified`, `number`, `date_ahead`) plus
`stakes`, `who` and `source_date`, and run
`python3 scripts/beat_weight.py rank --file out/velocity/candidates.json --today <Alaska date> --velocity`.
It reads each beat's lift from `ledger/views/scorecard.json` at run time and moves a candidate at
most one point, so maritime and science stories win close calls, an unverified lead fact never
leads, and straight government policy leads only with a concrete number or a date still ahead.
Named stakes add 1.5 points and a low beat lift never counts against them, so an energy story
about Alaskans' power bills is never pushed down by the energy beat's 0.36. With `--velocity` a
candidate with no stakes or a source older than five days is never ranked to lead.
Take its order unless the dedupe checks below drop one. For each of the top candidates run
`python3 scripts/velocity.py check --entities "<names>" --keywords "<terms>" --sources "<urls>"`
and `python3 scripts/dedupe_check.py --entities "<names>" --keywords "<terms>" --desc "<one line>"`
and `python3 scripts/story_guard.py check --headline "<headline>" --text "<two lines with the lead fact>" --entities "<names>" --keywords "<terms>" --sources "<primary urls>"`.
Any of them flagging a repeat drops it, unless a major new development happened since (rule 8), in
which case the angle is the development and the copy says so, and the development is recorded with
`python3 scripts/story_guard.py override --edition <edition id> --date <YYYY-MM-DD> --url <primary https source> --what "<the development>" --why "<why it is major>"`
before anything publishes, or the publish step refuses it. Pick one story per
edition to make, three in all. When fewer than three hold up, go back to the trackers and the
sweep for more. Never pad with an unverified or stale story, and never stop short because a
verified one feels small.

Write `out/velocity/<edition>/pick.md`: the story in two lines, its stakes and the one sentence
on who in Alaska is affected and how, why it wins, primary source and its date, format choice and
why, and a `Chain:` line that tells the story as one chain of causes, its clauses joined by BUT,
THEREFORE or AND THEN (the room's own links). Run `python3 scripts/velocity.py pick-check
out/velocity/<edition>/pick.md` and pick again or re-angle on exit 1: a story told as a list of
five parallel things fails the judge's D9 whatever the join words, and the fact-checker refuses
every But or So put in to join items the source lists separately (December 31st, velocity-3).
Then write `out/velocity/<edition>/candidates.json` in the daily routine's
Phase 4 shape with that story as the one `lead` (its `primary_event` kind, date, url and what) and
run `python3 scripts/freshness_gate.py candidates --date <Alaska date> --file
out/velocity/<edition>/candidates.json --write out/velocity/<edition>/freshness.json`. Exit 0 is the
only way into Phase 2. Exit 1 means the story is stale: pick another. Never pad with a stale story.

## Phase 2 — Claims (fast, per story)

Spawn one `fact-checker` per story in parallel with only that story's sources. Persist its JSON
to `out/velocity/<edition>/claims.json` and run
`python3 scripts/claims_check.py --file out/velocity/<edition>/claims.json` until it exits 0.
Read the primary source yourself for the lead fact. A claim the source doesn't carry word for
word comes out of every caption, frame and spoken line.

## Phase 3 — Make it (per story)

Look at `ledger/views/scorecard.json` first (PHASE 3.7): among choices that pass every rule, lean
toward the length and format that win on each platform. A tie-break only. The first line is
number first on every post (owner, December 6th, 2026). A hard number from the claims in its
first six words on Facebook, Instagram, TikTok, X, Threads, LinkedIn and Bluesky, never a question,
and the Reel's first spoken line opens with it too. Instagram's caption is at most 55 words.
Pinterest titles stay keyword first. No post calls Alaska AI the best, the only or number one.
The helper refuses each of these, so write them right the first time.

**The film (every story, unless still art is truly better).** Made the way the daily film is made,
in the house Remotion engine of `Talonsturgill/alaska-ai-weekly` (`video-engine/`, its 102
drawing modules in `video-engine/src/lib`: characters with faces, Alaska maps, animals, vehicles,
camera moves, captions). Read `prompts/dispatch_routine.md` there for the drawing standard (every
narration line gets a drawing spec of "this thing does this action, with this emotion and this
label"; no plain scenery backgrounds, no flat fills). That repository is reference only (CLAUDE.md,
Scope guard), so the engine is cloned READ ONLY into this run's scratch and never written back:

1. Once a night: `git clone --depth 1 https://github.com/Talonsturgill/alaska-ai-weekly out/velocity/engine`,
   then in `out/velocity/engine/video-engine` run `npm ci` and, when `/opt/pw-browsers` is absent,
   `npx remotion browser ensure`. Never touch its `out/dispatch`, `config/state.yaml`,
   `config/music_reserved.json`, `publish_feed.py`, `ship_gate.py` or render locks.
2. Write `out/velocity/<edition>/narration.json` (THE VOICE in the daily routine, about 20 to 35
   seconds, four to six lines, 95 words at most, the first opening with the story's hard number),
   with `hook_who` and `hook_stake` naming, in the voice's own words, who the story is about and
   what is at stake, both said in the first 3 seconds (about nine words). The voice tells the story
   and the pictures show what the words don't. Add a `copy.json`
   beside it with `document_title` and `deck_summary_line`, lint it with
   `python3 scripts/reel_voice.py --lint out/velocity/<edition>/narration.json --film`, then measure each
   line with `python3 scripts/deck_reel.py --film x --measure --copy out/velocity/<edition>/copy.json`
   (voiced once, cached, so the final mix reuses the same takes). BEFORE that first paid take the
   orchestrator's fact-checker signs the exact lines (narration.json `fact_check: {by, lines_sha256}`,
   the room refuses an unsigned velocity script; the sign-off brief states the voice gate's rule for
   line 1, a hard number in its first 6 words and the who and the stake by 3.0 seconds, because on
   December 25th the deck Reel's signed openers failed `reel_voice.py --lint` and cost a second sign-off),
   lines run 13 to 18 words, and the last line carries
   `pause_before_s` 0.6 to 0.8 (knowledge/VELOCITY_FILM_CRAFT.md). Submit the brief, the beats and
   the voice to the room (`director_room.py submit <edition> brief|beats|voice`). The voice locks
   only at 160 to 185 words a minute, 35 seconds at most, with the who and the stake said by 3.0
   seconds, unless the Gemini budget can't pay another voicing, when it locks what it has and the
   score carries the miss. Never stretch the audio. Then the director writes `scene_plan.json`
   against `voice_timing.json`, runs `video_kit.py music --plan scene_plan.json --lane velocity --edition <edition>
   --voice voice_timing.json` (picks and logs the track, writes its beats, snaps the cuts) and
   `scripts/film_preflight.py` until it reaches 92, and the animatic clears the preflight and the
   motion check (a velocity animatic gets no room look, owner December 17th, 2026).
3. Once `python3 scripts/director_room.py approved <edition>` exits 0, the art agent renders exactly
   the approved plan, shot by shot. When the kit in `video-kit/` is on main, render through it (its
   `README.md`). Until then it writes ONE new scene file for this story, `src/velocity/<Edition>.tsx`, one scene
   per narration line, timed to the measured lines, importing from `src/lib`, and registers it in a
   separate entry `src/velocity-index.ts` so the engine's `Root.tsx` stays untouched. Keep the action
   and every caption inside y 90 to 1270 so the LinkedIn square (the window y 70 to 1290, scripts/deck_reel.py SQUARE_Y) loses nothing. Render it silent at
   1080x1920, 30 fps: `npx remotion render src/velocity-index.ts <Comp> <abs path>/out/velocity/<edition>/film_silent.mp4`.
   Check stills of each scene first (`npx remotion still ... --frame=<n>`) and fix what reads wrong
   before the full render.
4. Voice and score it: `python3 scripts/deck_reel.py --film out/velocity/<edition>/film_silent.mp4 --starts <second each line starts> --copy out/velocity/<edition>/copy.json --lane velocity --edition <edition> --out out/velocity/<edition>/reel.mp4 --square-out out/velocity/<edition>/reel_square.mp4`.
   It lays the same cached voice at each scene, picks the music through the rotation, writes the
   `.reel.json` the helper needs for both cuts, and refuses a line that won't fit its scene. Read the
   printed `heard` list and fix any name the narrator missed.
5. The `video-judge` reviews THE AI TELLS on contact sheets of both cuts and the pin in the same look
   that scores the cut, and saves `film_review.json` beside its score. Then run
   `python3 scripts/director_room.py cut <edition> out/velocity/<edition>/reel.mp4 --score cut_score.json
   --stem <voice stem> --voice-only <the Pinterest cut, if any> --square out/velocity/<edition>/reel_square.mp4`
   (`--square` records the square cut's verdict with the film's, since LinkedIn, X and Telegram post it
   and the helper refuses a video with no verdict of its own: December 16th, 2026) with the `video-judge` agent's score
   of that exact file. Fix what it routes back and cut again until it passes or the three-round cap
   (or the room's three-hour deadline) releases the best cut; post the file the cut's JSON names under
   `released`. `video_kit.py voice` mixes the plan's sound effects. The AI tells review runs at most two
   rounds (`"rounds"` in film_review.json); at the second its open items are recorded and the film posts.

Budget it like the cost it is (owner, December 7th: cost per task is the top metric, with quality
held high). The room is text and one cheap animatic, so the money goes on the final render only
after the plan has passed, and the edit loop then runs until the cut passes or round three releases
the best cut. Gemini takes are capped at 18 a post and 60 a run in code.
Reuse the night's engine install for all three.

- **Still art** only when a film would not serve the story (a single document whose text is the
  story, a map that needs to be read at rest). Write why in `post.json` as `static_reason`. It is
  illustrated art drawn for the story with the same engine or the carousel engine's bespoke art
  standard, never a text card, made tall 1080x1350 and wide 1600x900, and it passes the same AI
  tells review.

**The Pinterest pin, every story, every format (owner, December 6th, 2026).** One tall 2:3 pin,
1000 x 1500, designed for Pinterest and led by the story's own art or map. Render the art (the hero
composition, or a Reel frame's art layer, or the map) without its words to
`out/velocity/<edition>/pin_art.png`, then run
`python3 scripts/pinterest_pins.py compose --hero out/velocity/<edition>/pin_art.png --title
"<keyword title, Alaska first, at most 70 characters>" --number "<the story's hard number>"
--number-label "<what it counts>" --out out/velocity/<edition>/pin.jpg`. Leave `--number` out
only when the story has no number. The script fits and checks the title at the 564 pixel width
Pinterest shows, holds the contrast and adds the small alaskaaihq.com mark, and the helper refuses
a first image without its design mark, any size but 1000 x 1500 and a title that doesn't open with
Alaska. The pin's link and board come from `python3 scripts/pinterest_route.py <edition>`
(the agency record or topic page the story matches, the board for its subject). Pinterest is
silent, never the Reel and never music.

Review still art once with `pixel-critic` and fix what it names. A film's frames and its pin are
reviewed in the judge's cut look (step 5), with no separate pixel-critic pass. A low score is a work order,
never a reason to drop a rendered post.

**Where each piece goes** (December 7th, 2026, after the owner asked for illustrated films on
every post; it replaces the December 5th mapping):

| platform | media |
|---|---|
| YouTube, Facebook, Instagram, TikTok, Threads, Bluesky | the film, 9:16 (`video`) |
| LinkedIn page | the film's 1:1 square cut (`video`): square lands in the home feed |
| X, Telegram | the square cut (`video`), Telegram uploaded first on an alert |
| still art stories | tall art on LinkedIn, Bluesky, Threads and Instagram, wide on X and Telegram (`photos`) |
| Pinterest | the pin (`photos`), silent by its nature |

**Copy.** Write each platform's caption fresh from the claims, by the platform rules in the
daily routine's DAILY SOCIAL DELIVERY section and its Threads, Bluesky, Pinterest, Telegram and
Discord section (lengths, hashtags, YouTube title and description, Pinterest title under 100
characters). The body is link-free. The site link rides the native first comment the helper
adds or that the section names (`?c=li` on LinkedIn). When the story is one the site already
covered, you may point that comment at the covered article page instead
(`https://alaskaaihq.com/archive/<date>/?c=<tag>`, owner, December 6th, 2026: send readers back
to the full story), one line with exactly one alaskaaihq.com link. Save each as
`out/velocity/<edition>/captions/<platform>.txt`, then run
`python3 scripts/velocity.py copy-check out/velocity/<edition>/captions/*.txt` and
`python3 scripts/style_lint.py` on each until both pass, then
`python3 scripts/caption_gate.py <platform> out/velocity/<edition>/captions/<platform>.txt` is a quick
read of the gate itself in audit mode. The number-first and Instagram length rules bind at the
dry run, which runs the gate in publish mode.

## Phase 4 — Publish (per story, per platform)

Every Alaska post goes through `scripts/upload_post_rest.py`, whose `build()` runs the caption gate
on the exact field each platform publishes. A post sent any other way (the Upload-Post MCP tools in
a daytime session) is checked by `scripts/mcp_publish_guard.py`, a hook in `.claude/settings.json`
that refuses the call before anything is sent when a platform would publish a thin or rule-breaking
caption, or when a LinkedIn, Facebook or Telegram caption override would be ignored. Never work
around a refusal; fix the copy. On December 7th, 2026 LinkedIn, Facebook and Telegram published a
one-line title from such a call while the full captions sat in ignored overrides, a day after the
owner caught the same thing on Texas.

**One command publishes an edition** (owner, December 17th, 2026: the cost of a run is
architecture, so no agent re-learns the procedure each night). Write the captions, then run

    python3 scripts/velocity_publish.py publish --edition <id> [--format art --fallback <why>]
        [--alert <deadline|window-open|breaking>:<YYYY-MM-DD>] [--reserve carousel]

It refuses an edition whose `film_review.json` has not passed (or reached its round cap), reads
which platforms are connected, counts X live and takes the slot or `not_before` x-room gives,
writes the manifests (the film the room released, the square cut on LinkedIn, X and Telegram, the
brand pin board), dry-runs every platform, sends every platform that passed (Telegram first for an
alert), reads every caption back into readback.json and lands.json for post.json, and prints at
most a dozen lines. Exit 0 is a clean edition. Exit 1 prints one line per platform that needs you:
fix the named caption file and run `publish` again (sent platforms have receipts and never resend),
or take the step the line names. Exit 2 means nothing was sent. Do not run the steps below by hand
and do not read the DAILY SOCIAL DELIVERY section unless a printed line names a refusal that a
caption fix cannot clear. The rules below are what the command enforces; they explain its lines.
`manifests`, `send --dry-run` and `readback` stay available for that case.

- `edition_id` is `<Alaska date>-velocity-<n>` and every manifest carries `"slot": "velocity_<n>"`.
  The helper schedules each platform into its velocity window on the next Alaska day and refuses
  anything else. Never pick a time.
- **Breaking alerts go to Telegram first** (owner, December 6th, 2026). When a story is
  alert-worthy (a deadline, a public comment window opening, or a breaking development such as a
  vote taken or a deal signed), every manifest of that edition carries
  `"alert": {"kind": "deadline" | "window-open" | "breaking", "date": "<YYYY-MM-DD still ahead>"}`
  exactly as the daily routine's Telegram section describes. The Telegram post is the exclusive.
  Its bold first line is the alert and its next line names the date still ahead ("Comments close
  December 14th."). Upload Telegram FIRST, then every other platform. The helper posts the
  Telegram alert at once, holds the others at least 45 minutes after it inside their velocity
  windows, and refuses any other platform of the edition until the Telegram post is claimed,
  unless Telegram is not connected. Check `pick.md` for the item's date before deciding. A story
  with no date ahead and nothing breaking carries no `alert`.
- **X, live count first.** Right before the X dry run save
  `python3 scripts/upload_post_rest.py read history --query page=1 --query limit=100` (and page 2
  when page 1 still reaches back inside 24 hours of the latest velocity slot) and
  `python3 scripts/upload_post_rest.py read scheduled`, then run
  `python3 scripts/velocity.py x-room --history <page1> [--history <page2>] --scheduled <scheduled> --edition <n>`,
  with `--reserve carousel` added in PHASE 4.6, before tonight's deck has scheduled its X post.
  It counts every `alaska_ai` X post, published and scheduled, in every rolling 24 hours that
  would hold the new one. With `room` true use the `slot` it names (its own or a later velocity
  slot) for the X manifest only. With `deferred` true every velocity slot is at the real cap, so the
  X copy keeps its own slot and carries `"not_before": "<the not_before it printed>"`, the first
  later time inside the hours Alaskans are online that the live count allows. The X copy is never
  dropped (owner, December 9th, 2026). Run it again for each story, after the previous X post is
  scheduled.
- **Any other platform cap.** When a real platform cap refuses a copy now (YouTube's daily upload
  limit, an Instagram quota, Upload-Post's `x_daily_budget_reached`), run
  `python3 scripts/velocity.py ladder --edition <id> --event platform_cap --platform <p> --detail "<the error>"`,
  then `python3 scripts/velocity.py defer --platform <p> --edition <n> --after <UTC time the cap clears>`
  and upload that copy with the `"not_before"` it prints. The helper schedules it there, later only
  and within 72 hours, with human pace on top.
- Connected check: Threads, Bluesky, Pinterest and Telegram post when `connected.json` says
  `CONNECTED`. Discord is skipped (owner, December 2nd).
- No Stories, no Gmail draft. The record is the social state branch, provider history and
  `out/velocity/<edition>/social_delivery.json`.
- A platform problem never blocks another platform or another story.

## Wrap

1. For each story that went out, write `out/velocity/<edition>/post.json`:
   `{"edition_id", "headline", "angle", "stakes": [...], "who": "<one sentence>",
   "source_date": "YYYY-MM-DD", "lands": {"<platform>": "<UTC scheduled or posted>", ...},
   "map": null or the map's declaration {"projection", "labels": [{"place", "text", "x", "y"}]},
   "entities", "keywords", "sources": [primary URLs],
   "format": "film|art", "static_reason" (art only), "made_by": {"art": "<agent id>", "copy": "<agent id>"},
   "film_review": "out/velocity/<edition>/film_review.json", "readback": {"<platform>": "ok", ...},
   "platforms": [where it was scheduled or posted], "track", "voice",
   "x": "<scheduled UTC>"` (a deferred X copy gives its not_before), and for a photo post
   `"fallback"`}` and run
   `python3 scripts/velocity.py record --post out/velocity/<edition>/post.json`.
2. `python3 scripts/velocity.py owed --date <run date>` must exit 0 (`log` takes the same `--date`). While it exits 1, an edition is still missing:
   run `velocity.py ladder` for it and do the step it prints, back to Phase 1 for a new story if it
   says so. Then
   `python3 scripts/velocity.py log --outcome published --note "<one line: editions, formats, X result>"`.
   Nothing excuses a missing edition. `--outcome partial` or `none` with a `--cause` writes down what
   was tried and exits 1, and `scripts/wrap_run.py` still refuses the night (exit 4) until all three
   are recorded.
3. Commit `ledger/velocity.json` on `claude/velocity-<Alaska date>` (`git checkout -B` it, inside
   PHASE 4.6's worktree too), open a ready PR and merge it
   once its checks pass (CLAUDE.md's merge policy). A red check this change didn't cause never
   holds the record.
4. Add one line per edition to the Phase 14 summary: headline, format, and when it lands.

## The next run checks it

The next nightly run's startup reconciliation ("Live checks move to the next run" in the daily
routine) covers yesterday's velocity editions too: read
`state --repository Talonsturgill/alaskaaicarousels --edition-id <yesterday>-velocity-<n>` for each
recorded one and reconcile every passed scheduled job. A FAILED or UNKNOWN post is never reposted.
Find why (a caption rule, a media size, a token) and fix the cause in the helper, this file or the
lane's copy rules in that same run, so tomorrow's three land. Report each in the run report under
"Yesterday's velocity posts".

## Failure protocol

A refused fetch, a missing tool or a provider outage is a reason to try another route, never a
reason to publish an unverified fact and never a reason to post fewer than three. If a story can't
be verified, replace it with the next verified candidate for the same edition. Every other failure
goes down THE FALLBACK LADDER at the top: a first gate refusal rebuilds, a second one or a voice,
render or build failure posts the story as a photo post the same day, with `static_reason` and the
`fallback` naming why, and a platform cap moves that platform's copy to its next paced slot. Never
fake a post, a receipt or a claim. A lane failure never touches today's deck, and a deck failure
never skips this lane.

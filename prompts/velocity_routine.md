# ALASKA.AI — VELOCITY LANE (THREE FRESH POSTS A DAY, INSIDE THE NIGHTLY RUN)

## Why this exists (owner, December 5th and 6th, 2026)

On December 5th the owner approved two rounds of one-off posts (AIDEA and STAK, then Kiska and
Mat-Su) and loved them ("let's just run it back"). Their words on format: "I don't know if, like,
the slideshow is really the way to go... you could just make, like, a really good video or just
really good, like, artwork... your call." On December 6th: "great may as well have an automation
that puts 3 posts per day on each brand, ur good at it". This lane is that automation for Alaska
AI. Texas runs its own, in its own repositories, and this lane never touches them.

It is fully autonomous with no review step (owner, November 30th: "There's no human in the loop
here"). It runs inside the nightly Alaska AI Docket routine as PHASE 13.6 of
`prompts/routine_instructions.md`, after the agency story lane, so it reuses the run's research,
credentials and token budget. No other routine or automation carries it. The posts land in the
next Alaska day's three velocity windows, so the run makes all three at night and they go out
morning, midday and late afternoon.

`scripts/velocity.py` holds the guarantees: edition ids, what is already told, the copy rules, the
live X count and the ledger. A refusal from it is a fix-and-retry, never a reason to edit it.

## The rules that make this lane safe to run alone

1. **Fresh and Alaska AI.** Each post is a real, recent Alaska story with an AI element (AI built,
   bought, regulated, powered, studied or used in Alaska, or a national AI move with a concrete
   Alaska consequence). Nothing tonight's deck, the day's film, the agency lane or any velocity
   post already told. `velocity.py check`, `dedupe_check.py` and `story_guard.py check` all have to
   pass (SEVEN DAY STORY RULE, owner, December 7th, 2026: no story or topic again within 7 days on
   any platform, unless a major new development, recorded with `story_guard.py override`).
2. **Three different stories.** Never two posts on one story, one agency, one company or one
   place on the same day. Spread the beats.
3. **Every fact verified.** Every number, name and date in every caption, slide, frame and spoken
   line is a claim with its source and verbatim text, checked by `claims_check.py`. A story that
   can't be verified is dropped, never softened into a guess.
4. **The best format per story.** A produced Reel, standalone hero art, or slides only when slides
   truly win (a sequence the story needs, five or more numbers that build). Never slides by default.
5. **Every video has the Gemini voice** (THE VOICE in the daily routine) and a MacLeod track picked
   by `scripts/music_log.py` through `deck_reel.py --lane velocity`, so no two posts in a row share a
   track. Pinterest carries no music, ever (owner, December 3rd).
6. **Copy written for each platform.** Never one caption pasted ten times. The owner's writing
   rules hold for every word: no em dashes, colons or semicolons, about 10 percent fewer commas than
   feels natural, never the word "pattern", never "it's not X, it's Y", and never a follow,
   subscribe or "a new story every day" line ("That makes our publication just seem like an
   automation", December 3rd).
7. **Real limits only.** The X cap of 10 posts in a rolling 24 hours is the only cap. Count it live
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

1. `git fetch origin main && git checkout -B main origin/main`, then
   `python3 scripts/velocity.py plan`. Each edition is `<Alaska date>-velocity-<n>`. Make only the
   editions with `"make": true`. A recorded edition is done. An edition with `would_post_now`
   means the run reached the Alaska daytime and its windows passed, so skip it rather than stack
   posts. If none is to be made, log `none` (Wrap) and go on to Phase 14.
2. `python3 scripts/upload_post_rest.py connected --repository Talonsturgill/alaskaaicarousels`
   and save it to `out/velocity/connected.json`.
3. `python3 scripts/velocity.py brief --days 21 > out/velocity/told.json` and
   `python3 scripts/dedupe_check.py --scout-brief --date <Alaska date> > out/velocity/told_deck.txt`.

## Phase 1 — One research pass for all three (about 15 minutes)

The pool comes first from what this run already found, so the lane costs few searches.

THE FIVE DAY RULE (owner, December 6th, 2026) holds here exactly as in the daily routine's Phase 2
and Phase 4. Each velocity post is its own lead, so its story's primary event, the dated action at
its primary source (a filing, a vote, a release, a payment, a launch, a publication), falls within
5 days of the Alaska date. A runner-up the deck set aside, a tracker lead or a story the site told
before qualifies only through a new dated action inside those 5 days, and then that action is the
primary event. A repost date, an aggregator's date or a summary date never counts.

- Tonight's `runs/<Alaska date>/selection.md` (Runner-up and Considered and set aside) and the
  run's merged scout findings. Most set-aside stories were dropped for the deck's needs (visual
  depth, an update too soon), not because they were not news. A story set aside for "no AI
  element" stays out.
- `python3 scripts/coverage.py leads` for tracker leads nobody told yet, and the agency lane's
  `passed` entries are out.
- Then one fresh sweep for the last 72 hours: first WebFetch every feed that
  `python3 scripts/freshness_gate.py feeds` prints (maritime and science first, they earn the most
  views), then at most 12 WebSearch calls in total for this lane, then WebFetch against the URLs in
  hand (the daily routine's search budget note explains why). Use
  `python3 scripts/fetch_pdf_text.py <url>` for PDFs. Good routes beyond the feeds: Must Read
  Alaska, Fairbanks Daily News-Miner, state and borough press releases, USGS and NOAA Alaska pages,
  the Coast Guard Arctic District newsroom, the Alaska delegation's releases. ADN and Alaska Public
  Media refuse a fetch (config/sources.yaml), so read the primary source their story names.

Rank by (1) concrete Alaska impact, (2) freshness, (3) how well it can look and sound, and (4)
would an Alaskan send it to a coworker. Then weigh the beat (owner, December 6th, 2026). Score the
finalists 0 to 10 on those four, write them to `out/velocity/candidates.json` in the shape the
daily routine's PHASE 4 BEAT WEIGHT gives (`id`, `headline`, `summary` with the lead number,
`editorial`, `verified`, `number`, `date_ahead`) and run
`python3 scripts/beat_weight.py rank --file out/velocity/candidates.json --today <Alaska date>`.
It reads each beat's lift from `ledger/views/scorecard.json` at run time and moves a candidate at
most one point, so maritime and science stories win close calls, an unverified lead fact never
leads, and straight government policy leads only with a concrete number or a date still ahead.
Take its order unless the dedupe checks below drop one. For each of the top candidates run
`python3 scripts/velocity.py check --entities "<names>" --keywords "<terms>" --sources "<urls>"`
and `python3 scripts/dedupe_check.py --entities "<names>" --keywords "<terms>" --desc "<one line>"`
and `python3 scripts/story_guard.py check --headline "<headline>" --text "<two lines with the lead fact>" --entities "<names>" --keywords "<terms>" --sources "<primary urls>"`.
Any of them flagging a repeat drops it, unless the story truly moved since (a vote, a signed deal, a
new number), in which case the angle is the movement and the copy says so, and the movement is
recorded with `python3 scripts/story_guard.py override --edition <edition id> --date <YYYY-MM-DD> --url <primary https source> --what "<the development>" --why "<why it is major>"` before anything publishes, or the publish step refuses it. Pick one story per
edition to make. Fewer than three good stories is fine: make what holds up and log `partial`
with why. Never pad with a weak story.

Write `out/velocity/<edition>/pick.md`: the story in two lines, why it wins, primary source,
format choice and why. Then write `out/velocity/<edition>/candidates.json` in the daily routine's
Phase 4 shape with that story as the one `lead` (its `primary_event` kind, date, url and what) and
run `python3 scripts/freshness_gate.py candidates --date <Alaska date> --file
out/velocity/<edition>/candidates.json --write out/velocity/<edition>/freshness.json`. Exit 0 is the
only way into Phase 2. Exit 1 means the story is stale: pick another or make fewer editions and
log `partial`. Never pad with a stale story.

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

**Formats.** Built with the brand's own colors and type (`config/brand.yaml`) and the bespoke art
standard of `.claude/skills/carousel-engine/SKILL.md`. Never a template look.

- **Reel** (default when the story has place, motion, a before and after or a number that
  builds). Three to six bespoke 1080x1920 frames in `out/velocity/<edition>/frames/`, rendered
  from HTML with the carousel engine's `render.py` and checked with its `qa.py`. Write
  `copy.json` as `{"slides": [{"kicker", "headline", "body"} per frame, the words on that frame],
  "document_title", "deck_summary_line"}` (deck_reel.py times each frame from it) and
  `narration.json` beside it exactly as THE VOICE says, run
  `python3 scripts/reel_voice.py --lint out/velocity/<edition>/narration.json`, then
  `python3 scripts/deck_reel.py --out out/velocity/<edition>/reel.mp4 --lane velocity --edition <edition> --copy out/velocity/<edition>/copy.json <frames in order>`.
  Never pass `--music`, `--track` or `--follow`. Read the printed `heard` list and fix any name
  the narrator missed. Record the printed `voice`, `track` and `voice_over_music_db`.
- **Hero art** (when one strong image says it: a map, a single striking number, a place). One
  bespoke composition made two ways: tall 1080x1350 (`hero_tall.jpg`) and wide 1600x900
  (`hero_wide.jpg`), plus the Pinterest pin below. A hero-art story still gets a Reel for the
  video platforms: the same art with two or three supporting frames, narrated, as above.
- **Slides** only when a sequence wins. Five to seven slides through the carousel engine (render,
  qa, assemble), `carousel.pdf` for LinkedIn and the frames for the TikTok photo carousel, plus the
  Reel from the same frames for Instagram, Facebook and YouTube.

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

Review each visual once with `pixel-critic` and fix what it names. A low score is a work order,
never a reason to drop a rendered post.

**Where each piece goes** (the mapping the owner approved on December 5th):

| platform | media |
|---|---|
| YouTube, Facebook, Instagram, TikTok | the Reel (`video`) |
| LinkedIn page | tall hero (`photos`), or `carousel.pdf` (`document`) for slides |
| Bluesky, Threads | tall hero (`photos`) |
| X, Telegram | wide hero (`photos`), Telegram uploaded first on an alert |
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

Follow the DAILY SOCIAL DELIVERY section in full (manifests, dry run, durable claim, upload,
status, reconciliation, receipts), with these differences only.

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
  `python3 scripts/velocity.py x-room --history <page1> [--history <page2>] --scheduled <scheduled> --edition <n>`.
  It counts every `alaska_ai` X post, published and scheduled, in every rolling 24 hours that
  would hold the new one. With `room` true use the `slot` it names (its own or a later velocity
  slot) for the X manifest only. With `room` false mark X BLOCKED with the live numbers it printed
  and post everywhere else. Run it again for each story, after the previous X post is scheduled.
- Connected check: Threads, Bluesky, Pinterest and Telegram post when `connected.json` says
  `CONNECTED`. Discord is skipped (owner, December 2nd).
- No Stories, no Gmail draft. The record is the social state branch, provider history and
  `out/velocity/<edition>/social_delivery.json`.
- A platform problem never blocks another platform or another story.

## Wrap

1. For each story that went out, write `out/velocity/<edition>/post.json`:
   `{"edition_id", "headline", "angle", "entities", "keywords", "sources": [primary URLs],
   "format": "reel|art|slides", "platforms": [where it was scheduled or posted], "track",
   "voice", "x": "<scheduled UTC>" or "blocked <count>/10"}` and run
   `python3 scripts/velocity.py record --post out/velocity/<edition>/post.json`.
2. `python3 scripts/velocity.py log --outcome <published|partial|none|blocked> --note "<one line: editions, formats, X result>"`.
3. Commit `ledger/velocity.json` on `claude/velocity-<Alaska date>`, open a ready PR and merge it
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
reason to publish an unverified fact. If a story can't be verified, drop it. If a Reel can't
render after real attempts, post the hero art where photos go and name the render failure in the
log. Never fake a post, a receipt or a claim. A lane failure never touches today's deck.

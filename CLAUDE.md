# Alaska.Ai — LinkedIn Carousel (daily routine)


## Model lock (owner, December 9th, 16th and 17th, 2026)

Every session, agent and subagent runs on Opus 5.5 (`claude-opus-5-5`) at medium effort, never
Fable, Sonnet or Haiku unless the owner names one himself. No run and no pull request may change a
model setting: an agent's `model:` line, the `env` model keys or `effortLevel` in
`.claude/settings.json`, or the routine's own model. `scripts/model_guard.py` runs first in every
run and puts anything that moved back, and the `model-lock` workflow fails any change that breaks it.

## Director's room and the edit loop (owner, December 8th, 2026, in force December 9th)

Owner, by voice. "actual... producers and directors room where it actually gets planned out. Step
by step, scene by scene, and actually critiqued." "If I have to literally watch every single video
and walk you through all the fixes... what is the really the purpose of you?" "make our automations
so good that I don't have to manually do this shit every goddamn day." "I need a bullshit slideshow
to never be made. I just want it made correctly from the get go... it's not about blocking bad,
it's about creating good." "you need to create editing loops. If something fails, it just needs to
get improved until it passes." "take that dossier and use that to upgrade all of our stuff."

- `knowledge/VIDEO_PLAYBOOK.md` (research in `knowledge/video_playbook/`) is the rubric every Alaska
  video is planned and judged against, in every lane.
- `scripts/scene_plan.py validate plan.json --voice voice_timing.json` enforces voice first. The
  Gemini voice is locked (`scene_plan.py lock`) before a shot is planned, and every shot carries a
  `purpose` and a `camera.angle`, moves on a word, and has its characters act the words they are
  under. Its schema, `config/scene_plan.schema.json`, is the one the kit in `video-kit/` imports.
- `scripts/director_room.py` runs the room as a state machine over `out/<edition>/room/` with the
  agents in `.claude/agents/` (director, critic-swipe, critic-craft, naive-viewer, room-moderator,
  video-judge, fact-checker). `approved <edition>` exits 0 only after the judge passed the plan.
  `cut` is the edit loop. It routes each failure back to the round that owns it and repeats until
  the cut has no hard fail and 85 points or more, up to five review rounds (owner, December 9th),
  three for the deck Reel and velocity (owner, December 16th: "Cap it at three"): at the cap the
  best-scoring cut is released with `released_at_cap`, never held. A plan round with no hard fail
  that can't raise the score (flat, or every lost point in a locked voice) releases the plan at once
  (owner, December 16th: "I need Alaska's reel to be way cheaper").
- `upload_post_rest.upload()` and `scripts/mcp_publish_guard.py` refuse any Alaska video whose
  SHA-256 has no passing verdict. The owner's own ask skips timing and the repeat check, never
  quality. `scripts/motion_check.py` (version 2) holds every Reel, the nightly deck included, to
  the film rules, so a slide Reel fails.
- The nightly deck Reel is a planned coded film through the room, rendered by the kit (see
  `video-kit/README.md` once it is on main) and voiced and mixed by `deck_reel.py --film`, keeping
  the voice, the music rotation, Pinterest silent, the MacLeod credit, the deck format per
  platform, human pace and the story guard. Runs open the room early enough to finish the same day,
  and a blocked video is rebuilt the same day, never skipped.
- `config/owner_rules.json` lists every owner rule with his words, the date, the check and the test
  in `tests/test_owner_rules.py` that replays its failure. A new owner rule lands with its check,
  its registry entry and its test together.
- Self-tests are `python3 scripts/scene_plan.py --self-test`, `python3 scripts/director_room.py --self-test`,
  `python3 tests/test_owner_rules.py`.

## The video is the job, inside a real budget (owner, December 10th, 2026)

After the first standalone velocity night (three stills, 96 paid Gemini takes): "the purpose of this
automation is to make a damn video ... The definition of done is amazing videos, nothing less", "96 Gemini
calls sounds crazy", and "Exiting the loops without success is not an option." So: the kit mixes plan
effects (`scripts/sfx_kit.py`), cuts on the music (`video_kit.py music`, `scene_plan.py snap`), and gives
the payoff its pause (narration.json `pause_before_s`); a velocity film clears `scripts/film_preflight.py`
(92 on everything measurable) before reviewers see it; the room has `revoice`, re-measures a changed
plan's animatic, caps velocity at three rounds and three hours and then releases the best cut; Gemini
takes are capped at 18 a post and 60 a run (`scripts/reel_voice.py`, exit 5 keeps the locked voice); a
gate refusal never becomes a still (`velocity.py ladder`). Films are made by `velocity-producer` agents
from `knowledge/VELOCITY_FILM_CRAFT.md`, and the orchestrator runs every reviewer. Owner rule
`video-is-done`; `tests/test_velocity_no_exit.py` simulates 512 bad-luck runs, each ending in a film.

## CAPTION GATE AND READ-BACK AUDIT (OWNER, DECEMBER 6TH, 2026)

"If I have rules and I give them to you and you put them in your notes and in your instructions,
then why would you not put them in the code?" Every caption rule lives in `scripts/caption_gate.py`
(identical in this repo, `alaska-ai-weekly` and `/mnt/project-files/tools/`). `upload_post_rest.py`
`build()` runs it on every Alaska upload before anything reaches Upload-Post: a source line or bare
link moves to the LinkedIn first comment, the LinkedIn opening becomes one paragraph past the
250-character fold, and it refuses a thin or headline-only post, a dash, semicolon or colon, a
follow-for line (since December 6th, so the writer is fixed, never silently cleaned), a link in a
sentence, a question hook, the word pattern and any disclosure.
After every publish, PHASE 13.8 runs `scripts/caption_audit.py run`, which reads live and scheduled
posts back and fixes what still breaks a rule. Never weaken the gate to get a post out; fix the copy.
## Number first, short Instagram, no brand claims, beat weight (owner, December 6th, 2026)

From the view scorecard read that day (number openers 1.40, statements 0.34, questions 0.30,
short Instagram 6.68 against 0.54 for long, maritime 1.83, science 1.59, government policy 0.30,
energy and data centers 0.36, which describe stories told without a local stake, and since
December 9th a story that names its stakes is never pushed down by its beat, see THE STORY MATTERS
in `prompts/velocity_routine.md`). `scripts/caption_gate.py` refuses at upload any Alaska post on
Facebook, Instagram, TikTok, X, Threads, LinkedIn or Bluesky without a hard number from the story
in the first six words of its first line, an opener that is a question, an Instagram caption over
55 words, and any unsourced superlative or comparative claim about Alaska AI itself. Pinterest
titles stay keyword first. `scripts/caption_check.py` fails a deck caption without the number and
`scripts/reel_voice.py` refuses a narration.json whose first line lacks one. The read-back audit
never holds older posts to the number and length rules. Story selection ranks finalists with
`scripts/beat_weight.py rank`, which reads each beat's lift from `ledger/views/scorecard.json` at
run time. See the top of `prompts/routine_instructions.md`. Self-tests:
`python3 scripts/caption_gate.py --self-test`, `python3 scripts/beat_weight.py --self-test`.

## Deck format per platform (owner, December 6th, 2026)

Video over slide decks on Facebook, Instagram and TikTok, and on each platform what wins there.
`python3 scripts/upload_post_rest.py deck-format --edition <date>` prints the nightly deck's
media type per platform and the helper refuses any other: Facebook and Instagram the voiced Reel,
TikTok photos and the Reel on alternate days until `ledger/views` holds 5 scored posts of each,
then whichever has the higher median lift (the same rule can hand Facebook or Instagram back to
photos only on their own numbers), YouTube the Reel, LinkedIn the PDF. Photos replace a Reel only
with `"fallback": "no_voice"` or `"render_failed"` in the manifest, which the receipt records.
Numbers and reasons are in THE DECK FORMAT in `prompts/routine_instructions.md`.

## The ask box is the focal point, and it works (owner, December 12th, 2026)

"it should be the focal point. Like, this is the future. Ask being able to query the database is
everything. That should be the main thing that you see when you go to our website" and "I put a
question and it just errors out on pass the human check. It doesn't even work."
The front page's ask box comes first in the hero, right under the headline, ahead of the buttons,
the signup and the stats, with starter questions from the docket's own lists. Nothing new goes
above it. Its client never posts a question without a pass from the human check: it shows
Cloudflare's widget with one plain line when a tap is wanted and waits for the person, restarts an
errored or stalled run twice, replaces a pass the worker refused and sends once more, and when the
check can't finish it says so with Cloudflare's code, a retry and the docket's in-page engine
(`docket/?q=`), which needs no check. `home_ask_gate` in `scripts/site_build.py` fails the build
on either, `tests/home_ask.mjs` holds every outcome of the check in a real browser, and the rule is
`ask-is-the-focal-point` in `config/owner_rules.json`. The worker still refuses a question with no
pass, so a browser Cloudflare rejects outright gets the docket's answer and not the written one.
Changing that is a change to `workers/ask/worker.js`, which is deployed from the Cloudflare
dashboard and not from this repository.

## Search (owner, December 6th, 2026)

"We have to be on the first page of Google." Every article page's `<title>` is its search title,
the plain words a reader types (place, named thing, bill or ordinance number), while the h1, the
social card and the NewsArticle headline keep the deck's headline. A run writes `search_title`
into copy.json (step 6 of the copy phase in `prompts/routine_instructions.md`); runs from before
December 6th read theirs from `config/search_titles.json`. `scripts/site_build.py` also publishes
`/news-sitemap.xml` (the last two days of articles), the AI law answers on `/bills/`, and
`max-image-preview:large` on every indexable page. `python3 scripts/seo_check.py docs` checks
titles, descriptions, canonicals and the news sitemap after a build.

## Related stories and the way back to them (owner, December 6th, 2026)

Every article page ends with three related stories, picked by `related_stories()` in
`scripts/site_build.py` from each deck's ledger entities and keywords, its beats, the documents
its claims share and its headline words, with no story linked from more than six pages and every
story linked from at least one. The link under each social post sends readers to the edition's own
article page when it has one (`site_cta()` in `scripts/upload_post_rest.py`, the deck's
`archive/<edition>/` or an agency story's page), and the deadline alert emails link each decision's
own page on the site. Editions with no page keep the alerts signup.

## Video first and every platform (owner, December 8th, 2026)

"I want, like, video first... here and there is okay" and "No post should ever. skip platforms."
Every Alaska post defaults to a coded, voiced video from the painted library. `scripts/format_mix.py`
lets at most 1 of the last 5 Alaska feed posts on a platform be a still; `upload_post_rest.upload()`
and `velocity.py record` refuse the next one unless a real fallback (no_voice, render_failed) is
named. The nightly deck is the voiced Reel on every feed platform and a pin on Pinterest.
`scripts/platform_coverage.py` reads the delivery claims, history and schedule, and lists every
edition of the last 7 days missing, failed or unknown on any platform, plus each daily film from
`docs/videos/videos.json`, matched to its posts by story. PHASE 13.85 heals the gaps
every run, through the helper, so each lands paced in its own window. A still that is only scheduled
can be replaced by its Reel as a recut (segment 90, `recut.replaces`), only after the still is
cancelled, through `upload_post_rest.py recut-cancel` (the one `DELETE /uploadposts/schedule/<job_id>` this
repository may call, and only for that edition's own scheduled still). A daytime fix is fired with the first
line `COVERAGE FIRING`. Self-tests:
`python3 scripts/format_mix.py --self-test`, `python3 scripts/platform_coverage.py --self-test`.

## Sound check and motion check (owner, December 8th, 2026)

About a Reel the owner said "the music doesn't like really come in until the end, and like the
voice is clashing with the music... I need you to make it so that our automations actually go
through sound check... so that this can't happen" and "all I want is for you to watch and listen
to the video before it goes out and make sure it's good." About a still with a voice laid over it
he said "Why did you take a still image and add a voice on it and music and call it a video?"
Every Alaska video passes `scripts/sound_check.py` (loudness -16 to -12 LUFS, true peak at most -1
dBTP, music there from the first second, no silence over 1.2 seconds, no bed that only comes up at
the end, the voice 9 to 20 dB over the music while it speaks) and `scripts/motion_check.py` (at
least 3 compositions, none over half the picture time, and at least 4 percent of the frame moving
once pan and zoom are removed, so a still under a push fails, and since December 9th every Reel is
held to these film rules, the deck included) plus the video-judge's scored look at the contact sheet
`<video>.sheet.jpg` and a transcript against script comparison, through the director's room, before
it posts. `scripts/deck_reel.py` runs both on every render and exits non-zero on a fail,
`upload_post_rest.upload()` and `scripts/mcp_publish_guard.py` run them before any Alaska video goes
out, and the verdicts sit in `<video>.checks.json` with the video's SHA-256. The mix in
`deck_reel.py` plays the bed from frame 0, ducks it by a sidechain on the voice to 13.5 dB under
the voice while it speaks, and normalises in two passes to -14 LUFS at -1.5 dBTP. A fail re-renders,
never posts. Self-tests `python3 scripts/sound_check.py --self-test`,
`python3 scripts/motion_check.py --self-test`.

## Seven day story rule (owner, December 7th, 2026)

Owner, verbatim: "We should not be covering the same story two days in a row ever... we shouldn't even
talk about the same thing in a week" and "unless something is massive... that's just lazy publication."

- `scripts/story_guard.py` is the one check for every Alaska lane: deck, film, velocity, agency
  stories and one-off posts. It reads the last 7 days of Alaska posts on every platform from
  Upload-Post history and the queue, plus the lane ledgers, and matches on the story (figures, bill
  numbers, names, quotes, sources), not the title. No model call.
- Pick time: `story_guard.py candidates` (deck), `story_guard.py check` (velocity, agency, film),
  `story_guard.py recent` in every research brief.
- Publish time: `upload_post_rest.upload()` calls it before the claim on every real post and raises
  on a REPEAT, so nothing is sent. An edition's own platform copies pass, inside 30 hours of its
  first post, and so does anything on the same Alaska day (the X series).
- Only a major new development dated within 5 days, newer than the story's last day, with its
  https primary source, passes: `story_guard.py override --edition ...`. Every block and every
  override is logged in `ledger/story_guard.json`.
- The weekly roundup (`<date>-weekly`) and deadline alerts (`<date>-alert`) recap by design and are
  exempt.
- Per platform (owner, December 8th, 2026, "It should be per platform on the deduplication
  checks"): the rule keys on brand, story and platform. A story on X blocks X and nowhere else;
  pick time prints CLEAR, PARTIAL (with the clear platforms) or REPEAT.
- The owner's own ask (December 8th, 2026, "my rules should never block what I'm doing"): a post he
  asks for directly carries `"operator": {"message_id": "cmsg_...", "words": ...}` (`_operator` on
  a one-off) and goes out at once, with no posting window and no repeat check, logged. Only a
  session acting on his own message sets it. See THE OWNER'S OWN ASK in
  `prompts/routine_instructions.md`.
- `scripts/story_guard.py` is shared and kept byte-identical in alaskaaicarousels, alaska-ai-weekly
  and the one-off posting tools. Change all copies together.

## Posting windows (owner, December 2nd, 2026)

Every Alaska upload is scheduled into its platform's best window of the day, every day, in Alaska
time. `scripts/upload_post_rest.py` does it automatically from `scripts/post_windows.py`, so a run
never sets a time. A scheduled post reads SCHEDULED with its job ID until the next run confirms it
live. See "Posting windows" in `prompts/routine_instructions.md`. `scripts/post_windows.py` must stay identical in
Talonsturgill/alaska-ai-weekly and Talonsturgill/alaskaaicarousels. Any other Alaska automation that posts an agency-find
story through this repository's helper adds `"slot": "news"` (or `"news_2"` for a second
story that day) to its manifest, so it lands in its own window and not on top of the deck. The
weekly roundup uses `"slot": "roundup"`, and the helper allows it only for a `-weekly` edition.

## Human pace (owner, December 8th, 2026)

"no platform should be uploading tons of things within 60 seconds. No platform should upload
things faster than a human can, because we don't wanna trip the wires and show everybody that
we're AI channels... we wanna make sure that we're not getting flagged as AI slop, 'cause we're
really not." `scripts/human_pace.py` holds the spacing between two posts of one
Upload-Post profile on one platform, 20 minutes on every platform and 120 on YouTube (YouTube
locked a sibling brand's channel after 11 uploads in under a day). The owner changes them in
`MIN_SPACING_MINUTES`. `upload_post_rest.upload()` applies it to every real `alaska_ai` upload
after the posting window is picked and before the story guard and the claim, the owner's own ask
included. It reads the history and schedule the story guard already reads (one read serves both)
plus this container's own recent sends, and moves the post to the first spaced time. A post is
moved later and never dropped, even past the end of the Alaska day. An owner ask with nothing close
still goes at once. The receipt records any move under `human_pace`. The MCP publish guard has no
history to read, so one-off MCP posts are spaced by hand from `get_history` and `list_scheduled`.
Self-test `python3 scripts/human_pace.py --self-test`.

## Reel voice (owner, December 5th, 2026)

"idk why ur not using gemini tts and giving voice to the videos." Every Reel `scripts/deck_reel.py`
renders (deck, agency story, weekly roundup, one-off posts) is narrated by Gemini TTS through
`scripts/reel_voice.py`, voice Sulafat, from a `narration.json` the run writes beside the
edition's copy.json. See THE VOICE in `prompts/routine_instructions.md`. The key is
`GEMINI_API_KEY` in the Alaska routine environment. Every video has a voice (owner, December 6th,
2026): with no key or a failed voice deck_reel.py renders nothing and exits 3, the photo slides post
in place of the Reel (the nightly deck manifest says `"fallback": "no_voice"`), YouTube skips it,
and the run report says why. The helper refuses any Reel whose `<video>.reel.json` (written by
deck_reel.py) names no voice. Music stays under the voice. Pinterest gets no music
(`--voice-only-out`). Self-test: `python3 scripts/reel_voice.py --selftest`.

## View loop (owner, December 3rd, 2026)

The owner asked for "view driven development". `scripts/view_tracker.py` reads every Alaska AI
post's views and follows from Upload-Post (read only, stored copies first, live reads capped at 80
a run and none on X because X reads share the daily X allowance with posting, plus one read of
Facebook's daily Page follows from Meta), keeps the history in `ledger/views/` (posts.json,
snapshots.jsonl, follows_daily.json, scorecard.json), and publishes the scorecard at
`docs/views.json` (alaskaaihq.com/views.json) for the film routine in alaska-ai-weekly. It runs as
PHASE 3.7 of the daily routine, before story selection, and its VIEW SCORECARD steers story beat,
hook style, caption length and format toward what wins per platform, with one explore day in
four so it doesn't overfit. Follows come first (owner's growth ask, December 8th, 2026): the
block leads with what earns followers, `scripts/beat_weight.py` weighs beats by follows once 10
are counted, and views break ties. Don't read Facebook followers from Upload-Post's profile
snapshot: it jumped from 164 to 310 overnight on December 5th, 2026 while Meta's own count moved
by one. A deck's Reel is matched to its deck by caption, so slide Reels score as decks. No new automation. Only `view_tracker.py` writes `ledger/views/`.
Beats and thresholds live in `config/view_tracker.json`. Self-test:
`python3 scripts/view_tracker.py self-test`.

## Comment ALERT ask (owner, December 2nd, 2026)

On Tuesdays and Fridays (Alaska days of the post), the deck's Instagram feed caption ends with one
ask, `ALERT_ASK` in `scripts/upload_post_rest.py`, added by the helper itself. An account-wide
Upload-Post auto-DM rule on Instagram alaskaai_ sends the deadline alerts signup link to anyone who
comments ALERT. Never add the ask by hand, never on other days or platforms, and never write
ALERT into a caption yourself. The film, agency stories and Stories never carry it.

## X series (owner, December 2nd, 2026)

Each deck becomes four X posts on @alaskaaihq, scheduled in the same run: the deck (segment 0,
cover and three slides, one post) and three standalone posts (segments 1 to 3) at the times in
`scripts/x_series.py`. See "X series" in `prompts/routine_instructions.md`. Alaska X posts are
never threads, agency stories included. `scripts/x_series.py` must stay identical in
Talonsturgill/alaska-ai-weekly and Talonsturgill/alaskaaicarousels.

## Voice mode and comment playbook (owner, December 6th, 2026)

About one Alaska post in five goes out in a confident voice that talks straight to the reader,
picked by `scripts/voice_mode.py pick` (deterministic, never on somber stories, never LinkedIn or
Pinterest, loosest on X). On every post in any voice the brand never says or hints how big the
newsroom is or how the work gets done, never plays itself down and never uses slang;
`upload_post_rest.py` enforces that with `voice_mode.problems()`. PHASE 13.7 answers people who
come at us sideways through `scripts/comment_replies.py` only (at most five a run, never LinkedIn
or X, never twice to one comment, memory `ledger/comment_replies.json` written only by that
script). See VOICE MODE AND COMMENT PLAYBOOK in `prompts/routine_instructions.md`. Self-tests:
`python3 scripts/voice_mode.py --self-test`, `python3 scripts/comment_replies.py --self-test`.

## Daily social delivery update (owner, November 10th, 2026)

For the daily routine, read the DAILY SOCIAL DELIVERY section in `prompts/routine_instructions.md`.
It authorizes direct Upload-Post publishing of the finished edition to the bound brand accounts,
without an editorial approval link. It supersedes older social-posting bans and statements that
the email gates posting, including older phase documents. Preserve all existing release, rights,
quality, merge, archive and Gmail draft checks. Never send email. No credentials or permissions
are created by this update; missing authorized secure REST access is a reported social blocker.
Only the daily media-upload endpoints are writable (plus `upload_text`, for the X series text posts only). LinkedIn carousel website links
belong in the native document `linkedin_first_comment` field, after publication, never in
the post body. Read-only LinkedIn comment lookup may verify delivery. The one comment writer is
`scripts/comment_replies.py` (the comment playbook, PHASE 13.7, owner December 6th, 2026). The one
post editor is `scripts/caption_audit.py` (PHASE 13.8, owner December 6th, 2026, "Are you not
looking at them after they go out?" and December 2nd, "if they find something broken, then I want
it fixed"): it may call `POST /uploadposts/posts/edit` on a live Alaska post, `PATCH
/uploadposts/schedule/<job_id>` on a scheduled Alaska post, and `POST /uploadposts/comments/create`
only to put a source moved off a LinkedIn post into a comment on that post. Do not
use any other comment-writing, DM, account management, feedback, edit or deletion endpoint. Other routines and unrelated external
communications retain their existing restrictions.


## Agency story lane (owner, December 2nd, 2026)

The agency story lane, `prompts/agency_story_routine.md`, checks the agency AI tracker every day
and turns each new, newsworthy find into a short verified deck that ships to
`stories/<edition>/`, to its own page at `/agency-ai/stories/<edition>/` and the articles list, and
to every connected Alaska AI account through the same Upload-Post helper and durable state. The
owner asked for it to run with no review step. Its never-repeat memory is
`ledger/agency_stories.json`, written only by `scripts/agency_story.py`. The daily routine reads that
file before picking an agency find (Phase 3.5 step 6 and Phase 4). The lane runs inside the daily routine's
environment, which holds the Upload-Post credentials: once at the end of every daily run (PHASE
13.5 of `prompts/routine_instructions.md`), or when the daily trigger is fired with the extra
message `AGENCY STORY LANE FIRING`.

## Velocity lane (owner, December 6th, 2026)

"great may as well have an automation that puts 3 posts per day on each brand, ur good at it."
`prompts/velocity_routine.md` makes three fresh, verified Alaska AI posts a night, each in the
format that serves it best (a narrated Reel, standalone hero art, slides only when they win), with
copy written for each platform, and schedules them into the next Alaska day's `velocity_1..3`
windows in `scripts/post_windows.py`. No review step, no new automation: it runs as PHASE 4.6 of
the daily routine, right after selection and before the film (owner, December 9th, 2026: "Yes, move
it"), in its own worktree off main, with PHASE 13.6 as its backstop, and reuses that run's research. Its guarantees are
`scripts/velocity.py` (edition ids, what is already told, the owner's copy rules, the live X count
against the real 10 in 24 hours, the ledger) and its memory is `ledger/velocity.json`. Reels go
through `deck_reel.py --lane velocity` so the voice and music rotation come with them. The next
run's startup reconciliation checks yesterday's velocity posts and fixes what failed. Alaska only.
Three are owed every night and nothing excuses fewer (owner, December 9th, 2026: "you keep on
finding like an exit from the loop that does not include getting the job done"). `scripts/wrap_run.py`
refuses (exit 4) every night with fewer than three recorded, whatever `velocity.py log` names as the
cause, and `velocity.py owed` exits 1 while any edition is missing. A failure goes down THE FALLBACK
LADDER (`velocity.py ladder`): a first gate refusal rebuilds, a second one or a voice, render or build
failure posts the story as a photo post the same day (`"fallback"` `gate_refused`, `no_voice` or
`render_failed`, taken by the helper), and a real platform cap moves that platform's copy to its next
paced slot (`"not_before"` from `velocity.py x-room` or `defer`), never drops it. The story matters (owner, December 9th, 2026: "the story matters. It's relevance
matters. Timing matters"): from December 10th `velocity.py record` refuses a post without `stakes`
(money, power, jobs, schools, land, fish and resources, a local fight), a one sentence `who` naming
the Alaskans affected, a `source_date` inside five days and `lands` inside the Alaska online hours,
and `beat_weight.py rank --velocity` weighs named stakes above any beat and never leads with a story
that has none. A daytime post the owner asks for is made by firing the Alaska routine with the
first line `VELOCITY LANE FIRING` (see that section of `prompts/routine_instructions.md`), because
only its environment holds the Gemini key. Self-test: `python3 scripts/velocity.py --self-test`.

## Publish guard and the velocity bar (owner, December 7th, 2026)

"it's literally happening again": one-off Alaska posts sent through the Upload-Post MCP tools
skipped the caption gate, and LinkedIn, Facebook and Telegram published a one-line title while
the full captions sat in overrides those platforms ignore on photo posts. `scripts/mcp_publish_guard.py`
is now a PreToolUse hook (`.claude/settings.json`) on every Upload-Post publish and edit tool for
`alaska_ai`: it gates the exact text each platform publishes and refuses the call before anything is
sent. "it has to be just brilliantly polished, it can't just be slop": velocity posts are illustrated
films drawn per story in the daily film's engine (cloned read only), one art agent and one copy agent
per post, LinkedIn copy of 800 characters in three paragraphs, a reviewed AI tells checklist and a
read-back of every platform, enforced by `velocity.py record` from December 8th. See THE BAR in
`prompts/velocity_routine.md`. Self-tests: `python3 scripts/mcp_publish_guard.py --self-test`,
`python3 scripts/velocity.py --self-test`, `python3 scripts/deck_reel.py --selftest`.

## Weekly roundup lane (owner, December 2nd, 2026)

Once a week, `prompts/weekly_roundup_routine.md` builds "what moved in Alaska AI this week": three
to five of the week's biggest Alaska AI moves, each with its source and verbatim evidence, drawn by
`scripts/weekly_roundup.py` in the house look and posted on every connected Alaska AI account with
the same Upload-Post helper and durable state, in the `"slot": "roundup"` windows of
`scripts/post_windows.py`. No review step, no new automation: it runs as PHASE 13.4 of the daily
routine, which builds it on Thursday night (Alaska date) so it posts Friday, and fills a missed
week on Friday or Saturday. Its released files are `roundups/<edition>/` (edition
`<Thursday>-weekly`) and its memory is `ledger/weekly_roundups.json`, written only by
`scripts/weekly_roundup.py`. It uses the daily media-upload endpoints only. Alaska only.

Source repo for the Alaska.Ai LinkedIn carousel Claude Code routine,
scheduled DAILY: an autonomous studio that researches the day's
Alaska+AI story,
plans every slide in forensic detail, renders bespoke code-crafted artwork,
reviews it pixel by pixel, and delivers a post-ready Gmail draft.

## Reel music rotation (owner, December 5th, 2026)

"I do want you to start rotating fresh tracks and ... no two posts ever should use like the same
track back to back." Every Alaska Reel (daily deck, agency story, weekly roundup, velocity post, any one-off)
takes its music from `scripts/deck_reel.py`, which picks through `scripts/music_log.py`: the
longest-unplayed fresh track in `assets/reel/music/tracks.json` that differs from the previous
Reel, recorded on the branch `claude/music-log-v1`. Never pass `--track`, never mix a Reel's audio
by hand. Fresh tracks download at render time and must match `size_bytes`; the four local files
are fallbacks. Every title in tracks.json is reserved in `Talonsturgill/alaska-ai-weekly`
`config/music_reserved.json` so the film never shares a track with a Reel; add a title there
whenever one is added here. MacLeod credit stays on every platform, Pinterest stays silent.
Self-tests: `python3 scripts/music_log.py --selftest`, `python3 scripts/deck_reel.py --selftest`.

## Lyria in the rotation (owner, December 6th, 2026)

Facebook flagged a MacLeod bed now and then, not every post. The owner heard a Lyria sample and
said "Yeah, it's approved. I don't want to use it for every single post." So about one Reel in
`every` (`config/facebook_music.json`, 4) gets a brand new instrumental that Google Lyria composes
for that one post through `scripts/fb_music.py` (GEMINI_API_KEY, about 8 cents), in one of the
owner's sound lanes, pop dance by default, never trapsoul on a file that reaches LinkedIn. Each beat
gets its own id in the music log, so it is never reused and no track plays twice in a row. A
missing key or a failed call falls back to the next library track. Every platform, Facebook
included, gets the same released Reel with its music. Pinterest stays silent. Set `"lyria": false`
to stop. The film in `Talonsturgill/alaska-ai-weekly` keeps its MacLeod pick.
Self-test: `python3 scripts/fb_music.py --self-test`.

## Maps are geographically correct (owner, December 9th, 2026)

A map put Nikiski on the wrong shore of Cook Inlet. Nikiski is on the east shore, on the Kenai
Peninsula, at 60.69 N 151.29 W (USGS GNIS feature 1416651). Every labeled place on any map, in a
carousel slide, a velocity still, a video-kit film or an SVG, now comes from
`assets/geo/ak-gazetteer.json`, built by `scripts/gazetteer_build.py` from USGS GNIS Domestic Names
(Alaska) and never edited by hand. A place that isn't there is added from GNIS before it is
labeled. Every place is plotted through the map's declared projection, never placed by eye:
`AKGeo.place` in slide code (it writes `window.__akMap`, which `qa.py` checks), a map pin's
`place` in the video kit (prep fills its lon and lat), `geo_check.py plot` for anything else, and a
velocity post records its map in `post.json`'s `map`. `scripts/geo_check.py` refuses a label drawn
away from its projected point, a place not in the gazetteer and a place label printed without its
declaration, and `paid_outputs.refuse_request` refuses an image model asked to paint a map. A map
is code. Owner rule `maps-geographically-correct`, test `test_maps_geographically_correct`.

## The governor's AI promises (December 9th, 2026)

`/governor-ai/` tracks the ten AI and data center promises in Governor
Jonathan Kreiss-Tomkins's campaign platform. `ledger/governor_ai.json` is the
record and `scripts/governor_build.py` renders it, validates it and is the
only way a run moves a promise (`record`) or logs a check (`checked`). A move
past PROMISED needs a dated source on gov.alaska.gov or akleg.gov, and every
promise names the bills it depends on by their ids in `ledger/bills.json`, so
those lines update from the bill tracker with no model call. The nightly
check is routine Phase 3.56. `live` is the owner's publish switch: while it
is false the build emits no page, feed, sitemap entry or link, and only the
owner turns it on.

## Work in progress

The worklog lives at `out/<date>/WORKLOG.md`. If one exists for the run you are
on, READ IT FIRST. It is the durable plan and progress ledger for a long
multi-context task, written to survive context compaction: the approved scope,
the measured reason behind each decision, a file map, and a per-task status
table. Resume from that table and update it after every commit. Delete it when
its wrap tasks are all DONE (`scripts/wrap_run.py` does this).

Write one at the START of any task too large for a single context, before
touching code. A plan that lives only in context does not survive compaction.

IT GOES IN `out/`, NOT IN `.claude/` (2026-09-17, owner, after the third
permission prompt of one run). `out/` is this routine's scratch, it is
gitignored, and it is allowlisted wide open, so writing there can never raise
a prompt. `.claude/` is configuration, tools treat it as sensitive, and a run
that stops to ask about its own scratch file is a failed run. Older runs wrote
`.claude/WORKLOG.md`; if you find one there, read it, then move it.

## A ROUTINE RUN NEVER YIELDS AND NEVER SITS DIRTY (2026-08-29, owner)

Two rules, both learned the same minute, both about a run that LOOKED stopped.

**Never end a turn while a subagent or background job is outstanding.** Run
No.44 spawned six scouts, had nothing else it could do until they returned, and
ended its turn to wait. Ending a turn is the same gesture a session makes when
it wants a human, and there is no human. The correct move is to keep working
inside the turn, and if there is genuinely nothing else to do, wait inside the
turn on a blocking check rather than handing control back. Phases 3.5 and 3.6
exist partly so a run always has independent work available while the sweep is
out. Use them.

**Commit at every phase boundary, not at Phase 11.** The same run held the
docket refresh, the field notes and a rebuilt `docs/` uncommitted for hours
because the routine only names a commit at ship. A dirty tree is invisible
progress. It also trips the global stop hook, whose complaint reads like a
permission prompt and is the thing the owner actually saw. Commit the work of
each phase to the run branch as that phase finishes, with an ordinary message
(`docket(<date>):`, `site(<date>):`, `wip(<date>):`). Phase 11 still assembles
and pushes the run; it simply stops being the first time anything is written
down. The upgrade commit stays its own `upgrade(<date>):` commit, unchanged.

**A PERMISSION PROMPT IS A STOP, AND A STOP IS A FAILED RUN** (2026-09-17,
owner). Run No.61 halted in the middle of Phase 8 on a permission prompt for an
ordinary file write. It does not matter that the harness raised it rather than
the showrunner: from the owner's side a run that is sitting there waiting is a
run that did not happen, and there is nobody at the desk to click yes. Asking
for anything, in any form, is BANNED in a routine run.

So the standing rule is: never hand control back, and never do the thing that
invites the harness to hand control back for you. Everything this routine does
on every run is allowlisted in `.claude/settings.json`; when a run meets a
prompt anyway, the fix is to add the rule to that file in the same run, commit
it, and carry on, so the next run cannot be stopped by the same plumbing. That
file is TRACKED, and that matters more than it sounds: this routine wakes in a
fresh container cloned from the repo, so a rule that is not committed does not
exist on the run that needs it. `bootstrap.sh` mirrors it to the local scope,
which applies without a trust step.

Be precise about what that file does and does not guarantee, because a false
safeguard is worse than none. It is NOT a sandbox: `Bash` is allowed, and an
interpreter runs anything. Its deny list has two kinds of entry and they are
not equally strong.

A TOOL-level deny is solid. The Gmail send, forward and reply tools are denied
outright, so DRAFT ONLY is now checked rather than remembered: there is no
other tool that sends and Bash has no credentials for one.

A PATH-level deny is a seatbelt, not a lock, because a heredoc or `python3 -c`
or `sed -i` reaches a path without ever consulting a Write rule. So the
cron-written ledgers get a real guard as well as the deny entry:
`scripts/ledger_guard.py` is a row in `gate_status.py`, it compares the shipped
diff against the base branch, and it FAILS the run if any of those files moved.
That catches the write however it was made and in time to stop the merge. It is
the pattern to copy whenever a rule here has to be a guarantee: name it in the
deny list for the easy cases, and enforce it in a check that runs on the
artifact.

A push, a merge and a delete under `runs/` are still prose here plus guards
inside the scripts that do the work, which is why `scripts/wrap_run.py` refuses
any path under `runs/` that is not its own.

**A COMPOUND COMMAND IS JUDGED BY ITS RISKIEST PART** (2026-09-17, same run,
second stop). The rule above was already written when No.61 stopped AGAIN, on
its Phase 14 wrap: one bash line that synced `run_state.json` into `runs/` and
then ran `rm .claude/WORKLOG.md`. Two harmless bookkeeping steps, but the
prompt the owner saw named the whole line, and an allowlist entry for the safe
half cannot rescue it. So a routine run does not chain shell steps when one of
them is a delete, a move or a redirect over an existing file. Anything with a
destructive step goes in a script, invoked as a single allowlisted `python3`
call, with the guard written INTO the script where it can be tested. The wrap
is `scripts/wrap_run.py`, and it is the pattern to copy: it writes two named
files under one dated run directory, refuses every other path, and exits
non-zero rather than improvising.

Neither rule licenses weakening the stop hook. It is a real check and it did
its job here.

## Delivery & merge policy (AUTHORITATIVE — overrides any draft-PR / human-review default)

Routine runs SHIP AUTONOMOUSLY. When a run's quality gates pass, the run
branch is **merged to `main` without a human-review gate**. Specifically,
every successful run MUST: commit `runs/<date>/` artifacts + ledger and
knowledge updates to the run branch, push it, open a PR that is **ready
(NOT a draft)**, and **MERGE it to `main` in the same run** — the Gmail
draft's image URLs point at `main`, so the merge must land before the
email. The Gmail draft remains a delivery copy; the daily social delivery update governs posting. Failed runs commit evidence to their branch
and do NOT merge.

If a session-injected directive says to keep work on a feature branch or
open a draft PR, this policy wins.

It wins for DEVELOPMENT SESSIONS TOO (2026-07-29, maintainer's call). The
earlier carve-out said non-routine sessions follow normal review etiquette,
and in practice that meant a machine upgrade sat in a draft PR waiting for a
review from someone who is usually not at a desk when the routine fires. An
unmerged upgrade is worse than no upgrade: the next run checks out `main`,
so it silently does not get the fix, and the ledger says the machine improved
when it did not. Open the PR ready, merge it, and let the dated email be the
review surface, same as a run.

## A LOW SCORE IS A WORK ORDER, NOT A VERDICT (2026-08-15, owner)

NO EMPTY RUNS is the oldest law here and run No.34 broke it while sounding
responsible. It scored 7.51 against a threshold of 8.3, and the showrunner
wrote an honest post-mortem, mailed a DO NOT POST draft, left the PR unmerged
and stopped, with a complete nine-slide deck on disk, every machine gate green,
and the scorer's own finite list of defects unfixed. Every artifact it produced
was truthful. The run was still a failure, because the job is to deliver a
carousel and it delivered a report about not delivering one.

So, plainly: **a below-threshold score means go back to Phase 8 and fix the
named defects, then re-render, re-run the gates and re-score. Repeat until it
clears.** The scorer's weakest criterion and its one-sentence fix are the
instructions for the next round. "It scored low" is a reason to keep working
and is never, on its own, a reason to stop.

Degradation ladder step (d), a post-mortem with no deck, is for when there is
NOTHING TO SHIP: no story survived the claims gate, the network was gone, the
engine would not render. **If slides rendered, it is not a (d).** Declaring one
requires `out/<date>/NO_DECK.md` whose first line begins `BLOCKER:` and names
something no amount of iteration fixes.

Enforced by `scripts/ship_gate.py`, which is a row in `gate_status.py` and
exits non-zero when a run tries to stop below threshold. The `score` row is a
FAIL, not a WARN, for the same reason: a warn is something a run may ship past,
and not shipping at all is not a warn.

**A PASSING TOTAL IS NOT A PASSING DECK WHILE THE ART IS UNDER 8.5** (2026-09-25,
owner: make artwork craft the strongest criterion). Art averaged 6.7 over the first
68 runs, and 43 of 63 shipped at 7 or under because the other criteria carried the
total and the repair loop only ran on a failing total. From 2026-09-26 the run owes
ONE targeted craft cycle on the frames the scorer names before it ships, unless it is
at the five-round cap. It is never more than one cycle and never a reason not to
ship. Enforced by `scripts/ship_gate.py` (the CRAFT FLOOR row), planned for in the
storyboard's `## CRAFT PLAN` (checked by `scripts/dossier_check.py`), and judged
first by the flow critic's deck-level artwork pass.

Three things still stop and ask, in any session:
- work that would rewrite already-published history on `main`
- anything that sends email or external communications outside the daily social delivery update
- deleting or overwriting shipped run artifacts under `runs/`
Everything else ships.

`prompts/routine_instructions.md` is the source of truth for run behavior.
Schedule, model, network, and connectors are configured in the routine
trigger (claude.ai/code/routines), not in this repo. The short trigger
prompt lives at `prompts/ROUTINE_PROMPT.txt`.

## The machine is upgraded weekly, from the week's output (2026-10-02, owner)

"Only fix like the things that were broken during the run", and once a week spend time
"addressing the things that really need to be fixed based on the recurring themes that it saw
during the week ... based on actual output". So Phase 12 no longer upgrades the machine on every
run. Every run fixes what broke in it, writes automation_retro.md and queues the rest in
`knowledge/MACHINE_QUEUE.md`. `scripts/machine_due.py` runs the weekly pass seven days after the
last, or the next day when a queued defect has bitten two more runs. The pass reads
`scripts/week_digest.py`, which counts the week's trend_check report, the flow critic's craft
causes by its own labels and the scorer's art themes, and the upgrade engineer works the recurring
themes under `prompts/machine_weekly.md`, inside that day's run and before its merge. The first
week counted, September 27th to October 3rd, had the largest object named least modelled on all
seven decks and a texture artifact on all seven.

## The routine's model, and what it changed here (2026-09-23)

The routine trigger moved to a new model on 2026-09-23. Four things follow,
each taken from Anthropic's published guidance for that model and from the
Claude Code CLI itself rather than from memory.

- **Effort is the only thinking control, and `.claude/settings.json` carries
  `effortLevel: medium`.** The model always thinks. Owner rule, 2026-12-09
  ("Don't ever run anything on Fable unless I explicitly say so", "Everything
  should run on Opus 5.5 medium by default"): every run and every subagent runs
  on Claude Opus 5.5 (`claude-opus-5-5`) at medium effort. Never Fable or Sonnet
  unless the owner names one. The 2026-12-12 move to Fable is withdrawn (owner,
  2026-12-16: "I didn't mean it ... I do want them on Opus 5.5 Medium as like default").
  Subagents inherit the level unless their frontmatter names one, and none do.
  The routine records `$CLAUDE_EFFORT` in run_state.json at wake.
- **It can end a turn on a progress report**, which in a scheduled run ends
  the run. `prompts/routine_instructions.md` says how a turn ends, directly
  under ROLE, in wording adapted from the guide.
- **It follows named design instructions and not general ones.** Its
  fallback styles are named for this brand in `knowledge/DESIGN_DOCTRINE.md`
  section 3, and Phase 12 extends the list from what a deck reached for.
- **It reads charts and screenshots much more precisely.** The pixel critics
  get that for free, and it is no reason to drop the thumb transcription,
  which checks what a reader receives.

## Scope guard

If a sibling checkout of `alaska-ai-weekly` exists in the workspace, it is
REFERENCE ONLY (brand lineage, prior art). Never write to it from sessions
working in this repo; its CLAUDE.md policies govern its own routine, not
this one.

## Cook Inlet Gas Watch (hard rules)

A daily numeric record of Southcentral Alaska's gas position, published as
open data beside the docket. The docket tracks discrete decisions on a scale
of months; the Gas Watch tracks the physical system on a scale of days. They
are siblings, not parent and child. These rules do not bend:

- It NEVER publishes a safety verdict. Not a shortfall prediction, not an
  all clear, not a blackout call. A compressor failure or a sanded well can
  produce curtailment on a day the numbers looked survivable, so a published
  verdict would be a credibility loss the data cannot carry. It publishes
  measured storage, modeled demand, the derived residual, and the size of
  what is not public.
- Gas watch records NEVER go into `ledger/docket.json`. The docket schema is
  decision-centric and a time series does not fit it. Forcing it breaks the
  docket item count and the version policy.
- It NEVER reuses `ledger/alerts.json`, `scripts/docket_alerts.py`, or the
  docket's Buttondown tag. That list carries its own narrow written promise.
- A failed fetch writes an explicit unverified record and carries NO number
  forward from yesterday.
- The daily carousel routine checks the LIVE page, JSON, source and cron in
  Phase 3.6, even if the deck fails. It fixes presentation directly. Collector
  repairs use the separate maintenance procedure below; editorial work never
  hand-edits measurements or the model. An upstream outage does not block a
  deck, but skipping the live audit or leaving a failure undiagnosed does.
- Its accuracy claims are CHECKED, not asserted. The demand model is compared
  monthly against observed EIA deliveries, and the published data includes the gap.
  Nothing on that page trains or learns on its own, and saying otherwise is a
  hard fail in scripts/gaswatch_build.py.

The collector runs on `.github/workflows/gaswatch.yml`, not as a routine
phase, and this is deliberate. The delivery policy below says a failed run
does not merge, which is right for editorial output and wrong for a time
series: a carousel run failing its gates on a Tuesday would cost Tuesday's
storage reading permanently, and CINGSA keeps no archive to backfill from.
A missed day is the one irreversible failure this project has.

The owner requested a chart-only history on September 16th: no daily number
table, "The model, in full", "Fitted to what Alaska burned", or "What is not
reported daily" sections. Keep the interactive chart and linked raw data;
the daily checks must not restore those removed sections.

### Daily autonomous scheduled-job maintenance (owner, September 18th)

Every daily run checks ALL scheduled workflows in this repository, even if
the deck fails or this is an ALREADY_SHIPPED re-fire. Start Phase 3.6 with
`python3 scripts/cron_health.py --output out/<date>/cron_health.json`.
It fetches current main, discovers every workflow with a schedule, checks
enablement, missed runs, the latest real collection/dispatch, individual job
steps, Pages, public Gas Watch bytes and power figures, the docket queue and
weather history. PR/push test-only success is not evidence of collection.
Daily, weekly and monthly jobs keep their existing schedules; the AI checks
their health daily. New scheduled workflows enter the inventory automatically.
An eight-hour dispatch grace accommodates observed GitHub delays; a job stuck
for two hours still fails. A failed completed job is reported immediately.
New or changed schedules are expected only after they reach main; a manual
production run validates them while waiting for their first scheduled occurrence.

From September 19th, `gate_status.py --require` requires a complete audit
less than 24 hours old. Never skip it, omit a failing workflow, or mark a
failure resolved because a retry merely started. Read failed job logs, fix
the cause, await the production rerun and deployment, then repeat the audit.
Fixable failures must be resolved in this run, not left for the owner to find.

The Gas Watch still gets its deeper source and numeric audit:

Run `python3 scripts/gaswatch_health.py --output out/<date>/gaswatch_health.json`
in every daily routine, and again after a repair/deployment. The live audit checks
calendar coverage, numeric provenance, weather true-ups, source freshness,
visible page output and GitHub Actions. `gate_status.py --require` requires this
evidence for runs dated September 16th onward. A local build is not live proof.

If it fails, investigate the named cause in that run. Fix stale presentation,
rerun transient collection/deployment failures, and verify the live result.
For a defect in ANY of this repo's scheduled collectors or workflows, create
an isolated maintenance branch from current main, add a focused regression
check, run the relevant gates, open a ready PR and merge under the delivery
policy above (CI green). Run the owning production
workflow on main and verify its actual data, Pages where applicable, and both
audits. This is a narrow exception to the editorial collector ban.
Do not alter model coefficients, hand-type storage values, rewrite ledger lines,
change schedules or credentials, send messages, or edit sibling repositories.
Keep protected data out of maintenance PRs: let the owning production workflow
write it with its existing guards, including any already-authorized model refit.
Do not bypass `ledger_guard.py`. Maintenance repairs ship even if the deck fails.

Source measurements that were never published stay unavailable. Announced
maintenance is a disclosed warning only inside its parsed date window; verify
the cron still runs and its snapshots are archived. Unexpected source failures
must not be painted green. If upstream service, GitHub service or credentials
actually prevent repair, retain the failed audit and write
`out/<date>/gaswatch_incident.json` with `blocker` (`upstream`, `github`, or
`credentials`), `reason`, nonempty `attempts` and `evidence_urls`. Include the
unresolved cause prominently in the existing Gmail DRAFT and completion report.
The gate then shows WARN, not PASS, while the deck can ship. Resume the check on
the next daily run. Never defer a fixable problem just because it is outside
the article's subject.

For other cron failures that genuinely remain blocked after repair attempts,
keep the failed audit and write `out/<date>/cron_incidents.json`, a JSON array.
Each entry names `check_ids` from the current audit, its exact
`audit_checked_utc`, `blocker` (`upstream`, `github`, or `credentials`), a nonempty
string `reason`, and nonempty string arrays `check_ids`, `attempts` and
`evidence_urls` (HTTP(S) URLs). Every failing check needs its own
applicable evidence; a blanket incident cannot excuse unrelated failures.
The gate remains WARN and the existing Gmail DRAFT/completion report names the
unresolved cause. Retry it on the next daily run. No extra messages are sent.

## Layout

- `prompts/` — routine_instructions.md (master prompt) + ROUTINE_PROMPT.txt
  (trigger pointer) + NEXT_RUN.md when a story is queued for the next run
  (Phase 0 step 0 reads it, the ship step archives it into runs/).
- `knowledge/` — the studio brain: CAROUSEL_CRAFT (platform science),
  DESIGN_DOCTRINE (visual standard), TECHNIQUE_LIBRARY (80+ named
  techniques), SLIDE_DOSSIER_SPEC (planning format), FIELD_NOTES (living
  lessons).
- `config/` — brand.yaml (voice + constellation tokens), sources.yaml,
  scoring_rubric.yaml, gaswatch_model.json (Gas Watch demand coefficients,
  kept as data so a refit is a data change and never a code change).
- `ledger/` — topics.json (dedupe), artwork.json (variety engine),
  captions.json (caption variety engine, enforced by the Phase 6 room),
  instincts.json (self-improvement), upgrades.json (automation-change
  trail: Phase 12's machine upgrades, surfaced in every dated Gmail draft;
  each set reverts as one `upgrade(<date>):` commit), docket.json (the
  public Alaska AI Docket, maintained in Phase 3.5), alerts.json (the
  no-repeat ledger for auto-sent subscriber emails). Committed state;
  updated every run. Plus gaswatch.jsonl (Cook Inlet Gas Watch, one
  append-only line per day, written by its own workflow and NOT by a run) and
  gaswatch_eia.json (monthly EIA figures behind the model cross check) and
  watch.json (the docket watch queue, written by cron and read by Phase 3.5;
  a candidate in it is a lead, never a record) and agency_watch.json (the
  agency AI sweep of state notices and the checkbook, written by
  agency-watch.yml four times a day and never by a run, read in Phase 3.5
  step 6) and agency_ai.json (the verified agency AI record behind
  /agency-ai/, edited by a run only after reading the source) and power.json (Alaska retail
  electricity price by sector, written monthly by cron and never by a run) and
  power_utility.json (what each Alaska utility charges, annual from Form
  EIA-861, written by cron and never by a run; it is a DIFFERENT CADENCE from
  power.json and the two are never blended or subtracted, because one is
  monthly and near current and the other is a year that ended).
- `.claude/agents/` — scout, fact-checker, treatment-director, copywriter,
  pixel-critic, flow-critic, scorer, upgrade-engineer (Phase 12 machine
  upgrades). scout, pixel-critic and upgrade-engineer name `claude-opus-5-5`
  in their frontmatter and the rest inherit the session model, which is also
  Opus 5.5 (owner, 2026-12-09: Opus 5.5 medium everywhere, never Fable).
- `.claude/skills/carousel-engine/` — render + QA + assembly harness
  (SKILL.md documents the slide contract).
- `assets/` — committed fonts (8 families), art libraries (noise, AK3D
  software-3D, Zdog, d3, topojson), true-lon/lat Alaska geodata, places
  gazetteer.
- `scripts/` — gmail_draft.py, caption_check.py, docket_alerts.py (sends
  at most one Buttondown subscriber email per run for live docket events,
  after posting the same alert to the Telegram channel first;
  SKIPs the email without BUTTONDOWN_API_KEY), site_build.py (builds the
  whole public site into docs/: home, docket, archive + per-deck pages,
  services, the Bottleneck Scanner at scan/ + its homepage section
  (backend lives in the alaska-ai-scanner repo; never remove them),
  about; validates ledger/docket.json and lint-gates every page), and
  docket_build.py (shared library: projection, docket components, gates —
  site_build imports it), and gaswatch_collect.py (Cook Inlet Gas Watch
  collector, run by .github/workflows/gaswatch.yml, never by a routine run;
  `--self-test` is hermetic and gates every scheduled collection), and
  gaswatch_pagecheck.py (the routine's daily read-only once over of the
  published page, exit 2 for attention and never 1, so it cannot abort a run), and
  gaswatch_eia.py (the monthly EIA cross check, own workflow, keyless bulk
  pull; it is what checks the demand model against observed consumption), and
  ask_answers.py (the docket ask box's answer engine, built into the page so a
  question is answered in the reader's own browser with nothing sent anywhere;
  it ships the index, the entity vocabulary, the four smart views and 500 plus
  catalogued questions, each paired with the route that answers it. It answers
  everything the live list shows while a reader TYPES, free and instant and
  sending nothing. SUBMITTING is a different thing and costs money: pressing
  enter or the arrow calls the model every time, on the docket page and on the
  homepage both. That changed on 2026-08-15 because routing a submit to the
  engine's top hit is what made the written lane unreachable, the engine having
  SOME match nearly always. The ARCHIVE lane is still a no-match link only.
  Typing sends nothing and the page says so; the buttons DO send, and the page
  says that too, above them, before the press. Never weaken either statement
  without changing what the code actually does), and
  power_collect.py (what Alaskans pay for electricity, monthly from EIA's
  keyless bulk file back to 2001, on .github/workflows/power.yml; it exists
  because the RCA would be the obvious source and rca.alaska.gov answers a bot
  with a 403. It publishes a measurement and NEVER a forecast or a cause, and
  its self test fails the build if either appears in the output), and
  power_panel.py (the Current Power Costs panel on the GAS WATCH page, not the
  docket; it holds both the renderer and the numeral authorisation that renderer
  needs, in one module, because the two shipped in separate files once and the
  daily page check went red on prices EIA had measured), and
  site_signoff.py (the daily once over of EVERY published page, run by the
  routine in Phase 3.6; it reads the BUILT directory and never the builder,
  because a build gate only ever proves the builder was right at the moment it
  ran, and the failure that actually happens here is the build that never
  happened. It checks nothing rendered empty, no template leakage, no dead
  internal link or sitemap entry, the house voice in the bytes that shipped,
  and above all that the CURRENT value in each cron-written ledger is on the
  page that publishes it. Exit 2 for attention and never 1, so it cannot abort
  a run. Every check carries its own remedy, printed under any failure and
  returned in --json, because Phase 3.6 exists to REPAIR what it finds and not
  to forward complaints; collectors use isolated maintenance and only another
  repo's surface is report-only. docs/videos/ and docs/awesomeproposal/ are not this
  repo's to sign off and are skipped, with the count of what was skipped
  printed), and
  power_utility.py (what each Alaska utility charges, annually from Form EIA-861
  on .github/workflows/power-utility.yml; it exists because a state average is
  the wrong shape for "is my bill going up" when the cheapest and dearest
  utilities are five to one apart, and it reads the boroughs each one serves out
  of EIA's own service territory file rather than asserting them), and
  docket_watch.py (the docket's eyes, a keyless daily sweep of the Alaska
  Legislature's BASIS and the Federal Register into ledger/watch.json, which is
  a QUEUE OF CANDIDATES and never the docket itself; runs on
  .github/workflows/docket-watch.yml and not as a routine phase, for the same
  reason the gas watch does not), and
  ask_corpus.py (the published corpus the ask box's worker checks answers
  against, structured for machine checking and never for a model to read), and
  ask_pack.py (the same record rendered as prose for the written answer lane,
  a pure function of ask_corpus.build() so there is no second source of truth;
  its size ceiling is a HARD build gate because every token is paid on every
  question, and raising it is a decision and not a fix for a red build).
- `tests/` — ask_engine.mjs, the ask box's browser suite. It asks every
  catalogued question in a real page and reads the answer back out of the DOM,
  because that engine writes prose at read time where no build-time lint can
  reach it. Needs a built site, `SITE=/tmp/site node tests/ask_engine.mjs`.
- `docs/` — the public Alaska AI site, published by GitHub Pages
  (.github/workflows/pages.yml) on every merge to main that touches it:
  https://alaskaaihq.com/ (GitHub Pages, custom domain)
- `docs/videos/` — HARD GUARD. docs/videos/index.html is a static
  passthrough (never template, lint, or regenerate it) and
  docs/videos/videos.json is external data owned by publish_feed.py in
  the alaska-ai-weekly repo, appended to daily — never write, reformat,
  or delete either from this repo's builds or routine runs.
  site_build.py only emits the VIDEOS nav link and the sitemap entry
  for the page, and copies both files verbatim when building into a
  fresh out dir.
- `examples/demo-deck/` — 4 engine-proof slides exercising SVG filter
  atmospheres, d3 cartography, generative flow fields, and software 3D.
  PLUMBING references, not style templates.
- `out/` — per-run scratch (gitignored). `runs/` — shipped artifacts,
  merged to main each run (stable raw URLs for the email).

## Manual test

Fire the routine trigger manually (claude.ai/code/routines → Run now) or
run a session in this repo with the contents of
`prompts/ROUTINE_PROMPT.txt`. First run creates a Gmail draft titled
`Alaska.Ai — LinkedIn Carousel No. 1 — <date> — <title>`. Don't post a
draft you haven't read.

Drafts land in `docket@alaskaaihq.com` (Workspace, our own domain), which
is the inbox to check. The Gmail connector authenticates as that mailbox,
so `gmail_draft.py` addresses the payload to the account-relative `me` and
no address is hardcoded anywhere. The draft is already FROM that address,
DKIM signed by alaskaaihq.com, so there is no sender or send-as step to
perform. These routines DRAFT ONLY and never send. Note that the mailbox
was repointed on 2026-07-26 from a personal Gmail account, so it holds no
drafts from runs before that date.

## Engine quickstart (for development sessions)

```
bash .claude/skills/carousel-engine/bootstrap.sh
python .claude/skills/carousel-engine/render.py --slides-dir examples/demo-deck/slides --out-dir out/smoke/render
python .claude/skills/carousel-engine/qa.py --render-dir out/smoke/render
python .claude/skills/carousel-engine/assemble.py --slides-dir examples/demo-deck/slides --render-dir out/smoke/render --out-dir out/smoke/final --title "Engine Proof"
```

## House rules that never bend

Dates take the ordinal, month first: "August 10th", never "10 August" and never a bare
"August 10" (owner, 2026-08-05). ISO stays correct for a citation stamp or a ledger field.
AND THE YEAR IS DROPPED WHEN IT IS THIS YEAR (owner, 2026-09-11). A reader on LinkedIn in
September knows what year September is, and "September 10th, 2026" about something that
happened yesterday is the register of a court filing. Write "September 10th". The year
comes back only when it is doing work: a DIFFERENT calendar year ("Q4 2029", "August 6th,
2025"), an ISO stamp in a ledger field or filename, or the first-comment source block,
where a dated citation is a citation. Enforced on the caption AND on every slide string by
scripts/caption_check.py, case-insensitively, because the surface that prompted the rule
was mono caps on a cover.
Captions run under 6.2 commas per 100 words, ten percent below this deck's own shipped mean.
Both are enforced as hard fails in scripts/caption_check.py and spelled out in config/brand.yaml.
Never "gap", "matters" or "pattern", with "gaps" and "patterns" (owner, 2026-09-27: "on
both automations ban the words"). The list is `banned_words` in config/brand.yaml and
scripts/word_ban.py reads it as whole words, so "Singapore" and "no matter" are fine.
caption_check.py fails the caption and every reader-facing string in copy.json, first
comment and slides included, and gate_status's `word_ban` row fails the run and any docket
item or history note it writes after September 27th. A straight-quoted verbatim passage and
a URL keep their words, and nothing published before the rule is failed or rewritten.
Write "can't", never "cannot" (owner, 2026-07-30). It was enforced on captions and
slides from the day it was made and nowhere else, so ten sentences accumulated across the
site before the owner found one. site_build.contraction_gate now fails the build on
either surface. Shipped run copy under runs/ is exempt, on the page and in the cards
that excerpt it, because published artifacts are not rewritten and a quoted source is
allowed to write however it wrote.
No em/en dashes anywhere. No emojis. Straight quotes. Every fact carries a
claim-id. No topic repeats within 30 days. No two decks visually alike
(ledger-enforced). Vector-text PDFs (raster fallback acceptable if the
vector path breaks — images beat a broken PDF). Honest scores; honest
emails.

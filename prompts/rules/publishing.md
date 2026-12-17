# What may be posted, where, when and how, for every Alaska post

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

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

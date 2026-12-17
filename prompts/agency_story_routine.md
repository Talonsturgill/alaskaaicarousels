# ALASKA.AI — AGENCY STORY LANE (ROUTINE, THREE TIMES A DAY)

## Why this exists (owner, December 2nd, 2026)

The owner, on a call: "as we continue to have our data set built out through like the agency
stuff, when you see stuff like that, like if something comes through and it's new, then just do a
story on it and post it everywhere." And: "Just focus on making such a good publication that people
want to do our stories. And you do that through like building out original stories."

So this lane watches the agency AI tracker (`ledger/agency_ai.json`, `ledger/agency_watch.json`,
the data behind https://alaskaaihq.com/agency-ai/). When something new comes through that is a real
story, it verifies it against the state's own record, builds a short original Alaska AI deck in the
house style, ships it to the site, and publishes it on every connected Alaska AI account. Fully
autonomous. There is no human review step and nobody is at the desk when it runs.

ALASKA ONLY. Texas AI Docket is a separate publication with separate accounts. Never read, touch,
post to or mention its repos, profile (`default`) or accounts.

CLAUDE.md in this repo is the law above this file (its index points to the full rules in
`prompts/rules/run.md`, `prompts/rules/lanes.md` and `prompts/rules/publishing.md`), including
A ROUTINE RUN NEVER YIELDS, the
delivery and merge policy, and commit at every phase boundary. Where this file says "the daily
routine", it means `prompts/routine_instructions.md`, and every section of it named below applies
here word for word unless this file says otherwise.

## The rules that make this lane safe to run alone

1. **Only new, only once.** `python3 scripts/agency_story.py candidates` is the only way a find
   reaches this run. It drops everything that was on the record before December 2nd, 2026 (the
   baseline), everything already published as a story by this lane or by the daily carousel, and
   everything a run already read and passed on. Never pick a find it did not list. Never post a
   second story on a record that already has one (the script refuses it), except a follow-up it
   lists as `followup`.
2. **The newsworthiness floor is the script's. The editorial call is yours.** The shortlist is
   what cleared the floor. You still decide whether it is a story (step 3 below). When it is not,
   record that with `agency_story.py pass` so it never comes back. A run that publishes nothing
   because nothing was a story is a correct run.
3. **At most two lane stories per Alaska day, and at most one per run.** `cap_spent: true` means
   stop. One story per run keeps a run inside its time and keeps the feed from bunching.
4. **Every fact is checked against the source document the entry cites,** read in full by you in
   this run. The sweep's text is a lead, never a source. A number that is not in the source is not
   in the story.
5. **Never repost.** Social delivery uses the same helper, durable state branch and history
   reconciliation as the daily routine. The edition identity is
   `<Alaska date>-agency-<record id>`, so a re-fired run reconciles instead of posting again.
6. **Leave room for the daily posts.** X allows 10 posts per rolling 24 hours on this profile and
   the daily deck (4 X posts) and the daily film (3 X posts) post there too. See X budget below.
7. **Nothing else changes.** No account, connection, pin, schedule, credential or permission
   changes. No email is sent. The cron-written ledgers are read only (daily routine rule 19). This
   lane writes `ledger/agency_ai.json` (verified records, as the daily routine's Phase 3.5 step 6
   allows), `ledger/agency_stories.json` (only through `scripts/agency_story.py`), `stories/<edition>/`
   (only through `agency_story.py ship`), `ledger/captions.json` through `caption_check.py`, and
   `docs/` through `site_build.py`.

- VOICE MODE (owner, December 6th, 2026). Before writing copy, run
  `python3 scripts/voice_mode.py pick --edition <this post's edition id>` (add `--somber` for a
  death, disaster or safety story). When it says `voice: true`, write the copy for the platforms it
  lists in the voice described under VOICE MODE AND COMMENT PLAYBOOK in
  `prompts/routine_instructions.md`, loosest on X, never on LinkedIn or Pinterest. In any voice,
  never say or hint how big the newsroom is or how the work gets done, never play the brand down,
  and never use slang. The helper refuses copy that does.

## Schedule and identity

The lane runs inside the daily "Alaska AI Docket" routine, because only that routine's
environment holds the Upload-Post credentials: once at the end of every daily run (its PHASE 13.5),
and whenever that trigger is fired by hand with the extra message `AGENCY STORY LANE FIRING`.
When fired by hand, if `runs/<today>/run_state.json` shows
the daily carousel still in progress, or a branch `claude/agency-story-*` from another run has an
open PR, wait for it inside the turn (poll every 2 minutes, up to 40 minutes). If it is still busy,
log `blocked` with the reason and end, because two runs writing main at once is worse than a story
a day later.

Scratch lives in `out/agency/<edition>/`, which is gitignored and allowlisted like `out/<date>/`.

## Phase 0 — Wake (about 5 minutes)

1. `git fetch origin main && git checkout -B main origin/main`. Run
   `bash .claude/skills/carousel-engine/bootstrap.sh` the way the daily routine's Phase 0 does.
2. Social preflight exactly as the daily routine's DAILY SOCIAL DELIVERY section, Route and startup
   preflight: `read users`, `read facebook-pages`, `read linkedin-pages`, both pin reads, the
   `connected` check, and `state --repository Talonsturgill/alaskaaicarousels --initialize`. A
   preflight failure blocks social writes only. Production and the site still ship.
3. `python3 scripts/agency_story.py candidates`. Save the output to `out/agency/candidates.json`.
   - `cap_spent: true`: run `agency_story.py log --outcome capped --note "<n> stories today"`, then
     go to Wrap.
   - Empty `shortlist`: log `none` with a one-line note (how many entries were below the bar), then
     go to Wrap. Do not open sources and do not build anything.
   - The shortlist already leaves out every find a daily carousel, a Dispatch video or an earlier
     story told (owner, December 2nd, 2026: the trackers have to know what Alaska AI covers).
     Those sit in `below_bar` with `covered_by` naming the story. They are not new, so never build
     on one. New money on a covered record still comes through as a `followup`.
   - `coverage_error` present: the record of what Alaska AI already published could not be read,
     so no find can be shown to be new. Log `blocked` with the error, publish nothing, go to Wrap.

## Phase 1 — Read and decide (at most three candidates)

Take shortlist entries in order, at most three, until one is a story.

1. **Read the source in full.** For a `record`, open every source URL on the record. For a
   `notice` or `unread_notice`, open http://notice.alaska.gov/<id> and every attachment, and read
   the AI language in full. For `payments` or `followup`, query the checkbook rows themselves
   (Checkbook Alaska, Socrata dataset qdjq-crxc, the same query `scripts/agency_watch.py` makes) and
   find what the payment buys (the contract, the program page, the agency's own notice) from
   primary sources. The SOURCE FETCH SCOPE section of the daily routine applies.
2. **Make it a record first.** A `notice`, `unread_notice` or `payments` lead becomes a verified
   record in `ledger/agency_ai.json` exactly as the daily routine's Phase 3.5 step 6 says (fields,
   house style, `payment_match`, never typing an amount the checkbook does not show). If it is not
   AI (an acronym, a passing mention, an internal account code), add it to `not_ai` there instead,
   run `agency_story.py pass --key <key> --why "<why>"` with `--payment-keys` for payments, and take
   the next candidate. Run `python3 scripts/agency_build.py` after any edit.
3. **The editorial test.** It is a story only if all of these hold, and you write each answer in
   `out/agency/<edition>/selection.md`:
   - A reader learns something concrete and new: who in state government is buying or using what
     AI, for how much, for whom, by when. Name the one fact an Alaskan would repeat to a coworker.
   - It is Alaska's own record and nobody else has reported it, or our record adds a fact the
     coverage did not have. Search the news for it before you decide.
   - It is not a repeat. Run `python3 scripts/dedupe_check.py --entities "<agency, vendor,
     program>" --keywords "<keywords>"` and read every LIKELY DUPLICATE in full. A topic the daily
     carousel covered in the last 30 days is a pass, unless this find is material new money or a
     status change, which goes out as an update and says so on the cover.
   - It passes the SEVEN DAY STORY RULE (owner, December 7th, 2026). Run
     `python3 scripts/story_guard.py check --headline "<headline>" --text "<two lines with the lead fact>" --entities "<names>" --keywords "<terms>" --sources "<primary urls>"`. REPEAT is a pass. Only a major new development may
     go out, recorded with `python3 scripts/story_guard.py override --edition <edition id> --date <YYYY-MM-DD> --url <primary https source> --what "<the development>" --why "<why it is major>"`. The publish step checks again and refuses a repeat.
   - There are at least three verified claims for it, at least one from a primary state document.
   When it fails, run `agency_story.py pass` with the reason in one plain sentence (no colon,
   semicolon or dash) and take the next candidate. When all candidates fail, commit what Phase 1
   wrote (records, not_ai entries, passes), log `passed`, and go to Wrap.
4. **Identity.** The edition is `<Alaska date>-agency-<record id>`. For a follow-up, append
   `-update` and set `"type": "followup"` in the story JSON later.

Commit after this phase on branch `claude/agency-story-<edition>` (`wip(agency):`), per CLAUDE.md.

## Phase 2 — Claims

Follow the daily routine's PHASE 3 — CLAIMS for this one story: spawn `fact-checker` with the
sources you read, persist its JSON to `out/agency/<edition>/claims.json`, and run
`python3 scripts/claims_check.py --file out/agency/<edition>/claims.json` until it exits 0. Every
number on a slide and in any caption appears in a claim with its source and verbatim text.

## Phase 3 — Copy and art (a short deck)

View scorecard (owner, December 3rd, 2026). Before writing the copy, read `ledger/views/scorecard.json`
(written by the daily run's Phase 3.7, public copy at alaskaaihq.com/views.json). Among choices that pass
every rule above, keep length near the winning band. The first line is number first on every post
(owner, December 6th, 2026). A hard number from the claims in its first six words on Facebook, Instagram,
TikTok, X, Threads, LinkedIn and Bluesky, never a question, and the Reel's first spoken line opens with it
too. Instagram's caption is at most 55 words. Pinterest titles stay keyword first. No post calls Alaska AI
the best, the only or number one. The upload helper and the narration lint refuse each of these. On an
`explore` day (`today.mode`) test one unproven length, format or beat instead.
It is a tie-break only: sourcing, claims and every gate come first. If the file is missing or more than
3 days old, carry on without it.


The format is a short deck of 5 to 7 slides. It is a news story told fast, not the daily
showpiece, and it is held to the same house standard.

- Slide 1 is the cover and carries the single most concrete fact (the agency, the thing, the
  number). Slides 2 to 4 carry what it is, what it costs or commits, and who it reaches. One slide
  gives the context that makes it land (an earlier count, a comparison, the policy it sits under),
  only from claims. The last slide says what happens next (a date, a decision, a vote) and that
  Alaska AI tracks it at the agency AI page, with no link drawn on the slide.
- Copy follows the daily routine's PHASE 6 — COPY CHAMBER, brand rules in `config/brand.yaml`,
  and the owner's rules for anything published: no em dash, en dash, semicolon or colon, never the
  words "pattern", "gap" or "matters", never "it's not X, it's Y", "can't" never "cannot", month
  first ordinal dates. Use the `copywriter` and `caption-critic` agents as Phase 6 does. Write
  `copy.json` (with `document_title` and `deck_summary_line`), `caption.txt` and
  `deck_summary.txt`, then run `python3 scripts/caption_check.py --copy out/agency/<edition>/copy.json`
  and `python3 scripts/style_lint.py --file out/agency/<edition>/copy.json --json-field .` until
  both pass.
- Art follows the daily routine's PHASE 7 — ART BUILD and `.claude/skills/carousel-engine/SKILL.md`
  in full: bespoke HTML slides in `out/agency/<edition>/slides/`, then
  `python .claude/skills/carousel-engine/render.py --slides-dir out/agency/<edition>/slides --out-dir out/agency/<edition>/render`
  and `python .claude/skills/carousel-engine/qa.py --render-dir out/agency/<edition>/render` until
  qa exits 0, then `python3 scripts/copy_sync_check.py --copy out/agency/<edition>/copy.json --render-report out/agency/<edition>/render/render_report.json`.
- Review follows the daily routine's PHASE 8 — PIXEL REVIEW with `pixel-critic` on every slide and
  `flow-critic` on the deck, capped at three rounds for this lane. Fix what the critics name.
  A LOW SCORE IS A WORK ORDER (CLAUDE.md): a deck that rendered ships after its fixes.
- Assemble with `python .claude/skills/carousel-engine/assemble.py --slides-dir out/agency/<edition>/slides --render-dir out/agency/<edition>/render --out-dir out/agency/<edition>/final`
  and copy its `carousel.pdf` beside copy.json.

Commit at the end of the phase (`wip(agency):`).

## Phase 4 — Ship to the site and merge

1. `python3 scripts/agency_story.py ship --edition-id <edition> --render-dir out/agency/<edition>/render --files-dir out/agency/<edition> --social-out out/agency/<edition>/social`.
   It copies frames only, encodes WebP, writes og.jpg and the 1080x1350 JPEGs used for social.
2. Write `out/agency/<edition>/story.json`:
   `{"edition_id", "record_id", "by": "agency-lane", "published": "<Alaska date>", "headline", "dek",
   "body": [3 to 6 short paragraphs, every fact from claims.json], "slides": <n>, "keys": [the
   candidate key and every notice key it covers], "payment_keys": [checkbook keys it covers]}` plus
   `"type": "followup"` for a follow-up. Headline and dek obey the copy rules. Then
   `python3 scripts/agency_story.py cover --story out/agency/<edition>/story.json`. A refusal is a
   fix-and-retry, never a reason to edit the script.
3. Add one dated history line to the record in `ledger/agency_ai.json` saying the story published,
   then `python3 scripts/agency_build.py`, `python3 scripts/agency_story.py --self-test` and
   `python3 scripts/site_build.py --date <Alaska date> --out docs`.
4. Commit (`agency story(<edition>):`), push the branch, open a ready PR (never a draft), and merge
   it once its checks pass, per CLAUDE.md's delivery and merge policy. A red check that this
   change caused is fixed on the branch. A red check this change did not cause (a site freshness
   or docket check) never holds a story: merge past it, as the owner ruled on December 1st, 2026.
   If main moved, rebase and rebuild `docs/` before merging.

## Phase 5 — Publish everywhere

Follow the daily routine's DAILY SOCIAL DELIVERY section in full, with these differences only:

- Edition identity is the story's edition, and the released media is `stories/<edition>/`
  (`slide-NN.webp`, `carousel.pdf`) plus the JPEGs from step 1 of Phase 4. Verify their SHA-256
  against what you upload.
- LinkedIn gets the PDF document with the tagged caption and the subscribe comment
  (`?c=li`). TikTok gets the photo carousel. Instagram, Facebook and YouTube get the story's Reel,
  which from December 9th, 2026 is a planned, coded film made through the director's room, never
  the slides swiped on a timer (owner, December 8th, "I need a bullshit slideshow to never be
  made"). Open the room with `python3 scripts/director_room.py init <edition> --lane agency` as soon
  as Phase 2's claims are in, so the edit loop can finish the same day, and follow THE DIRECTOR'S
  ROOM AND THE EDIT LOOP at the top of the daily routine. The voice is locked first, then the plan
  and the room, the render only after `approved`, and `cut` until it passes. Write `out/agency/<edition>/narration.json` exactly
  as THE VOICE in the daily routine says and voice and mix the film with `scripts/deck_reel.py
  --film ... --copy out/agency/<edition>/copy.json --lane agency --edition <edition>` (music,
  the end card credit and the Gemini voice come with it, and never pass `--music`, `--track` or
  `--follow`). The helper refuses a video with no passing verdict for its SHA-256. A blocked film is
  rebuilt the same day, never skipped and never swapped for slides because it scored low. X gets ONE post, never a thread
  (owner, December 2nd, 2026): the cover and the next three slides, four images at most. The
  helper refuses more than 4 images and any `x_thread_image_layout` on Alaska X. Threads, Bluesky, Pinterest, Telegram and
  Discord post when the connected check says `CONNECTED`. No Stories.
- Every caption is written fresh for its platform from the claims, by the platform rules in that
  section. No caption carries a follow line (owner, December 3rd, 2026). The first line
  of each opens with the record's hard number in its first six words (the dollar amount, the
  count or the date) and says plainly that this comes from the state's own record.
- **Window slot.** Every manifest of this story carries `"slot": "news"`, or `"slot": "news_2"`
  when another agency edition's receipts already hold `news` on this Alaska day, exactly as that
  section's "Agency-find stories" paragraph says. When both are taken, log `blocked` with "both
  news slots taken today" and leave the story for the next run. Scheduled receipts count as
  delivered once their job is confirmed, and the next daily run reconciles them.
- **X budget.** Before the X dry run, count X posts for `alaska_ai` in the rolling 24 hours the way
  that section's X cap rule says: provider history, plus scheduled X receipts in the social state,
  plus the film routine's 3 daily X posts (the times are in `scripts/x_series.py`). The daily X
  series (film 3, deck 4) leaves room for two agency stories and one post of headroom. If posting
  this story would leave fewer than 1 of the 10, mark X BLOCKED with "held for the daily posts"
  and post everywhere else. Do the same when the daily deck's 4 X posts are not yet scheduled
  for this Alaska day and this story would leave fewer than 5.
- Run the dry run for every manifest, then publish, poll and reconcile exactly as that section
  says. A platform problem never blocks another platform.
- There is no Gmail draft in this lane. The delivery record is the social state branch, provider
  history and `out/agency/<edition>/social_delivery.json`.

## Wrap

1. `python3 scripts/agency_story.py log --outcome <published|partial|none|passed|capped|blocked> --note "<one line>"`.
   `partial` means the story shipped but a required destination is FAILED, BLOCKED or UNKNOWN.
2. When anything under `ledger/`, `stories/` or `docs/` changed and is not on main yet (a quiet
   run's log line, passes, not_ai entries, new records), commit it on
   `claude/agency-story-log-<Alaska date>-<HHMM>`, open a ready PR and merge it once checks pass.
3. End with a short final message: the outcome, the story headline and edition if one shipped,
   each platform's status on its own line, and anything passed with its reason. Never end the
   turn while a subagent or background job is outstanding.

## Failure protocol

A missing tool, a refused fetch or a provider outage is a reason to try another route (another
primary source, the state's other copy of the document), never a reason to publish an unverified
fact. If the story cannot be verified, pass it with the reason. If the deck cannot render after
real attempts, write `out/agency/<edition>/NO_DECK.md` starting `BLOCKER:`, log `blocked`, commit
the records you verified and end. Never fake a post, a receipt or a claim.

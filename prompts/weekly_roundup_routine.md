# ALASKA.AI — WEEKLY ROUNDUP LANE (THURSDAY NIGHT, POSTS FRIDAY)

## Why this exists (owner, December 2nd, 2026)

The owner, on a call: "I like the idea of like what moved in AI this week as a post for each
brand ... You figure it out how to do it, how what is best."

So once a week this lane builds one short, scannable deck called "what moved in Alaska AI this
week": a cover that lists the week's three to five biggest Alaska AI moves, one slide per move with
its source, and an optional slide of dated next steps to watch. It posts on every connected Alaska
AI account, tuned to each platform. Fully autonomous. There is no human review step and nobody is
at the desk when it runs.

ALASKA ONLY. Texas AI Docket is a separate publication with separate accounts and its own roundup.
Never read, touch, post to or mention its repos, profile (`default`) or accounts.

CLAUDE.md in this repo is the law above this file (its index points to the full rules in
`prompts/rules/run.md`, `prompts/rules/lanes.md` and `prompts/rules/publishing.md`), including
A ROUTINE RUN NEVER YIELDS, the
delivery and merge policy, and commit at every phase boundary. Where this file says "the daily
routine", it means `prompts/routine_instructions.md`, and every section of it named below applies
here word for word unless this file says otherwise.

## The rules that make this lane safe to run alone

1. **Once a week, never twice.** `python3 scripts/weekly_roundup.py due` decides. The run whose
   Alaska date is a Thursday builds the roundup for the seven Alaska days ending that Thursday, so
   it posts in Friday's windows. A Friday or Saturday run builds it only when that week's roundup
   is still missing and no run settled the week. A run that logged `none` (fewer than three real
   moves) settled it, so Friday and Saturday never research that week again. The edition is `<that Thursday>-weekly`, and `weekly_roundup.py record`
   refuses a second roundup for a week.
2. **Every claim is sourced and checked.** Each move names its source and carries `evidence`, a
   verbatim passage you copied in this run from that source, read in full. `weekly_roundup.py
   check` refuses any number on a slide that is not in its evidence. The repo's records are leads
   that tell you where to look, never the source. A move whose source you could not read in full
   this run is dropped.
3. **Only this week, only real moves.** A move happened inside the week (a vote, a filing, a
   contract, a payment, a decision, a published rule, a hearing held, a new tool in use). A
   scheduled future date belongs on the watch slide, never as a move. Three moves is a fine week.
   Never pad. When fewer than three real moves happened, publish nothing, log `none` and say so.
4. **Never repost.** Social delivery uses the same helper, durable state branch and history
   reconciliation as the daily routine, with the edition identity above, so a re-fired run
   reconciles instead of posting again.
5. **Its own windows.** Every manifest carries `"slot": "roundup"`, and only this edition may use
   it (the helper refuses anything else). The roundup windows in `scripts/post_windows.py` sit
   clear of the film, deck and agency slots on every platform.
6. **Nothing else changes.** No account, connection, pin, schedule, credential or permission
   changes. No email is sent and no Gmail draft is made. The cron-written ledgers are read only.
   This lane writes `ledger/weekly_roundups.json` (only through `scripts/weekly_roundup.py`),
   and `roundups/<edition>/`.

- VOICE MODE (owner, December 6th, 2026). Before writing copy, run
  `python3 scripts/voice_mode.py pick --edition <this post's edition id>` (add `--somber` for a
  death, disaster or safety story). When it says `voice: true`, write the copy for the platforms it
  lists in the voice described under VOICE MODE AND COMMENT PLAYBOOK in
  `prompts/routine_instructions.md`, loosest on X, never on LinkedIn or Pinterest. In any voice,
  never say or hint how big the newsroom is or how the work gets done, never play the brand down,
  and never use slang. The helper refuses copy that does.

## Schedule and identity

The lane runs inside the daily "Alaska AI Docket" routine as its PHASE 13.4, after the Gmail draft
and before the agency story lane, because only that routine's environment holds the Upload-Post
credentials and the owner asked for no new daily automation. On most days `due` says no and the
lane costs one command. Scratch lives in `out/roundup/<edition>/`, which is gitignored.

## Phase 0 — Due (about 2 minutes)

1. `git fetch origin main && git checkout -B main origin/main`.
2. `python3 scripts/weekly_roundup.py due > out/roundup/due.json` (make the folder first). When
   `due` is false, stop here and go back to the daily routine. A day that is not roundup day logs
   nothing.
3. The daily routine's startup social preflight already ran in this run. If it failed, social
   writes are blocked for this lane too. The roundup still ships to the repo.

## Phase 1 — Leads and reading (about 25 minutes)

1. `python3 scripts/weekly_roundup.py leads > out/roundup/<edition>/leads.json`. It lists what the
   repo's own records say moved this week: daily decks, agency stories, agency AI record changes,
   docket item updates and bills that moved, each with its sources.
2. Search the news for the week too, at most eight searches, Alaska only: Alaska AI policy, the
   Legislature and AI, state agencies and AI, data centers and power in Alaska, AI in Alaska
   schools, the University of Alaska and AI, Alaska Native corporations and AI, and the week's
   biggest Alaska AI name from the leads. The SOURCE FETCH SCOPE section of the daily routine
   applies.
3. Rank the candidates by how much they change things for Alaskans: money committed, rules
   adopted, votes taken, land or power decided, people reached. Prefer what Alaska's own record
   shows over coverage. Keep the top three to five that happened this week.
4. For each one you keep, open its primary source and read it in full. Copy a verbatim passage of
   at least 40 characters that holds every number you will write about that move into its
   `evidence`. If a source will not open, try the state's other copy of the document, then drop
   the move.

Nothing durable changes in this phase, so there is nothing to commit. Scratch never goes in a
commit.

## Phase 2 — Write it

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


Write `out/roundup/<edition>/roundup.json`:

```
{"edition_id": "<edition>",
 "cover": {"headline": "What moved in Alaska AI this week"},
 "summary": "<one plain sentence for the social captions>",
 "items": [{"tag": "<2 or 3 word section label>", "short": "<cover index line, 34 characters at most>",
            "lead_key": "<the lead key from leads.json, or news:<short slug>>",
            "headline": "<what happened, one sentence>", "body": "<why it counts for Alaskans, 1 or 2 sentences>",
            "source_name": "<who published the source>", "source_url": "<the page you read>",
            "evidence": "<verbatim passage>"}],
 "watch": [{"date": "YYYY-MM-DD after the week", "what": "<the next step>", "source_url": "<where it says so>"}]}
```

- The cover headline may change to name the single biggest move, as long as every number in it
  appears in some item's evidence. Order the items biggest first.
- Copy follows the owner's rules for anything published: no em dash, en dash, semicolon or colon,
  never the words "pattern", "gap" or "matters", never "it's not X, it's Y", "can't" never
  "cannot", month-first ordinal dates ("December 4th"), plain words a busy Alaskan reads in two
  seconds. Sentences start with the actor and a past-tense verb ("The Assembly approved").
- Run `python3 scripts/weekly_roundup.py check --roundup out/roundup/<edition>/roundup.json` until
  it prints ok. A refusal is a fix-and-retry, never a reason to edit the script.
- Run `python3 scripts/weekly_roundup.py render --roundup out/roundup/<edition>/roundup.json --out out/roundup/<edition>/render`.
  It refuses text that overflows a slide. Then look at every slide yourself (Read each PNG). Fix
  anything that reads badly, re-check and re-render.

## Phase 3 — Ship to the repo and merge

1. Copy `render/social/slide-NN.jpg`, `render/carousel.pdf`, `render/copy.json` and `roundup.json`
   to `roundups/<edition>/`.
2. `python3 scripts/weekly_roundup.py record --roundup roundups/<edition>/roundup.json`.
3. Commit (`roundup(<edition>):`), push the branch, open a ready PR (never a draft), and merge it
   once its checks pass, per CLAUDE.md's delivery and merge policy. A red check this change did
   not cause (a site freshness or docket check) never holds the roundup: merge past it, as the
   owner ruled on December 1st, 2026.

## Phase 4 — Publish everywhere

Follow the daily routine's DAILY SOCIAL DELIVERY section in full, with these differences only.
The released media is `roundups/<edition>/`. Verify every file's SHA-256 against what you upload.
Every manifest carries `"slot": "roundup"` and `"edition_id": "<edition>"`. Every caption is
written fresh for its platform from roundup.json, by that section's platform rules, and follows
the owner's copy rules. Write the LinkedIn caption to `out/roundup/<edition>/caption.txt` and run
`python3 scripts/caption_check.py out/roundup/<edition>/caption.txt --ledger ledger/captions.json --deck-summary "<summary>"`
until it passes, as the daily routine's Phase 6 does. No caption carries a follow line
(owner, December 3rd, 2026).

- **Instagram, Facebook and YouTube** get the Reel, which from December 9th, 2026 is a planned,
  coded film made through the director's room, never the slides swiped on a timer (owner,
  December 8th, "I need a bullshit slideshow to never be made"). Open the room with
  `python3 scripts/director_room.py init <edition> --lane roundup` when Phase 2 is written, so
  the edit loop can finish the same night, and follow THE DIRECTOR'S ROOM AND THE EDIT LOOP at the
  top of the daily routine. The voice is locked first, then the plan and the room, the render
  only after `approved`, and `cut` until it passes. Voice and mix the approved film with
  `python3 scripts/deck_reel.py --film <film_silent.mp4> --starts <seconds> --out out/roundup/<edition>/reel.mp4 --copy roundups/<edition>/copy.json --lane roundup --edition <edition>`.
  The helper refuses a video with no passing verdict for its SHA-256, and a blocked film is rebuilt
  the same night, never skipped. Write `roundups/<edition>/narration.json` first, exactly as THE VOICE in the daily routine
  says (one spoken line per scene, the first line names the week and opens with the count), so the Reel is narrated by
  the Gemini voice. Never pass `--music` or `--track`; deck_reel.py picks a fresh track that differs from the previous Reel. Put the music credit it prints where that section puts the deck Reel's
  credit. The Instagram and Facebook captions open with the week in one line that leads with the
  count ("Five things moved in Alaska AI this week") and list each move in one short line, the
  Instagram one inside 55 words. YouTube gets a title under 100
  characters that names the week and the biggest move.
- **LinkedIn** gets the PDF document (`roundups/<edition>/carousel.pdf`) with a caption that
  reads like a short briefing: one line on the week, one line per move with its source named,
  then the three brand hashtags as that section says, and the subscribe comment (`?c=li`). Run
  `scripts/linkedin_mentions.py` as that section says.
- **TikTok** gets the photo carousel from the social JPEGs, with a short caption.
- **X** gets ONE post, never a thread: the cover and the next three slides, four images at most,
  and one line that opens with the count and names the week and the biggest move. Before the dry run, count X posts for
  `alaska_ai` exactly as the X cap rule says (provider history, scheduled X receipts in the social
  state, and the film routine's 3 daily posts). The roundup uses the one daily post the X series
  keeps free. If posting it would leave fewer than 1 of the 10 free in the rolling 24 hours around
  its time, mark X BLOCKED with "held for the daily posts" and post everywhere else.
- **Threads, Bluesky and Telegram** get the slides with captions by their own rules. Threads leads
  with the biggest move as a plain statement with its number in the first six words. Bluesky stays under its character limit
  and lists the moves. Telegram's first line is the week in one plain sentence.
- **Pinterest** gets one designed 2:3 pin (owner, December 6th, 2026). Compose the cover from the
  week's lead art or map, with no slide text on it, by
  `python3 scripts/pinterest_pins.py compose --hero <art> --title "<keyword title, Alaska first>"
  --number "<the week's biggest number>" --number-label "<what it counts>" --out out/roundup/<edition>/pins/pin-01.jpg`,
  then add up to four slides that carry the evidence with
  `python3 scripts/pinterest_pins.py --out out/roundup/<edition>/pins --first 2 <slides>`, posted as
  that section says (title, two or three sentence description, no hashtags, no music). The helper
  links the pin to the topic page the week is most about, from `scripts/pinterest_route.py`, and
  saves it to that subject's board, or the brand board when the week spans several.
- **No Discord, no Stories and no Gmail draft** for the roundup.
- Run the dry run for every manifest, then publish, poll and reconcile exactly as that section
  says. A platform problem never blocks another platform. Write the receipts to
  `out/roundup/<edition>/social_delivery.json`.

## Wrap

1. `python3 scripts/weekly_roundup.py log --outcome <published|partial|none|blocked> --note "<one line>"`.
   `partial` means the roundup shipped but a required destination is FAILED, BLOCKED or UNKNOWN.
2. When anything under `ledger/` or `roundups/` changed and is not on main yet, commit it on
   `claude/weekly-roundup-log-<Alaska date>-<HHMM>`, open a ready PR and merge it once checks pass.
3. Put one line about the roundup in the daily routine's Phase 14 summary: the outcome, the
   edition, the moves and each platform's status. The next daily run's check of yesterday's
   scheduled posts covers `<date>-weekly` editions of the last two days, on their own lines.

## Failure protocol

A refused fetch or a provider outage is a reason to try another route, never a reason to publish
an unverified fact. A lane failure never reopens or changes today's daily edition: log it and go
back to the daily routine. Never fake a post, a receipt or a claim.

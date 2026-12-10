# ALASKA VELOCITY ROUTINE (standalone, owner, December 10th, 2026)

This file is the whole contract for the **Alaska Velocity** routine. The routine's trigger text only
points here. If the two disagree, this file wins.

The owner, December 10th, 2026: "are u capable of building the velocity posts into their own claude
routines? i dont want them to harm the videos quality that we already got", then "Build them". So the
night's three velocity posts are made by this routine, in its own session, and no longer share the
nightly Alaska AI Docket run with its deck and its film.

## What this run does, and nothing else

Make and deliver the Alaska date's three velocity editions (`<Alaska date>-velocity-1` to `-3`),
each to every connected Alaska AI platform, fully autonomously with no human review step.

- **Never touch the film lane.** Talonsturgill/alaska-ai-weekly is reference only, exactly as
  `prompts/velocity_routine.md` Phase 3 already says. Never render, schedule or reconcile a Dispatch
  film here.
- **Never touch the deck.** No phase of `prompts/routine_instructions.md` runs here. No carousel, no
  deck Reel, no roundup, no Gmail draft.
- **Never trigger paid video-generation credits.** No Veo, no Sora, no Runway, no Kling, no video model
  of any kind. Films are coded from the library as the lane says. The Gemini voice stays as it is.
- **Texas is never read, touched or combined here.**
- Every agent runs on `claude-opus-5-5` at `medium`.

## When it runs

`0 1 * * *` UTC, which is 4 PM Alaska time in winter (5 PM in summer). That is the same Alaska date
as the nightly Alaska AI Docket run at 06:00 UTC, so this run makes that night's three editions
first. The nightly run's PHASE 4.6 then finds `velocity.py owed` exiting 0 and goes straight to its
deck. If this run fails or runs short, PHASE 4.6 and the PHASE 13.6 backstop make whatever is still
missing that same night, so a day is never skipped.

## The run

Execute `prompts/velocity_routine.md` from its Phase 0 through its Wrap, in full, in a normal
checkout of main (no worktree). That file is the authority on the plan, the story pick and its seven
day rule, the stakes fields, the claims, the director's room and edit loop, the AI tells review, the
sound and picture check, the per-platform captions and read-back, the publish route, the human pace,
the fallback ladder and the ledger (`ledger/velocity.json`, `velocity.py record` and `owed`). These
differences win over it:

1. **Phase 0 step 1 runs as written**, `git fetch` and `git checkout -B main origin/main` included.
   When `velocity.py owed` already exits 0, all three are recorded: reconcile any passed scheduled
   job as "The next run checks it" says, then end the run.
2. **Phase 1 does its own research.** There is no nightly `selection.md` yet. Use the lane's own
   one research pass, `out/velocity/told.json` and `told_deck.txt` from Phase 0 as the dedup record.
3. **Every `velocity.py x-room` call adds `--reserve carousel --reserve video`**, because tonight's
   deck and tonight's film have not scheduled their X posts yet. Both keep their room.
4. **The room and every review loop are capped at three rounds (owner, December 10th, 2026).** Where
   the lane says five rounds, this run uses three. A cut that passes in round one or two ships. At
   round three the best-scoring cut with its hard fails fixed ships. There is no fourth round, no
   hold and no skip. Review never costs more than a tenth of the run's spend. Quality comes from the
   first draft, so give each post's agent the lane's BAR, AI TELLS and STORY MATTERS sections before
   it builds.
5. **The Wrap's step 4** (the Phase 14 summary line) is replaced by a short final report: each
   edition, its headline, its format (film or photo post and why) and each platform with its post
   link, job ID and slot, or provider error. Send no email and post nowhere else.

**No exit from the loop.** The run is done only when `python3 scripts/velocity.py owed` exits 0 and
the ledger PR is merged. Every failure takes `velocity.py ladder`'s next step the same run, down to
the photo post, which always exists.

**Spacing.** The helper paces posts only within one platform. Different platforms post at once.

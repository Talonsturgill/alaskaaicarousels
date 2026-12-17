# Run discipline for the routine's main session and for development sessions

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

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

# The agency story, velocity and weekly roundup lanes

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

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

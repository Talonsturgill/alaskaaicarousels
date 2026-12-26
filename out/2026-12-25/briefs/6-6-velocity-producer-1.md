# Brief: deck Reel producer, SCRIPT stage (No.144, 2026-12-25)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-25`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-00g0xc. Never touch `/home/user/velocity-worktree`.
Never publish, commit or push.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (your steps 1 and 2 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- Facts ONLY from `out/2026-12-25/claims.json` (C01 to C07; C07 is BACKGROUND, a preprint)
- Released copy `out/2026-12-25/copy.json` (caption, slides) and the deck plan `out/2026-12-25/storyboard.md` (deck header, claims index, the "Honesty" line)
- `out/2026-12-25/HANDOFF.md` lines under "Phase 4" (LOCKED for the room)

## Room
Already open: `python3 scripts/director_room.py status 2026-12-25` (room `out/2026-12-25/room`, round cap 3).
Next step it prints: write `brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s,
claims with source_url and quote) and `submit 2026-12-25 brief brief.json`; then beats (five to eight, BUT/THEREFORE)
and `submit beats`. Then narration at `out/2026-12-25/narration.json` (beside copy.json, deck_reel.py reads it there),
number first in the first six words, said the way a person says it ("Zero point one two radians" style is fine,
but check the opener lint), lines 13 to 18 words, `hook_options`, `hook_who`, `hook_stake`, `pause_before_s` 0.6 to 0.8
on the last line. Lint with `python3 scripts/reel_voice.py --lint out/2026-12-25 --film` until clean.
voice_mode for this edition is FALSE (house voice). Gemini takes: 0 spent of 18 for this post; spend none in this stage.

## Locks (from claims and selection; break none)
- The December 20th paper's abstract names NO machine learning. Never imply AI in this study. The only ML is the
  February 10th arXiv preprint (not peer reviewed, forest cover at 86 percent); if said, say "preprint" and
  "not peer reviewed" in the same line and keep it about forests, not thaw.
- 0.06 radians is what "the authors attribute" to seasonal shifts in noise-source direction; they point to ground
  changes as the larger cause. Never call 0.06 half of 0.12, never subtract or compare them.
- The record places only a spring-thaw rise and an autumn-refreeze fall (C03). Season names beyond that are framing.
- No sensors, cables, vaults, station positions or array layout described or shown: the record names none.
- No local stake claim exists; invent none. Network runs until September 2027 (C05). 11 authors, two at UAF's EWHALE Lab (C06).
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates without the year ("December 20th"),
  "can't" never "cannot", banned words gap/matters/pattern.

## STOP
After the lint is clean: write `out/2026-12-25/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes, Gemini takes left) and end with at most ten lines. The orchestrator's
fact-checker signs narration.json next (`fact_check: {by, lines_sha256}`); a NEW build producer does steps 3 onward.
The build stage may draw on the deck's finished slide art in `out/2026-12-25/slides/` once Phase 7 renders it.

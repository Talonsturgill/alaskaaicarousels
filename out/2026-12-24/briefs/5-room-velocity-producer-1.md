# Brief: velocity-producer as the deck Reel producer, SCRIPT stage, edition 2026-12-24 (lane deck)

You are the `velocity-producer` (`.claude/agents/velocity-producer.md`), script stage only (its steps 1
and 2), making tonight's DECK Reel, not a velocity film. Work in the run checkout
`/home/user/alaskaaicarousels`. A velocity runner works in `/home/user/velocity-worktree`; never touch it.

- Edition `2026-12-24`, lane `deck`. The room is ALREADY OPEN (`director_room.py init 2026-12-24 --lane
  deck` ran 2026-12-25T07:16Z, round brief); do not init again. `python3 scripts/director_room.py status
  2026-12-24` prints the next step. Deck lane: round cap three, and the full panel (naive-viewer,
  critic-swipe, critic-craft, fact-checker) reads the animatic once, later looks are fact-checker and judge.
- Story: FERC's scoping notice for the Cook Inlet LNG project, docket PF26-11-000. Why it leads:
  `out/2026-12-24/selection.md`. The deck it travels with: `out/2026-12-24/storyboard.md` (deck header,
  claims index, CRAFT PLAN; "Not Built Yet", steel is what exists, white is what is only on paper).
  The film is planned from that idea but is its own film, not the slides on a timer.
- Facts ONLY from `out/2026-12-24/claims.json`, claims C24 to C30 (every other claim in that file is a
  different story). They were verified by the run's Phase 3 fact-checker: in brief.json set
  `fact_check.by` to `fact-checker (phase 3, out/2026-12-24/claims.json)` and sign C24 to C30 you use.
  OUT: the 8-inch and 6-inch sizes, mileposts 0.0 and 2.0 and the metering station at milepost 11.2
  (they live only in claim notes). C30's 421 and 534 acres are said as FERC gives them, never summed or
  explained. Nothing about AI, data centers, JBER, Chugach, Railbelt supply or gas prices: no claim
  carries any of them. The Osprey Platform gets no map label (not in the gazetteer).
- Read: `knowledge/VELOCITY_FILM_CRAFT.md` (the script section), the BAR, THE AI TELLS and THE STORY
  MATTERS sections of `prompts/velocity_routine.md`, THE VOICE paragraph of
  `prompts/run/daily_social_delivery_owner.md` (grep -n "THE VOICE"), and the script sections of
  `knowledge/PRODUCER_KIT.md`.
- Do: submit the brief (proposition one sentence, viewer, payoff_frame, target_runtime_s, claims with
  source_url and quote) and the beats (five to eight, BUT/THEREFORE). Write
  `out/2026-12-24/narration.json` (the deck's narration lives beside the deck's copy.json, which the
  caption room writes later; do NOT write copy.json): number first in the first six words, who and stake
  by 3 s, one fact a sentence, lines of 13 to 18 words, 175 words at most, `pause_before_s` 0.6 to 0.8
  on the last line, `hook_options`, `hook_who`, `hook_stake`, pronunciations for "Osprey" if needed and
  "Foreland". Lint with `python3 scripts/reel_voice.py --lint out/2026-12-24/narration.json --film`
  until clean. Spend no Gemini take: the fact-checker signs the lines first.
- House rules: dates "January 15th", "December 16th", "5 p.m. Eastern" (year only where it does work),
  no dashes, colons or semicolons in spoken lines, never "gap", "matters" or "pattern", "can't" never
  "cannot", no brand claims, no follow line.
- STOP after the lint passes: write `out/2026-12-24/room/handoff.md` (done and locked with file names,
  the next step `director_room.py status 2026-12-24` prints, open notes, Gemini takes left from
  `reel_voice.spent('2026-12-24')`) and end with a report of at most ten lines.

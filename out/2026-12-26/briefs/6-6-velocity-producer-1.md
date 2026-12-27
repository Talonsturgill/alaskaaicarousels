# Brief: deck Reel producer, SCRIPT stage (No.145, 2026-12-26)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-26`), stage SCRIPT only.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-a861uf. Never touch `/home/user/velocity-worktree`.
Never publish, commit or push.

## Read (paths only, nothing else first)
- `.claude/agents/velocity-producer.md` (your steps 1 and 2 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The script"; `knowledge/PRODUCER_KIT.md` sections 1 to 3 (`grep -n '^#'` it)
- THE BAR, THE AI TELLS and THE STORY MATTERS in `prompts/velocity_routine.md` (grep the headings)
- THE DECK REEL and THE VOICE in `prompts/run/daily_social_delivery_owner.md` (lines 108 to 175)
- Facts ONLY from `out/2026-12-26/claims.json`, claims C09 to C23 (the deck's story). C01 to C08 and C24 onward
  are other stories: never use them.
- Released copy `out/2026-12-26/copy.json` (caption, deck_summary_line, slides with claim_ids) and the deck plan
  `out/2026-12-26/storyboard.md` (deck header, the "Honesty" line, claims index)
- `out/2026-12-26/HANDOFF.md`, the Phase 5 and Phase 6 entries (LOCKED for the room)

## Room
Already open: `python3 scripts/director_room.py status 2026-12-26` (room `out/2026-12-26/room`, round cap 3).
Next step it prints: write `brief.json` (proposition, viewer, payoff_frame, mandatories, target_runtime_s,
claims with source_url and quote) and `submit 2026-12-26 brief brief.json`; then beats (five to eight, BUT/THEREFORE)
and `submit beats`. Then narration at `out/2026-12-26/narration.json` (beside copy.json, deck_reel.py reads it there),
the hard number in the first six words said the way a person says it ("Fifty percent of active drilling rigs" style,
never a question), lines 13 to 18 words, 175 words at most, `hook_options`, `hook_who`, `hook_stake`,
`pause_before_s` 0.6 to 0.8 on the last line. Pronunciations for BSEE ("B S E E"), SEMS ("sems"), ANCSA
("ANN-ksuh") and OCS ("O C S") if said. Lint with `python3 scripts/reel_voice.py --lint out/2026-12-26 --film`
until clean. voice_mode for this edition is FALSE (house voice). Gemini takes: 0 spent of 18 for this post;
spend none in this stage.

## OPENS MOVING AT FRAME 0 (main session, tonight; motion_check enforces it)
The first beat must already be acting at frame 0: no black frame, no fade in from black, no held title or held
slide, no still under a slow push. `scripts/motion_check.py` fails a film whose first second changes under its
open threshold or whose first three seconds hold. Write beat 1 and `payoff_frame` so the picture is in motion
from frame 0 (for this deck, the annunciator's windows already lighting, 27 gold then the oxide half arriving
as the hook line lands), and put that in `mandatories` so the build producer can't miss it.

## Locks (from claims, storyboard and copy; break none)
- It is a PROPOSED rule from BSEE and the Marine Minerals Administration at Interior (C10). Say proposed.
- 27% had a SEMS audit in three years and 50% were never audited (C20). NO YEAR on either share. The 23 between
  them is never named or numbered. Never add or subtract the shares.
- OT is the hardware and software that monitor and control platform equipment (C12). It is NOT AI: say so once,
  never imply AI anywhere.
- C21 only as "the audit coverage requirement the rule describes", never stated harder.
- C17 ($826,311 annualized) is never said or shown. 64 operators (C15) never shares a line or a frame with a
  dollar figure. Cost figures are Interior's estimates, each on its own basis (C16, C18, C19); never divide them.
- Alaska is in it only by one audit clause for exploratory drilling on the Arctic OCS (C22) and a record of
  consultation with ANCSA corporations (C23, outcome not characterized). No named Alaska sea, project, well or
  operator count; no map labels; no rig, platform or place drawn as the rule's subject.
- The docket ID is MMA-2026-0174; BSEE-2026-0331 is only the regulations.gov search string, never "the docket".
  Comments are due February 22nd, 2027 (C11), said with the year since it is next year.
- House rules: no dashes, no colons or semicolons in spoken copy, ordinal dates, "can't" never "cannot",
  banned words gap/matters/pattern, no follow or subscribe line.

## STOP
After the lint is clean: write `out/2026-12-26/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, open notes, Gemini takes left) and end with at most ten lines. The orchestrator's
fact-checker signs narration.json next (`fact_check: {by, lines_sha256}`); a NEW build producer does steps 3 onward.
The build stage may draw on the deck's finished slide art in `out/2026-12-26/slides/` once Phase 7 renders it.

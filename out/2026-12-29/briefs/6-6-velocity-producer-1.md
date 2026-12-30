# Brief: deck Reel producer, BUILD stage (No.148, 2026-12-29)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-29`), stage BUILD
(your agent file's steps 3 onward). Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-737gtq.
Never touch `/home/user/velocity-worktree`. Never publish, commit or push. A Phase 7 art runner works in
parallel. Never write to `out/2026-12-29/slides/`, `out/2026-12-29/slides_src/`, `out/2026-12-29/render/` or
`assets/js/`. You may READ the finished slide art in `out/2026-12-29/slides/` as it lands (3 of 9 HTML so far).

## Read first (paths only)
- `out/2026-12-29/room/handoff.md` (the script stage's handoff, with its build notes)
- `.claude/agents/velocity-producer.md` steps 3 to 5 and 7. The lane is `deck` (pass `--lane deck` everywhere)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture"; `knowledge/PRODUCER_KIT.md` sections 1, 2 and 5 to 7 (`grep -n '^#'`)
- THE AI TELLS in `prompts/velocity_routine.md` (grep the heading)
- Facts ONLY from the signed `out/2026-12-29/room/brief.json` claims (15). On-screen strings come from those claims
  and from `out/2026-12-29/copy.json` slides. Plan look and places come from `out/2026-12-29/storyboard.md`
  (Deck header, Geography rule, Honesty lines)

## State
- Room `out/2026-12-29/room`, round `voice`, round cap 3, full panel on the first look. Brief and beats are submitted.
- `out/2026-12-29/narration.json` is SIGNED by the fact-checker. `fact_check.lines_sha256`
  4e4a41a037ddc80ac1a8bfd2e70c8f513e7dfa4339da915e37c8e102cd995331. Lint is clean (91 words). Never change a word.
  A changed line voids the signature and needs a new fact-checker pass before it is voiced.
- Gemini takes: 0 of 18 used for this post. Voice once.

## Do
1. Voice and measure: `python3 scripts/deck_reel.py --film x --measure --copy out/2026-12-29/copy.json --out x`.
   Then `director_room.py submit 2026-12-29 voice out/2026-12-29/narration.json <result.json>`. Check H3:
   "buyers" must start by 3.15 s. The handoff names the cheap fix. A fix that changes any word goes back to
   the fact-checker first: STOP and say so.
2. Plan against `voice_timing.json` by "The picture". Use a different composition per beat (the storyboard's
   waterline chart, billing-lag frame, boxed halibut/sablefish, the quoted clause with five hollow rings).
   On screen, sablefish carries "round weight" and halibut "headed and gutted". There is no "per pound" for
   either, and no "AI" string on the price card. Hold on the payoff (rings under "Pending availability of staff
   resources"), then loop to the 1.65 percent waterline. A map is code, and every label goes through
   `scripts/geo_check.py`. Then `scene_plan.py validate` and `video_kit.py music --lane deck --edition 2026-12-29`,
   and validate again.
3. Run `film_preflight.py` with `--claims out/2026-12-29/room/brief.json` until it passes. Render stills and look at
   each against the craft list and THE AI TELLS. Then render the animatic (`video_kit.py voice --lane deck --no-log`),
   `submit plan`, `submit animatic`.

## Locks (break none)
Never say the fee funds, pays for or started the AI project, and never show AI reviewing anything now. The fee
funds observers and EM in partial coverage (C04). "Video" is the plan's word, never "cameras". No plan date and
no ADP budget figure. Dates keep their years: January 1st, 2027; January 15th, 2028; February 15th, 2028. Never
"every landing", never "34 species". Places come only from the gazetteer list. House rules apply: no dashes,
ordinal dates, "can't", and none of gap/matters/pattern.

## STOP
When `director_room.py status` puts the room at round `room` (the deck lane's full-panel look at the animatic),
write `out/2026-12-29/room/handoff.md`. Give what is done and locked with file names, the animatic path, the
track, the next step status prints, open notes and the Gemini takes left. End with at most ten lines. The
panel (naive-viewer, critic-swipe, critic-craft, fact-checker) and the judge are separate new agents.

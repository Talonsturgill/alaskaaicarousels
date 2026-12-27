# Brief: deck Reel producer, BUILD stage (No.145, 2026-12-26)

You are the `velocity-producer` for tonight's DECK Reel (lane `deck`, edition `2026-12-26`), stage BUILD: the signed
script to a locked voice, a validated scene plan, stills and the animatic, then STOP for the room's full panel.
Repo `/home/user/alaskaaicarousels`, branch tsturg/amazing-newton-a861uf. Never touch `/home/user/velocity-worktree`.
Never publish, commit or push. Never write or edit a score, a note, a debate or film_review.json.

## Read first (paths only)
- `out/2026-12-26/room/handoff.md` (whole: the script stage, then the fact-check stage notes at the end)
- `.claude/agents/velocity-producer.md` (steps 3 and 4 apply; the lane is `deck`, not velocity)
- `knowledge/VELOCITY_FILM_CRAFT.md` "The picture" and "The budget"; `knowledge/PRODUCER_KIT.md` sections 2 and 4 to 7
  (`grep -n '^#'` it); `video-kit/README.md` (render through the kit in this checkout)
- THE BAR and THE AI TELLS in `prompts/velocity_routine.md` (grep the headings)
- THE DECK REEL and THE VOICE in `prompts/run/daily_social_delivery_owner.md` (lines 108 to 191)
- Facts ONLY from `out/2026-12-26/claims.json`, claims C09 to C23, and the room's `out/2026-12-26/room/brief.json`
  (claims, mandatories). Released copy `out/2026-12-26/copy.json`; deck plan `out/2026-12-26/storyboard.md`.

## Locked inputs
- `out/2026-12-26/narration.json`: six lines, 91 words, SIGNED (fact_check.by fact-checker, lines_sha256
  669008086d835b15d0081ed7a4025ce924c74eec6f0a75d4abf9302a7e897ea0; verdict `out/2026-12-26/narration_check.json`).
  Do not change a word, hook_who, hook_stake ("Twenty seven percent") or pause_before_s: a changed line voids the
  signature. `reel_voice.py --lint out/2026-12-26/narration.json --film` prints clean.
- Room `out/2026-12-26/room` (lane deck, cap 3, round `voice`, panel full). beats.json and brief.json carry the
  fact-checker's wording. Gemini 0 of 18 spent for this post.

## Your steps (as `python3 scripts/director_room.py status 2026-12-26` orders them)
1. Voice once: `python3 scripts/deck_reel.py --film x --measure --copy out/2026-12-26/copy.json --out x`, at 160 to 185
   words a minute, then `python3 scripts/director_room.py submit 2026-12-26 voice out/2026-12-26/narration.json
   <result.json>` (status prints the exact form). Read the printed `heard` list: SEMS "sems", OCS "O C S". If the
   voice gate refuses on words, write the refusal in handoff.md and stop rather than reword (the orchestrator
   re-signs any new line). A pace miss is a re-take, never a time-stretch.
2. scene_plan.json against the room's voice_timing.json by "The picture": a different composition per beat, actions on
   their words, one signal per word, exact numbers, effects with a why, J cuts, the payoff hold, the loop to frame 0.
   FRAME 0 ALREADY MOVING (mandatory 1: the annunciator windows lighting, 27 gold, then the oxide half as line 1
   lands; no black, no fade from black, no held title, no still under a push). `scene_plan.py validate`; `video_kit.py
   music --plan ... --edition 2026-12-26 --voice voice_timing.json`; validate again; `film_preflight.py` until it passes.
   The deck's finished slide art in `out/2026-12-26/slides/` may be drawn on where it exists (Phase 7 is still
   rendering), never as a held slide.
3. Stills of every shot (`video_kit.py still`, which writes `stills/index.json`), each held to the judge's rubric and
   THE AI TELLS; fix; the animatic (`video_kit.py render` + `video_kit.py voice --no-log`); `submit plan`, `submit
   animatic`. The room then moves to `room` for the deck's full panel look.

## Fact limits (binding on every frame, label, effect and the pin)
- PROPOSED rule from BSEE and the Marine Minerals Administration at Interior (C10). Say or show proposed, never in force.
- 27% had a SEMS audit in three years; 50% had never been audited (C20). Never "audited" bare for the 27, never
  "at all" on the 50, no year, the 23 never named, the shares never added or subtracted.
- OT is the hardware and software that monitor and control platform equipment (C12, C13). The rule is a security
  rule, not an AI rule; never say or show that the equipment contains no AI, and nothing on screen implies AI.
- Alaska only through the Arctic OCS (C22): the clause names the Arctic OCS, never "Alaska". No named Alaska sea,
  project, well or operator count; a coast strip, if any, is code with zero labels; no rig, platform or place drawn
  as the rule's subject. C17 never shown; 64 operators never beside a dollar figure; no cost divided.
- Docket MMA-2026-0174 (BSEE-2026-0331 is only the regulations.gov search string). Comments due February 22nd, 2027.
- House rules on every on-screen string: no dashes, ordinal dates, "can't", banned words gap/matters/pattern.

## STOP
After `submit animatic` clears: write `out/2026-12-26/room/handoff.md` (done and locked with file names, the next step
`director_room.py status` prints, the stills index path, the animatic path, open notes, Gemini takes left, any gate
refusal text) and end with at most ten lines. The main session runs the full panel, the director's debate and the
judge; a NEW producer renders and cuts after `director_room.py approved 2026-12-26` exits 0.

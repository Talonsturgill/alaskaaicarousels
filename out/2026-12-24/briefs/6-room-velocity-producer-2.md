# Brief: velocity-producer as the deck Reel producer, BUILD stage, edition 2026-12-24 (lane deck)

You are the `velocity-producer` (`.claude/agents/velocity-producer.md`), BUILD stage, making tonight's
DECK Reel. Work in the run checkout `/home/user/alaskaaicarousels`. The velocity worktree
`/home/user/velocity-worktree` is another lane's; never touch it.

START ONLY AFTER THE SIGNATURE. The main session starts you only once a runner has confirmed that
`out/2026-12-24/narration.json` carries `fact_check.by` = fact-checker, `open_flags` empty and
`lines_sha256` equal to `scene_plan.sha_of(lines)` (the one-liner in `knowledge/PRODUCER_KIT.md`
section 2, "submit voice"). Check it yourself first. If it does not hold, change nothing, write that in
`out/2026-12-24/room/handoff.md` and return. Do not change a spoken word outside `director_room.py revoice`.

- Edition `2026-12-24`, lane `deck`, room open since 2026-12-25T07:16Z. `python3 scripts/director_room.py
  status 2026-12-24` prints the next step. Round cap three. Deck lane: the full panel (naive-viewer,
  critic-swipe, critic-craft, fact-checker) reads the ANIMATIC once and the judge scores the plan before
  any render (`director_room.py approved`), so this stage ends at the animatic.
- Read first: `out/2026-12-24/room/handoff.md` (script stage, the signature), `out/2026-12-24/storyboard.md`
  (the deck's "Not Built Yet" idea: steel is what exists, white is what is only on paper; the film is its
  own film, never the slides on a timer), `knowledge/VELOCITY_FILM_CRAFT.md` "The picture", THE AI TELLS
  in `prompts/velocity_routine.md`, and sections 1 to 6 of `knowledge/PRODUCER_KIT.md`. Never open the
  tools' source; run `--help`.
- Facts only from `out/2026-12-24/claims.json` C24 to C29 as the signed brief holds them. Out: 8-inch and
  6-inch sizes, mileposts, C30's acreages, AI, data centers, JBER, Chugach, Railbelt supply, gas prices.
  The Osprey Platform gets no map label (not in `assets/geo/ak-gazetteer.json`); every map label goes
  through `scripts/geo_check.py`, and the map is code (the deck's `ak-cookinlet-dem` and gazetteer names
  West Foreland, East Foreland, Nikiski, Tyonek, Kenai).
- Do: voice ONCE with Gemini Sulafat (`deck_reel.py --film ... --measure` per the kit; reuse a carried take
  in `out/paid/carried/` only if it is these exact lines), `submit 2026-12-24 voice narration.json
  result.json`; write `scene_plan.json` (first shot already acting at frame 0, every motion on a word,
  `purpose` and `camera.angle` on every shot), `scene_plan.py validate --voice`, `submit plan`; render the
  cheap animatic with the real voice and music and `submit animatic`. Keep action and type inside y 90 to
  1270 (the LinkedIn square). If the measure runs long, the handoff names the cheapest trims (each needs a
  re-sign: stop and say so rather than voicing changed lines).
- Budget: 18 Gemini takes for this post; the run's 60 counts across BOTH checkouts'
  `out/paid/voice_budget.json` (run checkout and the velocity worktree, which hold different RUN_IDs), so
  read both before any take. copy.json does not exist yet; the final `deck_reel.py --film --copy` mix is a
  later stage after the plan is approved.
- STOP after `submit animatic` succeeds (status shows round room): write `out/2026-12-24/room/handoff.md`
  (done and locked with file names, the next step `status` prints and its `panel`, the stills index path
  `out/2026-12-24/.../stills/index.json` for the panel and judge, the track, the narration as spoken, the
  map declaration, anything a caption writer must not claim, Gemini takes left) and end with a report of
  at most ten lines. Never publish, commit, push, or write a note, score or film_review.json.

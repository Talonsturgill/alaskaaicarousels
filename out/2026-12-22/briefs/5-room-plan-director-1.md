# Brief: director, room round `plan` (scene_plan.json against the locked voice), deck Reel 2026-12-22 (No.142)

You are the director for tonight's deck Reel (lane `deck`, round cap three). Brief (23 signed claims),
beats (your 7) and the voice are LOCKED: `director_room.py submit voice` locked your 5-line, 75-word
script at 16:41 UTC (voice_sha 661ee62a..., 28.0 s with lead and gaps). The room is at round `plan`.
Next step per `python3 scripts/director_room.py status 2026-12-22`: write scene_plan.json against
voice_timing.json, `scene_plan.py validate` until clean.

Read (paths only):
- `out/2026-12-22/room/voice_timing.json`: the locked word and line times. Every motion lands on a word.
- `out/2026-12-22/room/narration.json` (locked lines, claims_by_line), `out/2026-12-22/room/beats.json`,
  `out/2026-12-22/room/brief.json` (signed brief; `fact_check.notes` and `resolved_flags`).
- `out/2026-12-22/storyboard.md`: the deck's storyboard. The deck's slides are being built now in
  `out/2026-12-22/slides` (may not exist yet): light ground, snow and shadow blue, gold reserved for the
  50 m and 150 m rings and the marker stake. The film shares that world and palette; it is not the slides
  swiped on a timer.
- `knowledge/PRODUCER_KIT.md` (scene_plan.py, film_preflight.py, video_kit.py, rubric) and
  `knowledge/VIDEO_PLAYBOOK.md` section 5 (plan) and section 8 (what the judge scores).
- `scripts/scene_plan.py schema` prints the plan JSON schema.

Hard calls for this plan:
- Frame 0 is already moving (a drone over bright sea ice per your hook_pick); something moves inside the
  first second and the opening keeps moving to second 3 (IG skip at second 3 is this lane's weak point).
- NO drone shadow device in the film (the storyboard's drone shadow column does not carry over).
- Gold only on the 50 m and 150 m rings and the marker stake. Maps and labels only from
  `assets/geo/ak-gazetteer.json` (`scripts/geo_check.py`); a map is code.
- C05 caution: altitude only, "60 to 120 meters" with no reference surface. No frame labels it "above the
  ice" or "above the seals".
- C16 caution: the Marine Mammal Commission asked for surveys at least every three days; NMFS kept them
  weekly. Nothing on screen says NMFS called anything "impracticable" (that was Hilcorp).
- Never AI or software detecting seals: a trained operator flies, a dedicated observer watches. The drone
  is an option, never "required". 65 is a legal count of harassment. Never 69.
- Line 5 says "lair" (whisper heard "layer"); any on-screen word is "lair".
- Every number on screen carries a claim id from brief.json; claims by line are in narration.json.

Validate with `python3 scripts/scene_plan.py validate <your plan> --voice out/2026-12-22/room/voice_timing.json`
(Bash, reading stdin or a /tmp path is fine) and `python3 scripts/film_preflight.py --plan <plan> --timing
out/2026-12-22/room/voice_timing.json --narration out/2026-12-22/room/narration.json` and fix every hard fail.
Return scene_plan.json as JSON in your final message (you can't write repo files; the session saves it to
`out/2026-12-22/room/scene_plan.json` and runs `submit 2026-12-22 plan`), plus the validate and preflight
results in one line each.

House rules: no dashes, no colons or semicolons in reader-facing text, no emojis, straight quotes,
"can't", no banned words from `config/brand.yaml`, ordinal dates without the year. Don't voice, render,
post or touch git.

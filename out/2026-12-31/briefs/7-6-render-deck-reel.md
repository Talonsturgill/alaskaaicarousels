# velocity-producer brief: deck Reel 2026-12-31, RENDER stage
Work in /home/user/alaskaaicarousels. Read out/2026-12-31/room/handoff.md, out/2026-12-31/room/plan_score.json (the judge's plan score) and the knowledge/PRODUCER_KIT.md sections you need. Run `director_room.py approved 2026-12-31` first: it must exit 0. Words, voice and track stay. No Gemini take.
1. If the judge named a fault you can fix in the picture code without changing the approved scene_plan.json, fix it. The plan's hash must not change.
2. Render the final WITH 1 WORKER, then run `python3 /tmp/claude-0/-home-user-alaskaaicarousels/f7e24208-4972-52f0-8171-aca8c10a4c32/scratchpad/flicker.py <film>`.
3. Film, square, voice-only for Pinterest and the pin, as handoff.md's next step gives. Sound and motion checks pass on each.
4. Resample cut stills (every shot, first and last second) with an index.
5. Write the judge's brief to out/2026-12-31/briefs/7-7-judge-cut.md: hashes, absolute paths, the exact `cut` command, score file out/2026-12-31/room/cut_score.json, film review file, and that this is the last round.
Velocity films may be rendering on the same machine. Don't touch the slides. Don't run `cut` yourself. Update room/handoff.md, end with at most ten lines.

## Picture fixes the judge asked for (74, released at the cap). Make each in the picture code, with scene_plan.json untouched
- T4: the 2005 label stays right of x 120 in every frame of s7 and s7b (17.1 to 17.7 s).
- T5: the red INTRODUCED stamp reaches 4.5 to 1 on its paper in s4 and s11b (darker red or darker paper). Measure it.
- s2 and s10 pins are on screen from the first frame or land as the plan says. s11's push is visible if the plan's camera allows.
- COMPREHENSIVE PLAN spine text stays on the spine (f0420), clear of the shelf and the caption box.
- s13's hearing tile is as tall as it stood in s12.
- FACT: the screen is fine and must stay so. Nothing may show the pause starting at the hearing or a vote. List the two leftover plan phrases (b2 "no vote has happened", s9 "extrudes from the hearing") in handoff.md as wrong, so no caption uses them.
If a fix can't be made without changing the plan's hash, leave it and say so.

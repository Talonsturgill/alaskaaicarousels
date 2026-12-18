# Brief: velocity-producer, SCRIPT stage, DECK REEL (lane deck), run 2026-12-17, edition 2026-12-17 (Carousel No.140)

You are the `velocity-producer` (/home/user/alaskaaicarousels/.claude/agents/velocity-producer.md is your method; do the SCRIPT stage only: its steps 1 and 2, then STOP). This is the nightly deck's Reel, not a velocity post. Story: CIPLink's unfunded share (ciplink-unfunded-share).

Paths (run every command from /home/user/alaskaaicarousels):
- Room: ALREADY OPEN. `director_room.py init 2026-12-17 --lane deck` ran; files in out/2026-12-17/room/. Do NOT init again. `python3 scripts/director_room.py status 2026-12-17` prints round `brief`.
- Your folder: out/2026-12-17/reel/ (create it). Write brief.json, beats.json, narration.json, copy.json and handoff.md there.
- Facts: ONLY out/2026-12-17/claims.json, claims C43 to C61 (and C78 for the budget release date). claims_check PASS 110/110; its "killed" list is binding. Read each claim's `notes` for the required softening (C51 an intention, C56 "expected around April 2027", C60 "scheduled", C61 "the December 15th proposal includes no CIPLink line", never a permanent absence).
- The deck's story and its honesty rules: out/2026-12-17/storyboard.md (Deck header and Claims index only) and the synthesis at the end of out/2026-12-17/selection.md.
- Craft and rules: knowledge/VELOCITY_FILM_CRAFT.md ("The script"), knowledge/PRODUCER_KIT.md sections 2 and 3 (`grep -n '^#'` it), and in prompts/run/daily_social_delivery_owner.md the paragraphs THE DECK REEL and THE VOICE (`grep -n 'THE DECK REEL\|THE VOICE' prompts/run/daily_social_delivery_owner.md`, read about 60 lines from there).

Budget and cap: review is AT CAP (run_cost review-room 12.0 percent), so the room's round_cap is 1: the FIRST judge score releases the film. Write the script to score 85 on its own. Zero Gemini takes in this stage. Check the run's spend with `python3 -c "import sys; sys.path.insert(0,'scripts'); import reel_voice; print(reel_voice.spent('2026-12-17'))"` and note it in handoff.md.

Story notes (binding):
- Lead number $142.3 million (C49), said the way a person says it, in the first six words. hook_who and hook_stake spoken by 3.0 s (H3).
- Say "the Cook Inlet power link" or "a power cable under Cook Inlet" rather than leaning on the name CIPLink alone, so no listener misses it; if you use "CIPLink", add a pronunciation and flag it for the build producer's `heard` check.
- Who pays: AEA (Alaska Energy Authority), the $206.5 million DOE grant needs an equal non-federal match, $64.2 million secured, $142.3 million to find (C46 to C49). The governor's December 15th capital list carries two AEA lines and no CIPLink line (C61). AEA says it won't wait for full funding and aims to book cable factory capacity in 2027 (C51). Cable makers' answers are due December 22nd (C44).
- THE FALSE READING (all three treatment directors flagged it): never say or imply that a stretch of the cable, a piece of water or one part of the project is the unfunded part. The shortfall is money, not miles. No claim ties the shortfall to any component.
- No link from CIPLink to data centers or AI: no claim makes it, so nothing says it.
- No "pair" of cables (claims give no count). No landfall town. No conference time. No derived percentages.
- Close on the choice AEA itself lists (C50): more state capital money, federal loans, more AEA bonds or general obligation bonds.

Do: submit brief (target_runtime_s about 35; fact_check {by: "fact-checker", signed: [every claim id you use], open_flags: []}, the Phase 3 fact-checker signed claims.json) and beats (five to eight, each BUT or THEREFORE); write narration.json (number first, hook_options of 3 or more with lines[0] among them, hook_who, hook_stake, four to six lines of 13 to 18 words, 95 words at most, last line pause_before_s 0.6 to 0.8, voice Sulafat) and copy.json (document_title `CIPLink is out to bid with $142.3 million still unfunded`, deck_summary_line); lint with `python3 scripts/reel_voice.py --lint out/2026-12-17/reel/narration.json --film` until clean. No banned words (gap, matters, pattern), no dashes, colons or semicolons, "can't" never "cannot", dates as "December 22nd", no year for 2026.

STOP: write out/2026-12-17/reel/handoff.md (done and locked with file names, the next step `director_room.py status 2026-12-17` prints, open notes, Gemini takes left, and a short note for the build producer: the picture is a code-drawn chart of upper Cook Inlet per the storyboard, labels only from assets/geo/ak-gazetteer.json through scripts/geo_check.py, the cable drawn whole, the money only on a separate dollar scale) and end with at most ten lines naming your files. The orchestrator's fact-checker signs the lines next. Never publish, commit, push or start agents.

# handoff: 2026-12-23-velocity-3 (CLEAR at Anchorage airport), SCRIPT stage done

## Done and locked
- Room initialized (lane velocity). Brief signed (13 claims, V01 to V13, fact_check.by fact-checker,
  no open flags): source file /home/user/velocity-worktree/out/velocity/2026-12-23-velocity-3/room_src/brief.json
- Beats accepted (six beats, links BUT, THEREFORE, BUT, BUT, BUT): room_src/beats.json
- Room round now: voice.
- narration.json written and lint clean (`reel_voice.py --lint ... --film`: clean, 90 words):
  /home/user/velocity-worktree/out/velocity/2026-12-23-velocity-3/narration.json
- copy.json (document_title, deck_summary_line): /home/user/velocity-worktree/out/velocity/2026-12-23-velocity-3/copy.json

## Narration (unsigned; needs the fact-checker's signature before any take)
1. Two hundred nineteen dollars a year. Anchorage travelers can pay CLEAR's listed price for its airport lane. (V08, V01)
2. Now, on December twenty first, the airport announced CLEAR's launch, the company's first Alaska location. (V02, V01)
3. So members verify their identity at dedicated South Terminal lanes before going on to TSA screening. (V03, V04)
4. But CLEAR's site says that identity check runs on its face first technology. (V06)
5. Still, CLEAR says service members and government employees pay one hundred twenty five dollars a year. (V09)
6. Yet the airport's concession also lets travelers enroll in TSA PreCheck through CLEAR. (V05) pause_before_s 0.7

hook_who "Anchorage travelers" (words 7 and 8), hook_stake "two hundred nineteen dollars a year" (words 1 to 6).
lines_sha256 of the current lines: 2ed81fbc9b41f55bc640321ab02c993d705092ef98d912b7d7dfe2a4b2ace7e5
The fact-checker adds `fact_check: {by, lines_sha256, open_flags: []}` to narration.json (by must not be
director or producer). Any line change needs a new sha and a new signature.

## Next step (status prints)
Fact-checker signs narration.json, then the build producer voices ONCE
(`deck_reel.py --film x --measure --copy copy.json --out x`) and `submit 2026-12-23-velocity-3 voice narration.json result.json`.

## Open notes
- Face wording and both prices are attributed to CLEAR in the voice ("CLEAR's listed price", "CLEAR's site
  says", "CLEAR says"), never to the airport. The airport release never says face, facial or biometric.
- South Terminal only. Do not show an eGate at ANC (V07 note); a generic pod is CLEAR's general product.
- V13 (5.5 million, a 2024 figure) is unused in the voice; if on screen, label it 2024 and never as CLEAR users.
- No date ahead, no alert. Do not claim data-handling terms are missing or hidden.
- Pace risk: 90 words over six lines; watch the 35 s cap and 160 to 185 wpm at the voice lock. If long,
  keep "a year" on both prices and trim line 3 "going on" or line 1 "listed" instead (each needs a new signature).
- copy.json title contains $219 (attributed: "listing $219 a year"); caption writers must attribute prices to CLEAR.
- No refusals from any gate this stage.

## Gemini takes left
18 for this post (spent 0, run 0 for this tag).

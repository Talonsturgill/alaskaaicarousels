# Handoff, room 2026-12-24 (deck Reel, lane deck), after the SCRIPT stage

## Done and locked
- Brief submitted and signed: `out/2026-12-24/room/brief.json` (input `room/brief_input.json`). Claims C24 to C29,
  `fact_check.by` = "fact-checker (phase 3, out/2026-12-24/claims.json)". C30 (acreage) is not used anywhere.
- Beats submitted (6, THEREFORE/BUT/THEREFORE/BUT/THEREFORE): input `room/beats_input.json`.
- Narration written and lint clean (`reel_voice.py --lint out/2026-12-24/narration.json --film` prints
  "clean, 92 words"): `out/2026-12-24/narration.json`. Not yet fact-signed, not voiced. No copy.json written.
- sha_of(lines) for the signature: `6c59a0b96ebfac4688917825bf039e9a8090e35c15e910f7b199b45a0a04d675`

## Narration as written
1. Up to thirty anchors in Cook Inlet seafloor would spread across about two hundred fifty acres. (C27)
2. Now FERC is scoping Cook Inlet LNG's import plan, in a notice dated December sixteenth. (C24)
3. But the Osprey Platform it would convert already stands, about two miles off the West Foreland. (C26)
4. So six existing pipelines would be reused, three under the inlet and three ashore. (C29)
5. Still, seven point seven miles of new twelve inch pipeline would be built onshore. (C28)
6. So those anchors are still only planned, and comments to FERC close five p.m. Eastern, January fifteenth. (C25, pause_before 0.7)
hook_who "Cook Inlet", hook_stake "seafloor". Pronunciations: Osprey OSS-pree, Foreland FOR-lund, FERC furk, LNG "L N G".

## Next step (`director_room.py status 2026-12-24` prints, round voice)
The orchestrator's fact-checker signs the exact lines (`narration.json` `fact_check {by, lines_sha256, open_flags: []}`),
then the build producer voices ONCE (`deck_reel.py --film ... --measure`) and `submit 2026-12-24 voice narration.json result.json`.

## Open notes
- Gate refusals worth correcting in the kit sheet: `submit brief` refused "the proposition is one sentence" and `submit beats`
  refused "S1 b6: a beat is one sentence of cause" when the text held "5 p.m." (the period in "p.m." counts as a sentence end).
  Write "5 in the evening" or drop the time in brief and beat text.
- 92 words is near the top: at Sulafat's ~159 wpm plus pauses it can run near 35 s. If the measure is long, the cheapest trim
  is line 6 "only" or line 2 "in a notice dated" -> "dated" (needs re-sign, costs those lines' takes only).
- "Up to", "about" and "planned" are load-bearing for the fact-check; keep them.
- Osprey Platform: no map label (not in the gazetteer). Nothing about AI, data centers, JBER, Chugach, Railbelt supply, gas prices.

## Gemini takes
spent('2026-12-24') = (0, 0): 18 left for this post, 60 for the run (none spent this stage).

## Fact-check signature
- Signed by fact-checker. All six lines match C24 to C29 verbatim (up to 30 anchors, about 250 acres of seafloor, notice dated December 16, existing Osprey Platform about 2 miles off the West Foreland, three subsea plus three onshore existing lines, about 7.7-mile 12-inch onshore line, 5 p.m. Eastern January 15), and every hedge holds.
- Lines changed: none. No out-of-bounds content (no pipe sizes other than 12-inch, no mileposts, no C30 acreage, no AI, data centers, JBER, Chugach, Railbelt or gas prices). Open flags: none.
- lines_sha256: 6c59a0b96ebfac4688917825bf039e9a8090e35c15e910f7b199b45a0a04d675

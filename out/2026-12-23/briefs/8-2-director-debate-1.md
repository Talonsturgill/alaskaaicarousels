# Director, debate answers, director's room first look, deck Reel. Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

START ONLY AFTER the room-moderator's merge is saved at
`/home/user/alaskaaicarousels/out/2026-12-23/room/debate_merge.json`. One stage, then end.

The room is in round `room`, debate round 0, the only debate this film gets: review spend is AT the
owner's ten percent cap and the room's round cap is 1, so the judge's next score releases the plan to
render. The re-voice that follows this debate is the film's LAST (revoices 1 of cap 2), and the Reel
has 12 Gemini takes left for this post (`reel` tag, 6 of 18 spent).

Read, in this order:
- Your agent definition (item 4, debate answers) and `knowledge/VIDEO_PLAYBOOK.md` section 4.
- The merge: `/home/user/alaskaaicarousels/out/2026-12-23/room/debate_merge.json`.
- The notes it cites: `/home/user/alaskaaicarousels/out/2026-12-23/room/notes/round-0/{naive-viewer,critic-swipe,critic-craft,fact-checker}.json`.
- The locked lines: `/home/user/alaskaaicarousels/out/2026-12-23/room/narration.json`; the plan:
  `/home/user/alaskaaicarousels/out/2026-12-23/room/scene_plan.json`; word times:
  `/home/user/alaskaaicarousels/out/2026-12-23/room/voice_timing.json`; stills index:
  `/home/user/alaskaaicarousels/out/2026-12-23/reel/stills/index.json`.
- The signed claims: `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (C01 to C10) and
  `/home/user/alaskaaicarousels/out/2026-12-23/claims.json`. Every new word traces to one of them.

What you must do:
1. The fact flags are real and are fixed, never rejected. f1 and f2: line 4 says the 95 percent
   year-to-year agreement "hides the error", and line 5 (and the picture) put all of the 12 percent
   error on rock and none on sand. Write NEW WORDS for lines 4 and 5 that say what the sources say:
   the 12 percent is not spread evenly, sand and mud calls are about 94 percent precise and bedrock
   calls about 78 percent, so the rock carries more of the error, never all of it. f3 is a fact flag on
   the spoken words of line 6 ("the 30 meter cell": the source gives only an upper bound); fix it in
   the words too (for example "each cell you fish or protect"), since it can't be fixed on screen.
   Keep lines 1 to 3 word for word, so their cached takes cost nothing. The re-voice should touch only
   the lines whose words change (aim for 4 and 5, plus 6 only for f3).
2. Answer EVERY merged item: `accept` with the change, `reject` with a reason, or `counter` with the
   change. Picture notes (f2's haze on sand, f4 to f7, the critics' angle, blur, safe-area, type-size
   and payoff-hold notes) are answered now with the change you will make in the replan against the
   new voice timing. Kill a shot or a beat when that is the honest fix. Fill `decision_log` (killed,
   changed, kept). Remove the `fact`, `spoken_lines` and `summary` helper keys or leave them; the room
   ignores extra keys.
3. Write the new six lines, in the same shape as the locked narration.json (hook_options, hook_who,
   hook_stake, pause_before_s, voice Sulafat), to
   `/home/user/alaskaaicarousels/out/2026-12-23/reel/narration_r2.json`, and run
   `python3 scripts/reel_voice.py --lint out/2026-12-23/reel/narration_r2.json --film` from
   `/home/user/alaskaaicarousels` until it is clean. No dashes, colons or semicolons, "can't" never
   "cannot", none of the banned words in `config/brand.yaml`, every date an ordinal.
4. Write the complete debate file to
   `/home/user/alaskaaicarousels/out/2026-12-23/room/debate.json` in the shape of the merge, with
   `"moderator": "room-moderator", "director": "director"`. Do NOT run `director_room.py submit`,
   `revoice` or any voice take yourself: the next phase runner submits the debate, re-voices the
   changed lines and briefs the replan.

Reply with at most six lines: the two file paths, the new text of each changed line, and the count of
accept, counter and reject.

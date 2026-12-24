# Director, deck Reel, voice stage (narration.json). Run 2026-12-23 (No.141), edition `2026-12-23`, lane `deck`

The room accepted your beats (`director_room.py submit 2026-12-23 beats` passed, 6 beats; b4 and b5
now say "percent precise" per the reel fact-check, keep that wording). The room is in round `voice`.
Your stage: write narration.json, the script for the ear (your agent definition, item 2). One stage,
then end. You do not voice it: the next phase runner lints it, voices it once with Gemini Sulafat and
submits the voice round.

Read:
- `/home/user/alaskaaicarousels/out/2026-12-23/room/beats.json` (the locked beats and payoff frame).
- `/home/user/alaskaaicarousels/out/2026-12-23/room/brief.json` (proposition, viewer, mandatories, target_runtime_s 40, claims C01 to C10 with quotes; say nothing beyond them).
- `/home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md` sections 3, 6.1, 6.2, 6.3, 6.7, 6.9 and 8.
- `/home/user/alaskaaicarousels/knowledge/PRODUCER_KIT.md` section 3 (narration.json schema) and the voice-round submit rules (grep `submit EDITION voice`).
- `/home/user/alaskaaicarousels/prompts/run/daily_social_delivery_owner.md` lines 156 to 176 (THE VOICE: deck Reel narration rules).
- `python3 /home/user/alaskaaicarousels/scripts/director_room.py status 2026-12-23` prints the round and the next step.

What to write: `{"lines": [...], "hook_options": [<lines[0]>, <alt>, <alt>], "hook_who": "...",
"hook_stake": "...", "pause_before_s": {...}, "voice": "Sulafat", "pronunciations": {}}`.
- Line one opens with a hard number in its first six words, said the way a person says it, never a
  question; it names who and the stake by 3.0 s (H3). `lines[0]` is one of the three hook_options.
- One new fact per sentence, each line traceable to a beat and its claim ids. About 12 percent error
  said once, attributed to NOAA Fisheries; 94 against 78 lands as the payoff; finer than 30 meters;
  survey years agree 95 percent of the time at similar locations.
- Sized for about 40 s at 160 to 185 words a minute (roughly 105 to 120 words). The last line gets
  `pause_before_s` 0.6 to 0.8 before it.
- House rules: no dashes, colons or semicolons, straight quotes, ordinal dates without the year,
  "can't", fewer commas, none of the banned words in `config/brand.yaml`, no follow or subscribe
  line, no "it's not X, it's Y", nothing about how the newsroom works.
- Run `python3 /home/user/alaskaaicarousels/scripts/reel_voice.py --lint <file> --film` on a scratch
  copy until it prints clean (Bash is for lint only; write the scratch copy with a heredoc under
  `/tmp/claude-0/`), and say the printed word count.

Return ONLY the narration.json object as your final message, then one line with the lint result.
The main session saves the object to `/home/user/alaskaaicarousels/out/2026-12-23/narration.json`
(beside copy.json, where deck_reel.py reads it), and the next phase runner voices it and runs
`director_room.py submit 2026-12-23 voice out/2026-12-23/narration.json <takes result.json>`.

# Brief: director, room round 2 again (script for the ear, voice refused on pace), deck Reel 2026-12-22 (No.142)

You are the director for tonight's deck Reel (lane `deck`, round cap three). The room is at round
`voice`. Brief (signed, 23 claims) and beats (your 7 beats) are locked. Your script was voiced with
Gemini Sulafat and the voice lock REFUSED it:

  A11: the takes read at 151 words a minute; the voice locks only at 160 to 185 (never time-stretch).

Read (paths only):
- `out/2026-12-22/room/brief.json`: the signed brief. `fact_check.notes` and the last mandatory carry
  the fact-checker's rules (no NMFS "logistically impracticable", no "above the ice", the drone is an
  option, never "required", 65 is a legal count of harassment).
- `out/2026-12-22/room/beats.json` (locked), `out/2026-12-22/room/narration.json` (your current script).
- `out/2026-12-22/room/result.json`: the seconds of every take, and what whisper heard.
- `knowledge/VIDEO_PLAYBOOK.md` sections 6.1 (hook), 6.3, 6.7 and A11 (pace).

How the lock measures pace (scripts/scene_plan.py lock_voice and scripts/director_room.py submit_voice):
words a minute = written words (whitespace tokens, so "120" counts as ONE word) times 60, divided by
(sum of the takes' seconds + 0.30 s between every pair of lines). Today: 72 words over 26.86 s of takes
plus 6 gaps (1.80 s) = 151. The takes themselves read near 161; short lines read slowest (line 4 at
129, line 7 at 129). To reach 160 to 185 the script has to change, not the voice:
- fewer, fuller lines (each line removed takes 0.30 s of gap out and short lines read slowly),
- numbers said as several words are counted as one: "120" and "150" each sound like three words, so
  writing them in words ("one hundred twenty") counts what the voice actually says. Your call whether
  that fits the on-screen and caption use of the narration.
- Keep about 25 s (the voice may run at most 32.5 s against the 25 s target).
- Keep the hard number in the first six words of line one, line one one of three hook_options, one new
  fact per sentence, the turn (C16, C17) and the payoff (C10, C11). Whisper heard line 3 as "asks"
  where the script says "asked": a rewrite of that line may fix it.

Gemini budget: 10 of 18 paid takes for this post are spent. Every UNCHANGED line (same words) is
cached and free; every changed or new line costs at least one take, and a refused lock with 7 or more
takes left must be voiced again. Change as few lines as reach the bar, and aim well inside it (about
168), so one voicing locks. The session keeps `pronunciations: {"NMFS": "N M F S"}` (it fixed a
misread); keep it.

Return as JSON in your final message (you can't write files; the session saves it, voices it and
submits it): `narration.json` with `lines`, `hook_options` (three), `claims_by_line` (one list per
line, claim ids from brief.json only), `hook_pick`, `pronunciations`, and, if you want a longer breath
before the payoff line, `pause_before_s` (a list, one per line; remember any pause over 0.30 s counts
against the pace). Lint with `python3 scripts/reel_voice.py --lint /dev/stdin <<'JSON' ... JSON` (Bash
only for that) and fix every finding. Also give your own words-a-minute estimate using the takes'
measured seconds for unchanged lines and about 2.8 words a second for new ones.

House rules: no dashes, no colons or semicolons, no emojis, straight quotes, "can't", no banned words
from `config/brand.yaml`, never 69, never AI or software detecting seals. Don't plan shots, voice,
render, post or touch git.

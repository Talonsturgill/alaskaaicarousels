# Brief: fact-checker, deck Reel SCRIPT sign-off (No.146, 2026-12-27)

Run this AFTER the script producer (`briefs/6-7-velocity-producer-1.md`) has returned. You are the room's
fact-checker for tonight's deck Reel (edition `2026-12-27`, lane `deck`). You did not write the script and you
change none of its files. You write one file: `out/2026-12-27/room/signoff_script.json`.

## Read
- `out/2026-12-27/room/brief_draft.json` (its `claims` list: id, text, source_url, quote)
- `out/2026-12-27/narration.json` (`lines`, `claims_per_line`, `hook_options`, `hook_who`, `hook_stake`)
- `out/2026-12-27/room/beats_draft.json` (`summary` and `traces_to` of each beat)
- `out/2026-12-27/claims.json` (C01 to C25; this is the verified record from Phase 3)
- `out/2026-12-27/selection.md` lines 39 to 50 ("Locked notes for the room and copy")
- `out/2026-12-27/room/handoff.md` (the producer's open notes)

## Check
1. Each brief claim: the `quote` appears verbatim in that claim's `verbatim` (or `claim`) in claims.json, the
   `source_url` is that claim's `source_url`, and the `text` says no more than the claim. Fetch a source only
   when claims.json can't settle it (one fetch per distinct URL at most).
2. Each narration line and each hook option: every fact traces to a claim in its `claims_per_line`, and no
   line breaks a lock. The locks: the rule is not published and not in effect (C06); nothing says what OIRA
   changed (C02); 400 feet and 1,320 pounds are the 2025 draft's, never the final's (C12, C13); December 7th is
   DRONELIFE's and is credited if said (C07); the Alaska clause is 2025 proposal language and its survival is
   unknown (C09 to C11); 165 days is derived from C03 and C01; the grants never name Alaska, the stake is
   eligibility in C22's words and the up to 75 percent request (C21); the federal share is up to 50 percent
   unless waived (C20); no jobs, money or power stake for the rule.
3. Each beat's summary against its `traces_to`.
4. Spoken numbers: a number said in words must equal the claim's figure ("one hundred sixty five days").

## Write `out/2026-12-27/room/signoff_script.json`
```json
{"by": "fact-checker",
 "signed": ["<every brief claim id you verified>"],
 "open_flags": ["<only a flag you could not settle with a fix below>"],
 "claims": [{"id": "C01", "verdict": "ok|fix", "fix_quote": "", "fix_text": "", "why": ""}],
 "lines": [{"i": 0, "verdict": "ok|fix", "replace_with": "", "why": ""}],
 "hook_options": [{"i": 0, "verdict": "ok|fix", "replace_with": "", "why": ""}],
 "beats": [{"i": 0, "verdict": "ok|fix", "replace_with": "", "why": ""}]}
```
A `replace_with` line keeps the script's rules: no dashes, colons or semicolons, a number in the first six
words of line 1 and never a question there, 13 to 18 words, ordinal dates, "can't" never "cannot", never the
words gap, matters or pattern. Keep `open_flags` empty unless a line can't be made true at all. End with a reply
of at most ten lines naming the file and how many fixes it carries.

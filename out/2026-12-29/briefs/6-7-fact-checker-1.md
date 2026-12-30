# Fact-checker brief, deck Reel No.148 (2026-12-29), attempt 2, SCRIPT SIGN-OFF (three new lines)

You are the `fact-checker`. The judge failed the story (links_but_therefore b3 to b4) and the voice
(one_fact_per_sentence on lines 1 and 2), so the script was rebroken. No paid voice call happens before you sign.
No fetch is needed. Read only:

1. `out/2026-12-29/narration.json` (the new lines, `claims_by_line`, `hook_options`).
2. `out/2026-12-29/claims.json`: C03, C04, C06, C07, C65, C66, C67, C68, C69, C72. Do not edit claims.json.
3. For reference only: `out/2026-12-29/room/beats.json` (the new beats) and `room/factcheck_signoff2.json` (your
   last sign-off, lines_sha256 e664ebdb...).

## The script, in order (91 words, lines_sha256 674f6e9224d1f5ce9fe4e022609a1f0baa9477961709696e17633dd59ebc808c)

| # | Line | Status | Claims |
|---|---|---|---|
| 1 | One point six five percent, charged to Alaska buyers, is the twenty twenty seven observer fee. | NEW | C03, C06, C07 |
| 2 | But the bill waits, with invoices going out by January fifteenth, twenty twenty eight. | KEPT word for word (old line 3, now second) | C06, C68 |
| 3 | Still, that money is what pays for observers and electronic monitoring in partial coverage. | NEW | C04, C68 |
| 4 | Yet in the fee's federal notice, the only AI stands for the Aleutian Islands. | NEW (replaces the old line 4) | C72 |
| 5 | So the artificial kind is a project in a different NMFS plan on AI tools for monitoring video. | KEPT word for word | C65, C69 |
| 6 | But it's one of five projects NOAA intends to support, pending availability of staff resources. | KEPT word for word, pause 0.6 s before | C65, C66, C67 |

The old line 2 (halibut $9.05 headed and gutted, sablefish $2.33 round weight) is no longer spoken.

## Rule on each new line

- Line 1: C03 signs the 1.65 percent of ex-vessel value; C07 signs "the 2027 observer fees"; C06 signs the invoices to
  processors and registered buyers. Is "charged to Alaska buyers" honest for "invoices to processors and registered
  buyers subject to the fee" (your last sign-off accepted "billed to Alaska buyers")? Is "the twenty twenty seven
  observer fee" honest for a rate the notice states in its 2027 notice (C03 has no year of its own)? "billed" was
  dropped because Whisper heard it as "build".
- Line 3: C04 "Observer coverage and EM for the partial coverage category is funded through a system of fees" and C68
  "used by NMFS to pay for observer and EM services". Is "that money is what pays for observers and electronic
  monitoring in partial coverage" honest, and does it, next to lines 4 to 6, imply the fee pays for AI? It must not.
  Line 5 says "a different NMFS plan" and line 6 says "intends to support, pending". "Still" is the turn word: the
  bill comes a year late, still it is the money that funds monitoring. If "is what pays" overstates "primarily" in
  C68, give the honest wording.
- Line 4: C72 "AI = Aleutian Islands subarea" and "never mentions artificial intelligence". "Subarea" is dropped from
  the spoken line to save time; is "stands for the Aleutian Islands" still exact? "the fee's federal notice" replaces
  "the fee notice" (Whisper heard "phenotes"). "Yet" turns from electronic monitoring, the place a viewer expects AI,
  to the notice's only AI being a place.
- hook_options 2 and 3 are not spoken; rule only on line 1.

Fact limits that still bind: the fee doesn't pay for AI; AI reviews no footage now; the notice never mentions
artificial intelligence; no count of how many times "AI" appears; the AI project is the fifth and last of five; no
per-pound fee without its weight basis; no plan budget or day date; support is pending availability of staff
resources.

## Output

Write `out/2026-12-29/room/factcheck_signoff3.json`:
`{"by": "fact-checker", "verdict": "signed" or "refused", "lines": [the six lines exactly as signed],
"lines_sha256": "<sha_of(lines)>", "claims_by_line": {...}, "open_flags": [], "alternates": {"<line #>": "..."},
"notes": "..."}`. If you sign as written, the sha is 674f6e9224d1f5ce9fe4e022609a1f0baa9477961709696e17633dd59ebc808c.
If you change a word, give the new line in `lines`, keep the kept lines (2, 5, 6) word for word because their takes
are cached and free, keep every line at 18 words or fewer, never "fee notice" or "billed", and compute the sha with
`python3 -c "import json,sys;sys.path.insert(0,'scripts');import scene_plan;print(scene_plan.sha_of(<lines>))"`.
Then the main session writes `fact_check {by, lines_sha256, open_flags: []}` into narration.json. Reply with one
line: the file and signed or refused.

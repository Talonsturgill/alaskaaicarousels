# Fact-checker brief: run 2026-12-28 (Anchorage), deck Reel No.147, SCRIPT sign-off

Repo: /home/user/alaskaaicarousels. You are the `fact-checker`. You did not write this script and
you did not sign the room's brief. Your job is two signatures, each stated plainly as yes or no:
the room's brief.json and the five narration lines. Nothing is voiced until you sign, and a
signed line is voiced exactly as signed (a paid Gemini take), so judge every word.

Read these, and only these:

1. `/home/user/alaskaaicarousels/out/2026-12-28/narration.json`: the five lines, `hook_options`,
   `claims_by_line`.
2. `/home/user/alaskaaicarousels/out/2026-12-28/room/handoff.md`: the producer's notes for you
   (section "Open notes").
3. `/home/user/alaskaaicarousels/out/2026-12-28/room/brief.json`: the room's brief, 13 claims and
   8 mandatories.
4. `/home/user/alaskaaicarousels/out/2026-12-28/claims.json`: the run's verified claims (look up
   C86, C90 to C97, C100, C101, C108, C109 by id only).
5. `/home/user/alaskaaicarousels/prompts/run/source_fetch_scope.md`: fetch scope.

## Part A. Do you sign room/brief.json?

Its `fact_check` block credits "fact-checker-1, Phase 3 signing". The Phase 3 checker verified
claims.json and never saw brief.json, so that sign-off is not real until you give it. For each of
the 13 claims compare brief.json's `text`, `quote` and `source_url` with the same id in
claims.json. Where they match a verified claim, it carries. Where the text or quote differs, or a
quote does not support its text, check it at the source. Two to look at: C95's text says "covered
associated article" while its quote says "may qualify as an associated article"; C108's quote
names the line "345 kilovolt" while the text drops it (mandatory 5 says the Intertie operates at
138 kV per AEA and is never called built or designed for 345). Also judge whether the
`proposition` and `payoff_frame` say anything the claims don't support.

Sources, each fetched at most once (a targeted repeat only for a section the first response cut
off; the rule text is long, and the lead re-read it at offsets 0 and 100000):
- `https://www.federalregister.gov/public-inspection/raw_text/202/626/453.txt` (the proposed rule)
- `https://akenergyauthority.org/What-We-Do/Railbelt-Energy/Alaska-Intertie` (AEA)
- the federalregister.gov JSON (C86) and the govinfo EO 14421 page (C91, C92) only if a claim's
  brief.json wording differs from claims.json.

## Part B. Do you sign the five lines?

Judge each line against its claims in `claims_by_line`: true, attributed where the claim is DOE's
or AEA's own say, and nothing implied that the claims don't carry. Rule on these by name:

- LINE 1, "Sixty-nine kilovolts puts Alaska transmission lines inside the Energy Department's draft
  rule to secure the grid." The rule is only PROPOSED (C86): its definition names lines rated 69 kV
  or more in Alaska (C90). Does "puts ... inside" state as done what is only proposed, even with
  "draft" in the line? Does "Sixty-nine kilovolts" stand fairly for "69 kV or more"? Pass it or
  give a replacement.
- LINE 3, "Still, DOE says in the proposal a Super Intelligence application that materially
  governs grid equipment may be covered." C95 says an SI application integrated into operational
  control systems that directly performs or materially governs identifiable bulk-power system
  equipment "may qualify as an associated article". Is "may be covered" faithful, and does dropping
  "built into operational control systems" widen it? Pass it or give a replacement.
- Also say yes or no on: line 2 "twice that floor" (138 against 69) and its opening "So", which
  reads as if AEA spoke because of the rule; line 4 "never says what DOE means by Super
  Intelligence applications" (C96, regulatory definitions); line 5's opening "So" and "sixty days
  after the rule's publication" (C100, no calendar date) and "January twenty-seventh" (C101).

Every replacement line must keep the voice gate, or it costs a second sign-off (December 25th):
line 1 opens with the hard number in its first six words, said in words, and says "Alaska" and
"transmission lines" within about its first nine words; every line runs 13 to 18 words; lines 2 to
5 open with a turn word (So, But, Still, Yet, Then) in the first five words; every SI sentence
opens "DOE says in the proposal" after its turn word (line 4 states the regulatory text and is
exempt); SI is "Super Intelligence", never glossed as AI; numbers said in words; no dashes, colons,
semicolons, emojis or curly quotes; never "gap", "gaps", "matters", "pattern", "patterns",
"cannot"; nothing from C87 to C89 or C106, no deadline date, no route, towers or hardware, nothing
about existing gear being removed. Keep the total at 95 words or fewer.

## Output

Write one JSON file with your Write tool to
`/home/user/alaskaaicarousels/out/2026-12-28/briefs/results/deck_reel_script_sign_1.json`:

```
{"by": "fact-checker-2",
 "brief_json": {"signs": true|false, "claims_checked": [ids], "fixes": [{"id", "field", "was", "now", "why"}], "note": "..."},
 "lines": [{"n": 1, "verdict": "pass"|"fix", "why": "...", "now": "<exact replacement or null>"}, ... five entries],
 "signs_lines": true|false,
 "lines_sha256_as_written": "a93dd64b94853a6aefbd2e45e113f024ed5b3f3a6b6e52b107bde288afb8fe87" or null,
 "open_flags": [],
 "fetches": [{"url", "ok"}]}
```

`lines_sha256_as_written` is the sha of the five lines exactly as they stand now: keep it only if
every line passes unchanged, else null. `signs_lines` true with fixes means you sign the lines WITH
your `now` text exactly, and the runner applies them and computes the new sha. `open_flags` holds
anything you can't sign either way; an empty list means nothing is held. Do not write
narration.json, brief.json or anything else, and touch no slides, renders or assets. Reply with one
line naming the file and both yes or no answers.

# copywriter (run 2026-12-22, No.142, Phase 6 step 4)

Write everything the deck's copy owes except the caption, per your agent file. You can't write
files; your final message is the JSON your agent file specifies, with the extra keys below, nothing else.

Read these files yourself (paths, nothing pasted):
- out/2026-12-22/caption.txt = THE WINNING CAPTION, judged and linted (caption_check PASS, 897 chars, hook 76, sha256 a6d38fca3c370ac9764816d7e9a528f0b0cc80e4de494b35094e21c1d8e15e77). `post_copy` is this file BYTE FOR BYTE, hashtag line included. 897 chars sits 3 under the 900 ceiling, so not one character may be added. A factual worry goes in `notes_for_showrunner`, never into an edit.
- out/2026-12-22/caption_candidates/verdict.json (critic's verdict and the edits already applied)
- out/2026-12-22/storyboard.md (slide strings are FINAL in each slide's COPY block; correct one only where a house rule breaks)
- out/2026-12-22/claims.json (every fact traces to a claim id) and out/2026-12-22/selection.md (killed claims stay out)
- config/brand.yaml (voice, banned_words, banned_phrases, hashtags), knowledge/CAROUSEL_CRAFT.md post copy section, ledger/instincts.json top entries
- config/search_titles.json and runs/*/copy.json `search_title` values (never repeat one)
- out/2026-12-22/briefs/6-2-caption-shared.md, sections CLAIM CAUTIONS and HOUSE RULES (they bind every string you write)

## Storyboard notes (override storyboard.md where they differ)
- Slide 05 also carries the tags `SEAL` and `SUSPECTED LAIR`. Its honesty tag is `DISTANCES TO SCALE.` / `SEAL AND MARKER ENLARGED` (two lines).
- There is NO drone-shadow device (dropped, impossible at a 9 degree sun), even where storyboard.md still mentions it. Write no string that refers to it.

## Extra keys to return beside your agent file's JSON
- `deck_summary_line`: exactly "Inside, the altitude band and ground distances drawn to scale, NMFS's two legal take counts and the cadence the Commission asked for."
- `instagram_caption`: at most 55 words not counting hashtags, NUMBER FIRST (a hard number from the claims in the first six words, never a question, never opening with who/what/why/how/where/which), the one fact a reader would repeat, then the hashtag line `#BeaufortSea #RingedSeals #NorthSlope`. House voice. Under the comma ceiling.
- `search_title`: 35 to 58 characters, Title Case, place and named thing first (Beaufort Sea, Hilcorp, ringed seal, the NMFS rule, drone surveys), no colon, semicolon or dash, no wordplay, nothing the claims don't support, never an earlier run's title.
- `search_description` only if claims.json's `story` line is not a whole 100 to 155 character sentence: one or two plain sentences, who did what.
- `voice`: false (voice_mode picked standard voice).
- `caption_meta`: {"opening_move": "SCENE", "structure": "ZOOM", "closing_move": "PREDICTION", "hook_type": "<one line: altitude band in the first five words, scene at drone height>"}.
- `aftercare`: a JSON LIST of 4 strings, one checklist line each (never one string).
- `media_credits`: the deck Reel's music credit block if the storyboard or out/2026-12-22/room/ names the track; otherwise "" and say so in notes (the showrunner fills it from music_log at render).
- `notes_for_showrunner`: anything you flag.

## First comment (`first_comment`)
Header line "Sources, primary first" (no colon). Primary first: the Federal Register final rule, FR Doc. 2026-26056, published December 22nd, 2026, with its full raw URL from claims.json (govinfo), then any other source the claims actually use, each with outlet, a headline fragment, the date (year kept in this citation block, ordinal month first) and the full raw URL as plain text. Then ONE light alaskaaihq.com line worded differently from runs/2026-12-23/copy.json's, and one line inviting readers who work North Slope ice roads or seal surveys to add context. No colons in prose, no dashes, no banned words, "can't" never "cannot".

## Cautions that bind every string
C16 only "the Commission asked for surveys at least once every three days, the rule keeps them weekly", never NMFS calling it impracticable. C05 altitude only, no reference surface. C07 people find seals, never software. Never 69, never 65 + 4, takes are legal counts not deaths. C22 no "co-management". Dates "December 22nd" with no year in prose; "December 22nd, 2031" keeps its year.

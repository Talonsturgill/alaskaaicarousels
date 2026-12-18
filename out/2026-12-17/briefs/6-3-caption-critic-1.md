# Brief: caption-critic, Phase 6 step 3 copy chamber, run 2026-12-17, Carousel No.140 (CIPLink)

You judge the two caption candidates from tonight's room and return the JSON your agent file
defines (winner, verdicts, one_fix, if_neither), plus a `deck_summary` field holding the winner's
deck summary line verbatim (after your fix, if the fix touches it). You have Read only: return the
JSON in your final message and the main session saves it verbatim to
`out/2026-12-17/copy_room/critic.json`.

## REVIEW IS AT CAP: YOUR VERDICT IS FINAL

`run_cost.py review-room` says AT CAP tonight (11.1 percent against the owner's 10). There is no
extra director round. Pick A or B and give at most ONE concrete fix, written as exact replacement
text the showrunner can apply byte for byte. "neither" means the showrunner writes the caption
itself under the same laws, so use it only if both truly fail; if you return it, `if_neither` must
name the move and structure and say why in one sentence.

## The candidates (all paths under /home/user/alaskaaicarousels)

- A = `out/2026-12-17/copy_room/director-1.json` (CONTRADICTION / COUNTDOWN / PREDICTION close).
  Caption text alone: `out/2026-12-17/copy_room/candidate-1.txt`.
- B = `out/2026-12-17/copy_room/director-2.json` (MAP MOVE / BRAID / PRICE close on C50's four
  options). Caption text alone: `out/2026-12-17/copy_room/candidate-2.txt`. Director 2's side notes
  (what it left out for length, a more literal C53 wording it offers): 
  `out/2026-12-17/copy_room/director-2-notes.md`.

## Machine lint, already run (scripts/caption_check.py --ledger ledger/captions.json --deck-summary)

Both PASS with no fails and no warns. Reports: `out/2026-12-17/copy_room/caption_report-1.json` and
`caption_report-2.json`.
- A: PASS, 878 chars, hook 118, 5 commas (0.6 per 100 chars against a 1.05 budget).
- B: PASS, 866 chars, hook 100, 7 commas (0.84 per 100 chars against a 1.05 budget).
The cap is 900 characters, so any fix that adds text must fit: A has 22 characters of room, B 34.
The lint does not judge craft, truth or the anti-template bar. That is your job.

## Read, in this order

1. `knowledge/CAPTION_CRAFT.md` (menus, banned furniture, the hook stands alone, no first person,
   no sentence opening on "And" or "But").
2. `config/brand.yaml` (`banned_words`, `banned_phrases`, hashtag guidance, `deck_summary_line`).
3. `ledger/captions.json`, the last 12 entries (anti-template bar). The burn list the directors
   wrote against is pasted in `out/2026-12-17/briefs/6-1-caption-director-1.md` ("The burn list").
4. `out/2026-12-17/claims.json`, claims C43 to C61. Check every number, date and attribution in
   both captions against them, and each claim's `notes`.
5. `out/2026-12-17/storyboard.md` ("Deck header", "Claims index", the nine `## SLIDE` COPY
   blocks) and `out/2026-12-17/selection.md` (guardrails), so the deck summary line names what
   the deck really contains.

## Story guardrails to judge against (hard)

- No link from CIPLink to data centers or AI, not even as a possibility.
- No "pair" of cables. No landfall town beyond C59's "converter stations near Beluga and Soldotna".
- No derived numbers (no fraction, no percent of the share). Numbers exactly as claimed: about
  $413 million, $206.5 million federal and $206.5 million non-federal match, $64.2 million
  secured, $142.3 million still to be found.
- C51 is AEA's stated intention "subject to funding availability" and must read as one.
- C61 is the December 15th capital list's content, never "the state won't fund it".
- C53: check B's "The project area has none known" against the claim's wording and the slide.
- C56 (cable bids around April 2027) and C44 (December 22nd at 2 p.m., prequalification) must
  carry their own hedges and terms; check A's countdown lines and B's "Cable makers' answers".
- House law: no colons except clock times, no semicolons, no dashes, no emojis, straight quotes,
  dates month first with the ordinal and the year dropped when it is 2026, "can't" never
  "cannot", never "gap", "matters" or "pattern", hook under 140, 300 to 900 chars, exactly 3
  niche hashtags as the last line, closes on a real question, deck summary line on its own line
  and not the hook or the close.
- The closing move must differ from the last run's (FORK, December 16th) and a PRICE or
  PREDICTION close must be phrased fresh against the ledger's earlier PRICE and PREDICTION closes.

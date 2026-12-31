# Brief: caption critic, run 2026-12-30 (No.149), Alaska.Ai deck, round 1

Return ONLY your JSON verdict (the schema in your agent file, plus a `deck_summary` field for the winner) as your
final message. The main session saves it verbatim to out/2026-12-30/caption_candidates/verdict.json.

A = out/2026-12-30/caption_candidates/director-1.json (SCENE + INVERTED PYRAMID, close FORK)
B = out/2026-12-30/caption_candidates/director-2.json (CONTRADICTION + PUNCH THEN PROOF, close PREDICTION)

Read: both candidates, knowledge/CAPTION_CRAFT.md, out/2026-12-30/claims.json (story S01, S01-C01 to S01-C17),
out/2026-12-30/selection.md (LIMIT 1 and LIMIT 2 bind every word), out/2026-12-30/storyboard.md (deck header only,
for what the deck holds), the burn list out/2026-12-30/briefs/_caption_burns.txt, and the last 12 entries of
ledger/captions.json. No.148 (December 29th) is not in the ledger yet: runs/2026-12-29/copy.json (`post_copy`,
`caption_meta`) is the most recent shipped caption, so read it for shape too.

Machine results already run by the phase runner (reports beside each copy in out/2026-12-30/caption_candidates/checks/):
- A: caption_check.py with --ledger, --deck-summary and --copy (caption_meta graded): PASS, 0 fails, 0 warns,
  885 chars, hook 109. caption_gate (linkedin, facebook, instagram short caption): no blocks. style_lint clean.
- B: caption_check.py: FAIL, one fail only: VARIETY, opening_move CONTRADICTION was used 2026-12-23, inside the
  ledger's last-6 window. 882 chars, hook 120. caption_gate: no blocks. style_lint clean.
- Both: on LinkedIn the gate joins the opening lines so the first 250 characters read as one paragraph (an exact
  rewrite, not a block). Judge the hook as that joined paragraph.

Facts you must hold:
- B's director flagged its own open as burned. The ledger's divergence rule is a hard fail, so B can't win as
  written. If B's proof lines are the stronger material, say so in `one_fix` or `if_neither`, naming an unburned
  opening move (not THE ABSURD DETAIL, QUOTE FIRST, COLD NUMBER, TIMELINE COLLAPSE, LEDGER TALLY or CONTRADICTION).
- S01-C18 ("AI and deep learning appear nowhere in the decision") is PENDING, unsigned. The main session is checking
  it. Treat any sentence that rests on it ("The decision never uses the words") as unsupported. A does not use it.
- B's absence hook also reads close to No.148's ("The notice never mentions artificial intel..."): weigh that on
  your anti-template bar.
- Forbidden closes tonight: WHO DECIDES (No.148) and NEW: THE TEST CASE (No.147). Structures ZOOM, Q AND A, BRAID
  are burned, and No.148 used COUNTDOWN.
- Never DNR judged, weighed or rejected the paper or "AI"; "stay on the existing findings", never "go ahead"; never
  "2028" or "expires"; the AI label is the paper's own (S01-C10, C11, "listed with").

Bars: the five in your agent file, the deck summary line (verbatim in the caption, not the hook and not the close),
"can't" never "cannot", and the Instagram caption (at most 55 words excluding hashtags, number first). One fix at
most for the winner. On "neither", give the move and structure to reassign to ONE director.

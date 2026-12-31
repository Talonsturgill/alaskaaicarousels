# Handoff, deck Reel 2026-12-30 (No.149), lane deck, SCRIPT stage done

Producer: velocity-producer-1. Stage ended at the fact-checker's STOP. Nothing was submitted or voiced.

## Done (in out/2026-12-30/room/)
- brief.json: proposition (one sentence), viewer, payoff_frame, mandatories (LIMIT 1, LIMIT 2 and the deck's
  Honesty bindings), target_runtime_s 34, claims S01-C01 to S01-C17 with source_url and quote, and the NEW
  proposed claim S01-C18 ("The DNR decision's text never uses the words AI, artificial intelligence, machine
  learning or deep learning", source the signed decision PDF, attachment 166054). It is an absence claim with no
  verbatim: the fact-checker signs it from a read of all four pages. The deck's slide 04 needs it signed either way,
  and narration line 4 uses it.
  `fact_check` is a placeholder (by "", signed [], one open flag). The fact-checker fills it and clears open_flags.
- beats.json: six beats, THEREFORE, BUT, BUT, THEREFORE, THEREFORE, each traced to claim ids, plus payoff_frame.
- narration.json: six lines, 90 words. `reel_voice.py --lint ... --film` prints clean. Last line pause 0.7 s.
  hook_who "Fish and Game", hook_stake "Cook Inlet beluga" (both inside the first nine tokens). AI is spoken as "A I".
  lines sha_of = 7887d4bbcc3169d76bde1892902305cee21bc05d78846e3e2ddb9276eb09c2d5 (scene_plan.sha_of(lines)).

## Narration as written
1. One Fish and Game comment carried Cook Inlet beluga science into a state lease decision. (S01-C01, C06, C07)
2. So the decision lists fifteen publications cited in it, from journal papers to a federal review. (C08, C07 notes, USFWS review)
3. Yet one is an open source deep learning framework built to hear endangered beluga whales. (C09 title, C10)
4. Still, the decision itself never uses the words AI, machine learning or deep learning. (C18, proposed)
5. Instead the director wrote that the whole comment will strengthen future decisions, but justifies no supplement. (C12, C03)
6. So it's retained, and reviewed when the state drafts its next Cook Inlet finding. (C13)

## Next (`director_room.py status 2026-12-30` prints round brief)
1. The orchestrator's fact-checker signs brief.json (`fact_check {by, signed: [S01-C01..S01-C18], open_flags: []}`)
   and narration.json (`fact_check {by, lines_sha256, open_flags: []}`), then
   `director_room.py submit 2026-12-30 brief out/2026-12-30/room/brief.json` and `submit ... beats ...beats.json`.
2. The build producer voices the signed lines once (deck_reel.py --film --measure, with a copy.json beside
   narration.json) and goes on from step 3 with `--lane deck`.

## Open notes
- Pace risk: 90 words should measure about 32 to 34 s. If the measure runs past 35 s, cut "from journal papers to a
  federal review" in line 2 first. Changing a line voids the signature.
- Line 5's "the whole comment" carries LIMIT 2 (one answer to all of ADF&G's material). Line 6's "it" is the comment.
  The picture must not show DNR picking out the beluga card.
- The script never says "go ahead", "January 19th", "2028", Castellote, Paine or Susitna. No pronunciations are needed
  beyond "AI".
- A caption writer must not claim that DNR judged, reviewed or rejected the AI paper, or that the sales go ahead.

## Gemini takes
0 spent for this post, 0 for the run (reel_voice.spent). 18 left for the post, 60 for the run.

## Signed (orchestrator's fact-checker, 2026-12-31 07:11Z to 07:12Z)
- brief.json fact_check {by: fact-checker, signed S01-C01..S01-C18, open_flags []}. S01-C18 is now in out/2026-12-30/claims.json (verified from the rendered images of all four pages of attachment 166054, needs_softening true: say "never uses the words", nothing wider); claims_check PASS 84/84. The room brief's S01-C18 `quote` still holds the old PROPOSED placeholder and a `status` key: copy claims.json's S01-C18 verbatim into `quote` and drop `status` before `submit brief` (ids and signature unchanged).
- Line 3 was reworded by the checker: "Yet one describes an open source deep learning framework built to hear endangered beluga whales." Lines 1, 2, 4, 5, 6 unchanged. narration.json fact_check {by: fact-checker, lines_sha256: 0e5405b6c619729de6db28fda3d96b01f10fc32d0ed9c5c657743851624eb63b, open_flags: []}, matches sha_of(lines); lint --film clean, 90 words. The old sha 7887d4bb... is void.

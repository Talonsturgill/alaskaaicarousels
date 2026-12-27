# Handoff: 2026-12-26-velocity-1, SCRIPT stage done

Worktree: /home/user/velocity-worktree. Room: out/2026-12-26-velocity-1/room (round `voice`).

## Done and locked
- brief.json (out/2026-12-26-velocity-1/room/brief.json): submitted, signed, 14 claims
  (C01 C04 C05 C06 C07 C08 C09 C10 C11 C12 C13 C16 C17 C18), target_runtime_s 32, stakes land, fish_and_resources.
- beats.json (same dir): six beats, BUT, BUT, THEREFORE, THEREFORE, BUT. Submitted.
- out/velocity/2026-12-26-velocity-1/narration.json: six lines, 89 words (16/16/14/15/14/14),
  hook_who "Alaska researchers", hook_stake "wildlife", last line pause_before_s 0.7.
  `reel_voice.py --lint ... --film` clean. NOT YET SIGNED (no fact_check block).
- out/velocity/2026-12-26-velocity-1/copy.json: document_title, deck_summary_line.

## Narration as written
1. December 22nd, Alaska researchers aimed AI at wildlife and land reports, with a team in Arizona.
2. But only two of the seven listed authors work at the Alaska Native Tribal Health Consortium.
3. Yet the paper's own example report is from Alaska, a dead whale washed ashore.
4. So it fuses a report's text and images, then reranks matches by place and time.
5. That's why, the authors report, it outperforms text only AI at ranking similar reports.
6. Still, it's a research framework, tested on data from the Local Environmental Observer Network.

## Next
1. Orchestrator's fact-checker signs narration.json: `fact_check: {by, lines_sha256, open_flags: []}`.
   Points for it to weigh: line 1 "Alaska researchers aimed AI" (they are two of seven co-authors, line 2 says so;
   "with a team in Arizona" = the four ASU authors, Woodwell not named); "wildlife and land reports" frames the
   paper's "unusual environmental events" as land and wildlife subject matter (brief allowed); line 4 place and
   time rests on C06's note (summary, not verbatim).
2. Build producer, step 3: voice once (`deck_reel.py --film ... --measure --copy copy.json --out ...`), then
   `director_room.py submit 2026-12-26-velocity-1 voice narration.json result.json`. Status prints: "write
   narration.json ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`".
   H3 timing is tight-ish: "wildlife" is word 8, check it starts by 3.15 s in voice_timing.json.

## Open notes for picture and captions
- Never draw a dead whale; never imply ANTHC or LEO uses the tool; never "ANTHC's LEO Network"; no accuracy figures,
  report counts or dataset size; do not expand CAMERA; not brand new (June preprint, C17).
- Do not say who posts to LEO (killed).

## Gemini
0 of 18 takes spent for this post (reel_voice.spent: (0, 0)). Revoices left: 2.

## Fact-check stage (phase runner, 2026-12-27 ~07:00Z): SIGNED, BUILD stage next
- Verdict out/velocity/2026-12-26-velocity-1/narration_check.json ("fix"): lines 1, 3, 4 replaced word for word;
  hook_options 2 and 3 rewritten off the "wildlife and land" / Alaska-led framing; copy.json document_title replaced word for word.
- Lint refused hook_stake "environmental events" (H3, past the first 9 words). Line 1 kept word for word;
  hook_stake set to "aimed AI" (in window). Script now 87 words (14/16/14/15/14/14). Lint clean.
- narration.json fact_check {by fact-checker, lines_sha256 31c1d7ee...a776, open_flags []}. beats.json beats 1, 3, 4
  summaries and brief.json viewer synced to the corrected framing (not resubmitted).
- Now banned in picture and copy: "wildlife and land reports", "Alaska researchers aimed" (always "Arizona and Alaska
  researchers"), "example report is from Alaska", one pipeline (CAMERA and ASTRA are two separate methods).

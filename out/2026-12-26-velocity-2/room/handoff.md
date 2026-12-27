# Handoff: 2026-12-26-velocity-2, SCRIPT stage done

Worktree: /home/user/velocity-worktree. Room: out/2026-12-26-velocity-2/room (round `voice`).

## Done and locked
- brief.json (out/2026-12-26-velocity-2/room/brief.json): submitted, signed, 10 claims
  (C01 C02 C05 C07 C09 C10 C11 C12 C15 C16), target_runtime_s 33, stakes schools, land.
- beats.json (same dir): six beats, THEREFORE, BUT, THEREFORE, BUT, BUT. Submitted (event "beats broken" = beats accepted, round moved to voice).
- out/velocity/2026-12-26-velocity-2/narration.json: six lines, 93 words (17/16/15/14/15/17 by whitespace count),
  hook_who "Alaska's land-grant university", hook_stake "can compete", last line pause_before_s 0.7,
  pronunciations UAF -> "U. A. F.". `reel_voice.py --lint ... --film` clean. NOT YET SIGNED (no fact_check block).
- out/velocity/2026-12-26-velocity-2/copy.json: document_title, deck_summary_line.

## Narration as written
1. December 23rd, Alaska's land-grant university can compete for farm AI research under a newly signed law.
2. Now the farm bill says research grants may be made for agricultural uses of artificial intelligence.
3. Yet it goes further, naming schools like it among those eligible to host research hubs.
4. So one hub focus area is digital agriculture, including artificial intelligence and remote sensing.
5. But the law names no dollar amount for the AI research grants or the hubs.
6. Until Congress appropriates money, there's no hub to win, and UAF stays a school that can compete.

## Next
1. Orchestrator's fact-checker signs narration.json: `fact_check: {by, lines_sha256, open_flags: []}`.
   Points to weigh: line 1 makes UAF the grammatical subject only as an eligible school (C12 wording "can compete"),
   the date is the signing (C01), "newly signed law" carries it. Line 3 "schools like it" stands for the 1862
   Institutions class (C10, "among those eligible" keeps "include"); UAF's 1862 tie rests on C15/C16. Line 4 is a
   category in the text (C11), not a project. Line 6 "Until Congress appropriates money" paraphrases "subject to
   the availability of appropriations" (C09); "no hub to win" = no hub established yet. Line 3 omits "at least one"
   because it names no count. Line 1 hard number: "December 23rd" in words 1 and 2; who and stake in the first 9 tokens.
2. Build producer, step 3: voice once (`deck_reel.py --film ... --measure --copy copy.json --out ...`), then
   `director_room.py submit 2026-12-26-velocity-2 voice narration.json result.json`. Status prints: "write
   narration.json ... voice it ONCE with Gemini Sulafat ... then `submit EDITION voice narration.json result.json`".
   H3 timing: "compete" is token 9, check it starts by 3.15 s in voice_timing.json.

## Open notes for picture and captions
- Picture idea from pick.md: enrolled bill pages turning to the two highlighted lines (7207(26) and 7211(c)(7)),
  then a coded Alaska map with Fairbanks from the gazetteer, an empty hub marker that stays unlit (payoff frame).
- Never: Mar-a-Lago, $1.4 trillion, a public law number, money coming to Alaska, UAF applied or will host,
  "an 1862 Institution" as a bare fact, "only AI lines in the law", an Alaska farm drawn as getting AI now,
  the SNAP order, cloture votes. "First comprehensive since 2018" only attributed to the White House.
  "Nearly 1,400 pages" and "Palm Beach, Florida" only attributed to Alaska Beacon. Senate 88 to 9 on December 18th,
  House 376 to 43 on December 11th, if used on screen, with chamber named.

## Gemini
0 of 18 takes spent for this post (reel_voice.spent: (0, 13), run 13 of 60). Revoices left: 2.

## Fact-check stage (phase runner, after narration_check.json verdict "fix")
- Applied checker replacements: line 3, line 6 (trimmed), hooks 1 to 3, copy.json document_title and deck_summary_line, word for word.
- Lint refusals (L3 104 words, H3 stake/who past 9 tokens) forced smallest edits: line 1 now "December 23rd, Alaska's land-grant university can compete to host AI research hubs under the farm bill." (the checker's own hook 2 framing); lines 2 and 4 "artificial intelligence" -> "AI"; line 6 "Every hub depends on appropriations, so for now UAF is eligible to compete, with no award." (no dollar figure is said in line 5).
- reel_voice --lint --film clean, 94 words. hook_who "Alaska's land-grant university", hook_stake "can compete" ("compete" is token 9).
- SIGNED narration.json fact_check {fact-checker, lines_sha256 36838e1e...03f3c5, open_flags []}.
- beats.json (beats 1, 3, 6, payoff_frame) and brief.json (proposition, payoff_frame) synced: hub eligibility only, not 7207 grants.
- Next: build producer (briefs/4.6-p3-velocity-producer-5.md in the run checkout). Gemini 0 of 18.

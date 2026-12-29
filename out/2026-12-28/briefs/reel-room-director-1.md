# director, deck Reel room, first look debate answers and one build pass of plan changes
Edition 2026-12-28, deck Reel No.147, round `room`, FIRST LOOK. Owner, live: 'Hustle up and ship'. ONE build pass follows your answers, then the video-judge scores. Follow .claude/agents/director.md (section 4, debate answers). Bash only for `scripts/scene_plan.py validate`.

Inputs (absolute paths):
- Moderator's merged list (answer EVERY item): /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/reel_room1_merge.json
- The four notes: /home/user/alaskaaicarousels/out/2026-12-28/room/notes/round-0/{naive-viewer,critic-swipe,critic-craft,fact-checker}.json
- Scene plan: /home/user/alaskaaicarousels/out/2026-12-28/room/scene_plan.json
- Voice word times (LOCKED, signed): /home/user/alaskaaicarousels/out/2026-12-28/room/voice_timing.json
- Stills index: /home/user/alaskaaicarousels/out/2026-12-28/room/build/stills/index.json ; kit: /home/user/alaskaaicarousels/out/2026-12-28/room/build/kit.json ; shot source: /home/user/alaskaaicarousels/out/2026-12-28/room/build/custom/V147Grid.tsx
- Playbook sections 5 to 8: /home/user/alaskaaicarousels/knowledge/VIDEO_PLAYBOOK.md

LEAD'S STEER (binding):
- KEEP THE SIGNED VOICE WORDS. Reject, with the reason "needs new spoken words; narration is signed by fact-checker-3 and locked", every note whose fix changes l1 to l5 (expected: critic-swipe:s3, naive-viewer:n2, n6, n8, the spoken half of n3/n4/n7). On-screen label edits are allowed only if every label still traces to a claim already cleared by the fact checker.
- Both FACT flags are FIXED (accept):
  f1 (s3-a preamble page): DROP the body sentence; keep the heading DOE SAYS IN THE PROPOSAL. The condition lives in s3-b's MAY QUALIFY, WITH CONDITIONS / IF THE RULE'S OTHER TESTS ARE MET tag (cleared by the checker).
  f2 (s1-c proposed rule page): the body reads "Transmission lines rated 69 kV or more ... Alaska ..." with the ellipses, or the full four-place list "contiguous U.S., Alaska, Hawaii and the Territories". Pick one, at 48 px or more.
- PICTURE CHANGES ON THE TURN WORDS (critic-craft:c1): shot starts move from the music grid to the word onsets: s2-a 5.96 ("So"), s3-a 11.75 ("But"), s4 17.95 ("Yet"), s5-a 23.32 ("So"). Shift the preceding shots' durations to match.
- ALASKA COMPLETE BEFORE 2.5 s (critic-swipe:s1, s2, s4; naive-viewer:n1): frame 0 shows the 69 kV readout already lit and large (not a needle at rest); s1-b draws the WHOLE outline, mainland first, complete by "Alaska" at 2.118 s and no later than 2.5 s. Drop the repeated "LINES RATED 69 kV AND UP" label on s1-b (the readout carries the number).
- HOLD NOT DEFINED LONGER (critic-swipe:s5, s6; critic-craft:c9): merge s4-a and s4-b into ONE shot on one set, 17.95 to 23.32. The list lands on "list" 18.988, the SUPER INTELLIGENCE row opens empty on "terms" 19.507, the NOT DEFINED stamp strikes on "never" 19.766, the row label lights on "Super" 20.804, and the frame holds still to the cut at 23.32 (about 3.55 s, the named payoff hold). Camera hold, no paper sway.
- PAY OFF ON THE UNDEFINED SUPER INTELLIGENCE ROW, NOT THE DIAL (critic-swipe:s7, critic-craft:c10, c11, naive-viewer:n9): s5-b starts on "and" 26.006 and returns to the stamped SUPER INTELLIGENCE / NOT DEFINED row, with the 60 DAYS window and the WEBINAR JANUARY 27TH tag landing beside it ("webinar" 27.118, date on "January" 27.673). Payoff_frame and ending text updated to match. Loop (critic-swipe:s8): find a match back to frame 0 that needs no new words; if none, counter with the honest seam and log the cost.

Cheap craft fixes to accept in the same pass: stop the Paper sway/rot timer (c13); every load-bearing string at 48 px or more, fewer rows (c14; drop the Covered transaction row if the list must shrink, n7); fix the FLOOR / arc and hub / 138 kV overlaps (s9, c15); props list every on-screen string (c16); camera moves start on a named word, not shot length (c12); merge s3-b and s3-c into one shot, lamps on "controls", tag on "conditions" 16.956 (c7, c8); drop TWICE THE FLOOR text, the needle sweep carries "twice" (c11); Healy pin lands on "Healy" 7.983 (n3); the 138 kV label names one line, for example "AEA, 138 kV", so screen and voice don't give two names (n4).
Characters (c2 to c6, c17, n5, n8): the official is never named by the voice. Your call, but the cheapest honest fix is to cut him (the pages and the stamp act), keep the reader in s5-a only, entering on action on "write" 24.617 with a writing verb, framed at 50 percent of frame height or more. Log what you killed.

Output, as your whole reply, TWO fenced JSON blocks:
1. debate.json: the merge file with every `response` (accept, reject, counter), `change` for accept/counter, `reason` for reject, and a `decision_log` (killed, changed, kept). Saved by the main session to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/reel_room1_debate.json.
2. The revised full scene_plan.json, validated with `python3 /home/user/alaskaaicarousels/scripts/scene_plan.py validate <your plan> --voice /home/user/alaskaaicarousels/out/2026-12-28/room/voice_timing.json` to no hard fail (for validate, write your draft with a Bash heredoc only to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/_scene_plan_draft.json; never overwrite room/ files). Saved by the main session to /home/user/alaskaaicarousels/out/2026-12-28/briefs/results/reel_room1_scene_plan.json.
Then one line per file saying what changed. Never score your own plan.

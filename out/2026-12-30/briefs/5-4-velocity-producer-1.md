# Brief: deck Reel, SCRIPT stage (velocity-producer, lane deck), run 2026-12-30 (No.149)

Repo /home/user/alaskaaicarousels (branch tsturg/amazing-newton-p23q2t). A velocity runner works in parallel in
/home/user/velocity-worktree: touch nothing there and nothing under out/velocity/.

- Edition `2026-12-30`, lane `deck`. The room is already open: out/2026-12-30/room/state.json (do NOT run init
  again). `python3 scripts/director_room.py status 2026-12-30` prints the next step (brief round). Round cap 3.
- Stage: SCRIPT only (your agent file, steps 1 and 2, with `--lane deck` wherever it says velocity). Write
  out/2026-12-30/room/brief.json (proposition, viewer, payoff_frame, mandatories, target_runtime_s, claims with
  source_url and quote), beats (five to eight, BUT/THEREFORE), and out/2026-12-30/room/narration.json, lint it
  (`python3 scripts/reel_voice.py --lint out/2026-12-30/room/narration.json --film`), then STOP for the
  fact-checker: write out/2026-12-30/room/handoff.md and end with at most ten lines.
- Facts come ONLY from out/2026-12-30/claims.json, story S01 (S01-C01 to S01-C17). The deck's plan is
  out/2026-12-30/storyboard.md (deck header "Honesty" section binds the film word for word, read it first; the
  slide dossiers are the art source). The angle and its two limits: out/2026-12-30/selection.md (LIMIT 1, LIMIT 2).
- Put this line in brief.json's claims as a NEW claim for the fact-checker to sign, proposed id S01-C18: "The DNR
  decision's text never uses the words AI, artificial intelligence, machine learning or deep learning", source
  the signed decision PDF (the source_url of S01-C01). Use it in the script only if you want the line; the deck
  uses it on slide 04 and needs it signed either way.
- Never say or imply DNR judged, weighed, reviewed or rejected the beluga paper or "AI"; "will strengthen future
  decisions" and "retained and reviewed" cover all of ADF&G's material together. Never "the sales go ahead". Never
  "January 19th" or "2028" as stated facts (computed). The mooring is illustrative: never call it the study's.
- Read only what the stage needs: knowledge/VELOCITY_FILM_CRAFT.md "The script", knowledge/PRODUCER_KIT.md sections
  2 and 3 (`grep -n '^#' knowledge/PRODUCER_KIT.md`), prompts/run/daily_social_delivery_owner.md "THE VOICE"
  (`grep -n 'THE VOICE' ...`, about 30 lines). Number first, said as a person says it ("One comment."). Pronunciations
  for Castellote, Susitna, Paine as needed. No first person, no colons, dashes or semicolons, no banned words.
- Instincts (inject): regenerate generated blocks at the last render; machine QA is not taste.

# Automation retro, run 2026-12-23 (No.141)

Phase 12 step 1, written by the phase runner. The weekly machine pass is DUE today
(`machine_due.py --date 2026-12-23` exit 0: last pass 2026-12-15, 8 days, 133 items queued), so the
upgrade-engineer runs steps 2 and 3 for the week from `out/2026-12-23/week_digest.md` and this file.

## Standing repeat offender (trend_check --window 10)

Artwork craft and genuine detail: weakest on 3 of 10 scored runs, mean 7.37, last 7.5, last worked
2026-11-11 (STALE). This run proved it again: art 7.0 at first score, one CRAFT FLOOR cycle on 01, 03,
04 and 09 lifted it to 7.5, still under the 8.5 floor. The answer for today: it is handed to the
weekly pass as its first theme, with Legibility (2 of 10, never worked) second. Defect classes that
keep shipping: busy art under text (5 runs), top-loaded composition (4, latest today), tiny-text (3,
latest today), ink law and art touching glyphs (2 each, latest today).

## Deviations, phase by phase, with evidence

1. Nothing shipped December 18th to 22nd. Wake found no runs/ dirs, no checkpoint branches and only
   watch crons on main for five nights (HANDOFF line 6). Nothing in the machine noticed: no alert,
   no Phase 0 line that says how many nights have passed since the last shipped run. The owner's
   summary must name the five missed nights (main session).
2. Checkpoint prune failed: the proxy refuses a push that deletes old `claude/checkpoint-*` branches
   (403). Harmless, exits 0, but the branches pile up.
3. Phase 3.5: the ask payload was 1,460 bytes over its ceiling; lossless packing of empty fields
   bought 2,109 bytes, so headroom is 649 bytes. One more docket item or note turns the build red.
   24 docket items deferred past the budget carry to tomorrow.
4. Phase 4.6 velocity: v1's first story had no sourced AI tie (lane rule 1) and was replaced. Velocity-1
   publish was refused once because film_review.json was the round 1 AI tells look of an older cut;
   the r3 cut released at the cap then published with no judge pass. `velocity_publish.py` was fixed
   in-run (square cut pairs with the released tall cut, pin-01.jpg accepted; PR #714 f8c37c685).
5. Review spend hit the owner's 10 percent cap mid-run (cost.json: $20.65 of $169.21 transcripts,
   12 percent, OVER). By agent: video-judge $9.50 (velocity cut scores and the deck plan), pixel-critic
   $5.62 (two rounds of five), the deck Reel first-look panel about $3 (critic-craft $1.06,
   critic-swipe $0.92, naive-viewer, room fact-checker), scorer $1.96 (two scores). Effect: pixel review
   stopped at 2 rounds, the flow critic was skipped (run_state flow_review skipped), the craft cycle
   got no critics, the deck Reel room is at round cap 1 and velocity cuts were released at the cap
   without judge passes. The velocity judges spent the cap before the deck's own flow critic ran.
6. Gemini takes: 51 of the 60 run cap (deck 9; velocity 42, of which 11 booked "untagged" in
   /home/user/velocity-worktree/out/paid/voice_budget.json, velocity-3 16). Untagged and unused voicing
   is the open 2026-12-17 voice_takes item, again.
7. Deck Reel kit sheet errors (room/handoff.md): PRODUCER_KIT.md line 522 and START.md say the voice
   sits 15 to 24 dB over the music (deck_reel aims 18), while sound_check.py v3 VOICE_OVER_MUSIC is
   21 to 26 and deck_reel aims 23. The mixer needs each line's start + take + 0.3 s before the next and
   the last line to end 1.0 s before the video end (a 1.3 s tail), while scene_plan.py validate's L1
   passed a 0.48 s tail; `submit animatic` refuses a video more than 0.5 s off plan.length_s, and the
   room refuses a new plan in round animatic, so the producer was stuck until `revoice --lines 0`.
   Default sfx at -18 dB counted as music and failed the voice-over-music rule; -26 passed at 22.4 dB.
   No deck-reel-producer agent type exists; velocity-producer was briefed for it.
8. deck_reel.py credit_strip change (concurrent edit, not this run's): reviewed with a smoke test (70 px
   Archivo band, legible) and kept, merged in PR #715 c3e8fabeb.
9. Phase 9 to 11: carousel.pdf 40.84 MB, 39.16 MB shipped, over the 2 to 25 MB band. Slides 01, 02,
   04, 06 and 08 draw canvases with partial alpha, so Chromium embeds them as lossless Flate+SMask
   (7 to 8.6 MB each) and shrink_pdfs.py refuses them by design.
10. Phase 11: docket_alerts Telegram BLOCKED (alert date not ahead), report only. Ask corpus and pack
   conflicted on the merge from main and were rebuilt.
11. Deck Reel did not ship with the deck: it is still in its room (director replan out) at the time of
   this retro; it posts on its own after the merge.

## Queued for the weekly pass (knowledge/MACHINE_QUEUE.md)

New: missed-night detector, checkpoint prune 403, ask payload headroom, PDF partial alpha, review cap
ordering (deck flow critic starved by velocity judges), kit sheet voice range and mixer tail, sfx
default gain. Repeats raised: voice_takes untagged (1), velocity length tail (1), director_room route
back to an earlier round (2).

## Upgrades

Weekly pass due: the upgrade-engineer brief is
`out/2026-12-23/briefs/12-1-upgrade-engineer-1.md`. Its report and ledger entries follow in step 4.

### Weekly pass results (upgrade-engineer, step 4)

Four changes, all verified, none commits (the phase runner commits them as upgrade(2026-12-23)):

1. PDF size, fixed. Skia's print path JPEG-encodes only opaque bitmaps (SkPDFBitmap.cpp), so
   partial-alpha canvases printed as lossless Flate+SMask. `assemble.py jpeg_alpha_colour` re-encodes
   only the colour stream (q88 to q95, page error a*dC at least 40 dB) and leaves the SMask untouched.
   This run's slides reassembled to scratch: 6.81 MB vector PDF (shipped 41.06 MB), text identical on all
   nine pages. Verify: `python3 tests/assemble_alpha_jpeg_verify.py`.
2. Kit sheet voice band, fixed. PRODUCER_KIT, routine_instructions (START.md regenerated), rules/video.md
   and sound_check's docstring now say 21 to 26 dB (aim 23), and `sound_check.py --self-test` fails while
   any of them disagrees with VOICE_OVER_MUSIC.
3. Missed nights, fixed. `run_guard.py` prints the last shipped run and names every night since with no
   deck and no checkpoint (today: December 18th to 22nd). Verify: `python3 tests/run_guard_missed_nights_verify.py`.
4. Test isolation, fixed. test_owner_rules.py had three round-cap failures inside a run at the review cap
   (the room reads the live review share); it now tests against RUN_COST_REVIEW_SHARE=0.0 by default.

Not done, with why: review cap ordering (deck flow critic starved by velocity judges) needs a reserve that
director_room.py must pass a lane to, and that file is running in the deck Reel room right now: escalated
as a design item for next week. The sfx default gain (video_kit.py) and the mixer tail check
(scene_plan.py) are both in files the room is running: deferred to next pass. Checkpoint prune 403 and
ask payload headroom: not verifiable without deleting remote branches or a site rebuild design, deferred.
VIDEO_PLAYBOOK A3 (12 to 15 LU) is a judge rubric row the room reads mid-build: left open.

Standing offender, Artwork craft (3 of 10, STALE since 2026-11-11): deferred, in plain words. The week's
flow critic counts are zero because review hit the cap and the flow critic never ran on 12-23, so there
is no counted recurring cause to aim a helper at; the 12-23 critics named three different per-slide
texture repeats (a Voronoi tiling, a diamond lattice, rain streaks) that share no helper. The machine
cause this week is review starvation, which is the escalated reserve item above. Legibility (2 of 10,
never worked): the shipping warn is the 20 px page counter under the 24 px floor; turning that warn into
a fail is a gate policy call for the owner, not a pass change.

Frontier scan: (e) headless Chromium rendering, 4 searches and 4 fetches; applied the Skia finding in
change 1, parked tagged PDF output (FIELD_NOTES 2026-12-23).

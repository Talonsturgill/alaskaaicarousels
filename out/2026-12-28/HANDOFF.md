## Phase 0 (0.6 to 7), Phase 1, Phase 2 briefs (runner 1, 2026-12-28)
- P0 done: restore fresh run; prune failed (proxy 403, harmless); bootstrap ok (paid Gemini takes from 2026-12-12 restored to out/paid/carried/, reuse first). carousel_no 147. Weekly machine pass not due.
- Locked: out/2026-12-28/plan.md (instincts, variety constraints, dials 3/3/4, seasonal notes, trend block, standing weakness = LEGIBILITY AND PLATFORM FITNESS, never worked on), out/2026-12-28/run_state.json (wake, craft_refresh done).
- P1 done: 2 WebSearch calls, nothing new, FIELD_NOTES unchanged. Session searches used so far: 2.
- P2: run_cost phase 2 marked. Six scout briefs at out/2026-12-28/briefs/2-1-scout-{1..6}.md (1 maritime, 2 science, then 3 power, 4 policy, 5 field, 6 community); inputs _already_covered.txt, _recent_posts.txt, _feeds_<beat>.txt, _coverage_leads.txt beside them. agency_watch candidates: 0 tonight.
- Scouts cannot write files: each scout's JSON must be saved verbatim to out/2026-12-28/scouts/<beat key>.json (maritime, science, power, policy, field, community) before the next runner.
- Next runner starts at Phase 2 "Persist each scout's JSON ... then run freshness_gate.py scouts" (THIN re-brief once, else record in automation_retro.md).
- No tracked files changed (out/ is gitignored); nothing to commit yet.
## Phase 3.7 and 3.6 (runner 2, run while scouts were out; scouts/ untouched)
- 3.7 done: run_cost phase 3.7; view_tracker collect (80 live reads, 26 new posts) + score; block saved at out/2026-12-28/view_scorecard.txt. EXPLOIT day; follows lead: energy_data_centers 2.14x, film format, number hook. Ledger/views + docs/views.json committed (8eaae2f).
- OPEN for Phase 4: write runs/2026-12-28/view_choices.json (mode exploit) once the story/beat/hook is picked; carry the block into the Gmail draft (Phase 13) and Phase 14.
- 3.6 done: cron_health FAIL and gaswatch_health FAIL, both the upstream CINGSA "0]" Available Capacity cell (posting still 12/27 16:00, no Dec 28th reading yet). Incidents written: out/2026-12-28/cron_incidents.json, gaswatch_incident.json (blocker upstream). Re-run both audits and refresh audit_checked_utc in both incident files if they are re-run before ship (36 hour CI limit).
- Fixed: scripts/gaswatch_pagecheck.py used the UTC date, so it went red every Alaska evening; it now uses the Alaska date (7d9175698). Sign-off PASS 371 pages/18 checks; pagecheck PASS; screenshots at desktop and phone width in out/2026-12-28/site_look/ look clean.
- Lines for the draft: out/2026-12-28/site_signoff.txt.
- DEPENDS ON 3.5: 3.6 step 1/3 (site_build --date 2026-12-28 --out docs, then site_signoff and gaswatch_pagecheck, and browser_suites if the docket changed) must run again after the docket update.
## Phase 2 (persist + gate) and Phase 3 brief (runner 3)
- Scout gate: FAIL exit 1, no scout THIN (3 FULL, 3 EMPTY_DECLARED), so no re-brief; cause "no lead can pass" (0 lead-eligible, cutoff 2026-12-23). Scout JSON untouched.
- Fallback sweep done by runner (0 WebSearch, 10 WebFetch): out/2026-12-28/fallback_sweep.json. Maritime/science feeds had no AI item dated Dec 23+. Lead found in docket queue: DMV Knowledge Testing ITB 2027-0200-0183 Amendment One, Dec 23 (AI-assisted monitoring accepted, photo every 25 to 30 s), NOT COVERED, freshness judge ok age 5 (last eligible day). Verified against the PDF.
- Merged findings: out/2026-12-28/findings_merged.json, S1 (lead, DMV) + S2..S11 scouts' stories deduped (Petersburg x4 -> S8, Fairbanks x2 -> S7, Chena x2 -> S6). Petersburg KTOO Dec 28 only reports the Dec 14 vote.
- run_cost phase 3 marked; run_state research done. Fact-checker brief: out/2026-12-28/briefs/3-1-fact-checker-1.md, writes out/2026-12-28/claims.json.
- NEXT: Phase 3 "Then run claims_check.py --date 2026-12-28" (and save checkpoint); then Phase 3.5. automation_retro.md should note the scouts' zero-lead night and that the lead came from the docket queue.
## Phase 3 tail, Phase 4, Phase 4.6 start (runner 4)
- P3: claims_check PASS (85/85 usable, 67 primary); run_state claims done; checkpoint saved.
- P4: candidates.json (8 finalists), freshness.json, story_guard.json, selection.md written. S1 DMV is a REPEAT: velocity 2026-12-25-velocity-1 told Amendment One on all 10 platforms Dec 26 (guard only matched 3). Fallback ladder rerun (about 10 WebSearch, about 15 WebFetch) found nothing fresh. NO LEAD: out/2026-12-28/NO_DECK.md proposed (BLOCKER line), revocable if a 4th fresh story turns up.
- runs/2026-12-28/view_choices.json written (mode exploit, levers go to velocity). UNTRACKED/UNCOMMITTED, for the git-owning runner: runs/2026-12-28/view_choices.json. Copy candidates.json and freshness.json into runs/ at ship.
- P4.6: run_cost phase 4.6 marked; velocity.py owed 3. Worktree /home/user/velocity-worktree (detached origin/main 52d821652); Phase 0 done there (plan, connected.json, told.json, told_deck.txt, recent_posts.txt). No queue entry for 12-28.
- Velocity also needs primary events on/after 2026-12-23; none known untold. Two sweep scout briefs: out/2026-12-28/briefs/4_6-1-scout-{1,2}.md; save each JSON verbatim to /home/user/velocity-worktree/out/velocity/scouts/sweep-{1,2}.json.
- NEXT: velocity_routine.md Phase 1 from "Rank by" with the sweep results (candidates.json, beat_weight --velocity, checks, pick.md), deck lead reconsidered if 4+ fresh. coverage key for DMV: record:dmv-knowledge-test-ai-monitoring.
- automation_retro.md owes: scouts' zero-lead night; fallback runner missed the velocity ledger when calling S1 "NOT COVERED" (coverage.py does not read ledger/velocity.json); story_guard matched the Dec 26 DMV post on only 3 of 10 platforms.
## Phases 3.5, 3.55, 3.56 and the 3.6 rebuild (runner 4, parallel with the claims_check/Phase 4 runner)
- 3.5 done: watch.json bills match docket, 0 hearings, failed none, 29 candidates dropped (perennial BASIS bills; FR docs already tracked or not AI). Tonight's claims add no new item (DMV, FNSB 2026-42, Petersburg already tracked). Worklist budget raised to 20 so nothing deferred; all 20 re-verified. Real updates: rhtp-year-2-awards (state workbook, mod Dec 22: Year 2 Fall Cycle, 34 preliminary awards about $12.15M, notices Dec 15/22, two name AI, OrthoAlaska $1,606,300 AI driven EMR migration), beluga-healy-transmission-dpa (new AEA project page), aea-ciplink (RFI 27025 off the portal, RFP 27037 active). agency_watch 0 candidates, failed none. ask payload 15,332 bytes headroom. Commit 6e7e18de8.
- PHASE 4 LEAD NOTE: the RHTP Year 2 fall awards (state primary source, notified Dec 22, AI projects named) are a fresh state-AI-spending candidate if selection is still open.
- 3.55 done: no summary owed (all 15 versions current), moved empty, bill tracker last_success 2026-12-29T02:57Z, failed none. Nothing to commit.
- 3.56 done: newsroom newest Dec 24, nothing moved; checked logged, validate ok. Commit 4fe97a2e2.
- 3.6 rebuild done: site_build 368 pages; SITE SIGN-OFF: PASS, 371 pages, 18 checks; gas watch pagecheck PASS; browser_suites all PASS (8 devices). Commit 7f225f669. run_state docket done; checkpoint saved.
- Still owed before ship: re-run cron_health and gaswatch_health audits and refresh audit_checked_utc (36 h CI limit). runs/2026-12-28/ is untracked (the Phase 4 runner's), not committed by me.
## Phase 4 reopened for RHTP Year 2 fall awards (runner 5)
- Result: CAN'T LEAD. Workbook sheet "Year 2 - Fall Cycle" (34 awards, $12,151,966.91) dates notices Dec 15 (14) and Dec 22 (20); both AI rows (OrthoAlaska $1,606,300, AK Oncology $267,600) are Dec 22. No press release or later dated act (RHTP page last-mod Dec 15, DOH news newest RHTP item Nov 17). Age 6 days: freshness_gate REJECT (exit 1).
- Other gates: story_guard CLEAR; dedupe exit 1 (LIKELY DUP No.128, RHTP decks No.35/45/59/110; would be an UPDATE of No.110); beat_weight 7.5 can_lead true, --velocity can_lead false (source_date outside 5 days). Not told by velocity or agency lane.
- Velocity: NOT SUITABLE (same five day rule). Possible secondary/background within 14 days only. Year-end award dashboard (due Dec 31) would be a new dated act for a later run.
- Recorded in out/2026-12-28/selection.md (section "Reopened ..."); checked entry out/2026-12-28/rhtp_candidate_checked.json. candidates.json, freshness.json, NO_DECK.md unchanged.
- Committed runs/2026-12-28/view_choices.json as 4ec95729d on branch tsturg/amazing-newton-ybgeoi (not pushed). NO LEAD stands; deck decision rests on the two velocity sweep scouts.
## Phases 13.7 and 13.5, pulled forward (runner 6, run checkout left on tsturg/amazing-newton-ybgeoi)
- 13.7 done: run_cost phase 13.7; comment_replies candidates read 40 posts, 1 new comment (Facebook praise "UAF is a worthy institution."), 0 sideways, 0 errors. No reply_plan, nothing sent, ledger/comment_replies.json unchanged. File: out/2026-12-28/comments.json.
- 13.5 done: agency_story.py candidates (run in a temporary worktree at origin/main, so this checkout never switched branch): cap_spent false, shortlist 0, below_bar 1 (law-outside-counsel-torts-rfi, told by velocity). Saved out/agency/candidates.json. Logged `none`; PR #747 (claude/agency-story-log-2026-12-28-2201) checks green, squash-merged to main as eee96d2a3.
- Social preflight of the lane skipped: no social write was owed. Phase 14 line: "Agency lane: none, 1 below the bar (already told). Comment playbook: 0 sideways, nothing sent."
- Run branch must rebase or merge origin/main (now eee96d2a3) before its own PR.
## Phase 4.6, velocity Phase 1 "Rank by" (runner 7)
- Sweeps 1 and 2 read: 0 stories + 1 low-confidence op-ed. Op-ed (Alaska Watchman, Dec 28, myAlaska agentic AI, 5 safeguards) verified at source, then DROPPED: velocity.py check likely_repeat vs 2026-12-05-velocity-1; an op-ed is no major development (rule 8). DMV repeat; RHTP and deck finalists stale.
- Files: VW out/velocity/candidates.json, beat_rank.json; ladder.json in each of out/velocity/2026-12-28-velocity-{1,2,3}/ (story_failed -> replace_story, "widen the pool if none is left").
- OPN walked to 226375: nothing newer than 226347 (Dec 28, no AI). Two WebSearch, nothing dated Dec 23+.
- Deck: NO LEAD final, written in selection.md (section "Settled after the velocity sweeps"). NO_DECK.md unchanged.
- Widening scout brief: out/2026-12-28/briefs/4_6-2-scout-1.md -> save JSON verbatim to /home/user/velocity-worktree/out/velocity/scouts/sweep-3.json.
- NEXT: velocity Phase 1 "Rank by" again with sweep-3.json (candidates.json, beat_weight --velocity, the three checks, pick.md, per-edition freshness_gate), then Phase 2 fact-checker briefs. Window is source_date 2026-12-23 to 2026-12-29.
- OPEN: if sweep 3 is empty too, no rung allows fewer than three and no CAUSES entry covers "no fresh story"; the main session must decide (owner-facing conflict between rule 7 "three every night" and "Never pad with an unverified or stale story").
## Main session decision after sweep 3 (2026-12-29 about 07:45Z)
- LEAD FOUND: DOE proposed rule "Securing the United States Bulk-Power System" (FR Doc 2026-26453, filed December 28th, published December 29th), sweep-3.json. It names Alaska (69 kV and up) and covers "SI applications" built into control systems. UPDATE of No.54.
- It goes to the DECK, not a velocity slot: the deck is the run's deliverable (NON-NEGOTIABLE 8). The "fourth story" condition in NO_DECK.md was a runner's proposal, not a runbook rule, and does not bind.
- Velocity still owes 3. No story yet. One more sweep runs late in this run, after the December 29th Federal Register posts (13:45Z). Never padded.
## Phase 4 reopened for the DOE bulk-power rule, Phase 3 brief (runner 8)
- S12 added to findings_merged.json (tier 1, lead_eligible, update_of No.54) and candidates.json as doe-bulk-power-rule-alaska, role lead (DMV role removed). Backups of the old files in the session scratchpad only.
- Gates: freshness pool LEAD-OK, freshness (lead) PASS, freshness.json rewritten; story_guard CLEAR all platforms, story_guard.json rewritten; seven day rule by meaning CLEAR (no DOE grid/EO 14421/Intertie story in 7 days); dedupe exit 0, No.54 read in full (111 days), UPDATE framing; beat_weight top 10.342 (energy_data_centers, stakes power+money, can_lead). major_development field set in the candidate.
- Recorded in selection.md (section "Reopened for the DOE bulk-power system rule"). view_choices.json rewritten (levers to the deck), committed on tsturg/amazing-newton-ybgeoi.
- Fact-checker brief: out/2026-12-28/briefs/3-2-fact-checker-1.md -> writes out/2026-12-28/claims_s12.json (C86 up). Snapshot of the 85 existing claims: out/2026-12-28/briefs/_claims_before_s12.json.
- NEXT: append claims_s12.json claims to claims.json (existing 85 byte-identical in content), add S12 to stories_surviving, set candidate "claims" ids, claims_check.py --date 2026-12-28; if S12 survives delete NO_DECK.md (script), record story_guard override (edition 2026-12-28, url from major_development), run_state selection done, checkpoint; then Phase 5. If S12 dies, NO LEAD stands.
- Velocity still owes 3; sweep-3's only story went to the deck.
## Selection locked, Phase 5 start (runner 9)
- S12 merged: claims.json now 110 (C86 to C110 appended, 85 old ones verified unchanged vs briefs/_claims_before_s12.json), stories_surviving 12, killed +6; candidate claims ids set. claims_check PASS 110/110, 92 primary.
- NO_DECK.md deleted (copy in session scratchpad). story_guard override recorded (edition 2026-12-28), ledger committed 8ca111814. run_state selection done; checkpoint saved.
- P5: run_cost phase 5 marked. Weekly feedback: repo attached, read_social_feedback.py returned [] -> runs/2026-12-28/social_feedback.json must be [] at archive.
- Deck Reel room OPEN: director_room.py init 2026-12-28 --lane deck -> out/2026-12-28/room, round brief, cap 3. Producer (velocity-producer, SCRIPT stage) briefs after Phase 6 copy.json, as on 12-25 (6-6 brief).
- Treatment briefs: briefs/5-1-treatment-director-{1,2,3}.md (data-journalist, systems-illustrator, field-documentarian) + briefs/ctx/treatment_common.md (wording locks). Treatment-director is Read-only: main session saves each reply verbatim to out/2026-12-28/treatments/treatment-N-<lens>.md (folder exists).
- LOCKS: SI/LLM sentences preamble only ("DOE says in the proposal"); SI = "Super Intelligence", never glossed as the rule's AI; comments "60 days after publication", no date, no FR page, no docket no.; Intertie operates at 138 kV (never "built for 345"); EO 14421 "does not name" Alaska; webinar January 27th, 2027.
- NEXT: Phase 5 step 2 (judge treatments, synthesize, reasoning into selection.md), step 3 storyboard.md, step 4 dossier_check.
## Phase 5 steps 2 to 4, Phase 6 step 1 (runner 10)
- P5 done: winner treatment 3 rebuilt on 4 rendering systems (akthree DEM terrain 01/03/06, akengrave 02/05/07 + accents 04/08, vector chart 04/08, star field 09); NO hardware drawn (line is a drafting rule, ends only, no route). Organs from 1 (02 quote, 04 date axis, 05 fork, 08 calendar + BP-1) and 2 (software has no shape, C98/C99 row). Reasoning: selection.md "Phase 5 synthesis".
- LOCKED: out/2026-12-28/storyboard.md (header, claims index, CRAFT PLAN, 9 dossiers). dossier_check PASS 9/9. Masterful depth 03 (built first); tonal peak 03, darkest 09; 06 is the declared BREATHER (slide body needs data-breather). New deck module to build: assets/js/akrailbelt.js (RB, world only). Cover: `69 kV` / `DOE's draft rule` / `now names Alaska.`; close ask `Should DOE define SI before the rule is final?`.
- Not printed on slides: C87, C88, C89, C106 (caption/first comment may use C87 to C89; C106 stays out). No deadline date anywhere.
- run_state directors_room done; checkpoint saved; run_cost phase 6 marked.
- P6 step 1: voice_mode voice false (house voice). Burns at out/2026-12-28/caption_burns.txt. Assignments: director 1 DEFINITION SUBVERSION / INVERTED PYRAMID / FORK; director 2 MAP MOVE / COUNTDOWN / STAKE. Briefs out/2026-12-28/briefs/6-2-caption-director-{1,2}.md + ctx/caption_room_common.md.
- Directors are Read-only: main session saves each reply verbatim to out/2026-12-28/caption_room/director-{1,2}.md (folder exists).
- NEXT: Phase 6 step 3 prep (caption_check each candidate into caption_room/machine_checks.md, then the caption-critic brief). Deck Reel producer (SCRIPT stage) brief after copy.json, as on 12-25.
## Phase 6 step 3 prep (runner 11)
- Candidates extracted: out/2026-12-28/caption_room/candidate-{A,B}.txt, .summary, instagram-{A,B}.txt (A = director-1 DEFINITION SUBVERSION/INVERTED PYRAMID/FORK, B = director-2 MAP MOVE/COUNTDOWN/STAKE).
- caption_check --ledger --deck-summary: A PASS 879 chars hook 83, B PASS 876 chars hook 107, 0 fails 0 warns (caption_report-{A,B}.json). caption_gate rewrite=False 0 blocks on li/fb/threads/tiktok/ig both. IG words A 42, B 51. No burn clash.
- Judgement points for the critic recorded in caption_room/machine_checks.md (C109 "about twice", B's unattributed C94, B "published December 29th", A's close near slide 09's ask). Hashtags: No.54 set in both (brand.yaml lists none).
- Brief: out/2026-12-28/briefs/6-3-caption-critic-1.md. Critic is read-only: main session saves its JSON verbatim to out/2026-12-28/caption_room/critic.json.
- NEXT: Phase 6 step 3 apply the verdict (or step 3 rerun on "neither"), then step 4 copywriter brief. Deck Reel producer SCRIPT brief after copy.json.
## Phase 6 step 3, critic said "neither" (runner 12)
- critic.json: both A and B fail anti-template (A echoes Dec 16th DEFINITION SUBVERSION + FORK and stacked lines; B's hook swaps nouns in Dec 17th MAP MOVE, summary in Dec 27th).
- review-room: open, review 1.2 percent of run (round stops at 7). The one allowed rerun is briefed.
- Rerun brief: out/2026-12-28/briefs/6-3-caption-director-1.md. Reassigned THE ABSURD DETAIL / ZOOM / NEW: THE TEST CASE (none in ledger windows; "test case" never shipped). Claims C88 (94 pages), C96 (SI undefined), C108/C109 verified.
- Director is Read-only: main session saves its reply verbatim to out/2026-12-28/caption_room/director-3.md.
- NEXT: Phase 6 step 3 finish: extract candidate-C, caption_check --ledger --deck-summary, caption_gate, then apply as winner if PASS (no second critic round; on fail the showrunner fixes under the same laws), then step 4 copywriter brief.
## Phase 6 step 3 finish, step 4 brief (runner 13)
- Candidate C (director-3.md, ABSURD DETAIL / ZOOM / NEW: THE TEST CASE) is the WINNER, no second critic round. Two showrunner truth fixes noted in caption_room/machine_checks.md ("the draft's bulk-power definition"; dropped "from Willow to Healy").
- LOCKED: out/2026-12-28/caption.txt (857 chars, hook 89, caption_check PASS, report caption_report.json and caption_room/caption_report-C.json), caption_room/candidate-C.summary (deck summary), caption_room/instagram-C.txt (44 words). caption_gate 0 blocks on li/fb/threads/tiktok/ig.
- Copywriter brief: out/2026-12-28/briefs/6-4-copywriter-1.md. Copywriter is Read-only: main session saves its JSON verbatim to out/2026-12-28/copywriter.json.
- NEXT: Phase 6 step 5/6: build copy.json from copywriter.json (post_copy == caption.txt byte for byte, caption_meta, search_title, instagram_caption, voice false), style_lint first_comment, caption_check --copy LAST; then run_state copy done + checkpoint; then deck Reel producer SCRIPT brief.
## Phase 6 steps 5 and 6, deck Reel SCRIPT brief (runner 14)
- Copywriter's four slide_copy_corrections ACCEPTED (02 body, 04 body, 07 headline line 2, 07 OUT row 3), each checked against C91 to C98. Listed WAS/NOW for the art step in out/2026-12-28/copy_changes_for_art.md (slides not touched).
- LOCKED: out/2026-12-28/copy.json (post_copy == caption.txt, caption_meta, search_title, search_description, instagram_caption, voice false, aftercare list, slides[] from storyboard + corrections, 82 fields). No editor_notes_for_email yet (Phase 9/13 owes it).
- style_lint clean on every copy field; caption_check --ledger --deck-summary --copy PASS (857 chars, hook 89, 0 fails 0 warns), report out/2026-12-28/caption_report.json (run LAST).
- run_state copy done; checkpoint saved (claude/checkpoint-2026-12-28).
- Deck Reel producer SCRIPT brief: out/2026-12-28/briefs/6-6-velocity-producer-1.md (writes room brief/beats, narration.json, room/handoff.md). Then the fact-checker signs narration.json, then a NEW build producer.
- OPEN: copy_sync_check fails until the art step applies copy_changes_for_art.md. Hashtags reuse No.54's set (brand.yaml lists none).
## Lead's check of C96 (hook claim "don't define it")
- Both halves of the rule text re-read (WebFetch, offsets 0 and 100000): proposed 964.2 defines about 30 terms, none is SI or Super Intelligence; the two SI sentences sit in preamble II.A only. Hook stands. The regulatory text ends complete at 964.44.
## Phase 6 deck Reel, SCRIPT sign-off brief (runner 15)
- Producer SCRIPT stage done: room/brief.json + beats.json submitted (round voice), narration.json lint --film clean 86 words, unsigned. lines_sha256 as written a93dd64b...e8fe87.
- room/brief.json's fact_check credits the Phase 3 checker, who never saw it: the new checker must state yes/no on brief.json (C95 text vs quote "associated article", C108 quote's 345 kV) and on the five lines, ruling on line 1 "puts ... inside" (rule only proposed) and line 3 "may be covered".
- Brief: out/2026-12-28/briefs/6-7-fact-checker-1.md. Result: out/2026-12-28/briefs/results/deck_reel_script_sign_1.json (by fact-checker-2, per-line verdicts, `now` replacements).
- NEXT runner: apply the result (replace lines with `now` text, fix brief.json per `fixes` and set its fact_check.by to the new checker if it signs), lint --film, set narration.json fact_check {by, lines_sha256 = scene_plan.sha_of(lines), open_flags []}, checkpoint, then the BUILD producer brief (voice once, submit voice). If brief.json signs no, resolve the fixes before voicing.
- Untracked assets/js/akrailbelt.js left untouched (art step).
## Phase 6 deck Reel, SCRIPT signed, BUILD brief (runner 16)
- fact-checker-2 signed brief.json (3 fixes) and lines (1 to 3 replaced, 4 and 5 pass). narration.json now carries fact_check {by fact-checker-2, lines_sha256 56d446e4775503902f593195fad8326554b11a6aaf8c27555894b2f3581c1dc0 = sha_of(checker's lines), open_flags []}; lint --film clean 87 words.
- hook_stake changed to "Alaska transmission" (line 1's "lines" falls at token 10, H3); hook_options[0] = new line 1, option 2 hedged.
- room/brief.json corrected in place (C95 text, proposition, payoff_frame, fact_check.by fact-checker-2); beats.json summaries 1 to 3 and payoff_frame aligned. Room is in round voice so submit brief can't rerun; no room state touched.
- OPEN: claims.json C95 `claim` still says "The rule says ... covered associated article" (checker: preamble, no "covered"). Not edited here; copy/caption already say "may qualify". Phase 7/9 or the main session decides whether to correct the claim text.
- BUILD producer brief: out/2026-12-28/briefs/6-8-velocity-producer-1.md (voice once, submit voice, plan, music --lane deck, preflight, animatic, STOP at round room for the full panel).
- Lead corrected C95's claim text in claims.json to match its quote (associated article, preamble, conditional); claims_check rerun.
- Deck Reel: narration rewritten shorter by the lead, signed by fact-checker-3 (sign_2.json), applied verbatim; new BUILD brief briefs/6-10-velocity-producer-1.md.

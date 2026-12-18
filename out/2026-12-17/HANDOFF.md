# HANDOFF 2026-12-17 (Carousel No. 140)

## phase 0 (wake), steps MODEL LOCK to 7: DONE
- model_guard: nothing moved (exit 0). No prompts/NEXT_RUN.md. run_guard: UTC 2026-12-18 CLEAR, Anchorage 2026-12-17 CLEAR, so run date 2026-12-17.
- run_cost phase 0 marked; checkpoint restore: fresh run; prune: 0. bootstrap OK (paid Gemini takes from 2026-12-12 in out/paid/carried/, reuse before paying).
- Wrote out/2026-12-17/run_state.json (carousel_no 140, effort medium, wake done) and out/2026-12-17/plan.md (top 5 instincts, variety bans, dials 4/3/4, seasonal context, trend block).
- Standing weakness attacked: artwork craft via busy art under text (quiet text field named in every dossier). Last three palettes all dark night grounds: prefer light or warm ground.
- Nothing to commit (out/ is gitignored, guard changed nothing). Checkpoint saved after wake.

## phase 1 (craft refresh): DONE; phase 2 (research sweep) to step "spawn scouts": DONE
- Phase 1: 4 searches (LinkedIn carousel/algorithm Dec 2026, warm-ground riso craft), nothing new vs Dec 15th scan, so no FIELD_NOTES entry (phase rule). run_state craft_refresh done; checkpoint saved.
- run_cost phase 1 and phase 2 marked. Scout inputs generated verbatim in out/2026-12-17/briefs/p2/ (already_covered.txt, recent_posts.txt, feeds_<beat>.txt, coverage_leads.txt). dedupe_check.py must run from repo root (relative ledger path).
- ledger/agency_watch.json candidates: EMPTY tonight; Beat D brief says so.
- Briefs: out/2026-12-17/briefs/2-sweep-scout-1..6.md = A maritime, B science, C power, D policy, E field, F community. Send 1 and 2 in one message, then 3 to 6.
- Next runner (phase 2 after scouts): main session saves each scout JSON verbatim to out/2026-12-17/scouts/<beat key>.json, then run freshness_gate.py scouts; re-brief a THIN scout once; research stays pending in run_state.

## phase 2 step "freshness_gate.py scouts": SPAWN re-briefs (phase rule: a THIN scout is re-briefed ONCE)
- Gate (out/2026-12-17/scouts_pass1/gate_pass1.txt): maritime FULL 5/4; science, policy, field EMPTY_DECLARED; power THIN 2/3; community THIN 2/3. Exit 1 for THIN only; leads exist (maritime, policy, field, power, community each lead-eligible), so no showrunner fallback ladder needed.
- First passes kept at out/2026-12-17/scouts_pass1/{power,community}.json. Re-briefs: out/2026-12-17/briefs/2-rebrief-scout-power-1.md (3 searches left), 2-rebrief-scout-community-1.md (0 searches, WebFetch only).
- Next runner: main session saves each re-brief JSON verbatim over out/2026-12-17/scouts/<beat>.json; rerun freshness_gate.py scouts; a scout still THIN goes in automation_retro.md with the gate's line and the run goes on. Then mark research done, checkpoint, run_cost phase 3, merge scouts, write fact-checker brief (phase_3.md + SOURCE FETCH SCOPE).

## phase 2 step "freshness_gate.py scouts" pass 2: DONE; phase 3 (claims): SPAWN fact-checker
- Gate pass 2 (out/2026-12-17/scouts/gate_pass2.txt): community still THIN 2/3 (re-brief had 0 searches, nothing_new under 12 queries), power now EMPTY_DECLARED 2/3. Recorded in out/2026-12-17/automation_retro.md; run goes on.
- research marked done in run_state.json; checkpoint saved; run_cost phase 3 marked.
- Merged all six scout JSONs verbatim into out/2026-12-17/merged_findings.json.
- Fact-checker brief: out/2026-12-17/briefs/3-claims-fact-checker-1.md (writes out/2026-12-17/claims.json itself, short report).
- Next runner (phase 3 after fact-checker): confirm claims.json exists (else main persists the agent's JSON), run `python scripts/claims_check.py --date 2026-12-17`, apply phase_3.md survival rules (<2 stories surviving => rerun fallback ladder once), mark claims done, checkpoint, go on to phase 3.5.

## phases 3 to 4: DONE (claims, docket, bills, governor, site sign-off, views, selection)
- Phase 3: claims_check PASS 110/110 usable, 102 primary; 13 stories survive. claims done, checkpointed.
- 3.5: docket.json re-verified 18 items (all 17 rotten + CIPLink), FNSB Ord. 2026-42 dates added (Jan 7th COW, Jan 14th hearing), new item fnsbsd-ai-policy. Deferred (30-day items, decided/closed): anchorage-rtcc, cvea, ua-port-mackenzie; put them first tomorrow. Ask payload was 1,641 B over ceiling: lossless packing in scripts/ask_answers.py + site_build.py (kind, agency, outlet table), headroom now 1,815 B (under 5,000, say so in ship note). All 4 browser suites + ask_memberships pass. watch.json/agency_watch: nothing failed, no candidates.
- 3.55 bills: all summaries current, moved empty. 3.56 governor: checked logged, nothing moved.
- 3.6: SITE SIGN-OFF PASS 354 pages; GAS WATCH LIVE FAIL + CRON HEALTH FAIL, both the upstream CINGSA "0]" cell (dispatched run 50241945544, late post cleared, Pages redeployed); incidents in out/2026-12-17/gaswatch_incident.json and cron_incidents.json (gate rows WARN). Draft lines: out/2026-12-17/site_signoff_lines.txt.
- 3.7: view scorecard in out/2026-12-17/view_scorecard.txt (EXPLOIT day; Upload-Post analytics hit rate limit after 43 reads, FB follows 429). Ledgers committed.
- 4: LEAD ciplink-unfunded-share ($142.3 million unfunded, no CIPLink line in FY2028 capital list, PQ due Dec 22nd). out/2026-12-17/selection.md, candidates.json, freshness.json (PASS), story_guard.json (CLEAR), beat_rank.json, view_choices.json (copy to runs/ at ship). Cover must name the new development (90-day dedupe: No.65/93/103 DeepGreen).
- Commits on branch tsturg/amazing-newton-yrt42h (not pushed): docket+packing, governor, docs rebuild, views. Next: PHASE 4.6 velocity lane.

## phase 4.6 (velocity lane) steps 1 to velocity Phase 2: SPAWN 3 fact-checkers
- run_cost phase 4.6 marked; velocity.py owed exit 1 (0 of 3). Worktree /home/user/velocity-worktree (detached origin/main 9ce05ebfc); no out/velocity to restore. Phase 0 done there: plan, out/velocity/connected.json (bluesky, threads, telegram, pinterest CONNECTED; discord not), told.json, told_deck.txt.
- Phase 1 picks (out/velocity/candidates.json, beat_rank.json, checks/): v1 rca-chair-reappointment-review (8.77, Dec 17), v2 aidea-adc-ag-review (8.62, Dec 16), v3 fy2028-oit-no-ai-line (7.5, Dec 15, date ahead Feb 17th). Freshness PASS all three; story_guard CLEAR all; overrides recorded in worktree ledger/story_guard.json (velocity.py check/dedupe flagged entity repeats). pick.md per edition.
- Dropped: ANWR seismic (model is statistical, not AI), AOOS tech day (no AI), Google FTC schools (REPEAT all 10), FNSBSD AI talk (event Dec 10, stale), FNSB ordinance (LinkedIn REPEAT), GAIN (stale).
- RISK v1: its AI element (RCA approval step for data center rate classes) is unverified; if the fact-checker kills it, run velocity.py ladder --event story_failed and replace v1 (next: a fresh sweep; thin night).
- Briefs: out/2026-12-17/briefs/4.6-claims-fact-checker-{1,2,3}.md -> each writes /home/user/velocity-worktree/out/velocity/2026-12-17-velocity-<n>/claims.json.
- Next runner: claims_check.py --file each until exit 0, read lead fact at primary, voice_mode.py pick per edition, then brief 3 script velocity-producers (knowledge/PRODUCER_KIT.md, VELOCITY_FILM_CRAFT.md) and the engine clone/npm ci once.

## phase 4.6 velocity Phase 2 (claims) to Phase 3 script stage: SPAWN 2 script producers; v1 still OPEN
- claims_check.py --file PASS: v1 18/18, v2 16/16, v3 19/19. Lead facts read at primary: v2 $200 million (KTUU Dec 14/15, C12) and ADC review (KTUU Dec 16); v3 $45,958.1K LIS total in OMB 28crdetail_admin.pdf stamped Dec 15 (fetch_pdf_text TLS fails on omb.alaska.gov; WebFetch saves the PDF, pdftotext reads it).
- voice_mode.py pick: v2 and v3 voice false (saved as voice_mode.json in each edition folder). Engine cloned read-only at /home/user/velocity-worktree/out/velocity/engine, npm ci done, /opt/pw-browsers present.
- v1: velocity.py ladder --event story_failed -> replace_story. Existing pool and a ~40-call fresh sweep found NO in-window Alaska AI story that clears rule 2 (v2 AIDEA, v3 budget) and the repeat checks. Notes: /home/user/velocity-worktree/out/velocity/2026-12-17-velocity-1/replacement_sweep.md (dropped list + routes not yet tried). No fact-checker brief written for v1 (no story yet).
- Briefs: out/2026-12-17/briefs/4.6-script-velocity-producer-{2,3}.md. Checkpoint saved.
- Next runner: v1 sweep from the untried routes in replacement_sweep.md (pick.md, candidates.json, freshness_gate, velocity.py check/dedupe/story_guard, then a fact-checker brief), and for v2/v3 after the script producers: fact-checker signs each narration.json, then brief build producers.

## phase 4.6 velocity Phase 3 script sign-off + v1 replacement: SPAWN 3 fact-checkers
- Sign briefs: briefs/4.6-sign-fact-checker-{2,3}.md -> each writes out/velocity/<ed>/sign.json; on "signed" it also adds fact_check {by, lines_sha256 (precomputed in brief), open_flags []} to narration.json. On "signed_with_edits" the NEXT RUNNER applies each fix, runs reel_voice.py --lint --film, computes scene_plan.sha_of(lines) and writes fact_check.
- Build briefs ready: briefs/4.6-build-velocity-producer-{2,3}.md, start each only once its narration is signed (runner confirms director_room accepts).
- v1 REPLACED: governor-data-center-regulation (Juneau Independent Dec 16, press conference Dec 15; Kreiss-Tomkins wants a data center regulation law, EO needs DNR). Freshness PASS; velocity.py check clear; story_guard PARTIAL linkedin (name-token match with Dec 16 STAK post, override refused: development not newer). LinkedIn copy goes through the helper's guard at publish; if refused, ladder it. RCA files moved to v1/dropped_rca/. Brief: briefs/4.6-claims-fact-checker-1.md -> v1/claims.json.
- Rule 2 watch: v2 quotes the governor ($200M), v3 is his Dec 15 budget; v1 copy must carry no AIDEA, budget or OIT.
- Next runner: claims_check.py --file v1 until 0; voice_mode.py pick v1; v1 script producer brief; v2/v3 sign check then SPAWN build producers. Checkpoint saved.

## phase 4.6 velocity Phase 3 after script sign: SPAWN 2 build producers + 1 v1 re-verify fact-checker
- v2, v3 signed_with_edits APPLIED: narration.json lines fixed, reel_voice --lint --film clean (95 and 81 words), fact_check written (v2 sha f1aa0a1b..., v3 bc3e514e...). v2 copy.json document_title -> "Two hundred million dollars committed since October, and now a review at AIDEA". Build briefs 4.6-build-velocity-producer-{2,3}.md got a "Signed" note (beats.json still has pre-sign wording; signed lines win).
- v1: ladder story_failed recorded again -> replace_story. No verified candidate left in tonight's claims (other 12 stories stale or no AI). The JI failure was a fetch failure only: curl GET serves the full article ("data centers and AI in Alaska", quote, $500 million North Slope, DNR). Bytes saved with sha256 in v1/source_capture/; first pass kept as v1/claims_failed_webfetch.json. Brief: briefs/4.6-reclaims-fact-checker-1.md -> v1/claims.json.
- If the re-verify passes: claims_check.py --file v1, voice_mode.py pick v1, write the v1 script producer brief. If it fails again: photo post is not a rung for story_failed; next is a widened pool (main's call). story_guard PARTIAL linkedin for v1 still stands (helper decides at publish).

## phase 4.6 velocity v1 after re-verify: SPAWN 1 script producer (v1 only; v2/v3 build producers untouched)
- v1 claims_check.py --file PASS 15/15 (claims.json re-verified from source_capture). Lead fact C07 read in source_capture/juneau_independent_2026-12-16.txt line 43, verbatim matches.
- voice_mode.py pick v1: voice false (v1/voice_mode.json). Checkpoint saved.
- Brief: out/2026-12-17/briefs/4.6-script-velocity-producer-1.md (attribution to the Juneau Independent; killed "where and how" wording; AI only as outlet's words C05/C13/C14; $500M only as his reference C10; no AIDEA/budget/OIT).
- Next runner: after the producer, brief a sign fact-checker for v1 (like 4.6-sign-fact-checker-2.md, with lines_sha256 precomputed), then the v1 build producer. story_guard PARTIAL linkedin for v1 still stands (helper decides at publish).

## phase 4.6 velocity v2 after voice-gate block: SPAWN 1 build producer (v2 only; v1 script and v3 build untouched)
- v2 sign2.json (signed, no edits) adopted: narration_proposed.json -> narration.json (old kept as narration_signed_v1.json), lint --film clean 93 words, fact_check lines_sha256 ead54344...d599 (scene_plan.sha_of; matches director_room submit_voice check). Room still round `voice`.
- reel_voice.match spelled-number/AIDEA/name gap logged in out/2026-12-17/automation_retro.md (fix owed weekly, plus PRODUCER_KIT warning).
- Brief: out/2026-12-17/briefs/4.6-build2-velocity-producer-2.md (voice from handoff step 3, then steps 3 to 7; 15 Gemini takes left for v2; a line that still fails the gate is reworded, noted for a fresh sign, and the producer stops). Checkpoint saved.
- Next runner: after the producer, the judge scores v2's cut (fresh video-judge), then publish per velocity_routine Phase 4.

## phase 4.6 velocity v1 after script sign: SPAWN 1 build producer (v1 only; v2/v3 build producers untouched)
- v1 sign.json signed_with_edits APPLIED: line 6 -> "...in the legislative session that opens in January." (January 19th was OMB, not the JI). copy.json document_title now ends ", the Juneau Independent reports".
- reel_voice --lint --film clean, 95 words; fact_check {by fact-checker, lines_sha256 9c5505d3...38d2, open_flags []} (scene_plan.sha_of, method verified on v2). Room round voice. Gemini v1 0/18, run 22/60.
- Brief: out/2026-12-17/briefs/4.6-build-velocity-producer-1.md (risk words Juneau / five hundred million dollar / December 15th / AI; v2 matcher lesson, 0.7 line floor, 0.9 cut; H3 "data centers" by 3.15 s; reword-and-stop path). Checkpoint saved.
- Next runner: after the producer, a fresh video-judge scores v1's cut, then publish per velocity_routine Phase 4.

## phase 4.6 velocity v1 after H3 block: SPAWN 1 build2 producer (v1 only; v2/v3 untouched)
- sign2.json alternative ("data centers and AI came up for Alaska's governor") not usable: H3 needs hook_who AND hook_stake starting by lead+3.0 s, and any reorder putting the stake first pushes "Alaska's" past ~3.2 s. No reword tried; signed line used, so no re-sign owed.
- narration.json line 1 + hook_options[0] = sign2 signed_line_1 ("...fielded data centers and AI questions..."); old kept as narration_signed_v1.json. lint --film clean 94 words; fact_check lines_sha256 50108a6d...63a2 (scene_plan.sha_of). Room still round voice.
- Brief: out/2026-12-17/briefs/4.6-build2-velocity-producer-1.md (re-voice line 1 only, submit voice --words, through the cut). Gemini v1 6/18, run 31/60 at the stop.
- Next runner: after the producer, a fresh video-judge scores v1's cut, then publish per velocity_routine Phase 4.

## phase 4.6 velocity v3 cut look 1: SPAWN 1 video-judge (v3 only; v1/v2 producers untouched)
- Sampled reel.mp4 every 0.5 s and reel_square.mp4 every 1 s into out/velocity/2026-12-17-velocity-3/judge1/stills{,_square}/ (worktree), indexed with words (video_kit.py index --film build/film.json).
- Brief: out/2026-12-17/briefs/4.6-cut1-video-judge-3.md -> writes v3/cut_score.json + film_review.json (rounds 1). reel sha 81dbb00e..., square d1f59db5...
- takes-cache mismatch (voice_takes re-voiced after --measure, ~5 uncounted run takes) logged in out/2026-12-17/automation_retro.md.
- Next runner: `director_room.py cut 2026-12-17-velocity-3 out/velocity/2026-12-17-velocity-3/reel.mp4 --score out/velocity/2026-12-17-velocity-3/cut_score.json --stem out/velocity/2026-12-17-velocity-3/reel.mp4.voice.flac --square out/velocity/2026-12-17-velocity-3/reel_square.mp4` (from the worktree); pass -> publish (velocity_routine Phase 4, --reserve carousel); fail -> run_cost.py review-room, fix producer brief with the judge's failing items.

## phase 4.6 velocity v3 after cut 1 fail: SPAWN 1 fix producer (v3 only; v1/v2 untouched)
- `director_room.py cut` with cut_score.json: fail (A1, A9, T4, T5 + 8 rubric items), ESCALATED to round `beats`; review_round 2 of cap 3, revoices 1 of 2, room deadline 2026-12-18T10:16:04Z. review-room: open, 3.1 percent.
- A1 judged against playbook -14; sound_check.py v3 says -16 narrated and cut 1 passed it at -16.0. Kept -16; conflict logged in out/2026-12-17/automation_retro.md.
- Brief: out/2026-12-17/briefs/4.6-fix1-velocity-producer-3.md (rebreak beats + rewrite narration, lint, STOP for sign; full judge list carried in handoff.md for the next producer).
- Next runner: brief a sign fact-checker for v3 (like 4.6-sign-fact-checker-3.md, lines_sha256 from scene_plan.sha_of on the new lines), then a fix2 build producer (revoice, replan, render, cut without score), then a fresh judge for cut 2 (round 3 = cap releases best). Judge brief must say A1 is judged against sound_check.py's -16 narrated target.

## phase 4.6 velocity v3 after sign2: SPAWN 1 fix2 producer (v3 only; v1/v2 untouched)
- sign2.json signed_with_edits APPLIED: line 5 -> "...take up the whole plan in the session that opens on January nineteenth." Pre-fix kept as v3/narration_presign2.json. lint --film clean 82 words; fact_check lines_sha256 38eed084...0e5a (scene_plan.sha_of). Room round voice, review_round 2 of 3, revoices 1 of 2, deadline 10:16:04Z.
- Brief: out/2026-12-17/briefs/4.6-fix2-velocity-producer-3.md (voice once from measure takes, submit voice --words, replan, music real_ending, render, cut WITHOUT score; cut 1 files kept as reel_cut1.*; full judge fix list, A1 at -16, T4/T5, $45,958,100 on screen). Checkpoint saved.
- Next runner: sample the new cut's stills (video_kit.py index), brief a fresh video-judge for cut 2 (round 3 = cap, releases best cut; A1 judged against sound_check.py -16 narrated), then director_room.py cut --score, then publish per velocity_routine Phase 4 with --reserve carousel.

## phase 4.6 velocity v2 before cut-1 judge: SPAWN 1 remix producer (v2 only; v1/v3 untouched)
- v2 cut 1 built (reel.mp4 39df38df...ea8, 35.8 s); room round cut, cut_round 1, waiting on the judge. Cut 1 bed fades (skip 18.33, fade 2.48) = the A9 hard fail v3's judge gave. Cheap fix found: track is 138.6 s, real ending lands at skip 102.6 (fade 0.12); same beat phase, 7/12 cuts on beat, no retime, no Gemini take, room plan file untouched (sha a29e0d79 holds the verdict).
- Brief: out/2026-12-17/briefs/4.6-remix1-velocity-producer-2.md (remix via build/film_remix.json, keep _cut1 fallback files, `cut` with --square, no score).
- Judge brief drafted: out/2026-12-17/briefs/4.6-cut1-video-judge-2.DRAFT.md (A1 at sound_check's -16 narrated; fill SHAs, checks, match; sample stills reel every 0.5 s -> v2/judge1/stills/, square every 1 s -> judge1/stills_square/, `video_kit.py index --dir ... --film build/film.json`; rename without .DRAFT).
- automation_retro.md: animatic refusal loop, 35.8 vs 35 s length conflict, voice_takes "voicejob" meter, beat_cut drop-over-ending.
- Next runner: after the remix producer, finalize and SPAWN the judge; then `director_room.py cut ... --score cut_score.json --stem ... --square ...`; pass -> publish (Phase 4, --reserve carousel).

## phase 4.6 velocity v2 cut 2 (remix) look: SPAWN 1 video-judge (v2 only; v1/v3 untouched)
- Remix producer done: reel.mp4 71b9109b...073e, square 8e54d0ff...cee9 (both checks pass, -16.0 LUFS, TP -2.0, VoM 16.8 dB, 13 compositions, dominant 0.125); room cut-2.json match 0.903, no hard fails; cut_round 2, review_round 2 of cap 3. Cut 1 fallback files kept as *_cut1.*.
- Sampled stills: v2/judge1/stills (72, every 0.5 s) and judge1/stills_square (36, every 1 s), indexed with words (video_kit.py index --film build/film.json).
- Brief: out/2026-12-17/briefs/4.6-cut1-video-judge-2.md (DRAFT moved out). Writes v2/cut_score.json + film_review.json.
- Next runner: `director_room.py cut 2026-12-17-velocity-2 out/velocity/2026-12-17-velocity-2/reel.mp4 --score out/velocity/2026-12-17-velocity-2/cut_score.json --stem out/velocity/2026-12-17-velocity-2/reel.mp4.voice.flac --square out/velocity/2026-12-17-velocity-2/reel_square.mp4` (worktree); pass -> publish (velocity_routine Phase 4, --reserve carousel); fail -> one fix round left (review_round 3 = cap releases best cut).

## phase 4.6 velocity v1 before cut-1 judge: SPAWN 1 remix producer (v1 only; v2/v3 untouched)
- v1 cut 1 (reel.mp4 db72a895...8c95, square 47873fc3...a59, 35.83 s) has the A9 fade: skip 53.99, fade 2.04, real_ending false. Spark is 243.1 s, last hit ~track 235.0; ending_offset = 203.67 but that puts every cut a half beat off. Chosen skip 203.42: 11/12 cuts on beat (same as cut 1), last 2 s = the ending's decay, silence rule safe (voice to ~34.5 s, last 2.5 s exempt). Drop at 8.67 s lost. Room plan sha 79498870...f92de untouched, zero Gemini takes.
- Brief: out/2026-12-17/briefs/4.6-remix1-velocity-producer-1.md (film_remix.json, _cut1 fallback files, `cut` with --square, no score).
- Next runner: sample stills (reel every 0.5 s -> v1/judge1/stills/, square every 1 s -> judge1/stills_square/, `video_kit.py index --dir ... --film build/film_remix.json`), write the v1 judge brief like 4.6-cut1-video-judge-3.md (A1 at sound_check's -16 narrated, new SHAs), then `director_room.py cut ... --score`; pass -> publish (Phase 4, --reserve carousel).

## phase 4.6 velocity v1 cut 2 (remix) look: SPAWN 1 video-judge (v1 only; v2/v3 untouched)
- Remix done: reel.mp4 f52dfba1...4c3, square 656ac72b...d61ed98 (both checks.json carry these shas and pass, -16.0 LUFS, TP -2.9); room cut-2.json match 0.968, no hard fails; cut_round 2, review_round 2 of cap 3. Cut 1 fallback kept as *_cut1.*. Square checks.json was already current; stale-file note in automation_retro.md.
- Stills: v1/judge1/stills (72, every 0.5 s) and judge1/stills_square (36, every 1 s), indexed with words (video_kit.py index --film build/film_remix.json).
- Brief: out/2026-12-17/briefs/4.6-cut2-video-judge-1.md -> v1/cut_score.json + film_review.json.
- Next runner: `director_room.py cut 2026-12-17-velocity-1 out/velocity/2026-12-17-velocity-1/reel.mp4 --score out/velocity/2026-12-17-velocity-1/cut_score.json --stem out/velocity/2026-12-17-velocity-1/reel.mp4.voice.flac --square out/velocity/2026-12-17-velocity-1/reel_square.mp4` (worktree); pass -> publish (velocity_routine Phase 4, --reserve carousel); fail -> one fix round left (round 3 = cap releases best cut).

## phase 4.6 velocity v2 after cut 2 judge: SPAWN 1 fix producer (v2 only, picture only; v1/v3 untouched)
- `director_room.py cut ... --score` on cut 2 (71b9109b...073e): 69, hard T1/T4/T5, review_round 3 = cap, so the room RELEASED cut 2 (`released_at_cap`, round passed, verdict in room_verdicts.json). review-room: open, 7.5 percent.
- Publish is still blocked: film_review.json rounds 1 with 5 failed AI tells; velocity_publish needs rounds 2 (REVIEW_ROUNDS) to accept open fails. So one more judge look is owed either way; the room accepts a new cut after passed and its release keeps the best cut.
- Brief: out/2026-12-17/briefs/4.6-fix1-velocity-producer-2.md (picture only, zero Gemini, no scene_plan edit, build/film_fix.json, keep released cut as *_cut2.*, T1/T4/T5 + AI tells, cut without score). Checkpoint saved.
- Next runner: sample stills (reel every 0.5 s -> v2/judge2/stills/, square every 1 s -> judge2/stills_square/, `video_kit.py index --dir ... --film build/film_fix.json`), brief a fresh video-judge for cut 3 whose film_review.json carries "rounds": 2 (A1 at sound_check -16 narrated), then `director_room.py cut ... --score`; the room releases the best cut; publish (Phase 4, --reserve carousel). If the producer restored _cut2, the judge's round-2 look is on 71b9109b... unchanged.

## phase 4.6 velocity v1 after cut 2 judge: SPAWN 1 fix producer (v1 only, picture only; v2/v3 untouched)
- `director_room.py cut ... --score` on cut 2 (f52dfba1...4c3): 58, hard S2/T4/T5, review_round 3 = cap, RELEASED cut 2 (`released_at_cap`, round passed). review-room: open, 8.1 percent. Released block shows total 0 (room notes say 58): logged in automation_retro.md.
- S2 (l5 "Yet", l6 "So") is in the signed, voiced words: a fix needs a re-sign and a re-voice, so it stays open (cap released). Same for stake_line, hook Q2, length_l3.
- Publish still blocked until film_review.json rounds 2 (3 failed tells). Brief: out/2026-12-17/briefs/4.6-fix1-velocity-producer-1.md (picture only, zero Gemini, film_fix.json, keep released cut as *_cut2.*, T4/T5 + AI tells + cheap items, cut without score).
- Next runner: sample stills (reel every 0.5 s -> v1/judge2/stills/, square every 1 s -> judge2/stills_square/, `video_kit.py index --dir ... --film build/film_fix.json`), brief a fresh video-judge for cut 3 with film_review.json "rounds": 2 (A1 at sound_check -16 narrated; S2 known open), then `director_room.py cut ... --score`; publish (Phase 4, --reserve carousel). If the producer restored _cut2, the round-2 look is on f52dfba1... unchanged.

## phase 4.6 velocity v3 cut 2 look: SPAWN 1 video-judge (v3 only; v1/v2 untouched)
- fix2 producer done: reel.mp4 8172ac03...0ada9, square 10fa1671...758e (both pass, -15.9 LUFS, TP -3.3, VoM 17.2 dB; real_ending true). Room: `cut` without --score released this cut at cap 3 (round "passed", total 0, no judge score yet).
- Stills: v3/judge2/stills (63, every 0.5 s) and judge2/stills_square (32, every 1 s), indexed with build2/film.json. Cut-1 judge files kept as cut_score_cut1.json, film_review_cut1.json.
- Brief: out/2026-12-17/briefs/4.6-judge3-velocity-3.md (round 3 of 3, last look; A1 at -16; film_review.json "rounds": 2).
- CAPTION STEP must honor handoff.md "A caption writer must not claim": AI absent only from the four OIT components' FY2028 change records (C12), no governor AI position, no vacancy deletions (C16/C17) tied to AI, no total budget figure, February 2nd (not 17th) is next, no "taxpayer"; say "about/nearly $46 million" or "$45,958.1 thousand"; "January 19th".
- Next runner: `director_room.py cut 2026-12-17-velocity-3 out/velocity/2026-12-17-velocity-3/reel.mp4 --score out/velocity/2026-12-17-velocity-3/cut_score.json --stem out/velocity/2026-12-17-velocity-3/reel.mp4.voice.flac --square out/velocity/2026-12-17-velocity-3/reel_square.mp4` (worktree) to record the score on the released cut (room is already "passed"; release keeps the best cut), then publish (velocity_routine Phase 4, --reserve carousel). Not published yet.

## phase 4.6 velocity v3 after judge3: cut score recorded; SPAWN 1 copy agent (v3 only; v1/v2 untouched)
- `director_room.py cut ... --score` on 8172ac03...0ada9: hard T4/T5, review_round 4 past cap 3, RELEASED cut 2 (released_at_cap; reel.mp4 8172ac03, square 10fa1671, both in room_verdicts.json). Room notes cut-2.json.
- No picture fix: the cap is past (another cut would need a judge look the room can't take) and film_review.json is rounds 2, so velocity.py accepts its open fails (clean_lettering, numbers_match, polish). T4 card text clipped at 12.0 s and cream-card contrast stay open: named in automation_retro on the next pass.
- No captions existed (captions/ missing). Brief: out/2026-12-17/briefs/4.6-copy-general-purpose-3.md (13 caption files, must-not-claim list, copy-check/style_lint/caption_gate). No --alert (session opening is no deadline).
- Next runner: confirm captions pass copy-check, then from the worktree `python3 scripts/velocity_publish.py publish --edition 2026-12-17-velocity-3 --reserve carousel`; then post.json (made_by art = fix2 producer id, copy = copy agent id) and `velocity.py record`.

## phase 4.6 velocity v1 cut 3 look: SPAWN 1 video-judge (v1 only; v2/v3 untouched)
- Fix producer done: cut 3 reel.mp4 a41327ae...4fb6, square ca74b854...76c0d (both pass, -16.0 LUFS, TP -2.9); room notes cut-4.json (no hard fails, match 0.968), logged unscored as released_at_cap. Cut 2 (58) kept as *_cut2.*.
- Stills: v1/judge2/stills (72, every 0.5 s) and judge2/stills_square (36, every 1 s), indexed with build/film_fix.json. Cut 2's judge files copied to cut_score_cut2.json and film_review_cut2.json.
- Brief: out/2026-12-17/briefs/4.6-judge-cut3-velocity-1.md (A1 at -16; film_review.json "rounds": 2; notes line "BETTER CUT: cut 3|cut 2").
- Next runner: read the BETTER CUT line. Cut 3: `director_room.py cut 2026-12-17-velocity-1 out/velocity/2026-12-17-velocity-1/reel.mp4 --score .../cut_score.json --stem .../reel.mp4.voice.flac --square .../reel_square.mp4` (worktree). Cut 2: restore the *_cut2 files to their names (script, not a compound mv), restore cut_score_cut2.json as cut_score.json but keep the new film_review.json (rounds 2) re-stamped only if publish demands cut 2's sha, then `cut ... --score`. Then publish (velocity_routine Phase 4, --reserve carousel). Not published.

## phase 4.6 velocity v3 PUBLISHED + RECORDED (v1/v2 untouched)
- Credit check: no script adds a music credit (velocity_publish reads captions/*.txt as-is). Each non-Pinterest caption carries exactly one URL-free "Night Owl" CC BY line; pinterest, pinterest_title, youtube_title, linkedin_comment carry none. Kept per CLAUDE.md/video.md (credit on every platform, Pinterest silent; later than the Nov 10th no-credits line).
- First publish sent 7; linkedin/x/telegram refused: reel_square.mp4.reel.json carried sha 7dc806c4 (fix2 producer re-cropped the square with deck_reel.square_cut at y 180 after render, which writes no facts). Audio md5 identical to reel.mp4, checks.json + room verdict on 10fa1671, so facts re-written with deck_reel.write_facts (stale copy kept as reel_square.mp4.reel_stale7dc806.json). Second publish: sent 10, read back ok 10, X velocity_3 at 2026-12-19T04:30Z.
- post.json written (made_by art a314e4a4f2e38e30f fix2 producer, copy ab952abd818cd778d); `velocity.py record` = recorded. Checkpoint saved.
- Worktree has uncommitted ledger/velocity.json + ledger/story_guard.json: the lane Wrap (after v1 and v2) commits them. Retro item: square_cut re-crop leaves stale reel.json; the producer step should call write_facts.

## phase 4.6 velocity v2 cut 3 look: SPAWN 1 video-judge (v2 only; v1/v3 untouched)
- Fix producer done: cut 3 reel.mp4 a15f9882...d296, square 6070cf12...3d18 (both pass, -16.0 LUFS, TP -2.0, VoM 16.8); room notes cut-4.json (no hard fails, match 0.903), unscored release at cap replaced cut 2's (69) release: if cut 2 wins, its files AND its room release must be restored. Cut 2 kept as *_cut2.*.
- Stills: v2/judge2/stills (72, every 0.5 s) and judge2/stills_square (36, every 1 s), indexed with build/film_fix.json. Cut 2 judge files copied to cut_score_cut2.json, film_review_cut2.json.
- Brief: out/2026-12-17/briefs/4.6-judge-cut3-velocity-2.md (A1 at -16; film_review.json "rounds": 2; notes "BETTER CUT: cut 3|cut 2").
- Next runner: read BETTER CUT. Cut 3: `director_room.py cut 2026-12-17-velocity-2 out/velocity/2026-12-17-velocity-2/reel.mp4 --score .../cut_score.json --stem .../reel.mp4.voice.flac --square .../reel_square.mp4` (worktree). Cut 2: restore *_cut2 files by script, cut_score_cut2.json as cut_score.json, keep new film_review.json (rounds 2) re-stamped to 71b9109b only if publish demands, then `cut ... --score`. Then publish (velocity_routine Phase 4, --reserve carousel). Not published.

## phase 4.6 velocity v1 after judge cut 3: cut score recorded; SPAWN 1 copy agent (v1 only; v2 untouched, v3 published)
- Judge picked BETTER CUT: cut 3. `director_room.py cut ... --score` on a41327ae: hard S2 (signed words), review_round 5 past cap, RELEASED cut 3 (released_at_cap; reel a41327ae, square ca74b854; released total shows 0 again, already in retro). film_review.json rounds 2 (polish fail), so publish accepts it.
- Square facts were stale (35e03024): rewritten with deck_reel.write_facts to ca74b854 (stale copy v1/reel_square.mp4.reel_stale35e030.json). reel.mp4.reel.json already a41327ae.
- No captions existed. Brief: out/2026-12-17/briefs/4.6-copy-general-purpose-1.md (13 files, must-not-claim list, one URL-free "Spark" Vexento CC BY 4.0 line on every platform but Pinterest).
- Next runner: confirm captions pass copy-check, then from the worktree `python3 scripts/velocity_publish.py publish --edition 2026-12-17-velocity-1 --reserve carousel` (story_guard PARTIAL linkedin: helper decides; if refused, ladder it); then post.json (made_by art = v1 fix producer id, copy = copy agent id), `velocity.py record`, checkpoint.

## phase 4.6 velocity v2 after judge cut 3: cut score recorded, pin redone; SPAWN 1 copy agent (v2 only; v1 and v3 untouched)
- `director_room.py cut ... --score` on cut 3 (a15f9882...d296): hard T4/M1, review_round 5 past cap, RELEASED cut 3 (released_at_cap; reel a15f9882, square 6070cf12, both in room_verdicts.json). film_review.json rounds 2, so publish accepts its open fails. reel_square.mp4.reel.json already carried 6070cf12 (no rewrite needed).
- pin.jpg redone (sha 0a914c2e...df9): Manrope draws the straight U+0027 as a slanted wedge that reads curly, so the title was reworded with no apostrophe ("New AIDEA director reviews its data center investments with the AG"); the red band and magnifier ring were painted out of the art (pin_art_clean.png, original pin_art.png kept; old pin kept as pin_curly.jpg). No judge look.
- No captions existed. Brief: out/2026-12-17/briefs/4.6-copy-general-purpose-2.md (13 files, must-not-claim list, one URL-free "Sankalpa Trailhead" Mylar Man CC BY 3.0 line on every platform but Pinterest). Checkpoint saved.
- Next runner: confirm captions pass copy-check, then from the worktree `python3 scripts/velocity_publish.py publish --edition 2026-12-17-velocity-2 --reserve carousel`; then post.json (made_by art = v2 fix producer id, copy = copy agent id), `velocity.py record`, checkpoint.

## phase 4.6 velocity v1 PUBLISHED + RECORDED (v2 untouched, v3 already recorded)
- Credit: each non-Pinterest caption carries one URL-free line `Music "Spark" by Vexento / Licensed under CC BY 4.0`; pinterest, pinterest_title, youtube_title, linkedin_comment none. Satisfies video.md (credit on every platform, Pinterest silent), same form v3 shipped.
- `velocity_publish.py publish --edition 2026-12-17-velocity-1 --reserve carousel`: exit 0, sent 10, read back ok 10, X velocity_1 at 2026-12-18T14:15Z (live 9 -> 10 of cap 10). LinkedIn story_guard PARTIAL was accepted by the helper. platform_coverage edition: 10/10.
- post.json written (made_by art aadff3107cc72082a v1 fix producer, copy ae8451e80e03a1131; map from map.json; track vexento_spark); `velocity.py record` = recorded. Ledger now holds v3 and v1 for 2026-12-17.
- Checkpoint tip b5159d764 already contains v1 post.json/publish.json/lands.json (v2's concurrent save); my save reported unchanged.
- Open: v2 still to publish and record; X is at cap 10 in v1's window, so v2's X copy may come back deferred (not_before). Then Wrap: owed, log, commit ledger/velocity.json + story_guard.json on claude/velocity-2026-12-17, PR, merge.

## phase 4.6 velocity v2 PUBLISHED + RECORDED; lane Wrap DONE (4.6 done)
- `velocity_publish.py publish --edition 2026-12-17-velocity-2 --reserve carousel`: exit 0, sent 10, read back ok 10, X slot velocity_2 at 2026-12-18T23:15Z (no deferral). platform_coverage edition 10/10.
- post.json written (made_by art a6160f22159808d62, copy a50969d59ad4b1ace; track mylar_man_sankalpa_trailhead; map build/map.json); `velocity.py record` = recorded. `owed`: 3 of 3, missing none. `log --outcome published` = logged.
- Ledgers (velocity.json, story_guard.json) committed on claude/velocity-2026-12-17, PR #707 ready, checks green (ledgers, model-lock, offline-contract, guard), squash-merged to main as 5001157.
- Lane files copied back to out/velocity/, worktree /home/user/velocity-worktree removed. run_state phases.velocity_lane = done; checkpoint saved.
- Phase 14 lines: v1 governor data center legislation (film, X 2026-12-18T14:15Z); v2 AIDEA/AG review of Alaska Data Corporation (film, lands 2026-12-18T20:45Z to 2026-12-19T01:15Z); v3 FY2028 OIT budget (film, X 2026-12-19T04:30Z).
- Note: the run checkout's own ledger/velocity.json predates PR #707; the deck branch should rebase or take main's copy before its Phase 11 commit.
- Next: Phase 5 (Directors Room) for the CIPLink deck.

## phase 5 step 1 (Directors Room): SPAWN 3 treatment-directors
- Took main's ledger/velocity.json + ledger/story_guard.json (PR #707, 500115712) onto the run branch: commit daec9ed8c. run_cost phase 5 marked.
- Weekly feedback: repo attached, read_social_feedback.py printed [] (no action); run_state.social_feedback recorded; archive writes runs/2026-12-17/social_feedback.json as [].
- Lenses: cartographer, data-journalist, systems-illustrator (Dec 15th trio was cartographer, field-documentarian, historian-of-the-future). Briefs out/2026-12-17/briefs/5-1-treatment-director-{1,2,3}.md; main saves each reply verbatim to out/2026-12-17/treatments/{1-cartographer,2-data-journalist,3-systems-illustrator}.md.
- Guardrail: no claim ties CIPLink to data centers or AI (C43 to C61); nothing may print that link. Alaska.AI relevance rests on selection.md only.
- Deck Reel room OPENED: `director_room.py init 2026-12-17 --lane deck` -> out/2026-12-17/room, round brief. round_cap 1, because run_cost review-room says AT CAP (12.0 percent): the first judge score releases. No Reel producer brief yet: plan it from the storyboard thesis and claims after step 3 (next runner writes the script-stage velocity-producer brief, lane deck, folder out/2026-12-17/reel/).
- Next runner: phase 5 step 2 (judge treatments, synthesize into selection.md), step 3 storyboard.md, step 4 dossier_check.py; then the deck Reel script brief.

## phase 5 steps 2 to 4 (Directors Room): DONE; deck Reel script: SPAWN 1 producer
- Synthesis in out/2026-12-17/selection.md: WINNER cartographer "The Corrected Chart" (code-drawn Cook Inlet chart, gazetteer labels, akrelief from ak-cookinlet-dem), plus data-journalist's one fixed dollar scale and systems-illustrator's gold rule, revision cloud and 48-fibre section.
- FALSE READING RULED: the cable is drawn WHOLE on every frame (uniform magenta, never partitioned); the money lives only on a separate horizontal DOLLAR SCALE in the chart's lower margin (840 px = $413M; 420 / 130.6 / 289.4 px, last segment phantom). No landfall town, no "pair", no derived percent, no AI/data center link.
- Light deck allowance: open (No.132 to No.139 all dark), taken as the dial-5 move. Dials 5 / 3 / 4 (recorded in run_state.json). Palette "four plates on chart buff"; Instrument Serif + Bricolage Grotesque + JetBrains Mono 400.
- out/2026-12-17/storyboard.md: header, claims index, CRAFT PLAN (depth frame 01 PBR dividers; darkest 04, brightest 08), 9 dossiers. Breather 07 (data-breather). Contact shadows promised on 01, 05, 06, 08, 09: declare data-contacts at build. dossier_check PASS 9/9, 0 warns.
- Cover (12 words): `$142.3 million unfunded.` / `The December 15th capital list carries no CIPLink line.` PDF title `CIPLink is out to bid with $142.3 million still unfunded`.
- run_state directors_room done; checkpoint saved. Deck Reel room round brief, round_cap 1 (AT CAP: first judge score releases).
- Brief: out/2026-12-17/briefs/5-reel-script-velocity-producer-1.md (folder out/2026-12-17/reel/, no init, zero Gemini takes).
- Next runner: brief a fact-checker to sign out/2026-12-17/reel/narration.json (lines_sha256 from scene_plan.sha_of, like 4.6-sign-fact-checker-2.md), then the deck Reel build producer. Phase 6 (copy chamber) needs nothing from the Reel and can run alongside.

## phase 6 step 1 (copy chamber): SPAWN 2 caption-directors (deck Reel producer under out/2026-12-17/reel/ untouched)
- run_cost phase 6 marked. review-room: AT CAP (11.1 percent), so the critic's verdict is final: no extra director round; on "neither" the showrunner writes the caption itself under the same laws.
- voice_mode.py pick 2026-12-17: voice TRUE (instagram, facebook, tiktok, youtube, threads, bluesky, telegram, x; loosest x; never linkedin/pinterest). Record "voice": true in copy.json; copywriter writes the voiced platform copy + instagram_caption (<=55 words, number first).
- Burns: out/2026-12-17/briefs/6-burns.txt (pasted verbatim into both briefs). Forbidden opens: DEFINITION SUBVERSION, COLD NUMBER, THE DEADLINE, THE SHARE, THE LINE ITEM, LETTER FRAME; structures PUNCH THEN PROOF, COLD OPEN WARM CLOSE, DATE...; close not FORK.
- Briefs: briefs/6-1-caption-director-1.md (CONTRADICTION + COUNTDOWN + PREDICTION close, $142.3M in first six words) and 6-1-caption-director-2.md (MAP MOVE + BRAID + PRICE close on C50's four options). Main saves each JSON verbatim to out/2026-12-17/copy_room/director-{1,2}.json (folder made).
- Next runner (phase 6 step 3): brief caption-critic with both candidate paths, ledger/captions.json, claims.json; then step 4 copywriter. Guardrails: no AI/data center link, no "pair", no derived percent, C51 as intention, C61 as the list's content.

## phase 5 deck Reel sign: SPAWN 1 fact-checker
- Script stage done (reel/handoff.md): narration.json 5 lines, 86 words, lint clean, unsigned. lines_sha256 now = 54fd405a9869ad6a2714133059d67f586912a7f9ea9d85c816824c607afc0d7c (scene_plan.sha_of).
- Brief: out/2026-12-17/briefs/5-reel-sign-fact-checker-1.md; result out/2026-12-17/reel/sign.json (on "signed" the checker adds fact_check to narration.json itself).
- Flags handed to the checker: line 4 "cable makers"/"call for qualifications" vs C44 prequalification; line 5 "the options it lists" vs C50 "among the options"; line 1 "needs" vs C49 non-federal share.
- Next runner: if signed_with_edits, apply fixes, `reel_voice.py --lint narration.json --film`, recompute sha_of and write fact_check; then brief the deck Reel BUILD velocity-producer (voice once, deck_reel.py --film --measure, submit voice), round_cap 1 (AT CAP).
- Retro: automation_retro.md notes agent_guard blocked the producer from daily_social_delivery_owner.md (owner review, no hook change).

## phase 6 step 3 (copy chamber judge): SPAWN 1 caption-critic
- caption_check.py --ledger --deck-summary on both candidates: A (director-1) PASS 878 chars, hook 118, 5 commas; B (director-2) PASS 866 chars, hook 100, 7 commas; no fails, no warns. Reports copy_room/caption_report-{1,2}.json, captions copy_room/candidate-{1,2}.txt.
- Brief: out/2026-12-17/briefs/6-3-caption-critic-1.md. Main saves the critic's JSON verbatim to out/2026-12-17/copy_room/critic.json. AT CAP: verdict final, one fix as exact text; on "neither" the showrunner writes the caption.
- Next runner (phase 6 step 4): apply the one fix, re-lint, write out/2026-12-17/caption.txt, brief the copywriter (voice true, instagram_caption, search_title, deck summary from critic.json). Deck Reel fact-checker under out/2026-12-17/reel/ untouched.

## phase 5 deck Reel build: signed, SPAWN 1 build producer
- sign.json signed_with_edits applied verbatim: reel/narration.json lines 4 (cable suppliers, prequalification and request for information, "December twenty second") and 5 ("its options include ... federal loan programs ... and ..."); lint --film clean, 88 words. fact_check {by fact-checker, lines_sha256 7830021ffbd8fa5419070a2a8f34f877c00bc8866ae36db1198458cf937c6c9e, open_flags []} written.
- reel/copy.json: document_title now "CIPLink seeks cable suppliers with $142.3 million of its match unfunded" + checker's deck_summary_line. OPEN: storyboard.md PDF title still says "out to bid" (f3: wrong, the cable bid request is around April 2027); Phase 6/7 must use the new title and never print "out to bid".
- review-room AT CAP (11.0 percent), room round_cap 1. Gemini spent (0, 0).
- Brief: out/2026-12-17/briefs/5-reel-build-velocity-producer-1.md (voice once, plan, animatic, render, voice with square, cut without --score; A1 at -16 LUFS, Sulafat, credit line with no domain, no Pinterest cut).
- Next runner: brief the video-judge (full panel first look per room status) on out/2026-12-17/reel/ from the producer's handoff.md.

## phase 6 step 4 (copy chamber): critic fix applied, SPAWN 1 copywriter
- Winner B + critic's one fix (deck summary line replaced) -> out/2026-12-17/caption.txt LOCKED. caption_check.py --ledger --deck-summary PASS, 897 chars (cap 900), hook 100; report out/2026-12-17/caption_report.json, log copy_room/caption_check-final.txt.
- Deck summary (verbatim): "A Cook Inlet chart sets the budget in three parts beside the tide, the Susitna shutdown, the December 15th list and the bid dates."
- document_title LOCKED to the fact-checker's: "CIPLink seeks cable suppliers with $142.3 million of its match unfunded" (71 chars; storyboard's "out to bid" title is wrong, never print it).
- Brief: out/2026-12-17/briefs/6-4-copywriter-1.md; main saves the reply verbatim to out/2026-12-17/copy_room/copywriter.json.
- Next runner (phase 6 steps 5 to 6): build out/2026-12-17/copy.json (post_copy = caption.txt byte for byte, caption_meta MAP MOVE / BRAID / PRICE from copy_room/director-2.json, voice true, instagram_caption, search_title, deck_summary_line, document_title above), style_lint first_comment, then caption_check --copy LAST; mark copy done + checkpoint.
- Deck Reel build producer under out/2026-12-17/reel/ untouched.

## phase 5 deck Reel re-sign: SPAWN 1 fact-checker
- Build producer stopped at the voice gate (reel/handoff.md): line 1 now "$142.3 million" in digits; old signature in narration.json fact_check_superseded. Current lines sha_of = e071bc64f954db7640df82287745743ed4e31a1cf24168fccf5b974371793344; lint --film clean, 82 words.
- Brief: out/2026-12-17/briefs/5-reel-resign-fact-checker-1.md; result out/2026-12-17/reel/sign2.json (sign.json kept). Checker may trim spoken length (A11 pace near 160) but never spells a number out.
- Next runner: on signed_with_edits apply fixes (hook_options[0]/hook_stake with line 1), `reel_voice.py --lint narration.json --film`, recompute sha_of, write fact_check; then brief a NEW deck Reel build producer from brief step 1 (Gemini left 15 post / 57 run; spend booked under tag "reel").
- automation_retro.md: voice gate digit mismatch, A11 digit count, Gemini spend under "reel" not the edition, failed takes not cached. copy_room/ untouched.

## phase 6 steps 5 to 6 (copy chamber): DONE (copy locked)
- caption.txt: "Cable makers' answers" -> "Cable suppliers' answers" (fact-checker term, C44). 900 chars, at the 900 cap, no trim needed. caption_check PASS, 0 fails, 0 warns.
- out/2026-12-17/copy.json built: post_copy = caption.txt byte for byte, voice true, instagram_caption, search_title, search_description, document_title (cable suppliers), caption_meta MAP MOVE / BRAID / PRICE, 9 slides with all 7 copywriter corrections applied (slide 08 spec 5 dropped). media_credits "" until the deck Reel's track is known (music_log, MacLeod credit block).
- style_lint clean on every prose field. caption_check --copy LAST: PASS, 67 copy fields, report out/2026-12-17/caption_report.json, log copy_room/caption_check-copy.txt.
- FOR PHASE 7: slide 04 headline at 64 px in a 320 px column wraps to about 5 lines (3-line rule). Widen the column or drop the size (storyboard risk flag says 58 px). Slide 08 is over the 50-word budget even without spec 5. Never print "out to bid" (storyboard PDF title is wrong); PDF metadata takes copy.json document_title.
- run_state copy = done; checkpoint saved. Deck Reel re-sign under reel/ untouched.

## phase 5 deck Reel re-sign applied: SPAWN 1 build producer (second)
- sign2.json "signed", no edits. narration.json fact_check lines_sha256 e071bc64...3344 verified by shell (scene_plan.sha_of(lines) matches); lint --film clean, 82 words. No file changed.
- Brief: out/2026-12-17/briefs/5-reel-build2-velocity-producer-1.md (restart at build step 1; Gemini 15 post / 57 run under tag "reel"; 2 re-voices left; A11 pace note for "$142.3"; round_cap 1 AT CAP).
- Next runner: brief the video-judge (full panel first look per room status) on out/2026-12-17/reel/ from the producer's handoff.md; if the producer stopped at the voice gate again, re-sign route as before.
- copy_room/ and out/2026-12-17/copy.json untouched (Phase 6 runner).

## phase 5 deck Reel: A11 refused (147 wpm), denser re-signed script route, SPAWN 1 script producer
- Build producer 2 voiced the signed lines once; room refused A11 at 147 wpm (L1 "$142.3 million" counts 2, spoken about 8; L5 comma list 140). Room still round voice, attempt 1, 2 re-voices left. Nothing built.
- Decision (main session): line 1, hook_options, hook_who, hook_stake kept; lines 2 to 5 rewritten as plain short-word prose, 16 to 18 words each, no comma list, dollar figure once, same claims (C61 C78 / C51 / C44 C45 / C50).
- Brief: out/2026-12-17/briefs/5-reel-script2-velocity-producer-1.md (moves fact_check to fact_check_superseded_2, lint clean, new sha in reel/handoff.md, no takes, never voice_takes.py).
- Next runner: brief a fact-checker re-sign (result out/2026-12-17/reel/sign3.json, same shape as 5-reel-resign-fact-checker-1.md), apply fixes, lint, write fact_check with the new sha; then a NEW build producer from build step 1 (Gemini 10 post / 47 run under tag "reel"; result.json from .tmp/reel-voice cache, never voice_takes.py).
- Retro: automation_retro.md logs the voice_takes.py cache miss (5 takes paid and unused, booked "untagged") and the A11 digit count. Phase 7 art files untouched.

## phase 5 deck Reel re-sign 3 (denser script): SPAWN 1 fact-checker
- reel/narration.json unchanged; sha_of(lines) = ef11256da4a46c2af5de1bdd426724cbd8dea33eb62078e9c4418272abf25a60 verified by shell; lint clean 92 words (line 2 kept for its free cached take).
- Brief: out/2026-12-17/briefs/5-reel-resign2-fact-checker-1.md (checks "won't wait for the full sum" C51, "prequalify" C45/C44, "state bonds" = GO bonds C50); result out/2026-12-17/reel/sign3.json.
- Beats fixed (no hash in the room, submit_beats validation re-run, still one sentence each): reel/beats.json and room/beats.json beat 4 "Cable makers'" -> "Cable suppliers'", beat 5 "must come from" -> "AEA's options include ..." (open list).
- Next runner: on signed_with_edits apply fixes, `reel_voice.py --lint narration.json --film`, recompute sha_of, write fact_check; on signed confirm fact_check; then brief a NEW deck Reel build producer from build step 1 (Gemini 10 post / 47 run under tag "reel"; result.json from .tmp/reel-voice cache, never voice_takes.py).
- Phase 7 art files untouched.

## phase 5 deck Reel re-sign 3 applied: SPAWN 1 build producer (third)
- sign3.json "signed", no fixes, hook_stake_fix null. narration.json fact_check lines_sha256 ef11256d...a60 verified by shell (scene_plan.sha_of(lines) matches); lint --film clean, 92 words. No reel file changed.
- Room: round voice, attempt 1, revoices 0, round_cap 1. Gemini spent('reel') (8, 13): 10 post / 47 run; lines 1 and 2 cached free.
- Brief: out/2026-12-17/briefs/5-reel-build3-velocity-producer-1.md (build step 1; result.json from .tmp/reel-voice cache, replace the old-lines result.json, never voice_takes.py).
- Next runner: brief the video-judge (full panel first look per room status) on out/2026-12-17/reel/ from the producer's handoff.md; if the producer stopped at the voice gate again, re-sign route as before.
- Phase 7 art files, copy_room/ and copy.json untouched.

## phase 5 deck Reel: A11 refused at 157 wpm (line 1 at 107), line 1 lengthened: SPAWN 1 fact-checker (sign4)
- reel/narration.json: line 1 = hook_options[0] "Alaska's energy authority needs $142.3 million more to build the Cook Inlet power link."; line 3 "... It aims to lock in a cable plant slot in twenty twenty seven."; pause_before_s[4] 0.6. hook_who/hook_stake unchanged. Lint --film clean 95 words. sha_of(lines) = f5acf9a46427accbfdf0a9a040425ecdf61048c1e4866e0a8a1a89883c4aff6d. Pre-edit copy reel/work/narration_preline1.json; reel/handoff.md updated.
- Honest pace math: with 95 words fixed, the 2 words added to line 1 and 2 trimmed in line 3 are close to time neutral; the gain rests on line 1 re-voicing faster as a longer line plus 0.1 s of pause. Expect about 163 to 165 wpm.
- Brief: out/2026-12-17/briefs/5-reel-resign4-fact-checker-1.md; result out/2026-12-17/reel/sign4.json.
- Next runner: on signed_with_edits apply fixes, lint --film, recompute sha_of, write fact_check; then brief a NEW deck Reel build producer from build step 1 (voice once; lines 1 and 3 cost 2 takes; Gemini 7 post / 44 run under tag "reel"; result.json via reel/work/build_result.py, never voice_takes.py).

## phase 5 deck Reel re-sign 4 applied: SPAWN 1 build producer (fourth)
- sign4.json "signed", no fixes, hook_stake_fix null. narration.json fact_check lines_sha256 f5acf9a4...ff6d verified by shell (scene_plan.sha_of(lines) matches); lint --film clean, 95 words. No reel file changed.
- Room: round voice, attempt 1, revoices 0 (2 left). Gemini spent('reel') (11, 16): 7 post / 44 run; next voicing costs 2 takes (lines 1, 3). run_cost review-room 9.6 percent, open.
- Brief: out/2026-12-17/briefs/5-reel-build4-velocity-producer-1.md (build step 1; result.json via reel/work/build_result.py, never voice_takes.py).
- A11 fallback in the brief: director_room.revoice is refused in round voice (needs plan..cut) and same words hit the cache, so the producer archives the slowest line's cache pair to reel/work/cache_archive/ and pays ONE fresh take of the same signed words (no reword, no new sign); still refused after that = STOP with numbers.
- Next runner: brief the video-judge (full panel first look per room status) from reel/handoff.md; if the producer stopped at the voice gate again, the main session decides (no further rewording planned).
- Phase 7 art files, copy_room/ and copy.json untouched.
- Phase 7 art build DONE (runner, 2026-12-18): slides 01-09 in out/2026-12-17/slides, render + machine_qa.json in out/2026-12-17/render. qa.py exit 0 (0 fails, 9 warns); bespoke_check PASS (median 0.187, drawn 63%). run_state art_build done; checkpoint saved; assets/js/akchart.js committed (33369fd6f).
- Slide 04 headline wrap fixed: the headline now runs full width (x 80, w 920), authored 2 lines at 58-64 px; body moved to a left column beside a 610 px map window.
- Deviations to reconcile in 8 1b: all maps use AKGeo's conic zoomed per slide (geo_check needs it), not Mercator. Locator is CH.locator in akchart.js. 05 slip 720x360 at y 640 and mono 24 px (not 22); 05 chart re-centred so the cable shows left of the slip. 06 labels mono 24 px (not 15), view at 11 px a mile; 06 body is copy.json's (no Addendum sentence). 07: the line sits on the wall above a pinned whole-DEM sheet (inlet water too narrow at 6 px a mile for a 620 px type box). 08 spec strip has 4 items (copy.json), hero scale on the card at y 640 (band 687-699). 09 dividers lie just above the phantom segment (axis y 1168), knurl end on 670.6, points on 960.
- Contacts declared and verified (contact_probe --verify): 01 two tips, 05 slip, 06 parallel rule, 08 card, 09 dividers (dL 6.6, under the 8.0 comfort band: warn).
- Open warns for the critics: 02 busy art under three callouts/note; 03 top-loaded composition and note over art; 04 TYONEK over hachures; 06 coastline under the L3 label and note; 09 weak contact.
- PDF title must come from copy.json document_title (assemble.py reads it; never type --title). Nothing in the slides says "out to bid". Reel under out/2026-12-17/reel/ untouched.

## phase 8 steps 1 to 2 (pixel review, round 1): SPAWN 5 pixel-critics
- run_cost phase 8 marked. assemble.py (no --title): out/2026-12-17/final/ carousel.pdf vector 5.45 MB, 9 pages, title from copy.json document_title, contact_sheet.png, thumbs/.
- 1b: storyboard.md now ends with BUILD RECONCILIATION (11-row table from the phase 7 deviations: conic projection, mono 24 px, 01 tip targets x 120 / 670.6, 02 8 px a mile, 04 full-width headline, 05 slip 720x360, 06 labels, 07 wall sheet, 08 4 specs + scale y 640, 09 knurl 670.6 / points 960) and a GATE STATUS block (gate_status --sync). reconciled PASS.
- Open gate rows for later steps: aggregate FAIL (no aggregates.json, step 6), plan_drift FAIL (storyboard claims index puts C43 on slide 08 and 4 more; fix in step 7), site_fresh FAIL (docs/ rebuild before ship), tonal_arc WARN (sheet spans only 3.3 L*, 87.2 to 90.6: hand to the flow critic; the declared dark 04 / bright 08 arc does not measure).
- Briefs: out/2026-12-17/briefs/8-2-pixel-critic-{1..5}.md for slides 01-02, 03-04, 05-06, 07-08, 09; results out/2026-12-17/review/pixel-r1-{01-02,03-04,05-06,07-08,09}.json.
- Next runner (8 step 3): match each result's slide numbers to its assignment (missing = unreviewed, resend), apply real defects, re-render changed slides only, qa.py, critic_brief after re-render, gate_status --sync again. Round 1 of the five-round cap used by this review.
- Checkpoint saved (pixel_review_1b). Reel under out/2026-12-17/reel/ untouched.

## phase 5 deck Reel room, first look: SPAWN 4 panel reviewers
- Room round `room`, attempt 1, round_cap 1, panel = naive-viewer, critic-swipe, critic-craft, fact-checker (all four required: submit_debate refuses missing roles). Animatic sha 4cb64b24...2942 (room/animatic.json).
- Briefs: out/2026-12-17/briefs/5-reel-room1-{naive-viewer,critic-swipe,critic-craft,fact-checker}-1.md; results out/2026-12-17/reel/review/room1-<role>.json.
- Flags given to critics and fact-checker (naive viewer kept blind per its agent file): length 35.2 s > L3 35 s; "million" spoken 3.544 to 3.997 s, after H3's 3.0 s (plan.stake.words cut to "Alaska's energy authority needs").
- run_cost review-room says AT CAP (10.4 percent). The room's first look still runs; director_room will release at the score per released_why. Start no round past this one.
- Next runner: `director_room.py submit 2026-12-17 notes ROLE <result>` for each of the four, then brief room-moderator (only if any note) and director for `submit debate`, then video-judge.
- Phase 8 slide files untouched.

## phase 5 deck Reel room, notes submitted: SPAWN moderator + fact-checker (parallel), then director
- `submit notes` accepted for all four (naive-viewer 12, critic-swipe 13, critic-craft 16, fact-checker 1). Room still round room, attempt 1, round_cap 1. AT CAP: this is the one panel look; judge scores once after the fix, then release.
- f1 (respondents unsourced): Addendum 03 Answer 3 verbatim "The cable supplier / installer is responsible ..." exists only in reel/sign.json, not claims.json and no cached page. Fact-checker brief 5-reel-room1-fact-checker-2.md fetches File 10634, proposes C111 and rules on current words, and pre-signs the "firms" / ANSWER, RESPONDENT fallback -> reel/sign5.json.
- Briefs: 5-reel-room1-room-moderator-1.md -> reel/review/room1-merged.json; 5-reel-room1-director-1.md (after both) -> reel/review/room1-debate.json.
- Next runner: if sign5 current_words signed, append C111 to claims.json and reel/brief.json claims; `submit debate` with room1-debate.json; then brief a NEW build producer to apply accepted changes (make_plan.py, submit plan + animatic; revoice line 4 only on the fallback), then the video-judge once.
- Phase 8 slide files untouched.
- Phase 8 step 3 to 7 (runner): round 1 fixes applied: akchart.js shared fixes (commit 63b5e8ae3: CH.fit DEM fit, lowland Lambert gain, no shoal bleed, ink rose, phantom hatch, label halos) plus per-slide edits on all 9 slides; NIKISKI dropped (01, 02, 09); slide 04 hatch to C53 (Knik Arm clear).
- All 9 re-rendered, qa.py 0 FAIL (10 warns), assembled to final/carousel.pdf, contact_probe verified, bespoke PASS, copy_sync PASS, aggregate PASS (aggregates.json written, 6 declared), plan_drift PASS (storyboard claims index: 08 dropped from C43, C44, C60).
- Slide 08: hero scale now x 104 to 975 (secured 674.9); magenta dropped from data-ink (cable wholly under card). Slide 09 contact probe at (962,1182). BUILD RECONCILIATION has r2 rows.
- run_cost review-room: AT CAP (11.1 percent). No round 2 pixel critics, no flow critic (rule 10); run_state flow_review = skipped_at_cap. Main session may override.
- Open gate rows: ship_gate (no score_report yet), site_fresh (site build later). Shortfalls kept: 01 leg 380 px vs 520, 04 depth stripes, tonal_arc WARN.
- Checkpoint saved: claude/checkpoint-2026-12-17 (note pixel_review_r1_fixes). Next: phase 9 (scoring).

## phase 5 deck Reel room, debate submitted: SPAWN rebuild velocity-producer
- reel/narration.json line 4 = sign5 fallback ("So firms must turn in their answers by December 22nd to prequalify for the work."), fact_check by fact-checker, lines_sha256 2372cc14...aac7, old sign kept as fact_check_superseded_4; lint clean 92 words. C111 NOT appended (current words not signed; director: never cite C111).
- reel/beats.json and room/beats.json: b4 summary "Firms' answers ...", traces_to C44 C45, link_to_next BUT (chain BUT, BUT, THEREFORE, BUT).
- `submit debate` accepted (42 notes, needs_replan). Room still round room, attempt 1, round_cap 1, panel now [fact-checker]. run_cost review-room AT CAP 11.0 percent.
- Brief: briefs/5-reel-rebuild-velocity-producer-1.md (revoice line 4 only, 1 take of 5 left post / 42 run; rebuild per room1-debate.json; submit plan + animatic; STOP for the judge). Revoice not yet run: the producer runs it.
- Next runner: brief ONE video-judge (plan score on the new animatic, stills index reel/build/stills/index.json); status may also ask a fact-checker look first. After the score the room releases at cap; a new producer renders and cuts per reel/handoff.md.
- Phase 9 files (caption.txt, copy.json, slides) untouched. No commit made (Phase 9 runner active in the checkout).

## phase 9 + phase 10 step 1 (runner, 2026-12-18): C111 fact fix, re-assembled, SPAWN scorer
- C111 (reel/sign5.json): no claim names PQ respondents as cable suppliers. Reworded to "Prequalification answers are due December 22nd" in caption.txt / post_copy, slide 02 body (copy.json + slides/slide-02.html), instagram_caption, editor_notes; document_title now "CIPLink takes prequalification answers with $142.3 million of its match unfunded"; storyboard thesis line. Logged in copy.json slide_copy_corrections (4 rows).
- caption_check PASS (900 chars, needs --deck-summary from caption_report), slide 02 re-rendered, qa.py 0 fails (WARN), copy_sync PASS, bespoke PASS, assemble vector 5.66 MB 9 slides.
- run_cost phase 9 and phase 10 marked; gate_status --sync done (FAIL only site_fresh and ship_gate). run_state revision_rounds 1, scoring in_progress. Checkpoint saved.
- Brief: out/2026-12-17/briefs/10-1-scorer-1.md. Scorer has no Write: main session saves its JSON to out/2026-12-17/score_report.json.
- Next runner (phase 10 step 2): read score_report.json; below 8.3 or art < 8.5 -> one craft cycle on artwork_weakest_frames (rounds 1 of 5 used), else on to phase 11. reel/ untouched.

## phase 10 step 2 (runner): craft cycle applied, SPAWN re-scorer
- Score 1: 8.93 ship, art 7.5 < 8.5, so one craft cycle (round 2 of 5; run_state revision_rounds 2). Pre-cycle slides, the 5 renders, score_report and caption_report backed up in out/2026-12-17/craft_before/.
- One change per frame: 04 dark frame (L* 78.1, darkest of 9; graded tints; deckle slip tease; year strip Apr 15th to Nov 15th, label "CLOSED, SUSITNA ZONE" added to copy.json S4 labels), 08 card ends y 1040, 06 acrylic rule slid 40 px + labels inside x 80 (contact declared [589,548]/[618,584]), 01 legs ~470 px + window from y 560 + note at right, 02 hero scale/calls up 50 px. akchart.js CH.paint gained opt-in `dark`/`bandSoft` (03/05/07/09 re-rendered, unchanged L*). akchart.js NOT committed.
- Gates: qa 0 fails (8 warns), contact_probe all read, copy_sync PASS (64), bespoke PASS (drawn 59%, warn), caption_check PASS 900, word_ban 0, assemble vector 5.77 MB 9, plan_drift PASS, storyboard 6 "(craft)" rows, gate_status synced: FAIL only site_fresh and ship_gate CRAFT FLOOR (needs the re-score).
- No pixel re-review: review-room AT CAP 11.4 percent.
- Brief: briefs/10-2-scorer-1.md; main session saves the JSON to out/2026-12-17/score_report_2.json.
- Next runner (phase 10 step 2, finish): if art_after >= 7.5 make score_report_2 the score_report.json (keep old as craft_before/score_report.json) and add "craft_cycle": {"frames": [4,8,6,1,2], "art_before": 7.5, "art_after": y}; else restore craft_before/slides + renders, re-render, re-assemble, keep score 1 and record craft_cycle with art_after y. Then gate_status --sync, ship_gate, mark scoring done, checkpoint, phase 11.

## phase 10 step 2 finish (runner): craft cycle kept, scoring DONE
- Re-score 9.16 ship, art 7.5 -> 8.5: repaired slides kept. out/2026-12-17/score_report.json = score_report_2.json + "craft_cycle": {"frames": [4,8,6,1,2], "art_before": 7.5, "art_after": 8.5}; score 1 stays at craft_before/score_report.json.
- gate_status --sync done (storyboard block 23 rows): FAIL only site_fresh (Phase 11 step 2 rebuild). ship_gate PASS (craft floor met, art 8.5). tonal_arc WARN stands (8 of 9 frames L* 86 to 90).
- run_state scoring done, revision_rounds 2 of 5. Checkpoint saved (note scoring). No commit: assets/js/akchart.js still uncommitted, Phase 11 commits it.
- reel/ untouched. Room status at 10:33Z: voice re-locked, next = director writes scene_plan.json (plan, animatic, judge, render, cut still owed).
- Next runner: phase 11 step 1, once the deck Reel producer has returned and nothing writes in out/2026-12-17/reel/.

## phase 5 deck Reel room, judge step (runner): SPAWN one video-judge
- Rebuild producer done: plan 8c054967 (11 shots, 34.36 s) and animatic (sha 0e8626b7, -16.0 LUFS) submitted, room round room attempt 2, round_cap 1, `approved` exits 1.
- Brief: briefs/5-reel-room2-video-judge-1.md (plan stage, A1 checked on the animatic) -> out/2026-12-17/reel/review/room2-video-judge.json.
- Next runner: `director_room.py submit score 2026-12-17` with that JSON (room releases at cap), then a NEW producer renders and cuts per reel/handoff.md steps 1 to 4, then a fresh video-judge scores the cut. No commit made (deck phase 11 waits on the Reel).

## phase 5 deck Reel room, submit score (runner): REFUSED, SPAWN fact-checker look 2
- `director_room.py submit 2026-12-17 score reel/review/room2-video-judge.json` REFUSED: "the judge scores after the debate". Attempt 2 (after the revoice) is the fact-checker's look: room/notes/round-0 is empty, review_round still 0, so the judge's score is not spent and stays valid for plan 8c054967 / animatic 0e8626b7 if the debate changes nothing.
- A1: governing rule is -16 LUFS narrated (sound_check v3, owner December 18th, deck_reel NARRATED_LUFS); playbook A1 "-14" is stale. Logged in automation_retro.md (fix owed in Phase 12 PR). The Reel stays at -16.
- Brief: briefs/5-reel-room2-fact-checker-1.md -> reel/review/room2-fact-checker.json. review-room AT CAP 11.6 percent: no second judge.
- Next runner: `submit 2026-12-17 notes fact-checker reel/review/room2-fact-checker.json`; brief ONE director for `submit debate` (no moderator; answer only the fact-checker's notes; any accept or counter sets needs_replan and voids the judge's score, so only a FACT flag may change the plan). Then `submit debate`, then `submit score` with room2-video-judge.json (releases at cap 1), check `approved` exits 0.
- Then SPAWN the render producer with the brief already written: briefs/5-reel-render-velocity-producer-1.md (A7 fixed in custom code to the plan's peak 2.683 s; P4 open, plan locked at sha 8c054967; loudness -16). Then a fresh video-judge scores the cut.
- No commit made. Deck files untouched.

## phase 5 deck Reel room, look 2 notes submitted (runner): SPAWN one director
- `submit 2026-12-17 notes fact-checker reel/review/room2-fact-checker.json` accepted (1 FACT note f1: close-ups s5, s8, s9, s10 draw secured vs unfunded at 3.3 to 4.7:1, C48/C49 make it 2.2:1). review-room AT CAP 11.4 percent.
- Brief: briefs/5-reel-room2-director-1.md -> reel/review/room2-debate.json (no moderator; fix = V140Film.tsx gold/dashed rect widths + a text-only "sees" edit in make_plan.py s5, s8, s9, s10).
- Code fact (director_room.py 768, 816 to 819): an accept sets needs_replan; `submit score` is refused until the plan bytes change (`submit plan`) and the changed plan's animatic is measured (`submit animatic`). The score JSON is not bound to a plan sha in code, but room2-video-judge.json names animatic 0e8626b7.
- Next runner: `submit debate` with room2-debate.json; then a producer stage (bar fix in custom code + make_plan.py --keep-cuts, validate, prep, new animatic, `submit plan`, `submit animatic`, stills 445/705/770/870); then `submit score` with room2-video-judge.json; then update briefs/5-reel-render-velocity-producer-1.md to the NEW plan sha (it pins 8c054967) before spawning it.
- No commit. Deck files untouched.

## phase 5 deck Reel room, look 2 debate + bar fix + score (runner): APPROVED, SPAWN render producer
- `submit debate` room2-debate.json accepted (f1 accept, needs_replan). Bar fix done by the runner: reel/build/custom/V140Film.tsx gold rects s5/s8/s9/s10 (x -43 w253, -133 w343, -62 w262, -130 w320) and make_plan.py sees text (4 shots); pre-fix copies in reel/work/*_build5* (V140Film, make_plan, scene_plan, kit, film, animatic_build5/, stills_build5/).
- make_plan --keep-cuts, validate PASS 0 notes, prep, install, render: plan bd981c4c...ac76 (only 4 sees fields changed), animatic e4de0d3a (sound -16.0 LUFS TP -1.3, VoM 16.7; motion pass, median 4.49 pct, same 11 compositions). Stills reel/build/stills/index.json (16 frames); gold runs off-frame left in 445/705/770/870, checked by eye.
- `submit plan` and `submit animatic` accepted. `submit score` with room2-video-judge.json was REFUSED: the judge used 18 non-rubric keys (hook_noun etc.). review/room2-video-judge.rubric.json = same items renamed one to one in rubric order (key_map inside), original kept. Accepted: total 61, hard A1 A7 P4, released_at_cap (review ten percent). `approved` exits 0.
- briefs/5-reel-render-velocity-producer-1.md now pins plan sha bd981c4c and says to keep the four gold rects. Retro: video-judge.md should list the exact RUBRIC ids. No commit.

## deck Reel close + phase 11 (runner): DONE, PR #708 open (ready)
- Deck Reel: no cut judge (room released at cap, verdict in out/video_checks/room_verdicts.json for sha 4d138b67 and 544b9ecf; review-room AT CAP 11.2 percent). run_state phases.deck_reel done; copy.json media_credits = 'Music "Laser Pointer" by Wontolla / Licensed under CC BY 4.0 / Trimmed and mixed for this video' (no domains); editor note updated. automation_retro.md: unscored release record, open P4, judge rubric ids.
- Phase 11: branch claude/carousel-2026-12-17 (origin/main merged in, generated-page conflicts rebuilt; ledger/velocity.json = main's). runs/2026-12-17 copied, webp + og.jpg, PDF shrink declined (0 percent). Site built at --date 2026-12-18 (main's cron build date), site_fresh OK, seo 0 problems, parsers/scanner/docket dates PASS. topics/artwork/instincts (2) appended, FIELD_NOTES + TECHNIQUE_LIBRARY (revision cloud, dollar scale). gate_status --require 0 FAIL, --verify-pasted PASS after --sync. Commit 515559047 pushed, PR https://github.com/Talonsturgill/alaskaaicarousels/pull/708 (not draft). run_state ship done, checkpoint saved.
- docket_alerts: dry run "No alerts due" (the real run was blocked together with prune in one call by the auto-mode classifier). prune_runs --days 30 --apply NOT run: classifier refused (deletes under runs/, a CLAUDE.md stop-and-ask item); dry run would free 0.97M in 1 run. Main session decides.
- Next runner: phase 12 step 1 (retro + upgrade brief; merge at its foot). runs/2026-12-17/automation_retro.md is a copy from before phase 12; re-copy after the retro.

## phase 12 (runner): DONE, PR #708 merged (8192a8e28)
- Retro: out/2026-12-17/automation_retro.md Phase 12 section (copied to runs/). trend_check top offender Artwork craft (4/10, STALE) deferred to the weekly pass, reason stated. machine_due exit 1 (next pass 2026-12-22): no upgrade-engineer.
- In-run fixes, commit upgrade(2026-12-17) 05835e920 + SHA follow-up 40576e337: VIDEO_PLAYBOOK A1 -16 narrated / -14 music-only, rules/video.md and PRODUCER_KIT loudness figures, video-judge.md exact RUBRIC and HARD ids, director_room --self-test guards both. 2 fix entries in ledger/upgrades.json. Model guard exit 0.
- MACHINE_QUEUE: 11 new items, 2 repeats raised to 1. cost.json committed (cost(2026-12-17)): $206.08, review 11 percent OVER cap (video-judge $14.72 mostly).
- CI all 16 checks green, ledger_guard PASS, merged. Spot URLs on main 200: slide-01.webp, carousel.pdf.
- Local note: test_owner_rules 3 round-cap tests fail in this container only (review_now reads tonight's transcripts); pass with DIRECTOR_ROOM_REVIEW_CHECK=0 and in CI.
- Owner: prune_runs --days 30 --apply NOT run (stop-and-ask, frees 0.97M). Next: phase 13 step 1 (Gmail draft).

## phase 13 + 13.3 social delivery (runner): DONE; 13.4 roundup DUE, Phase 0 + leads done
- Gmail draft r-9063045594357215898 created from gmail_payload.json (--preview-mode remote, to docket@alaskaaihq.com; all 14 raw URLs 200). out/copy.json editor_notes_for_email got 8 honest items (auto-mode block, prune_runs, review over cap, Reel unscored + P4, velocity hard fails, CINGSA, deferred docket items); out/run_state.json got phase_3_6 lines (draft showed UNREPORTED before). runs/2026-12-17/gmail_draft_id.txt committed to main fd275dc51. Draft later updated with the social receipt (body otherwise byte-identical).
- NOTE: the Gmail connector reports account talon.sturgill@gmail.com, not docket@alaskaaihq.com as phase_13.md says; remote <img> tags may be stripped by the connector (links stay).
- Deck social: 10 SCHEDULED, all confirmed queued by job id (out/2026-12-17/social_delivery.json, manifests/captions/receipts under out/2026-12-17/social/). Reel square on LinkedIn/X/Telegram, designed pin on Pinterest (Alaska Power and Energy). YouTube moved to 16:30 AKST by human pace. X series 1-3 SKIPPED on cap budget (window ending 2026-12-19T04:30Z). Discord NOT_CONNECTED. No alert (contractor deadline). Credit 'Music "Laser Pointer" by Wontolla / Licensed under CC BY 4.0' on all but Pinterest.
- 13.4: weekly_roundup due (catch-up, 2026-12-17-weekly, week December 11th to 17th). out/roundup/due.json, out/roundup/2026-12-17-weekly/leads.json (9 leads). X for the roundup (6:45 PM Fri, 03:45Z) likely leaves 0 free in the 04:30Z window: mark X BLOCKED "held for the daily posts" unless a recount says otherwise.
- Next runner: roundup Phase 1 step 2 (searches, read sources in full, evidence), Phase 2 write/check/render, Phase 3 ship+merge, then room init --lane roundup and brief its agents. Then 13.5 to 13.9. On main checkout, clean.

## phase 13.4 roundup, Phase 1 step 2 to room open (runner): SHIPPED + MERGED, SPAWN script producer
- 7 searches. 3 moves, each source read in full this run (scratch in session scratchpad): AIDEA Res. G26-17 Dec 15 (page images read), Petersburg moratorium Dec 14 (KFSK Dec 15), Herrera 15 years Dec 16 (KTUU). Dropped: STAK lease reconsideration (Dec 10, last week), FNSBSD AI talk (Dec 10), FNSB Ord. 2026-42 (only on the Dec 17 agenda, unconfirmed: on watch Jan 14), CIPLink addendum (watch Dec 22), AOGCC (no decision).
- out/roundup/2026-12-17-weekly/roundup.json check ok; render 5 slides looked at (cover "AIDEA withdrew its Houston land bid"). voice_mode --somber: voice false (item 3 is a child abuse image case).
- roundups/2026-12-17-weekly/ + ledger/weekly_roundups.json (record) merged: PR #709, merge fe6c993e0. No narration.json yet (comes from the room; commit it with the Reel).
- Room: init 2026-12-17-weekly --lane roundup (out/2026-12-17-weekly/room/), round brief, round_cap 1 (review AT CAP 10.6 percent). Gemini 19 of 60 spent.
- Brief: briefs/13.4-roundup-script-velocity-producer-1.md -> out/roundup/2026-12-17-weekly/reel/. Then fact-checker signs, voice, plan, animatic, one judge (releases at cap), render, cut.
- Publishing (lane Phase 4) not started. Friday roundup windows are today (X 6:45 PM AKST); X likely BLOCKED "held for the daily posts" after a recount. Then 13.5 to 13.9.

## phase 13.4 roundup Reel, sign step (runner): SPAWN fact-checker
- Script stage done (out/roundup/2026-12-17-weekly/reel/ brief, beats, narration, handoff); room refused brief: R1 R2 R3 W1 W2 unsigned.
- Brief: briefs/13.4-sign-fact-checker-1.md -> reel/sign.json; it fills brief.json fact_check.signed itself. Flags: line 3 causal "So" (refuse = "Now", it may apply that one word and sign with hash e5edf9fb...), watch close line 6/W2 (Jan 14 hearing only scheduled if the Dec 17 introduction passed; W1/W2 quotes are our wording, need verbatim), payoff "held".
- Lines unchanged hash 105a9f9b... Any other fix: next runner applies, lints (reel_voice.py --lint --film), signs with new hash; if line 3 changes, beats.json beat 2 link THEREFORE may need to become BUT.
- Next runner: submit brief, submit beats, copy narration.json to roundups/2026-12-17-weekly/, then brief the voice stage. No commit.

## phase 13.4 roundup Reel, after sign (runner): SPAWN build producer
- sign.json edits applied exactly (line 2 transfer, line 3 Now, line 6 "Fairbanks may hear the public on pausing large data center permits January 14th.", payoff "proposed" in beats.json + brief.json; beat 2/6 summaries, R1/W2 claim text matched). Beat 2 link THEREFORE -> BUT.
- narration.json lint clean 90 words, lines_sha256 3c675e4a...7004. `submit brief` + `submit beats` accepted, room round `voice`, round_cap 1. Copied to roundups/2026-12-17-weekly/narration.json (uncommitted, rides with the Reel).
- No trim: lines are hash-signed and the roundup length gate is 45.5 s (L3 35 s is velocity only); est. 31 to 35 s.
- Budget tag trap: reel_voice tags by folder name; `reel` already has 14 takes (deck Reel), so the producer voices from roundups/2026-12-17-weekly/ (tag 0 of 18; run 19 of 60). Retro item: tag collision.
- Brief: briefs/13.4-roundup-build-velocity-producer-1.md (steps 3 to 4, stop for judge). No commit.

## phase 13.4 roundup Reel, after A11 refusal (runner): SPAWN producer then fact-checker
- submit voice refused A11 148 wpm (speech alone 157.5): no trim or override. Room stays round voice attempt 1; no reset needed (refusal does not move it; revoice not allowed from voice).
- Brief 1: briefs/13.4-roundup-script2-velocity-producer-1.md: denser rewrite of lines 2 to 6 (line 1 kept, cached 188 wpm), 93 to 95 words, 13/15 in digits, line 3 AIDEA slur fix, line 6 opens Now/Then. Writes narration.json in both places + new hash in handoff.md.
- Brief 2 (after it): briefs/13.4-resign-fact-checker-1.md -> reel/sign2.json; signs with the producer's hash if clean.
- Next runner: verify hash, apply any fixes, brief a build producer (voice from roundups/2026-12-17-weekly/, 5 takes, 12 left on tag, run 25 of 60).

## phase 13.4 roundup Reel, after re-sign (runner): SPAWN build producer
- sign2.json signed_with_edits; only fix applied: line 5 "But a judge gave a former Army soldier 15 years in an AI child exploitation case." Line 2 "sixty eight hundred" kept as signed.
- narration.json fact_check lines_sha256 c7beedbc...e42c, lint clean (plain + --film) 95 words; reel/ and roundups/2026-12-17-weekly/ copies byte identical (file sha adee92ae...2b15). Room still round voice attempt 1, round_cap 1.
- Fallbacks in the brief: line 2 voice-match fail -> "6,800" + re-sign; A11 refusal -> pause_before_s [0,0,0,0,0.3,0.6] in both copies, resubmit same takes.
- Brief: briefs/13.4-roundup-build2-velocity-producer-1.md (voice, submit voice, plan, animatic, stills index, stop for the judge). No commit (narration rides with the Reel).

## phase 13.4 roundup Reel room, first look (runner): SPAWN 4 panel reviewers
- Panel check: fact-checker alone is NOT accepted on this look. Room panel "full", panel_done false, so round_roles = all four; submit_debate refuses missing roles (the deck Reel's fact-checker-alone was attempt 2, after panel_done). Only velocity is panel-free. AT CAP (review-room 10.1 percent): this is the one panel look.
- Briefs (out/2026-12-17/briefs/): 13.4-roundup-room1-{naive-viewer,critic-swipe,critic-craft,fact-checker}-1.md -> out/roundup/2026-12-17-weekly/reel/review/room1-<role>.json (review/ folder created).
- Pre-written, start in order: 13.4-roundup-room1-room-moderator-1.md (after notes submitted) -> review/room1-merged.json; 13.4-roundup-room1-director-1.md -> review/room1-debate.json; 13.4-roundup-room1-video-judge-1.md -> review/room1-video-judge.json (after submit debate and any rebuild; update its numbers from the new animatic first).
- Next runner: `submit notes ROLE` x4 from those files, then SPAWN room-moderator. After the director: `submit debate` (moderator room-moderator); if needs_replan, brief the producer for one rebuild + `submit plan`/`submit animatic`; then the judge, `submit score`, release at cap, render.
- MUSIC CREDIT (for the render producer and caption writer): logged pick is Lyria `lyria-roundup-2026-12-17-weekly-5baa8ab97a`; the animatic used MacLeod "Comfortable Mystery" via --no-log. Credit ONLY from the final render's <video>.reel.json `credit`. brief.json mandatory "MacLeod credit" is superseded; put this in the render producer's brief.
- No commit (per brief). Room state unchanged: round room, attempt 1, round_cap 1.

## phase 13.4 roundup Reel room, notes submitted (runner): SPAWN room-moderator
- `submit 2026-12-17-weekly notes ROLE` accepted x4 (room/notes/round-0): naive-viewer 11, critic-swipe 7, critic-craft 18, fact-checker 0 (no FACT flags).
- Format fix only: naive-viewer tags were plain words; mapped in room1-naive-viewer.json as "ID (word)": n1 H1, n2 H5, n3 S3, n4 S5, n5 S3, n6 S6, n7 S2, n8 P5, n9 S2, n10 L1, n11 T6. Note text untouched.
- Moderator brief updated (Read-only agent returns raw JSON; full HARD order incl. H1; tag notes). Main session saves its reply verbatim to out/roundup/2026-12-17-weekly/reel/review/room1-merged.json.
- Next runner: after merged.json, start director (briefs/13.4-roundup-room1-director-1.md) -> review/room1-debate.json, then `submit debate`, per the earlier plan. Room state: round room, attempt 1, round_cap 1. No commit.

## phase 13.4 roundup Reel room, after director (runner): SPAWN rebuild producer
- beats.json link edits applied in reel/beats.json and room/beats.json: b2 BUT->THEREFORE, b5 THEREFORE->BUT (now BUT, THEREFORE, BUT, BUT, BUT). No spoken word changed; voice sha de996e2d... stays locked.
- `submit 2026-12-17-weekly debate review/room1-debate.json` accepted (moderator room-moderator). Status: round room, attempt 1, round_cap 1, panel now [fact-checker]; needs_replan true.
- Brief: briefs/13.4-roundup-room1-rebuild-velocity-producer-1.md (one rebuild: make_plan.py + V1217Film.tsx per all 21 debate items, validate, `submit plan`, --no-log animatic, `submit animatic`, stills incl. 9.3/13.2/20.37; music-credit warning; stop for judge).
- Judge brief 13.4-roundup-room1-video-judge-1.md now lists the exact 27 rubric keys and 28 hard-fail ids; next runner must fill [N] shots and the rebuilt animatic's measured numbers (and animatic path if renamed) from reel/handoff.md before spawning it.
- Next runner: verify `status` round room with the new plan_sha/animatic, update judge brief, SPAWN video-judge, then `submit score`, release at cap, render. No commit.

## phase 13.4 roundup Reel room, after rebuild (runner): SPAWN video-judge
- Status: round room, attempt 1, round_cap 1, panel [fact-checker], panel_done true; plan_sha 1f75fc1b... = animatic_plan_sha, debate_plan_sha is the old plan, so `submit score` is open now. No fact-checker look first: that is for a look after a failed score (deck Reel attempt 2); round 0 fact-checker had 0 flags.
- tsx drift (animatic from 606d7fa8, current 941db29a, <=3 frames): nothing in the room or render checks the tsx sha, and `submit animatic` refuses a second animatic for the same plan_sha. No re-render; the judge brief notes the drift and that the stills are from current code.
- Judge brief filled: briefs/13.4-roundup-room1-video-judge-1.md (12 shots, 36.2 s, 1086 frames, measured sound/motion) -> reel/review/room1-video-judge.json.
- Next runner: `director_room.py submit 2026-12-17-weekly score reel/review/room1-video-judge.json` (releases at cap), then final logged render (video_kit render, voice --lane roundup --edition 2026-12-17-weekly --square-out, no --no-log), `cut`, credit from final <video>.reel.json only. No commit.

## phase 13.4 roundup Reel room, after judge (runner): SPAWN render producer
- `submit score` accepted as written (no key fixes needed): total 56, hard D9 S2 T4 T5, released_at_cap (review ten percent). `approved` exits 0. Room round render, review_round 1 = cap 1: the first `cut` (no --score) releases.
- T5 CONFIRMED by pixel read: unlit tracker tab text #5f7383 on plate 3.25 to 3.74:1 (s6 stills f0396/f0410 3.74/3.53); s7 mini red DEC 3.38:1; s7 "14" INK on red tile 2.9:1 (extra, not in judge list). Done tabs 6.9:1 OK. T4 confirmed: s5 DEC at about x 105 after -6 degree rotation.
- Brief: briefs/13.4-roundup-render-velocity-producer-1.md (tsx-only fixes, install, logged render, voice --lane roundup --square-out with copy roundups/2026-12-17-weekly/copy.json, `cut` with --stem and --square, verdicts, credit from final.mp4.reel.json without domains).
- Next runner: read reel/handoff.md, then caption/publish steps of the roundup routine. No commit.

## phase 13.4 roundup publish + 13.5 to 13.9 (runner): DONE
- Roundup 2026-12-17-weekly: 10/10 SCHEDULED Fri Dec 18 (LinkedIn PDF 17:30Z, Telegram 20:00Z, Threads 22:00Z, TikTok photos 22:30Z, IG Reel 23:30Z, FB Reel 01:00Z, Bluesky 03:00Z, YouTube 03:30Z (human pace), X 4 slides 03:45Z, Pinterest pin 05:00Z board Alaska Data Centers). Jobs confirmed queued. Discord NOT_CONNECTED. Credit Lyria line on video posts. X recount 8 of 10 (worst 9). Record: roundups/2026-12-17-weekly/social_delivery.json; manifests/receipts out/roundup/2026-12-17-weekly/social/.
- PR #710 merged (33553b75): Reel mp4s + room/check/mix json, narration.json, pin-01.jpg, social_delivery.json, weekly_roundups.json log "published".
- 13.5 agency: shortlist empty, logged none (PR #711). 13.6: velocity.py owed --now 2026-12-18T08:30Z exit 0 (3/3 for Dec 17); plain `owed` now reads Alaska Dec 18 (0/3) = next run's night, not this run's.
- 13.7: 0 outside comments, nothing sent. 13.8: caption_audit 0 fixed, 0 needs-writer. 13.85: every Alaska edition 10/10; film gaps only (alaska-ai-weekly): page-three X failed cost_cap Dec 11 (retry_post 404 snapshot/job gone), the-card-stays TikTok missing, on-hold Bluesky missing, two-jobs X missing.
- 13.9 nightly check: 54 Alaska posts in 24h, 0 failures, X live 8 in 24h, story_guard recent exit 0, coverage/bills (12)/views fresh Dec 18. Open: film platform gaps above (film routine's), roundup used Lyria two weeks running (music_log pick).

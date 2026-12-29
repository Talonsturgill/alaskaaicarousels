# Automation retro, 2026-12-28 (No.147)

DRAFT written before Phase 8 closed (owner, December 29th: "Hustle up and ship"). The pixel
rounds, flow review, score and deck Reel sections below are owed and get filled in by the
Phase 12 runner before the merge. Everything above that line is final.

## Weekly pass

`machine_due.py --date 2026-12-28` exit 1: weekly machine pass not due (last pass 2026-12-27,
due at 7 days), 167 items queued before tonight, 0 repeat offenders. Steps 2 to 4 don't run
tonight. Tonight queues 5 new items in knowledge/MACHINE_QUEUE.md (listed at the foot).

## Standing repeat offender (trend_check --window 10)

Top of the window is Artwork craft and genuine detail, weakest 3 of 10 (mean 7.44), worked
2026-12-27. The STALE one is Legibility and platform fitness, weakest 2 of 10 (mean 7.38),
worked never, and plan.md named it as tonight's standing weakness. DEFERRED to the weekly pass,
said plainly: nothing in tonight's run changes machinery for it, and the cheapest bounded work
is a qa probe for the two most frequent shipping warns (busy art under text 5 runs, outside
safe zone 3 runs), which needs the week's machine_qa files the digest reads. It gets tackled
when the weekly pass runs (due by January 3rd) or earlier if a queue item reaches repeat 2.

## Deviations, phase by phase, with evidence

1. Phase 2, zero-lead night. Six scouts: 3 FULL, 3 EMPTY_DECLARED, 0 lead-eligible inside the
   December 23rd cutoff. freshness_gate scouts FAIL exit 1 ("no lead can pass"), correctly, and
   no scout was THIN so no re-brief was owed. The runner's fallback sweep (10 WebFetch) found the
   lead in the docket queue instead: DMV Knowledge Testing ITB Amendment One.
2. Phase 3 and 4, a repeat called NOT COVERED. The fallback runner called the DMV item NOT
   COVERED, but velocity edition 2026-12-25-velocity-1 told Amendment One on all 10 platforms on
   December 26th. coverage.py does not read ledger/velocity.json, so the lane's own record was
   invisible to the check. Caught by hand in Phase 4. Queued.
3. Phase 4, story_guard matched the December 26th DMV post on only 3 of 10 platforms. The
   other 7 posts of the same edition did not register as the same story, so the guard would have
   cleared a repeat on those platforms. Queued.
4. Phase 4, NO LEAD proposed, then overturned. A runner wrote NO_DECK.md with a "fourth fresh
   story" revocation condition that no runbook rule contains. The main session ruled the deck is
   the deliverable (NON-NEGOTIABLE 8) and took the DOE bulk-power rule (FR Doc 2026-26453, from
   velocity sweep 3) as the deck lead. NO_DECK.md was deleted by script. The deviation is a
   runner inventing a gate; the rule text was right.
5. Phase 4 reopened twice. RHTP Year 2 fall awards (state workbook, notices December 22nd) was
   rejected by freshness_gate at 6 days, correctly, and logged in rhtp_candidate_checked.json.
6. Phase 4.6, velocity owes 3 with no fresh story. Two sweeps and a widening sweep found one
   story, and it went to the deck. The fallback ladder has no CAUSES entry for "no fresh story
   anywhere", so rule 7 ("three every night") and "never pad with a stale story" conflict with no
   written tie-break. The main session holds the decision; a late sweep after the December 29th
   Federal Register posting is planned. Queued as a runbook gap.
7. Phase 3.6, fixed in-run: scripts/gaswatch_pagecheck.py compared against the UTC date, so it
   went red every Alaska evening. It now uses the Alaska date (commit 7d9175698). Sign-off PASS
   371 pages, 18 checks.
8. Phase 3.6, upstream blocker. cron_health FAIL and gaswatch_health FAIL on gaswatch.yml
   (run 52433654621): CINGSA's dashboard still posts 12/27/2026 16:00 and prints the injection
   Available Capacity cell as "0]". The collector refuses the value, which is right. Incidents
   written with blocker upstream. Re-run at 2026-12-29T09:04Z with the same result and the same
   two failing checks; audit_checked_utc refreshed in both incident files from that re-run.
   gate_status shows WARN on gas_watch_live and cron_health, as designed. The scheduled
   04:40Z and 07:20Z gaswatch.yml runs had not fired by 09:04Z (GitHub schedule drift; last
   run 02:30Z).
9. Phase 6, caption critic returned "neither". Both first candidates echoed recent decks (A the
   December 16th DEFINITION SUBVERSION and FORK, B the December 17th MAP MOVE). The one allowed
   rerun (THE ABSURD DETAIL / ZOOM / NEW: THE TEST CASE) won, with two showrunner truth fixes.
   The room worked as designed; the anti-template check could run on the directors' side first.
10. Phase 6, deck Reel fact check credited the wrong checker. The producer's room/brief.json
    named the Phase 3 fact-checker, who never saw it. A new checker signed brief.json (3 fixes)
    and the lines; then the lead rewrote the narration shorter and a third checker signed it
    (deck_reel_script_sign_2.json). Two sign-off rounds where one was planned. Queued.
11. Phase 6, claim text drifted from its quote. C95's `claim` said "covered associated article"
    while its quote says "associated article", preamble only, conditional. The lead corrected the
    claim text and claims_check reran PASS. claims_check compares ids and sources, not claim
    wording against quote wording.
12. Phase 7, geo_check and line-end labels. Bare gazetteer names on a non-plan view read as
    undeclared map labels, so the build labels the Intertie ends WILLOW END and HEALY END. It is a
    workaround that changes reader-facing copy to satisfy a check. Queued.
13. Phase 7, new shared module assets/js/akrailbelt.js is untracked until the ship commit. If
    the ship commit misses it, every slide that loads it breaks on main. ship plan carries it.
14. Phase 8, open gate FAILs carried into the pixel round: aggregate (aggregates.json missing,
    7 assertions) and plan_drift (C90 printed on slide 09 in copy.json but absent from the
    storyboard claims index). Owed after the last re-render.
15. Owner live direction, December 29th: one art fix round, one flow review, one score, ship at
    the gates. Gates are not skipped. This is ladder rung (c) if review rounds are cut, and the
    email says so.

## Owed after Phase 8 to 10 (fill in before the merge)

- Pixel rounds run, defects fixed, and anything a later gate or the scorer caught.
- Flow review result and whether runs/2026-12-28/reviews/flow_review.json shipped.
- Score, weakest criterion, ship_gate result, and craft cycle owed if art is under 8.5.
- Deck Reel: rounds, Gemini takes billed, sound_check and motion_check results.
- Velocity: how many of the 3 shipped and on which rung.

## Queued tonight in knowledge/MACHINE_QUEUE.md

- coverage.py does not read ledger/velocity.json (deviation 2).
- story_guard matched a 10-platform velocity edition on 3 platforms (deviation 3).
- velocity ladder has no rung or CAUSES entry for a night with no fresh story (deviation 6).
- deck Reel brief.json fact_check credits a checker who never read it (deviation 10).
- geo_check forces line-end labels off gazetteer names on non-plan views (deviation 12).

No upgrades tonight (weekly pass not due).

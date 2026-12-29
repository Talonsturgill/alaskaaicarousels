# Ship plan, 2026-12-28 (No.147), exact order

Repo /home/user/alaskaaicarousels, run branch `tsturg/amazing-newton-ybgeoi` (the session's
branch, as No.146 shipped from tsturg/amazing-newton-rrakdm; the runbook's claude/carousel-<date>
name is not used). Every command runs from the repo root. D=2026-12-28.

Already done (pre-ship runner, 2026-12-29 about 09:10Z):
- origin/main (eee96d2a3, 9a95e4a82) merged in and pushed (67811283c); MACHINE_QUEUE five items
  committed and pushed (3407b2131).
- cron_health and gaswatch_health re-run at 09:04Z (FAIL, same upstream CINGSA cause); both
  incident files carry the new audit_checked_utc and an attempts line. gate_status shows WARN on
  both rows. If ship lands after about 2026-12-30T21:00Z (36 h), re-run both and refresh again.
- copy.json has editor_notes_for_email (7 sentences); caption_check --copy PASS re-run after it.
- Drafted: automation_retro.md (owed sections at the foot), pr_body.md (placeholders in <>),
  captions_ledger_entry.json, ship_stage.py (step 1 copy, frames only, no deletes).

## 0. Preconditions (art, flow, score, Reel; not this plan's work)

    python3 scripts/copy_sync_check.py --copy out/2026-12-28/copy.json --render-report out/2026-12-28/render/render_report.json
    python3 scripts/gate_status.py --run-dir out/2026-12-28 --sync out/2026-12-28/storyboard.md
    python3 scripts/ship_gate.py --run-dir out/2026-12-28

ship_gate must exit 0 (score cleared) before step 1. aggregate and plan_drift rows must be PASS.
If art or copy changed after 09:10Z, re-run the caption gate LAST:

    python3 scripts/caption_check.py out/2026-12-28/caption.txt --ledger ledger/captions.json --deck-summary "DOE's definition with Alaska in gold, AEA's 138 kV Intertie, the August 26th date test, the SI fork, an in and out list and a calendar fill the deck in that order." --copy out/2026-12-28/copy.json

## Phase 11

1. Copy artifacts (refuses if a source is missing or WebP already exists):

       python3 out/2026-12-28/ship_stage.py

1a. `python3 scripts/ship_images.py --run 2026-12-28` then, on OK,
    `python3 scripts/ship_images.py --run 2026-12-28 --drop-png`
1b. `python3 scripts/shrink_pdfs.py --run 2026-12-28` (a decline is a correct outcome)
2. Build date: read main's stamp first, never build earlier than it.

       git fetch origin main && git show origin/main:docs/index.html | grep -o 'UPDATED [0-9-]*'

   B = the later of that stamp and the Anchorage date now (2026-12-29 after AK midnight).

       python3 scripts/site_build.py --date <B>

2a. `python3 scripts/parsers_check.py`
2b. `python3 scripts/scanner_sync_check.py` (exit 1 or 2 is a FAIL)
2c. `python3 scripts/docket_dates_check.py`
2d. `python3 scripts/seo_check.py docs` (WARNs go in the retro)
2e. `python3 scripts/site_fresh_check.py --date <B>` LAST of the site steps
3. `python3 scripts/docket_alerts.py --date 2026-12-28` (Telegram line in the report; reconcile
   ACCEPTED or UNKNOWN with `upload_post_rest.py state --edition-id 2026-12-28-alert`)
3a. `python3 scripts/prune_runs.py --days 30 --apply`
4. Ledgers: append topics.json and artwork.json entries (full schemas, beats from
   candidates.json), 1 to 3 instincts in instincts.json, then

       python3 scripts/topics_beats_check.py --date 2026-12-28

   Captions ledger (Phase 6 step 6, same commit as the artifacts):

       python3 -c "import json;p='ledger/captions.json';d=json.load(open(p));e=json.load(open('out/2026-12-28/captions_ledger_entry.json'));assert all(x.get('run_date')!='2026-12-28' for x in d['entries']);d['entries'].append(e);json.dump(d,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')"

   (indent 2 round-trips the file byte for byte, checked 2026-12-29; the diff is one entry.)
   FIELD_NOTES retro bullets; TECHNIQUE_LIBRARY dated note for assets/js/akrailbelt.js.
5. Completion gate:

       python3 scripts/copy_sync_check.py --copy out/2026-12-28/copy.json --render-report out/2026-12-28/render/render_report.json
       python3 scripts/gate_status.py --run-dir out/2026-12-28 --require
       python3 scripts/gate_status.py --run-dir out/2026-12-28 --verify-pasted out/2026-12-28/storyboard.md
       python3 scripts/ledger_guard.py

6. Commit and push (includes the untracked assets/js/akrailbelt.js, or slides break on main):

       git add runs/2026-12-28 ledger docs knowledge assets/js/akrailbelt.js
       git status --short
       git commit -m "Run 2026-12-28 (No.147): <score>, Phase 11 artifacts, site rebuilt at <B>, ledgers, field notes"
       git push origin tsturg/amazing-newton-ybgeoi   (retry 2s/4s/8s/16s)

7. Open the PR ready (fill pr_body.md placeholders first). GraphQL is blocked here, use REST:

       gh api repos/Talonsturgill/alaskaaicarousels/pulls -f title='Carousel No.147 (2026-12-28): <deck title>' -f head='tsturg/amazing-newton-ybgeoi' -f base='main' -F body=@out/2026-12-28/pr_body.md

## Phase 12

1. Finish out/2026-12-28/automation_retro.md (the "Owed" section); queue anything new in
   knowledge/MACHINE_QUEUE.md (raise repeat counts, never duplicate). Weekly pass not due:
   `python3 scripts/machine_due.py --date 2026-12-28` exit 1, so steps 2 to 4 don't run.
4b. `python3 scripts/run_cost.py report --run-id 2026-12-28`, commit `runs/2026-12-28/cost.json`
    as `cost(2026-12-28): ...`, push.
5. One blocking CI wait on the PR head, then `python3 scripts/ledger_guard.py`, then merge:

       gh run list --branch tsturg/amazing-newton-ybgeoi --limit 8 --json databaseId,name,headSha,status
       gh run watch <id> --exit-status        (one blocking wait per run id on the PR head sha;
                                               `gh pr checks` uses GraphQL, blocked here)
       gh api -X PUT repos/Talonsturgill/alaskaaicarousels/pulls/<PR>/merge -f merge_method=merge

6. WebFetch two spot URLs on main (a .webp slide and carousel.pdf):
   https://raw.githubusercontent.com/Talonsturgill/alaskaaicarousels/main/runs/2026-12-28/slide-01.webp
   https://raw.githubusercontent.com/Talonsturgill/alaskaaicarousels/main/runs/2026-12-28/carousel.pdf

## Phase 13

    python3 scripts/gmail_draft.py --run-dir out/2026-12-28 --run-date 2026-12-28 --carousel-no 147 --raw-base https://raw.githubusercontent.com/Talonsturgill/alaskaaicarousels/main --branch tsturg/amazing-newton-ybgeoi --preview-mode remote --payload-out out/2026-12-28/gmail_payload.json

Read html_body: the sign-off table names verdicts (SITE SIGN-OFF PASS, GAS WATCH WARN with the
upstream reason, cron WARN), editor notes render as bullets, view scorecard block present.
create_draft with to=docket@alaskaaihq.com, subject and html_body verbatim. Save the id to
runs/2026-12-28/gmail_draft_id.txt (the one small direct commit to main).

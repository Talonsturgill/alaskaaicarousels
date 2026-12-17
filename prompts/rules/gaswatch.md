# Cook Inlet Gas Watch hard rules and the scheduled-job maintenance procedure

Moved verbatim from `CLAUDE.md` on December 17th, 2026, so that each agent loads only the
rules its work needs. `CLAUDE.md` keeps the house law and a one-line index of every rule
here. Every rule below binds exactly as it did there.

## Cook Inlet Gas Watch (hard rules)

A daily numeric record of Southcentral Alaska's gas position, published as
open data beside the docket. The docket tracks discrete decisions on a scale
of months; the Gas Watch tracks the physical system on a scale of days. They
are siblings, not parent and child. These rules do not bend:

- It NEVER publishes a safety verdict. Not a shortfall prediction, not an
  all clear, not a blackout call. A compressor failure or a sanded well can
  produce curtailment on a day the numbers looked survivable, so a published
  verdict would be a credibility loss the data cannot carry. It publishes
  measured storage, modeled demand, the derived residual, and the size of
  what is not public.
- Gas watch records NEVER go into `ledger/docket.json`. The docket schema is
  decision-centric and a time series does not fit it. Forcing it breaks the
  docket item count and the version policy.
- It NEVER reuses `ledger/alerts.json`, `scripts/docket_alerts.py`, or the
  docket's Buttondown tag. That list carries its own narrow written promise.
- A failed fetch writes an explicit unverified record and carries NO number
  forward from yesterday.
- The daily carousel routine checks the LIVE page, JSON, source and cron in
  Phase 3.6, even if the deck fails. It fixes presentation directly. Collector
  repairs use the separate maintenance procedure below; editorial work never
  hand-edits measurements or the model. An upstream outage does not block a
  deck, but skipping the live audit or leaving a failure undiagnosed does.
- Its accuracy claims are CHECKED, not asserted. The demand model is compared
  monthly against observed EIA deliveries, and the published data includes the gap.
  Nothing on that page trains or learns on its own, and saying otherwise is a
  hard fail in scripts/gaswatch_build.py.

The collector runs on `.github/workflows/gaswatch.yml`, not as a routine
phase, and this is deliberate. The delivery policy below says a failed run
does not merge, which is right for editorial output and wrong for a time
series: a carousel run failing its gates on a Tuesday would cost Tuesday's
storage reading permanently, and CINGSA keeps no archive to backfill from.
A missed day is the one irreversible failure this project has.

The owner requested a chart-only history on September 16th: no daily number
table, "The model, in full", "Fitted to what Alaska burned", or "What is not
reported daily" sections. Keep the interactive chart and linked raw data;
the daily checks must not restore those removed sections.

### Daily autonomous scheduled-job maintenance (owner, September 18th)

Every daily run checks ALL scheduled workflows in this repository, even if
the deck fails or this is an ALREADY_SHIPPED re-fire. Start Phase 3.6 with
`python3 scripts/cron_health.py --output out/<date>/cron_health.json`.
It fetches current main, discovers every workflow with a schedule, checks
enablement, missed runs, the latest real collection/dispatch, individual job
steps, Pages, public Gas Watch bytes and power figures, the docket queue and
weather history. PR/push test-only success is not evidence of collection.
Daily, weekly and monthly jobs keep their existing schedules; the AI checks
their health daily. New scheduled workflows enter the inventory automatically.
An eight-hour dispatch grace accommodates observed GitHub delays; a job stuck
for two hours still fails. A failed completed job is reported immediately.
New or changed schedules are expected only after they reach main; a manual
production run validates them while waiting for their first scheduled occurrence.

From September 19th, `gate_status.py --require` requires a complete audit
less than 24 hours old. Never skip it, omit a failing workflow, or mark a
failure resolved because a retry merely started. Read failed job logs, fix
the cause, await the production rerun and deployment, then repeat the audit.
Fixable failures must be resolved in this run, not left for the owner to find.

The Gas Watch still gets its deeper source and numeric audit:

Run `python3 scripts/gaswatch_health.py --output out/<date>/gaswatch_health.json`
in every daily routine, and again after a repair/deployment. The live audit checks
calendar coverage, numeric provenance, weather true-ups, source freshness,
visible page output and GitHub Actions. `gate_status.py --require` requires this
evidence for runs dated September 16th onward. A local build is not live proof.

If it fails, investigate the named cause in that run. Fix stale presentation,
rerun transient collection/deployment failures, and verify the live result.
For a defect in ANY of this repo's scheduled collectors or workflows, create
an isolated maintenance branch from current main, add a focused regression
check, run the relevant gates, open a ready PR and merge under the delivery
policy above (CI green). Run the owning production
workflow on main and verify its actual data, Pages where applicable, and both
audits. This is a narrow exception to the editorial collector ban.
Do not alter model coefficients, hand-type storage values, rewrite ledger lines,
change schedules or credentials, send messages, or edit sibling repositories.
Keep protected data out of maintenance PRs: let the owning production workflow
write it with its existing guards, including any already-authorized model refit.
Do not bypass `ledger_guard.py`. Maintenance repairs ship even if the deck fails.

Source measurements that were never published stay unavailable. Announced
maintenance is a disclosed warning only inside its parsed date window; verify
the cron still runs and its snapshots are archived. Unexpected source failures
must not be painted green. If upstream service, GitHub service or credentials
actually prevent repair, retain the failed audit and write
`out/<date>/gaswatch_incident.json` with `blocker` (`upstream`, `github`, or
`credentials`), `reason`, nonempty `attempts` and `evidence_urls`. Include the
unresolved cause prominently in the existing Gmail DRAFT and completion report.
The gate then shows WARN, not PASS, while the deck can ship. Resume the check on
the next daily run. Never defer a fixable problem just because it is outside
the article's subject.

For other cron failures that genuinely remain blocked after repair attempts,
keep the failed audit and write `out/<date>/cron_incidents.json`, a JSON array.
Each entry names `check_ids` from the current audit, its exact
`audit_checked_utc`, `blocker` (`upstream`, `github`, or `credentials`), a nonempty
string `reason`, and nonempty string arrays `check_ids`, `attempts` and
`evidence_urls` (HTTP(S) URLs). Every failing check needs its own
applicable evidence; a blanket incident cannot excuse unrelated failures.
The gate remains WARN and the existing Gmail DRAFT/completion report names the
unresolved cause. Retry it on the next daily run. No extra messages are sent.

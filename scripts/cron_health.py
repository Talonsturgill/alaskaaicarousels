#!/usr/bin/env python3
"""Daily read-only supervision of every scheduled workflow on production main.

Run after bootstrap: python3 scripts/cron_health.py --output out/<date>/cron_health.json
Reads GitHub runs AND job steps, then checks public output against a fresh main
snapshot. It never dispatches, edits data, or treats a green PR as collection.
Exit 2 requires the AI routine to diagnose, repair, and repeat this audit.
"""
import argparse
import html
import json
import os
import re
import signal
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen

import yaml  # already installed by the daily routine's bootstrap

REPO = Path(__file__).resolve().parents[1]
REPOSITORY = "Talonsturgill/alaskaaicarousels"
SITE = "https://alaskaaihq.com"
GRACE = timedelta(hours=8)  # GitHub has delayed the weekly job over six hours.
MAX_RUNNING = timedelta(hours=2)
KINDS = ("enabled", "schedule", "completion", "steps")
OUTPUT_IDS = {"pages:enabled", "pages:completion", "pages:steps", "pages:revision",
              "live:gas-watch/", "live:gas-watch.json", "output:power",
              "output:power-utility", "output:docket-watch", "output:bill-tracker",
              "output:weather", "output:gas-model"}


def stamp(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp has no timezone")
    return parsed


def iso(value):
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def git(*args, timeout=120):
    """check_output for git, bounded, with the whole process group stopped on a
    timeout: SIGTERM first, so git runs its own lockfile cleanup, then SIGKILL.
    subprocess's own timeout SIGKILLs the top git only, which can't clean up,
    and leaves its remote-https and index-pack children running (2026-11-17)."""
    proc = subprocess.Popen(["git", *args], cwd=REPO, stdout=subprocess.PIPE,
                            start_new_session=True)
    try:
        out, _ = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        _stop_group(proc)
        raise
    if proc.returncode:
        raise subprocess.CalledProcessError(proc.returncode, ["git", *args], out)
    return out


def _group_alive(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except (ProcessLookupError, PermissionError):
        return False


def _stop_group(proc, grace=10):
    """Stop git's whole process group. SIGTERM first so git can remove its own
    lock, then SIGKILL anything still in the group after the grace period. The
    parent exiting is not the group exiting: a helper that ignores SIGTERM can
    outlive it and hold the lock (Codex, PR #503)."""
    pgid = proc.pid
    try:
        os.killpg(pgid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        pass
    deadline = time.monotonic() + grace
    try:
        proc.wait(timeout=grace)
    except subprocess.TimeoutExpired:
        pass
    while _group_alive(pgid) and time.monotonic() < deadline:
        time.sleep(0.1)
    if _group_alive(pgid):
        try:
            os.killpg(pgid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    try:
        proc.communicate(timeout=5)
    except Exception:
        pass


def scheduled_crons(contents):
    data = yaml.load(contents, Loader=yaml.BaseLoader)
    triggers = data.get("on", {})
    schedules = triggers.get("schedule", []) if isinstance(triggers, dict) else []
    if any(set(s) != {"cron"} for s in schedules):
        raise ValueError("Review unsupported schedule options")
    return sorted(s["cron"] for s in schedules)


def inventory(ref=None):
    """Read every schedule, including jobs added after this checker ships."""
    if ref:
        files = git("ls-tree", "-r", "--name-only", ref, ".github/workflows").decode().splitlines()
        read = lambda p: git("show", f"{ref}:{p}").decode()
    else:
        files = [str(p.relative_to(REPO)) for p in (REPO / ".github/workflows").glob("*")]
        read = lambda p: (REPO / p).read_text()
    found = {}
    for path in sorted(files):
        if not path.endswith((".yml", ".yaml")):
            continue
        crons = scheduled_crons(read(path))
        if crons:
            found[Path(path).name] = crons
    if not found:
        raise ValueError("No scheduled workflows found; the inventory is incomplete")
    return found


def schedule_activated(name, crons, ref):
    """Find when this schedule reached main, ignoring unrelated workflow edits."""
    path = ".github/workflows/" + name
    history = git("log", "--first-parent", "--format=%H%x09%cI", ref, "--", path).decode().splitlines()
    activated = None
    for line in history:
        sha, committed = line.split("\t")
        # A previous deletion ends the current incarnation of this workflow.
        if not git("ls-tree", "--name-only", sha, "--", path).strip():
            break
        if scheduled_crons(git("show", f"{sha}:{path}").decode()) != sorted(crons):
            break
        activated = stamp(committed)
    if activated is None:
        raise ValueError(f"Cannot establish when {name}'s schedule became active")
    return activated


def field_values(field, low, high):
    """GitHub's numeric POSIX cron fields. Unknown syntax fails visibly."""
    values = set()
    for part in field.split(","):
        base, sep, step = part.partition("/")
        step = int(step) if sep else 1
        if step <= 0:
            raise ValueError("cron step must be positive")
        if base == "*":
            start, end = low, high
        elif "-" in base:
            start, end = map(int, base.split("-"))
        else:
            start = int(base)
            end = high if sep else start
        if not low <= start <= end <= high:
            raise ValueError(f"unsupported cron field {field}")
        values.update(range(start, end + 1, step))
    return values


def last_due(crons, cutoff):
    """Most recent scheduled occurrence older than the dispatch grace window."""
    candidates = []
    for cron in crons:
        fields = cron.split()
        if len(fields) != 5:
            raise ValueError(f"unsupported cron {cron}")
        minutes, hours, dom, months, dow = [field_values(f, *bounds) for f, bounds in
            zip(fields, [(0, 59), (0, 23), (1, 31), (1, 12), (0, 7)])]
        dow = {d % 7 for d in dow}
        for offset in range(366 * 5):  # includes leap-day schedules
            day = cutoff - timedelta(days=offset)
            md, wd = day.day in dom, (day.weekday() + 1) % 7 in dow
            # POSIX: restricted day-of-month and weekday are alternatives.
            matches = (md or wd) if fields[2] != "*" and fields[4] != "*" else md and wd
            if day.month not in months or not matches:
                continue
            times = [day.replace(hour=h, minute=m, second=0, microsecond=0)
                     for h in hours for m in minutes]
            eligible = [t for t in times if t <= cutoff]
            if eligible:
                candidates.append(max(eligible))
                break
        else:
            raise ValueError(f"no occurrence found for {cron}")
    return max(candidates)


def row(check_id, ok, detail, url="", warning=False):
    return {"id": check_id, "status": "PASS" if ok else "WARN" if warning else "FAIL",
            "detail": detail, "evidence_url": url}


def production(runs, events):
    return sorted((r for r in runs if r.get("head_branch") == "main" and r.get("event") in events),
                  key=lambda r: (r["created_at"], r.get("run_attempt", 1)), reverse=True)


def completed_run(runs):
    # Skipped PR-triggered Pages workflows are not deployments.
    return next((r for r in runs if r["status"] == "completed" and r.get("conclusion") != "skipped"), None)


def completion_rows(prefix, runs, jobs, now, due=None):
    complete = completed_run(runs)
    latest = runs[0] if runs else None
    overdue = any(r["status"] != "completed" and now - stamp(r["created_at"]) > MAX_RUNNING for r in runs)
    current = bool(complete) and (due is None or stamp(complete["created_at"]) >= due)
    passed = current and complete.get("conclusion") == "success" and not overdue
    url = complete.get("html_url", "") if complete else ""
    detail = f"{complete['conclusion']} at {complete['created_at']}" if complete else "no completed production run"
    if overdue:
        detail += "; queued or running over two hours"
    pending = bool(latest and latest["status"] != "completed")
    rows = [row(prefix + ":completion", passed and not pending,
                detail + ("; newer run still pending, recheck" if pending else ""), url,
                warning=passed and pending)]
    failed = [f"{j['name']}: {s['name']} ({s.get('conclusion')})"
              for j in jobs for s in j.get("steps", [])
              if s.get("conclusion") not in ("success", "skipped", None)]
    # These are scheduled/dispatch runs, not PR validation. A skipped refresh
    # job must not let successful unit tests stand in for data collection.
    failed += [f"{j['name']} ({j.get('conclusion')})" for j in jobs
               if j.get("conclusion") != "success"]
    rows.append(row(prefix + ":steps", bool(jobs) and not failed,
                    "; ".join(failed) or ("job steps clean" if jobs else "job-step evidence missing"), url))
    return rows


def assess_workflow(name, crons, state, runs, jobs, now, activated=None):
    runs = production(runs, {"schedule", "workflow_dispatch"})
    due = last_due(crons, now - GRACE)
    scheduled = next((r for r in runs if r["event"] == "schedule"), None)
    not_due_yet = activated is not None and due < activated
    url = f"https://github.com/{REPOSITORY}/actions/workflows/{name}"
    rows = [row(name + ":enabled", state == "active", f"workflow state: {state}", url),
            row(name + ":schedule", not_due_yet or bool(scheduled) and stamp(scheduled["created_at"]) >= due,
                (f"schedule activated {iso(activated)}; first occurrence not yet due" if not_due_yet else
                 f"scheduled run due since {iso(due)}; latest " +
                 (scheduled["created_at"] if scheduled else "missing")), url)]
    return rows + completion_rows(name, runs, jobs, now, max(due, activated) if activated else due)


def fetch(url):
    request = Request(url, headers={"User-Agent": "AlaskaAI-daily-cron-audit/1.0", "Cache-Control": "no-cache"})
    with urlopen(request, timeout=45) as response:
        return response.read()


def api(path):
    endpoint = f"repos/{REPOSITORY}/{path}"
    try:
        result = subprocess.run(["gh", "api", endpoint], capture_output=True, timeout=60)
        if result.returncode == 0:
            return json.loads(result.stdout)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    return json.loads(fetch("https://api.github.com/" + endpoint))


def jobs_for(runs):
    run = completed_run(runs)
    if not run:
        return []
    result = api(f"actions/runs/{run['id']}/attempts/{run.get('run_attempt', 1)}/jobs?per_page=100")
    if result["total_count"] > len(result["jobs"]):
        raise ValueError("job list is truncated; paginate before claiming success")
    return result["jobs"]


def deployment_revision(run, docs_sha):
    """Deployment must include the latest published-file change, not just gas."""
    if not run:
        return row("pages:revision", False, "no completed deployment")
    comparison = api(f"compare/{docs_sha}...{run['head_sha']}")
    included = comparison.get("status") in ("identical", "ahead")
    return row("pages:revision", included,
               f"deployment {run['head_sha'][:12]} {'includes' if included else 'does not include'} latest docs {docs_sha[:12]}",
               run.get("html_url", ""))


def expected_ids(workflows):
    return {f"{name}:{kind}" for name in workflows for kind in KINDS} | OUTPUT_IDS


def gas_model_published(feed, model, eia, history):
    """A current deployment can still contain a page built before its inputs."""
    shown = feed.get("model", {})
    return (bool(model) and all(shown.get(k) == v for k, v in model.items())
            and shown.get("hdd_history_end") == history["end_date"]
            and shown.get("hdd_history_days") == history["days"]
            and feed.get("crosscheck", {}).get("eia_latest_month") == eia["latest_month"])


def power_published(page, residential):
    month = re.search(r'class="pwread-m">([^<]+)', page)
    price = re.search(r'class="pwread-v"><b>([\d.]+)', page)
    observed_month = html.unescape(month[1]) if month else None
    observed_price = float(price[1]) if price else None
    ok = observed_month == residential["latest_label"] and observed_price == residential["latest"]
    detail = (f"household price and month match main: {residential['latest_label']}" if ok else
              f"live household price/month {observed_price!r}/{observed_month!r}; "
              f"expected {residential['latest']!r}/{residential['latest_label']!r}")
    return ok, detail


# A BOUNDED RE-FETCH FOR A TRANSIENT NETWORK DROP (2026-11-01, weekly pass).
# No.102's first audit died in `git fetch --unshallow` on a TLS reset in the
# sandbox, and a manual re-run seconds later succeeded. The fetch is now tried
# three times, 5 s and 15 s apart, and shallowness is re-read before each try
# (a half-finished unshallow can leave either state). A fetch that fails all
# three times raises exactly as before, so the audit still can't run on a
# stale main, and every retried failure is printed, so a pass after a retry is
# disclosed rather than silent.
FETCH_WAITS = (5, 15)

# A TIMED-OUT UNSHALLOW NO LONGER POISONS ITS OWN RETRIES (2026-11-17, weekly
# pass; queue item 2026-11-17). No.117's first `git fetch --unshallow` hit the
# flat 120 s git timeout, subprocess SIGKILLed git, git could not remove
# .git/shallow.lock, and both retries died at once with exit 128 on the lock,
# so the audit FAILed on its own plumbing until the lock was removed by hand and
# the fetch re-run (about four minutes). Three changes, none to any verdict:
#  - the fetch gets FETCH_TIMEOUT (600 s, past the measured four minutes), the
#    rest of git keeps 120 s;
#  - a timeout stops git's whole process group with SIGTERM first (git removes
#    its own lockfiles on SIGTERM), then SIGKILL (git() above);
#  - before a retry, a shallow.lock still standing is removed ONLY when it was
#    made during the attempt that just failed (mtime at or after its start) and
#    no git process is running in this repository. Any other lock is left alone
#    and named, with the remedy, because it is somebody else's.
FETCH_TIMEOUT = 600
FETCH_LOCKS = ("shallow.lock",)


def _git_dir():
    # not through git(), so a test that scripts git()'s answers is not consumed
    try:
        out = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=REPO,
                             capture_output=True, timeout=30, check=True).stdout
        return Path(out.decode().strip())
    except Exception:
        return REPO / ".git"


def _git_running_here(git_dir):
    """Is any live git process working in this repository (Linux /proc)?
    Unknown (no /proc) answers True, so nothing is ever removed blind."""
    proc = Path("/proc")
    if not proc.is_dir():
        return True
    roots = {str(REPO.resolve()), str(Path(git_dir).resolve())}
    for d in proc.iterdir():
        if not d.name.isdigit() or int(d.name) == os.getpid():
            continue
        try:
            argv0 = (d / "cmdline").read_bytes().split(b"\0")[0].decode("utf-8", "replace")
            comm = (d / "comm").read_text().strip()
            if not (comm.startswith("git") or Path(argv0).name.startswith("git")):
                continue
            cwd = os.readlink(d / "cwd")
        except (OSError, ValueError):
            continue
        if any(cwd == r or cwd.startswith(r + os.sep) for r in roots):
            return True
    return False


def clear_own_stale_locks(started, git_dir=None):
    """Remove the fetch's lockfiles left by the attempt that began at `started`.
    Returns the names removed."""
    git_dir = Path(git_dir) if git_dir else _git_dir()
    removed = []
    for name in FETCH_LOCKS:
        lock = git_dir / name
        try:
            mtime = lock.stat().st_mtime
        except FileNotFoundError:
            continue
        if mtime + 1 < started:
            print(f"[LOCK] {lock} predates this fetch attempt, so it is not this audit's; "
                  f"left in place. If no git is running, remove it and re-run the audit")
            continue
        if _git_running_here(git_dir):
            print(f"[LOCK] {lock} is fresh but a git process is still running in this "
                  f"repository; left in place")
            continue
        try:
            lock.unlink()
            removed.append(name)
            print(f"[CLEARED] {lock}, left by the fetch attempt that just failed")
        except FileNotFoundError:
            pass
    return removed


def fetch_main(waits=FETCH_WAITS, sleep=time.sleep, clock=time.time):
    for attempt in range(len(waits) + 1):
        started = clock()
        try:
            shallow = git("rev-parse", "--is-shallow-repository").decode().strip() == "true"
            git("fetch", "--quiet", *(["--unshallow"] if shallow else []), "origin", "main",
                timeout=FETCH_TIMEOUT)
            return attempt
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            clear_own_stale_locks(started)
            if attempt >= len(waits):
                raise
            print(f"[RETRIED] git fetch origin main, attempt {attempt + 1} failed "
                  f"({type(exc).__name__}); retrying in {waits[attempt]} s")
            sleep(waits[attempt])


def audit(now):
    fetch_main()
    main_sha = git("rev-parse", "origin/main").decode().strip()
    workflows = inventory(main_sha)
    checks, last_runs = [], {}
    states = api("actions/workflows?per_page=100")
    if states["total_count"] > len(states["workflows"]):
        raise ValueError("workflow inventory is truncated")
    states = {Path(w["path"]).name: w["state"] for w in states["workflows"]}
    for name, crons in workflows.items():
        try:
            runs = []
            # No server-side branch filter. On 2026-10-05 GitHub's branch=main
            # listing served runs three weeks stale (Pages newest 09-11 while the
            # unfiltered list had 10-04), failing healthy jobs; production()
            # already keeps main only, so filter here instead.
            for event in ("schedule", "workflow_dispatch"):
                runs += api(f"actions/workflows/{name}/runs?event={event}&per_page=20")["workflow_runs"]
            runs = production(runs, {"schedule", "workflow_dispatch"})
            checks += assess_workflow(name, crons, states.get(name), runs, jobs_for(runs), now,
                                      schedule_activated(name, crons, main_sha))
            last_runs[name] = completed_run(runs)
        except Exception as exc:
            checks += [row(f"{name}:{kind}", False, f"audit unavailable: {exc}") for kind in KINDS]

    try:
        runs = api("actions/workflows/pages.yml/runs?per_page=100")["workflow_runs"]
        runs = [r for r in production(runs, {"push", "workflow_run", "workflow_dispatch"})
                if r.get("conclusion") != "skipped"]
        checks.append(row("pages:enabled", states.get("pages.yml") == "active", str(states.get("pages.yml"))))
        checks += completion_rows("pages", runs, jobs_for(runs), now)
        docs_sha = git("log", "-1", "--format=%H", main_sha, "--", "docs", ".github/workflows/pages.yml").decode().strip()
        checks.append(deployment_revision(completed_run(runs), docs_sha))
    except Exception as exc:
        checks = [c for c in checks if not c["id"].startswith("pages:")]
        checks += [row("pages:" + k, False, f"audit unavailable: {exc}") for k in ("enabled", "completion", "steps", "revision")]

    page, feed = "", {}
    for route, path in [("gas-watch/", "docs/gas-watch/index.html"), ("gas-watch.json", "docs/gas-watch.json")]:
        try:
            actual = fetch(SITE + "/" + route)
            expected = git("show", f"{main_sha}:{path}")
            checks.append(row("live:" + route, actual == expected,
                              f"public bytes {'match' if actual == expected else 'differ from'} main {main_sha[:12]}", SITE + "/" + route))
            if route.endswith("/"):
                page = actual.decode()
            else:
                feed = json.loads(actual)
        except Exception as exc:
            checks.append(row("live:" + route, False, f"public output unavailable: {exc}", SITE + "/" + route))

    def data(path):
        return json.loads(git("show", f"{main_sha}:{path}"))

    for kind in ("power", "power-utility", "docket-watch", "bill-tracker", "weather", "gas-model"):
        try:
            if kind == "power":
                res = data("ledger/power.json")["sectors"]["residential"]
                ok, detail = power_published(page, res)
            elif kind == "power-utility":
                ledger = data("ledger/power_utility.json")
                trs = re.findall(r"<tr>.*?</tr>", page, re.S)
                absent = [u["name"] for u in ledger["utilities"]
                          if u.get("sectors", {}).get("residential", {}).get("cents_per_kwh") and not any(
                              html.escape(u["name"]) in tr and
                              f'{u["sectors"]["residential"]["cents_per_kwh"]:.2f}' in tr for tr in trs)]
                ok = not absent and f"charged in {ledger['data_year']}" in page
                detail = "utility year and every household price match main" if ok else f"missing/stale utility rows: {absent}"
            elif kind == "docket-watch":
                queue = data("ledger/watch.json")
                age = now - stamp(queue["generated"])
                ok = timedelta(0) <= age <= timedelta(hours=36) and not queue.get("failed")
                detail = f"queue generated {queue['generated']}; failed sources: {queue.get('failed')}"
            elif kind == "bill-tracker":
                # The job has to have run in the last day and a half. Whether
                # the Legislature answered is the Legislature's side, recorded
                # in the ledger's last_success and printed on the bills page,
                # so it goes in the detail and does not fail this check.
                led = data("ledger/bills.json")
                age = now - stamp(led["generated"])
                ok = timedelta(0) <= age <= timedelta(hours=36)
                detail = (f"ledger generated {led['generated']}; last good read "
                          f"{led.get('last_success')}; failed sources: "
                          f"{[f['source'] for f in led.get('failed') or []][:5]}")
            elif kind == "gas-model":
                ok = gas_model_published(feed, data("config/gaswatch_model.json"),
                                         data("ledger/gaswatch_eia.json"), data("config/gaswatch_hdd_history.json"))
                detail = "published model, EIA month and weather span " + ("match main" if ok else "lag or differ from main")
            else:
                hist = data("config/gaswatch_hdd_history.json")
                run = last_runs.get("gaswatch-eia.yml")
                expected_day = (stamp(run["created_at"]) - timedelta(days=2)).date() if run else now.date()
                ok = datetime.fromisoformat(hist["end_date"]).date() >= expected_day
                detail = f"weather history through {hist['end_date']}; expected at least {expected_day}"
            checks.append(row("output:" + kind, ok, detail, SITE + "/gas-watch/" if kind.startswith("power") else
                              f"https://github.com/{REPOSITORY}/tree/{main_sha}"))
        except Exception as exc:
            checks.append(row("output:" + kind, False, f"output audit unavailable: {exc}"))
    return {"schema_version": 1, "checked_utc": iso(now), "repository": REPOSITORY,
            "site_url": SITE, "main_sha": main_sha, "workflows": workflows, "checks": checks,
            "verdict": "FAIL" if any(r["status"] == "FAIL" for r in checks) else
                       "WARN" if any(r["status"] == "WARN" for r in checks) else "PASS"}


def gate(report, incidents, workflows, now):
    """No omitted checks, stale evidence, or blanket incident waiver."""
    try:
        valid = (report["schema_version"] == 1 and report["repository"] == REPOSITORY
                 and report["site_url"] == SITE and report["workflows"] == workflows
                 and -0.1 <= (now - stamp(report["checked_utc"])).total_seconds() / 3600 <= 24)
        checks = report["checks"]
        ids = [r["id"] for r in checks]
        valid = valid and len(ids) == len(set(ids)) and set(ids) == expected_ids(workflows)
        valid = valid and all(r["status"] in ("PASS", "WARN", "FAIL") for r in checks)
        if not valid:
            return "FAIL", "cron audit is stale, incomplete, or not production"
        failures = {r["id"] for r in checks if r["status"] == "FAIL"}
        if not failures:
            return ("WARN" if any(r["status"] == "WARN" for r in checks) else "PASS",
                    f"{len(workflows)} scheduled workflows audited at {report['checked_utc']}")
        if incidents is not None and not isinstance(incidents, list):
            return "FAIL", "cron incident evidence must be an array"
        covered = set()
        for incident in incidents or []:
            if not isinstance(incident, dict):
                continue
            text = lambda v: isinstance(v, str) and bool(v.strip())
            texts = lambda v: isinstance(v, list) and bool(v) and all(text(s) for s in v)
            if (incident.get("audit_checked_utc") == report["checked_utc"]
                    and incident.get("blocker") in ("upstream", "github", "credentials")
                    and text(incident.get("reason")) and texts(incident.get("attempts"))
                    and texts(incident.get("evidence_urls")) and texts(incident.get("check_ids"))
                    and set(incident["check_ids"]) <= failures
                    and all(re.fullmatch(r"https?://[^\s/]+(?:/[^\s]*)?", url)
                            for url in incident["evidence_urls"])):
                covered.update(incident["check_ids"])
        if failures <= covered:
            return "WARN", "UNRESOLVED external blockers: " + ", ".join(sorted(failures))
        return "FAIL", "repair unresolved cron checks: " + ", ".join(sorted(failures - covered))
    except (KeyError, TypeError, ValueError, AttributeError):
        return "FAIL", "cron audit or incident evidence is malformed"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    now = datetime.now(timezone.utc)
    try:
        report = audit(now)
    except Exception as exc:
        report = {"checked_utc": iso(now), "verdict": "FAIL",
                  "checks": [row("audit", False, f"audit could not complete: {exc}")]}
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, indent=2) + "\n")
    for check in report["checks"]:
        print(f"[{check['status']}] {check['id']}: {check['detail']}")
    print("CRON HEALTH: " + report["verdict"])
    return 2 if report["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())

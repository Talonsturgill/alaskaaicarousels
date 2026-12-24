#!/usr/bin/env python3
"""run_guard_missed_nights_verify.py -- run_guard names the nights since the last deck
(2026-12-23, weekly pass; queue item "missed nights").

THE DEFECT. December 18th to 22nd shipped nothing and left no checkpoint, and
nothing in the machine said so until No.141 read main by hand. run_guard now
prints the last shipped run before the date it guards and every night between
with neither a runs/<date> deck nor a claude/checkpoint-<date> branch.

THE FIXTURES, in a scratch repo under out/ (gitignored), run_guard's REPO
pointed at it and its checkpoint lookup stubbed:
  1. runs/2026-12-17 shipped, guarding 2026-12-23 -> five MISSED NIGHTS named,
     exit 0 (the exit code is never changed by the report)
  2. a checkpoint branch for 2026-12-20 and a partial runs/2026-12-21 -> those
     two nights are not missed; three remain
  3. guarding the day after the last deck -> no MISSED NIGHTS line, empty list
  4. no shipped run at all -> last_shipped null, no line

  python3 tests/run_guard_missed_nights_verify.py     # exit 0 = all hold
"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_guard  # noqa: E402


def call(argv):
    buf = io.StringIO()
    code = None
    with contextlib.redirect_stdout(buf):
        try:
            run_guard.main(argv)
        except SystemExit as e:
            code = e.code
    return code, buf.getvalue()


def main():
    scratch = ROOT / "out"
    scratch.mkdir(exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="runguard_missed_", dir=str(scratch)))
    ok = True

    def hold(name, cond, extra=""):
        nonlocal ok
        ok &= bool(cond)
        print("[%s] %s%s" % ("HOLD" if cond else "BROKE", name, "" if cond else "  " + extra[:400]))

    real_repo, real_cps = run_guard.REPO, run_guard._checkpoint_dates
    cps = set()
    try:
        (tmp / "ledger").mkdir()
        (tmp / "ledger" / "topics.json").write_text(json.dumps({"entries": [{}] * 140}))
        (tmp / "runs").mkdir()
        run_guard.REPO = tmp
        run_guard._checkpoint_dates = lambda repo: set(cps)

        code, out = call(["--run-date", "2026-12-23", "--json"])
        hold("4. no shipped run: last_shipped null", json.loads(out)["last_shipped"] is None, out)

        d = tmp / "runs" / "2026-12-17"
        d.mkdir()
        for n in range(1, 10):
            (d / ("slide-%02d.webp" % n)).write_bytes(b"x")
        code, out = call(["--run-date", "2026-12-23"])
        hold("1. five missed nights named, exit %s" % code,
             code == 0 and "last shipped run   2026-12-17" in out
             and "MISSED NIGHTS      5 night(s)" in out
             and "2026-12-18, 2026-12-19, 2026-12-20, 2026-12-21, 2026-12-22" in out, out)

        cps.add("2026-12-20")
        (tmp / "runs" / "2026-12-21").mkdir()
        code, out = call(["--run-date", "2026-12-23", "--json"])
        ev = json.loads(out)
        hold("2. a checkpoint and a partial run are not missed",
             ev["missed_nights"] == ["2026-12-18", "2026-12-19", "2026-12-22"], out)

        code, out = call(["--run-date", "2026-12-18"])
        hold("3. the day after the last deck: no MISSED NIGHTS line",
             "MISSED NIGHTS" not in out and "last shipped run   2026-12-17" in out, out)
    finally:
        run_guard.REPO, run_guard._checkpoint_dates = real_repo, real_cps
        shutil.rmtree(tmp, ignore_errors=True)
    print("run_guard_missed_nights_verify: " + ("ALL HOLD" if ok else "BROKE"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

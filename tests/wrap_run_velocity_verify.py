#!/usr/bin/env python3
"""wrap_run.velocity_gate: the nightly wrap refuses every night with fewer than three velocity
editions delivered, whatever cause is logged (owner, December 9th, 2026)."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import wrap_run as w  # noqa: E402

fails = 0


def case(name, run_date, data, blocked):
    global fails
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(data, f)
    got = w.velocity_gate(run_date, f.name) is not None
    if got != blocked:
        fails += 1
    print(("ok  " if got == blocked else "FAIL") + f" {name}")


eds = lambda d: [{"edition_id": f"{d}-velocity-{n}"} for n in (1, 2, 3)]  # noqa: E731
case("nothing made, nothing logged blocks", "2026-12-09", {"posts": [], "runs": []}, True)
case("all three recorded passes", "2026-12-09", {"posts": eds("2026-12-09"), "runs": []}, False)
case("after Alaska midnight the next date's set passes", "2026-12-09",
     {"posts": eds("2026-12-10"), "runs": []}, False)
case("two of three, no log, blocks", "2026-12-09", {"posts": eds("2026-12-09")[:2], "runs": []}, True)
# No exit from the loop (owner, December 9th, 2026): a logged cause is a record, never a pass.
for cause in ("outage", "window_passed", "gate_refused", "voice_failed", "render_failed", "platform_cap"):
    case(f"logged {cause} with nothing made still blocks", "2026-12-09",
         {"posts": [], "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "none", "cause": cause}]}, True)
case("two made and a partial with a cause still blocks", "2026-12-09",
     {"posts": eds("2026-12-09")[:2],
      "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "partial", "cause": "outage"}]}, True)
case("a published log with two recorded still blocks", "2026-12-09",
     {"posts": eds("2026-12-09")[:2], "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "published"}]}, True)
case("editions split across Alaska midnight count once each", "2026-12-09",
     {"posts": eds("2026-12-09")[:2] + eds("2026-12-10")[2:], "runs": []}, False)
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump({"posts": eds("2026-12-09")[:1],
               "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "partial", "cause": "voice_failed"}]}, f)
msg = w.velocity_gate("2026-12-09", f.name) or ""
good = "1 of 3" in msg and "voice_failed" in msg and "ladder" in msg
fails += 0 if good else 1
print(("ok  " if good else "FAIL") + " the refusal counts what was delivered, names the logged cause and the ladder")
case("last night's log does not cover tonight", "2026-12-09",
     {"posts": [], "runs": [{"at": "2026-12-09T07:40:00Z", "outcome": "published"}]}, True)
case("dates before the gate are not judged", "2026-12-08", {"posts": [], "runs": []}, False)
# Velocity runs before the film in its own worktree and merges its ledger to main (owner,
# December 9th, 2026: "Yes, move it"), so the run's checkout can be behind main.
for name, local, upstream, blocked in (
        ("three on main and none in the run's checkout passes", [], eds("2026-12-09"), False),
        ("two local and the third only on main passes", eds("2026-12-09")[:2], eds("2026-12-09")[2:], False),
        ("two on main and none local still blocks", [], eds("2026-12-09")[:2], True)):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"posts": local, "runs": []}, f)
    got = w.velocity_gate("2026-12-09", f.name, main={"posts": upstream, "runs": []}) is not None
    fails += 0 if got == blocked else 1
    print(("ok  " if got == blocked else "FAIL") + f" {name}")
sys.exit(1 if fails else 0)

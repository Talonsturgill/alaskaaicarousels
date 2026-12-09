#!/usr/bin/env python3
"""wrap_run.velocity_gate: the nightly wrap refuses until PHASE 13.6 made or logged the night."""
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
case("logged with a cause tonight passes", "2026-12-09",
     {"posts": [], "runs": [{"at": "2026-12-10T07:40:00Z", "outcome": "blocked", "cause": "outage"}]}, False)
case("last night's log does not cover tonight", "2026-12-09",
     {"posts": [], "runs": [{"at": "2026-12-09T07:40:00Z", "outcome": "published"}]}, True)
case("dates before the gate are not judged", "2026-12-08", {"posts": [], "runs": []}, False)
sys.exit(1 if fails else 0)

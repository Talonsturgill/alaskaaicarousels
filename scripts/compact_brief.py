#!/usr/bin/env python3
"""Where the run stands, printed right after Claude Code compacts the routine's conversation.

WHY (owner, December 7th and 16th, 2026: cost per task first, a week of posting inside the weekly
limits, quality held high). A cloud scheduled task runs with a 1M auto-compact window, so run No.139
(December 16th) let the main loop grow to 778K tokens before its one compaction, and every one of
its 532 calls re-read about 375K tokens on average: $39.72 of reads, the largest single line of
the main loop's $56.17. `.claude/settings.json` now sets the window to 400K, the size Anthropic
tunes for 1M models (code.claude.com/docs/en/model-config, "Compaction near 400K on a 1M model"),
so the session compacts near 367K and runs on a much smaller context.

A compaction keeps a summary and drops the rest, so this hook (SessionStart, matcher "compact")
puts back the facts a resumed loop needs before its next step: the run's date and number, which
phases are done and which are not, each velocity edition's state, and where to re-read the rules.
It reads files only, prints at most about 2,500 characters, and always exits 0: a broken brief never
stops a run.

    python3 scripts/compact_brief.py            the hook (reads $CLAUDE_PROJECT_DIR or the cwd)
    python3 scripts/compact_brief.py --self-test
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

LIMIT = 2500


def _newest_state(root: Path) -> Path | None:
    best = None
    for p in (root / "out").glob("*/run_state.json"):
        try:
            if best is None or p.stat().st_mtime > best.stat().st_mtime:
                best = p
        except OSError:
            continue
    return best


def _editions(root: Path) -> list[str]:
    """One line per velocity edition found in the run checkout or the lane's worktree."""
    seen: dict[str, Path] = {}
    for base in (root / "out" / "velocity", root.parent / "velocity-worktree" / "out" / "velocity"):
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if d.is_dir() and "-velocity-" in d.name:
                seen[d.name] = d   # the worktree copy, read second, is the live one
    lines = []
    for name, d in sorted(seen.items()):
        have = [f for f in ("narration.json", "scene_plan.json", "reel.mp4", "film_review.json",
                            "social_delivery.json", "readback.json") if (d / f).exists()]
        lines.append(f"- {name}: has {', '.join(have) if have else 'nothing yet'}")
    return lines


def brief(root: Path) -> str:
    state_path = _newest_state(root)
    out = ["AFTER COMPACTION: where this run stands (scripts/compact_brief.py, read from disk now)."]
    if state_path is None:
        out.append("No out/<date>/run_state.json yet: you are in PHASE 0. Re-read "
                   "prompts/run/START.md and prompts/run/phase_0.md.")
    else:
        try:
            st = json.loads(state_path.read_text())
        except (OSError, ValueError):
            st = {}
        phases = st.get("phases") or {}
        done = [k for k, v in phases.items() if str(v).startswith(("done", "skipped"))]
        open_ = [f"{k} ({str(v)[:60]})" for k, v in phases.items() if k not in done]
        out.append(f"Run {st.get('run_date', state_path.parent.name)}, No.{st.get('carousel_no', '?')}, "
                   f"state file {state_path.relative_to(root)}.")
        out.append(f"Done: {', '.join(done) if done else 'none'}.")
        out.append(f"Not done: {', '.join(open_) if open_ else 'none recorded'}.")
        if st.get("revision_rounds") is not None:
            out.append(f"Revision rounds so far: {st['revision_rounds']}.")
    eds = _editions(root)
    if eds:
        out.append("Velocity editions on disk:")
        out.extend(eds)
        out.append("Ask the code, not memory: `python3 scripts/velocity.py owed` and "
                   "`python3 scripts/director_room.py status <edition>`.")
    out.append("Next: re-read prompts/run/START.md and out/<date>/HANDOFF.md, then start a phase-runner "
               "at the step you are on (rule 11 of THE COST OF A RUN: the main session directs, a runner reads "
               "prompts/run/phase_<n>.md and does the work). Never redo a phase marked done; "
               "the work is on disk and in `python3 scripts/run_checkpoint.py save` branches.")
    text = "\n".join(out)
    return text if len(text) <= LIMIT else text[:LIMIT - 20] + "\n[brief cut short]"


def main() -> int:
    if "--self-test" in sys.argv:
        return self_test()
    try:
        sys.stdin.read() if not sys.stdin.isatty() else None
    except Exception:  # noqa: BLE001
        pass
    try:
        root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
        print(brief(root))
    except Exception as e:  # noqa: BLE001  fail open: a broken brief never stops a run
        print(f"(compact brief unavailable: {type(e).__name__})")
    return 0


def self_test() -> int:
    fails = []

    def expect(ok, what):
        if not ok:
            fails.append(what)

    with tempfile.TemporaryDirectory() as t:
        root = Path(t) / "alaskaaicarousels"
        root.mkdir()
        b = brief(root)
        expect("PHASE 0" in b, "no state should point at PHASE 0")
        run = root / "out" / "2026-12-16"
        run.mkdir(parents=True)
        (run / "run_state.json").write_text(json.dumps({
            "run_date": "2026-12-16", "carousel_no": 139, "revision_rounds": 2,
            "phases": {"wake": "done", "craft_refresh": "skipped: none", "research": "done",
                       "art_build": "in progress", "ship": "pending"}}))
        wt = Path(t) / "velocity-worktree" / "out" / "velocity" / "2026-12-16-velocity-1"
        wt.mkdir(parents=True)
        (wt / "narration.json").write_text("{}")
        (wt / "reel.mp4").write_text("")
        b = brief(root)
        expect("No.139" in b, "run number")
        expect("Not done: art_build" in b and "ship (pending)" in b, "open phases listed")
        expect("craft_refresh" in b.split("Not done")[0], "skipped counts as done")
        expect("2026-12-16-velocity-1: has narration.json, reel.mp4" in b, "worktree edition read")
        expect("velocity.py owed" in b, "points at the code for the lane")
        expect(len(b) <= LIMIT, "brief stays short")
        (run / "run_state.json").write_text("not json")
        expect("No.?" in brief(root), "a broken state file still prints a brief")
    print("compact_brief self-test:", "PASS" if not fails else "FAIL " + "; ".join(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

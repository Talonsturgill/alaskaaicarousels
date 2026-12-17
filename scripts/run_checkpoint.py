#!/usr/bin/env python3
"""Save a run's work as it goes, and bring it back after a restart (Alaska AI carousels).

The owner, December 17th, 2026: "I definitely don't want any runs to like fail in the middle
because they go over the cost and then just delete my whole run and I lose everything, because
that's happened before too." A routine run lives in one temporary container, and out/ is
gitignored, so when a session dies mid-run every locked script, plan, render and run_state.json
went with it, and the re-fire paid for all of it again.

`save` copies the night's working files to the branch claude/checkpoint-<date> on GitHub with a
private index (it never touches the working tree, the run's index or its branch). `restore` brings
back every saved file that is missing on disk, so a re-fired run resumes from run_state.json with
its work in place. Neither ever stops a run: both always exit 0 and print one line.

What is saved: out/<date>/ and the night's velocity editions (out/velocity/<date>-*,
out/<date>-velocity-*), from this checkout and from the velocity lane's worktree
(../velocity-worktree) while it exists, the worktree winning. Engine clones, node_modules, caches
and files over 25 MB are left out: the engine is cloned again, renders are code and cost no tokens,
and paid Gemini takes are already kept by scripts/paid_outputs.py.

Commands:
  run_checkpoint.py save <date> [--note TEXT]
  run_checkpoint.py restore <date>
  run_checkpoint.py prune [--keep-days 7]
  run_checkpoint.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PREFIX = "claude/checkpoint-"
MAX_FILE = 25 * 1024 * 1024
MAX_TOTAL = 400 * 1024 * 1024
SKIP_DIRS = {"node_modules", ".git", "engine", "cache", ".cache", "__pycache__", "tmp", ".tmp"}
IDENTITY = {
    "GIT_AUTHOR_NAME": "alaska-ai-bot", "GIT_AUTHOR_EMAIL": "docket@alaskaaihq.com",
    "GIT_COMMITTER_NAME": "alaska-ai-bot", "GIT_COMMITTER_EMAIL": "docket@alaskaaihq.com",
}
TIMEOUT = 180


def _root() -> Path:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        return Path(out.stdout.strip())
    except Exception:  # noqa: BLE001
        return Path.cwd()


def _git(root: Path, *args: str, env: dict | None = None, stdin: str | None = None) -> str:
    out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, input=stdin,
                         env={**os.environ, **(env or {})}, timeout=TIMEOUT, check=False)
    if out.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])}: {out.stderr.strip()[:200]}")
    return out.stdout.strip()


def branch(date: str) -> str:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        raise ValueError(f"date must be YYYY-MM-DD, not {date!r}")
    return PREFIX + date


def _wanted(rel: str, date: str) -> bool:
    parts = rel.split("/")
    if any(p in SKIP_DIRS for p in parts[:-1]):
        return False
    if parts[0] == date:
        return True
    if parts[0] == "velocity" and len(parts) > 1 and parts[1].startswith(date + "-"):
        return True
    return parts[0].startswith(date + "-velocity")


def collect(root: Path, date: str) -> dict[str, Path]:
    """out-relative path -> file on disk, from this checkout then the velocity worktree."""
    found: dict[str, Path] = {}
    for base in (root / "out", root.parent / "velocity-worktree" / "out"):
        if not base.is_dir():
            continue
        for top in [base / date, base / "velocity", *base.glob(f"{date}-velocity*")]:
            if not top.exists():
                continue
            for dirpath, dirnames, filenames in os.walk(top):
                dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
                for name in filenames:
                    p = Path(dirpath) / name
                    rel = p.relative_to(base).as_posix()
                    if p.is_file() and not p.is_symlink() and _wanted(rel, date):
                        found[rel] = p
    return found


def _tip(root: Path, ref: str) -> str:
    line = _git(root, "ls-remote", "origin", f"refs/heads/{ref}")
    return line.split()[0] if line else ""


def save(date: str, note: str = "", root: Path | None = None) -> str:
    root = root or _root()
    ref = branch(date)
    files = collect(root, date)
    picked, skipped, total = [], 0, 0
    for rel, p in sorted(files.items(), key=lambda kv: kv[1].stat().st_size):
        size = p.stat().st_size
        if size > MAX_FILE or total + size > MAX_TOTAL:
            skipped += 1
            continue
        picked.append((rel, p))
        total += size
    if not picked:
        return f"checkpoint: nothing to save for {date} yet."
    tip = _tip(root, ref)
    with tempfile.TemporaryDirectory() as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index"), **IDENTITY}
        if tip:
            _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{ref}")
            _git(root, "read-tree", tip, env=env)
        else:
            _git(root, "read-tree", "--empty", env=env)
        shas = _git(root, "hash-object", "-w", "--stdin-paths",
                    stdin="\n".join(str(p) for _, p in picked) + "\n").split()
        info = "".join(f"100644 {sha}\tout/{rel}\n" for (rel, _), sha in zip(picked, shas))
        _git(root, "update-index", "--add", "--index-info", env=env, stdin=info)
        tree = _git(root, "write-tree", env=env)
        if tip and tree == _git(root, "rev-parse", f"{tip}^{{tree}}"):
            return f"checkpoint: {date} unchanged since the last save."
        msg = f"Checkpoint {date}: {len(picked)} files" + (f", {note}" if note else "")
        commit = _git(root, "commit-tree", tree, *(["-p", tip] if tip else []), "-m", msg, env=env)
        _git(root, "push", "-q", "origin", f"{commit}:refs/heads/{ref}")
    extra = f", {skipped} large files left out" if skipped else ""
    return f"checkpoint: saved {len(picked)} files ({total / 1e6:.1f} MB) of {date} to {ref}{extra}."


def restore(date: str, root: Path | None = None) -> str:
    root = root or _root()
    ref = branch(date)
    tip = _tip(root, ref)
    if not tip:
        return f"checkpoint: no saved work for {date}; this is a fresh run."
    _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{ref}")
    brought = kept = 0
    for line in _git(root, "ls-tree", "-r", tip).splitlines():
        meta, path = line.split("\t", 1)
        sha = meta.split()[2]
        dest = root / path
        if not path.startswith("out/"):
            continue
        if dest.exists():
            kept += 1
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        data = subprocess.run(["git", "cat-file", "blob", sha], cwd=root, capture_output=True,
                              timeout=TIMEOUT, check=True).stdout
        dest.write_bytes(data)
        brought += 1
    return (f"checkpoint: brought back {brought} files of {date} from {ref} ({kept} already on disk). "
            f"Resume from out/{date}/run_state.json.")


def prune(keep_days: int = 7, root: Path | None = None) -> str:
    """Delete checkpoint branches older than keep_days. Only this script's own branches."""
    root = root or _root()
    cutoff = dt.date.today() - dt.timedelta(days=keep_days)
    gone = []
    for line in _git(root, "ls-remote", "--heads", "origin", f"{PREFIX}*").splitlines():
        ref = line.split("\t", 1)[1].removeprefix("refs/heads/")
        m = re.fullmatch(re.escape(PREFIX) + r"(\d{4}-\d{2}-\d{2})", ref)
        if m and dt.date.fromisoformat(m.group(1)) < cutoff:
            _git(root, "push", "-q", "origin", f":refs/heads/{ref}")
            gone.append(ref)
    return f"checkpoint: pruned {len(gone)} branches older than {keep_days} days."


def self_test() -> int:
    ok = True

    def check(name: str, cond: bool) -> None:
        nonlocal ok
        ok &= cond
        print(("ok   " if cond else "FAIL ") + name)

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        origin, work = t / "origin.git", t / "parent" / "repo"
        subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
        work.mkdir(parents=True)
        g = lambda *a: subprocess.run(["git", *a], cwd=work, check=True, capture_output=True,  # noqa: E731
                                      env={**os.environ, **IDENTITY})
        g("init", "-q", "-b", "main")
        g("remote", "add", "origin", str(origin))
        (work / "README").write_text("x")
        g("add", "README")
        g("commit", "-q", "-m", "init")
        g("push", "-q", "origin", "main")
        d = "2026-12-17"
        files = {
            f"out/{d}/run_state.json": '{"phases": {"wake": "done"}}',
            f"out/{d}/room/handoff.md": "stage 2 done",
            f"out/velocity/{d}-velocity-1/narration.json": "{}",
            f"out/velocity/{d}-velocity-1/engine/node_modules/x.js": "skip me",
            "out/velocity/2026-12-16-velocity-1/old.json": "other night",
        }
        for rel, text in files.items():
            (work / rel).parent.mkdir(parents=True, exist_ok=True)
            (work / rel).write_text(text)
        vw = t / "parent" / "velocity-worktree" / "out" / "velocity" / f"{d}-velocity-2"
        vw.mkdir(parents=True)
        (vw / "scene_plan.json").write_text("{}")

        check("restore with no saved work says fresh run", "fresh run" in restore(d, work))
        line = save(d, "phase 2", work)
        check("save pushes the night's files", "saved 4 files" in line)
        check("a second save with no change is a no-op", "unchanged" in save(d, "", work))
        listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", branch(d)], cwd=origin,
                                capture_output=True, text=True).stdout.split()
        check("engine and node_modules are left out", not any("node_modules" in p for p in listed))
        check("another night is left out", not any("2026-12-16" in p for p in listed))
        check("the velocity worktree is saved", f"out/velocity/{d}-velocity-2/scene_plan.json" in listed)
        check("the working tree is untouched", g("status", "--porcelain").stdout.decode().strip() in ("", "?? out/"))

        import shutil
        shutil.rmtree(work / "out")
        line = restore(d, work)
        check("restore brings every file back", "brought back 4 files" in line)
        check("restored content matches",
              (work / f"out/{d}/room/handoff.md").read_text() == "stage 2 done")
        (work / f"out/{d}/run_state.json").write_text('{"phases": {"wake": "done", "research": "done"}}')
        restore(d, work)
        check("restore never overwrites newer work on disk",
              "research" in (work / f"out/{d}/run_state.json").read_text())
        check("a bad date is refused", _safe(lambda: branch("tonight")) is None)
        check("main never fails", main(["save", "not-a-date"]) == 0)
    print("run_checkpoint self-test: " + ("all ok" if ok else "FAILED"))
    return 0 if ok else 1


def _safe(fn):
    try:
        return fn()
    except Exception:  # noqa: BLE001
        return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("save")
    s.add_argument("date")
    s.add_argument("--note", default="")
    r = sub.add_parser("restore")
    r.add_argument("date")
    p = sub.add_parser("prune")
    p.add_argument("--keep-days", type=int, default=7)
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        if args.cmd == "save":
            print(save(args.date, args.note))
        elif args.cmd == "restore":
            print(restore(args.date))
        elif args.cmd == "prune":
            print(prune(args.keep_days))
        else:
            ap.print_help()
    except Exception as exc:  # noqa: BLE001
        print(f"checkpoint: could not {args.cmd} ({exc}); the run carries on.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

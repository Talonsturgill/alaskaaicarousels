#!/usr/bin/env python3
"""Paid Gemini output keeper and guard (Alaska AI carousels).

The owner, December 8th, 2026, after a nightly run paid $17.73 for 13 video clips and $3.41 for
paintings, published nothing, and lost every file with its temporary machine: "Don't you ever burn
money and receive no output." And the same day: no paid video anywhere.

Three rules live here, in code, so a prompt can't drift past them:

1. refuse(model_or_url) raises before any video model is called (Veo, Omni, predictLongRunning,
   or a request whose model is a video model). There is no switch that turns video back on.
2. paid(model) is called by the real network path the moment paid media bytes come back, and
   keep(path, kind, model) right after those bytes are written. keep writes a ledger line and
   pushes the file and the ledger to the `paid-assets` branch on GitHub, under the run's folder.
   may_spend() refuses the next paid call while any paid output is still unkept, and keep raises
   NotSaved if the push fails twice: money is never spent on top of an unsaved output. A test
   that stubs the network never calls paid(), so keep() does nothing for it.
3. `verify` runs at the end of a run. A run whose ledger shows paid outputs and that published
   nothing exits 3, loudly, and names where its assets are kept so the next run can reuse them
   (`restore`).

In this repository the paid callers are scripts/reel_voice.py (Gemini TTS) and scripts/fb_music.py
(Lyria). A run is one container: `start` (run by the carousel engine's bootstrap.sh and by
`velocity.py plan`) names it carousels-<UTC date>T<HHMMSS>Z in out/paid/RUN_ID, so every process of
the run shares one ledger, and brings back the newest run that paid and never published.
`upload_post_rest.py upload` counts each accepted post; `wrap_run.py` and `caption_audit.py run`
end the run with `verify`.

Commands:
  paid_outputs.py start                       (name this run; restore what an earlier run left)
  paid_outputs.py keep PATH --kind voice --model gemini-3.1-flash-tts
  paid_outputs.py verify [--published N]      (N = posts published this run; default the count
                                              upload_post_rest.py kept)
  paid_outputs.py restore [RUN] [--to DIR]    (bring a run's kept assets back; no RUN = the
                                              newest run that paid and never published)
  paid_outputs.py published                   (mark this run's kept assets as published)
  paid_outputs.py scan                        (fails if any code can reach a video model)
  paid_outputs.py --self-test
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

BRANCH = os.environ.get("PAID_ASSETS_BRANCH", "paid-assets")
FOLDER = "paid-assets"
PREFIX = "carousels"
# This repository's automated data commits (bills, voice takes) are made as alaska-ai-bot.
IDENTITY = {
    "GIT_AUTHOR_NAME": "alaska-ai-bot", "GIT_AUTHOR_EMAIL": "docket@alaskaaihq.com",
    "GIT_COMMITTER_NAME": "alaska-ai-bot", "GIT_COMMITTER_EMAIL": "docket@alaskaaihq.com",
}

# Video models and endpoints. Matched case-insensitively against a model name or a URL.
VIDEO = re.compile(r"(veo|omni|predictlongrunning|generatevideos|video-generation|text_to_video|image_to_video)", re.I)

# Files that may name video models: this file and tests that prove the refusal.
SCAN_ALLOW = {"paid_outputs.py", "paid_outputs_test.py"}
# A line is a video call when it names a video endpoint or video model next to a request.
SCAN_CALL = re.compile(r"(predictLongRunning|generateVideos?\b|text_to_video|image_to_video|"
                       r"(?<![\w/])veo-?\d[\w.\-]*|gemini-omni[\w.\-]*|(?<![\w/])omni-\d[\w.\-]*|"
                       r"models/veo[\w.\-]*)", re.I)
SCAN_SUFFIXES = {".py", ".sh", ".mjs", ".js", ".ts", ".tsx", ".yml", ".yaml", ".md", ".json", ".txt", ".toml"}
CODE_SUFFIXES = {".py", ".sh", ".mjs", ".js", ".ts", ".tsx"}
# Generated pages, research notes and committed media can quote AI news (a story about a video
# model is news, not a call), so only code, prompts, workflows and config are scanned.
SCAN_SKIP = {".git", "node_modules", "archive", "archives", "runs", "out", "public", "dist", "build",
             "ledger", "experiments", "examples", ".task-notes", "paid-assets", "docs", "research",
             "knowledge", "vendor", "assets", "voice_jobs", ".tmp", "__pycache__"}


GEMINI_HOST = re.compile(r"generativelanguage\.googleapis\.com|aiplatform\.googleapis\.com|"
                         r"from google import genai|import google\.generativeai")


class Refused(PermissionError):
    """A paid call that the owner's rules forbid."""


class NotSaved(RuntimeError):
    """A paid output could not be saved. No further paid call may run."""


_pending: list[str] = []


def refuse(*names: str) -> None:
    """Raise Refused if any model name, URL or payload text names a video model."""
    for name in names:
        if name and VIDEO.search(str(name)):
            raise Refused(f"video generation is refused in code (owner, Dec 8 2026): {name!r}")


def refuse_request(url: str, body: dict | None = None) -> None:
    """The client-layer check every Gemini request passes through: the URL, the model in the body
    and any VIDEO output modality."""
    refuse(url, str((body or {}).get("model") or ""))
    mods = (((body or {}).get("generationConfig") or {}).get("responseModalities") or []) + \
        list((body or {}).get("response_modalities") or [])
    if any(str(m).upper() == "VIDEO" for m in mods):
        raise Refused("video output is refused in code (owner, Dec 8 2026)")
    model = str((body or {}).get("model") or "")
    if any(str(m).upper() == "IMAGE" for m in mods) or IMAGE.search(url or "") or IMAGE.search(model):
        problems = _geo().prompt_problems(prompt_text(body))
        if problems:
            raise Refused(problems[0])


# Image models and endpoints. An image request may not paint a map (owner, Dec 9 2026).
IMAGE = re.compile(r"(imagen|-image\b|image-preview|image-generation|:predict\b)", re.I)


def prompt_text(body: dict | None) -> str:
    """Every text a request body sends a model: contents parts, a prompt, instances' prompts."""
    out = []

    def walk(v, key=""):
        if isinstance(v, dict):
            for k, x in v.items():
                walk(x, k)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
        elif isinstance(v, str) and key in ("text", "prompt", "negativePrompt", "system_instruction"):
            out.append(v)
    walk(body or {})
    return "\n".join(out)


def _geo():
    import importlib.util
    spec = importlib.util.spec_from_file_location("geo_check", Path(__file__).resolve().parent / "geo_check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def may_spend(model_or_url: str = "") -> None:
    """Call before a paid request. Refuses a video model, and refuses any paid call while an
    earlier paid output is still unkept."""
    refuse(model_or_url)
    if _pending:
        raise NotSaved(f"paid output from {_pending[0]} is not kept yet; no further paid call may run")


def paid(model: str) -> None:
    """The real network path calls this the moment paid media bytes come back."""
    refuse(model)
    _pending.append(model or "a paid model")


def unkept() -> int:
    return len(_pending)


def _root() -> Path:
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True)
        return Path(out.stdout.strip())
    except Exception:  # noqa: BLE001
        return Path.cwd()


def _git(root: Path, *args: str, env: dict | None = None, check: bool = True) -> str:
    full = {**os.environ, **(env or {})}
    out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, env=full, check=False)
    if check and out.returncode != 0:
        raise RuntimeError(f"git {' '.join(args[:2])} failed: {out.stderr.strip()[:300]}")
    return out.stdout.strip()


def _id_file(root: Path | None = None) -> Path:
    return (root or _root()) / "out" / "paid" / "RUN_ID"


def _new_id() -> str:
    rid = f"{PREFIX}-" + dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    return rid + (f"-gh{os.environ['GITHUB_RUN_ID']}" if os.environ.get("GITHUB_RUN_ID") else "")


def run_id(create: bool = False) -> str:
    """PAID_RUN_ID, else this container's out/paid/RUN_ID, else a new carousels-<date>T<time>Z.
    Only a write (start, keep) saves a new id, so a read never leaves a file behind."""
    rid = os.environ.get("PAID_RUN_ID")
    if not rid:
        f = _id_file()
        if f.is_file():
            rid = f.read_text(encoding="utf-8").strip()
        if not rid:
            rid = _new_id()
            if create:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(rid + "\n", encoding="utf-8")
    return re.sub(r"[^\w.\-]", "_", rid)


def start(to: Path | None = None) -> str | None:
    """Name this run, once per container, and bring back the newest run that paid and never
    published, so it is reused before anything new is paid for. Never raises. Prints to stderr, so
    a caller that prints JSON (velocity.py plan) stays clean."""
    import contextlib
    with contextlib.redirect_stdout(sys.stderr):
        return _start(to)


def _start(to: Path | None) -> str | None:
    root = _root()
    fresh = not _id_file(root).is_file() and not os.environ.get("PAID_RUN_ID")
    rid = run_id(create=True)
    if not fresh:
        print(f"paid_outputs: run {rid} already started in this container.")
        return None
    to = to or root / "out" / "paid" / "carried"
    try:
        waiting = latest_unpublished(root)
        if waiting:
            restore(waiting, to)
            print(f"paid_outputs: run {waiting} paid for Gemini outputs and published nothing. They are "
                  f"in {to.relative_to(root) if to.is_relative_to(root) else to}/{FOLDER}/{waiting}/. "
                  "REUSE THEM before paying for anything new (owner, Dec 8 2026).")
            return waiting
        print(f"paid_outputs: run {rid} started; nothing paid and unpublished to carry forward.")
    except Exception as exc:  # noqa: BLE001
        print(f"paid_outputs: could not check the {BRANCH} branch ({exc}); carrying on.")
    return None


def ledger_path(root: Path | None = None) -> Path:
    root = root or _root()
    return Path(os.environ.get("PAID_LEDGER", root / "out" / "paid" / f"{run_id()}.jsonl"))


def _push(root: Path, files: list[tuple[Path, str]], message: str) -> str:
    """Commit files onto the paid-assets branch with a private index and push. Never touches the
    working tree or the run's index."""
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    tip = tip_line.split()[0] if tip_line else ""
    with tempfile.TemporaryDirectory() as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index"), **IDENTITY}
        if tip:
            _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}")
            _git(root, "read-tree", tip, env=env)
        else:
            _git(root, "read-tree", "--empty", env=env)
        for src, dest in files:
            sha = _git(root, "hash-object", "-w", str(src))
            _git(root, "update-index", "--add", "--cacheinfo", f"100644,{sha},{dest}", env=env)
        tree = _git(root, "write-tree", env=env)
        commit = _git(root, "commit-tree", tree, *(["-p", tip] if tip else []), "-m", message, env=env)
        _git(root, "push", "-q", "origin", f"{commit}:refs/heads/{BRANCH}")
        return commit


def keep(path: str | Path, kind: str, model: str = "", usd: float | None = None, note: str = "",
         force: bool = False) -> str | None:
    """Record a paid output and push it to the paid-assets branch before anything else is spent.
    Returns the path it is kept at on the branch, or None when no real paid call is waiting (a
    stubbed test). Raises NotSaved if it can't be pushed."""
    if not _pending and not force:
        return None
    root = _root()
    src = Path(path).resolve()
    rid = run_id(create=True)
    try:
        rel = src.relative_to(root).as_posix()
    except ValueError:
        rel = src.name
    dest = f"{FOLDER}/{rid}/{rel}"
    entry = {
        "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "run": rid, "kind": kind,
        "model": model, "usd": usd, "file": rel, "kept_at": f"{BRANCH}:{dest}", "note": note,
        "bytes": src.stat().st_size if src.exists() else 0,
    }
    led = ledger_path(root)
    led.parent.mkdir(parents=True, exist_ok=True)
    with led.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")
    if os.environ.get("PAID_OUTPUTS_OFFLINE") == "1":
        if _pending:
            _pending.pop(0)
        return dest
    last = None
    for _ in range(2):
        try:
            _push(root, [(src, dest), (led, f"{FOLDER}/{rid}/paid_ledger.jsonl")], f"Keep paid {kind}: {rel}")
            if _pending:
                _pending.pop(0)
            return dest
        except Exception as exc:  # noqa: BLE001
            last = exc
    raise NotSaved(f"paid {kind} {rel} could not be saved to {BRANCH}: {last}")


def read_ledger(root: Path | None = None) -> list[dict]:
    led = ledger_path(root)
    if not led.exists():
        return []
    return [json.loads(line) for line in led.read_text(encoding="utf-8").splitlines() if line.strip()]


def verify(published: int) -> int:
    entries = read_ledger()
    if not entries:
        print("paid_outputs: no paid calls this run.")
        return 0
    usd = sum(e.get("usd") or 0 for e in entries)
    if published > 0:
        print(f"paid_outputs: {len(entries)} paid outputs (~${usd:.2f} counted) and {published} published.")
        mark_published()
        return 0
    print("::error::PAID AND PUBLISHED NOTHING. This run spent on Gemini and published nothing.", file=sys.stderr)
    print(f"paid_outputs: {len(entries)} paid outputs (~${usd:.2f} counted) are kept on branch "
          f"{BRANCH}, folder {FOLDER}/{entries[-1]['run']}/. The next run must restore and use them "
          f"(paid_outputs.py restore {entries[-1]['run']}) before spending anything new.", file=sys.stderr)
    for e in entries:
        print(f"  {e['kind']:<8} {e.get('model') or '':<28} {e['file']}", file=sys.stderr)
    return 3


def _count_file(root: Path | None = None) -> Path:
    return (root or _root()) / "out" / "paid" / f"{run_id()}.published"


def published_count(root: Path | None = None) -> int:
    try:
        return int(_count_file(root).read_text(encoding="utf-8").split()[0])
    except (OSError, ValueError, IndexError):
        return 0


def count_published(n: int = 1) -> None:
    """upload_post_rest.py calls this for every post the provider accepted. Never raises."""
    try:
        root = _root()
        f = _count_file(root)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f"{published_count(root) + n}\n", encoding="utf-8")
        mark_published()
    except Exception as exc:  # noqa: BLE001
        print(f"paid_outputs: could not count a published post ({exc}).", file=sys.stderr)


def mark_published() -> None:
    """Called when this run published. The kept assets stay; the marker stops the next run from
    carrying them forward. Pushed again only when the ledger grew since the last marker."""
    root = _root()
    entries = read_ledger(root)
    if not entries or os.environ.get("PAID_OUTPUTS_OFFLINE") == "1":
        return
    rid = run_id()
    seen = root / "out" / "paid" / f"{rid}.marked"
    try:
        if int(seen.read_text(encoding="utf-8").strip() or 0) >= len(entries):
            return
    except (OSError, ValueError):
        pass
    with tempfile.TemporaryDirectory() as tmp:
        m = Path(tmp) / "PUBLISHED"
        m.write_text(dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds") + "\n")
        try:
            _push(root, [(m, f"{FOLDER}/{rid}/PUBLISHED")], f"Paid assets of {rid} published")
            seen.write_text(f"{len(entries)}\n", encoding="utf-8")
        except Exception as exc:  # noqa: BLE001
            print(f"paid_outputs: could not mark {rid} published ({exc}); its assets stay kept.", file=sys.stderr)


def latest_unpublished(root: Path | None = None) -> str | None:
    """The newest run folder on the paid-assets branch that paid and never published."""
    root = root or _root()
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    if not tip_line:
        return None
    tip = tip_line.split()[0]
    _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}", check=False)
    names = _git(root, "ls-tree", "-r", "--name-only", tip, FOLDER, check=False).splitlines()
    runs: dict[str, bool] = {}
    for n in names:
        parts = n.split("/")
        if len(parts) >= 3:
            runs.setdefault(parts[1], False)
            if parts[-1] == "PUBLISHED":
                runs[parts[1]] = True
    waiting = sorted(r for r, done in runs.items() if not done and r != run_id())
    return waiting[-1] if waiting else None


def restore(rid: str | None, to: Path) -> int:
    root = _root()
    tip_line = _git(root, "ls-remote", "origin", f"refs/heads/{BRANCH}", check=False)
    if not tip_line:
        print("paid_outputs: nothing kept yet.")
        return 0
    tip = tip_line.split()[0]
    _git(root, "fetch", "-q", "--depth=1", "origin", f"refs/heads/{BRANCH}")
    if not rid:
        rid = latest_unpublished(root)
        if not rid:
            print("paid_outputs: every run that paid also published. Nothing to carry forward.")
            return 0
    tar = subprocess.run(["git", "archive", tip, f"{FOLDER}/{rid}"], cwd=root, capture_output=True, check=True).stdout
    to.mkdir(parents=True, exist_ok=True)
    subprocess.run(["tar", "-x", "-C", str(to)], input=tar, check=True)
    print(f"paid_outputs: restored {FOLDER}/{rid} into {to}")
    return 0


def scan(root: Path | None = None) -> list[str]:
    """Every line of code, outside this module and its test, that can reach a video model."""
    root = root or _root()
    hits = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix not in SCAN_SUFFIXES or p.stat().st_size > 2_000_000:
            continue
        parts = set(p.relative_to(root).parts)
        if parts & SCAN_SKIP:
            continue
        if p.name in SCAN_ALLOW or p.name.endswith("_test.py") or p.name.startswith("test_"):
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if SCAN_CALL.search(line) and "refuse" not in line and not line.lstrip().startswith("#"):
                hits.append(f"{p.relative_to(root)}:{n}: {line.strip()[:120]}")
        if p.suffix in CODE_SUFFIXES and GEMINI_HOST.search(text) and "paid_outputs" not in text:
            hits.append(f"{p.relative_to(root)}: calls Gemini without the paid_outputs guard")
    return hits


def self_test() -> int:
    bad = 0

    def ok(label: str, cond: bool) -> None:
        nonlocal bad
        print(f"  {'ok  ' if cond else 'FAIL'}  {label}")
        bad += 0 if cond else 1

    for name in ("veo-3.1-generate-preview", "gemini-omni-1.1-flash",
                 "https://generativelanguage.googleapis.com/v1beta/models/veo-3:predictLongRunning"):
        try:
            refuse(name)
            ok(f"refuses {name}", False)
        except Refused:
            ok(f"refuses {name}", True)
    try:
        refuse_request("https://x/v1beta/interactions", {"model": "veo-3.1-generate-preview"})
        ok("refuses a video model named in the request body", False)
    except Refused:
        ok("refuses a video model named in the request body", True)
    try:
        refuse_request("https://x/v1beta/models/gemini-3.8-flash:generateContent",
                       {"generationConfig": {"responseModalities": ["VIDEO"]}})
        ok("refuses VIDEO output from any model", False)
    except Refused:
        ok("refuses VIDEO output from any model", True)
    try:
        refuse_request("https://x/v1beta/models/gemini-3-pro-image:generateContent",
                       {"contents": [{"parts": [{"text": "A painted map of Cook Inlet, Nikiski labeled"}]}]})
        ok("refuses an image model asked to paint a map", False)
    except Refused:
        ok("refuses an image model asked to paint a map", True)
    try:
        refuse_request("https://x/v1beta/models/gemini-3-pro-image:generateContent",
                       {"contents": [{"parts": [{"text": "A welder checks a cable reel in a warehouse"}]}]})
        refuse_request("https://x/v1beta/models/gemini-3.1-flash-tts-preview:generateContent",
                       {"contents": [{"parts": [{"text": "Nikiski sits north of Kenai."}]}],
                        "generationConfig": {"responseModalities": ["AUDIO"]}})
        ok("allows an image with no geography, and a voice line that names places", True)
    except Refused:
        ok("allows an image with no geography, and a voice line that names places", False)
    for name in ("gemini-3.1-flash-tts-preview", "lyria-3-clip-preview", "gemini-3-pro-image", "gemini-3.8-flash"):
        try:
            refuse(name)
            ok(f"allows {name}", True)
        except Refused:
            ok(f"allows {name}", False)
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["PAID_OUTPUTS_OFFLINE"] = "1"
        os.environ["PAID_LEDGER"] = str(Path(tmp) / "ledger.jsonl")
        outer_rid = os.environ.get("PAID_RUN_ID")
        os.environ["PAID_RUN_ID"] = f"{PREFIX}-self-test"     # never names the real run
        f = Path(tmp) / "take1.wav"
        f.write_bytes(b"RIFF")
        ok("a stubbed call (no paid bytes) keeps nothing", keep(f, "voice", "stub") is None and not read_ledger())
        paid("gemini-3.1-flash-tts-preview")
        try:
            may_spend("gemini-3.1-flash-tts-preview")
            ok("no paid call while an output is unkept", False)
        except NotSaved:
            ok("no paid call while an output is unkept", True)
        keep(f, "voice", "gemini-3.1-flash-tts-preview", 0.02)
        ok("a paid output is written to the ledger", len(read_ledger()) == 1 and unkept() == 0)
        try:
            may_spend("gemini-3.1-flash-tts-preview")
            ok("paid calls may go on once the output is kept", True)
        except NotSaved:
            ok("paid calls may go on once the output is kept", False)
        try:
            may_spend("https://x/v1beta/models/veo-3.1:predictLongRunning")
            ok("may_spend refuses a video model", False)
        except Refused:
            ok("may_spend refuses a video model", True)
        ok("paid and published nothing fails loudly", verify(0) == 3)
        ok("paid and published passes", verify(1) == 0)
        here = Path.cwd()
        os.environ.pop("PAID_RUN_ID")
        box = Path(tmp) / "container"
        box.mkdir()
        try:
            os.chdir(box)
            first = run_id()
            ok("reading the run id leaves no file", not (box / "out" / "paid" / "RUN_ID").exists()
               and first.startswith(PREFIX + "-"))
            made = run_id(create=True)
            ok("a write names the run once and every later process shares it",
               (box / "out" / "paid" / "RUN_ID").is_file() and run_id() == made)
            count_published()
            count_published()
            ok("accepted posts are counted for verify", published_count() == 2)
        finally:
            os.chdir(here)
            if outer_rid is not None:
                os.environ["PAID_RUN_ID"] = outer_rid
        os.environ.pop("PAID_OUTPUTS_OFFLINE")
        os.environ.pop("PAID_LEDGER")
        d = Path(tmp) / "repo"
        (d / "scripts").mkdir(parents=True)
        (d / "scripts" / "clip.py").write_text('URL = BASE + "/models/veo-3:predictLongRunning"\n')
        (d / "scripts" / "voice.py").write_text('MODEL = "gemini-3.1-flash-tts-preview"\n')
        (d / "scripts" / "guard.py").write_text('if "veo" in u or "omni" in u: raise SystemExit\n')
        (d / "scripts" / "omni.py").write_text('MODEL = "gemini-omni-1.1-flash"\n')
        (d / "scripts" / "raw.py").write_text('U = "https://generativelanguage.googleapis.com/v1beta"\n')
        (d / "scripts" / "ok.py").write_text('import paid_outputs\nU = "https://generativelanguage.googleapis.com/v1"\n')
        hits = scan(d)
        ok("scan finds video calls and passes a guard", any("clip.py" in h for h in hits)
           and any("omni.py" in h for h in hits) and not any("guard.py" in h for h in hits))
        ok("scan fails a Gemini caller that skips the guard", any("raw.py" in h for h in hits)
           and not any("ok.py" in h for h in hits) and len(hits) == 3)
    hits = scan()
    ok("this repository has no code that can reach a video model" + (": " + "; ".join(hits[:5]) if hits else ""), not hits)
    print("paid_outputs self-test:", "PASS" if not bad else f"{bad} FAILED")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    k = sub.add_parser("keep")
    k.add_argument("path")
    k.add_argument("--kind", required=True)
    k.add_argument("--model", default="")
    k.add_argument("--usd", type=float)
    v = sub.add_parser("verify")
    v.add_argument("--published", type=int, default=None)
    sub.add_parser("start")
    r = sub.add_parser("restore")
    r.add_argument("run", nargs="?")
    r.add_argument("--to", default=".")
    sub.add_parser("scan")
    sub.add_parser("published")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd == "keep":
        refuse(a.model)
        print(keep(a.path, a.kind, a.model, a.usd, force=True))
        return 0
    if a.cmd == "verify":
        return verify(published_count() if a.published is None else a.published)
    if a.cmd == "start":
        start()
        return 0
    if a.cmd == "restore":
        return restore(a.run, Path(a.to))
    if a.cmd == "published":
        mark_published()
        return 0
    if a.cmd == "scan":
        hits = scan()
        for h in hits:
            print(h)
        return 1 if hits else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())

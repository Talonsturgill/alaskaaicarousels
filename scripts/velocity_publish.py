#!/usr/bin/env python3
"""Publish one velocity edition to every Alaska platform and read it back, the same way every night.

On December 10th, 2026 the run built its manifests with a scratch script, posted one batch from the
wrong folder (nine "media file missing" refusals), and checked every caption back by hand. This is
that work as one tool, run from anywhere, so the orchestrator spends its attention on the films.

  python3 scripts/velocity_publish.py manifests --edition 2026-12-11-velocity-1 [--format film|art]
      [--fallback gate_refused|no_voice|render_failed] [--video reel.mp4] [--square reel_square.mp4]
      [--x-not-before 2026-12-12T05:00:00Z]
  python3 scripts/velocity_publish.py send --edition E [--dry-run] [--only x,linkedin]
  python3 scripts/velocity_publish.py readback --edition E      # writes readback.json and lands.json

Captions come from out/velocity/<edition>/captions/<platform>.txt (plus youtube_title, pinterest_title
and linkedin_comment). Every upload goes through scripts/upload_post_rest.py, which keeps every gate:
caption gate, story guard, human pace, format mix, the room's verdict and the sound and motion checks.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLATFORMS = ["linkedin", "facebook", "instagram", "tiktok", "youtube", "x", "threads", "bluesky", "telegram", "pinterest"]
SQUARE = {"linkedin", "x", "telegram"}
WIDE_ART = {"x", "telegram"}
LINKEDIN_PAGE = "117084989"
FACEBOOK_PAGE = "2003130316607965"
PIN_BOARD = "257760847362320801"   # the brand board the helper accepts for an Alaska pin


def edition_dir(ed: str) -> Path:
    return REPO / "out" / "velocity" / ed


def slot_of(ed: str) -> str:
    m = re.search(r"-velocity-([123])$", ed)
    if not m:
        raise SystemExit(f"velocity_publish: {ed} is not <date>-velocity-<1..3>")
    return f"velocity_{m.group(1)}"


def media(*paths: Path) -> list[dict]:
    return [{"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]


def released_video(d: Path) -> Path | None:
    """The file the room released or passed for this edition (the cut JSON names it), else reel.mp4."""
    for f in sorted((d.parent.parent / d.name / "room" / "notes").glob("cut-*.json"), reverse=True) \
            if (d.parent.parent / d.name / "room" / "notes").is_dir() else []:
        try:
            r = json.loads(f.read_text())
        except ValueError:
            continue
        v = (r.get("released") or {}).get("video") if r.get("released_at_cap") else (r.get("video") if r.get("pass") else None)
        if v and Path(v).is_file():
            return Path(v)
    return d / "reel.mp4" if (d / "reel.mp4").is_file() else None


def manifests(ed: str, fmt: str = "film", fallback: str | None = None, video: Path | None = None,
              square: Path | None = None, x_not_before: str | None = None) -> list[Path]:
    d = edition_dir(ed)
    caps = d / "captions"
    cap = lambda p: (caps / f"{p}.txt").read_text().strip()
    out = d / "manifests"
    out.mkdir(parents=True, exist_ok=True)
    base = {"repository": "Talonsturgill/alaskaaicarousels", "edition_id": ed, "user": "alaska_ai",
            "placement": "feed", "segment_index": 0, "slot": slot_of(ed)}
    tall = video or released_video(d)
    sq = square or (d / "reel_square.mp4")
    if fmt == "film" and (not tall or not tall.is_file() or not sq.is_file()):
        raise SystemExit(f"velocity_publish: the film needs {tall} and {sq}")
    if fmt == "art" and fallback not in ("gate_refused", "no_voice", "render_failed"):
        raise SystemExit("velocity_publish: a photo post names its fallback (no_voice or render_failed; gate_refused "
                         "only from an older ladder)")
    route = {}
    try:
        r = subprocess.run([sys.executable, str(REPO / "scripts" / "pinterest_route.py"), ed], capture_output=True,
                           text=True, cwd=REPO, timeout=60)
        route = json.loads(r.stdout or "{}")
    except (ValueError, subprocess.TimeoutExpired):
        pass
    written = []
    for p in PLATFORMS:
        if fmt == "art" and p == "youtube":
            continue               # YouTube takes video only
        m = dict(base, platform=p)
        opts: dict = {}
        if p == "pinterest":
            m.update(media_type="photos", media=media(d / "pin.jpg"), title=cap("pinterest_title"))
            opts.update(pinterest_description=cap("pinterest"), pinterest_board_id=PIN_BOARD)
            if route.get("link"):
                opts["pinterest_link"] = route["link"]
        elif fmt == "film":
            m.update(media_type="video", media=media(sq if p in SQUARE else tall),
                     title=cap("youtube_title" if p == "youtube" else p))
        else:
            m.update(media_type="photos", media=media(d / ("art_wide.png" if p in WIDE_ART else "art_tall.png")),
                     title=cap(p), fallback=fallback)
        if p == "linkedin":
            opts.update(target_linkedin_page_id=LINKEDIN_PAGE, first_comment=cap("linkedin_comment"))
        if p == "facebook":
            opts["facebook_page_id"] = FACEBOOK_PAGE
        if p == "youtube":
            opts.update(youtube_title=cap("youtube_title"), youtube_description=cap("youtube"), privacyStatus="public")
        if p == "tiktok" and fmt == "art":
            m["title"] = cap("tiktok").split("\n")[0][:90]
            opts["tiktok_description"] = cap("tiktok")
        if p == "x" and x_not_before:
            m["not_before"] = x_not_before
        if opts:
            m["options"] = opts
        f = out / f"{p}.json"
        f.write_text(json.dumps(m, indent=1))
        written.append(f)
    return written


def send(ed: str, dry_run: bool = False, only: list[str] | None = None) -> list[dict]:
    d = edition_dir(ed)
    rec = d / "receipts"
    rec.mkdir(parents=True, exist_ok=True)
    rows = []
    for f in sorted((d / "manifests").glob("*.json")):
        p = f.stem
        if only and p not in only:
            continue
        cmd = [sys.executable, str(REPO / "scripts" / "upload_post_rest.py"), "upload", "--manifest", str(f),
               "--receipt-dir", str(rec)] + (["--dry-run"] if dry_run else [])
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=REPO)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        try:
            j = json.loads(last)
            rows.append({"platform": p, "ok": r.returncode == 0, "state": j.get("state") or ("DRY" if dry_run else ""),
                         "job_id": j.get("job_id"), "scheduled": j.get("scheduled_date") or (j.get("fields") or {}).get("scheduled_date"),
                         "human_pace": (j.get("human_pace") or {}).get("to")})
        except ValueError:
            rows.append({"platform": p, "ok": False, "error": (r.stdout + r.stderr).strip()[-400:]})
    return rows


def _read(kind: str) -> list[dict]:
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "upload_post_rest.py"), "read", kind] +
                       (["--query", "page=1", "--query", "limit=100"] if kind == "history" else []),
                       capture_output=True, text=True, cwd=REPO)
    try:
        resp = json.loads(r.stdout).get("response") or {}
    except ValueError:
        return []
    return resp.get("scheduled_posts") or resp.get("history") or []


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", str(t or "")).strip()


def readback(ed: str) -> dict:
    """{platform: "ok" | why} by job id against the scheduled list, history and the request status."""
    d = edition_dir(ed)
    sched = {r["job_id"]: norm(json.dumps(r.get("platform_content") or {}) + " " + str(r.get("title") or ""))
             for r in _read("scheduled") if r.get("job_id")}
    hist = {r["job_id"]: (norm(r.get("post_caption")), r.get("error_message")) for r in _read("history") if r.get("job_id")}
    out, lands = {}, {}
    for f in sorted((d / "receipts").glob("*.json")):
        rc = json.loads(f.read_text())
        p, job = rc["identity"]["platform"], rc.get("job_id")
        want = norm((d / "captions" / ("pinterest_title" if p == "pinterest" else
                                         "youtube_title" if p == "youtube" else p)).with_suffix(".txt").read_text())[:60]
        lands[p] = rc.get("scheduled_date") or (rc.get("started_at") or "")[:19] + "Z"
        if job in sched:
            hay = sched[job].replace("\\n", " ").replace('\\"', '"')
            out[p] = "ok" if norm(want) in norm(hay) or want[:40] in hay else "caption differs in the schedule"
        elif job in hist:
            cap_, err = hist[job]
            out[p] = f"failed: {err}" if err else ("ok" if want[:40] in cap_ or p == "pinterest" else "caption differs")
        else:
            r = subprocess.run([sys.executable, str(REPO / "scripts" / "upload_post_rest.py"), "read", "status",
                                "--query", f"request_id={rc.get('request_id')}"], capture_output=True, text=True, cwd=REPO)
            try:
                res = (json.loads(r.stdout).get("response") or {}).get("results") or []
            except ValueError:
                res = []
            got = next((x for x in res if x.get("job_id") == job), None)
            if got and not got.get("error_message"):
                out[p] = "ok" if want[:40] in norm(got.get("post_caption")) or p == "pinterest" else "caption differs"
            else:
                out[p] = f"not found yet ({(got or {}).get('error_message') or 'no status'})"
    (d / "readback.json").write_text(json.dumps(out, indent=1))
    (d / "lands.json").write_text(json.dumps(lands, indent=1))
    return {"readback": out, "lands": lands}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifests")
    m.add_argument("--edition", required=True)
    m.add_argument("--format", default="film", choices=("film", "art"))
    m.add_argument("--fallback")
    m.add_argument("--video", type=Path)
    m.add_argument("--square", type=Path)
    m.add_argument("--x-not-before")
    s = sub.add_parser("send")
    s.add_argument("--edition", required=True)
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--only")
    r = sub.add_parser("readback")
    r.add_argument("--edition", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "manifests":
        for f in manifests(a.edition, a.format, a.fallback, a.video, a.square, a.x_not_before):
            print(f)
        return 0
    if a.cmd == "send":
        rows = send(a.edition, a.dry_run, a.only.split(",") if a.only else None)
        print(json.dumps(rows, indent=1))
        return 0 if all(r.get("ok") for r in rows) else 1
    res = readback(a.edition)
    print(json.dumps(res, indent=1))
    return 0 if all(v == "ok" for v in res["readback"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())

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
  python3 scripts/velocity_publish.py publish --edition E [--format art --fallback F]
      [--alert breaking:2026-12-18] [--reserve carousel]

`publish` is the whole of Phase 4 for one edition in one command (owner, December 17th, 2026: the
cost of a run is architecture). It refuses an edition whose film_review.json has not passed,
reads which platforms are connected, counts X live (history and the scheduled list) and takes the
slot or not_before velocity.py x-room gives, writes the manifests, dry-runs every platform, sends
every platform that passed (Telegram first for an alert), reads every caption back and prints at
most a dozen lines. A refused platform never stops another one. Read DAILY SOCIAL DELIVERY only
for a line this command prints that names a refusal you cannot fix in the caption files.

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
              square: Path | None = None, x_not_before: str | None = None, x_slot: str | None = None,
              alert: dict | None = None, skip: set | frozenset = frozenset()) -> list[Path]:
    d = edition_dir(ed)
    caps = d / "captions"
    cap = lambda p: (caps / f"{p}.txt").read_text().strip()
    out = d / "manifests"
    out.mkdir(parents=True, exist_ok=True)
    base = {"repository": "Talonsturgill/alaskaaicarousels", "edition_id": ed, "user": "alaska_ai",
            "placement": "feed", "segment_index": 0, "slot": slot_of(ed)}
    tall = video or released_video(d)
    # The square cut follows the released tall cut (film_r3.mp4 -> film_r3_square.mp4); reel_square.mp4 is
    # the older name. December 23rd, 2026: a cut released at the cap had only film_r3_square.mp4.
    paired = tall.with_name(f"{tall.stem}_square.mp4") if tall else None
    sq = square or (paired if paired and paired.is_file() else d / "reel_square.mp4")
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
    for stale in out.glob("*.json"):
        stale.unlink()             # a platform skipped tonight never sends last attempt's manifest
    for p in PLATFORMS:
        if fmt == "art" and p == "youtube":
            continue               # YouTube takes video only
        if p in skip:
            continue               # not connected now (upload_post_rest.py connected)
        m = dict(base, platform=p)
        if alert:
            m["alert"] = alert
        opts: dict = {}
        if p == "pinterest":
            m.update(media_type="photos", media=media(d / "pin.jpg" if (d / "pin.jpg").is_file() else d / "pin-01.jpg"), title=cap("pinterest_title"))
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
        if p == "x" and x_slot:
            m["slot"] = x_slot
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
    files = sorted((d / "manifests").glob("*.json"))
    # An alert posts on Telegram first; the helper refuses the rest until Telegram is claimed.
    files.sort(key=lambda f: f.stem != "telegram")
    for f in files:
        p = f.stem
        if only and p not in only:
            continue
        cmd = [sys.executable, str(REPO / "scripts" / "upload_post_rest.py"), "upload", "--manifest", str(f),
               "--receipt-dir", str(rec)] + (["--dry-run"] if dry_run else [])
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=REPO)
        last = (r.stdout.strip().splitlines() or [""])[-1]
        try:
            j = json.loads(last)
            state = j.get("state") or ""
            # upload exits 3 on ACCEPTED (reconcile later), 0 on DRY_RUN; both are a clean send.
            rows.append({"platform": p, "ok": state == ("DRY_RUN" if dry_run else "ACCEPTED"), "state": state,
                         "job_id": j.get("job_id"), "scheduled": j.get("scheduled_date") or (j.get("fields") or {}).get("scheduled_date"),
                         "human_pace": (j.get("human_pace") or {}).get("to")})
        except ValueError:
            rows.append({"platform": p, "ok": False, "error": (r.stdout + r.stderr).strip()[-400:]})
    return rows


def _run_json(args: list[str]) -> dict:
    r = subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=REPO, timeout=300)
    try:
        return json.loads(r.stdout or "{}")
    except ValueError:
        return {}


def already_sent(ed: str) -> set:
    """Platforms of this edition with an ACCEPTED receipt: a re-run of publish never resends them."""
    out = set()
    for f in (edition_dir(ed) / "receipts").glob("*.json"):
        try:
            rc = json.loads(f.read_text())
        except ValueError:
            continue
        if rc.get("state") == "ACCEPTED":
            out.add((rc.get("identity") or {}).get("platform"))
    return out - {None}


def review_problems(ed: str, fmt: str) -> list[str]:
    """The AI tells review (film_review.json) must pass, or have reached its round cap, before any
    platform is sent (MACHINE_QUEUE, No.139: velocity-1 posted before its review failed)."""
    sys.path.insert(0, str(REPO / "scripts"))
    import velocity
    rev = edition_dir(ed) / "film_review.json"
    post = {"format": fmt, "film_review": str(rev), "made_by": {"art": "-", "copy": "-"}}
    return [e for e in velocity.quality_problems(post) if e.startswith(("film_review", "missing film_review"))]


def skipped_platforms() -> dict:
    """{platform: why} for Threads, Bluesky, Pinterest and Telegram when they cannot post now."""
    st = _run_json([str(REPO / "scripts" / "upload_post_rest.py"), "connected",
                    "--repository", "Talonsturgill/alaskaaicarousels"])
    if not st:
        return {p: "connected read failed" for p in ("threads", "bluesky", "pinterest", "telegram")}
    return {p: (v or {}).get("reason") or (v or {}).get("state", "?") for p, v in st.items()
            if p in PLATFORMS and (v or {}).get("state") != "CONNECTED"}


def x_plan(ed: str, reserve: list[str]) -> dict:
    """velocity.py x-room on a live read of history (two pages) and the scheduled list."""
    sys.path.insert(0, str(REPO / "scripts"))
    import velocity
    d = edition_dir(ed) / "x_room"
    d.mkdir(parents=True, exist_ok=True)
    reads = {}
    for name, extra in (("history1", ["history", "--query", "page=1", "--query", "limit=100"]),
                        ("history2", ["history", "--query", "page=2", "--query", "limit=100"]),
                        ("scheduled", ["scheduled"])):
        reads[name] = _run_json([str(REPO / "scripts" / "upload_post_rest.py"), "read", *extra])
        (d / f"{name}.json").write_text(json.dumps(reads[name]))
    if not reads["history1"] or not reads["scheduled"]:
        return {"room": False, "do": "history or scheduled read failed; run publish again"}
    hist = velocity.rows(reads["history1"]) + velocity.rows(reads["history2"] or {})
    n = int(slot_of(ed)[-1])
    return velocity.x_room(hist, velocity.rows(reads["scheduled"]), n, reserve=tuple(reserve))


def publish(ed: str, fmt: str = "film", fallback: str | None = None, alert: dict | None = None,
            reserve: list[str] | None = None) -> tuple[int, list[str]]:
    """Phase 4 for one edition. Returns (exit code, the lines to print)."""
    lines = []
    probs = review_problems(ed, fmt)
    if probs:
        return 2, ["NOT SENT: the AI tells review has not passed (send nothing until it does):"] + \
            [f"  {p}" for p in probs[:6]]
    done = already_sent(ed)
    skip = {**skipped_platforms(), **{p: "already sent" for p in done}}
    xp = {"room": True, "slot": "already sent"} if "x" in done else x_plan(ed, reserve or [])
    if not xp.get("room"):
        lines.append(f"x: no room now ({xp.get('do', 'x-room refused')}); X held, every other platform sent")
        skip = {**skip, "x": "no X room in 72 hours"}
    x_slot = xp.get("slot") if xp.get("room") and not xp.get("deferred") else None
    x_nb = xp.get("not_before") if xp.get("deferred") else None
    manifests(ed, fmt, fallback, x_not_before=x_nb, x_slot=x_slot, alert=alert, skip=set(skip))
    for p, why in sorted(skip.items()):
        if p != "x" and p not in done:
            lines.append(f"{p}: skipped, not connected ({why})")
    dry = send(ed, dry_run=True)
    refused = [r for r in dry if not r.get("ok")]
    for r in refused:
        (edition_dir(ed) / "manifests" / f"{r['platform']}.json").unlink(missing_ok=True)
        lines.append(f"{r['platform']}: REFUSED at dry run, fix captions/{r['platform']}.txt and run publish again: "
                     f"{(r.get('error') or r.get('state') or '')[-300:]}")
    sent = send(ed)
    for r in sent:
        if not r.get("ok"):
            lines.append(f"{r['platform']}: send not clean ({r.get('state') or r.get('error', '')[-300:]}); "
                         "reconcile its receipt, never resend")
    rb = readback(ed)["readback"] if (sent or done) else {}
    bad = {p: v for p, v in rb.items() if v != "ok"}
    for p, v in bad.items():
        lines.append(f"{p}: read-back {v}")
    ok = sorted(done) + [r["platform"] for r in sent if r.get("ok")]
    head = (f"{ed}: sent {len(ok)} ({', '.join(ok)}); read back ok {sum(v == 'ok' for v in rb.values())}"
            + (f"; X {'deferred to ' + x_nb if x_nb else 'slot ' + str(xp.get('slot'))}" if xp.get("room") else ""))
    summary = {"edition": ed, "sent": ok, "skipped": skip, "refused": [r["platform"] for r in refused],
               "readback": rb, "x": xp}
    (edition_dir(ed) / "publish.json").write_text(json.dumps(summary, indent=1))
    code = 0 if (not refused and not bad and all(r.get("ok") for r in sent) and xp.get("room")) else 1
    return code, [head] + lines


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
    pb = sub.add_parser("publish")
    pb.add_argument("--edition", required=True)
    pb.add_argument("--format", default="film", choices=("film", "art"))
    pb.add_argument("--fallback")
    pb.add_argument("--alert", help="kind:YYYY-MM-DD, kind one of deadline, window-open, breaking")
    pb.add_argument("--reserve", action="append", default=[], help="carousel in PHASE 4.6")
    a = ap.parse_args(argv)
    if a.cmd == "publish":
        alert = None
        if a.alert:
            kind, _, date = a.alert.partition(":")
            if kind not in ("deadline", "window-open", "breaking") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
                raise SystemExit("velocity_publish: --alert is kind:YYYY-MM-DD")
            alert = {"kind": kind, "date": date}
        code, lines = publish(a.edition, a.format, a.fallback, alert, a.reserve)
        print("\n".join(lines[:12]))
        return code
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

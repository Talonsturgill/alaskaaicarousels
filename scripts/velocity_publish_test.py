"""Offline tests for velocity_publish.py publish: no network, no Upload-Post call."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import velocity_publish as vp  # noqa: E402

ED = "2026-12-18-velocity-2"


def setup(tmp: Path, review: dict | None):
    d = tmp / "out" / "velocity" / ED
    (d / "captions").mkdir(parents=True)
    for p in vp.PLATFORMS + ["youtube_title", "pinterest_title", "linkedin_comment"]:
        (d / "captions" / f"{p}.txt").write_text(f"caption for {p}")
    for f in ("reel.mp4", "reel_square.mp4", "pin.jpg"):
        (d / f).write_bytes(b"x")
    if review is not None:
        (d / "film_review.json").write_text(json.dumps(review))
    return d


def patch(tmp, sent_log, x_result, connected):
    vp.REPO = tmp
    vp.skipped_platforms = lambda: connected
    vp.x_plan = lambda ed, reserve: x_result

    def fake_send(ed, dry_run=False, only=None):
        files = sorted((vp.edition_dir(ed) / "manifests").glob("*.json"))
        files.sort(key=lambda f: f.stem != "telegram")
        rows = []
        for f in files:
            m = json.loads(f.read_text())
            if dry_run and m["platform"] == "bluesky":
                rows.append({"platform": "bluesky", "ok": False, "error": "BLOCKED: caption gate"})
                continue
            if not dry_run:
                sent_log.append(m)
            rows.append({"platform": m["platform"], "ok": True, "state": "DRY_RUN" if dry_run else "ACCEPTED"})
        return rows
    vp.send = fake_send
    vp.readback = lambda ed: {"readback": {m["platform"]: "ok" for m in sent_log}, "lands": {}}


def passing_review():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import velocity
    return {"rounds": 1, "checks": {k: "pass" for k in velocity.AI_TELLS}}


def main():
    ok = True

    def check(cond, msg):
        nonlocal ok
        if not cond:
            ok = False
            print("FAIL", msg)

    orig = (vp.REPO, vp.skipped_platforms, vp.x_plan, vp.send, vp.readback)
    real_review = vp.review_problems
    # 1. No passing review: nothing is sent.
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp, None)
        log = []
        patch(tmp, log, {"room": True, "slot": "velocity_2"}, {})
        vp.review_problems = lambda ed, fmt: ["missing film_review (stub)"]
        code, lines = vp.publish(ED)
        check(code == 2 and not log and "NOT SENT" in lines[0], f"unreviewed edition sent: {code} {lines}")
    vp.review_problems = real_review
    # 2. Reviewed, alert, Pinterest not connected, Bluesky refused at dry run, X deferred.
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp, passing_review())
        log = []
        patch(tmp, log, {"room": True, "deferred": True, "slot": "velocity_2",
                         "not_before": "2026-12-19T18:00:00Z"}, {"pinterest": "NO_BOARD"})
        vp.review_problems = lambda ed, fmt: []
        code, lines = vp.publish(ED, alert={"kind": "breaking", "date": "2026-12-18"})
        sent = [m["platform"] for m in log]
        check(sent and sent[0] == "telegram", f"telegram not first: {sent}")
        check("pinterest" not in sent and "bluesky" not in sent, f"skipped or refused platform sent: {sent}")
        check(len(sent) == 8, f"expected 8 sent, got {sent}")
        x = next(m for m in log if m["platform"] == "x")
        check(x.get("not_before") == "2026-12-19T18:00:00Z" and x["slot"] == "velocity_2", f"x defer wrong: {x}")
        check(all(m.get("alert") == {"kind": "breaking", "date": "2026-12-18"} for m in log), "alert missing")
        check(code == 1 and any("bluesky: REFUSED" in l for l in lines), f"refusal not reported: {lines}")
        check(any("pinterest: skipped" in l for l in lines), f"skip not reported: {lines}")
        check(len(lines) <= 12, "too many lines")
        summary = json.loads((vp.edition_dir(ED) / "publish.json").read_text())
        check(summary["refused"] == ["bluesky"], f"summary wrong: {summary}")
    # 3. X has room in a later slot: the X manifest takes that slot only.
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp, passing_review())
        log = []
        patch(tmp, log, {"room": True, "slot": "velocity_3"}, {})
        code, lines = vp.publish(ED)
        slots = {m["platform"]: m["slot"] for m in log}
        check(slots.get("x") == "velocity_3" and slots.get("linkedin") == "velocity_2", f"slots wrong: {slots}")
        check(code == 1, "bluesky refusal should keep exit 1")
    # 3b. A re-run after a fix sends only what is not already sent.
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        d = setup(tmp, passing_review())
        (d / "receipts").mkdir()
        for p in vp.PLATFORMS:
            if p != "bluesky":
                (d / "receipts" / f"{p}.json").write_text(json.dumps({"state": "ACCEPTED", "identity": {"platform": p}}))
        log = []
        patch(tmp, log, {"room": True, "slot": "velocity_2"}, {})
        vp.send = (lambda inner: (lambda ed, dry_run=False, only=None: [
            dict(r, ok=True) for r in inner(ed, dry_run, only)]))(vp.send)
        code, lines = vp.publish(ED)
        check([m["platform"] for m in log] == ["bluesky"], f"re-run resent: {[m['platform'] for m in log]}")
        check(code == 0, f"clean re-run should exit 0: {code} {lines}")
    vp.review_problems = real_review
    # 4. The real review check reads film_review.json.
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp, {"rounds": 1, "checks": {}})
        vp.REPO = tmp
        check(vp.review_problems(ED, "film"), "empty review passed")
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        setup(tmp, passing_review())
        vp.REPO = tmp
        check(not vp.review_problems(ED, "film"), f"passing review refused: {vp.review_problems(ED, 'film')}")
    vp.REPO, vp.skipped_platforms, vp.x_plan, vp.send, vp.readback = orig
    print("velocity_publish_test PASS" if ok else "velocity_publish_test FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

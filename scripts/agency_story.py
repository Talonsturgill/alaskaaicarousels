#!/usr/bin/env python3
"""The agency story lane: which new agency AI finds become a story today.

Owner, December 2nd, 2026, on a call: "as we continue to have our data set
built out through like the agency stuff, when you see stuff like that, like if
something comes through and it's new, then just do a story on it and post it
everywhere." Fully autonomous, no review step, Alaska AI only.

The lane's run instructions are prompts/agency_story_routine.md. This script
is the part of that lane that has to be a guarantee rather than a judgement:

  candidates   reads ledger/agency_ai.json (the verified record) and
               ledger/agency_watch.json (what the cron sweep found), drops
               everything already covered, passed on, or present before the
               lane existed, applies the newsworthiness floor below, and
               prints a ranked shortlist with the reason each one cleared.
               It also prints whether today's story cap is spent.
  cover        records a published story. Refuses a second story on the same
               record or the same find, which is the never-repeat guarantee.
  pass         records a find the run read and judged not a story, with why,
               so it never comes back.
  ship         copies a finished deck's frames, PDF and records into
               stories/<edition>/, encodes the frames to WebP with the same
               encoder the daily runs use (scripts/ship_images.py), writes
               og.jpg, and writes 1080x1350 JPEG copies for social upload into
               a scratch directory you name. Frames only, never canvas layers.
  log          appends one line to the run log (outcome and a short note), so
               a daily check can see every run, including the quiet ones.
  --self-test  hermetic checks, run in CI.

The floor is deliberately a floor, not the editorial call. Anything below it
never reaches the run. Anything above it still has to survive the run's own
reading of the source and its "would an Alaska reporter write this up" test.

  a new verified record          any kind but spending clears. A spending
                                 record clears at 25,000 dollars in the
                                 checkbook.
  a new state notice naming AI   strong tier clears (a real solicitation,
                                 policy or rule). An unread notice clears as
                                 "read it first". Weak tier never clears.
  a new payment group            25,000 dollars or more, strong tier, at least
                                 one line the lane has not seen before.
  new money on a tracked record  100,000 dollars or more of new checkbook lines
                                 on a record that already has a story or was
                                 tracked before the lane, which is a follow-up.

Writes only ledger/agency_stories.json, and only through cover, pass and log.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RECORD = REPO / "ledger" / "agency_ai.json"
QUEUE = REPO / "ledger" / "agency_watch.json"
STORIES = REPO / "ledger" / "agency_stories.json"
STORY_ROOT = REPO / "stories"

SPENDING_FLOOR = 25000.0
PAYMENT_FLOOR = 25000.0
FOLLOWUP_FLOOR = 100000.0
DAILY_CAP = 2
RUN_LOG_KEEP = 120
AKST = timezone(timedelta(hours=-9))

EDITION_RE = re.compile(r"\d{4}-\d{2}-\d{2}-agency-[a-z0-9]+(?:-[a-z0-9]+)*")
ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{2,80}")
OUTCOMES = {"published", "none", "passed", "capped", "blocked", "partial"}

# The house copy rules the rest of the site enforces, checked here too so a
# story that would fail the site build is refused before it is recorded.
BANNED = (("—", "em dash"), ("–", "en dash"), (";", "semicolon"),
          (":", "colon"))
BANNED_WORDS = re.compile(r"\b(pattern|patterns|gap|gaps|matters|cannot)\b", re.I)


def akdate(now=None):
    return (now or datetime.now(timezone.utc)).astimezone(AKST).date()


def load(path, empty):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return empty


def save(path, data):
    Path(path).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def payment_matches(rule, p):
    """Same rule as agency_watch.payment_matches and agency_build.payment_matches."""
    if not rule:
        return False
    for field, want in (("vendor", rule.get("vendor")), ("department", rule.get("department"))):
        if want and want.lower() not in (p.get(field) or "").lower():
            return False
    need = rule.get("description_contains")
    if need and need.lower() not in (p.get("description") or "").lower():
        return False
    return bool(rule.get("vendor") or need)


def group_key(vendor, department, description):
    raw = "|".join((vendor or "", department or "", description or "")).lower()
    return "payments:" + hashlib.sha256(raw.encode()).hexdigest()[:16]


def empty_ledger():
    return {
        "_about": ("The agency story lane's memory. stories lists every agency AI find "
                   "that became a published story, by this lane or by the daily "
                   "carousel, so none is ever covered twice. passed lists finds a run "
                   "read and judged not a story. baseline is what was already on the "
                   "record when the lane started on December 2nd, 2026, which is not "
                   "new. runs is the log a daily check reads. Written only by "
                   "scripts/agency_story.py."),
        "baseline": {"date": "", "record_ids": [], "notice_ids": [], "payment_keys": []},
        "stories": [],
        "passed": [],
        "runs": [],
    }


def covered_sets(led):
    recs, keys, pays = set(), set(), set()
    for s in led.get("stories", []) + led.get("passed", []):
        if s.get("record_id"):
            recs.add(s["record_id"])
        keys.update(s.get("keys", []))
        pays.update(s.get("payment_keys", []))
    return recs, keys, pays


def candidates(record, queue, led, today, elsewhere=None):
    """The ranked shortlist. Pure, so the self-test can drive it.

    elsewhere is the coverage record's join of leads to every story Alaska AI
    already published, carousels and videos included (scripts/coverage.py).
    A find one of those already told is not new, so it drops below the bar
    with the story that told it. A followup is new money on a known record
    and is never dropped this way."""
    base = led.get("baseline") or {}
    base_recs = set(base.get("record_ids", []))
    base_notices = set(base.get("notice_ids", []))
    base_pays = set(base.get("payment_keys", []))
    cov_recs, cov_keys, cov_pays = covered_sets(led)
    seen_pays = base_pays | cov_pays
    recs = record.get("records", [])
    pays = queue.get("payments", [])
    not_ai = record.get("not_ai", {})
    out, below = [], []

    def total_for(rule):
        rows = [p for p in pays if payment_matches(rule, p)]
        return rows, round(sum(p["amount"] for p in rows), 2)

    # 1. New verified records.
    for r in recs:
        rid = r.get("id")
        if not rid or rid in base_recs or rid in cov_recs or f"record:{rid}" in cov_keys:
            continue
        rows, total = total_for(r.get("payment_match")) if r.get("payment_match") else ([], 0.0)
        item = {"key": f"record:{rid}", "type": "record", "record_id": rid,
                "title": r.get("title"), "agency": r.get("agency"), "kind": r.get("kind"),
                "status": r.get("status"), "checkbook_total": total,
                "notice_ids": r.get("notice_ids", []),
                "payment_keys": [p["key"] for p in rows],
                "sources": [s.get("url") for s in r.get("sources", [])],
                "first_seen": r.get("first_seen")}
        if r.get("kind") == "spending" and total < SPENDING_FLOOR:
            below.append(dict(item, why=f"spending record at ${total:,.2f}, under ${SPENDING_FLOOR:,.0f}"))
            continue
        item["why"] = (f"new verified {r.get('kind')} record"
                       + (f", ${total:,.2f} in the checkbook" if total else ""))
        item["rank"] = 0
        out.append(item)

    have_notices = {n for r in recs for n in r.get("notice_ids", [])}
    skip_n = set(not_ai.get("notices", []))
    # 2. New state notices that name AI and that no record holds yet.
    for n in queue.get("notices", []):
        nid = n.get("id")
        key = f"notice:{nid}"
        if (nid in have_notices or nid in skip_n or nid in base_notices or key in cov_keys):
            continue
        item = {"key": key, "type": "notice", "notice_id": nid, "title": n.get("title"),
                "agency": n.get("department"), "url": n.get("url"),
                "terms": n.get("terms", []), "found_in": n.get("found_in"),
                "first_seen": n.get("first_seen")}
        if n.get("tier") != "strong":
            below.append(dict(item, why="weak AI match, likely an acronym or a passing mention"))
            continue
        item["why"] = "new state notice whose own text names AI, verify and add a record first"
        item["rank"] = 1
        out.append(item)
    for p in queue.get("pending", []):
        nid = p.get("id")
        key = f"notice:{nid}"
        if nid in have_notices or nid in skip_n or nid in base_notices or key in cov_keys:
            continue
        if not p.get("feed_tier"):
            continue
        out.append({"key": key, "type": "unread_notice", "notice_id": nid,
                    "title": p.get("title"), "agency": p.get("department") or "",
                    "url": f"http://notice.alaska.gov/{nid}", "terms": p.get("feed_terms", []),
                    "first_seen": p.get("queued"), "rank": 2,
                    "why": "the feed names AI but the sweep could not open it, read it first"})

    # 3. New payment groups no record covers.
    rules = [r.get("payment_match") for r in recs if r.get("payment_match")]
    not_rules = not_ai.get("payment_rules", [])
    skip_p = set(not_ai.get("payments", []))
    groups = {}
    for p in pays:
        if (p.get("tier") != "strong" or p["key"] in skip_p
                or any(payment_matches(x, p) for x in rules + not_rules)):
            continue
        g = groups.setdefault((p["vendor"], p["department"], p["description"]), {
            "vendor": p["vendor"], "department": p["department"],
            "description": p["description"], "rows": []})
        g["rows"].append(p)
    for g in groups.values():
        key = group_key(g["vendor"], g["department"], g["description"])
        if key in cov_keys:
            continue
        fresh = [p for p in g["rows"] if p["key"] not in seen_pays]
        total = round(sum(p["amount"] for p in g["rows"]), 2)
        item = {"key": key, "type": "payments", "vendor": g["vendor"],
                "agency": g["department"], "description": g["description"],
                "count": len(g["rows"]), "checkbook_total": total,
                "payment_keys": [p["key"] for p in g["rows"]],
                "first_seen": min(p["first_seen"] for p in g["rows"])}
        if not fresh:
            continue
        if total < PAYMENT_FLOOR:
            below.append(dict(item, why=f"${total:,.2f} in payments, under ${PAYMENT_FLOOR:,.0f}"))
            continue
        item["why"] = (f"${total:,.2f} in {len(g['rows'])} checkbook "
                       f"{'payment' if len(g['rows']) == 1 else 'payments'} no record covers, "
                       "verify and add a spending record first")
        item["rank"] = 3
        out.append(item)

    # 4. Big new money on a record the lane already knows.
    for r in recs:
        rid = r.get("id")
        if not r.get("payment_match") or not (rid in base_recs or rid in cov_recs):
            continue
        rows, _ = total_for(r["payment_match"])
        fresh = [p for p in rows if p["key"] not in seen_pays]
        amt = round(sum(p["amount"] for p in fresh), 2)
        if not fresh:
            continue
        digest = hashlib.sha256(",".join(sorted(p["key"] for p in fresh)).encode()).hexdigest()[:12]
        item = {"key": f"followup:{rid}:{digest}", "type": "followup", "record_id": rid,
                "title": r.get("title"), "agency": r.get("agency"), "new_amount": amt,
                "payment_keys": [p["key"] for p in fresh],
                "first_seen": min(p["first_seen"] for p in fresh)}
        if amt < FOLLOWUP_FLOOR:
            below.append(dict(item, why=f"${amt:,.2f} of new payments on a tracked record, "
                                        f"under ${FOLLOWUP_FLOOR:,.0f}"))
            continue
        item["why"] = f"${amt:,.2f} of new payments on a record already tracked"
        item["rank"] = 4
        out.append(item)

    told = elsewhere or {}
    kept = []
    for c in out:
        hits = told.get(c["key"]) if c["type"] != "followup" else None
        if hits:
            h = hits[0]
            below.append(dict(c, why=f"Alaska AI already told this in the {h.get('format', 'story')} "
                                     f"{h.get('title') or h.get('story')} on {h.get('date')}",
                              covered_by=hits))
        else:
            kept.append(c)
    out = kept
    out.sort(key=lambda c: (c["rank"], -(c.get("checkbook_total") or c.get("new_amount") or 0)))
    today_iso = today.isoformat()
    done_today = [s for s in led.get("stories", [])
                  if s.get("by") == "agency-lane" and s.get("published") == today_iso]
    return {
        "today": today_iso,
        "stories_today": len(done_today),
        "cap": DAILY_CAP,
        "cap_spent": len(done_today) >= DAILY_CAP,
        "baseline_set": bool(base.get("date")),
        "shortlist": out,
        "below_bar": below,
    }


def copy_problems(text, label):
    probs = []
    for ch, name in BANNED:
        if ch in text:
            probs.append(f"{label} has a {name}")
    m = BANNED_WORDS.search(text)
    if m:
        probs.append(f"{label} uses the word {m.group(0)!r}")
    if re.search(r"https?://|www\.", text):
        probs.append(f"{label} has a link")
    return probs


def validate_story(s, led, record):
    errs = []
    eid = s.get("edition_id", "")
    if s.get("by") == "daily":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", eid):
            errs.append(f"a daily edition_id is its run date, not {eid!r}")
    elif not EDITION_RE.fullmatch(eid):
        errs.append(f"edition_id {eid!r} is not YYYY-MM-DD-agency-<slug>")
    rid = s.get("record_id", "")
    if not ID_RE.fullmatch(rid or ""):
        errs.append(f"record_id {rid!r}")
    elif rid not in {r.get("id") for r in record.get("records", [])}:
        errs.append(f"record {rid} is not in ledger/agency_ai.json, verify and add it first")
    try:
        date.fromisoformat(s.get("published", ""))
    except ValueError:
        errs.append("published is not a date")
    if s.get("by") not in ("agency-lane", "daily"):
        errs.append("by must be agency-lane or daily")
    for k in ("headline", "dek"):
        if not str(s.get(k, "")).strip():
            errs.append(f"{k} missing")
        else:
            errs += copy_problems(s[k], k)
    if s.get("by") == "agency-lane":
        body = s.get("body") or []
        if not (isinstance(body, list) and 2 <= len(body) <= 8 and all(isinstance(p, str) and p.strip() for p in body)):
            errs.append("body must be 2 to 8 paragraphs")
        else:
            for i, p in enumerate(body, 1):
                errs += copy_problems(p, f"body paragraph {i}")
        if not isinstance(s.get("slides"), int) or not 3 <= s["slides"] <= 10:
            errs.append("slides must be the shipped slide count, 3 to 10")
        d = STORY_ROOT / eid
        if eid and not (d / "slide-01.webp").exists():
            errs.append(f"stories/{eid}/slide-01.webp is missing, ship the slides first")
    cov_recs, cov_keys, cov_pays = covered_sets(led)
    if s.get("type") != "followup" and rid in {x.get("record_id") for x in led.get("stories", [])}:
        errs.append(f"record {rid} already has a story, never cover it twice")
    if any(x.get("edition_id") == eid for x in led.get("stories", [])):
        errs.append(f"{eid} is already recorded")
    dup = set(s.get("keys", [])) & {k for x in led.get("stories", []) for k in x.get("keys", [])}
    if dup:
        errs.append(f"already covered: {sorted(dup)}")
    return errs


def coverage_join():
    """What every published carousel, video and story already told, keyed the
    same way as the shortlist. A fault is reported, never silent."""
    try:
        sys.path.insert(0, str(REPO / "scripts"))
        import coverage
        return coverage.compute(REPO).get("covered", {}), None
    except Exception as e:  # noqa: BLE001
        return {}, f"{type(e).__name__}: {e}"


def cmd_candidates(args):
    led = load(STORIES, empty_ledger())
    told, err = coverage_join()
    res = candidates(load(RECORD, {"records": []}), load(QUEUE, {}), led,
                     date.fromisoformat(args.today) if args.today else akdate(), told)
    if err:
        res["coverage_error"] = err
    print(json.dumps(res, indent=1))
    return 0


def cmd_cover(args):
    led = load(STORIES, empty_ledger())
    story = json.loads(Path(args.story).read_text())
    story.setdefault("by", "agency-lane")
    story.setdefault("published", akdate().isoformat())
    keys = set(story.get("keys", []))
    keys.add(f"record:{story.get('record_id')}")
    story["keys"] = sorted(keys)
    errs = validate_story(story, led, load(RECORD, {"records": []}))
    if errs:
        print("REFUSED\n" + "\n".join(f"  {e}" for e in errs))
        return 2
    led.setdefault("stories", []).append(story)
    save(STORIES, led)
    print(f"recorded {story['edition_id']}")
    return 0


def cmd_pass(args):
    led = load(STORIES, empty_ledger())
    for ch, name in BANNED:
        if ch in args.why:
            print(f"REFUSED why has a {name}")
            return 2
    _, cov_keys, _ = covered_sets(led)
    if args.key in cov_keys:
        print(f"{args.key} is already recorded")
        return 0
    entry = {"keys": [args.key], "date": akdate().isoformat(), "why": args.why}
    if args.record_id:
        entry["record_id"] = args.record_id
    if args.payment_keys:
        entry["payment_keys"] = [k for k in args.payment_keys.split(",") if k]
    led.setdefault("passed", []).append(entry)
    save(STORIES, led)
    print(f"passed {args.key}")
    return 0


FRAME = re.compile(r"slide-(\d{2})\.png")
SHIP_FILES = ("carousel.pdf", "copy.json", "caption.txt", "claims.json")


def cmd_ship(args):
    import shutil
    sys.path.insert(0, str(REPO / "scripts"))
    import ship_images
    from PIL import Image

    eid = args.edition_id
    if not EDITION_RE.fullmatch(eid):
        print(f"REFUSED edition id {eid!r}")
        return 2
    dest = STORY_ROOT / eid
    if (dest / "slide-01.webp").exists() and not args.replace_unpublished:
        print(f"REFUSED stories/{eid}/ already shipped")
        return 2
    led = load(STORIES, empty_ledger())
    if any(x.get("edition_id") == eid for x in led.get("stories", [])):
        print(f"REFUSED {eid} is already a published story")
        return 2
    render = Path(args.render_dir)
    frames = sorted(p for p in render.glob("slide-*.png") if FRAME.fullmatch(p.name))
    if not 3 <= len(frames) <= 10:
        print(f"REFUSED {len(frames)} frames in {render}, expected 3 to 10")
        return 2
    nums = [int(FRAME.fullmatch(p.name).group(1)) for p in frames]
    if nums != list(range(1, len(frames) + 1)):
        print(f"REFUSED frames are not numbered 1 to {len(frames)}: {nums}")
        return 2
    src_dir = Path(args.files_dir)
    missing = [n for n in SHIP_FILES if not (src_dir / n).exists()]
    if missing:
        print(f"REFUSED missing in {src_dir}: {missing}")
        return 2
    dest.mkdir(parents=True, exist_ok=True)
    for p in frames:
        shutil.copy2(p, dest / p.name)
    for n in SHIP_FILES:
        shutil.copy2(src_dir / n, dest / n)
    res = ship_images.convert_run(dest, dry=False, keep_png=False, verify=True)
    if res["errors"]:
        print("ship_images errors\n" + "\n".join(res["errors"]))
        return 2
    social = Path(args.social_out)
    social.mkdir(parents=True, exist_ok=True)
    out = []
    for p in frames:
        im = Image.open(dest / p.name.replace(".png", ".webp")).convert("RGB")
        im = im.resize((1080, 1350), Image.LANCZOS)
        jp = social / p.name.replace(".png", ".jpg")
        im.save(jp, "JPEG", quality=90, optimize=True, subsampling=0)
        out.append(str(jp))
    print(json.dumps({"edition_id": eid, "dir": f"stories/{eid}", "slides": len(frames),
                      "worst_psnr": res["worst_psnr"], "social_jpegs": out}, indent=1))
    return 0


def cmd_log(args):
    if args.outcome not in OUTCOMES:
        print(f"outcome must be one of {sorted(OUTCOMES)}")
        return 2
    led = load(STORIES, empty_ledger())
    runs = led.setdefault("runs", [])
    runs.append({"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                 "outcome": args.outcome, "note": args.note[:300]})
    led["runs"] = runs[-RUN_LOG_KEEP:]
    save(STORIES, led)
    print("logged")
    return 0


# ------------------------------------------------------------------ self test

def self_test():
    fails = []

    def check(name, ok, info=""):
        print(("ok   " if ok else "FAIL ") + name + (f"  {info}" if info and not ok else ""))
        if not ok:
            fails.append(name)

    today = date(2026, 12, 5)
    led = empty_ledger()
    led["baseline"] = {"date": "2026-12-02", "record_ids": ["old-record"],
                       "notice_ids": [100], "payment_keys": ["k-old"]}
    record = {"records": [
        {"id": "old-record", "title": "Old", "kind": "spending", "agency": "A",
         "payment_match": {"vendor": "Acme", "description_contains": "AI Tool"}},
        {"id": "new-rfp", "title": "New RFP", "kind": "rfp", "agency": "B", "notice_ids": [200]},
        {"id": "small-spend", "title": "Small", "kind": "spending", "agency": "C",
         "payment_match": {"vendor": "Tiny", "description_contains": "AI"}},
    ], "not_ai": {"notices": [], "payments": [],
                  "payment_rules": [{"vendor": "Phone Co", "description_contains": "AI SFY"}]}}
    queue = {"notices": [
        {"id": 100, "tier": "strong", "title": "baseline notice", "department": "X"},
        {"id": 200, "tier": "strong", "title": "held by new-rfp", "department": "B"},
        {"id": 300, "tier": "strong", "title": "AI policy", "department": "D", "first_seen": "2026-12-05"},
        {"id": 301, "tier": "weak", "title": "AI acronym", "department": "D", "first_seen": "2026-12-05"},
    ], "pending": [], "payments": [
        {"key": "k-old", "vendor": "Acme", "department": "A", "description": "AI Tool",
         "amount": 50000.0, "tier": "strong", "first_seen": "2026-11-30", "date": "2026-11-01"},
        {"key": "k-new1", "vendor": "Acme", "department": "A", "description": "AI Tool",
         "amount": 150000.0, "tier": "strong", "first_seen": "2026-12-05", "date": "2026-12-01"},
        {"key": "k-tiny", "vendor": "Tiny", "department": "C", "description": "AI thing",
         "amount": 900.0, "tier": "strong", "first_seen": "2026-12-05", "date": "2026-12-01"},
        {"key": "k-big", "vendor": "BigCo", "department": "E", "description": "AI platform",
         "amount": 80000.0, "tier": "strong", "first_seen": "2026-12-05", "date": "2026-12-01"},
        {"key": "k-mid", "vendor": "MidCo", "department": "E", "description": "AI pilot",
         "amount": 9000.0, "tier": "strong", "first_seen": "2026-12-05", "date": "2026-12-01"},
        {"key": "k-phone", "vendor": "Phone Co", "department": "F", "description": "AI SFY26 phone",
         "amount": 90000.0, "tier": "strong", "first_seen": "2026-12-05", "date": "2026-12-01"},
    ]}
    res = candidates(record, queue, led, today)
    keys = [c["key"] for c in res["shortlist"]]
    check("a new verified record clears", "record:new-rfp" in keys, keys)
    check("a baseline record is not new", "record:old-record" not in keys, keys)
    check("a small spending record stays below the bar", "record:small-spend" not in keys
          and any(b["key"] == "record:small-spend" for b in res["below_bar"]))
    check("a strong new notice clears", "notice:300" in keys, keys)
    check("a weak notice never clears", "notice:301" not in keys)
    check("a baseline notice is not new", "notice:100" not in keys)
    check("a notice a record holds is not new", "notice:200" not in keys)
    check("a big uncovered payment group clears",
          group_key("BigCo", "E", "AI platform") in keys, keys)
    check("a small payment group stays below the bar",
          group_key("MidCo", "E", "AI pilot") not in keys)
    check("a not-AI rule keeps a payment out",
          group_key("Phone Co", "F", "AI SFY26 phone") not in keys)
    check("big new money on a tracked record is a follow-up",
          any(k.startswith("followup:old-record:") for k in keys), keys)
    check("records rank first", keys and keys[0] == "record:new-rfp", keys)

    led2 = json.loads(json.dumps(led))
    led2["stories"].append({"edition_id": "2026-12-05-agency-new-rfp", "record_id": "new-rfp",
                            "keys": ["record:new-rfp", "notice:300"], "by": "agency-lane",
                            "published": "2026-12-05",
                            "payment_keys": ["k-new1"]})
    led2["passed"].append({"keys": [group_key("BigCo", "E", "AI platform")], "why": "x",
                           "payment_keys": ["k-big"]})
    res2 = candidates(record, queue, led2, today)
    keys2 = [c["key"] for c in res2["shortlist"]]
    check("a covered record never comes back", "record:new-rfp" not in keys2, keys2)
    check("a covered notice never comes back", "notice:300" not in keys2, keys2)
    check("a passed find never comes back",
          group_key("BigCo", "E", "AI platform") not in keys2, keys2)
    check("covered payments are not new money again",
          not any(k.startswith("followup:old-record:") for k in keys2), keys2)
    told = {"record:new-rfp": [{"story": "carousel:2026-12-01", "format": "carousel",
                                "date": "2026-12-01", "title": "Free to schools"}],
            "followup:old-record:x": [{"story": "carousel:2026-12-01"}]}
    res3 = candidates(record, queue, led, today, told)
    keys3 = [c["key"] for c in res3["shortlist"]]
    check("a find a carousel or video already told is not new",
          "record:new-rfp" not in keys3 and any(
              b["key"] == "record:new-rfp" and b.get("covered_by") for b in res3["below_bar"]), keys3)
    check("coverage elsewhere leaves the other finds alone",
          "notice:300" in keys3 and any(k.startswith("followup:old-record:") for k in keys3), keys3)
    check("the cap counts today's lane stories", res2["stories_today"] == 1 and not res2["cap_spent"])
    led2["stories"].append(dict(led2["stories"][0], edition_id="2026-12-05-agency-two",
                                record_id="two", keys=["record:two"]))
    check("the cap is spent at two", candidates(record, queue, led2, today)["cap_spent"])

    rec_ok = {"records": [{"id": "new-rfp"}]}
    good = {"edition_id": "2026-12-05", "record_id": "new-rfp",
            "published": "2026-12-05", "by": "daily", "headline": "A plain headline",
            "dek": "A plain dek", "keys": ["record:new-rfp"]}
    check("a clean daily cover validates", validate_story(good, empty_ledger(), rec_ok) == [],
          validate_story(good, empty_ledger(), rec_ok))
    bad = dict(good, headline="Headline: with a colon — and a dash")
    errs = validate_story(bad, empty_ledger(), rec_ok)
    check("house punctuation is refused", any("colon" in e for e in errs)
          and any("em dash" in e for e in errs), errs)
    check("a banned word is refused",
          any("pattern" in e for e in validate_story(dict(good, dek="a new pattern"), empty_ledger(), rec_ok)))
    led3 = empty_ledger()
    led3["stories"].append(dict(good))
    errs = validate_story(dict(good, edition_id="2026-12-06"), led3, rec_ok)
    check("a second story on the same record is refused", any("twice" in e for e in errs), errs)
    errs = validate_story(dict(good, record_id="ghost"), empty_ledger(), rec_ok)
    check("a story needs a verified record", any("not in ledger" in e for e in errs), errs)
    errs = validate_story(dict(good, by="agency-lane", body=["one"], slides=5,
                               edition_id="2099-01-01-agency-nothing-shipped"), empty_ledger(), rec_ok)
    check("a lane story needs a body and shipped slides",
          any("body" in e for e in errs) and any("slide-01" in e for e in errs), errs)
    check("the edition id fits the social state branch",
          bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?',
                            "2026-12-05-agency-new-rfp")))

    real = load(STORIES, None)
    if real is not None:
        check("ledger/agency_stories.json has its four sections",
              all(k in real for k in ("baseline", "stories", "passed", "runs")))
        check("the baseline is set", bool((real.get("baseline") or {}).get("date")))
        errs = []
        seen = set()
        for s in real.get("stories", []):
            if s.get("edition_id") in seen:
                errs.append(f"duplicate {s.get('edition_id')}")
            seen.add(s.get("edition_id"))
            for k in ("headline", "dek"):
                errs += copy_problems(str(s.get(k, "")), f"{s.get('edition_id')} {k}")
            for i, p in enumerate(s.get("body") or [], 1):
                errs += copy_problems(p, f"{s.get('edition_id')} body {i}")
        check("every recorded story is clean and unique", not errs, errs)
    print(f"\n{len(fails)} failed" if fails else "\nall checks passed")
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("candidates")
    c.add_argument("--today", help="Alaska date, default today")
    c = sub.add_parser("cover")
    c.add_argument("--story", required=True, help="story JSON (see prompts/agency_story_routine.md)")
    c = sub.add_parser("pass")
    c.add_argument("--key", required=True)
    c.add_argument("--why", required=True)
    c.add_argument("--record-id")
    c.add_argument("--payment-keys", default="")
    c = sub.add_parser("ship")
    c.add_argument("--edition-id", required=True)
    c.add_argument("--render-dir", required=True, help="the render dir holding slide-NN.png frames")
    c.add_argument("--files-dir", required=True,
                   help="dir holding carousel.pdf, copy.json, caption.txt and claims.json")
    c.add_argument("--social-out", required=True, help="scratch dir for 1080x1350 JPEGs")
    c.add_argument("--replace-unpublished", action="store_true",
                   help="re-ship a story that was shipped but never recorded or posted")
    c = sub.add_parser("log")
    c.add_argument("--outcome", required=True)
    c.add_argument("--note", default="")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    fn = {"candidates": cmd_candidates, "cover": cmd_cover, "pass": cmd_pass,
          "ship": cmd_ship, "log": cmd_log}.get(args.cmd)
    if not fn:
        ap.print_help()
        return 2
    return fn(args)


if __name__ == "__main__":
    sys.exit(main())

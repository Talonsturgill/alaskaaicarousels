#!/usr/bin/env python3
"""The velocity lane: three fresh Alaska AI posts a day, on every platform.

Owner, December 6th, 2026: "great may as well have an automation that puts 3 posts per day on each
brand, ur good at it". The model is the two rounds of one-off posts the owner approved on
December 5th (AIDEA and STAK, then Kiska and Mat-Su): a fresh Alaska AI story the day's deck and
film did not tell, checked fast, made in whatever format serves it best (a produced Reel, standalone
hero art, slides only when they truly win), with copy written for each platform and posted in each
platform's best window. Fully autonomous, no review step, Alaska AI only.

The lane runs inside the nightly Alaska AI Docket routine as PHASE 13.6 of
prompts/routine_instructions.md, and its steps are prompts/velocity_routine.md. One research pass
serves all three posts. This script is the part of the lane that has to be a guarantee:

  plan       the run's three edition ids (<Alaska date>-velocity-1..3), which are already
             recorded, when each one lands on each platform (scripts/post_windows.py), and
             "make", false for a recorded edition or one a daytime run would post at once.
  brief      everything Alaska AI already told in the last N days (velocity posts, daily decks,
             agency stories, films), with entities in full, for the research pass.
  check      a candidate's entities, keywords and sources against that list. Exit 1 on a likely
             repeat.
  copy-check the owner's writing rules on caption files. Exit 1 on any break.
  x-room     the live X count. Reads Upload-Post history and the scheduled list, counts every
             alaska_ai X post in every rolling 24 hours that would hold the new post, and names the
             first velocity X slot (the edition's own or a later one) that stays at or under the
             real cap of 10 and has no other X post within 30 minutes. No room means no X post,
             with the live number, never a guess.
  record     adds a published post to ledger/velocity.json. Refuses a second post on the same
             edition or a headline that breaks the copy rules.
  log        one line per run in ledger/velocity.json, quiet runs included, so the daily check can
             see every run.
  --self-test  hermetic checks, run in CI.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LEDGER = REPO / "ledger" / "velocity.json"
SLOTS = ("velocity_1", "velocity_2", "velocity_3")
PLATFORMS = ("youtube", "facebook", "instagram", "tiktok", "linkedin", "bluesky", "threads",
             "telegram", "x", "pinterest")
X_CAP = 10                      # Upload-Post's per-profile X cap: 10 posts in a rolling 24 hours
X_SPACING = timedelta(minutes=30)
PROFILE = "alaska_ai"
EDITION_RE = re.compile(r"(\d{4}-\d{2}-\d{2})-velocity-([123])")
FORMATS = {"film", "art"}
# Before December 8th, 2026 a post could be a slide Reel ("reel") or "slides". The owner called
# them "very like slideshowy, instead of like illustrative" on December 7th, so a new post is an
# illustrated film, or illustrated still art with a written reason. Older ledger rows keep theirs.
OLD_FORMATS = {"reel", "slides"}
QUALITY_FROM = "2026-12-08"
# What reads as an AI video (owner, December 7th, 2026: a LinkedIn reader said there are people
# who cover data centers "without just doing AI videos"). Every film or still art passes each one
# in film_review.json, judged on the rendered frames by a reviewer that did not make them.
AI_TELLS = {
    "story_specific": "every scene draws this story's own place, thing, document or number, never a "
                      "stand-in scene that could front any story (a server rack for every data center)",
    "no_slideshow": "every scene is staged motion with a purpose; no still frame held under a pan or "
                    "zoom and no text card read aloud",
    "clean_lettering": "every letter on screen is real, spelled right, readable at phone size and "
                       "never mirrored, warped or an invented logo or sign",
    "no_generic_people": "any person is drawn for this story with a job to do, never a stock or "
                         "uncanny face, hand or crowd",
    "true_geography": "maps, places, distances and directions match the claims",
    "numbers_match": "every number on screen matches the narration and claims.json",
    "voice_natural": "every name in the heard list is said right and the read sounds like a person",
    "captions_earned": "the words on screen add to the voice, never the whole narration in blocks",
    "linkedin_frame": "the LinkedIn cut was checked at feed size and its first frame reads as a still",
    "polish": "a stranger scrolling LinkedIn would stop, would not call it AI slop, and it stands "
              "beside the brand's daily film",
}
REVIEW_OK = {"pass", "n/a"}       # n/a only for the motion checks on still art
STILL_NA = {"no_slideshow", "voice_natural", "captions_earned"}
LINKEDIN_DEPTH = 800             # a reported LinkedIn post, owner December 7th: "our hero platform"
LINKEDIN_PARAGRAPHS = 3
OUTCOMES = {"published", "partial", "none", "blocked"}
OWED = 3                        # three velocity posts every night (owner, December 6th and 7th)
# The only reasons a night may make fewer than three. A story judged weak, thin or not strong
# enough is never one: on December 7th the run logged "none, no story cleared the bar" and the
# owner called it out the same afternoon. Widen the pool instead (prompts/velocity_routine.md).
CAUSES = {
    "window_passed": "the run reached the Alaska daytime and that edition's windows had passed",
    "outage": "a provider or tool was down after real retries (name it and its error in --note)",
}
RUN_LOG_KEEP = 120

# The owner's writing rules (December 2nd and 3rd, 2026), checked on every caption.
BANNED_CHARS = (("—", "em dash"), ("–", "en dash"), (";", "semicolon"))
COLON = re.compile(r":(?!//)")
URL = re.compile(r"https?://\S+")
BANNED_WORDS = re.compile(r"\b(pattern|patterns)\b", re.I)
NOT_X_ITS_Y = re.compile(r"\b(it'?s|this is|that'?s)\s+not\s+[^.!?\n]{1,60}?,\s*(it'?s|this is|that'?s)\b", re.I)
FOLLOW = re.compile(r"\bfollow\s+(us|for|along|me)\b|\bfollow\b[^.\n]{0,40}\b(every day|daily|more)\b", re.I)


def load(path=LEDGER):
    try:
        data = json.loads(Path(path).read_text())
    except (OSError, ValueError):
        data = {}
    data.setdefault("schema", "alaska-velocity/1")
    data.setdefault("posts", [])
    data.setdefault("runs", [])
    return data


def save(data, path=LEDGER):
    Path(path).write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


def parse_time(value):
    if not value:
        return None
    text = str(value).strip().replace(" ", "T")
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        moment = datetime.fromisoformat(text)
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=timezone.utc)


def iso(moment):
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def windows():
    sys.path.insert(0, str(REPO / "scripts"))
    import post_windows
    return post_windows


# ------------------------------------------------------------------ plan

def plan(now=None, data=None):
    pw = windows()
    now = now or datetime.now(timezone.utc)
    day = pw.to_local(now).date().isoformat()
    data = data if data is not None else load()
    done = {p.get("edition_id") for p in data["posts"]}
    out = {"alaska_date": day, "editions": []}
    for n, slot in enumerate(SLOTS, 1):
        eid = f"{day}-velocity-{n}"
        when, late = {}, []
        for platform in PLATFORMS:
            res = pw.plan(platform, slot, now=now)
            when[platform] = res.get("local") or res.get("reason")
            if not res.get("scheduled_date"):
                late.append(platform)
        # A run late enough to land in the Alaska daytime would post every passed slot at once,
        # so three posts would stack. Such an edition is skipped, never stacked.
        out["editions"].append({"edition_id": eid, "slot": slot, "recorded": eid in done,
                                "make": eid not in done and not late, "would_post_now": late,
                                "lands": when})
    return out


# ------------------------------------------------------------------ coverage

def norm(text):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", str(text or "").lower())).strip()


def told(days, today, data=None, repo=REPO):
    """Every Alaska AI item in the last `days` days: velocity posts plus coverage.stories()."""
    since = (today - timedelta(days=days)).isoformat()
    items = []
    data = data if data is not None else load(repo / "ledger" / "velocity.json")
    for p in data["posts"]:
        if (p.get("published") or "") >= since:
            items.append({"id": f"velocity:{p.get('edition_id')}", "format": "velocity",
                          "date": p.get("published"), "title": p.get("headline") or "",
                          "entities": list(p.get("entities") or []),
                          "keywords": list(p.get("keywords") or []),
                          "sources": list(p.get("sources") or [])})
    try:
        sys.path.insert(0, str(repo / "scripts"))
        import coverage
        for s in coverage.stories(repo):
            if s["format"] == "velocity" or (s.get("date") or "") < since:
                continue
            items.append({"id": s["id"], "format": s["format"], "date": s["date"],
                          "title": s.get("title") or "", "text": [t for t in s.get("text", []) if t],
                          "entities": [], "keywords": [], "sources": list(s.get("sources") or [])})
    except Exception as e:  # noqa: BLE001  a fault is reported, never silent
        items.append({"id": "coverage-error", "format": "error", "date": today.isoformat(),
                      "title": f"coverage.stories failed, {type(e).__name__} {e}",
                      "entities": [], "keywords": [], "sources": []})
    items.sort(key=lambda s: (s["date"] or "", s["id"]), reverse=True)
    return items


def score(cand, item):
    """Why item already tells cand, or None."""
    blob = norm(" ".join([item.get("title", "")] + item.get("entities", []) + item.get("keywords", [])
                         + item.get("text", [])))
    srcs = {u.rstrip("/").lower() for u in item.get("sources", []) if u}
    for u in cand["sources"]:
        if u.rstrip("/").lower() in srcs:
            return f"same source {u}"
    ents = [e for e in cand["entities"] if len(norm(e)) >= 3 and f" {norm(e)} " in f" {blob} "]
    kws = [k for k in cand["keywords"] if len(norm(k)) >= 4 and f" {norm(k)} " in f" {blob} "]
    if len(ents) >= 2 or (ents and len(kws) >= 2):
        return f"entities {ents} keywords {kws}"
    return None


def check(cand, items):
    hits = []
    for item in items:
        why = score(cand, item)
        if why:
            hits.append({"id": item["id"], "date": item["date"], "title": item["title"], "why": why})
    return hits


# ------------------------------------------------------------------ copy rules

def copy_problems(text, label="copy"):
    probs = []
    bare = URL.sub("", text)
    for ch, name in BANNED_CHARS:
        if ch in bare:
            probs.append(f"{label} has a {name}")
    if COLON.search(bare):
        probs.append(f"{label} has a colon")
    m = BANNED_WORDS.search(bare)
    if m:
        probs.append(f"{label} uses the word {m.group(0)!r}")
    if NOT_X_ITS_Y.search(bare):
        probs.append(f"{label} has an it's-not-X-it's-Y line")
    if FOLLOW.search(bare):
        probs.append(f"{label} asks people to follow")
    return probs


# ------------------------------------------------------------------ X room

def rows(doc):
    """The list of posts inside an Upload-Post read, whatever wrapper it came in."""
    if isinstance(doc, list):
        return doc
    if not isinstance(doc, dict):
        return []
    for key in ("response", "history", "scheduled_posts", "data", "items", "results", "uploads"):
        if key in doc:
            found = rows(doc[key])
            if found:
                return found
    return []


def x_times(history, scheduled, now, profile=PROFILE):
    """Every alaska_ai X post time that counts toward the cap: published ones from history and
    scheduled ones still ahead (a passed scheduled job is already in history)."""
    times = []
    for r in history:
        if r.get("platform") != "x" or r.get("profile_username", profile) != profile:
            continue
        if r.get("success") is False:
            continue
        t = parse_time(r.get("upload_timestamp") or r.get("published_at") or r.get("created_at"))
        if t:
            times.append(t)
    for r in scheduled:
        if r.get("profile_username", profile) != profile:
            continue
        plats = r.get("platforms") or [r.get("platform")]
        if "x" not in plats:
            continue
        t = parse_time(r.get("scheduled_date"))
        if t and t > now:
            times.append(t)
    return sorted(times)


def worst_window(times, at):
    """The most X posts in any rolling 24 hours that would hold a new post at `at`."""
    day = timedelta(hours=24)
    starts = {at - day + timedelta(seconds=1), at}
    for t in times:
        if at - day < t <= at:
            starts.add(t)
        if at < t < at + day:
            starts.add(t - day + timedelta(seconds=1))
    best = 0
    for s in starts:
        if not (at - day < s <= at):
            continue
        best = max(best, sum(1 for t in times if s <= t < s + day))
    return best


def x_room(history, scheduled, edition, now=None):
    pw = windows()
    now = now or datetime.now(timezone.utc)
    times = x_times(history, scheduled, now)
    tried = []
    for n in range(edition, len(SLOTS) + 1):
        slot = SLOTS[n - 1]
        res = pw.plan("x", slot, now=now)
        at = parse_time(res.get("scheduled_date")) or now
        count = worst_window(times, at)
        near = [iso(t) for t in times if abs(t - at) < X_SPACING]
        tried.append({"slot": slot, "scheduled_date": iso(at), "live_count": count, "near": near})
        if count + 1 <= X_CAP and not near:
            return {"room": True, "slot": slot, "scheduled_date": iso(at),
                    "live_count_before": count, "after": count + 1, "cap": X_CAP,
                    "counted": len(times), "tried": tried}
    return {"room": False, "cap": X_CAP, "counted": len(times), "tried": tried}


# ------------------------------------------------------------------ record and log

def validate(post, data):
    errs = []
    eid = post.get("edition_id", "")
    if not EDITION_RE.fullmatch(eid):
        errs.append(f"edition id {eid!r} is not <date>-velocity-<1..3>")
    if any(p.get("edition_id") == eid for p in data["posts"]):
        errs.append(f"{eid} is already recorded")
    for field in ("headline", "entities", "sources", "format", "platforms"):
        if not post.get(field):
            errs.append(f"missing {field}")
    m = EDITION_RE.fullmatch(eid)
    new = bool(m) and m.group(1) >= QUALITY_FROM
    allowed = FORMATS if new else FORMATS | OLD_FORMATS
    if post.get("format") and post["format"] not in allowed:
        errs.append(f"format must be one of {sorted(allowed)}; a slide Reel or slides read as a "
                    "slideshow (owner, December 7th, 2026)")
    if new:
        errs += quality_problems(post)
        errs += coverage_problems(post)
        mix = format_mix().velocity_problem(post, data["posts"])
        if mix:
            errs.append(mix)
    bad = [p for p in post.get("platforms", []) if p not in PLATFORMS]
    if bad:
        errs.append(f"unknown platforms {bad}")
    errs += copy_problems(post.get("headline", ""), "headline")
    return errs


def format_mix():
    sys.path.insert(0, str(REPO / "scripts"))
    import format_mix as fm
    return fm


def coverage_problems(post):
    """Every velocity post goes on every Alaska platform (owner, December 8th, 2026: "No post should
    ever skip platforms"). YouTube takes video only, so still art made on a real fallback may skip
    it; nothing else may be left off."""
    need = set(PLATFORMS)
    if post.get("format") == "art":
        need.discard("youtube")
    missing = sorted(need - set(post.get("platforms") or []))
    if missing:
        return [f"every story goes on every platform (owner, December 8th, 2026), and {missing} "
                "is not queued. Queue it, or run scripts/platform_coverage.py heal"]
    return []


def quality_problems(post):
    """Single-post depth on every velocity post (owner, December 7th, 2026: "when I give you tasks
    that include doing multiple posts... your quality drops like 50%")."""
    errs = []
    fmt = post.get("format")
    if fmt == "art" and len((post.get("static_reason") or "").strip()) < 20:
        errs.append("still art needs static_reason: why a film would not serve this story better")
    made = post.get("made_by") or {}
    if not (isinstance(made, dict) and str(made.get("art", "")).strip()
            and str(made.get("copy", "")).strip()):
        errs.append("made_by needs the art and copy agent of this post (one agent per post)")
    review = post.get("film_review")
    checks, readable = {}, False
    if not review:
        errs.append("missing film_review (the AI tells review of the rendered frames)")
    else:
        path = Path(review)
        path = path if path.is_absolute() else REPO / path
        try:
            checks = json.loads(path.read_text()).get("checks", {})
            readable = True
        except (OSError, ValueError) as exc:
            errs.append(f"film_review {review} unreadable ({exc.__class__.__name__})")
    if readable:
        for key in AI_TELLS:
            val = str(checks.get(key, "")).strip().lower()
            if val == "n/a" and (fmt != "art" or key not in STILL_NA):
                errs.append(f"film_review {key} can't be n/a on a {fmt}")
            elif val not in REVIEW_OK:
                errs.append(f"film_review {key} is {val or 'missing'}: {AI_TELLS[key]}")
    rb = post.get("readback") or {}
    missing = [p for p in post.get("platforms", []) if str(rb.get(p, "")).lower() != "ok"]
    if missing:
        errs.append(f"no clean read-back of the published or scheduled caption on {missing} "
                    "(scripts/caption_audit.py run, or mcp_publish_guard.py readback)")
    return errs


def depth_problems(path, text):
    """LinkedIn is the hero platform: a reported post, never a headline."""
    if not Path(path).name.lower().startswith("linkedin"):
        return []
    body = text.strip()
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip()]
    probs = []
    if len(body) < LINKEDIN_DEPTH:
        probs.append(f"{path} is {len(body)} characters, a velocity LinkedIn post needs {LINKEDIN_DEPTH}")
    if len(paras) < LINKEDIN_PARAGRAPHS:
        probs.append(f"{path} has {len(paras)} paragraphs, a velocity LinkedIn post needs {LINKEDIN_PARAGRAPHS}")
    return probs


def record(post, data):
    post = dict(post)
    m = EDITION_RE.fullmatch(post.get("edition_id", ""))
    post.setdefault("published", m.group(1) if m else "")
    errs = validate(post, data)
    if errs:
        return errs
    data["posts"].append(post)
    return []


def owed(now=None, data=None):
    """What tonight still owes: the Alaska date, the editions recorded and the ones missing."""
    data = data if data is not None else load()
    p = plan(now, data)
    missing = [e for e in p["editions"] if not e["recorded"]]
    return {"alaska_date": p["alaska_date"], "owed": OWED,
            "recorded": OWED - len(missing),
            "missing": [e["edition_id"] for e in missing],
            "window_passed": [e["edition_id"] for e in missing if e["would_post_now"]]}


def log_run(data, outcome, note, now=None, cause=None):
    if outcome not in OUTCOMES:
        return f"outcome must be one of {sorted(OUTCOMES)}"
    o = owed(now, data)
    if outcome == "published" and o["missing"]:
        return (f"published means all {OWED} editions are recorded, and {', '.join(o['missing'])} "
                "is not. Make it, then record it.")
    if outcome != "published":
        if not o["missing"]:
            return f"all {OWED} editions are recorded, so the outcome is published"
        if cause not in CAUSES:
            return ("three velocity posts are owed every night (owner, December 6th and 7th). "
                    f"Only these causes excuse fewer: {', '.join(f'{k} ({v})' for k, v in CAUSES.items())}. "
                    "A story judged weak, thin or not strong enough is never a cause: widen the pool "
                    "(trackers, agency watch, bills, gas watch, national AI moves with an Alaska "
                    "consequence) and make the missing editions.")
        if cause == "window_passed" and set(o["missing"]) - set(o["window_passed"]):
            left = sorted(set(o["missing"]) - set(o["window_passed"]))
            return f"window_passed covers only passed editions, and {', '.join(left)} can still land"
        if cause == "outage" and len(note.strip()) < 40:
            return "an outage note names the provider or tool and the error it returned"
    data["runs"].append({"at": iso(now or datetime.now(timezone.utc)), "outcome": outcome,
                         "cause": cause, "recorded": o["recorded"], "note": note[:400]})
    data["runs"] = data["runs"][-RUN_LOG_KEEP:]
    return None


# ------------------------------------------------------------------ self test

def self_test():
    fails = []

    def ok(cond, what):
        print(("PASS " if cond else "FAIL ") + what)
        if not cond:
            fails.append(what)

    pw = windows()
    ok(all(s in pw.ROUTINES for s in SLOTS), "post_windows knows velocity_1..3")

    # 45 minutes from every other Alaska slot on weekdays, Saturday and Sunday.
    def days(times):
        return tuple(times) if len(times) == 3 else (times[0], times[1], times[1])

    def minutes(hhmm):
        h, m = map(int, hhmm.split(":"))
        return h * 60 + m

    clash = []
    for platform, slots in pw.WINDOWS.items():
        for day in range(3):
            taken = {r: minutes(days(t)[day]) for r, t in slots.items()}
            if "news" in taken:
                taken["news_2"] = taken["news"] + int(pw.NEWS_2_DELAY.total_seconds() // 60)
            for v in SLOTS:
                if v not in taken:
                    clash.append((platform, v, "missing"))
                    continue
                for r, t in taken.items():
                    if r != v and abs(t - taken[v]) < 45:
                        clash.append((platform, day, v, r))
                ok_late = taken[v] < 22 * 60
                if not ok_late:
                    clash.append((platform, day, v, "late"))
    ok(not clash, f"velocity slots sit 45 minutes clear of every other slot {clash[:3]}")

    # plan: Saturday 9 PM Dec 5 Alaska lands velocity 1 on Sunday morning.
    now = datetime(2026, 12, 6, 6, 5, tzinfo=timezone.utc)
    p = plan(now, {"posts": [{"edition_id": "2026-12-05-velocity-1"}], "runs": []})
    ok(p["alaska_date"] == "2026-12-05" and p["editions"][0]["recorded"] and not p["editions"][1]["recorded"],
       "plan names the Alaska date and what is recorded")
    ok(p["editions"][0]["lands"]["x"].startswith("Sun 2026-12-06 05:15"), "velocity 1 X lands 5:15 AM Sunday")
    ok(p["editions"][1]["make"] and not p["editions"][0]["make"], "make is false for a recorded edition")
    late = plan(datetime(2026, 12, 6, 0, 0, tzinfo=timezone.utc), {"posts": [], "runs": []})
    ok(not late["editions"][0]["make"] and late["editions"][0]["would_post_now"],
       "a daytime run skips an edition whose slots already passed")

    # x-room: the cap counts history and the scheduled list, in every window holding the post.
    base = datetime(2026, 12, 6, 6, 5, tzinfo=timezone.utc)
    hist = [{"platform": "x", "profile_username": PROFILE, "success": True,
             "upload_timestamp": iso(base - timedelta(hours=h))} for h in (1, 2, 3, 4, 5, 6)]
    hist += [{"platform": "x", "profile_username": "default", "success": True,
              "upload_timestamp": iso(base - timedelta(hours=1))},
             {"platform": "x", "profile_username": PROFILE, "success": False,
              "upload_timestamp": iso(base - timedelta(hours=1))},
             {"platform": "instagram", "profile_username": PROFILE, "success": True,
              "upload_timestamp": iso(base - timedelta(hours=1))}]
    sched = [{"profile_username": PROFILE, "platforms": ["x"], "scheduled_date": "2026-12-06T16:00:00Z"},
             {"profile_username": PROFILE, "platforms": ["x"], "scheduled_date": "2026-12-06T05:00:00Z"}]
    times = x_times(hist, sched, base)
    ok(len(times) == 7, "counts alaska_ai X only, skips Texas, failures, other platforms and passed jobs")
    r = x_room(hist, sched, 1, now=base)
    ok(r["room"] and r["slot"] == "velocity_1" and r["scheduled_date"] == "2026-12-06T14:15:00Z",
       "room at velocity 1 (5:15 AM AKST is 14:15Z)")
    full = hist + [{"platform": "x", "profile_username": PROFILE, "success": True,
                    "upload_timestamp": iso(base - timedelta(minutes=m))} for m in (10, 20, 30)]
    r = x_room(full, sched, 1, now=base)
    ok(r["room"] and r["slot"] != "velocity_1", f"full window at velocity 1 moves to a later slot {r.get('slot')}")
    ok(r["tried"][0]["live_count"] == 10, "live count shown for the full slot")
    crowd = [{"profile_username": PROFILE, "platforms": ["x"],
              "scheduled_date": iso(datetime(2026, 12, 6, 14, 30, tzinfo=timezone.utc))}]
    r = x_room([], crowd, 1, now=base)
    ok(r["slot"] == "velocity_2", "a slot with another X post inside 30 minutes is skipped")
    heavy = [{"profile_username": PROFILE, "platforms": ["x"],
              "scheduled_date": iso(datetime(2026, 12, 6, 12, 0, tzinfo=timezone.utc) + timedelta(minutes=50 * i))}
             for i in range(12)]
    r = x_room([], heavy, 1, now=base)
    ok(not r["room"] and all(t["live_count"] >= 10 for t in r["tried"]), "no room anywhere says so with the counts")
    ok(rows({"http_status": 200, "response": {"scheduled_posts": [{"a": 1}]}}) == [{"a": 1}],
       "reads the helper's wrapped scheduled list")

    # dedupe
    data = {"posts": [{"edition_id": "2026-12-05-velocity-1", "published": "2026-12-05",
                       "headline": "Kiska quake", "entities": ["Kiska", "USGS"],
                       "keywords": ["earthquake"], "sources": ["https://example.org/a"]}], "runs": []}
    items = told(21, datetime(2026, 12, 6).date(), data, repo=Path("/nonexistent"))
    hit = check({"entities": ["USGS", "Kiska"], "keywords": [], "sources": []}, items)
    ok(bool(hit), "two shared entities is a repeat")
    hit = check({"entities": ["Juneau"], "keywords": [], "sources": ["https://example.org/a/"]}, items)
    ok(bool(hit), "the same source is a repeat")
    hit = check({"entities": ["Juneau School District"], "keywords": ["tutor"], "sources": []}, items)
    ok(not hit, "a different story passes")

    # copy rules
    ok(copy_problems("Read it at https://alaskaaihq.com/ today") == [], "a link's colon is fine")
    ok(copy_problems("The board met: it voted") == ["copy has a colon"], "a colon in prose is refused")
    ok(any("em dash" in x for x in copy_problems("AI — again")), "em dash refused")
    ok(any("pattern" in x for x in copy_problems("A pattern emerges")), "pattern refused")
    ok(any("not-X" in x for x in copy_problems("It's not a test, it's a rollout")), "it's not X it's Y refused")
    ok(any("follow" in x for x in copy_problems("Follow for more Alaska AI")), "follow line refused")

    # record and log
    d = {"posts": [], "runs": []}
    good = {"edition_id": "2026-12-05-velocity-2", "headline": "Juneau tests an AI tutor",
            "entities": ["Juneau"], "sources": ["https://example.org"], "format": "reel",
            "platforms": ["x", "youtube"]}
    ok(record(good, d) == [] and d["posts"][0]["published"] == "2026-12-05", "records a good post")
    ok(record(good, d) != [], "refuses the same edition twice")

    # December 8th on: an illustrated film or still art with a reason, made by its own agents,
    # reviewed for AI tells and read back on every platform.
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    rev = tmp / "film_review.json"
    rev.write_text(json.dumps({"checks": {k: "pass" for k in AI_TELLS}}))
    q = {"edition_id": "2026-12-08-velocity-1", "headline": "Juneau buys a tutor", "entities": ["Juneau"],
         "sources": ["https://example.org"], "format": "film", "platforms": list(PLATFORMS),
         "made_by": {"art": "agent-a", "copy": "agent-b"}, "film_review": str(rev),
         "readback": {p: "ok" for p in PLATFORMS}}
    dq = {"posts": [], "runs": []}
    ok(record(dict(q), dq) == [], "records a reviewed, read-back film")
    ok(any("slideshow" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "format": "reel"}, dq)),
       "refuses a slide Reel from December 8th")
    ok(any("static_reason" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "format": "art"}, dq)),
       "refuses still art with no reason")
    ok(any("made_by" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "made_by": {}}, dq)),
       "refuses a post with no agents of its own")
    ok(any("read-back" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "readback": {"x": "ok"}}, dq)),
       "refuses a post not read back on every platform")
    ok(any("every platform" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2",
                                                   "platforms": ["linkedin", "x"]}, dq)),
       "refuses a velocity post left off any Alaska platform")
    art = {**q, "format": "art", "static_reason": "the Gemini voice returned 402, no film possible",
           "platforms": [p for p in PLATFORMS if p != "youtube"]}
    stills = {"posts": [{"format": "art"}], "runs": []}
    ok(any("video first" in e for e in record({**art, "edition_id": "2026-12-08-velocity-2"}, stills)),
       "refuses a second still in five velocity posts")
    ok(record({**art, "edition_id": "2026-12-08-velocity-2", "fallback": "no_voice"}, stills) == [],
       "takes still art on a named fallback, YouTube aside")
    rev2 = tmp / "bad.json"
    rev2.write_text(json.dumps({"checks": {**{k: "pass" for k in AI_TELLS}, "clean_lettering": "fail"}}))
    ok(any("clean_lettering" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "film_review": str(rev2)}, dq)),
       "refuses a film with an AI tell")
    ok(any("film_review" in e for e in record({**q, "edition_id": "2026-12-08-velocity-2", "film_review": str(tmp / "none.json")}, dq)),
       "refuses a missing review file")
    li = tmp / "linkedin.txt"
    ok(depth_problems(li, "$40 an hour for Kodiak records") != [], "a one-line LinkedIn caption fails depth")
    ok(depth_problems(li, ("A reported paragraph with facts. " * 9 + "\n\n") * 3) == [], "a reported LinkedIn post passes")
    ok(depth_problems(tmp / "x.txt", "short") == [], "depth binds LinkedIn only")
    ok(record({**good, "edition_id": "2026-12-05-velocity-3", "headline": "Juneau: tutor"}, d) != [],
       "refuses a headline with a colon")
    ok(log_run(d, "maybe", "x") is not None, "refuses an unknown outcome")

    # three every night (owner, December 6th and 7th): a weak-story "none" is refused
    night = datetime(2026, 12, 7, 6, 30, tzinfo=timezone.utc)   # 9:30 PM Alaska, December 6th
    d = {"posts": [], "runs": []}
    ok(owed(night, d)["alaska_date"] == "2026-12-06" and owed(night, d)["recorded"] == 0, "owed reads tonight")
    ok(log_run(d, "none", "no story cleared the bar", night) is not None, "refuses none with no cause")
    ok(log_run(d, "partial", "only two good stories", night, "weak") is not None, "refuses an editorial cause")
    ok(log_run(d, "none", "late", night, "window_passed") is not None,
       "refuses window_passed while every window is still ahead")
    ok(log_run(d, "none", "Upload-Post", night, "outage") is not None, "an outage note must name the error")
    ok(log_run(d, "published", "3 of 3", night) is not None, "refuses published with editions missing")
    for n in (1, 2, 3):
        record({**good, "edition_id": f"2026-12-06-velocity-{n}", "entities": [f"Place{n}"],
                "sources": [f"https://example.org/{n}"]}, d)
    ok(log_run(d, "published", "3 of 3", night) is None and d["runs"][-1]["recorded"] == 3,
       "logs published once all three are recorded")
    ok(log_run(d, "partial", "x", night, "outage") is not None, "refuses partial when all three are recorded")
    day = datetime(2026, 12, 7, 23, 0, tzinfo=timezone.utc)     # 2 PM Alaska, December 7th
    d = {"posts": [], "runs": []}
    o = owed(day, d)
    ok(o["window_passed"] == ["2026-12-07-velocity-1", "2026-12-07-velocity-2"], "a daytime run sees passed windows")
    ok(log_run(d, "partial", "woke at 2 PM", day, "window_passed") is not None,
       "window_passed never excuses an edition that can still land")
    record({**good, "edition_id": "2026-12-07-velocity-3"}, d)
    ok(log_run(d, "partial", "woke at 2 PM", day, "window_passed") is None,
       "window_passed excuses only the editions whose windows passed")

    led = load()
    ok(led["schema"] == "alaska-velocity/1" and all("edition_id" in p for p in led["posts"]),
       "ledger/velocity.json reads")
    print(f"{'FAILED' if fails else 'OK'} {len(fails)} failing")
    return 1 if fails else 0


# ------------------------------------------------------------------ CLI

def read_json(path):
    return json.loads(Path(path).read_text())


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if "--self-test" in argv:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("plan")
    c.add_argument("--now")
    c = sub.add_parser("brief")
    c.add_argument("--days", type=int, default=21)
    c = sub.add_parser("check")
    c.add_argument("--entities", default="")
    c.add_argument("--keywords", default="")
    c.add_argument("--sources", default="")
    c.add_argument("--days", type=int, default=30)
    c = sub.add_parser("copy-check")
    c.add_argument("files", nargs="+")
    c = sub.add_parser("x-room")
    c.add_argument("--history", action="append", default=[], help="a saved `read history` result; repeat per page")
    c.add_argument("--scheduled", required=True, help="a saved `read scheduled` result")
    c.add_argument("--edition", type=int, choices=(1, 2, 3), required=True)
    c.add_argument("--now")
    c = sub.add_parser("record")
    c.add_argument("--post", required=True, help="JSON file with the published post")
    c = sub.add_parser("owed")
    c.add_argument("--now")
    c = sub.add_parser("log")
    c.add_argument("--outcome", required=True)
    c.add_argument("--note", required=True)
    c.add_argument("--cause", choices=sorted(CAUSES))
    c.add_argument("--now")
    a = ap.parse_args(argv)
    now = parse_time(getattr(a, "now", None)) or datetime.now(timezone.utc)

    if a.cmd == "plan":
        # A velocity firing's Phase 0. Name the run and bring back paid Gemini output an earlier
        # run never published, to reuse before paying again (owner, December 8th, 2026).
        try:
            sys.path.insert(0, str(REPO / "scripts"))
            import paid_outputs
            paid_outputs.start()
        except Exception as exc:  # noqa: BLE001
            print(f"velocity: paid_outputs start failed ({exc}); carrying on.", file=sys.stderr)
        print(json.dumps(plan(now), indent=1))
        return 0
    if a.cmd in ("brief", "check"):
        today = windows().to_local(now).date()
        items = told(a.days, today)
        if a.cmd == "brief":
            print(json.dumps(items, indent=1, ensure_ascii=False))
            return 0
        split = lambda s: [x.strip() for x in s.split(",") if x.strip()]  # noqa: E731
        hits = check({"entities": split(a.entities), "keywords": split(a.keywords),
                      "sources": split(a.sources)}, items)
        print(json.dumps({"likely_repeat": bool(hits), "matches": hits}, indent=1, ensure_ascii=False))
        return 1 if hits else 0
    if a.cmd == "copy-check":
        probs, seen = [], {}
        for f in a.files:
            text = Path(f).read_text()
            probs += copy_problems(text, f) + depth_problems(f, text)
            key = re.sub(r"\s+", " ", text).strip().lower()
            if key and key in seen:
                probs.append(f"{f} is the same caption as {seen[key]}; write each platform its own")
            seen.setdefault(key, f)
        print("\n".join(probs) if probs else "copy rules OK")
        return 1 if probs else 0
    if a.cmd == "x-room":
        history = [r for h in a.history for r in rows(read_json(h))]
        scheduled = rows(read_json(a.scheduled))
        res = x_room(history, scheduled, a.edition, now=now)
        print(json.dumps(res, indent=1))
        return 0 if res["room"] else 1
    data = load()
    if a.cmd == "record":
        errs = record(read_json(a.post), data)
        if errs:
            print("REFUSED\n" + "\n".join(f"  {e}" for e in errs))
            return 2
        save(data)
        print("recorded")
        return 0
    if a.cmd == "owed":
        res = owed(now, data)
        print(json.dumps(res, indent=1))
        return 1 if res["missing"] and set(res["missing"]) - set(res["window_passed"]) else 0
    if a.cmd == "log":
        err = log_run(data, a.outcome, a.note, now, a.cause)
        if err:
            print(err)
            return 2
        save(data)
        print("logged")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())

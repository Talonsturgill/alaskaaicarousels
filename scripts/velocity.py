#!/usr/bin/env python3
"""The velocity lane: three fresh Alaska AI posts a day, on every platform.

Owner, December 6th, 2026: "great may as well have an automation that puts 3 posts per day on each
brand, ur good at it". The model is the two rounds of one-off posts the owner approved on
December 5th (AIDEA and STAK, then Kiska and Mat-Su): a fresh Alaska AI story the day's deck and
film did not tell, checked fast, made in whatever format serves it best (a produced Reel, standalone
hero art, slides only when they truly win), with copy written for each platform and posted in each
platform's best window. Fully autonomous, no review step, Alaska AI only.

The lane runs inside the nightly Alaska AI Docket routine as PHASE 4.6 of
prompts/routine_instructions.md, before the film (owner, December 9th, 2026: "Yes, move it"), with
PHASE 13.6 as its backstop, and its steps are prompts/velocity_routine.md. One research pass
serves all three posts. This script is the part of the lane that has to be a guarantee:

  plan       the run's three edition ids (<Alaska date>-velocity-1..3), which are already
             recorded, when each one lands on each platform (scripts/post_windows.py), and
             "make", false for a recorded edition or one a daytime run would post at once.
  brief      everything Alaska AI already told in the last N days (velocity posts, daily decks,
             agency stories, films), with entities in full, for the research pass.
  check      a candidate's entities, keywords and sources against that list. Exit 1 on a likely
             repeat.
  copy-check the owner's writing rules on caption files. Exit 1 on any break.
  pick-check pick.md tells one chain of causes (a Chain: line in BUT, THEREFORE, AND THEN) and lists
             no more than four parallel things in its Story or Format. Exit 1 on a list pick (D9).
  x-room     the live X count. Reads Upload-Post history and the scheduled list, counts every
             alaska_ai X post in every rolling 24 hours that would hold the new post, and names the
             first velocity X slot (the edition's own or a later one) that stays at or under the
             real cap of 10 and has no other X post within 30 minutes. No room means no X post,
             with the live number, never a guess.
  record     adds a published post to ledger/velocity.json. Refuses a second post on the same
             edition or a headline that breaks the copy rules.
  owed       what tonight still owes. Exit 1 while any of the three editions is not recorded.
  ladder     the fallback ladder (owner, December 9th, 2026: no exit from the loop). Takes what just
             failed on an edition and prints the next step that still posts that story today:
             rebuild after every gate refusal (the room's cap ships the best cut), a photo post only after a
             dead voice or a render that breaks three times, a later paced slot for a platform cap. Never stop.
  defer      the next paced slot for one platform's copy when a real platform cap (X budget,
             YouTube daily limit, Instagram quota) refuses it now. The copy moves, never drops.
  log        one line per run in ledger/velocity.json, so the daily check can see every run. A
             cause is a record of what was tried, never a pass: scripts/wrap_run.py refuses (exit 4)
             any night with fewer than three editions recorded, whatever the log says.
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
    "true_geography": "maps, places, distances and directions match the claims, every labeled place "
                      "plotted from assets/geo/ak-gazetteer.json and the map declared in post.json's map",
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
# What a run may write down about an edition it has not delivered yet. Owner, December 9th, 2026:
# "I've told you a million times that it is a requirement to put up three quality posts per day.
# And you keep on finding like an exit from the loop that does not include getting the job done."
# So a cause is a RECORD of what was tried, never a pass. scripts/wrap_run.py refuses (exit 4)
# every night with fewer than three editions recorded, whatever cause is logged, and each cause
# below has its way back to a post in LADDER. A story judged weak, thin or not strong enough is
# never a cause at all: widen the pool (prompts/velocity_routine.md).
CAUSES = {
    "window_passed": "the run reached the Alaska daytime and that edition's windows had passed "
                     "(it posts now, paced, never skipped)",
    "outage": "a provider or tool was down after real retries (name it and its error in --note)",
    "gate_refused": "a gate refused the film or the copy (name the gate and what it refused)",
    "voice_failed": "the Gemini voice failed (402, 403, no key), so the story goes as a photo post",
    "render_failed": "the film did not render or the engine did not build, so the story goes as a "
                     "photo post",
    "platform_cap": "a real platform cap refused one platform now, so that copy moves to its next "
                    "paced slot",
}
# Hours of the Alaska day when Alaskans are online (the earliest and latest velocity windows in
# scripts/post_windows.py are 5 AM and 7:30 PM). A copy moved for a platform cap lands inside
# them, never at 2 AM.
ONLINE_HOURS = (5, 21)
# THE STORY MATTERS (owner, December 9th, 2026): "make that part of the requirement... the story
# matters. It's relevance matters. Timing matters." Every velocity post from STORY_FROM on names
# what it touches in Alaskans' lives now, in one plain sentence says who in Alaska is affected and
# how, has a primary source dated inside the freshness window, and lands on every platform while
# Alaskans are online. Weighed above novelty. The weak examples it answers are the Alaska governor
# story (48 views in all) and Kodiak (57), abstract policy with no stated local stake, while a plain
# photo post on the Cook Inlet power link, Alaskans' power costs, reached 25,177 on Facebook.
STAKES = {
    "money": "what Alaskans pay or are paid: taxes, prices, the PFD, budgets, contracts",
    "power": "power and energy bills, gas supply, the grid, heating",
    "jobs": "jobs, wages, hiring and layoffs in Alaska",
    "schools": "Alaska schools, students, teachers and the university",
    "land": "land, housing, permits, roads and what gets built where",
    "fish_and_resources": "fish, game, oil, gas, minerals, timber and subsistence",
    "local_fight": "a local fight: a vote, a lawsuit, a hearing or a dispute Alaskans are in now",
}
STORY_FROM = "2026-12-10"
MAPS_FROM = "2026-12-10"         # every post says whether it shows a map, and a map is checked
FRESH_DAYS = 5                  # the five day rule, freshness_gate.LEAD_DAYS (owner, December 6th)
FUTURE_DAYS = 1                 # a source dated tomorrow in Alaska time still counts
WHO_MIN, WHO_MAX = 40, 240
DEFER_HORIZON = timedelta(hours=72)
DEFER_STEP = timedelta(minutes=15)
# THE FALLBACK LADDER (owner, December 9th, 2026). Every failure on an edition has a next step that
# still puts the story up that day. The bottom rung, the photo post (one strong image and full
# per-platform captions), is a still photo post and not a video, so the voice rule does not bind
# it. On December 7th a plain photo post about the Cook Inlet power link reached 25,177 on
# Facebook, the best post of that week.
LADDER_EVENTS = {
    "gate_refused": "a gate refused the film (room, sound, motion, AI tells, caption gate on a Reel)",
    "voice_failed": "the Gemini voice failed (HTTP 402 or 403, no key, every model refused)",
    "render_failed": "the film did not render",
    "build_missing": "the engine or the video kit did not build (clone, npm ci, browser)",
    "video_failed": "any other failure of the video itself",
    "story_failed": "the story failed a fact, freshness or repeat check",
    "photo_refused": "a gate refused the photo post's copy or image",
    "platform_cap": "a real platform cap refused one platform now (X budget, YouTube daily limit, "
                    "Instagram quota)",
    "budget_spent": "reel_voice refused a paid take: the post's or the run's Gemini budget is spent",
}
# How many times a broken render or build is rebuilt before the photo post (owner, December 10th, 2026:
# a refusal is never a reason to stop making the film; only a dead voice or a render that keeps
# breaking is).
REBUILDS = {"render_failed": 2, "build_missing": 2, "video_failed": 2}
REVIEW_ROUNDS = 2       # AI tells reviews of one film; at the second, its open fails are recorded, not blocking
PHOTO_FALLBACK = {"voice_failed": "no_voice", "render_failed": "render_failed",
                  "build_missing": "render_failed", "video_failed": "render_failed",
                  "gate_refused": "gate_refused"}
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

def plan(now=None, data=None, day=None):
    """`day` (YYYY-MM-DD) names the Alaska night the run owns. Without it the night is the Alaska
    date of `now`, which after local midnight is the next night (No.143 and No.144)."""
    pw = windows()
    now = now or datetime.now(timezone.utc)
    day = day or pw.to_local(now).date().isoformat()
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
        # A run that reaches the Alaska daytime after an edition's windows passed still makes it:
        # the helper posts it now in daytime and scripts/human_pace.py holds every platform 20
        # minutes (YouTube 120) from the last post there, so three never stack. Owner, December
        # 9th, 2026: skipping is never a valid end state.
        out["editions"].append({"edition_id": eid, "slot": slot, "recorded": eid in done,
                                "make": eid not in done, "would_post_now": late,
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


# ------------------------------------------------------------------ pick rules

# A story told as a list fails the judge's D9 whatever the join words (2026-12-31, velocity-3: the
# Alaska Airlines year in review was picked as five parallel things, chat, pilots, maintenance,
# cargo and a jet, the script read AND THEN, and three fact-checkers refused every But, So and Yet
# put in to join them, because the source lists them as separate items). The pick is where that is
# cheap to catch: before a script is signed or a take is paid for.
CHAIN_LINK = re.compile(r"\b(BUT|THEREFORE|AND THEN)\b")
PARALLEL_MAX = 4


def _pick_field(text, name):
    m = re.search(rf"^{name}:\s*(.+?)(?:\n\s*\n|\Z)", text, re.M | re.S)
    return " ".join(m.group(1).split()) if m else ""


def parallel_items(line):
    """How many parallel things a line lists: the comma list after its last colon or semicolon,
    with a final 'and' counted as its own item."""
    tail = re.split(r"[:;]", line)[-1]
    tail = re.sub(r"\([^)]*\)", "", tail)
    parts = [x for x in re.split(r",\s*(?:and\s+)?|\s+and\s+(?=an?\s|the\s)", tail) if x.strip()]
    return len(parts)


def pick_problems(text, label="pick.md"):
    """The story as one chain of causes, not a list. pick.md carries a Chain: line that reads the
    story as clauses joined by BUT, THEREFORE or AND THEN (the room's own links), and neither its
    Story nor its Format lists more than PARALLEL_MAX parallel things."""
    probs = []
    chain = _pick_field(text, "Chain")
    if not chain:
        probs.append(f"{label} has no Chain: line (the story as one chain of causes, clauses joined by "
                     "BUT, THEREFORE or AND THEN)")
    else:
        links = CHAIN_LINK.findall(chain)
        clauses = [c for c in CHAIN_LINK.split(chain) if c.strip() and c not in ("BUT", "THEREFORE", "AND THEN")]
        if len(links) < 2 or len(clauses) != len(links) + 1:
            probs.append(f"{label} Chain: needs at least three clauses joined by BUT or THEREFORE, got {len(links)} link(s)")
        elif links.count("AND THEN") * 2 > len(links):
            probs.append(f"{label} Chain: most links read AND THEN, which is D9 (scenes are cards, not causes)")
        elif any(a == b == "AND THEN" for a, b in zip(links, links[1:])):
            probs.append(f"{label} Chain: two AND THEN links in a row")
    story = _pick_field(text, "Story")
    claims = 1 + len(re.findall(r",\s*(?:and\s+)?that\s", story))
    if claims > PARALLEL_MAX:
        probs.append(f"{label} Story: lists {claims} parallel claims; tell one of them, or the script reads AND THEN (D9)")
    fmt = _pick_field(text, "Format")
    n = parallel_items(fmt) if fmt else 0
    if n > PARALLEL_MAX:
        probs.append(f"{label} Format: the picture is a list of {n} parallel scenes, a slideshow (D9); "
                     "draw one chain where each cut carries the last shot's object")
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


def x_room(history, scheduled, edition, now=None, reserve=()):
    """`reserve` names routines whose X post this run still has to schedule. Since December 10th,
    2026 the lane runs before the film (PHASE 4.6, owner: "Yes, move it"), so tonight's deck X
    post is not in the scheduled list yet. Each reserved routine counts at the time its own
    window gives, so the velocity posts leave the deck its room."""
    pw = windows()
    now = now or datetime.now(timezone.utc)
    times = x_times(history, scheduled, now)
    for routine in reserve:
        at = parse_time(pw.plan("x", routine, now=now).get("scheduled_date"))
        if at and at > now:
            times.append(at)
    times.sort()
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
    # No velocity slot has room. The cap is real, so the X copy moves to the first later time the
    # live count allows, inside the hours Alaskans are online, and never drops (owner, December
    # 9th, 2026). The manifest keeps its own slot and carries this time as "not_before".
    start = max(parse_time(t["scheduled_date"]) for t in tried) + DEFER_STEP
    at = first_online(start)
    while at < now + DEFER_HORIZON:
        count = worst_window(times, at)
        if count + 1 <= X_CAP and not any(abs(t - at) < X_SPACING for t in times):
            return {"room": True, "deferred": True, "slot": SLOTS[edition - 1],
                    "not_before": iso(at), "scheduled_date": iso(at),
                    "local": pw.to_local(at).strftime("%a %Y-%m-%d %H:%M %Z"),
                    "live_count_before": count, "after": count + 1, "cap": X_CAP,
                    "counted": len(times), "tried": tried}
        at = first_online(at + DEFER_STEP)
    return {"room": False, "cap": X_CAP, "counted": len(times), "tried": tried,
            "do": "no time inside 72 hours fits the real cap; read history again and rerun x-room "
                  "(a post is never dropped)"}


def first_online(at):
    """`at`, or the start of the next Alaska online hours when `at` falls outside them."""
    pw = windows()
    local = pw.to_local(at)
    lo, hi = ONLINE_HOURS
    if lo <= local.hour < hi:
        return at
    day = local.date() + (timedelta(days=1) if local.hour >= hi else timedelta(0))
    return pw.local_to_utc(day, f"{lo:02d}:00")


def online(at):
    lo, hi = ONLINE_HOURS
    return lo <= windows().to_local(at).hour < hi


def defer(platform, edition, after, now=None):
    """The next paced slot for one platform's copy of a velocity edition once a real cap clears at
    `after` (X budget resets at 00:00 UTC, a YouTube daily limit or an Instagram quota after a
    day): that platform's own velocity_<n> window on the first Alaska day at or after `after`.
    The copy moves, never drops. The helper still applies human pace on top."""
    pw = windows()
    now = now or datetime.now(timezone.utc)
    after = max(after, now + pw.LEAD)
    slot = SLOTS[edition - 1]
    day = pw.to_local(after).date()
    for n in range(0, 4):
        at = pw.slot_on(day + timedelta(days=n), platform, slot)
        if at >= after:
            return {"platform": platform, "slot": slot, "not_before": iso(at),
                    "local": pw.to_local(at).strftime("%a %Y-%m-%d %H:%M %Z"),
                    "reason": f"{platform} cap clears at {iso(after)}; the copy moves to its next "
                              f"{slot} window and is never dropped"}
    raise ValueError("no window found")  # pragma: no cover, a daily window always exists


def next_step(event, history, platform=None):
    """The next rung of THE FALLBACK LADDER for one edition. `history` is the list of events
    already logged for that edition, oldest first. There is always a next step that posts the
    story that day; none of them is stop, hold or skip."""
    if event not in LADDER_EVENTS:
        raise ValueError(f"event must be one of {sorted(LADDER_EVENTS)}")
    if event == "platform_cap":
        if not platform:
            raise ValueError("platform_cap names the platform")
        cmd = ("velocity.py x-room" if platform == "x" else
               f"velocity.py defer --platform {platform} --edition <n> --after <when the cap clears>")
        return {"step": "defer_platform", "platform": platform,
                "do": f"run {cmd} and post the {platform} copy at the not_before it prints, with "
                      "\"not_before\" in that manifest. Every other platform posts on time. The "
                      "copy is never dropped."}
    if event == "story_failed":
        return {"step": "replace_story",
                "do": "drop this story for this edition and take the next verified candidate from "
                      "Phase 1 (widen the pool if none is left). The edition still posts today."}
    if event == "photo_refused":
        return {"step": "fix_photo",
                "do": "fix the copy or image the gate named and post the photo again. The photo post "
                      "is the bottom rung and has no exit: its copy is text and its image is one "
                      "frame, both always fixable."}
    if event == "gate_refused":
        # Owner, December 10th, 2026: "the purpose of this automation is to make a damn video" and "Exiting
        # the loops without success is not an option". A refusal is a fix list. The room's round cap (three
        # for velocity) and its deadline release the best cut, so this loop always ends in a film.
        return {"step": "rebuild",
                "do": "fix exactly what the gate refused and rebuild the film, then run the same gate again. "
                      "Never a photo post for a refusal: the room's round cap and its deadline release the "
                      "best cut, and the AI tells review records its open items at its second round."}
    if event == "budget_spent":
        return {"step": "keep_voice",
                "do": "the Gemini budget is spent: put narration.json back to the locked lines (their takes "
                      "are cached and cost nothing) and fix the picture instead. The room locks what it has "
                      "and scores the rest. Never a photo post for a spent budget."}
    if event in REBUILDS and history.count(event) < REBUILDS[event]:
        return {"step": "rebuild",
                "do": "render again: reinstall the kit (video_kit.py install keeps every custom shot), "
                      "render stills of the failing frames first, then the film with --concurrency 2. "
                      f"After {REBUILDS[event]} rebuilds of one break the story posts as a photo post."}
    fallback = PHOTO_FALLBACK[event]
    return {"step": "photo_post", "fallback": fallback,
            "do": f"post this story today as a photo post: one strong image drawn for the story (a "
                  f"coded map when it shows places) and full per-platform captions, format \"art\" "
                  f"with \"fallback\": \"{fallback}\" in post.json and every photos manifest. A "
                  "still photo post is not a video, so the voice rule does not bind it. YouTube takes "
                  "video only and is the one platform a photo post skips."}


def ladder_path(edition):
    return REPO / "out" / "velocity" / edition / "ladder.json"


def ladder(edition, event, detail="", platform=None, path=None):
    """Log `event` for `edition` in its scratch ladder file and return the next step."""
    if not EDITION_RE.fullmatch(edition or ""):
        raise ValueError(f"edition id {edition!r} is not <date>-velocity-<1..3>")
    path = Path(path) if path else ladder_path(edition)
    try:
        doc = json.loads(path.read_text())
    except (OSError, ValueError):
        doc = {"edition_id": edition, "events": []}
    history = [e.get("event") for e in doc["events"]]
    step = next_step(event, history, platform)
    doc["events"].append({"at": iso(datetime.now(timezone.utc)), "event": event,
                          "platform": platform, "detail": detail[:300], "next": step["step"]})
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, indent=1) + "\n")
    return step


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
    if m and m.group(1) >= STORY_FROM:
        errs += story_problems(post, m.group(1))
    if m and m.group(1) >= MAPS_FROM:
        errs += map_problems(post)
    bad = [p for p in post.get("platforms", []) if p not in PLATFORMS]
    if bad:
        errs.append(f"unknown platforms {bad}")
    errs += copy_problems(post.get("headline", ""), "headline")
    return errs


def map_problems(post):
    """A velocity post that shows a map carries the map's declaration, and the map is correct
    (owner, December 9th, 2026: maps must be geographically correct). `map` is null when the post
    shows no map, or the declaration scripts/geo_check.py checks: the projection and each labeled
    place's drawn point, every place from assets/geo/ak-gazetteer.json (USGS GNIS)."""
    if "map" not in post:
        return ["map must be null (the post shows no map) or the map's declaration "
                "({projection, labels}, see scripts/geo_check.py), so its places can be checked"]
    if post["map"] is None:
        return []
    sys.path.insert(0, str(REPO / "scripts"))
    import geo_check
    return [f"map: {x}" for x in geo_check.map_problems(post["map"])]


def alaska_names():
    """Alaska, Alaskans and every place in assets/geo/alaska-places.json, lower case."""
    names = {"alaska", "alaskan", "alaskans"}
    try:
        doc = json.loads((REPO / "assets" / "geo" / "alaska-places.json").read_text())
        names |= {str(p.get("name", "")).lower() for p in doc.get("places", []) if p.get("name")}
    except (OSError, ValueError):
        pass
    return names


def story_problems(post, edition_date):
    """Why a velocity post's story does not matter to people in Alaska now, or [] (owner,
    December 9th, 2026). Stakes, who is affected, a fresh source date and an online slot."""
    errs = []
    stakes = post.get("stakes")
    stakes = [stakes] if isinstance(stakes, str) else (stakes or [])
    if not stakes or any(k not in STAKES for k in stakes):
        errs.append(f"stakes must name what the story touches in Alaskans' lives now, one or more of "
                    f"{sorted(STAKES)} (owner, December 9th, 2026: the story matters, its relevance "
                    f"matters). Got {post.get('stakes')!r}. Abstract policy with no local stake is the "
                    "governor post that drew 48 views: pick a story with one")
    who = str(post.get("who") or "").strip()
    sentences = [x for x in re.split(r"(?<=[.!?])\s+", who) if x.strip()]
    low = f" {norm(who)} "
    if not (WHO_MIN <= len(who) <= WHO_MAX) or len(sentences) != 1:
        errs.append(f"who must be one plain sentence of {WHO_MIN} to {WHO_MAX} characters on who in "
                    "Alaska is affected and how")
    elif not any(f" {norm(n)} " in low for n in alaska_names()):
        errs.append("who must name the Alaskans affected (Alaska, Alaskans or an Alaska place)")
    errs += copy_problems(who, "who") if who else []
    try:
        src = datetime.fromisoformat(str(post.get("source_date") or "")).date()
        age = (datetime.fromisoformat(edition_date).date() - src).days
        if not -FUTURE_DAYS <= age <= FRESH_DAYS:
            errs.append(f"source_date {src.isoformat()} is {age} days from the edition's Alaska date, and a "
                        f"velocity story's primary source falls within {FRESH_DAYS} days (timing matters)")
    except ValueError:
        errs.append("source_date must be the primary source's date, YYYY-MM-DD")
    lands = post.get("lands") or {}
    missing = sorted(set(post.get("platforms") or []) - set(lands))
    if missing:
        errs.append(f"lands must give the scheduled or posted UTC time on every platform, missing {missing}")
    lo, hi = ONLINE_HOURS
    # A breaking alert's Telegram copy posts at once, at any hour (the routine's Telegram-first rule and
    # post_windows.py). record refused that real time on No.139's velocity-2 (December 16th, 2026), so an
    # edition that carries its alert block is exempt on Telegram only.
    alert = post.get("alert") if isinstance(post.get("alert"), dict) else {}
    alert_ok = alert.get("kind") in ("deadline", "window-open", "breaking") and bool(alert.get("date"))
    for platform, when in sorted(lands.items()):
        at = parse_time(when)
        if not at:
            errs.append(f"lands {platform} {when!r} is not a time")
        elif platform == "telegram" and alert_ok:
            continue
        elif not online(at):
            errs.append(f"{platform} lands {windows().to_local(at).strftime('%a %H:%M %Z')}, outside the "
                        f"Alaska online hours {lo}:00 to {hi}:00. Schedule it when Alaskans are online")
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
    rounds = 0
    if readable:
        try:
            rounds = int(json.loads(path.read_text()).get("rounds") or 1)
        except (OSError, ValueError, TypeError):
            rounds = 1
    if readable:
        for key in AI_TELLS:
            val = str(checks.get(key, "")).strip().lower()
            if val == "n/a" and (fmt != "art" or key not in STILL_NA):
                errs.append(f"film_review {key} can't be n/a on a {fmt}")
            elif val not in REVIEW_OK and not (rounds >= REVIEW_ROUNDS and val == "fail"):
                # A film reviewed twice posts with its open items recorded, never stuck after publishing.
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


def owed(now=None, data=None, day=None):
    """What tonight still owes: the Alaska date, the editions recorded and the ones missing."""
    data = data if data is not None else load()
    p = plan(now, data, day)
    missing = [e for e in p["editions"] if not e["recorded"]]
    return {"alaska_date": p["alaska_date"], "owed": OWED,
            "recorded": OWED - len(missing),
            "missing": [e["edition_id"] for e in missing],
            "window_passed": [e["edition_id"] for e in missing if e["would_post_now"]]}


def log_run(data, outcome, note, now=None, cause=None, day=None):
    if outcome not in OUTCOMES:
        return f"outcome must be one of {sorted(OUTCOMES)}"
    o = owed(now, data, day)
    if outcome == "published" and o["missing"]:
        return (f"published means all {OWED} editions are recorded, and {', '.join(o['missing'])} "
                "is not. Make it, then record it.")
    if outcome != "published":
        if not o["missing"]:
            return f"all {OWED} editions are recorded, so the outcome is published"
        if cause not in CAUSES:
            return ("three velocity posts are owed every night (owner, December 6th, 7th and 9th). "
                    f"A short night may only be recorded with one of these causes, and the record is "
                    f"never a pass: {', '.join(f'{k} ({v})' for k, v in CAUSES.items())}. "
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
    ok(all(e["make"] for e in late["editions"]) and late["editions"][0]["would_post_now"],
       "a daytime run still makes an edition whose slots passed (it posts now, paced, never skipped)")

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
    # PHASE 4.6 runs before the deck is scheduled: a reserved routine counts at its own window.
    deck_at = parse_time(windows().plan("x", "carousel", now=base).get("scheduled_date"))
    nine = [{"platform": "x", "profile_username": PROFILE, "success": True,
             "upload_timestamp": iso(base - timedelta(minutes=m))} for m in (10, 20, 30)]
    r_free = x_room(hist + nine[:2], sched, 1, now=base)
    r_held = x_room(hist + nine[:2], sched, 1, now=base, reserve=("carousel",))
    ok(deck_at is not None and r_held["counted"] == r_free["counted"] + 1,
       "a reserved carousel X post is counted before the deck schedules it")
    crowd = [{"profile_username": PROFILE, "platforms": ["x"],
              "scheduled_date": iso(datetime(2026, 12, 6, 14, 30, tzinfo=timezone.utc))}]
    r = x_room([], crowd, 1, now=base)
    ok(r["slot"] == "velocity_2", "a slot with another X post inside 30 minutes is skipped")
    heavy = [{"profile_username": PROFILE, "platforms": ["x"],
              "scheduled_date": iso(datetime(2026, 12, 6, 12, 0, tzinfo=timezone.utc) + timedelta(minutes=50 * i))}
             for i in range(12)]
    r = x_room([], heavy, 1, now=base)
    ok(all(t["live_count"] >= 10 for t in r["tried"]), "every velocity slot full shows the live counts")
    moved = parse_time(r.get("not_before"))
    heavy_times = x_times([], heavy, base)
    ok(r["room"] and r.get("deferred") and moved and moved > parse_time(r["tried"][-1]["scheduled_date"])
       and worst_window(heavy_times, moved) + 1 <= X_CAP and online(moved)
       and r["slot"] == "velocity_1",
       f"X cap full on every velocity slot moves the X copy to a later online time, never drops it "
       f"({r.get('local')})")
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
    day = datetime(2026, 12, 7, 19, 0, tzinfo=timezone.utc)     # 10 AM Alaska, December 7th
    d = {"posts": [], "runs": []}
    o = owed(day, d)
    ok(o["window_passed"] == ["2026-12-07-velocity-1", "2026-12-07-velocity-2"], "a daytime run sees passed windows")
    ok(log_run(d, "partial", "woke at 10 AM", day, "window_passed") is not None,
       "window_passed never excuses an edition that can still land")
    record({**good, "edition_id": "2026-12-07-velocity-3"}, d)
    ok(log_run(d, "partial", "woke at 10 AM", day, "window_passed") is None,
       "window_passed excuses only the editions whose windows passed")

    # No exit from the loop (owner, December 9th, 2026). A logged cause is a record, and every
    # failure has a next step that still posts the story that day.
    d = {"posts": [], "runs": []}
    ok(log_run(d, "none", "Gemini TTS HTTP 402 Payment Required on every model", night, "outage") is None,
       "a cause can still be recorded (the wrap refuses the night, tests/wrap_run_velocity_verify.py)")
    ok(owed(night, d)["missing"] == [f"2026-12-06-velocity-{n}" for n in (1, 2, 3)],
       "a logged cause leaves all three editions owed")
    after_midnight = datetime(2026, 12, 7, 10, 30, tzinfo=timezone.utc)   # 1:30 AM Alaska, December 7th
    ok(owed(after_midnight, d)["alaska_date"] == "2026-12-07"
       and owed(after_midnight, d, "2026-12-06")["missing"] == [f"2026-12-06-velocity-{n}" for n in (1, 2, 3)],
       "--date keeps the run's own night after Alaska midnight")
    hist = []
    steps = []
    for ev in ("gate_refused",) * 6:
        steps.append(next_step(ev, hist))
        hist.append(ev)
    ok(all(st_["step"] == "rebuild" for st_ in steps),
       "a gate refusal always rebuilds the film, never a photo (the room's cap releases the best cut)")
    ok(next_step("voice_failed", [])["fallback"] == "no_voice", "a dead voice posts the story as a photo (no_voice)")
    for ev in ("render_failed", "build_missing", "video_failed"):
        h_ = []
        got = []
        for _ in range(3):
            got.append(next_step(ev, h_))
            h_.append(ev)
        ok([g["step"] for g in got] == ["rebuild", "rebuild", "photo_post"] and got[2]["fallback"] == "render_failed",
           f"{ev} rebuilds twice, then posts the story as a photo")
    ok(next_step("budget_spent", ["budget_spent"])["step"] == "keep_voice",
       "a spent Gemini budget keeps the locked voice, never a photo")
    ok(next_step("platform_cap", [], "youtube")["step"] == "defer_platform", "a platform cap defers that copy")
    ok(next_step("story_failed", [])["step"] == "replace_story", "a failed story is replaced, not skipped")
    ok(next_step("photo_refused", [])["step"] == "fix_photo", "the photo rung fixes and posts, no exit")
    every = [next_step(ev, [], "x")["step"] for ev in LADDER_EVENTS]
    ok(not any(w in " ".join(every) for w in ("stop", "hold", "skip", "none")), "no rung is stop, hold or skip")
    lad = Path(tempfile.mkdtemp()) / "ladder.json"
    ladder("2026-12-06-velocity-2", "render_failed", "remotion crashed", path=lad)
    ladder("2026-12-06-velocity-2", "render_failed", "remotion crashed again", path=lad)
    third = ladder("2026-12-06-velocity-2", "render_failed", "and again", path=lad)
    ok(third["step"] == "photo_post" and len(json.loads(lad.read_text())["events"]) == 3,
       "the ladder file remembers earlier breaks across calls")
    cap = defer("youtube", 2, datetime(2026, 12, 7, 18, 0, tzinfo=timezone.utc), now=night)
    at = parse_time(cap["not_before"])
    ok(at >= datetime(2026, 12, 7, 18, 0, tzinfo=timezone.utc) and pw.to_local(at).strftime("%H:%M") == "09:00",
       f"a YouTube daily limit moves that copy to its next velocity_2 window ({cap['local']})")

    # The story matters (owner, December 9th, 2026): stakes, who, a fresh source and online slots.
    land = {"x": "2026-12-11T14:15:00Z", "linkedin": "2026-12-11T18:45:00Z"}
    sq = {**q, "edition_id": "2026-12-10-velocity-1", "platforms": list(PLATFORMS),
          "stakes": ["power"], "source_date": "2026-12-09",
          "who": "Kenai Peninsula and Anchorage households on Chugach and HEA pay more for power when Cook "
                 "Inlet gas runs short.",
          "lands": {p: "2026-12-11T19:30:00Z" for p in PLATFORMS}, "map": None}
    ok(record(dict(sq), {"posts": [], "runs": []}) == [], "records a story with stakes, who, a fresh source and online slots")
    gov = {**sq, "stakes": [], "who": "The governor named an AI adviser."}
    errs = record(dict(gov), {"posts": [], "runs": []})
    ok(any("stakes" in e for e in errs) and any("who must" in e for e in errs),
       "refuses the governor story with no local stake (48 views) and a who that names no Alaskans")
    ok(any("stakes" in e for e in record({**sq, "stakes": ["novelty"]}, {"posts": [], "runs": []})),
       "refuses a stake outside the list")
    ok(any("source_date" in e for e in record({**sq, "source_date": "2026-12-01"}, {"posts": [], "runs": []})),
       "refuses a source older than the five day window")
    late = {**sq["lands"], "x": "2026-12-11T09:00:00Z"}                 # midnight in Alaska
    ok(any("online hours" in e for e in record({**sq, "lands": late}, {"posts": [], "runs": []})),
       "refuses a slot when Alaskans are asleep")
    tg_late = {**sq["lands"], "telegram": "2026-12-11T09:00:00Z"}
    alert = {"kind": "deadline", "date": "2027-01-14"}
    ok(not any("online hours" in e for e in record({**sq, "lands": tg_late, "alert": alert}, {"posts": [], "runs": []})),
       "an alert's Telegram copy posts at once at any hour (December 16th, 2026)")
    ok(any("online hours" in e for e in record({**sq, "lands": tg_late}, {"posts": [], "runs": []})),
       "without an alert, a midnight Telegram slot is still refused")
    ok(any("lands must give" in e for e in record({**sq, "lands": land}, {"posts": [], "runs": []})),
       "refuses a post that does not say when it lands on every platform")
    two = {**sq, "who": "Homer pays more. Kenai pays more too and the Assembly votes Tuesday."}
    ok(any("one plain sentence" in e for e in record(two, {"posts": [], "runs": []})), "who is one sentence")
    # Maps must be geographically correct (owner, December 9th, 2026): Nikiski on the east shore.
    proj = {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "scale": 15000, "translate": [0, 0]}
    sys.path.insert(0, str(REPO / "scripts"))
    import geo_check
    fwd, _ = geo_check.projector(proj)
    east, west = fwd(-151.2888889, 60.6902778), fwd(-151.80, 60.70)
    good_map = {"projection": proj, "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": east[0], "y": east[1]}]}
    ok(record({**sq, "map": good_map}, {"posts": [], "runs": []}) == [], "records a post whose map plots Nikiski from GNIS")
    wrong = {**good_map, "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": west[0], "y": west[1]}]}
    ok(any(e.startswith("map: Nikiski") for e in record({**sq, "map": wrong}, {"posts": [], "runs": []})),
       "refuses a map with Nikiski on the west shore of Cook Inlet")
    ok(any(e.startswith("map must be") for e in record({k: v for k, v in sq.items() if k != "map"},
                                                        {"posts": [], "runs": []})),
       "refuses a post that doesn't say whether it shows a map")
    ok(story_problems({}, "2026-12-08") and record({**q, "edition_id": "2026-12-09-velocity-3"},
                                                   {"posts": [], "runs": []}) == [],
       "editions before December 10th keep their old record shape")

    # pick-check: the Alaska Airlines list pick of 2026-12-31 fails, a chained pick passes.
    listed = ("Story: The review says the chat assistant resolved nearly half of guest inquiries, that its pilots "
              "have had AI route intelligence since July, and that maintenance teams use AI to find recurring "
              "issues sooner.\n\nFormat: film, the voiced illustrated film (video first): a jet over Alaska, a "
              "chat window answering, a pilot's iPad route, a mechanic checking a flagged part, freight pallets "
              "into Anchorage.\n")
    lp = pick_problems(listed)
    ok(any("no Chain" in x for x in lp) and any("5 parallel scenes" in x for x in lp),
       "pick-check refuses a listed pick with no chain (velocity-3, December 31st)")
    chained = ("Story: 64 wildfire spread models trained on 1,115 fires.\n\nChain: crews guess where a fire runs "
               "tomorrow BUT 64 models learned from 1,115 fires THEREFORE last week's burn now says more than the "
               "model\n\nFormat: film, the voiced illustrated film (video first); the story has a place and a "
               "moving process to draw.\n")
    ok(pick_problems(chained) == [], f"pick-check passes a chained pick {pick_problems(chained)}")
    ok(any("AND THEN" in x for x in pick_problems("Chain: a AND THEN b AND THEN c BUT d\n")),
       "pick-check refuses a chain that is mostly AND THEN")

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
    c = sub.add_parser("pick-check")
    c.add_argument("files", nargs="+")
    c = sub.add_parser("x-room")
    c.add_argument("--history", action="append", default=[], help="a saved `read history` result; repeat per page")
    c.add_argument("--scheduled", required=True, help="a saved `read scheduled` result")
    c.add_argument("--edition", type=int, choices=(1, 2, 3), required=True)
    c.add_argument("--reserve", action="append", default=[],
                   choices=("carousel", "video", "news", "news_2", "roundup"),
                   help="a routine whose X post this run has not scheduled yet (PHASE 4.6: carousel)")
    c.add_argument("--now")
    c = sub.add_parser("record")
    c.add_argument("--post", required=True, help="JSON file with the published post")
    c = sub.add_parser("owed")
    c.add_argument("--now")
    c.add_argument("--date", help="the run date (YYYY-MM-DD, Alaska) when the run is past local midnight")
    c = sub.add_parser("ladder")
    c.add_argument("--edition", required=True, help="<date>-velocity-<n>")
    c.add_argument("--event", required=True, choices=sorted(LADDER_EVENTS))
    c.add_argument("--platform", choices=PLATFORMS)
    c.add_argument("--detail", default="", help="what failed, the gate and its words")
    c = sub.add_parser("defer")
    c.add_argument("--platform", required=True, choices=PLATFORMS)
    c.add_argument("--edition", type=int, choices=(1, 2, 3), required=True)
    c.add_argument("--after", help="UTC ISO time the cap clears, default now")
    c.add_argument("--now")
    c = sub.add_parser("log")
    c.add_argument("--outcome", required=True)
    c.add_argument("--note", required=True)
    c.add_argument("--cause", choices=sorted(CAUSES))
    c.add_argument("--now")
    c.add_argument("--date", help="the run date (YYYY-MM-DD, Alaska) when the run is past local midnight")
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
    if a.cmd == "pick-check":
        bad = 0
        for f in a.files:
            probs = pick_problems(Path(f).read_text(), f)
            bad += len(probs)
            print("\n".join(probs) if probs else f"{f}: one chain, OK")
        return 1 if bad else 0
    if a.cmd == "copy-check":
        probs, seen = [], {}
        for f in a.files:
            text = Path(f).read_text()
            stem = Path(f).stem
            if stem.endswith(("_comment", "_title")):
                # A first comment or a title is not a post: it keeps the owner's word rules but not the
                # LinkedIn depth rule (December 10th, 2026: linkedin_comment.txt failed as a short post).
                probs += copy_problems(text, f)
                continue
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
        res = x_room(history, scheduled, a.edition, now=now, reserve=a.reserve)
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
        res = owed(now, data, getattr(a, "date", None))
        print(json.dumps(res, indent=1))
        # Every missing edition is owed, a passed window included: it posts now, paced.
        return 1 if res["missing"] else 0
    if a.cmd == "log":
        err = log_run(data, a.outcome, a.note, now, a.cause, a.date)
        if err:
            print(err)
            return 2
        save(data)
        if a.outcome != "published":
            left = owed(now, data, a.date)["missing"]
            print(f"logged as a record of what was tried, not a pass. Still owed: {', '.join(left)}. "
                  "Run `velocity.py ladder` for each and post them today; scripts/wrap_run.py refuses "
                  "(exit 4) until three are recorded.")
            return 1
        print("logged")
        return 0
    if a.cmd == "ladder":
        step = ladder(a.edition, a.event, a.detail, a.platform)
        print(json.dumps(step, indent=1))
        return 0
    if a.cmd == "defer":
        after = parse_time(a.after) or now
        print(json.dumps(defer(a.platform, a.edition, after, now=now), indent=1))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())

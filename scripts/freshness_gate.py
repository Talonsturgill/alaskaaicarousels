#!/usr/bin/env python3
"""THE FIVE DAY RULE, enforced in code (owner, December 6th, 2026).

Every story this publication tells must be about something that happened in
the last five days. Run No.133 (2026-12-05) led its deck on a Notice of Intent
to Award dated September 4th and covered the gap with a "timing honesty" line
in selection.md. A sentence in a prompt did not stop it, so this gate does.

THE RULE
  The LEAD story's primary event must fall within LEAD_DAYS (5) of the run
  date. The primary event is the dated action at the story's primary source:
  a filing, a vote, a release, a payment, a launch, a publication, an award,
  a decision. For an UPDATE the primary event is the new development itself,
  dated at its own primary source.

  Every OTHER story (secondary stories in the deck, runners-up, velocity
  picks that are not the lead) must have a primary event within OTHER_DAYS
  (14), unless it carries a new_development dated within LEAD_DAYS (5).

  A repost date, an aggregator's date, a scout's summary date or the day a
  page was retrieved NEVER counts. The gate refuses an event whose `basis`
  says so and an event URL on a known repost or aggregator host.

  An event dated after the run date has not happened yet. One day ahead is
  tolerated because the run date is an Anchorage date and an Eastern or UTC
  publisher can date the same moment a day later; anything further ahead is
  a scheduled event and is refused.

THE FILE  out/<date>/candidates.json (velocity: out/velocity/<edition>/)
  The same finalists list scripts/beat_weight.py ranks, each entry carrying
  its primary event too:
  [{"id": "short-slug", "headline": "one line", ...beat_weight fields...,
    "role": "lead" | "secondary" | "candidate",
    "primary_event": {"kind": "filing", "date": "YYYY-MM-DD",
                      "url": "https://primary.source/...",
                      "what": "the dated action, one line"},
    "new_development": {"kind": ..., "date": ..., "url": ..., "what": ...}},
   ...]
  {"run_date": ..., "stories": [...]} is read too. `new_development` is
  optional, a missing role is "candidate", and exactly one entry has role
  "lead". With --pool no lead is named yet: every entry is judged as a lead
  would be, and the run ranks only the LEAD-ELIGIBLE ones.

THE SCOUT CHECK  out/<date>/scouts/*.json, one file per scout, the scout's
  own JSON. A scout comes back FULL when it carries at least its beat's
  minimum of fresh stories (OTHER rule) with a primary source URL and an event
  date. It may instead come back EMPTY only by saying so plainly:
  "nothing_new": {"searched": N, "queries": [...N strings...],
                  "statement": "searched N queries, found nothing new"}
  with N at least MIN_SEARCHES_BEFORE_EMPTY. Anything else is THIN, and a
  THIN scout is re-briefed once with its fallback queries.

Usage:
  python3 scripts/freshness_gate.py candidates --date 2026-12-05 \
      --file out/2026-12-05/candidates.json [--pool] [--write out/2026-12-05/freshness.json] [--json]
  python3 scripts/freshness_gate.py scouts --date 2026-12-05 --dir out/2026-12-05/scouts [--json]
  python3 scripts/freshness_gate.py feeds [--beat maritime]   (the scout feed list for a brief)
  python3 scripts/freshness_gate.py --self-test

Exit codes (both subcommands)
  0  PASS
  1  FAIL. candidates: the lead is stale, missing or malformed, or a story with
     role "secondary" is stale. Pick another lead; the run never builds on a
     failed lead. scouts: a scout came back THIN, or no scout found a single
     lead-eligible story.
  2  the check could not run (missing or unparseable file). Fail closed.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import tempfile
import urllib.parse
from pathlib import Path
from zoneinfo import ZoneInfo

LEAD_DAYS = 5
OTHER_DAYS = 14
FUTURE_TOLERANCE_DAYS = 1
ANCHORAGE = ZoneInfo("America/Anchorage")
REPO = Path(__file__).resolve().parent.parent
NEWS_SOURCES = REPO / "config" / "news_sources.json"

# The kinds of dated action that make an event. "publication" is a primary
# source publishing its own document (a report, a dataset, a paper), never a
# news outlet re-running someone else's story.
EVENT_KINDS = frozenset({
    "filing", "vote", "release", "payment", "launch", "publication", "award",
    "decision", "notice", "contract", "ruling", "order", "signing", "hearing",
    "report", "deployment", "announcement", "grant", "permit", "meeting",
    "testimony", "dataset", "paper", "measurement", "incident",
})

# Dates that never count, however they are labelled.
BANNED_BASES = frozenset({
    "repost", "republication", "republished", "syndication", "aggregator",
    "summary", "scout", "scout_summary", "retrieved", "accessed", "crawl",
    "index", "updated", "modified",
})

# Hosts whose date is a repost or an aggregation, never the event.
REPOST_HOSTS = (
    "news.google.com", "msn.com", "yahoo.com", "newsbreak.com",
    "flipboard.com", "ground.news", "feedspot.com", "smartnews.com",
    "apple.news", "archive.org", "archive.ph", "newsnow.co.uk",
)

ROLES = ("lead", "secondary", "candidate")

# The six scout beats of the daily routine's Phase 2, in spawn order.
BEAT_KEYS = ("maritime", "science", "power", "policy", "field", "community")

# Scout minimums. Maritime and science perform best (view scorecard lift 1.83
# and 1.59 on 2026-12-05), so their scouts run first and owe one more story.
BEAT_MIN_FRESH = {"maritime": 4, "science": 4}
DEFAULT_MIN_FRESH = 3
MIN_SEARCHES_BEFORE_EMPTY = 12


def parse_day(value):
    """A date or an ISO datetime as an Anchorage calendar day. None if bad."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            return dt.date.fromisoformat(text)
        moment = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None
    if moment.tzinfo is None:
        return moment.date()
    return moment.astimezone(ANCHORAGE).date()


def _host(url):
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return None
    if parts.scheme not in ("http", "https") or not parts.hostname:
        return None
    return parts.hostname.lower()


def event_problems(event, label):
    """Shape problems with one dated event. Empty list means usable."""
    if not isinstance(event, dict):
        return ["%s is missing (a dated action at a primary source: kind, date, url)" % label]
    probs = []
    kind = str(event.get("kind", "")).strip().lower()
    if kind not in EVENT_KINDS:
        probs.append("%s.kind %r is not a dated action (%s)"
                     % (label, event.get("kind"), ", ".join(sorted(EVENT_KINDS))))
    if parse_day(event.get("date")) is None:
        probs.append("%s.date %r is not YYYY-MM-DD or an ISO time" % (label, event.get("date")))
    host = _host(event.get("url", ""))
    if host is None:
        probs.append("%s.url %r is not an http(s) primary source URL" % (label, event.get("url")))
    elif any(host == h or host.endswith("." + h) for h in REPOST_HOSTS):
        probs.append("%s.url is on %s, a repost or aggregator host; cite the primary source"
                     % (label, host))
    basis = str(event.get("basis", "")).strip().lower()
    if basis in BANNED_BASES:
        probs.append("%s.basis %r: a repost, summary or retrieval date never counts"
                     % (label, event.get("basis")))
    return probs


def age_days(event, run_date):
    return (run_date - parse_day(event["date"])).days


def _age_ok(age, limit):
    return -FUTURE_TOLERANCE_DAYS <= age <= limit


def _describe(age):
    if age < 0:
        return "%d day(s) after the run date" % -age
    return "%d day(s) old" % age


def judge(story, run_date):
    """One story's verdict: dict with ok, role, reasons, ages."""
    role = story.get("role", "candidate") if isinstance(story, dict) else None
    sid = (story.get("id") or story.get("headline") or story.get("title") or "?") \
        if isinstance(story, dict) else "?"
    out = {"id": sid, "role": role, "ok": False, "reasons": []}
    if not isinstance(story, dict):
        out["reasons"].append("story is not an object")
        return out
    if role not in ROLES:
        out["reasons"].append("role %r is not one of %s" % (role, ", ".join(ROLES)))
        return out
    if any(k in story for k in ("repost_date", "summary_date", "scout_date")) and \
            not isinstance(story.get("primary_event"), dict):
        out["reasons"].append("only a repost or summary date was given; "
                              "the primary event's own date is required")
        return out
    probs = event_problems(story.get("primary_event"), "primary_event")
    if probs:
        out["reasons"] += probs
        return out
    age = age_days(story["primary_event"], run_date)
    out["primary_event_age"] = age
    dev = story.get("new_development")
    dev_age = None
    if dev is not None:
        dprobs = event_problems(dev, "new_development")
        if dprobs:
            out["reasons"] += dprobs
        else:
            dev_age = age_days(dev, run_date)
            out["new_development_age"] = dev_age

    if age < -FUTURE_TOLERANCE_DAYS:
        out["reasons"].append("primary event is %s: a scheduled event has not happened"
                              % _describe(age))
        return out
    if role == "lead":
        if _age_ok(age, LEAD_DAYS):
            out["ok"] = True
        else:
            out["reasons"].append(
                "LEAD primary event is %s; the lead must be within %d days. "
                "For an UPDATE, the primary event IS the new development at its "
                "own primary source" % (_describe(age), LEAD_DAYS))
        return out
    if _age_ok(age, OTHER_DAYS):
        out["ok"] = True
    elif dev_age is not None and _age_ok(dev_age, LEAD_DAYS):
        out["ok"] = True
        out["via"] = "new_development"
    else:
        extra = ("" if dev_age is None else
                 "; its new development is %s" % _describe(dev_age))
        out["reasons"].append(
            "primary event is %s, past %d days, with no new development "
            "within %d days%s" % (_describe(age), OTHER_DAYS, LEAD_DAYS, extra))
    return out


def stories_of(doc):
    """The finalists list (beat_weight's shape) or {"stories": [...]}."""
    if isinstance(doc, list):
        return doc
    if isinstance(doc, dict) and isinstance(doc.get("stories"), list):
        return doc["stories"]
    return None


def _with_role(story, role):
    return dict(story, role=role) if isinstance(story, dict) else story


def evaluate(doc, run_date, pool=False):
    """The whole file. Returns (code, report). With pool, no lead is named
    yet and every entry is judged as a lead would be."""
    report = {"run_date": run_date.isoformat(), "lead_days": LEAD_DAYS,
              "other_days": OTHER_DAYS, "verdict": "FAIL", "problems": [],
              "stories": []}
    stories = stories_of(doc)
    if stories is None:
        report["problems"].append("file must be a list of finalists or "
                                  '{"run_date": ..., "stories": [...]}')
        return 1, report
    declared = doc.get("run_date") if isinstance(doc, dict) else None
    if declared and parse_day(declared) != run_date:
        report["problems"].append("file run_date %s does not match --date %s"
                                  % (declared, run_date.isoformat()))
    if pool:
        verdicts = [judge(_with_role(s, "lead"), run_date) for s in stories]
        report["stories"] = verdicts
        report["lead_eligible"] = [v["id"] for v in verdicts if v["ok"]]
        report["rejected"] = [v["id"] for v in verdicts if not v["ok"]]
        if not report["lead_eligible"]:
            report["problems"].append("no finalist has a primary event within %d days"
                                      % LEAD_DAYS)
        if report["problems"]:
            return 1, report
        report["verdict"] = "PASS"
        return 0, report
    stories = [_with_role(s, "candidate") if isinstance(s, dict) and "role" not in s else s
               for s in stories]
    verdicts = [judge(s, run_date) for s in stories]
    report["stories"] = verdicts
    leads = [v for v in verdicts if v["role"] == "lead"]
    if len(leads) != 1:
        report["problems"].append("exactly one story must have role lead; found %d" % len(leads))
    for v in verdicts:
        if v["ok"]:
            continue
        if v["role"] in ("lead", "secondary") or v["role"] not in ROLES:
            report["problems"].append("%s %s: %s" % (v["role"], v["id"], "; ".join(v["reasons"])))
    report["rejected"] = [v["id"] for v in verdicts if not v["ok"]]
    report["eligible"] = [v["id"] for v in verdicts if v["ok"]]
    if report["problems"]:
        return 1, report
    report["verdict"] = "PASS"
    report["lead"] = leads[0]["id"]
    return 0, report


# ------------------------------------------------------------------ scouts

def beat_key(beat):
    text = str(beat or "").lower()
    for key in BEAT_MIN_FRESH:
        if key in text:
            return key
    return None


def min_fresh(beat):
    return BEAT_MIN_FRESH.get(beat_key(beat), DEFAULT_MIN_FRESH)


def scout_story_event(story):
    """A scout story's primary event: its own primary_event, never a pub_date
    of a secondary source."""
    ev = story.get("primary_event") if isinstance(story, dict) else None
    return ev if isinstance(ev, dict) else None


def _scout_key(story):
    ev = scout_story_event(story) or {}
    title = story.get("story_title") or story.get("headline") or story.get("id") or ""
    return (str(ev.get("url", "")).strip(), str(ev.get("date", "")).strip(),
            " ".join(str(title).lower().split()))


def scout_stories(doc):
    """A scout's story list. The scout agent returns `stories`; Phase 2's prose
    says "fresh candidates", and a showrunner's brief that asked for a
    `candidates` list made all six of No.135's scouts read 0 fresh and the gate
    print "no lead can pass" (2026-12-07; No.134 hand-normalized the same keys
    on 2026-12-06). Both keys are read. An entry under `candidates` that is the
    same story as one under `stories` (same primary event url, date and title)
    counts once, so a file carrying both copies is never counted double."""
    out, seen = [], set()
    for key in ("stories", "candidates"):
        rows = doc.get(key) if isinstance(doc.get(key), list) else []
        keys_here = set()
        for s in rows:
            if not isinstance(s, dict):
                continue
            k = _scout_key(s)
            if key == "candidates" and k in seen:
                continue
            keys_here.add(k)
            out.append(s)
        seen |= keys_here
    return out


def judge_scout(doc, run_date, name="scout"):
    out = {"scout": name, "beat": None, "status": "THIN", "fresh": 0,
           "lead_eligible": 0, "need": DEFAULT_MIN_FRESH, "reasons": []}
    if not isinstance(doc, dict):
        out["reasons"].append("scout output is not a JSON object")
        return out
    out["beat"] = doc.get("beat")
    # The beat text names the beat; the file name (out/<date>/scouts/<key>.json)
    # is the fallback, so a terse "beat" field cannot lower the minimum.
    out["need"] = need = max(min_fresh(doc.get("beat")), min_fresh(name))
    if not any(isinstance(doc.get(k), list) for k in ("stories", "candidates")):
        # A renamed key reads as an empty list, and an empty list beside a plain
        # nothing_new passes as EMPTY_DECLARED. Missing is not empty: fail at the
        # boundary and name the key (2026-12-07 weekly pass, the consumer-checked
        # contract in tianpan.co's "output coupling trap").
        out["reasons"].append("the scout's JSON carries no `stories` list (keys: %s); "
                              "re-brief it with the return shape in .claude/agents/scout.md"
                              % ", ".join(sorted(map(str, doc.keys()))[:12]))
        return out
    stories = scout_stories(doc)
    fresh = lead_ok = 0
    for s in stories:
        ev = scout_story_event(s)
        if ev is None:
            continue
        v = judge({"id": s.get("story_title") or s.get("headline") or s.get("id") or "?",
                   "role": "candidate",
                   "primary_event": ev, "new_development": s.get("new_development")},
                  run_date)
        if v["ok"]:
            fresh += 1
            if _age_ok(v["primary_event_age"], LEAD_DAYS) or \
                    _age_ok(v.get("new_development_age", 10 ** 6), LEAD_DAYS):
                lead_ok += 1
    out["fresh"], out["lead_eligible"] = fresh, lead_ok
    if fresh >= need:
        out["status"] = "FULL"
        return out
    empty = doc.get("nothing_new")
    if isinstance(empty, dict):
        searched = empty.get("searched")
        queries = empty.get("queries") if isinstance(empty.get("queries"), list) else []
        queries = [q for q in queries if isinstance(q, str) and q.strip()]
        if (isinstance(searched, int) and searched >= MIN_SEARCHES_BEFORE_EMPTY
                and len(queries) >= MIN_SEARCHES_BEFORE_EMPTY
                and str(empty.get("statement", "")).strip()):
            out["status"] = "EMPTY_DECLARED"
            out["searched"] = searched
            return out
        out["reasons"].append(
            "nothing_new must list at least %d queries actually run, with searched "
            ">= %d and a statement" % (MIN_SEARCHES_BEFORE_EMPTY, MIN_SEARCHES_BEFORE_EMPTY))
    out["reasons"].append(
        "%d fresh stories with a primary_event (kind, date, url) inside the window; "
        "this beat owes %d, or a plain nothing_new after %d queries"
        % (fresh, need, MIN_SEARCHES_BEFORE_EMPTY))
    return out


def evaluate_scouts(scout_dir, run_date):
    files = sorted(Path(scout_dir).glob("*.json"))
    report = {"run_date": run_date.isoformat(), "scouts": [], "verdict": "FAIL"}
    if not files:
        report["problem"] = "no scout JSON files in %s" % scout_dir
        return 2, report
    for f in files:
        try:
            doc = json.loads(f.read_text())
        except (OSError, ValueError) as e:
            report["scouts"].append({"scout": f.name, "status": "THIN",
                                     "reasons": ["does not parse (%s)" % type(e).__name__]})
            continue
        report["scouts"].append(judge_scout(doc, run_date, f.name))
    thin = [s for s in report["scouts"] if s["status"] == "THIN"]
    lead_total = sum(s.get("lead_eligible", 0) for s in report["scouts"])
    report["lead_eligible_total"] = lead_total
    report["fresh_total"] = sum(s.get("fresh", 0) for s in report["scouts"])
    if thin:
        report["problem"] = "%d scout(s) came back THIN: %s" % (
            len(thin), ", ".join(s["scout"] for s in thin))
        return 1, report
    if lead_total == 0:
        report["problem"] = ("no scout found a story whose primary event is within %d "
                             "days, so no lead can pass; run the fallback sweep" % LEAD_DAYS)
        return 1, report
    report["verdict"] = "PASS"
    return 0, report


# ------------------------------------------------------------------ feeds

def scout_feeds(beat=None, path=NEWS_SOURCES):
    """The verified scout feeds, maritime and science first, filtered by beat."""
    rows = json.loads(Path(path).read_text()).get("scout_feeds", [])
    if beat:
        rows = [r for r in rows if beat in r.get("beats", [])]
    first = {"maritime": 0, "science": 1}
    return sorted(rows, key=lambda r: min((first.get(b, 9) for b in r.get("beats", [])), default=9))


# ------------------------------------------------------------------ output

def print_candidates(code, report):
    head = "FRESHNESS GATE: %s" % report["verdict"]
    if "lead_eligible" in report:
        head += " (pool) -- lead-eligible: %s" % (", ".join(map(str, report["lead_eligible"])) or "none")
    elif code == 0:
        lead = next(v for v in report["stories"] if v["role"] == "lead")
        head += " -- lead %s, primary event %s" % (lead["id"], _describe(lead["primary_event_age"]))
    print(head)
    for v in report.get("stories", []):
        mark = ("LEAD-OK" if "lead_eligible" in report else "ok") if v["ok"] else "REJECT"
        age = v.get("primary_event_age")
        print("  %-6s %-9s %-40s %s" % (mark, v["role"], str(v["id"])[:40],
                                        "" if age is None else _describe(age)))
        for r in v["reasons"]:
            print("           %s" % r)
    for p in report.get("problems", []):
        print("  PROBLEM: %s" % p)
    if code:
        print("  The run does not build on this lead. Pick a lead whose primary event "
              "is within %d days of %s, or run the fallback sweep." % (LEAD_DAYS, report["run_date"]))


def print_scouts(code, report):
    print("SCOUT GATE: %s" % report["verdict"])
    for s in report["scouts"]:
        print("  %-15s %-30s fresh %s/%s  lead-eligible %s" % (
            s["status"], str(s.get("beat") or s["scout"])[:30], s.get("fresh", 0),
            s.get("need", DEFAULT_MIN_FRESH), s.get("lead_eligible", 0)))
        for r in s.get("reasons", []):
            print("      %s" % r)
    if report.get("problem"):
        print("  PROBLEM: %s" % report["problem"])


# ------------------------------------------------------------------ self test

def self_test():
    fails, checks = [], [0]

    def ok(cond, what):
        checks[0] += 1
        if not cond:
            fails.append(what)

    run = dt.date(2026, 12, 5)

    def ev(date, kind="filing", url="https://www.commerce.alaska.gov/notice/1", **kw):
        return {"kind": kind, "date": date, "url": url, **kw}

    def doc(*stories):
        return {"run_date": "2026-12-05", "stories": list(stories)}

    # No.133's actual lead: a September 4th Notice of Intent to Award.
    code, rep = evaluate(doc({"id": "no133", "role": "lead",
                              "primary_event": ev("2026-09-04", "award")}), run)
    ok(code == 1, "the September 4th lead of No.133 must fail")
    code, _ = evaluate(doc({"id": "fresh", "role": "lead", "primary_event": ev("2026-12-02")}), run)
    ok(code == 0, "a lead three days old passes")
    code, _ = evaluate(doc({"id": "edge", "role": "lead", "primary_event": ev("2026-11-30")}), run)
    ok(code == 0, "a lead exactly five days old passes")
    code, _ = evaluate(doc({"id": "six", "role": "lead", "primary_event": ev("2026-11-29")}), run)
    ok(code == 1, "a lead six days old fails")
    # An old event does not become a lead through a new development field.
    code, _ = evaluate(doc({"id": "upd", "role": "lead", "primary_event": ev("2026-09-04"),
                            "new_development": ev("2026-12-04")}), run)
    ok(code == 1, "a lead's primary event must itself be fresh")
    # Secondary: 14 days, or 5 via a development.
    code, _ = evaluate(doc({"id": "l", "role": "lead", "primary_event": ev("2026-12-04")},
                           {"id": "s", "role": "secondary", "primary_event": ev("2026-11-21")}), run)
    ok(code == 0, "a secondary 14 days old passes")
    code, _ = evaluate(doc({"id": "l", "role": "lead", "primary_event": ev("2026-12-04")},
                           {"id": "s", "role": "secondary", "primary_event": ev("2026-11-20")}), run)
    ok(code == 1, "a secondary 15 days old fails")
    code, _ = evaluate(doc({"id": "l", "role": "lead", "primary_event": ev("2026-12-04")},
                           {"id": "s", "role": "secondary", "primary_event": ev("2026-10-01"),
                            "new_development": ev("2026-12-01", "vote")}), run)
    ok(code == 0, "an old secondary with a development 4 days old passes")
    # Candidates that fail are rejected without failing the run.
    code, rep = evaluate(doc({"id": "l", "role": "lead", "primary_event": ev("2026-12-04")},
                             {"id": "c", "role": "candidate", "primary_event": ev("2026-08-01")}), run)
    ok(code == 0 and rep["rejected"] == ["c"], "a stale candidate is rejected, not fatal")
    # Repost and summary dates never count.
    code, _ = evaluate(doc({"id": "r", "role": "lead",
                            "primary_event": ev("2026-12-04", url="https://news.google.com/x")}), run)
    ok(code == 1, "an aggregator URL is refused")
    code, _ = evaluate(doc({"id": "r", "role": "lead",
                            "primary_event": ev("2026-12-04", basis="repost")}), run)
    ok(code == 1, "a repost basis is refused")
    code, _ = evaluate(doc({"id": "r", "role": "lead", "repost_date": "2026-12-04"}), run)
    ok(code == 1, "a repost date alone is refused")
    # Future dates: one day of time zone slack, no more.
    code, _ = evaluate(doc({"id": "f", "role": "lead", "primary_event": ev("2026-12-06")}), run)
    ok(code == 0, "one day ahead is time zone slack")
    code, _ = evaluate(doc({"id": "f", "role": "lead", "primary_event": ev("2026-12-09", "hearing")}), run)
    ok(code == 1, "a scheduled hearing has not happened")
    # A UTC timestamp is read as an Anchorage day.
    ok(parse_day("2026-12-01T05:00:00Z") == dt.date(2026, 11, 30), "UTC to Anchorage day")
    # Exactly one lead.
    code, _ = evaluate(doc({"id": "a", "role": "secondary", "primary_event": ev("2026-12-04")}), run)
    ok(code == 1, "no lead fails")
    code, _ = evaluate(doc({"id": "a", "role": "lead", "primary_event": ev("2026-12-04", kind="vibes")}), run)
    ok(code == 1, "an unknown event kind fails")
    # beat_weight's list shape, with and without roles.
    finalists = [{"id": "old", "headline": "h", "editorial": 8, "primary_event": ev("2026-09-04")},
                 {"id": "new", "headline": "h", "editorial": 7, "primary_event": ev("2026-12-03")}]
    code, rep = evaluate(finalists, run, pool=True)
    ok(code == 0 and rep["lead_eligible"] == ["new"], "the pool names who may lead")
    ok(evaluate(finalists[:1], run, pool=True)[0] == 1, "a pool with no fresh finalist fails")
    code, _ = evaluate([dict(finalists[0], role="lead"), finalists[1]], run)
    ok(code == 1, "the list shape still refuses a stale lead")
    code, _ = evaluate([finalists[0], dict(finalists[1], role="lead")], run)
    ok(code == 0, "a stale unroled finalist is a rejected candidate, not fatal")

    # Scouts.
    def story(date, **kw):
        return {"story_title": "t", "primary_event": ev(date), **kw}
    full = {"beat": "Maritime & Arctic", "stories": [story("2026-12-04")] * 4}
    ok(judge_scout(full, run)["status"] == "FULL", "four fresh maritime stories is FULL")
    three = {"beat": "Maritime & Arctic", "stories": [story("2026-12-04")] * 3}
    ok(judge_scout(three, run)["status"] == "THIN", "maritime owes four")
    ok(judge_scout({"beat": "A", "stories": three["stories"]}, run, "maritime.json")["status"]
       == "THIN", "the file name keeps the maritime minimum")
    ok(judge_scout({"beat": "Policy & money", "stories": [story("2026-12-04")] * 3}, run)["status"]
       == "FULL", "other beats owe three")
    stale = {"beat": "Power", "stories": [story("2026-09-04")] * 5}
    ok(judge_scout(stale, run)["status"] == "THIN", "stale stories do not fill a scout")
    nopri = {"beat": "Power", "stories": [{"story_title": "x", "sources": [
        {"url": "https://a.b/c", "pub_date": "2026-12-04"}]}] * 5}
    ok(judge_scout(nopri, run)["status"] == "THIN", "a pub_date without a primary_event is not fresh")
    qs = ["q%d" % i for i in range(12)]
    empty = {"beat": "Community", "stories": [],
             "nothing_new": {"searched": 12, "queries": qs, "statement": "searched 12 queries, found nothing new"}}
    ok(judge_scout(empty, run)["status"] == "EMPTY_DECLARED", "a plain empty after 12 queries is allowed")
    lazy = {"beat": "Community", "stories": [],
            "nothing_new": {"searched": 4, "queries": qs[:4], "statement": "nothing"}}
    ok(judge_scout(lazy, run)["status"] == "THIN", "an empty after 4 queries is THIN")
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "a.json").write_text(json.dumps(full))
        Path(tmp, "b.json").write_text(json.dumps(empty))
        code, rep = evaluate_scouts(tmp, run)
        ok(code == 0 and rep["lead_eligible_total"] == 4, "a full sweep passes")
        Path(tmp, "c.json").write_text(json.dumps(three))
        ok(evaluate_scouts(tmp, run)[0] == 1, "one thin scout fails the sweep")
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "a.json").write_text(json.dumps(
            {"beat": "Power", "stories": [story("2026-11-25")] * 3}))
        code, rep = evaluate_scouts(tmp, run)
        ok(code == 1 and "no lead can pass" in rep["problem"], "a sweep with no lead-eligible story fails")
    with tempfile.TemporaryDirectory() as tmp:
        ok(evaluate_scouts(tmp, run)[0] == 2, "no scout files fails closed")
    # 2026-12-07 (No.135): a scout that returned `candidates` is read, and a
    # file carrying the same stories under both keys is not counted twice.
    cands = {"beat": "Policy & money", "candidates": [
        {"headline": "h%d" % i, "primary_event": dict(ev("2026-12-04"), url="https://a.gov/%d" % i)}
        for i in range(3)]}
    ok(judge_scout(cands, run)["status"] == "FULL" and judge_scout(cands, run)["lead_eligible"] == 3,
       "a scout's `candidates` list is read")
    both = dict(cands, stories=cands["candidates"][:2])
    ok(judge_scout(both, run)["fresh"] == 3, "the same story under both keys counts once")
    dup = {"beat": "Policy & money", "stories": cands["candidates"][:2],
           "candidates": cands["candidates"][:2]}
    ok(judge_scout(dup, run)["status"] == "THIN", "a copied list can't fill a thin scout")
    ok(judge_scout({"beat": "Power", "candidates": [story("2026-09-04")] * 5}, run)["status"]
       == "THIN", "stale candidates do not fill a scout")
    renamed = {"beat": "Community", "results": [story("2026-12-04")] * 3,
               "nothing_new": {"searched": 12, "queries": qs, "statement": "searched 12 queries, found nothing new"}}
    r = judge_scout(renamed, run)
    ok(r["status"] == "THIN" and "no `stories` list" in r["reasons"][0],
       "a renamed list is THIN by name, never an EMPTY_DECLARED")

    if fails:
        print("FRESHNESS GATE SELF-TEST: FAIL")
        for f in fails:
            print("  " + f)
        return 1
    print("FRESHNESS GATE SELF-TEST: PASS (%d checks)" % checks[0])
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--self-test" in argv:
        return self_test()
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("candidates")
    c.add_argument("--date", required=True, help="the run's Anchorage date, YYYY-MM-DD")
    c.add_argument("--file", required=True)
    c.add_argument("--write", help="write the verdict JSON here")
    c.add_argument("--pool", action="store_true",
                   help="no lead named yet: list which finalists may lead")
    c.add_argument("--json", action="store_true")
    s = sub.add_parser("scouts")
    s.add_argument("--date", required=True)
    s.add_argument("--dir", required=True)
    s.add_argument("--json", action="store_true")
    f = sub.add_parser("feeds")
    f.add_argument("--beat", choices=BEAT_KEYS)
    a = ap.parse_args(argv)
    if a.cmd == "feeds":
        rows = scout_feeds(a.beat)
        for r in rows:
            print("%s  %s  (newest item seen %s, verified %s)%s" % (
                r["url"], r["outlet"], r.get("newest_item_seen", "?"), r.get("verified", "?"),
                "  " + r["note"] if r.get("note") else ""))
        if not rows:
            print("no scout feed is listed for beat %r; read the maritime and science feeds" % a.beat)
        return 0
    run_date = parse_day(a.date)
    if run_date is None:
        print("FRESHNESS GATE: could not run, --date %r is not YYYY-MM-DD" % a.date)
        return 2
    if a.cmd == "scouts":
        code, report = evaluate_scouts(a.dir, run_date)
        if a.json:
            print(json.dumps(report, indent=1))
        else:
            print_scouts(code, report)
        return code
    try:
        doc = json.loads(Path(a.file).read_text())
    except (OSError, ValueError) as e:
        print("FRESHNESS GATE: could not run, %s (%s). Fail closed: no lead is approved."
              % (a.file, type(e).__name__))
        return 2
    code, report = evaluate(doc, run_date, pool=a.pool)
    if a.write:
        Path(a.write).write_text(json.dumps(report, indent=1) + "\n")
    if a.json:
        print(json.dumps(report, indent=1))
    else:
        print_candidates(code, report)
    return code


if __name__ == "__main__":
    sys.exit(main())

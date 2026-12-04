#!/usr/bin/env python3
"""The weekly roundup lane: "what moved in Alaska AI this week", once a week, everywhere.

Owner, December 2nd, 2026, on a call: "I like the idea of like what moved in AI this week as a
post for each brand ... You figure it out how to do it, how what is best." Fully autonomous, no
review step, Alaska AI only. The lane's run instructions are prompts/weekly_roundup_routine.md.
It runs inside the daily "Alaska AI Docket" routine (PHASE 13.4), because only that routine's
environment holds the Upload-Post credentials, and the owner asked for no new daily automation.

THE SHAPE. One short, scannable deck a week: a cover that lists the week's moves, one slide per
move (3 to 5), and an optional "what to watch" slide of dated next steps. Every number on a slide
must appear in the verbatim evidence the run copied from that move's source. The deck is drawn
here with Pillow in the house look (night background, Fraunces headlines, JetBrains Mono labels,
the gold star mark), so it renders the same way every week, in CI and in the routine, with no
browser. The routine then posts it on every Alaska AI platform the way the agency story lane
posts a story: a Reel (scripts/deck_reel.py) on Instagram, Facebook and YouTube, the PDF on
LinkedIn, the photo carousel on TikTok, Threads, Bluesky and Telegram, 2:3 pins on Pinterest and
one X post, each in its own "roundup" posting window (scripts/post_windows.py).

THE DAY. The run whose Alaska date is a Thursday builds it (the routine fires about 9 PM), so it
posts in Friday's windows. A Friday or Saturday run builds it only when that week's roundup is
still missing, so one missed night never skips a week. The week is the seven Alaska days ending
on that Thursday. Edition identity is `<that Thursday>-weekly`.

  due        is a roundup due on this run, and for which week
  leads      what moved this week according to the repo's own records (daily decks, agency
             stories, agency AI records, docket items, bills), as leads for the run to verify
  check      refuses a roundup.json that breaks the shape or the owner's copy rules
  render     draws the slides (2160x2700 PNG), 1080x1350 JPEGs for social, carousel.pdf and a
             copy.json that deck_reel.py reads for its reading pace
  record     records a published roundup; refuses a second one for the same week
  log        appends one line to the run log, so a daily check sees quiet runs too
  --self-test  hermetic checks, run in CI

Writes only ledger/weekly_roundups.json (record, log) and the files under the --out directory.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LEDGER = REPO / "ledger" / "weekly_roundups.json"
FEED = REPO / "docs" / "feed.json"
AGENCY_STORIES = REPO / "ledger" / "agency_stories.json"
AGENCY_RECORD = REPO / "ledger" / "agency_ai.json"
DOCKET = REPO / "ledger" / "docket.json"
BILLS = REPO / "ledger" / "bills.json"
FONTS = REPO / "assets" / "fonts"

ROUNDUP_DAY = 3                 # Thursday, Alaska time: posts in Friday's windows
CATCH_UP_DAYS = (4, 5)          # Friday and Saturday runs fill a missed week
WEEK_DAYS = 7
MIN_ITEMS, MAX_ITEMS = 3, 5
MAX_WATCH = 3
RUN_LOG_KEEP = 60
OUTCOMES = {"published", "partial", "none", "blocked", "not_due"}
EDITION_RE = re.compile(r"\d{4}-\d{2}-\d{2}-weekly")

# Length limits keep every line inside the slide and the cover index on one line.
LIMITS = {"cover.headline": 64, "item.short": 34, "item.tag": 22, "item.headline": 84,
          "item.body": 230, "item.source_name": 40, "watch.what": 80, "summary": 200}

# The owner's rules for anything published under the brand (config/brand.yaml, CLAUDE.md).
BANNED_MARKS = (("—", "em dash"), ("–", "en dash"), (";", "semicolon"), (":", "colon"))
BANNED_WORDS = re.compile(r"\b(gaps?|matters|patterns?|cannot|game-changer|revolutioni[sz]e|synergy)\b", re.I)
NOT_X_ITS_Y = re.compile(r"\b(it'?s|this is|that'?s) not\b[^.!?]{0,80}[,.]\s*(it'?s|this is|that'?s)\b", re.I)
OPENER = re.compile(r"(?:^|[.!?]\s+|\n)(And|But)\b")
URLISH = re.compile(r"https?://|www\.|\b[a-z0-9-]+\.(?:com|org|gov|net|us|io)\b", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")
BAD_DATE = re.compile(r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|"
                      r"October|November|December)|(?:January|February|March|April|May|June|July|August|"
                      r"September|October|November|December) \d{1,2}\b(?!st|nd|rd|th))")
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")
MONTHS = ("January February March April May June July August September October November "
          "December").split()

# House look, matched to the released decks and scripts/deck_reel.py.
W, H = 2160, 2700
NIGHT = (5, 7, 11)
SNOW = (246, 244, 238)
BODY = (196, 204, 214)
MUTE = (138, 150, 166)
GOLD = (242, 193, 78)
LINE = (40, 52, 70)
M = 150                         # outer margin


def akst_today(now: datetime | None = None) -> date:
    """Alaska calendar date. post_windows.py knows the DST rule; fall back to AKST."""
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    try:
        sys.path.insert(0, str(REPO / "scripts"))
        import post_windows
        return post_windows.to_local(now).date()
    except Exception:  # pragma: no cover
        return (now - timedelta(hours=9)).date()


def ordinal(d: date, year: int | None = None) -> str:
    n = d.day
    suffix = "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    text = "%s %d%s" % (MONTHS[d.month - 1], n, suffix)
    return text if year is None or d.year == year else "%s, %d" % (text, d.year)


def load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def ledger() -> dict:
    if LEDGER.exists() and not isinstance(load(LEDGER, None), dict):
        # A ledger that will not parse could hide a published week, so never start it over.
        raise SystemExit("ledger/weekly_roundups.json does not parse, fix it before recording")
    data = load(LEDGER, None)
    if not isinstance(data, dict):
        data = {"_about": ("The weekly roundup lane's memory, written only by scripts/weekly_roundup.py. "
                           "roundups lists every published weekly roundup, one per week, so a week is "
                           "never posted twice. runs is the log a daily check reads."),
                "roundups": [], "runs": []}
    data.setdefault("roundups", [])
    data.setdefault("runs", [])
    return data


def save(data: dict) -> None:
    LEDGER.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


# --- due ------------------------------------------------------------------------------------

def due(now: datetime | None = None, data: dict | None = None) -> dict:
    today = akst_today(now)
    back = (today.weekday() - ROUNDUP_DAY) % 7
    week_end = today - timedelta(days=back)
    week_start = week_end - timedelta(days=WEEK_DAYS - 1)
    edition = week_end.isoformat() + "-weekly"
    data = ledger() if data is None else data
    done = any(r.get("edition_id") == edition for r in data["roundups"])
    out = {"alaska_date": today.isoformat(), "edition_id": edition, "week_start": week_start.isoformat(),
           "week_end": week_end.isoformat(),
           "label": "%s to %s" % (ordinal(week_start, today.year), ordinal(week_end, today.year))}
    if done:
        return {**out, "due": False, "reason": "this week's roundup is already published"}
    # A run that read the week and found fewer than three real moves settled it (outcome none).
    # Catch-up days are for a week no run finished, so they never research a settled week again.
    for run in data["runs"]:
        try:
            at = datetime.strptime(run.get("at", ""), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            continue
        ran = akst_today(at)
        if run.get("outcome") == "none" and ran - timedelta(days=(ran.weekday() - ROUNDUP_DAY) % 7) == week_end:
            return {**out, "due": False, "reason": "this week was settled with no roundup (fewer than three moves)"}
    if today.weekday() == ROUNDUP_DAY:
        return {**out, "due": True, "reason": "Thursday run, posts in Friday's windows"}
    if today.weekday() in CATCH_UP_DAYS:
        return {**out, "due": True, "reason": "catch-up, this week's roundup is missing"}
    return {**out, "due": False, "reason": "not roundup day (Thursday Alaska time)"}


# --- leads ----------------------------------------------------------------------------------

def _in(day: str, start: date, end: date) -> bool:
    try:
        d = date.fromisoformat(str(day)[:10])
    except ValueError:
        return False
    return start <= d <= end


def leads(start: date, end: date) -> list[dict]:
    """What moved, per the repo's own records. Leads only: the run reads every source itself."""
    out = []
    feed = load(FEED, {})
    for it in feed.get("items", []) if isinstance(feed, dict) else []:
        if _in(it.get("date_published", ""), start, end):
            meta = it.get("_alaska_ai") or {}
            out.append({"key": "deck:" + str(it.get("date_published", ""))[:10], "kind": "daily deck",
                        "date": str(it.get("date_published", ""))[:10], "title": it.get("title", ""),
                        "summary": it.get("summary", ""), "page": it.get("url", ""),
                        "sources": [s.get("url") for s in (meta.get("sources") or []) if isinstance(s, dict)][:8]})
    stories = load(AGENCY_STORIES, {})
    for st in stories.get("stories", []) if isinstance(stories, dict) else []:
        if st.get("by") == "agency-lane" and _in(st.get("published", ""), start, end):
            out.append({"key": "agency-story:" + st.get("edition_id", ""), "kind": "agency story",
                        "date": st.get("published", ""), "title": st.get("headline", ""),
                        "summary": st.get("dek", ""), "page": "https://alaskaaihq.com/agency-ai/stories/%s/"
                        % st.get("edition_id", ""), "record_id": st.get("record_id")})
    record = load(AGENCY_RECORD, {})
    for rec in record.get("records", []) if isinstance(record, dict) else []:
        moved = [h for h in rec.get("history", []) if _in(h.get("date", ""), start, end)
                 and "unchanged" not in h.get("note", "").lower()]
        if moved:
            out.append({"key": "agency:" + rec.get("id", ""), "kind": "agency AI record",
                        "date": moved[-1]["date"], "title": rec.get("title", ""), "agency": rec.get("agency"),
                        "summary": rec.get("summary", ""), "moves": [h["note"] for h in moved],
                        "sources": [s.get("url") for s in rec.get("sources", []) if isinstance(s, dict)][:6]})
    docket = load(DOCKET, {})
    for it in docket.get("items", []) if isinstance(docket, dict) else []:
        moved = [h for h in it.get("history", []) if _in(h.get("date", ""), start, end)
                 and "unchanged" not in h.get("note", "").lower()]
        if moved:
            out.append({"key": "docket:" + it.get("id", ""), "kind": "docket item", "date": moved[-1]["date"],
                        "title": it.get("title", ""), "status": it.get("status"),
                        "summary": it.get("summary", ""), "moves": [h["note"] for h in moved],
                        "sources": [s.get("url") for s in it.get("sources", []) if isinstance(s, dict)][:6]})
    bills = load(BILLS, {})
    moved_ids = {str(m.get("id") if isinstance(m, dict) else m) for m in (bills.get("moved") or [])} \
        if isinstance(bills, dict) else set()
    for b in bills.get("bills", []) if isinstance(bills, dict) else []:
        if _in(b.get("status_date", ""), start, end) or b.get("id") in moved_ids:
            out.append({"key": "bill:" + b.get("id", ""), "kind": "bill", "date": b.get("status_date"),
                        "title": "%s, %s" % (b.get("number", ""), b.get("short_title", "")),
                        "summary": b.get("long_title", "")[:300], "status": b.get("status"),
                        "page": "https://alaskaaihq.com/bills/"})
    out.sort(key=lambda x: (x.get("date") or "", x["key"]), reverse=True)
    return out


# --- check ----------------------------------------------------------------------------------

def copy_problems(text: str, where: str) -> list[str]:
    bad = []
    for mark, name in BANNED_MARKS:
        if mark in text:
            bad.append("%s has a %s" % (where, name))
    for rx, name in ((BANNED_WORDS, "a banned word"), (NOT_X_ITS_Y, "the \"it's not X, it's Y\" construction"),
                     (OPENER, "a sentence opening on And or But"), (URLISH, "a link or domain"),
                     (EMOJI, "an emoji"), (BAD_DATE, "a date not written month first with an ordinal")):
        hit = rx.search(text)
        if hit:
            bad.append("%s has %s (%r)" % (where, name, hit.group(0).strip()))
    return bad


def _numbers(text: str) -> set[str]:
    return {n.replace(",", "").rstrip(".") for n in NUMBER.findall(text)}


def check(roundup: dict, expect: dict | None = None) -> list[str]:
    p = []
    if not isinstance(roundup, dict):
        return ["roundup must be a JSON object"]
    edition = roundup.get("edition_id", "")
    if not EDITION_RE.fullmatch(str(edition)):
        p.append("edition_id must look like YYYY-MM-DD-weekly")
    if expect and edition != expect.get("edition_id"):
        p.append("edition_id %r is not this week's %r" % (edition, expect.get("edition_id")))
    cover = roundup.get("cover") or {}
    items = roundup.get("items") or []
    watch = roundup.get("watch") or []
    if not isinstance(items, list) or not MIN_ITEMS <= len(items) <= MAX_ITEMS:
        p.append("items must hold %d to %d moves" % (MIN_ITEMS, MAX_ITEMS))
        items = items if isinstance(items, list) else []
    if not isinstance(watch, list) or len(watch) > MAX_WATCH:
        p.append("watch holds at most %d dated next steps" % MAX_WATCH)
        watch = []
    fields = [("cover.headline", cover.get("headline")), ("summary", roundup.get("summary"))]
    keys, sources = set(), set()
    for i, it in enumerate(items, 1):
        if not isinstance(it, dict):
            p.append("item %d must be an object" % i)
            continue
        for f in ("tag", "short", "headline", "body", "source_name"):
            fields.append(("item.%s" % f, it.get(f), i))
        url = str(it.get("source_url", ""))
        if not re.match(r"https?://[^\s/]+\.[^\s]+", url):
            p.append("item %d needs the source_url it was verified against" % i)
        evidence = str(it.get("evidence", "")).strip()
        if len(evidence) < 40:
            p.append("item %d needs the verbatim evidence copied from its source" % i)
        missing = (_numbers(str(it.get("headline", ""))) | _numbers(str(it.get("body", ""))) |
                   _numbers(str(it.get("short", "")))) - _numbers(evidence)
        if missing:
            p.append("item %d states %s, which its evidence does not show" % (i, ", ".join(sorted(missing))))
        key = it.get("lead_key") or url
        if key in keys:
            p.append("item %d repeats a move already in this roundup" % i)
        keys.add(key)
        sources.add(url)
    every = set()
    for it in items:
        if isinstance(it, dict):
            every |= _numbers(str(it.get("evidence", "")))
    extra = _numbers(str(cover.get("headline", ""))) - every
    if extra:
        p.append("the cover states %s, which no move's evidence shows" % ", ".join(sorted(extra)))
    for i, w in enumerate(watch, 1):
        if not isinstance(w, dict):
            p.append("watch %d must be an object" % i)
            continue
        try:
            when = date.fromisoformat(str(w.get("date", "")))
            if expect and when <= date.fromisoformat(expect["week_end"]):
                p.append("watch %d is not ahead of the week" % i)
        except ValueError:
            p.append("watch %d needs an ISO date" % i)
        fields.append(("watch.what", w.get("what"), i))
        if not re.match(r"https?://", str(w.get("source_url", ""))):
            p.append("watch %d needs the source_url that sets its date" % i)
    for entry in fields:
        name, value = entry[0], entry[1]
        where = name if len(entry) == 2 else "%s %d %s" % (name.split(".")[0], entry[2], name.split(".")[1])
        if not isinstance(value, str) or not value.strip():
            p.append("%s is missing" % where)
            continue
        if len(value) > LIMITS[name]:
            p.append("%s is %d characters, the limit is %d" % (where, len(value), LIMITS[name]))
        p += copy_problems(value, where)
    return p


# --- render ---------------------------------------------------------------------------------

def _font(name: str, size: int, axes: dict | None = None):
    from PIL import ImageFont
    f = ImageFont.truetype(str(FONTS / name), size)
    if axes:
        info = f.get_variation_axes()
        names = [a["name"].decode() if isinstance(a["name"], bytes) else a["name"] for a in info]
        f.set_variation_by_axes([axes.get(n, a["default"]) for n, a in zip(names, info)])
    return f


def _serif(size, weight=620):
    return _font("Fraunces-Var.ttf", size, {"Optical Size": 144, "Weight": weight, "Softness": 0, "Wonky": 0})


def _sans(size, weight=500):
    return _font("Manrope-Var.ttf", size, {"Weight": weight})


def _mono(size, bold=False):
    return _font("JetBrainsMono-Bold.ttf" if bold else "JetBrainsMono-Medium.ttf", size)


def _wrap(draw, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def _canvas():
    from PIL import Image, ImageDraw, ImageFilter
    img = Image.new("RGB", (W, H), NIGHT)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse((-W * 0.3, H * 0.62, W * 1.3, H * 1.5), fill=(26, 40, 58))
    glow = glow.filter(ImageFilter.GaussianBlur(260))
    return Image.blend(img, glow, 0.55)


def _star(draw, cx, cy, r):
    draw.polygon([(cx, cy - r), (cx + r * .28, cy - r * .28), (cx + r, cy), (cx + r * .28, cy + r * .28),
                  (cx, cy + r), (cx - r * .28, cy + r * .28), (cx - r, cy), (cx - r * .28, cy - r * .28)], fill=GOLD)


def _chrome(draw, index, total):
    count = "%02d / %02d" % (index, total)
    f = _mono(46)
    draw.text((W - M - draw.textlength(count, font=f), 150), count, font=f, fill=MUTE)
    y = H - 250
    _star(draw, M + 22, y + 30, 22)
    fb = _mono(48, bold=True)
    draw.text((M + 64, y), "ALASKA.AI", font=fb, fill=SNOW)
    draw.text((M + 64 + draw.textlength("ALASKA.AI", font=fb) + 70, y + 2), "alaskaaihq.com", font=_mono(46), fill=MUTE)


def _block(draw, text, font, x, y, width, fill, leading, limit_y, where):
    for line in _wrap(draw, text, font, width):
        if y + leading > limit_y:
            raise ValueError("%s does not fit on its slide, shorten it" % where)
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def render(roundup: dict, out: Path) -> dict:
    from PIL import Image, ImageDraw
    out.mkdir(parents=True, exist_ok=True)
    items = roundup["items"]
    watch = roundup.get("watch") or []
    total = 1 + len(items) + (1 if watch else 0)
    end = date.fromisoformat(roundup["edition_id"][:10])
    start = end - timedelta(days=WEEK_DAYS - 1)
    week = "%s TO %s" % (ordinal(start, end.year).upper(), ordinal(end, end.year).upper())
    pages, copy_slides = [], []
    limit = H - 330

    img = _canvas()
    d = ImageDraw.Draw(img)
    _chrome(d, 1, total)
    d.text((M, 300), "WHAT MOVED THIS WEEK", font=_mono(50, bold=True), fill=GOLD)
    d.text((M, 380), week, font=_mono(44), fill=MUTE)
    y = _block(d, roundup["cover"]["headline"], _serif(196), M, 540, W - 2 * M, SNOW, 208, 1450, "the cover headline")
    y = max(y + 90, 1180)
    d.line((M, y, W - M, y), fill=LINE, width=4)
    y += 60
    for i, it in enumerate(items, 1):
        d.text((M, y + 10), "%02d" % i, font=_mono(66, bold=True), fill=GOLD)
        d.text((M + 190, y - 2), it["short"], font=_sans(84, 600), fill=SNOW)
        y += 165
        if y > limit:
            raise ValueError("the cover index does not fit, shorten the short titles")
    pages.append(img)
    copy_slides.append({"slide": 1, "kicker": "WHAT MOVED THIS WEEK", "headline": roundup["cover"]["headline"],
                        "body": "", "labels": [it["short"] for it in items]})

    for i, it in enumerate(items, 1):
        img = _canvas()
        d = ImageDraw.Draw(img)
        _chrome(d, i + 1, total)
        d.text((M, 300), it["tag"].upper(), font=_mono(50, bold=True), fill=GOLD)
        d.text((M, 390), "%02d" % i, font=_serif(340, 380), fill=GOLD)
        y = _block(d, it["headline"], _serif(150), M, 800, W - 2 * M, SNOW, 166, 1750, "item %d headline" % i)
        y = _block(d, it["body"], _sans(84, 500), M, y + 80, W - 2 * M - 20, BODY, 120, limit - 200,
                   "item %d body" % i)
        d.line((M, limit - 150, M + 120, limit - 150), fill=GOLD, width=5)
        d.text((M, limit - 110), "SOURCE   " + it["source_name"].upper(), font=_mono(46), fill=MUTE)
        pages.append(img)
        copy_slides.append({"slide": i + 1, "kicker": it["tag"].upper(), "headline": it["headline"],
                            "body": it["body"], "labels": [it["source_name"]]})

    if watch:
        img = _canvas()
        d = ImageDraw.Draw(img)
        _chrome(d, total, total)
        d.text((M, 300), "WHAT TO WATCH", font=_mono(50, bold=True), fill=GOLD)
        y = _block(d, "Next on the calendar", _serif(150), M, 420, W - 2 * M, SNOW, 165, 900, "the watch title")
        y += 80
        for w in watch:
            when = date.fromisoformat(w["date"])
            d.line((M, y, W - M, y), fill=LINE, width=4)
            d.text((M, y + 55), ordinal(when, end.year).upper(), font=_mono(58, bold=True), fill=GOLD)
            y = _block(d, w["what"], _sans(86, 600), M, y + 155, W - 2 * M, SNOW, 116, limit - 300,
                       "watch %s" % w["date"])
            y += 50
        d.line((M, y, W - M, y), fill=LINE, width=4)
        pages.append(img)
        copy_slides.append({"slide": total, "kicker": "WHAT TO WATCH", "headline": "Next on the calendar",
                            "body": " ".join(w["what"] for w in watch), "labels": []})

    files = {"slides": [], "social": []}
    social = out / "social"
    social.mkdir(exist_ok=True)
    jpegs = []
    for n, page in enumerate(pages, 1):
        png = out / ("slide-%02d.png" % n)
        page.save(png, optimize=True)
        jpg = social / ("slide-%02d.jpg" % n)
        small = page.resize((1080, 1350), Image.LANCZOS)
        small.save(jpg, quality=92, optimize=True)
        jpegs.append(small)
        files["slides"].append(str(png))
        files["social"].append(str(jpg))
    pdf = out / "carousel.pdf"
    jpegs[0].save(pdf, save_all=True, append_images=jpegs[1:], resolution=96)
    files["pdf"] = str(pdf)
    copy = {"document_title": roundup["cover"]["headline"], "deck_summary_line": roundup["summary"],
            "slides": copy_slides}
    (out / "copy.json").write_text(json.dumps(copy, indent=1, ensure_ascii=False) + "\n")
    files["copy"] = str(out / "copy.json")
    return files


# --- record and log -------------------------------------------------------------------------

def record(roundup: dict, published: str | None = None) -> dict:
    data = ledger()
    edition = roundup["edition_id"]
    if any(r.get("edition_id") == edition for r in data["roundups"]):
        raise ValueError("this week's roundup %s is already recorded" % edition)
    entry = {"edition_id": edition, "published": published or akst_today().isoformat(),
             "cover": roundup["cover"]["headline"], "summary": roundup.get("summary", ""),
             "items": [{"lead_key": it.get("lead_key"), "headline": it["headline"],
                        "source_url": it["source_url"]} for it in roundup["items"]]}
    data["roundups"].append(entry)
    save(data)
    return entry


def log(outcome: str, note: str) -> dict:
    if outcome not in OUTCOMES:
        raise ValueError("outcome must be one of " + ", ".join(sorted(OUTCOMES)))
    data = ledger()
    entry = {"at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "outcome": outcome,
             "note": note.strip()[:300]}
    data["runs"] = (data["runs"] + [entry])[-RUN_LOG_KEEP:]
    save(data)
    return entry


# --- self-test ------------------------------------------------------------------------------

def _sample() -> dict:
    return {
        "edition_id": "2026-12-03-weekly",
        "cover": {"headline": "Four moves, from a 50-year lease to a chatbot bill"},
        "summary": "The week's Alaska AI moves, each checked against its own source.",
        "items": [
            {"tag": "STATE LAND", "short": "North Slope AI campus lease", "lead_key": "docket:a",
             "headline": "DNR approved a 50-year lease for an AI campus near Deadhorse",
             "body": "The lease covers 715.4 acres about 26 miles south of Deadhorse. DNR received 1,205 comments.",
             "source_name": "Alaska DNR", "source_url": "https://dog.dnr.alaska.gov/doc",
             "evidence": "approves a 50-year lease on 715.4 acres about 26 miles south of Deadhorse. "
                         "DNR received 1,205 comments."},
            {"tag": "AGENCY AI", "short": "myAlaska agentic AI request", "lead_key": "agency:b",
             "headline": "The state asked vendors how to add agentic AI to myAlaska",
             "body": "The request describes a desired timeline of 120 days for the work.",
             "source_name": "Alaska Online Public Notices", "source_url": "http://notice.alaska.gov/221842",
             "evidence": "describes agentic AI modules and a desired timeline of 120 days for the work"},
            {"tag": "SCHOOLS", "short": "AI Ready licenses paid", "lead_key": "deck:c",
             "headline": "The state paid $498,946.90 for AI Ready Skills licenses",
             "body": "Schools were told the licenses come at no cost. The General Fund paid on November 18th.",
             "source_name": "Checkbook Alaska", "source_url": "https://stateofalaska.data.socrata.com/x",
             "evidence": "Insight Public Sector Inc 498946.90 General Fund paid 2026-11-18 November 18"},
        ],
        "watch": [{"date": "2026-12-08", "what": "Golden Valley's board meets on the turbine purchase",
                   "source_url": "https://www.gvea.com"}],
    }


def self_test() -> int:
    bad = 0

    def ok(cond, name):
        nonlocal bad
        print(("  ok    " if cond else "  FAIL  ") + name)
        bad += 0 if cond else 1

    thu = datetime(2026, 12, 4, 7, 0, tzinfo=timezone.utc)          # Thursday 10 PM AKST
    empty = {"roundups": [], "runs": []}
    r = due(thu, empty)
    ok(r["due"] and r["edition_id"] == "2026-12-03-weekly", "Thursday night run is due for that week")
    ok(r["week_start"] == "2026-11-27" and r["label"] == "November 27th to December 3rd", "the week is Friday to Thursday")
    ok(not due(thu, {"roundups": [{"edition_id": "2026-12-03-weekly"}], "runs": []})["due"], "a published week is not due again")
    fri = datetime(2026, 12, 5, 7, 0, tzinfo=timezone.utc)
    ok(due(fri, empty)["due"] and due(fri, empty)["edition_id"] == "2026-12-03-weekly", "Friday catches up a missed week")
    settled = {"roundups": [], "runs": [{"at": "2026-12-04T08:21:34Z", "outcome": "none", "note": "one move"}]}
    ok(not due(fri, settled)["due"], "a week logged as none is not researched again on Friday")
    blocked = {"roundups": [], "runs": [{"at": "2026-12-04T08:21:34Z", "outcome": "blocked", "note": "x"}]}
    ok(due(fri, blocked)["due"], "a blocked week is still caught up on Friday")
    nxt = datetime(2026, 12, 11, 7, 0, tzinfo=timezone.utc)
    ok(due(nxt, settled)["due"], "last week's none does not settle the next week")
    wed = datetime(2026, 12, 3, 7, 0, tzinfo=timezone.utc)
    ok(not due(wed, empty)["due"], "Wednesday night run is not due")
    sun = datetime(2026, 12, 7, 7, 0, tzinfo=timezone.utc)
    ok(not due(sun, empty)["due"], "Sunday run does not catch up")
    late = datetime(2026, 12, 4, 10, 30, tzinfo=timezone.utc)       # 1:30 AM Friday AKST
    ok(due(late, empty)["edition_id"] == "2026-12-03-weekly", "a run past midnight keeps Thursday's week")

    s = _sample()
    expect = due(thu, empty)
    ok(check(s, expect) == [], "a clean roundup passes: %s" % check(s, expect))
    t = json.loads(json.dumps(s))
    t["items"][0]["body"] = "The lease covers 900 acres."
    ok(any("900" in x for x in check(t, expect)), "a number its evidence does not show is refused")
    t = json.loads(json.dumps(s))
    t["items"][1]["headline"] = "Agentic AI: the state asks"
    ok(any("colon" in x for x in check(t, expect)), "a colon is refused")
    t["items"][1]["headline"] = "The state asks; vendors answer"
    ok(any("semicolon" in x for x in check(t, expect)), "a semicolon is refused")
    t["items"][1]["headline"] = "The state asks — vendors answer"
    ok(any("em dash" in x for x in check(t, expect)), "an em dash is refused")
    t["items"][1]["headline"] = "This pattern repeats across agencies"
    ok(any("banned word" in x for x in check(t, expect)), "a banned word is refused")
    t["items"][1]["headline"] = "It's not a pilot, it's a rollout"
    ok(any("it's not X" in x for x in check(t, expect)), "the it's not X, it's Y construction is refused")
    t["items"][1]["headline"] = "Read it at alaskaaihq.com"
    ok(any("link" in x for x in check(t, expect)), "a domain on a slide is refused")
    t["items"][1]["headline"] = "Comments close December 8"
    ok(any("ordinal" in x for x in check(t, expect)), "a date without its ordinal is refused")
    t = json.loads(json.dumps(s))
    t["items"] = t["items"][:2]
    ok(any("3 to 5" in x for x in check(t, expect)), "fewer than three moves is refused")
    t = json.loads(json.dumps(s))
    t["watch"][0]["date"] = "2026-12-01"
    ok(any("not ahead" in x for x in check(t, expect)), "a watch date inside the week is refused")
    t = json.loads(json.dumps(s))
    t["items"][2]["lead_key"] = "docket:a"
    ok(any("repeats" in x for x in check(t, expect)), "the same move twice is refused")
    t = json.loads(json.dumps(s))
    t["edition_id"] = "2026-11-26-weekly"
    ok(any("this week's" in x for x in check(t, expect)), "the wrong week is refused")

    try:
        import PIL  # noqa: F401
        have_pil = True
    except ImportError:
        have_pil = False
    if have_pil:
        with tempfile.TemporaryDirectory() as tmp:
            files = render(s, Path(tmp))
            from PIL import Image
            ok(len(files["slides"]) == 5, "cover, three moves and the watch slide render")
            ok(Image.open(files["slides"][0]).size == (W, H), "slides are 2160x2700")
            ok(Image.open(files["social"][0]).size == (1080, 1350), "social copies are 1080x1350 JPEG")
            ok(Path(files["pdf"]).stat().st_size > 10000, "the LinkedIn PDF is written")
            c = json.loads(Path(files["copy"]).read_text())
            ok(len(c["slides"]) == 5 and c["slides"][1]["headline"] == s["items"][0]["headline"],
               "copy.json carries each slide's words for the Reel's reading pace")
            long = json.loads(json.dumps(s))
            long["items"][0]["body"] = " ".join(["Deadhorse"] * 60)
            try:
                render(long, Path(tmp) / "long")
                ok(False, "text that overflows its slide is refused")
            except ValueError:
                ok(True, "text that overflows its slide is refused")
    else:
        print("  skip  render (Pillow not installed)")

    global LEDGER
    keep = LEDGER
    with tempfile.TemporaryDirectory() as tmp:
        LEDGER = Path(tmp) / "weekly_roundups.json"
        record(s, "2026-12-03")
        try:
            record(s, "2026-12-03")
            ok(False, "a second roundup for the same week is refused")
        except ValueError:
            ok(True, "a second roundup for the same week is refused")
        log("published", "first")
        data = json.loads(LEDGER.read_text())
        ok(len(data["roundups"]) == 1 and data["runs"][-1]["outcome"] == "published", "record and log write the ledger")
        ok(not due(thu, data)["due"], "the recorded week is no longer due")
    LEDGER = keep

    lst = leads(date(2026, 11, 27), date(2026, 12, 3))
    ok(isinstance(lst, list) and all("key" in x and "kind" in x for x in lst), "leads read the repo's records")
    print("\nweekly_roundup self-test: " + ("all passed" if not bad else "%d FAILED" % bad))
    return 1 if bad else 0


# --- main -----------------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    d = sub.add_parser("due")
    d.add_argument("--now", help="UTC ISO time, default now")
    l = sub.add_parser("leads")
    l.add_argument("--now", help="UTC ISO time, default now")
    c = sub.add_parser("check")
    c.add_argument("--roundup", required=True, type=Path)
    c.add_argument("--now")
    r = sub.add_parser("render")
    r.add_argument("--roundup", required=True, type=Path)
    r.add_argument("--out", required=True, type=Path)
    rec = sub.add_parser("record")
    rec.add_argument("--roundup", required=True, type=Path)
    g = sub.add_parser("log")
    g.add_argument("--outcome", required=True, choices=sorted(OUTCOMES))
    g.add_argument("--note", required=True)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    when = None
    if getattr(a, "now", None):
        when = datetime.fromisoformat(a.now.replace("Z", "+00:00"))
    if a.cmd == "due":
        print(json.dumps(due(when), indent=1))
        return 0
    if a.cmd == "leads":
        info = due(when)
        found = leads(date.fromisoformat(info["week_start"]), date.fromisoformat(info["week_end"]))
        print(json.dumps({**info, "leads": found}, indent=1, ensure_ascii=False))
        return 0
    if a.cmd in ("check", "render", "record"):
        roundup = load(a.roundup, None)
        problems = check(roundup, due(when) if a.cmd == "check" else None)
        if problems:
            print(json.dumps({"ok": False, "problems": problems}, indent=1))
            return 2
        if a.cmd == "check":
            print(json.dumps({"ok": True}))
            return 0
        if a.cmd == "render":
            try:
                print(json.dumps(render(roundup, a.out), indent=1))
            except ValueError as error:
                print(json.dumps({"ok": False, "problems": [str(error)]}, indent=1))
                return 2
            return 0
        try:
            print(json.dumps(record(roundup), indent=1))
        except ValueError as error:
            print(json.dumps({"ok": False, "problems": [str(error)]}))
            return 2
        return 0
    if a.cmd == "log":
        print(json.dumps(log(a.outcome, a.note)))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())

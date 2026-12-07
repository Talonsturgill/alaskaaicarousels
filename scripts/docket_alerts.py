#!/usr/bin/env python3
"""docket_alerts.py sends subscriber email alerts for live docket events.

Zero-touch by design. The daily routine runs this in Phase 11 after the
docket ledger is current. It reads ledger/docket.json, works out which
alerts are due, bundles everything due into at most ONE email, sends it
through the Buttondown API, and appends the send to ledger/alerts.json
(the no-repeat ledger, committed with the run so an alert can never fire
twice). The key is read from BUTTONDOWN_API_KEY, then Buttondown, then
BUTTONDOWN; if none is set it prints SKIP and exits 0, so the routine
never breaks on a missing key.

Alert triggers, deliberately narrow so subscribers only hear from us when
something real happens
  window-open   an item is open-for-comment with open public access and
                subscribers have never been told
  near          a deadline or vote lands within the next 2 days

House style is enforced on the composed email, no em or en dashes, no
curly quotes, no emoji, and no prose colons (clock times and URLs pass).

Telegram first (owner, December 6th, 2026). Breaking Alaska AI alerts land on
the Telegram channel before any other outlet. So when an alert is due, the
same events go out as one Telegram text post through upload_post_rest.py
(platform telegram, profile alaska_ai, slot "alert") BEFORE the email is
sent. deliver() holds that order. A Telegram problem is reported and never
stops the email, and ledger/alerts.json keeps the Telegram sends under
"telegram" so a later run never posts the same events twice. Every email also
carries one plain line with the channel link, and nothing more.

  python scripts/docket_alerts.py --date 2026-07-10 [--dry-run]

Exit 0 always unless the ledger is unreadable or the send fails hard.
"""

import argparse
import html
import json
import os
import re
import sys
import urllib.request
from datetime import date as ddate
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docket_build as db

REPO = Path(__file__).resolve().parents[1]
API = "https://api.buttondown.com/v1/emails"
SITE = f"{db.DEFAULT_SITE}/docket/"
MONTH_FULL = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
MAX_PER_RUN = 1  # at most one subscriber email per day, ever
TELEGRAM_URL = "https://t.me/alaskaaihq"
# The one Telegram line every send carries (owner, December 6th, 2026). One line inside the
# existing email, never a send of its own: the list promises one email per real event.
TELEGRAM_LINE = "Breaking Alaska AI alerts hit our Telegram first"
TELEGRAM_LIMIT = 1024  # the Telegram helper's cap, UTF-16 units

# Words that end in a period without ending a sentence. Alaska legislative
# copy is full of them, and "HB 259, introduced by Rep." went out looking like
# a complete thought.
ABBREVIATIONS = {"Rep", "Sen", "Gov", "Sec", "Dept", "Mr", "Ms", "Mrs", "Dr",
                 "St", "No", "Inc", "Co", "Corp", "Jr", "Sr", "Ave", "Blvd",
                 "Ft", "Mt", "vs", "etc", "approx", "Assn", "Comm"}


def ordinal(n):
    """August 10th, never August 10. CLAUDE.md, house rules that never bend."""
    if 10 <= n % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def pretty(iso):
    """The subscriber email's date form.

    This returned a bare "August 10", which CLAUDE.md names explicitly as
    forbidden. Nothing gated it: lint() checks punctuation only, and
    caption_check.py's DATE_FORMS, the enforcement CLAUDE.md cites, never sees
    this file. So the rule held everywhere a gate was watching and nowhere else.
    """
    d = ddate.fromisoformat(iso)
    return f"{MONTH_FULL[d.month - 1]} {ordinal(d.day)}"


def lint(text):
    if db.BANNED.findall(text):
        db.fail(f"banned punctuation in alert email {db.BANNED.findall(text)[:4]}")
    t = re.sub(r"https?://\S+", " ", text)
    t = re.sub(r"\d{1,2}:\d{2}", " ", t)
    if ":" in t:
        db.fail(f"prose colon in alert email near {t[t.index(':') - 30:t.index(':') + 10]!r}")


def load_sent():
    p = REPO / "ledger/alerts.json"
    if not p.exists():
        return {"_spec": {"purpose": "No-repeat ledger for subscriber alerts. "
                          "Each send appends one entry; docket_alerts.py refuses "
                          "to send a key that already appears here."},
                "sent": []}
    return json.loads(p.read_text())


def migrate_window_keys(sent, items, today):
    """Pin legacy dateless window-open keys to the deadline they were sent for.

    The key gained a date so a reopened comment period can alert again. That
    change alone would make every already-sent window-open key stop matching,
    and the next run would mail every open item to subscribers a second time.

    A legacy key means "we already told them about the window that was open
    then", and the window open then is the one open now unless it has moved.
    So pin it to the item's current deadline, once, in the ledger. After that
    the key is dated like any other and a genuinely new window gets a new key.
    Idempotent; returns True when it changed something."""
    by_id = {it["id"]: it for it in items}
    changed = False
    for e in sent["sent"]:
        key = e["key"]
        if not key.endswith("/window-open"):
            continue
        iid = key[: -len("/window-open")]
        it = by_id.get(iid)
        dl = db.resolve(it, today)["deadline"] if it else None
        # No item or no deadline: pin to what it was, so it still cannot resend.
        e["key"] = f"{iid}/window-open/{dl['date'] if dl else 'undated'}"
        e["migrated_from"] = key
        changed = True
    return changed


def due_alerts(items, sent_keys, today):
    due = []
    for it in items:
        if it["status"] not in ("open-for-comment", "pending-decision", "watching"):
            continue
        r = db.resolve(it, today)
        # A window-open alert says one thing, that a comment window is open and
        # here is when it shuts. So it carries the item's OWN action deadline
        # and nothing else (rule 2). It used to carry the soonest upcoming date
        # of any kind, which for the AIDEA item after 2026-07-21 would have been
        # another city's council vote, mailed to subscribers as the close of a
        # state comment window. r["cta"] also means an expired window can never
        # newly alert as open.
        if r["cta"]:
            # The key carries the deadline it is about. Without it, one
            # window-open send silences an item forever, so a REOPENED comment
            # period or a second hearing on the same docket item is never told
            # to subscribers. Reopened DNR windows are routine. The near key
            # below already carried its date; this one did not.
            dl = r["deadline"]["date"] if r["deadline"] else "undated"
            k = f"{it['id']}/window-open/{dl}"
            if k not in sent_keys:
                due.append((k, "window-open", it, r["deadline"]))
        for d in it["key_dates"]:
            dd = ddate.fromisoformat(d["date"])
            if d["kind"] in ("deadline", "vote") and 0 <= (dd - today).days <= 2:
                k = f"{it['id']}/near/{d['date']}"
                if k not in sent_keys:
                    due.append((k, "near", it, d))
    return due


def teaser(summary):
    """The first sentence of a summary, without cutting it at an abbreviation.

    summary.split(". ")[0] rendered hb-259 as "HB 259, introduced by Rep." in
    a subscriber email. Require the next character to start a new sentence, and
    fall back to the whole summary rather than emit a fragment. The schema says
    a summary is one or two sentences, so the whole thing is always a safe
    answer; a truncated one never is."""
    s = " ".join((summary or "").split())
    for m in re.finditer(r"\.\s+(?=[A-Z0-9])", s):
        word = re.search(r"([A-Za-z.]+)$", s[:m.start()])
        head = word.group(1) if word else ""
        # A single capital (initials) or a known title is not a sentence end.
        if head in ABBREVIATIONS or (len(head) == 1 and head.isupper()):
            continue
        first = s[:m.start() + 1]
        if len(first) >= 40 and first.count(" ") >= 6:
            return first
        break                          # suspiciously short, do not truncate
    return s


def intro(due):
    """One opening sentence, describing what is ACTUALLY due.

    This used to be hardcoded to "a public window closing soon" in render_html,
    which is the body that sends. A `near` alert about another body's vote then
    opened by telling the reader their comment window was closing, while the
    card underneath correctly named the vote and the access note underneath
    that said the window ran another week. The subject line was honest; the
    body was not. Same defect family as the AUG 13 button.

    Living in compose() means the colon and punctuation lint covers it too,
    which it never did while it was a literal inside the HTML builder."""
    kinds = {kind for _, kind, _, _ in due}
    if kinds == {"window-open"}:
        return ("A public comment window just opened on an Alaska "
                "AI-infrastructure decision.")
    if kinds == {"near"}:
        return ("A quick heads-up on Alaska AI-infrastructure decisions "
                "with a date in the next few days.")
    return ("A quick heads-up on Alaska AI-infrastructure decisions, an open "
            "comment window and a date landing soon.")


def compose(due, today):
    """One email covering everything due. Returns (subject, markdown body)."""
    due = dedupe_by_item(due)
    if len(due) == 1:
        k, kind, it, d = due[0]
        when = pretty(d["date"]) if d else "now"
        if kind == "window-open":
            subject = f"A public comment window is open, {it['title']}"
        else:
            days = (ddate.fromisoformat(d["date"]) - today).days
            inwords = "today" if days == 0 else ("tomorrow" if days == 1 else f"in {days} days")
            subject = f"{it['title']}, {d['kind']} {inwords}"
    else:
        subject = f"{len(due)} Alaska AI decisions land in the next few days"

    lines = [intro(due)]
    for k, kind, it, d in due:
        lines.append(f"**{it['title']}**")
        lines.append(teaser(it["summary"]))
        if d:
            lines.append(f"{d['label']}, {pretty(d['date'])}.")
        lines.append(it["access_note"])
        src = it["sources"][0]["url"]
        lines.append(f"Act or read the record here\n{src}")
        # Back to the full story (owner, December 6th, 2026). The button still goes to the
        # place a reader acts, and this line sends them to the decision's own page on the
        # site, with its timeline, every source and the articles written about it.
        lines.append(f"The whole story so far, every source and our coverage\n{decision_url(it)}")
        lines.append("")
    lines.append(f"Every decision we track, with live countdowns\n{SITE}")
    lines.append(f"{TELEGRAM_LINE}\n{TELEGRAM_URL}")
    body = "\n\n".join(l for l in lines if l is not None)
    return subject, body


def decision_url(it):
    """The decision's own page on alaskaaihq.com, tagged so the site counts the visit."""
    return f"{SITE}{it['id']}/?c=em"


def dedupe_by_item(due):
    """One card per docket item for display, keeping the first (window-open beats
    near for framing). The caller still records every key in alerts.json so the
    no-repeat ledger is unchanged; this only collapses the visible duplicates."""
    seen, out = set(), []
    for e in due:
        iid = e[2]["id"]
        if iid not in seen:
            seen.add(iid)
            out.append(e)
    return out


def esc(s):
    return html.escape(str(s), quote=True)


def render_html(due, today):
    """Inline-styled HTML email body. Renders on any plan (no custom-CSS add-on
    needed) and sits inside the newsletter's branded header/footer. The plain
    prose from compose() is what the colon lint gates; this is the sent body."""
    due = dedupe_by_item(due)
    P = ["<div style='font-family:Arial,Helvetica,sans-serif;'>",
         f"<p style='font-size:15px;color:#33424f;line-height:1.6;margin:0 0 20px;'>"
         f"{esc(intro(due))}</p>"]
    for k, kind, it, d in due:
        title = esc(it["title"])
        summary = esc(teaser(it["summary"]))
        access = esc(it["access_note"])
        src = esc(it["sources"][0]["url"])
        when = ""
        if d:
            when = ("<div style='font-family:Menlo,Consolas,monospace;font-size:13px;"
                    "color:#7a5c00;background:#fbf3d6;display:inline-block;padding:5px 11px;"
                    f"border-radius:3px;margin:10px 0 4px;'>{esc(d['label'])}, "
                    f"{esc(pretty(d['date']))}</div>")
        P.append(
            "<table width='100%' cellpadding='0' cellspacing='0' role='presentation' "
            "style='margin:0 0 18px;'><tr><td style='border-left:4px solid #FFC72C;"
            "background:#f7f9fb;padding:16px 20px;border-radius:0 6px 6px 0;'>"
            f"<div style='font-family:Georgia,serif;font-size:19px;font-weight:bold;"
            f"color:#0b1a2e;line-height:1.3;'>{title}</div>"
            f"<div style='font-size:15px;color:#33424f;line-height:1.55;padding-top:6px;'>"
            f"{summary}</div>{when}"
            f"<div style='font-size:13px;color:#6a7783;line-height:1.5;padding-top:2px;'>"
            f"{access}</div>"
            f"<div style='padding-top:13px;'><a href='{src}' style='font-size:14px;"
            f"font-weight:bold;color:#0b1a2e !important;background-color:#FFC72C;"
            f"text-decoration:none !important;padding:10px 18px;border-radius:4px;"
            f"display:inline-block;'>"
            "<span style='color:#0b1a2e !important;text-decoration:none;'>"
            "Act or read the record &rarr;</span></a></div>"
            f"<div style='padding-top:10px;'><a href='{esc(decision_url(it))}' "
            "style='font-size:14px;color:#0b64b8 !important;text-decoration:underline;'>"
            "The whole story so far, every source and our coverage &rarr;</a></div>"
            "</td></tr></table>")
    P.append(
        "<table width='100%' cellpadding='0' cellspacing='0' role='presentation' "
        "style='margin-top:4px;'><tr><td style='padding:14px 0 0;border-top:1px solid "
        f"#e3e9ee;'><a href='{esc(SITE)}' style='font-family:Menlo,Consolas,monospace;"
        "font-size:14px;color:#0b64b8 !important;text-decoration:none;'>Every decision we track, "
        "with live countdowns &rarr;</a></td></tr></table>")
    P.append(
        "<p style='font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#33424f;"
        f"margin:14px 0 0;'>{esc(TELEGRAM_LINE)} <a href='{esc(TELEGRAM_URL)}' "
        "style='color:#0b64b8 !important;text-decoration:underline;'>t.me/alaskaaihq</a></p>")
    P.append("</div>")
    return "\n".join(P)


def _plain(text):
    """Telegram text the helper takes. No < > & (the helper sends HTML), "can't" for cannot."""
    text = " ".join(str(text or "").split()).replace("&", "and").replace("<", "").replace(">", "")
    return re.sub(r"\b([Cc])annot\b", lambda m: m.group(1) + "an't", text)


def telegram_alert(due, today):
    """The Telegram alert for these events, as an upload_post_rest manifest, or None.

    The alert angle. The headline names what opened or what lands, the next line the date
    still ahead, then the first sentence of the record. More events follow one line each,
    while the post stays inside the helper's 1,024 units. Every optional line has to pass
    the helper's own copy rules alone, so one awkward summary drops out rather than costing
    the alert. The button under the post opens the lead decision's page."""
    import upload_post_rest as rest
    due = dedupe_by_item(due)
    ordered = sorted(due, key=lambda e: (e[3] or {}).get("date") or "9999")
    _, kind, it, d = ordered[0]
    edition = f"{today.isoformat()}-alert"

    def ok(text):
        return not rest.new_copy_problems(text, "Telegram alert", edition, TELEGRAM_LIMIT, "utf16", 1)

    if kind == "window-open":
        head = f"A public comment window is open on {_plain(it['title'])}"
    else:
        days = (ddate.fromisoformat(d["date"]) - today).days
        inwords = "today" if days == 0 else ("tomorrow" if days == 1 else f"in {days} days")
        head = f"{_plain(it['title'])}, {_plain(d['kind'])} {inwords}"
    lines = [head]
    if d:
        lines.append(f"{_plain(d['label'])}, {pretty(d['date'])}.")
    if not ok("\n".join(lines)):
        print(f"telegram alert skipped, the headline breaks a copy rule {head!r}")
        return None
    extras = [_plain(teaser(it["summary"])), _plain(it.get("access_note"))]
    for _, k2, it2, d2 in ordered[1:]:
        when = f", {_plain(d2['label']).lower()} {pretty(d2['date'])}" if d2 else ""
        extras.append(f"Also on the docket. {_plain(it2['title'])}{when}.")
    for extra in extras:
        if extra and ok(extra) and ok("\n".join(lines + [extra])):
            lines.append(extra)
    title = lines[0] + "\n\n" + "\n\n".join(lines[1:]) if len(lines) > 1 else lines[0]
    alert = {"kind": "window-open" if kind == "window-open" else "deadline",
             "url": f"{SITE}{it['id']}/"}
    if d:
        alert["date"] = d["date"]
    else:
        alert["kind"] = "breaking"
    return {"repository": rest.STORY_REPO, "edition_id": edition, "user": "alaska_ai",
            "platform": "telegram", "placement": "feed", "segment_index": 0, "slot": "alert",
            "media_type": "text", "media": [], "title": title, "alert": alert}


def post_telegram(due, today, sent, dry):
    """Post the Telegram alert. Returns a short status line. Never raises: a Telegram problem
    is reported and the email still goes."""
    try:
        import upload_post_rest as rest
        keys = sorted(k for k, _, _, _ in due)
        told = {k for e in sent.get("telegram", []) for k in e.get("keys", [])}
        if set(keys) <= told:
            return "telegram already has these alerts"
        manifest = telegram_alert(due, today)
        if manifest is None:
            return "telegram skipped, no alert copy passed the rules"
        if dry:
            info = rest.upload(manifest, ".", dry_run=True)
            print("DRY RUN telegram\n" + info["fields"]["telegram_title"])
            return "telegram dry run"
        state = rest.connected_status("alaska_ai").get("telegram", {})
        if state.get("state") != "CONNECTED":
            return f"telegram not connected ({state.get('reason', state.get('state'))}), skipped"
        receipts = REPO / "out" / "alerts" / today.isoformat()
        receipts.mkdir(parents=True, exist_ok=True)
        info = rest.upload(manifest, str(receipts))
        sent.setdefault("telegram", []).append({
            "edition_id": manifest["edition_id"], "keys": keys, "sent_on": today.isoformat(),
            "state": info.get("state"), "request_id": info.get("request_id")})
        return f"telegram {info.get('state')} {info.get('request_id') or ''}".strip()
    except Exception as error:  # a Telegram problem never stops the email
        return f"telegram BLOCKED {type(error).__name__} {error}"


def deliver(due, today, sent, dry, subject, html_body):
    """Telegram first, then the email. The order lives here and nowhere else."""
    print(post_telegram(due, today, sent, dry))
    return send(subject, html_body, dry)


def send(subject, body, dry):
    key = (os.environ.get("BUTTONDOWN_API_KEY")
           or os.environ.get("Buttondown")
           or os.environ.get("BUTTONDOWN")
           or "").strip()
    if dry or not key:
        print(("DRY RUN" if dry else "SKIP, no Buttondown API key (set BUTTONDOWN_API_KEY or Buttondown)") +
              f"\nsubject {subject}\n---\n{body}")
        return bool(dry)
    req = urllib.request.Request(
        API, method="POST",
        data=json.dumps({"subject": subject, "body": body,
                         "status": "about_to_send"}).encode(),
        headers={"Authorization": f"Token {key}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        if r.status not in (200, 201):
            db.fail(f"buttondown returned {r.status}")
    return True


def self_test():
    """This file had no gate at all, which is how both of its bugs survived.

    A bare "August 10" shipped to subscribers for weeks against a house rule
    CLAUDE.md calls one that never bends, and --dry-run rewrote the one ledger
    that guarantees an email cannot fire twice. lint() only ever checked
    punctuation, and caption_check.py, the enforcement CLAUDE.md cites for the
    date rule, never sees this file. So the rule held everywhere something was
    watching and nowhere else.
    """
    ok = [True]

    def check(label, cond, detail=""):
        print(f"  {'PASS' if cond else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
        if not cond:
            ok[0] = False

    print("dates take the ordinal, month first")
    cases = {"2026-08-01": "August 1st", "2026-08-02": "August 2nd",
             "2026-08-03": "August 3rd", "2026-08-04": "August 4th",
             "2026-08-10": "August 10th", "2026-08-11": "August 11th",
             "2026-08-12": "August 12th", "2026-08-13": "August 13th",
             "2026-08-21": "August 21st", "2026-08-22": "August 22nd",
             "2026-08-23": "August 23rd", "2026-12-31": "December 31st"}
    wrong = {k: pretty(k) for k, v in cases.items() if pretty(k) != v}
    check("every awkward day number reads correctly", not wrong, str(wrong))
    # \d+ can backtrack, so "August 10th" matched a naive lookahead by taking
    # only the 1 and finding 0 next. Excluding a following digit is the point.
    check("no bare month-and-number survives",
          not re.search(r"[A-Z][a-z]+ \d+(?![a-z\d])",
                        " ".join(pretty(k) for k in cases)))

    print("composed copy carries the house form")
    # The real shape due_alerts emits, (key, kind, item, deadline).
    item = {"id": "x", "title": "A tracked decision",
            "summary": "One sentence about it.",
            "access_note": "Open to the public.",
            "sources": [{"url": "https://example.org/a"}]}
    deadline = {"label": "Comment window closes", "date": "2026-08-10",
                "kind": "comment window"}
    due = [("x/near/2026-08-10", "near", item, deadline)]
    subject, body = compose(due, ddate(2026, 8, 5))
    check("compose emits an ordinal date", "August 10th" in body,
          next((ln for ln in body.splitlines() if "August" in ln), "no date line"))
    check("and no bare one",
          not re.search(r"[A-Z][a-z]+ \d+(?![a-z\d])", body))

    print("every send carries the one Telegram line, once")
    check("the email body carries the Telegram line with the link",
          body.count(TELEGRAM_LINE) == 1 and TELEGRAM_URL in body)
    html_body = render_html(due, ddate(2026, 8, 5))
    check("the sent HTML carries it once", html_body.count(TELEGRAM_LINE) == 1 and TELEGRAM_URL in html_body)
    try:
        lint(subject + "\n" + body)
        check("the Telegram line passes the house lint", True)
    except SystemExit:
        check("the Telegram line passes the house lint", False)

    print("Telegram first, then the email")
    import upload_post_rest as rest
    from datetime import datetime as _dt, timezone as _tz
    from unittest import mock
    order = []
    with mock.patch(__name__ + ".post_telegram", lambda *a: order.append("telegram") or "telegram ok"), \
            mock.patch(__name__ + ".send", lambda *a: order.append("email") or True):
        deliver(due, ddate(2026, 8, 5), {"sent": []}, False, subject, html_body)
    check("deliver posts Telegram before the email", order == ["telegram", "email"], str(order))
    order.clear()
    broken = mock.patch.object(rest, "connected_status", side_effect=RuntimeError("down"))
    with broken, mock.patch(__name__ + ".send", lambda *a: order.append("email") or True):
        status = post_telegram(due, ddate(2026, 8, 5), {"sent": []}, False)
        deliver(due, ddate(2026, 8, 5), {"sent": []}, False, subject, html_body)
    check("a Telegram failure never stops the email", "BLOCKED" in status and order == ["email"], status)
    told = {"sent": [], "telegram": [{"keys": ["x/near/2026-08-10"]}]}
    check("events Telegram already has are never posted twice",
          post_telegram(due, ddate(2026, 8, 5), told, False) == "telegram already has these alerts")
    manifest = telegram_alert(due, ddate(2026, 8, 5))
    with mock.patch.object(rest, "CLOCK", return_value=_dt(2026, 8, 5, 20, 0, tzinfo=_tz.utc)):
        try:
            _, fields, _, _ = rest.build(manifest)
            check("the helper takes the Telegram alert, posting now",
                  "scheduled_date" not in fields and "August 10th" in fields["telegram_title"]
                  and fields["telegram_title"].startswith("<b>A tracked decision, comment window in 5 days</b>"),
                  fields["telegram_title"][:90])
        except ValueError as error:
            check("the helper takes the Telegram alert", False, str(error))
    item2 = dict(item, id="y", title="Juneau & the <cannot> case", summary="It cannot be undone.")
    m2 = telegram_alert([("y/window-open/2026-08-12", "window-open", item2,
                          dict(deadline, date="2026-08-12"))], ddate(2026, 8, 5))
    check("the alert copy drops what the Telegram helper refuses",
          not re.search(r"[<>&]|cannot", m2["title"]), m2["title"][:80])

    print("the punctuation lint still works")
    for bad in ("an em dash \u2014 here", "a curly \u2019quote"):
        try:
            lint(bad)
            check(f"rejects {bad[:12]!r}", False, "passed anyway")
        except SystemExit:
            check(f"rejects {bad[:12]!r}", True)

    print()
    if not ok[0]:
        print("self-test FAILED")
        return 1
    print("self-test clean")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        return self_test()
    if not args.date:
        ap.error("--date is required unless --self-test is given")
    today = ddate.fromisoformat(args.date)

    ledger = json.loads((REPO / "ledger/docket.json").read_text())
    # Every other docket consumer validates before it reads. This one did not,
    # so an item Phase 3.5 added with an empty sources list raised a bare
    # IndexError from compose() mid-run instead of the intended
    # "FAIL: <id>: needs at least one source".
    db.validate(ledger["items"])
    sent = load_sent()
    if migrate_window_keys(sent, ledger["items"], today):
        # A dry run writes nothing, including this. The migration ran before
        # the dry-run branch was ever reached, so inspecting what WOULD be sent
        # left a modified alerts ledger in the working tree, and the run then
        # committed it. That file is the only thing guaranteeing a subscriber
        # email cannot fire twice, so it is not one to touch on a read.
        if args.dry_run:
            print("alerts ledger needs a key migration, not writing it on a dry run")
        else:
            (REPO / "ledger/alerts.json").write_text(json.dumps(sent, indent=2) + "\n")
            print("alerts ledger migrated to dated window-open keys")
    sent_keys = {e["key"] for e in sent["sent"]}
    due = due_alerts(ledger["items"], sent_keys, today)
    if not due:
        print("no alerts due")
        return

    subject, body = compose(due, today)
    lint(subject + "\n" + body)          # colon/house-style gate runs on the prose words
    html_body = render_html(due, today)  # branded HTML is what actually sends
    delivered = deliver(due, today, sent, args.dry_run, subject, html_body)
    if sent.get("telegram") and not args.dry_run:
        (REPO / "ledger/alerts.json").write_text(json.dumps(sent, indent=2) + "\n")
    if delivered and not args.dry_run:
        for k, kind, it, d in due:
            sent["sent"].append({"key": k, "kind": kind, "sent_on": args.date,
                                 "subject": subject})
        (REPO / "ledger/alerts.json").write_text(json.dumps(sent, indent=2) + "\n")
        print(f"sent 1 email covering {len(due)} alert(s), ledger updated")


if __name__ == "__main__":
    sys.exit(main())

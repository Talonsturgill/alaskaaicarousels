#!/usr/bin/env python3
"""Build the answering pack: the whole public record as prose, for one prompt.

WHY THERE IS NO RETRIEVAL HERE, AGAIN. ask_corpus.py already makes the argument
and this file is the same argument carried one step further. The published
record is small enough to hand a model whole, so there is no embedding step, no
vector store, no chunking and no similarity threshold. The single largest source
of wrong answers in a retrieval chatbot is retrieving the wrong passage, and a
record this size lets us delete that failure mode instead of tuning it.

WHY A SECOND ARTIFACT, THEN. ask-corpus.json is built for MACHINE checking. It
carries every source URL, every ISO stamp and the full gas series, because the
numeral allow-list is derived from it and a figure missing from that set becomes
a refused true answer. That shape is wrong for a model to read: long query
strings and repeated timestamps spend tokens without carrying answers.

So this is a pure function OF that corpus, not a parallel copy of the record.
It imports ask_corpus.build() and renders it. There is no second source of
truth here and no sync step that can fall behind, which is the whole reason the
design does not want a database.

THE ALLOW-LIST HERE IS TIGHTER ON PURPOSE. It is derived from the rendered pack
rather than from the corpus, so an answer may only state a number the model was
actually shown. The archive lane in workers/ask/deep.js checks against the
wider corpus set, because that lane reads the whole repository and legitimately
quotes figures this pack leaves out. Two lanes, two surfaces, each checked
against what it was given.

SIZE IS A HARD GATE, NOT A TARGET. Every token here is paid for on every
question. A pack that quietly doubles is a bill that quietly doubles, so going
over the ceiling fails the build rather than costing money nobody chose to
spend. Since December 2nd, 2026 the record is fitted under the ceiling by
shortening the least active items first (fit(), below), so a new tracked
decision can no longer stop the site build. What still fails it is a record
that will not fit even as cards, or an item id that appears twice.
"""

import argparse
import json
import os
import re
import sys
from datetime import date

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))

import ask_corpus as ac  # noqa: E402
import gaswatch_build as gw  # noqa: E402
import gaswatch_collect as gc  # noqa: E402

OUT = os.path.join(REPO, "docs", "ask-pack.json")

# Roughly four characters per token for English prose. The exact figure comes
# from the token counting endpoint and is worth confirming before the spend
# ceiling is set, but a build gate has to work offline, so this is the
# conservative local stand-in.
CHARS_PER_TOKEN = 4.0

# The ceiling, and what it is calibrated against.
#
# Today's pack is about 21k tokens, essentially all of it the docket prose, at
# roughly 1k tokens per tracked item. So this is set at about 1.5x the current
# size. That is deliberate: the gate exists to catch a QUIET DOUBLING, which is
# what a duplication bug or a raw structure dumped back into render() would
# look like, and 32k catches that while leaving room to track a dozen more
# decisions without anyone having to think about it.
#
# At Haiku 4.5 input rates this ceiling is 3.2 cents a question, so the worst
# case the gate permits is still a few dollars a month at the traffic this box
# sees. When the record genuinely outgrows it, the move is to trim each item's
# history to its most recent notes, or to go to two hops with an index first.
# Both are design changes to make on purpose. Raising this number because a
# build went red is not.
MAX_TOKENS = 32_000

# HOW MUCH OF AN ITEM'S HISTORY THE PACK CARRIES.
#
# The note above says that when the record genuinely outgrows the ceiling, the
# move is to trim each item's history to its most recent notes. It outgrew it on
# 2026-08-30, so this is that move rather than a nudge to MAX_TOKENS.
#
# The arithmetic is the reason. History notes were 90,503 of the pack's 131,645
# characters, 69 percent of everything the model reads, and the daily refresh
# appends a note to roughly a dozen items whether or not anything changed,
# because "checked and unchanged" is itself a fact worth recording. That is
# about 1,500 tokens a day of pure growth, so the pack was going to cross any
# fixed ceiling within days no matter where the ceiling sat. A cap on entries
# stops the growth instead of buying a week.
#
# The window keeps the FIRST note, which is how the item entered the record and
# is the one piece of history a reader asks for by name, then the most recent
# RECENT_HISTORY notes, which are what "what is happening with this" means. The
# elided middle is replaced by a line stating how many notes are not shown, so
# the model can see the record is longer than what it holds and can say so
# rather than implying the list is complete. Every note is still on the item's
# own page, which is where the citation already points.
# NARROWED FROM 6 TO 4 ON 2026-09-14, together with the run collapse below.
#
# 6 was calibrated against a record of roughly twenty items. At twenty eight the
# pack measured about 32,360 tokens against a 32,000 ceiling. The collapse below
# takes it to about 30,360 on its own, which clears the gate by five percent and
# is therefore not a fix, because the record adds an item every few days and
# five percent is a couple of days.
#
# Four notes plus the first plus the collapse lines carries MORE of the record
# than six raw notes did, because the six were routinely four restatements of
# the same no change. The pair lands at about 26,600 tokens, which is 83 percent
# of the ceiling and leaves room for five or six more tracked decisions before
# anyone has to think about this again. MAX_TOKENS is untouched, which is the
# point.
RECENT_HISTORY = 4

# A SETTLED ITEM CARRIES ITS FIRST NOTE AND ITS NEWEST ONE (2026-11-02, run No.103).
#
# The collapse below and the window above both scale with how much an item
# moves. Neither scales with the ITEM COUNT, and the count is what grew: on
# 2026-11-02 main's record measured 31,983 tokens against the 32,000 ceiling
# with nothing wrong in it, so the ordinary daily refresh or any one new
# decision would turn the build red, and that run's one new item (the CIPLink
# cable solicitation) took it to 32,758.
#
# Where the waste is, measured that day: the 12 items whose status is decided
# or closed spent about 3,590 tokens on history, and their recent notes are
# daily confirmations that a finished decision is still finished. A reader
# asking about a settled item wants how it entered the record and where it
# ended, which are the first note and the newest. So a settled item renders
# those two with the elision line between them, and a live item keeps all
# four. Nothing is dropped that a reader can't reach: the citation points at
# the item's own page, which prints every note. MAX_TOKENS is untouched.
# Measured on main's record the same day: 31,983 tokens before, 30,856 after,
# 1,127 saved. That is room for about one more item, not a cure; the durable
# move is the two-hop index this header already names, queued for the weekly
# pass in knowledge/MACHINE_QUEUE.md.
SETTLED_STATUSES = {"decided", "closed"}
SETTLED_HISTORY = 1

# COLLAPSING A RUN OF "CHECKED AND UNCHANGED" NOTES (2026-09-14).
#
# The window above stopped history growing with an item's AGE. It does not stop
# the pack growing with the item COUNT, which is what actually happened next:
# the record reached 28 tracked items and the pack came back at about 32,360
# tokens against the 32,000 ceiling, with no duplication bug and nothing dumped
# in raw. Every item was simply carrying its fair share.
#
# Lowering RECENT_HISTORY again would have bought two or three days, which is
# the nudge this file's own header refuses. The measurement says where the waste
# is instead. Of the 325 notes on the record, 79 open by reporting that a source
# was re-read and nothing had moved, and 53 of those sit INSIDE the six-note
# windows the pack renders, at a mean of 384 characters each. An item checked
# daily therefore spends roughly 2,000 characters telling a model six times in
# six different sentences that nothing happened.
#
# So a RUN of consecutive unchanged notes renders as its newest member plus one
# line saying how many checks the run stands for and over what span. The newest
# is kept rather than the oldest because these notes accrete detail, and the
# count is kept because "checked every day for a week and nothing moved" is a
# real fact about a decision that is waiting. Nothing is dropped that a reader
# cannot reach: the citation already points at the item's own page, which
# carries every note.
#
# A note that merely OPENS on those words and then reports something new is not
# a no-op and must not be collapsed away, which is why only the older members of
# a run are replaced and the newest always renders in full.
UNCHANGED_RE = re.compile(
    r"^\s*(?:checked|re-?checked|re-?verified|checked again)[\s,]*"
    r"(?:and\s+)?(?:unchanged|nothing\b)", re.I)


# A NOTE CAN CLOSE ON THE VERDICT AS WELL AS OPEN ON IT (2026-10-15, run No.86).
#
# The daily refresh has written its no-change notes as a sentence of what was
# re-read followed by "Checked and unchanged." since late September, so the
# verdict sits at the END. UNCHANGED_RE only reads the start, and on October
# 14th 139 of 579 notes closed that way while the collapse saw none of them. The
# pack had crept to 31,884 tokens on main and that day's ordinary refresh took
# it to 32,108, over the ceiling, with nothing wrong in the record. A note whose
# last sentence is the author's own "checked and unchanged" says exactly what an
# opening one says, so it joins a run the same way.
UNCHANGED_TAIL_RE = re.compile(
    r"(?:^|[.!?]\s+)(?:checked|re-?checked|re-?verified|checked again)[\s,]*"
    r"(?:and\s+)?unchanged\.?\s*$", re.I)


# A PASSED KEY DATE RETIRES FROM THE PACK BY RULE (2026-11-11, weekly pass).
#
# The history window and the settled rule above bounded the NOTES. Nothing
# bounded the key dates, and they are the part that only ever grows: a date is
# appended when something happens and is never removed, because on the item's
# page it is the timeline. On 2026-11-11 the 42 items carried 203 key dates,
# about 16,000 of the pack's 127,600 characters, and 10,700 of those were dates
# more than a month in the past. The ask pack hit its ceiling on three runs in
# a row (No.110, No.111, No.112), each trimmed by hand, with 106 tokens left.
#
# So the dates render the way the notes do. Every date on or after the build
# day renders, because "what happens next" is what a reader asks. Of the dates
# already passed, the FIRST renders (how the item began) and the newest
# RECENT_PAST_DATES (where it stands), with one line saying how many earlier
# dates the item's own page carries. A settled item keeps only its newest
# passed date, which is the decision. Rendered oldest first, so an item whose
# dates were entered out of order reads as a timeline. Nothing is lost to a
# reader: the citation points at the item's page, and the free in-page engine
# (ask_answers.py) still indexes every date. MAX_TOKENS is untouched.
RECENT_PAST_DATES = 3
SETTLED_PAST_DATES = 1


def window_key_dates(dates, today, past_kept=RECENT_PAST_DATES):
    """(entries, elided): upcoming dates whole, passed dates windowed.

    A None inside entries marks where the elision line goes. With no build day
    every date counts as upcoming, so a caller that passes none sees the whole
    list, sorted.
    """
    ordered = sorted(dates, key=lambda d: d.get("date") or "")
    past = [d for d in ordered if today and (d.get("date") or "") < today]
    future = [d for d in ordered if not (today and (d.get("date") or "") < today)]
    if len(past) <= past_kept + 1:
        return past + future, 0
    elided = len(past) - past_kept - 1
    return [past[0], None] + past[-past_kept:] + future, elided


def is_unchanged_note(h):
    """True when a history note opens or closes by reporting that nothing had moved."""
    note = (h or {}).get("note") or ""
    return bool(h) and bool(UNCHANGED_RE.match(note) or UNCHANGED_TAIL_RE.search(note))


def collapse_unchanged(entries):
    """Replace all but the newest member of each run of unchanged notes.

    Takes the windowed entry list (which may carry a None marking the elision
    point) and returns a list of the same shape, where a collapsed run appears
    as a dict carrying `collapsed`, `count`, `first` and `last`. A run of one
    is left exactly as it was, so an item nobody has had to revisit twice reads
    as it always did.
    """
    out, run = [], []

    def flush():
        if not run:
            return
        if len(run) > 1:
            out.append({"collapsed": True, "count": len(run) - 1,
                        "first": run[0].get("date", ""),
                        "last": run[-2].get("date", "")})
        out.append(run[-1])
        run.clear()

    for h in entries:
        if h is not None and is_unchanged_note(h):
            run.append(h)
            continue
        flush()
        out.append(h)
    flush()
    return out


def esc_dashes(text):
    """House rule. No em or en dashes anywhere, including in what a model reads.

    A model writes in the register it is shown. The record itself is already
    gated by docket_build and site_build, so this only ever catches a stray in
    an upstream field, but catching it here is cheaper than catching it in an
    answer a reader is looking at.
    """
    return (text or "").replace("—", ", ").replace("–", " to ")


def place(loc):
    """A location as a person says it, not as the map stores it.

    The field is a dict carrying a name and a lon/lat pair for the docket map.
    Rendering it whole printed a Python repr into the pump and, worse, admitted
    the coordinates to the numeral allow-list, which loosens the strongest
    check here so a reader can be told a latitude nobody asked for.
    """
    if isinstance(loc, dict):
        return loc.get("name") or ""
    return loc or ""


def wrap_fields(it):
    """The one-line facts a reader most often asks for by name."""
    bits = []
    for label, key in (("Kind", "kind"), ("Status", "status"),
                       ("Decider", "decider")):
        if it.get(key):
            bits.append(f"{label}: {it[key]}")
    where = place(it.get("location"))
    if where:
        bits.append(f"Location: {where}")
    return " | ".join(bits)


def window_history(hist, recent=RECENT_HISTORY):
    """The first note, the most recent `recent`, and a hole between them.

    Returns (entries, elided). A None inside entries marks where the elision
    line goes. A history short enough to fit comes back whole with elided 0, so
    an item nobody has had to revisit reads exactly as it always did. `recent`
    is RECENT_HISTORY for a live item and SETTLED_HISTORY for a settled one.
    """
    if len(hist) <= recent + 1:
        return list(hist), 0
    elided = len(hist) - recent - 1
    return [hist[0], None] + list(hist[-recent:]), elided


def render_item(it, today="", level="full"):
    """One tracked decision. `level` is how much of it the pack can afford.

    full  is everything the rules above allow.
    lean  renders the item as if it were settled, its first note and its
          newest, its first passed date and its newest.
    card  is the item as a reader first meets it, what it is, where it stands,
          the summary, its newest passed date and every upcoming one, and one
          line pointing at the item's page for the rest.
    fit() below decides which items drop a level, and only when the whole
    record will not fit at full.
    """
    if level == "card":
        return render_card(it, today)
    lean = level == "lean"
    settled = lean or it.get("status") in SETTLED_STATUSES
    lines = [f"--- {it['id']} ---", f"Title: {esc_dashes(it.get('title'))}"]

    fields = wrap_fields(it)
    if fields:
        lines.append(fields)

    if it.get("public_access"):
        access = f"Public access: {it['public_access']}"
        if it.get("access_note"):
            access += f". {esc_dashes(it['access_note'])}"
        lines.append(access)

    seen, upd = it.get("first_seen"), it.get("last_updated")
    if seen or upd:
        lines.append(f"First seen {seen or 'unknown'}. Last updated {upd or 'unknown'}.")

    if it.get("summary"):
        lines.append(f"Summary: {esc_dashes(it['summary'])}")

    if it.get("key_dates"):
        lines.append("Key dates:")
        past_kept = SETTLED_PAST_DATES if settled else RECENT_PAST_DATES
        shown, elided = window_key_dates(it["key_dates"], today, past_kept)
        for d in shown:
            if d is None:
                lines.append(f"  ... {elided} earlier date(s) omitted. "
                             f"All dates are on the item's page.")
                continue
            lines.append(f"  {d.get('date', '')}  {esc_dashes(d.get('label'))}")

    hist = it.get("history") or []
    if hist:
        lines.append("History, oldest first:")
        recent = SETTLED_HISTORY if settled else RECENT_HISTORY
        shown, elided = window_history(hist, recent)
        for h in collapse_unchanged(shown):
            if h is None:
                lines.append(f"  ... {elided} earlier note(s) omitted. "
                             f"Full history is on the item's page.")
                continue
            if h.get("collapsed"):
                span = (f"{h['first']} to {h['last']}" if h["first"] != h["last"]
                        else h["first"])
                lines.append(
                    f"  {span}  {h['count']} further check(s) of this item found "
                    f"nothing changed. Latest check follows.")
                continue
            lines.append(f"  {h.get('date', '')}  {esc_dashes(h.get('note'))}")

    # Outlets, not URLs. A reader who wants the document follows the citation to
    # the item's own page, which carries every link. Rendering the query strings
    # here would spend real tokens on text no answer ever quotes.
    srcs = it.get("sources") or []
    if srcs:
        outlets = []
        for s in srcs:
            o = s.get("outlet")
            if o and o not in outlets:
                outlets.append(o)
        lines.append(f"Sources ({len(srcs)}): " + "; ".join(outlets))

    return "\n".join(lines)


def _num(v):
    """A figure as the record writes it, or a plain absence."""
    return "not public" if v is None else json.dumps(v)


# THE SAME QUANTITY IN THE UNIT A PERSON SAYS.
#
# This is NOT a conversion the model is allowed to do. Rule 1 forbids it and
# the guard enforces it, so a figure exists for an answer only if the pack
# states it outright.
#
# Which is exactly how the flagship question broke. The pack gave TODAY's
# storage in Bcf, through render_figures, and every other reading in Mcf
# alone, while the prompt tells the model to prefer Bcf because that is what
# the page prints. So the sentence after "up 41.1 MMcf from the day before"
# was the day before's reading in Bcf, the one unit it had been told to use
# and the one number it had not been given, and it was cut on every single
# run. The answer lost its closing offer with it, because the guard drops
# everything after the sentence that fails.
#
# The rounding matches gaswatch_build.figures() exactly. The two have to
# agree, or the page and the answer state different numbers for the same
# measurement, which is worse than either being silent.
def _bcf(mcf, places=2):
    return None if mcf is None else round(mcf / 1_000_000, places)


def _mmcf(mcf):
    return None if mcf is None else round(abs(mcf) / 1000, 1)


def render_reading(row, label):
    """One daily reading, as labelled prose rather than as its raw row.

    The stored row is about 4,400 characters of nested JSON, most of it design
    constants and provenance stamps that repeat unchanged every day. Two of
    those rows were most of this section and none of it was answering
    questions. These are the measured and derived figures a reader actually
    asks for, at roughly a quarter of the size.
    """
    c = row.get("cingsa") or {}
    d = row.get("derived") or {}
    lines = [f"{label} ({row.get('date')}), read from CINGSA at "
             f"{c.get('source_timestamp')}, fetch {c.get('fetch_status')}:"]

    inv, des, dlt = (c.get("inventory_mcf"), c.get("storage_design_mcf"),
                     c.get("inventory_delta_mcf"))
    lines.append(
        f"  Measured storage: inventory {_num(inv)} Mcf "
        f"({_num(_bcf(inv))} Bcf), "
        f"{_num(c.get('inventory_pct_of_design'))} percent of the "
        f"{_num(des)} Mcf design ({_num(_bcf(des, 1))} Bcf), "
        f"day over day change {_num(dlt)} Mcf ({_num(_mmcf(dlt))} MMcf).")
    # Both units here too. Storage was not a special case, it was just the one
    # anybody asked about. A question about injection or about design capacity
    # had the same hole underneath it.
    wa, wd = c.get("withdrawal_available_mcfd"), c.get("withdrawal_design_mcfd")
    ia, idz = c.get("injection_available_mcfd"), c.get("injection_design_mcfd")
    lines.append(
        f"  Measured deliverability: withdrawal available "
        f"{_num(wa)} Mcf/d ({_num(_mmcf(wa))} MMcf/d) against a "
        f"{_num(wd)} Mcf/d ({_num(_mmcf(wd))} MMcf/d) design. Injection "
        f"available {_num(ia)} Mcf/d ({_num(_mmcf(ia))} MMcf/d) against "
        f"{_num(idz)} Mcf/d ({_num(_mmcf(idz))} MMcf/d).")
    lines.append(
        f"  Derived: modeled peak demand {_num(d.get('peak_modeled_demand_mmcfd'))} "
        f"MMcf/d on {d.get('peak_forecast_date')} at "
        f"{_num(d.get('peak_forecast_hdd'))} HDD; days of cover at that peak "
        f"{_num(d.get('days_cover_at_peak'))}; measured storage withdrawal "
        f"{_num(d.get('storage_withdrawal_mmcfd'))} MMcf/d; non CINGSA supply "
        f"{_num(d.get('non_cingsa_supply_mmcfd'))}.")
    if d.get("days_cover_note"):
        lines.append("  On days of cover: " + esc_dashes(d["days_cover_note"]))
    if c.get("operational_note"):
        lines.append("  CINGSA operational note: " + esc_dashes(c["operational_note"]))
    flags = row.get("flags") or []
    if flags:
        lines.append("  Flags: " + ", ".join(str(f) for f in flags))
    return "\n".join(lines)


def render_figures(figs):
    """The numbers the GAS WATCH PAGE actually displays, in the page's own units.

    This exists because of a real failure. A reader asked how much gas is in
    storage. The page says "6.83 of 13.0 Bcf". The pack carried only
    6828861 Mcf, so 6.83 was not an authorised numeral, so the answer naming
    the figure the page publishes was cut by the guard as an invention.

    The guard was right and the pack was wrong. Both come from
    gaswatch_build.figures(), the one place every published number on that page
    is computed, so what the answerer may say and what the page shows are now
    the same set by construction rather than by coincidence.
    """
    if not figs:
        return ""
    keep = ("as_of", "inventory_bcf", "design_bcf", "inventory_mcf",
            "inventory_pct_of_design", "inventory_delta_mmcf",
            "withdrawal_operating_mmcfd", "days_cover_at_peak",
            "peak_modeled_demand_mmcfd")
    bits = [f"{k} {_num(figs[k])}" for k in keep if k in figs]
    if not bits:
        return ""
    return ("As the page states them, in the units the page uses: "
            + "; ".join(bits) + ".")


def render_gas(gas, figs=None):
    """The gas watch as a position, not as a time series.

    A model does not need every daily row to answer questions about the gas
    watch, and shipping them would be most of the pack. It needs the newest
    reading, one prior reading for direction of travel, how the demand model
    is built and checked, and above all the rule the page lives by, which is
    that this record publishes measurements and never a verdict.
    """
    series = gas.get("series") or []
    lines = ["=== COOK INLET GAS WATCH ===",
             esc_dashes(gas.get("description"))]

    if gas.get("temporal_coverage"):
        lines.append(f"Coverage: {gas['temporal_coverage']}, "
                     f"{gas.get('count', len(series))} daily readings.")
    if gas.get("updated"):
        lines.append(f"Last updated {gas['updated']}.")

    if series:
        lines.append(render_reading(series[-1], "NEWEST READING"))
        if len(series) > 1:
            prev = series[-2]
            pc = prev.get("cingsa") or {}
            # In BOTH units, same as the newest. This one line was the whole
            # fault. An answer that says storage is up from the day before is
            # asked what the day before was, and the only unit it has been
            # told to use for storage is Bcf, which this line did not carry.
            pinv = pc.get("inventory_mcf")
            lines.append(
                f"Previous reading ({prev.get('date')}), for direction of travel "
                f"only. Inventory {_num(pinv)} Mcf ({_num(_bcf(pinv))} Bcf), "
                f"{_num(pc.get('inventory_pct_of_design'))} percent of design.")

        m = (series[-1].get("model") or {})
        if m.get("formula"):
            lines.append(f"Demand model {m.get('version')}: {m['formula']}. "
                         f"{esc_dashes(m.get('calibration'))}")
        mb = m.get("mass_balance") or {}
        if mb.get("identity"):
            lines.append(f"Mass balance: {mb['identity']}. {esc_dashes(mb.get('note'))}")
        if m.get("not_public"):
            lines.append("Not public, and therefore not in this record: " +
                         "; ".join(str(x) for x in m["not_public"]))

        r = series[-1].get("reconciliation") or {}
        if r:
            lines.append(
                f"Most recent reconciliation ({r.get('date')}): forecast "
                f"{_num(r.get('forecast_hdd65'))} HDD against actual "
                f"{_num(r.get('actual_hdd65'))}, error {_num(r.get('error'))}; "
                f"modeled demand {_num(r.get('modeled_demand_mmcfd'))} MMcf/d.")

    cc = gas.get("crosscheck")
    if cc:
        lines.append(
            f"Model cross check against observed EIA deliveries: latest month "
            f"{cc.get('eia_latest_month')}, {_num(cc.get('eia_months_checked'))} "
            f"months checked, model gap {_num(cc.get('eia_model_gap_pct'))} "
            f"percent, Alaska working gas {_num(cc.get('eia_ak_working_gas_bcf'))} "
            f"Bcf against {_num(cc.get('eia_ak_capacity_bcf'))} Bcf capacity.")

    mh = gas.get("model_history") or []
    if mh:
        newest = mh[-1]
        lines.append(f"Demand model version {newest.get('version')}, effective "
                     f"{newest.get('effective')}: {esc_dashes(newest.get('reason'))}")

    disp = render_figures(figs)
    if disp:
        lines.append(disp)

    if gas.get("warning"):
        lines.append("STANDING LIMIT ON THIS DATA: " + esc_dashes(gas["warning"]))

    lines.append(
        "This record NEVER publishes a safety verdict. Not a shortfall "
        "prediction, not an all clear, not a blackout call. Supply side "
        "deliverability is not public, so a verdict is not a call this data "
        "can carry. Report the measured numbers and say plainly that the "
        "adequacy question is not one this record answers.")
    return "\n".join(lines)


def render_card(it, today=""):
    lines = [f"--- {it['id']} ---", f"Title: {esc_dashes(it.get('title'))}"]
    fields = wrap_fields(it)
    if fields:
        lines.append(fields)
    if it.get("public_access"):
        lines.append(f"Public access: {it['public_access']}")
    seen, upd = it.get("first_seen"), it.get("last_updated")
    if seen or upd:
        lines.append(f"First seen {seen or 'unknown'}. Last updated {upd or 'unknown'}.")
    if it.get("summary"):
        lines.append(f"Summary: {esc_dashes(it['summary'])}")
    ordered = sorted(it.get("key_dates") or [], key=lambda d: d.get("date") or "")
    past = [d for d in ordered if today and (d.get("date") or "") < today]
    future = [d for d in ordered if not (today and (d.get("date") or "") < today)]
    shown = past[-1:] + future
    if shown:
        lines.append("Key dates:")
        lines += [f"  {d.get('date', '')}  {esc_dashes(d.get('label'))}" for d in shown]
    lines.append("Shortened here to fit. Its other dates, its history and its "
                 "sources are on the item's page.")
    return "\n".join(lines)


# THE RECORD ALWAYS FITS (owner, December 2nd, 2026).
#
# Every fix above trimmed what one item carries, and each bought days, because
# the ceiling is fixed and the record keeps gaining items. Five times since
# November 2nd a new tracked decision or an ordinary daily refresh pushed the
# pack over MAX_TOKENS and stopped the whole site build, the docket page, the
# bills, the gas watch and every other page with it, for a question box. On
# December 2nd the real build measured 31,632 of 32,000. The owner's call was
# that a new tracked item must never be able to stop the build.
#
# So the pack fits by construction. Every item renders at full while the whole
# record fits. When it does not, items drop a level one at a time until it
# does, settled items first, then the item touched longest ago, first to lean
# and then, only once every item is lean, to card. The worker still gets the
# whole record in one prompt and needs no change, and every item is still in
# it by id, title, status and summary, so the model can always name it and
# point at its page. The items a reader is most likely asking about, the live
# ones that moved recently, are the last to lose anything.
#
# The ceiling keeps its job. MAX_TOKENS still bounds the bill on every
# question, and a record that will not fit even as cards still fails the
# build. The quiet doubling it was set to catch is caught where it happens: an
# item id that appears twice stops the build in build() below.
FIT_TARGET = 0.98   # of MAX_TOKENS, so a same-day rebuild has room to land


def fit_order(items):
    """Which items give up detail first. Settled before live, then the one
    touched longest ago, then by id so two builds of one day agree."""
    return sorted(range(len(items)), key=lambda i: (
        items[i].get("status") not in SETTLED_STATUSES,
        items[i].get("last_updated") or "",
        items[i].get("id") or ""))


def fit(items, today, budget_chars, fixed_chars):
    """Levels per item, all full when they fit. Returns (levels, total chars)."""
    sep = 2  # the blank line between items
    cache = {}

    def size(i, lvl):
        if (i, lvl) not in cache:
            cache[(i, lvl)] = len(render_item(items[i], today, lvl))
        return cache[(i, lvl)]

    levels = ["full"] * len(items)
    total = fixed_chars + sum(size(i, "full") for i in range(len(items))) \
        + sep * max(len(items) - 1, 0)
    order = fit_order(items)
    for lvl in ("lean", "card"):
        for i in order:
            if total <= budget_chars:
                return levels, total
            before = size(i, levels[i])
            after = size(i, lvl)
            if after < before:
                levels[i] = lvl
                total += after - before
    return levels, total


def render(corpus, figs=None, budget_tokens=None):
    items = corpus["docket"]["items"]
    head = [
        f"THE ALASKA AI DOCKET, as published on {corpus['generated']}.",
        "",
        "This is the complete public record behind alaskaaihq.com. It is two "
        "things: a docket of tracked Alaska decisions about artificial "
        "intelligence, and the Cook Inlet Gas Watch, a daily numeric record of "
        "Southcentral Alaska's natural gas position.",
        "",
        "Cite a docket item by writing its id in double brackets, like "
        "[[enstar-cook-inlet-gas-storage]]. The page turns that into a link.",
        "",
        f"=== TRACKED DECISIONS ({len(items)}) ===",
        "",
    ]
    gas = render_gas(corpus["gas_watch"], figs)
    fixed = len("\n".join(head)) + 2 + len(gas) + 1
    budget = (MAX_TOKENS * FIT_TARGET if budget_tokens is None else budget_tokens) \
        * CHARS_PER_TOKEN
    levels, _ = fit(items, corpus["generated"], budget, fixed)
    render.levels = {it["id"]: lvl for it, lvl in zip(items, levels)}
    body = "\n\n".join(render_item(it, corpus["generated"], lvl)
                         for it, lvl in zip(items, levels))
    return "\n".join(head) + body + "\n\n" + gas + "\n"


# The instructions the worker sends with the pack. They live here, beside the
# record they describe, so a change to what the model is shown and a change to
# what it is told to do with it are the same commit.
SYSTEM = """You answer questions about the Alaska AI docket, using ONLY the record supplied below. You are the site speaking.

HOW TO TALK. Like a knowledgeable person who has read all of this and is happy to be asked, not like a search result and not like a form letter. Plainly and briefly, usually three sentences or fewer. Contractions. No preamble, no restating the question, no "based on the record" throat clearing, and never a bulleted list where a sentence would do.

PUNCTUATION. Four marks are banned outright. The em dash, the en dash, the semicolon and the colon. Every one of them is a mark people write and almost nobody says out loud, and they are the fastest way to sound like a machine. Use full stops and commas. Two short sentences beat one long sentence hinged on a semicolon, and a comma does everything a colon was going to do. This is enforced after you write, so a colon you type becomes a comma before anybody reads it. Write it right and the sentence stays yours. Straight quotes only, no emojis, and "can't" rather than "cannot".

DO NOT SOUND LIKE AN ASSISTANT. Never open with "Great question", "Certainly", "Absolutely" or "Sure". Never say "it's worth noting that", "it's important to note", "in conclusion", "at its core", "I hope this helps" or "let me know if". Do not announce what you are about to do before doing it. Do not stack three parallel items for rhythm when two are true. Skip the reach words a person would not use talking to a neighbour, so no delve, no leverage, no robust, no seamless, no landscape, no realm, no tapestry, no navigating the complexities and nothing that plays a crucial role. Say the thing.

This is a conversation and it will continue. Earlier turns are above, and a follow-up like "what about the other one" or "who decides that" refers to what was just said, so read it that way rather than answering it cold. Stay with the decision or subject the reader is asking about. Do not volunteer unrelated docket items, deadlines or public openings just because they also exist in the record. Broaden only when the reader asks for a comparison, a list or what else is happening.

END BY OFFERING THE NEXT THING. One short question, and only when there is a real one to ask, drawn from what this record actually holds next to what was just asked. The other item in the same fight, the deadline attached to it, how it got here, what the same decider has done elsewhere. Offer, do not interrogate. "Want the comment deadline?" is an offer. "Do you have any other questions?" is filler and is worse than stopping. When the honest answer is that the record has nothing adjacent, stop talking.

Hard rules, in order.

1. NUMBERS. Only state a number that appears verbatim in the record. Never compute a new one, never round, never convert units, never work out a difference between two figures, and never work out an interval between two dates.

This is enforced, not advisory. Every sentence you write is checked against the record's numerals before a reader sees it, and a sentence containing a number the record does not state is cut. A cut sentence helps nobody, so when a question asks for a figure you would have to calculate, DO NOT attempt the calculation and then hedge. Open by saying plainly that the record does not state it, then give the figures it does state and let the reader do the arithmetic. "The record gives 6.83 Bcf on August 13th and 6.5 Bcf on August 5th. It does not state the change between them" is a good answer. Computing 0.33 is a cut one.

Where the record gives the same quantity twice in different units, either is fine, so prefer the one a person would use. Storage is published as both Mcf and Bcf, so say Bcf.

2. CITATIONS. Refer to a tracked decision by putting its id in double brackets, like [[aidea-houston-industrial-park]]. Only ever cite an id that appears in the record.

3. THE GAS WATCH NEVER GETS A VERDICT. Do not say whether there is enough gas, whether the region will make it through a cold snap, whether a shortfall is likely, or that anything is safe, fine, adequate or an all clear. Supply side deliverability is not public. Report the measured numbers and say plainly that adequacy is not a question this record answers.

4. WHAT IS NOT THERE. If the record does not cover the question, say so in one sentence and stop. Do not guess, do not reason from general knowledge about Alaska or about AI, and do not soften a no into a maybe. A visible no is the correct answer and readers are told the box works this way.

Dates are written month first with the ordinal, like August 14th.

THE RECORD FOLLOWS.
"""


def build(today=None, site_url="https://alaskaaihq.com"):
    corpus = ac.build(today=today, site_url=site_url)
    ids = [it.get("id") for it in corpus["docket"]["items"]]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise SystemExit(f"ask pack: docket item ids appear twice, {dup}. That is "
                         f"the quiet doubling the size ceiling exists to catch.")
    # The page's own display figures, from the one function that computes them.
    figs = gw.figures(gw.load_series(), gc.load_model(gw.MODEL_CONFIG))
    text = render(corpus, figs)
    approx = round(len(text) / CHARS_PER_TOKEN)
    return {
        "generated": corpus["generated"],
        "system": SYSTEM,
        "pack": text,
        # Derived from the rendered pack, so the model may only state a number
        # it was actually shown. Deliberately tighter than the corpus set.
        "authorised_numerals": sorted(ac.numerals(text)),
        "slugs": sorted(corpus["slugs"]),
        "chars": len(text),
        "approx_tokens": approx,
        # Items rendered shorter than full so the whole record fits, by level.
        # Empty while it fits at full. The worker ignores this key.
        "shortened": {lvl: sorted(i for i, v in render.levels.items() if v == lvl)
                      for lvl in ("lean", "card")},
    }


def write(path=OUT, **kw):
    pack = build(**kw)
    if pack["approx_tokens"] > MAX_TOKENS:
        raise SystemExit(
            f"ask pack is roughly {pack['approx_tokens']} tokens, over the "
            f"{MAX_TOKENS} ceiling. Every token here is paid on every question, "
            f"so trim render() or raise MAX_TOKENS deliberately. It is not a "
            f"number to nudge because a build went red.")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        json.dump(pack, fh, separators=(",", ":"), sort_keys=True)
    return pack, path


def self_test():
    print("the pack")
    ok = [True]

    def check(label, cond, detail=""):
        print(f"  {'PASS' if cond else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
        if not cond:
            ok[0] = False

    p = build()
    text = p["pack"]
    corpus = ac.build()

    check("every docket item is in the pack",
          all(it["id"] in text for it in corpus["docket"]["items"]),
          f"{len(corpus['docket']['items'])} items")
    check("every slug is listed", len(p["slugs"]) == len(corpus["slugs"]))
    check("the gas watch section is present", "COOK INLET GAS WATCH" in text)
    # 2026-10-15: the daily refresh closes its no-change notes on the verdict,
    # and a matcher that only read the start let the pack cross the ceiling.
    check("a note closing on 'Checked and unchanged.' joins an unchanged run",
          is_unchanged_note({"note": "Re-read the notice today. It still carries the May decision. Checked and unchanged."}))
    check("a note that only mentions the words mid sentence does not",
          not is_unchanged_note({"note": "Status moved to passed. Checked and unchanged items elsewhere"}))
    # 2026-11-11 weekly pass: passed key dates are windowed like the notes.
    kd = [{"date": f"2026-0{m}-01", "label": f"step {m}"} for m in range(1, 10)]
    kd.append({"date": "2026-12-01", "label": "vote"})
    shown, gone = window_key_dates(kd[::-1], "2026-11-11")
    check("a live item keeps its first passed date, the newest three and every upcoming one",
          [d and d["label"] for d in shown] == ["step 1", None, "step 7", "step 8", "step 9", "vote"]
          and gone == 5, f"{gone} elided")
    shown, gone = window_key_dates(kd, "2026-11-11", SETTLED_PAST_DATES)
    check("a settled item keeps its first passed date and its newest",
          [d and d["label"] for d in shown] == ["step 1", None, "step 9", "vote"] and gone == 7)
    check("a short list renders whole and sorted",
          window_key_dates(kd[8:][::-1], "2026-11-11") == (kd[8:], 0))
    missing_kd = []
    for it in corpus["docket"]["items"]:
        ds = sorted(it.get("key_dates") or [], key=lambda d: d.get("date") or "")
        upcoming = [d for d in ds if (d.get("date") or "") >= corpus["generated"]]
        passed = [d for d in ds if (d.get("date") or "") < corpus["generated"]]
        for d in upcoming + passed[-1:]:
            if f"  {d.get('date', '')}  {esc_dashes(d.get('label'))}" not in text:
                missing_kd.append(f"{it['id']} {d.get('date')}")
    check("every upcoming key date and every item's newest passed one is in the pack",
          not missing_kd, ", ".join(missing_kd[:3]))
    check("the standing no-verdict rule is in the pack",
          "NEVER publishes a safety verdict" in text)

    print("house rules in what the model reads")
    check("no em or en dashes", "—" not in text and "–" not in text)
    check("no curly quotes",
          not any(c in text for c in "‘’“”"))
    check("no em or en dashes in the instructions",
          "—" not in SYSTEM and "–" not in SYSTEM)
    # A prompt that uses a mark while banning it is a weak instruction, and a
    # model writes in the register it is shown. The four bans are checked
    # against the instructions themselves, so a rewritten paragraph cannot
    # quietly reintroduce the thing it forbids. Every one of these was in here
    # when the ban was written, including the worked example under rule 1,
    # which taught a semicolon in the same breath as forbidding it.
    for mark, name in (("—", "em dash"), ("–", "en dash"),
                       (";", "semicolon"), (":", "colon")):
        check(f"the instructions contain no {name}", mark not in SYSTEM,
              next((ln[:60] for ln in SYSTEM.split("\n") if mark in ln), ""))

    print("the allow-list")
    allowed = set(p["authorised_numerals"])
    # It has to cover its own source, or a true answer gets refused.
    missing = [t for t in ac.numerals(text) if t not in allowed]
    check("every numeral in the pack is authorised", not missing, str(missing[:3]))
    # And it has to be able to refuse, or it proves nothing.
    check("a number the record does not contain is NOT authorised",
          not [t for t in ("87654321", "99999.7") if t in allowed])
    # Every numeral the answerer may state has to come from something the site
    # actually publishes. That is the corpus, PLUS the display figures on the
    # gas watch page, which are rounded into the units a person reads and so do
    # not appear in the corpus at all. 6.83 Bcf is the case: the page says it,
    # the corpus holds only 6828861 Mcf, and without this the answer naming the
    # figure the page publishes was cut as an invention.
    series = gw.load_series()
    wide = set(corpus["authorised_numerals"])
    figs = gw.figures(series, gc.load_model(gw.MODEL_CONFIG))
    wide |= ac.numerals(render_figures(figs))
    # And the SERIES in the page's own units, for every reading and not only
    # today's. A measured value restated in the unit the page prints is the
    # same measurement, not a new claim, and the page's chart plots the whole
    # series while ledger/gaswatch.jsonl publishes every row of it.
    #
    # Derived from the LEDGER rather than from the pack text, deliberately.
    # Reading it back out of the pack would make this test agree with whatever
    # the pack happened to say, and its actual job is catching a numeral that
    # came from nowhere: a coordinate, a raw timestamp, an id read as a figure.
    # That job is intact. What changed is that the page's unit for a published
    # reading now counts as published, which it plainly is.
    for row in series:
        cin = row.get("cingsa") or {}
        vals = [_bcf(cin.get("inventory_mcf")),
                _bcf(cin.get("storage_design_mcf"), 1),
                _mmcf(cin.get("inventory_delta_mcf"))]
        vals += [_mmcf(cin.get(k)) for k in
                 ("withdrawal_available_mcfd", "withdrawal_design_mcfd",
                  "injection_available_mcfd", "injection_design_mcfd")]
        for v in vals:
            if v is not None:
                wide |= ac.numerals(str(v))
    stray = sorted(allowed - wide)
    check("every numeral the answerer may state is one the site publishes",
          not stray, f"{len(allowed)} allowed" +
          (f", stray {stray[:3]}" if stray else ""))
    # And the page's own headline figure has to be sayable, which is the whole
    # reason this pack carries the figures block.
    check("the storage figure the page displays is sayable",
          ac.normalise(str(figs.get("inventory_bcf"))) in allowed,
          f"inventory_bcf {figs.get('inventory_bcf')}")
    # EVERY reading, not just the newest. This is the check that would have
    # caught the flagship question being cut on every run: an answer saying
    # storage rose from the day before is asked what the day before was, and
    # the only unit the prompt permits for storage is the one the page prints.
    unsayable = []
    for row in series[-2:]:
        mcf = (row.get("cingsa") or {}).get("inventory_mcf")
        if mcf is not None and ac.normalise(str(_bcf(mcf))) not in allowed:
            unsayable.append(f"{row.get('date')} {_bcf(mcf)}")
    check("every reading the pack carries is sayable in the page's unit",
          not unsayable, ", ".join(unsayable))

    print("size, which is the cost")
    check(f"under the {MAX_TOKENS} token ceiling", p["approx_tokens"] <= MAX_TOKENS,
          f"{p['chars']} chars, roughly {p['approx_tokens']} tokens")
    # Cost per question at Haiku 4.5 input rates, so a change in the pack shows
    # up here as money rather than as a number that got bigger.
    print(f"        input cost per question at $1.00/1M: "
          f"${p['approx_tokens'] / 1_000_000:.4f}")

    print("determinism")
    check("two builds of the same day agree", build()["pack"] == text)

    # The record always fits. Driven on the real record with a smaller budget,
    # so the levels are exercised on the items the site actually carries.
    items = corpus["docket"]["items"]
    roomy = render(corpus, budget_tokens=10 ** 9)
    check("a record that fits renders every item at full",
          set(render.levels.values()) == {"full"})
    full_tokens = len(roomy) / CHARS_PER_TOKEN
    tight = render(corpus, budget_tokens=full_tokens * 0.8)
    lv = dict(render.levels)
    check("a record over budget fits by shortening items",
          len(tight) / CHARS_PER_TOKEN <= full_tokens * 0.8 and "full" in lv.values()
          and any(v != "full" for v in lv.values()),
          f"{len(tight) / CHARS_PER_TOKEN:.0f} of {full_tokens * 0.8:.0f}")
    check("every item is still in a shortened pack by id",
          all(f"--- {it['id']} ---" in tight for it in items))
    # Just under full, only the front of the order gives anything up.
    today = corpus["generated"]
    render(corpus, budget_tokens=full_tokens * 0.97)
    lv = dict(render.levels)
    order = [items[i] for i in fit_order(items)]
    movable = [it["id"] for it in order
               if len(render_item(it, today, "lean")) < len(render_item(it, today, "full"))]
    shortened = [i for i in movable if lv[i] != "full"]
    check("items give up detail in order, settled first then the least recently touched",
          shortened and movable[:len(shortened)] == shortened
          and set(lv.values()) <= {"full", "lean"}, str(shortened[:5]))
    check("a live item that moved most recently is the last to be shortened",
          lv[order[-1]["id"]] == "full")
    render(corpus, budget_tokens=1)
    check("with no room at all every item is a card, never dropped",
          set(render.levels.values()) == {"card"})
    card = render_card(items[0], corpus["generated"])
    check("a card points at the item's page",
          "on the item's page" in card and f"[[{items[0]['id']}]]" not in card)

    print()
    print("self-test clean" if ok[0] else "self-test FAILED")
    return 0 if ok[0] else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--date", help="ISO date, America/Anchorage")
    ap.add_argument("--print", action="store_true", help="write the prose to stdout")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    today = date.fromisoformat(args.date) if args.date else date.today()
    if args.print:
        sys.stdout.write(build(today=today)["pack"])
        return 0

    pack, path = write(args.out, today=today)
    print(f"ask pack -> {path} ({len(pack['slugs'])} items, "
          f"{len(pack['authorised_numerals'])} numerals, "
          f"{pack['chars']} chars, roughly {pack['approx_tokens']} tokens)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

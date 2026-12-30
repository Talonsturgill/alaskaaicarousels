#!/usr/bin/env python3
"""gaswatch_collect.py, the Cook Inlet Gas Watch daily collector.

Appends exactly one JSON object per day to ledger/gaswatch.jsonl. That file is
a daily numeric record of Southcentral Alaska's natural gas position, published
as open data beside the docket. The docket tracks discrete decisions on a scale
of months; this tracks the physical system on a scale of days. They are
siblings, so gas watch records never go into ledger/docket.json.

Three free feeds, no keys:
  CINGSA public dashboard   measured storage inventory and deliverability
  api.weather.gov           6.5 day hourly forecast, Anchorage grid AER 143,236
  data.rcc-acis.org         PANC observed daily HDD, for next day reconciliation

WHAT THIS TOOL WILL NOT DO. It never issues a safety verdict. It publishes
measured storage, modeled demand, and the derived residual, and it names the
size of what is not public. A compressor failure or a sanded well can produce
curtailment on a day the numbers looked survivable, so a published verdict
would be a credibility loss the data cannot carry. No field in the record
answers whether the region makes it through a cold snap, and none ever should.

WHY THIS RUNS ON ITS OWN SCHEDULE and not as a carousel phase. CLAUDE.md says a
failed run commits evidence and does not merge. That is right for editorial
output and wrong for a time series. If a carousel run fails its quality gates on
a Tuesday, Tuesday's storage reading would be lost permanently, and a missed day
is the one irreversible failure this project has. The collector is deliberately
boring, cheap, and indifferent to whether the day's story was any good.

Exit codes, so .github/workflows/gaswatch.yml can tell the cases apart:
  0  wrote a verified record, or skipped because one already stands for the day
  1  unexpected error, nothing written
  2  wrote an unverified record because a fetch or parse failed
  3  an unverified record already stands for this date and this attempt also
     failed, so nothing was written
  4  source stale inside an explicitly announced shut-in window; warn, keep
     storage unverified and resume failures on the announced return date
  5  storage verified, but some CINGSA capacity fields are unavailable; retain
     the independent storage reading and surface the source error
  6  source fetched and parsed, but CINGSA has not posted a new reading, so
     storage stays unverified. Nothing here is broken; warn and keep collecting

Run:
  python3 scripts/gaswatch_collect.py --self-test     # hermetic, no network
  python3 scripts/gaswatch_collect.py --dry-run       # fetch, print, write nothing
  python3 scripts/gaswatch_collect.py                 # append one record
"""

import argparse
import calendar
import collections
import html
import hashlib
import json
import os
import re
import sys
import time
import traceback
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

COLLECTOR_VERSION = "1.3"

UA = "AlaskaAI-GasWatch/1.1 (+https://alaskaaihq.com; docket@alaskaaihq.com)"

CINGSA_URL = "https://cingsa.com/operations/PublicDashBoard.html"
NWS_HOURLY = "https://api.weather.gov/gridpoints/AER/143,236/forecast/hourly"
ACIS_URL = "https://data.rcc-acis.org/StnData"

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(REPO, "ledger", "gaswatch.jsonl")
MODEL_CONFIG = os.path.join(REPO, "config", "gaswatch_model.json")

# The CINGSA dashboard holds today's snapshot and nothing else. No archive, no
# JSON endpoint, no history of any kind. If its stamp is older than this, the
# page has stopped moving and the number must not be presented as current.
STALE_HOURS = 36

TIMEOUT = 45
RETRIES = 3
BACKOFF = (2, 4, 8)

# NWS hourly returns a partial first and last day. A day with fewer hours than
# this cannot produce an honest mean temperature, so it is dropped rather than
# averaged over whatever hours happened to be in the window.
MIN_HOURS_PER_DAY = 20

SUSTAINED_COLD_HDD = 55
DESIGN_DAY_APPROACH_MMCFD = 350


# ------------------------------------------------------------------ time

def alaska_tz():
    """America/Anchorage, or a fixed offset if tzdata is missing.

    The CINGSA stamp is Alaska local with no offset on it and the workflow runs
    on a UTC machine, so comparing the two naively would put the stale guard
    eight or nine hours off. The fallback picks AKDT, the smaller offset, which
    makes a stamp look older rather than younger. The guard errs toward flagging
    staleness, never toward hiding it.
    """
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo("America/Anchorage")
    except Exception:
        return timezone(timedelta(hours=-8))


def now_utc():
    return datetime.now(timezone.utc)


def iso_z(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ------------------------------------------------------------------ fetch

class Probe:
    """One external call and everything needed to audit it later.

    Provenance is per call, in the spirit of the docket's claim ids. A record
    that says a number is 6,456,905 also says where it came from, when it was
    pulled, and whether that pull worked.
    """

    def __init__(self, name, url, method="GET"):
        self.name = name
        self.url = url
        self.method = method
        self.status = "pending"
        self.http_status = None
        self.fetched_utc = None
        self.error = None
        self.attempts = 0
        self.sha256 = None
        self.field_errors = None

    def as_dict(self):
        d = {
            "name": self.name,
            "url": self.url,
            "method": self.method,
            "fetch_status": self.status,
            "fetched_utc": self.fetched_utc,
            "http_status": self.http_status,
            "attempts": self.attempts,
        }
        if self.error:
            d["error"] = self.error
        if self.sha256:
            d["sha256"] = self.sha256
        if self.field_errors:
            d["field_errors"] = self.field_errors
        return d


def http(probe, data=None, headers=None):
    """Fetch with backoff, recording the outcome on the probe.

    NWS answers with an occasional 500 or 503 and CINGSA sits behind a CDN, so a
    single transient failure must not cost the day. Retries are bounded and a
    4xx is not retried, because a 403 or a 404 will not fix itself in eight
    seconds.
    """
    return http_bytes(probe, data=data, headers=headers).decode("utf-8", "ignore")


def http_bytes(probe, data=None, headers=None):
    """The same fetch, undecoded, for payloads that are not text.

    The EIA bulk dataset is a zip archive, and decoding it as utf-8 before
    unzipping would corrupt it. Text callers go through http(), which decodes.
    """
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    last = None
    for attempt in range(RETRIES):
        probe.attempts = attempt + 1
        try:
            req = urllib.request.Request(probe.url, data=data, headers=h,
                                         method=probe.method)
            with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                body = resp.read()
                probe.http_status = resp.status
                probe.status = "ok"
                probe.fetched_utc = iso_z(now_utc())
                return body
        except urllib.error.HTTPError as exc:
            last = exc
            probe.http_status = exc.code
            # Retry a server error, a rate limit, and a redirect that surfaced
            # as an error, which is what a CDN interstitial looks like from
            # here. A plain 4xx is not retried, because a 403 or a 404 will not
            # fix itself in eight seconds.
            if not (exc.code >= 500 or exc.code == 429 or 300 <= exc.code < 400):
                break
        except Exception as exc:
            last = exc
        if attempt < RETRIES - 1:
            time.sleep(BACKOFF[min(attempt, len(BACKOFF) - 1)])
    probe.status = "failed"
    probe.fetched_utc = iso_z(now_utc())
    probe.error = f"{type(last).__name__}: {last}"
    raise RuntimeError(f"{probe.name} fetch failed, {probe.error}")


# ------------------------------------------------------------------ CINGSA

def cingsa_cells(raw):
    """Flatten the dashboard to an ordered list of non empty text cells.

    Parse by row label, never by position. The labels are stable and the table
    order is not guaranteed. Flattening to cells also survives the page's mixed
    formatting, where some rows sit on one line and others are broken across
    four, which a line oriented regex does not.
    """
    txt = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    txt = re.sub(r"<[^>]+>", "|", txt)
    txt = html.unescape(txt)
    cells = (re.sub(r"\s+", " ", c).strip() for c in txt.split("|"))
    return [c for c in cells if c]


def _number(cell):
    # CINGSA publishes whole Mcf and Mcf/d. Validate the complete cell and
    # comma grouping; stripping punctuation or truncating decimals invents data.
    if not re.fullmatch(r"-?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)", cell):
        return None
    return int(cell.replace(",", ""))


class _CingsaTables(HTMLParser):
    """Keep table and column boundaries, including empty numeric cells.

    Flattening drops empty cells and can shift a withdrawal into injection.
    The source also closes one header th with /td, so either cell end closes
    the current cell, without repairing or interpreting any cell's content.
    """

    def __init__(self, raw):
        super().__init__()
        self.tables, self.stack = [], []
        self.feed(raw)

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            table = {"rows": [], "row": None, "cell": None}
            is_data = "data_table" in dict(attrs).get("class", "").split()
            self.stack.append(table if is_data else None)
            if is_data:
                self.tables.append(table["rows"])
        elif self.stack and self.stack[-1] is not None:
            table = self.stack[-1]
            if tag == "tr":
                table["row"] = []
            elif tag in ("td", "th") and table["row"] is not None:
                table["cell"] = []

    def handle_data(self, data):
        if self.stack and self.stack[-1] is not None:
            cell = self.stack[-1]["cell"]
            if cell is not None:
                cell.append(data)

    def handle_endtag(self, tag):
        if not self.stack:
            return
        table = self.stack[-1]
        if table is not None:
            if tag in ("td", "th") and table["cell"] is not None:
                table["row"].append(" ".join("".join(table["cell"]).split()))
                table["cell"] = None
            elif tag == "tr" and table["row"] is not None:
                table["rows"].append(table["row"])
                table["row"] = None
        if tag == "table":
            self.stack.pop()


def _labeled_rows(table, label):
    return [r for r in table if r and r[0].lower() == label.lower()]


def row(table, label):
    """One required inventory value, scoped to its own table and whole row."""
    matches = _labeled_rows(table, label)
    if len(matches) == 1 and len(matches[0]) == 2:
        value = _number(matches[0][1])
        if value is not None:
            return value
    raise ValueError(f"CINGSA layout changed, unreadable inventory row {label!r}")


def parse_cingsa(raw):
    cells = cingsa_cells(raw)

    stamp_at = None
    for i, cell in enumerate(cells):
        if cell.lower().startswith("last updated"):
            stamp_at = i
            break
    if stamp_at is None or stamp_at + 1 >= len(cells):
        raise ValueError("CINGSA layout changed, no Last Updated stamp")
    try:
        stamp = datetime.strptime(cells[stamp_at + 1], "%m/%d/%Y %H:%M")
    except ValueError as exc:
        raise ValueError(
            f"CINGSA layout changed, unreadable Last Updated value "
            f"{cells[stamp_at + 1]!r}, {exc}"
        )
    stamp = stamp.replace(tzinfo=alaska_tz())

    # Headings establish column identity and units. Row labels alone recur in
    # both tables and in the definitions. Unknown headings must fail closed.
    tables = _CingsaTables(raw).tables
    def table_with(headings):
        matches = [t for t in tables if any(
            [c.lower() for c in r if c] == headings for r in t)]
        if len(matches) != 1:
            raise ValueError(f"CINGSA layout changed, missing or ambiguous headings {headings!r}")
        return matches[0]

    rates = table_with(["injection (mcfpd)", "withdrawal (mcfpd)"])
    storage = table_with(["storage volume (mcf)"])
    design_volume = row(storage, "Design Capacity")
    begin = row(storage, "Beginning Inventory")
    end = row(storage, "Ending Inventory")

    # Inventory has its own source table and does not depend on rates. Keep
    # valid capacity cells independently; null and describe every invalid one.
    field_errors = {}
    def capacity(label, suffix):
        matches = _labeled_rows(rates, label)
        cells_ = matches[0] if len(matches) == 1 else []
        aligned = len(cells_) == 4 and not cells_[2]
        out = []
        for column, stream in ((1, "injection"), (3, "withdrawal")):
            field = f"{stream}_{suffix}_mcfd"
            raw_value = cells_[column] if aligned else None
            value = _number(raw_value) if raw_value is not None else None
            if value is None or not 0 <= value <= 10_000_000:
                field_errors[field] = {
                    "status": "unavailable", "row": label, "raw_value": raw_value,
                    "error": "expected a whole Mcf/d value in its labeled column"}
                value = None
            out.append(value)
        return out

    inj_design, wd_design = capacity("Design Capacity", "design")
    inj_fac, wd_fac = capacity("Facility Capacity", "facility")
    inj_res, wd_res = capacity("Physical Restrictions", "restriction")
    inj_op, wd_op = capacity("Operating Capacity", "operating")
    inj_av, wd_av = capacity("Available Capacity", "available")
    injection = None if inj_op is None or inj_av is None else inj_op - inj_av
    if injection is None:
        field_errors["injection_in_progress_mcfd"] = {
            "status": "unavailable", "error": "required capacity input unavailable",
            "depends_on": ["injection_operating_mcfd", "injection_available_mcfd"]}

    # CINGSA defines operating capacity as facility capacity less physical
    # restrictions. That identity was a useful structural guard until September
    # 5th, 2026, when CINGSA's own labeled rows stopped satisfying its published
    # definition while the inventory table and every row label remained intact.
    # Rejecting the whole page discarded a valid storage reading. Preserve every
    # published value exactly and make the source inconsistency explicit instead
    # of either guessing which capacity is right or losing the inventory.
    identity_mismatches = []
    for stream, facility, restriction, operating in (
            ("injection", inj_fac, inj_res, inj_op),
            ("withdrawal", wd_fac, wd_res, wd_op)):
        if any(v is None for v in (facility, restriction, operating)):
            continue
        expected = facility - restriction
        if abs(expected - operating) > 1:
            identity_mismatches.append({
                "stream": stream,
                "facility_capacity_mcfd": int(facility),
                "physical_restriction_mcfd": int(restriction),
                "published_operating_capacity_mcfd": int(operating),
                "facility_less_restriction_mcfd": int(expected),
            })
    # Unit guard. Every check above passes if CINGSA restates the table in
    # MMcf instead of Mcf, because the rows still parse and the identities
    # still hold; every number would just be a thousand times too small and
    # nothing would say so. The published field is 13 million Mcf, so a band
    # this wide only trips on a unit change or a decimal shift, never on
    # ordinary operations.
    if not 1_000_000 <= design_volume <= 100_000_000:
        raise ValueError(
            f"CINGSA units changed, storage design volume reads {design_volume:,.0f} "
            f"which is outside the plausible band for Mcf")
    if not 0 <= begin <= design_volume * 1.05 or not 0 <= end <= design_volume * 1.05:
        raise ValueError(
            f"CINGSA units changed, ending inventory reads {end:,.0f} against a "
            f"design volume of {design_volume:,.0f}")
    if wd_fac is not None and not 1_000 <= wd_fac <= 10_000_000:
        raise ValueError(
            f"CINGSA units changed, facility withdrawal capacity reads "
            f"{wd_fac:,.0f} which is outside the plausible band for Mcf/d")

    note = ""
    for i, cell in enumerate(cells):
        if cell.lower().startswith("operational notes"):
            parts = []
            for nxt in cells[i + 1:]:
                if nxt.lower().startswith("note to user"):
                    break
                parts.append(nxt)
            note = " ".join(parts).strip()
            break

    return {
        "fetch_status": "ok",
        "data_status": "partial" if field_errors else "complete",
        "field_errors": field_errors,
        "source_timestamp": stamp.replace(tzinfo=None).isoformat(),
        "source_timestamp_utc": iso_z(stamp),
        "inventory_mcf": int(end),
        "inventory_delta_mcf": int(end - begin),
        "storage_design_mcf": int(design_volume),
        "inventory_pct_of_design": round(end / design_volume * 100, 1),
        "withdrawal_design_mcfd": wd_design,
        "withdrawal_facility_mcfd": wd_fac,
        "withdrawal_operating_mcfd": wd_op,
        "withdrawal_available_mcfd": wd_av,
        "withdrawal_restriction_mcfd": wd_res,
        "injection_design_mcfd": inj_design,
        "injection_facility_mcfd": inj_fac,
        "injection_operating_mcfd": inj_op,
        "injection_available_mcfd": inj_av,
        # Available is operating less nominations, so the difference is the
        # nominated injection actually in progress for the day.
        "injection_in_progress_mcfd": injection,
        "injection_restriction_mcfd": inj_res,
        "capacity_identity_mismatches": identity_mismatches,
        "operational_note": note,
    }


# ------------------------------------------------------------------ forecast

def parse_forecast(payload, model):
    props = json.loads(payload)["properties"]
    by_day = collections.defaultdict(list)
    for period in props["periods"]:
        unit = period.get("temperatureUnit")
        if unit != "F":
            raise ValueError(
                f"NWS changed units, expected F and got {unit!r}. Degree days "
                f"computed on Celsius would be silently wrong."
            )
        # startTime carries the Alaska offset, so the first ten characters are
        # already the Alaska local date.
        by_day[period["startTime"][:10]].append(period["temperature"])

    out = []
    for day in sorted(by_day):
        temps = by_day[day]
        if len(temps) < MIN_HOURS_PER_DAY:
            continue
        mean = sum(temps) / len(temps)
        hdd = round(max(0.0, model["hdd_base_f"] - mean), 1)
        out.append({
            "date": day,
            "hours": len(temps),
            "mean_temp_f": round(mean, 1),
            "min_temp_f": min(temps),
            "hdd65": hdd,
            "modeled_demand_mmcfd": demand(hdd, model),
        })
    if not out:
        raise ValueError("NWS returned no complete forecast days")
    return out, props.get("updateTime")


def parse_acis_hdd_series(payload):
    """Observed HDD values keyed by date, with missing observations omitted."""
    out = {}
    for row_ in json.loads(payload).get("data", []):
        if len(row_) < 2 or row_[1] in ("M", "T", "", None):
            continue
        out[row_[0]] = float(row_[1])
    return out


def parse_acis_hdd(payload):
    values = parse_acis_hdd_series(payload)
    return next(iter(values.values()), None)


# ------------------------------------------------------------------ model

def demand(hdd, model):
    """Modeled regional demand in MMcf/d at the given heating degree day count."""
    return round(demand_exact(hdd, model))


def demand_exact(hdd, model):
    """Unrounded demand. Use this wherever a figure is rounded once at the end.

    Rounding twice is how a published number drifts from the one a reader
    reproduces from the formula, so intermediate steps stay exact.
    """
    return model["base_mmcfd"] + model["slope_mmcfd_per_hdd"] * hdd


def backtest_facts(model, series):
    """Recompute every published calibration figure from the committed record.

    Nothing here is typed. config/gaswatch_model.json records what these
    should come out as, and the self-test fails when code and config disagree,
    which is what stops a figure nobody computed from reaching the page.
    """
    anchors = model.get("calibration_anchors", {})
    design_day = anchors.get("published_design_day_mmcfd")
    facts = {}

    hdd_anchor = anchors.get("published_design_day_hdd65")
    if hdd_anchor is not None:
        facts["published-design-day"] = {
            # One decimal, like every other modeled figure. Two were carried
            # while this anchor was a fit target and had to match 390.0 within
            # a hair. Fitted to observed consumption the model no longer aims
            # at it, so the extra digit was precision the number does not have.
            "mmcfd": round(demand_exact(hdd_anchor, model), 1),
        }

    if series:
        peak_date, peak_hdd = max(series, key=lambda r: (r[1], r[0]))
        # None, not 0, when there is no anchor to compare against. Zero is a
        # claim about the weather; absence is the truth. With the old form a
        # refit that dropped the anchor would have published "0 days model at
        # or above the design day" as though something had counted them.
        over = (sum(1 for _, v in series if demand_exact(v, model) >= design_day)
                if design_day is not None else None)
        facts["record-maximum-day"] = {
            "date": peak_date,
            # Degree days are whole numbers in the record, so keep them
            # whole. 77.0 on a published page is machine spill.
            "hdd65": int(peak_hdd) if float(peak_hdd).is_integer() else peak_hdd,
            "mmcfd": round(demand_exact(peak_hdd, model), 1),
            "days_at_or_above_design_day": over,
        }

        mean_hdd = sum(v for _, v in series) / len(series)
        facts["record-average-day"] = {
            "mean_hdd65": round(mean_hdd, 1),
            "mmcfd": round(demand_exact(mean_hdd, model), 1),
        }

    for bt in model.get("backtests", []):
        if bt["id"] != "season-integral":
            continue
        lo, hi = bt["input"]["start"], bt["input"]["end"]
        window = [v for d, v in series if lo <= d <= hi]
        if window:
            total_hdd = sum(window)
            facts["season-integral"] = {
                "days": len(window),
                # Whole, like the daily values it sums. A refit wrote 10545.0
                # back into config, and a float degree day is machine spill
                # wherever it surfaces.
                "season_hdd65": (int(total_hdd) if float(total_hdd).is_integer()
                                 else total_hdd),
                "bcf": round(sum(demand_exact(v, model) for v in window) / 1000.0, 1),
            }
    return facts


def is_whole_month(ym, days_on_file):
    """Whether every calendar day of ym is in the HDD record.

    The test was `< 28`, which admits a 31 day month holding 28 days. That is
    not academic: extending the record mid month is the only way it ever grows,
    so the trailing month is partial by construction every single time. A
    December with 28 days on file fitted against 31 days of observed
    consumption asks for about ten percent more gas per day than reality, on
    the coldest and highest weight month in the sample.
    """
    year, month = int(ym[:4]), int(ym[4:6])
    return days_on_file >= calendar.monthrange(year, month)[1]


def notes_quoting_figures(model):
    """Backtest prose that carries a numeral, which a refit would falsify.

    A backtest note is commentary. The quantities live in expect_ fields, which
    a refit recomputes, and prose is the one thing it cannot recompute. The
    first refit proved why that matters: three notes quoting the old
    coefficients survived the change and read as false the moment the numbers
    moved. Banning numerals from the prose means an unattended monthly refit
    cannot leave a wrong figure behind.
    """
    return [f"{bt.get('id')}.{key}"
            for bt in model.get("backtests", [])
            for key in ("note", "gap_note")
            if key in bt and re.search(r"\d", bt[key])]


def load_model(path):
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    for key in ("version", "base_mmcfd", "slope_mmcfd_per_hdd", "hdd_base_f"):
        if key not in cfg:
            raise ValueError(f"{path} is missing required key {key!r}")
    return cfg


_HDD_CACHE = {}


def load_hdd_history(model, base_dir=REPO):
    """The committed Anchorage HDD record, as an ordered list of (date, hdd).

    Stored as a start date plus one integer per day, because the series was
    verified contiguous with no missing values at fetch time. That is a fifth
    the size of dated pairs and it makes a gap impossible to represent, which
    is the right shape for something every published calibration figure is
    recomputed from.
    """
    rel = model.get("hdd_history")
    if not rel:
        raise ValueError("model config names no hdd_history file")
    path = os.path.join(base_dir, rel)
    # A whole site build parsed this nine times, rebuilding 4,599 dated pairs
    # each time, because four separate callers each wanted the same figures.
    # Keyed on mtime and size, so gaswatch_hdd.py extending the record within a
    # single process is still seen. Cheap today at one series record and it
    # grows with the record, on a build that runs on every collector cron.
    st = os.stat(path)
    key = (path, st.st_mtime_ns, st.st_size)
    hit = _HDD_CACHE.get(key)
    if hit is not None:
        return hit
    with open(path, encoding="utf-8") as fh:
        hist = json.load(fh)
    start = datetime.fromisoformat(hist["start_date"]).date()
    series = [((start + timedelta(days=i)).isoformat(), float(v))
              for i, v in enumerate(hist["daily"])]
    if len(series) != hist["days"] or series[-1][0] != hist["end_date"]:
        raise ValueError(
            f"{rel} is inconsistent, {len(series)} days computed against "
            f"{hist['days']} declared, ending {series[-1][0]} against "
            f"{hist['end_date']} declared")
    # Only a validated read is cached, so a broken file raises every time
    # rather than once.
    _HDD_CACHE.clear()
    _HDD_CACHE[key] = (hist, series)
    return hist, series


def model_block(cfg):
    """The model stamped into every record, so a record is self describing."""
    keep = ("version", "formula", "base_mmcfd", "slope_mmcfd_per_hdd",
            "hdd_base_f", "calibration", "fit_source", "measured", "modeled",
            "not_public", "mass_balance")
    return {k: cfg[k] for k in keep if k in cfg}


# ------------------------------------------------------------------ ledger

def read_ledger(path):
    if not os.path.exists(path):
        return []
    records = []
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path} line {lineno} is not valid JSON, {exc}")
    return records


# What has to actually move for a restatement to be worth a line. A dashboard
# bumping "Last Updated" while every number stays put is not new information,
# and treating it as one would append a duplicate on every run. That costs
# nothing at one run a day and becomes ledger bloat the moment the schedule
# gets tighter, which is exactly what happened when it did.
MEASURED = ("inventory_mcf", "inventory_delta_mcf", "inventory_pct_of_design",
            "withdrawal_design_mcfd", "withdrawal_facility_mcfd", "withdrawal_operating_mcfd",
            "withdrawal_available_mcfd", "withdrawal_restriction_mcfd",
            "injection_facility_mcfd", "injection_operating_mcfd",
            "injection_available_mcfd", "injection_in_progress_mcfd",
            "injection_restriction_mcfd", "storage_design_mcf",
            "injection_design_mcfd")


def same_reading(a, b):
    """Whether two CINGSA blocks carry identical measurements."""
    return all((a or {}).get(k) == (b or {}).get(k) for k in MEASURED)


def maintenance_window(note):
    """A bounded, explicitly announced shut-in, never inferred from old data."""
    if not re.search(r"no nominations will be accepted", note, re.I):
        return None
    match = re.search(
        r"shut-in.*?from\s+(\d{1,2})[;.,]?\s+([a-z.]+)\s+(\d{4})"
        r"\s+until\s+(\d{1,2})[;.,]?\s+([a-z.]+)\s+(\d{4})", note, re.I)
    if not match:
        return None
    months = {name.lower(): i for i, name in enumerate(calendar.month_abbr) if name}
    try:
        sd, sm, sy, ed, em, ey = match.groups()
        start = datetime(int(sy), months[sm[:3].lower()], int(sd))
        end = datetime(int(ey), months[em[:3].lower()], int(ed))
        if not timedelta(0) < end - start <= timedelta(days=31):
            return None
    except (ValueError, KeyError):
        return None
    return {"start_date": start.date().isoformat(),
            "end_date": end.date().isoformat(), "source_url": CINGSA_URL}


def maintenance_pause(cingsa, flags, ak_today):
    """Only a successful stale fetch inside the source's stated window qualifies.

    The end date is exclusive: an unchanged source goes red on the announced
    return date. Network/parser failures and other stale sources stay failures.
    """
    window = maintenance_window(cingsa.get("operational_note") or "")
    stamp = (cingsa.get("source_timestamp") or "")[:10]
    earliest = ((datetime.fromisoformat(window["start_date"]) - timedelta(days=1))
                .date().isoformat()) if window else None
    return bool(cingsa.get("fetch_status") == "ok" and not cingsa.get("field_errors")
                and "cingsa_stale" in flags
                and window and earliest <= stamp <= ak_today
                and window["start_date"] <= ak_today < window["end_date"])


def without_stale_measurements(record):
    """Keep the fetched snapshot as evidence, never as this day's measurements."""
    if record.get("verified"):
        return record
    cin = record.get("cingsa") or {}
    if any(cin.get(key) is not None for key in MEASURED):
        record["last_published_cingsa"] = dict(cin)
        record["cingsa"] = {key: value for key, value in cin.items()
                            if key not in MEASURED
                            and key not in ("withdrawal_design_mcfd",
                                            "capacity_identity_mismatches")}
        record["cingsa"]["data_status"] = "unavailable"
    for key in ("storage_withdrawal_mmcfd", "non_cingsa_supply_mmcfd",
                "days_cover_at_peak"):
        if key in (record.get("derived") or {}):
            record["derived"][key] = None
    return record


def recover_calendar_days(records, now):
    """Append explicit calendar gaps; never backdate a live fetch.

    Check the whole series so a later good reading cannot hide a skipped day.
    """
    verified = [r["date"] for r in records if r.get("verified")]
    if not verified:
        return []
    day = datetime.fromisoformat(min(r["date"] for r in records)) + timedelta(days=1)
    today = now.astimezone(alaska_tz()).date()
    recovered = []
    while day.date() < today:
        stamp = day.date().isoformat()
        prior = standing(records, stamp)
        if prior and (prior.get("verified") or
                      not any((prior.get("cingsa") or {}).get(k) is not None
                              for k in MEASURED)):
            day += timedelta(days=1)
            continue
        if prior:
            rec = without_stale_measurements(json.loads(json.dumps(prior)))
            rec["supersedes_unverified"] = prior.get("collected_utc")
        else:
            rec = {"date": stamp, "collected_utc": None,
                   "collector_version": COLLECTOR_VERSION, "verified": False,
                   "cingsa": {"fetch_status": "not_recorded",
                              "data_status": "unavailable"},
                   "forecast": [], "derived": {}, "sources": [],
                   "flags": ["storage_reading_unavailable"]}
        rec["recovery"] = {
            "recorded_utc": iso_z(now),
            "reason": "No verified storage reading exists for this date. "
                      "No historical storage value has been inferred."}
        recovered.append(rec)
        day += timedelta(days=1)
    return recovered


def what_to_do(prior, verified, new_stamp, new_cingsa=None):
    """(action, detail) for a fresh reading against whatever already stands.

    CINGSA posts a nomination day more than once. August 5th, 2026 went up at
    05:00 Alaska reading 6,456,905 Mcf and was revised by 19:34 the same day to
    6,500,814, a difference of 43,909 Mcf. The rule was one verified record per
    nomination day, first one wins, so the page published 49.7 percent of design
    for that date while CINGSA's own dashboard published 50.0 for it, and no
    later run could ever close the gap. On a page whose whole claim is that the
    storage figure is measured rather than modeled, publishing a number the
    source has already replaced is the worst kind of wrong.

    So a newer posting of the same day supersedes an older one. Append only
    still holds. Nothing is rewritten, a new line is added, and standing()
    already resolves last write wins, so the series keeps every posting it ever
    saw and the page shows the current one.

    A failed fetch never displaces a good reading, in either direction.
    """
    if prior is None:
        return "write", None
    prior_stamp = (prior.get("cingsa") or {}).get("source_timestamp")
    if prior.get("verified"):
        if not verified:
            return "skip", "a verified record stands and this attempt failed"
        if not (new_stamp and prior_stamp):
            return "skip", "a verified record stands and there is no stamp to compare"
        if new_stamp == prior_stamp and new_cingsa is not None:
            old = prior.get("cingsa") or {}
            # An upstream correction can retain its timestamp. Admit only an
            # improvement in unavailable fields with every prior good value
            # unchanged, never a conflicting same-stamp measurement.
            if (set(new_cingsa.get("field_errors") or {}) < set(old.get("field_errors") or {})
                    and all(old.get(k) is None or old.get(k) == new_cingsa.get(k)
                            for k in MEASURED)):
                return "revision", prior_stamp
        if new_stamp <= prior_stamp:
            return "skip", f"the posting on file is {prior_stamp}, this is {new_stamp}"
        if new_cingsa is not None and same_reading(prior.get("cingsa"), new_cingsa):
            return "skip", (f"the stamp moved to {new_stamp} and not one measured "
                            f"figure changed")
        return "revision", prior_stamp
    if not verified:
        if any((prior.get("cingsa") or {}).get(k) is not None for k in MEASURED):
            return "refresh", "remove stale measurements from an unverified day"
        return "refuse", "an unverified record stands and this attempt also failed"
    return "repair", prior.get("collected_utc")


def standing(records, date):
    """The record that currently stands for a date, or None.

    Lines are append only and never rewritten, so when a repair line follows an
    unverified line for the same date, the last one wins.
    """
    found = None
    for rec in records:
        if rec.get("date") == date:
            found = rec
    return found


def reconciliation_blocks(record):
    """Every reconciliation a record carries, legacy block first.

    The original schema carried exactly one block for the preceding day. The
    retry queue is additive: a later collection can also carry older resolved
    blocks in `reconciliation_trueups` without rewriting the published ledger.
    """
    blocks = []
    primary = (record or {}).get("reconciliation")
    if isinstance(primary, dict) and primary.get("date"):
        blocks.append(primary)
    for block in (record or {}).get("reconciliation_trueups") or []:
        if isinstance(block, dict) and block.get("date"):
            blocks.append(block)
    return blocks


def reconciliation_quality(block):
    """Prefer a resolved balance, then the most populated partial block."""
    if not block:
        return -1
    fields = ("forecast_hdd65", "actual_hdd65", "error",
              "modeled_demand_mmcfd", "storage_withdrawal_mmcfd",
              "non_cingsa_supply_mmcfd")
    return (100 if block.get("non_cingsa_supply_mmcfd") is not None else 0) + sum(
        block.get(key) is not None for key in fields)


def reconciliation_index(records):
    """Best append-only reconciliation block for each day it describes."""
    out = {}
    for record in records:
        for block in reconciliation_blocks(record):
            day = block["date"]
            if reconciliation_quality(block) >= reconciliation_quality(out.get(day)):
                out[day] = block
    return out


def unresolved_reconciliation_dates(records, before_date):
    """Retry observed weather even when the day's storage is unavailable."""
    standings = {}
    for record in records:
        if record.get("date"):
            standings[record["date"]] = record
    reconciled = reconciliation_index(records)
    return sorted(
        day for day, record in standings.items()
        if day < before_date and (
            (reconciled.get(day) or {}).get("actual_hdd65") is None or
            (record.get("verified") and
             (reconciled.get(day) or {}).get("non_cingsa_supply_mmcfd") is None))
    )


def merge_reconciliation_history(prior, record):
    """Carry prior true-ups across same-day CINGSA revisions without regression."""
    best = {}
    for source in (prior or {}, record):
        for block in reconciliation_blocks(source):
            day = block["date"]
            if reconciliation_quality(block) >= reconciliation_quality(best.get(day)):
                best[day] = block

    primary = record.get("reconciliation") or {}
    primary_day = primary.get("date")
    if primary_day in best:
        record["reconciliation"] = best.pop(primary_day)
    trueups = [best[day] for day in sorted(best)]
    if trueups:
        record["reconciliation_trueups"] = trueups
    else:
        record.pop("reconciliation_trueups", None)
    return record


def forecast_hdd_for(records, date):
    """What the most recent earlier record predicted for this date."""
    for rec in reversed(records):
        if rec.get("date", "") >= date:
            continue
        for day in rec.get("forecast") or []:
            if day.get("date") == date:
                return day.get("hdd65")
    return None


def append_record(path, record):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, separators=(",", ":"), sort_keys=False) + "\n")


# ------------------------------------------------------------------ build

def reconcile(records, recon_date, actual_hdd, model):
    """Yesterday's forecast against yesterday's weather, and the mass balance.

    D = P + W, so P = D - W. D is modeled from the observed degree days and W is
    the measured CINGSA inventory draw for that same day, which means non CINGSA
    supply falls out as a derived daily number. Strictly what comes out is field
    production plus any Hilcorp storage draw combined, which is why the field is
    never called production.

    It resolves one day in arrears because observed HDD is not available until
    the day is over. That lag is the honest version. Running the balance against
    a forecast would put a modeled number on both sides.
    """
    block = {
        "date": recon_date,
        "forecast_hdd65": forecast_hdd_for(records, recon_date),
        "actual_hdd65": actual_hdd,
        "error": None,
        "modeled_demand_mmcfd": None,
        "storage_withdrawal_mmcfd": None,
        "non_cingsa_supply_mmcfd": None,
        "basis": "observed HDD from ACIS PANC, measured inventory draw from the "
                 "CINGSA record committed for that date",
    }
    if block["forecast_hdd65"] is not None and actual_hdd is not None:
        block["error"] = round(block["forecast_hdd65"] - actual_hdd, 1)
    if actual_hdd is None:
        # The balance for this date resolves on exactly one run. If ACIS was
        # down for it, the residual is gone with the same permanence a CINGSA
        # gap has, so say so in the record rather than leaving a silent null.
        block["unresolved"] = True
        return block

    block["modeled_demand_mmcfd"] = demand(actual_hdd, model)
    prior = standing(records, recon_date)
    if not prior or not prior.get("verified"):
        block["unresolved"] = True
        block["unresolved_reason"] = "verified_storage_reading_unavailable"
        return block
    delta = (prior.get("cingsa") or {}).get("inventory_delta_mcf")
    if delta is None:
        block["unresolved"] = True
        block["unresolved_reason"] = "measured_inventory_delta_unavailable"
        return block

    # A negative inventory delta is a draw, which is a positive withdrawal.
    withdrawal = round(-delta / 1000.0, 1)
    block["storage_withdrawal_mmcfd"] = withdrawal
    block["non_cingsa_supply_mmcfd"] = round(
        block["modeled_demand_mmcfd"] - withdrawal, 1)
    return block


def build_record(model, records, now, ak_today, snapshot_dir=None):
    """Fetch everything, derive everything, return the record and its probes."""
    probes = []
    flags = []

    cingsa_probe = Probe("cingsa_dashboard", CINGSA_URL)
    probes.append(cingsa_probe)
    cingsa = None
    stale = False
    raw = None
    try:
        raw = http(cingsa_probe)
        cingsa = parse_cingsa(raw)
        window = maintenance_window(cingsa.get("operational_note") or "")
        if window:
            cingsa["maintenance_window"] = window
        age = now - datetime.fromisoformat(cingsa["source_timestamp_utc"].replace("Z", "+00:00"))
        cingsa["source_age_hours"] = round(age.total_seconds() / 3600, 1)
        stale = age > timedelta(hours=STALE_HOURS)
        if cingsa.get("field_errors"):
            cingsa_probe.status = "partial"
            cingsa_probe.field_errors = cingsa["field_errors"]
            cingsa_probe.error = "CINGSA fields unavailable: " + ", ".join(cingsa["field_errors"])
    except Exception as exc:
        if cingsa_probe.status == "ok":
            # The fetch worked and the parse did not, which means the layout
            # moved. Report the failure rather than guessing at positions.
            cingsa_probe.status = "parse_failed"
            cingsa_probe.error = f"{type(exc).__name__}: {exc}"
        cingsa = {
            "fetch_status": cingsa_probe.status,
            "error": cingsa_probe.error,
            "source_timestamp": None,
        }

    if raw is not None:
        cingsa_probe.sha256 = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    if snapshot_dir:
        dest = Path(snapshot_dir)
        dest.mkdir(parents=True, exist_ok=True)
        evidence = cingsa_probe.as_dict()
        if raw is not None:
            body = raw.encode("utf-8")
            (dest / "cingsa.html").write_bytes(body)
        (dest / "source.json").write_text(json.dumps(evidence, indent=2) + "\n")

    verified = cingsa["fetch_status"] == "ok" and not stale
    if cingsa["fetch_status"] != "ok":
        flags.append("cingsa_fetch_failed")
    if cingsa.get("capacity_identity_mismatches"):
        flags.append("cingsa_capacity_identity_mismatch")
    if cingsa.get("field_errors"):
        flags.append("cingsa_fields_unavailable")
    if stale:
        flags.append("cingsa_stale")

    # The record is keyed to the CINGSA nomination day it describes, so the
    # evening run and the following morning's retry resolve to the same day and
    # the idempotency check can see them as one. With no usable stamp there is
    # no nomination day to key to, so an unverified record falls back to the
    # Alaska date it was collected on.
    if verified:
        date = cingsa["source_timestamp"][:10]
    else:
        date = ak_today

    return date, cingsa, verified, stale, flags, probes


def finish_record(date, cingsa, verified, flags, probes, model, records, now,
                  prior=None):
    forecast, forecast_updated = [], None
    fc_probe = Probe("nws_hourly_forecast", NWS_HOURLY)
    probes.append(fc_probe)
    try:
        forecast, forecast_updated = parse_forecast(http(fc_probe), model)
    except Exception as exc:
        if fc_probe.status == "ok":
            fc_probe.status = "parse_failed"
            fc_probe.error = f"{type(exc).__name__}: {exc}"

    recon_date = (datetime.fromisoformat(date) - timedelta(days=1)).strftime("%Y-%m-%d")
    pending_trueups = unresolved_reconciliation_dates(records, date)
    wanted_hdd = sorted(set(pending_trueups + [recon_date]))
    acis_probe = Probe("acis_panc_hdd", ACIS_URL, method="POST")
    probes.append(acis_probe)
    observed_hdd = {}
    try:
        body = json.dumps({
            "sid": "PANC", "sdate": wanted_hdd[0], "edate": wanted_hdd[-1],
            "elems": [{"name": "hdd", "interval": "dly",
                       "base": model["hdd_base_f"]}],
        }).encode("utf-8")
        observed_hdd = parse_acis_hdd_series(
            http(acis_probe, data=body,
                 headers={"Content-Type": "application/json"}))
    except Exception as exc:
        if acis_probe.status == "ok":
            acis_probe.status = "parse_failed"
            acis_probe.error = f"{type(exc).__name__}: {exc}"

    derived = {
        "peak_forecast_date": None,
        "peak_forecast_hdd": None,
        "peak_modeled_demand_mmcfd": None,
        "forecast_window_demand_bcf": None,
        "storage_withdrawal_mmcfd": None,
        "non_cingsa_supply_mmcfd": None,
        "days_cover_at_peak": None,
        "days_cover_note": "Inventory divided by modeled peak demand. It is "
                           "arithmetic on storage alone and takes no account of "
                           "the withdrawal capacity ceiling, field supply, or "
                           "deliverability. It is not a measure of adequacy.",
    }

    if forecast:
        peak = max(forecast, key=lambda d: d["hdd65"])
        derived["peak_forecast_date"] = peak["date"]
        derived["peak_forecast_hdd"] = peak["hdd65"]
        derived["peak_modeled_demand_mmcfd"] = peak["modeled_demand_mmcfd"]
        derived["forecast_window_demand_bcf"] = round(
            sum(d["modeled_demand_mmcfd"] for d in forecast) / 1000.0, 2)
        if peak["hdd65"] >= SUSTAINED_COLD_HDD:
            flags.append("sustained_cold_in_forecast")
        if peak["modeled_demand_mmcfd"] >= DESIGN_DAY_APPROACH_MMCFD:
            flags.append("demand_approaching_design_day")

    # Resolve the balance before the flags are settled, so a day whose residual
    # could not be computed is visible in flags rather than only as a null.
    recon = reconcile(records, recon_date, observed_hdd.get(recon_date), model)
    if verified:
        if (cingsa.get("withdrawal_restriction_mcfd") is not None
                and cingsa["withdrawal_restriction_mcfd"] > 0):
            flags.append("withdrawal_restriction_active")
        if (cingsa.get("injection_restriction_mcfd") is not None
                and cingsa["injection_restriction_mcfd"] > 0):
            flags.append("injection_restriction_active")
        if cingsa["inventory_delta_mcf"] < 0:
            flags.append("inventory_declined")
        derived["storage_withdrawal_mmcfd"] = round(
            -cingsa["inventory_delta_mcf"] / 1000.0, 1)
        if derived["peak_modeled_demand_mmcfd"]:
            derived["days_cover_at_peak"] = round(
                (cingsa["inventory_mcf"] / 1000.0)
                / derived["peak_modeled_demand_mmcfd"], 1)

    # non_cingsa_supply stays null on the collection day by design. The balance
    # needs observed degree days, and today's are not observed yet. It resolves
    # in the reconciliation block one day later.

    record = {
        "date": date,
        "collected_utc": iso_z(now),
        "collector_version": COLLECTOR_VERSION,
        "verified": verified,
        "cingsa": cingsa,
        "forecast": forecast,
        "forecast_source_updated": forecast_updated,
        "derived": derived,
        "reconciliation": recon,
        "model": model_block(model),
        "sources": [p.as_dict() for p in probes],
        "flags": sorted(set(flags)),
    }
    trueups = []
    for trueup_date in pending_trueups:
        if trueup_date == recon_date:
            continue
        actual_hdd = observed_hdd.get(trueup_date)
        if actual_hdd is None:
            continue
        block = reconcile(records, trueup_date, actual_hdd, model)
        trueups.append(block)
    if trueups:
        record["reconciliation_trueups"] = trueups
    record = merge_reconciliation_history(prior, record)
    if record["reconciliation"].get("unresolved"):
        record["flags"] = sorted(set(record["flags"] + ["balance_unresolved"]))
    else:
        record["flags"] = [f for f in record["flags"] if f != "balance_unresolved"]
    return without_stale_measurements(record)


# ------------------------------------------------------------------ self test

# A trimmed copy of the dashboard's real markup carrying the snapshot verified
# on 2026-08-03, which is the reading the build brief independently states. The
# fixture keeps the page's mixed formatting on purpose, one row broken across
# four lines and the rest inline, because a parser that only handles the tidy
# rows would pass a tidied fixture and fail the live page.
FIXTURE = """
<table><tr>
<td class="page_title"><h1>CINGSA Dashboard</h1></td>
<td class="date"><div>Last Updated:</div><span>08/03/2026 21:00</span></td>
</tr></table>
<table class="data_table">
<tr><th class="column_title">Injection (MCFpd)</th><th>&nbsp;</th>
<th class="column_title">Withdrawal (MCFpd)</th></tr>
<tr class="data_tabletr">
    <td class="row_item">Design Capacity</td>
    <td class="data_item">225,000</td>
    <td></td>
    <td class="data_item">215,000</td>
</tr>
<tr class="data_tabletr"><td class="row_item">Maximum Contracted Capacity</td><td class="data_item">225,000</td><td></td><td class="data_item">215,000</td></tr>
<tr class="data_tabletr"><td class="row_item">Facility Capacity</td><td class="data_item">206,320</td><td></td><td class="data_item">132,117</td></tr>
<tr class="data_tabletr"><td class="row_item">Physical Restrictions</td><td class="data_item">0</td><td></td><td class="data_item">0</td></tr>
<tr class="data_tabletr"><td class="row_item">Operating Capacity</td><td class="data_item">206,320</td><td></td><td class="data_item">132,117</td></tr>
<tr class="data_tabletr"><td class="row_item">Available Capacity</td><td class="data_item">171,428</td><td></td><td class="data_item">132,117</td></tr>
</table>
<table class="data_table">
<tr><th class="column_title">Storage Volume (Mcf)</th></tr>
<tr class="data_tabletr"><td class="row_item">Design Capacity</td><td class="data_item">13,000,000</td></tr>
<tr class="data_tabletr"><td class="row_item">Maximum Contracted Capacity</td><td class="data_item">13,000,000</td></tr>
<tr class="data_tabletr"><td class="row_item">Beginning Inventory</td><td class="data_item">6,388,680</td></tr>
<tr class="data_tabletr"><td class="row_item">Ending Inventory</td><td class="data_item">6,423,571</td></tr>
<tr class="data_tabletr"><td class="row_item">Available Inventory</td><td class="data_item">6,576,429</td></tr>
</table>
<div>Operational Notes</div><div>CINGSA will be performing required semiannual
shut-in field balance &amp; maintenance from 14 Sept. 2026 until 21 Sept. 2026.
No nominations will be accepted during this time.</div>
<div>NOTE TO USER: This data is provided informationally.</div>
"""


def self_test(model_path):
    """Hermetic gate. No network, no ledger, run before anything is written.

    Two halves. The model half proves the coefficients in config still produce
    the backtests they claim, so a refit that fat fingers a number goes red on
    the commit that made it. The parser half proves the dashboard reader still
    returns the snapshot the brief independently verified, and, just as
    important, that it goes red when the page moves under it. A gate that cannot
    fail certifies nothing.
    """
    model = load_model(model_path)
    failures = []

    def check(label, ok, detail=""):
        print(f"  {'PASS' if ok else 'FAIL'}  {label}{'  ' + detail if detail else ''}")
        if not ok:
            failures.append(label)

    print("model backtests, every figure recomputed from the committed record")
    hist, series = load_hdd_history(model)
    anchors = model.get("calibration_anchors", {})
    facts = backtest_facts(model, series)
    check("the HDD record is contiguous and complete",
          len(series) == hist["days"],
          f"{len(series)} days, {hist['start_date']} to {hist['end_date']}")

    for bt in model.get("backtests", []):
        bid = bt["id"]
        got = facts.get(bid)
        if got is None:
            check(f"backtest {bid} is one this code knows how to recompute",
                  False, "no recomputation defined")
            continue
        for key, want in sorted(bt.items()):
            if not key.startswith("expect_"):
                continue
            field = key[len("expect_"):]
            have = got.get(field)
            check(f"{bid}, {field.replace('_', ' ')} recomputes",
                  have == want, f"code gives {have}, config records {want}")
        anchor = bt.get("compare_to_anchor")
        if anchor:
            # Reported, not enforced. Once the model is fitted to observed
            # consumption these anchors are a different measurement, a planning
            # peak carrying margin against a prediction of expected demand, so
            # requiring them to agree would demand the fit reproduce a number it
            # is not trying to reproduce. Only an implausible gap is a fault,
            # which is what catches a broken fit.
            mine = got.get("bcf", got.get("mmcfd"))
            published = anchors[anchor]
            gap = abs(mine - published) / published * 100
            limit = bt.get("sanity_gap_pct", 40)
            check(f"{bid} stays within sanity of {anchor}", gap <= limit,
                  f"{mine} against published {published}, "
                  f"{gap:.0f} percent apart, sanity limit {limit}")

    print("one nomination day, more than one posting")
    good = {"verified": True, "collected_utc": "2026-08-05T15:47:47Z",
            "cingsa": {"source_timestamp": "2026-08-05T05:00:00",
                       "inventory_mcf": 6456905}}
    bad = {"verified": False, "collected_utc": "2026-08-05T15:47:14Z",
           "cingsa": {}}
    cases = [
        ("a first reading is written", None, True, "2026-08-05T05:00:00", "write"),
        ("a restated day supersedes", good, True, "2026-08-05T19:34:00", "revision"),
        ("the same posting again does nothing", good, True, "2026-08-05T05:00:00", "skip"),
        ("an older posting never wins", good, True, "2026-08-05T01:00:00", "skip"),
        ("a failed fetch never displaces a reading", good, False, None, "skip"),
        ("a good reading repairs an unverified day", bad, True, "2026-08-05T05:00:00", "repair"),
        ("two failures do not stack", bad, False, None, "refuse"),
    ]
    for label, prior, ok_, stamp, want in cases:
        got, _ = what_to_do(prior, ok_, stamp, {"inventory_mcf": 9})
        check(label, got == want, f"got {got}, expected {want}")

    # A stamp that moves while nothing measured does is not new information.
    # Without this a tighter schedule appends a duplicate line every run.
    same = dict(good["cingsa"], source_timestamp="2026-08-05T06:00:00")
    act, why = what_to_do(good, True, "2026-08-05T06:00:00", same)
    check("a bumped stamp with unchanged numbers writes nothing",
          act == "skip", f"{act}, {why}")
    moved = dict(same, inventory_mcf=6500814)
    act, _ = what_to_do(good, True, "2026-08-05T06:00:00", moved)
    check("a bumped stamp with a changed number still supersedes", act == "revision")
    # The bug this was written for, stated as the number it published.
    act, was = what_to_do(good, True, "2026-08-05T19:34:00")
    check("the August 5th restatement would now be captured",
          act == "revision" and was == "2026-08-05T05:00:00",
          f"{act}, superseding {was}")

    print("delayed reconciliation queue")
    delayed = [
        {"date": "2026-08-27", "verified": True,
         "cingsa": {"inventory_delta_mcf": 20_000},
         "forecast": [{"date": "2026-08-28", "hdd65": 8.0}]},
        {"date": "2026-08-28", "verified": True,
         "cingsa": {"inventory_delta_mcf": 30_000},
         "forecast": [], "reconciliation": {
             "date": "2026-08-27", "actual_hdd65": 7.0,
             "modeled_demand_mmcfd": demand(7.0, model),
             "storage_withdrawal_mmcfd": -20.0,
             "non_cingsa_supply_mmcfd": demand(7.0, model) + 20.0}},
        {"date": "2026-08-29", "verified": False,
         "cingsa": {"fetch_status": "failed"},
         "forecast": [], "reconciliation": {
             "date": "2026-08-28", "actual_hdd65": None,
             "modeled_demand_mmcfd": None,
             "storage_withdrawal_mmcfd": None,
             "non_cingsa_supply_mmcfd": None, "unresolved": True}},
    ]
    pending = unresolved_reconciliation_dates(delayed, "2026-08-29")
    check("a verified day whose one ACIS attempt failed stays queued",
          pending == ["2026-08-28"], str(pending))
    repaired_balance = reconcile(delayed, "2026-08-28", 10.0, model)
    check("a later observation resolves the queued mass balance",
          repaired_balance["non_cingsa_supply_mmcfd"] is not None,
          str(repaired_balance))
    carrier = merge_reconciliation_history(delayed[-1], {
        "date": "2026-08-29", "verified": False,
        "reconciliation": delayed[-1]["reconciliation"],
        "reconciliation_trueups": [repaired_balance],
    })
    check("an unverified current reading can still carry an older true-up",
          reconciliation_index([carrier])["2026-08-28"]
          ["non_cingsa_supply_mmcfd"] == repaired_balance["non_cingsa_supply_mmcfd"],
          str(reconciliation_index([carrier])))
    regressed = merge_reconciliation_history(carrier, {
        "date": "2026-08-29", "verified": True,
        "reconciliation": {"date": "2026-08-28", "actual_hdd65": None,
                           "non_cingsa_supply_mmcfd": None,
                           "unresolved": True},
    })
    check("a same-day source revision cannot erase a resolved true-up",
          regressed["reconciliation"]["non_cingsa_supply_mmcfd"]
          == repaired_balance["non_cingsa_supply_mmcfd"],
          str(regressed["reconciliation"]))

    stale = notes_quoting_figures(model)
    check("no backtest note quotes a figure a refit would falsify",
          not stale, ", ".join(stale) or "prose carries no numerals")
    planted = json.loads(json.dumps(model))
    planted["backtests"][0]["note"] = "The model returns 390 MMcf/d here."
    check("that rule can still go red",
          notes_quoting_figures(planted) == [
              f"{planted['backtests'][0]['id']}.note"])

    print("dashboard parser")
    parsed = parse_cingsa(FIXTURE)
    expected = {
        "inventory_mcf": 6423571,
        "inventory_delta_mcf": 34891,
        "inventory_pct_of_design": 49.4,
        "withdrawal_operating_mcfd": 132117,
        "withdrawal_restriction_mcfd": 0,
        "injection_operating_mcfd": 206320,
        "injection_in_progress_mcfd": 34892,
        "storage_design_mcf": 13000000,
    }
    for key, want in expected.items():
        check(f"parses {key}", parsed.get(key) == want,
              f"got {parsed.get(key)}, expected {want}")
    check("records no capacity identity warning when CINGSA's rows agree",
          parsed["capacity_identity_mismatches"] == [],
          str(parsed["capacity_identity_mismatches"]))

    # The live September 7th shape: labels, units and inventory are intact, but
    # CINGSA's published operating rows do not equal the arithmetic in its own
    # definitions. The storage reading must survive, and the source conflict
    # must remain machine visible without this collector choosing a winner.
    inconsistent = (FIXTURE
        .replace('<td class="data_item">206,320</td><td></td><td class="data_item">132,117</td></tr>\n'
                 '<tr class="data_tabletr"><td class="row_item">Physical Restrictions</td>'
                 '<td class="data_item">0</td><td></td><td class="data_item">0</td></tr>\n'
                 '<tr class="data_tabletr"><td class="row_item">Operating Capacity</td>'
                 '<td class="data_item">206,320</td><td></td><td class="data_item">132,117</td></tr>',
                 '<td class="data_item">206,320</td><td></td><td class="data_item">166,000</td></tr>\n'
                 '<tr class="data_tabletr"><td class="row_item">Physical Restrictions</td>'
                 '<td class="data_item">65,660</td><td></td><td class="data_item">0</td></tr>\n'
                 '<tr class="data_tabletr"><td class="row_item">Operating Capacity</td>'
                 '<td class="data_item">65,660</td><td></td><td class="data_item">150,000</td></tr>'))
    inconsistent_parsed = parse_cingsa(inconsistent)
    check("keeps a labeled inventory when CINGSA's capacity arithmetic conflicts",
          inconsistent_parsed["inventory_mcf"] == 6423571,
          str(inconsistent_parsed["inventory_mcf"]))
    check("preserves CINGSA's published operating capacities without correction",
          inconsistent_parsed["injection_operating_mcfd"] == 65660
          and inconsistent_parsed["withdrawal_operating_mcfd"] == 150000,
          str((inconsistent_parsed["injection_operating_mcfd"],
               inconsistent_parsed["withdrawal_operating_mcfd"])))
    check("flags both published capacity identity conflicts",
          [m["stream"] for m in inconsistent_parsed["capacity_identity_mismatches"]]
          == ["injection", "withdrawal"],
          str(inconsistent_parsed["capacity_identity_mismatches"]))

    # The specific trap. Design Capacity and Maximum Contracted Capacity each
    # appear in both tables, one a rate and one a volume. A parser that takes
    # the first match reads 13,000,000 Mcf as an injection rate, or 225,000
    # Mcf/d as the storage design volume. Both directions are checked.
    check("keeps the two Design Capacity rows apart",
          parsed["injection_design_mcfd"] == 225000
          and parsed["storage_design_mcf"] == 13000000,
          f"injection {parsed['injection_design_mcfd']} Mcf/d, "
          f"storage {parsed['storage_design_mcf']} Mcf")
    check("reads the Alaska stamp",
          parsed["source_timestamp"] == "2026-08-03T21:00:00",
          parsed["source_timestamp"])
    check("keeps the operational note and drops the boilerplate",
          "semiannual shut-in" in parsed["operational_note"]
          and "NOTE TO USER" not in parsed["operational_note"],
          parsed["operational_note"][:60])

    print("the gate can still go red")
    broken = [
        ("missing row",
         FIXTURE.replace(
             '<tr class="data_tabletr"><td class="row_item">Ending Inventory</td>'
             '<td class="data_item">6,423,571</td></tr>', "")),
        ("missing stamp", FIXTURE.replace("Last Updated:", "Refreshed")),
        ("missing storage heading", FIXTURE.replace("Storage Volume (Mcf)", "Volumes")),
        # A unit change is the one mutation where every structural check still
        # passes and every number is wrong by a factor of a thousand.
        ("storage restated in MMcf, which parses but means something else",
         FIXTURE.replace("13,000,000", "13,000").replace("6,423,571", "6,424")
                .replace("6,388,680", "6,389")),
        ("deliverability restated in MMcf/d",
         FIXTURE.replace("132,117", "132").replace("206,320", "206")),
    ]
    for label, mutated in broken:
        try:
            parse_cingsa(mutated)
            check(f"rejects a layout change, {label}", False, "parsed anyway")
        except ValueError:
            check(f"rejects a layout change, {label}", True)

    partial = parse_cingsa(FIXTURE.replace('>171,428</td>', '>0]</td>'))
    check("a malformed capacity never discards independent inventory",
          partial["inventory_mcf"] == 6423571 and partial["data_status"] == "partial")
    check("invalid capacity and dependent injection remain unavailable",
          partial["injection_available_mcfd"] is None
          and partial["injection_in_progress_mcfd"] is None
          and partial["withdrawal_available_mcfd"] == 132117
          and partial["field_errors"]["injection_available_mcfd"]["raw_value"] == "0]")

    print("forecast guards")
    celsius = json.dumps({"properties": {"periods": [
        {"startTime": "2026-08-05T06:00:00-08:00", "temperature": 14,
         "temperatureUnit": "C"}]}})
    try:
        parse_forecast(celsius, model)
        check("rejects a units switch on the forecast", False, "parsed anyway")
    except ValueError:
        check("rejects a units switch on the forecast", True)

    partial = json.dumps({"properties": {"periods": [
        {"startTime": f"2026-08-05T{h:02d}:00:00-08:00", "temperature": 50,
         "temperatureUnit": "F"} for h in range(4)]}})
    try:
        parse_forecast(partial, model)
        check("drops a partial forecast day", False, "kept it")
    except ValueError:
        check("drops a partial forecast day", True)

    full = json.dumps({"properties": {"periods": [
        {"startTime": f"2026-08-05T{h:02d}:00:00-08:00", "temperature": 45,
         "temperatureUnit": "F"} for h in range(24)]}})
    days, _ = parse_forecast(full, model)
    check("a full day models demand from its own mean",
          days[0]["hdd65"] == 20.0 and days[0]["modeled_demand_mmcfd"] == demand(20.0, model),
          f"HDD {days[0]['hdd65']} gives {days[0]['modeled_demand_mmcfd']} MMcf/d")

    print()
    if failures:
        print(f"self-test FAILED, {len(failures)} check(s) red")
        return 1
    print("self-test clean")
    return 0


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser(description="Cook Inlet Gas Watch daily collector")
    ap.add_argument("--ledger", default=LEDGER,
                    help="JSONL to append to, default ledger/gaswatch.jsonl")
    ap.add_argument("--model", default=MODEL_CONFIG,
                    help="model coefficients, default config/gaswatch_model.json")
    ap.add_argument("--dry-run", action="store_true",
                    help="fetch and print the record, write nothing")
    ap.add_argument("--self-test", action="store_true",
                    help="hermetic model and parser checks, no network")
    ap.add_argument("--snapshot-dir", help="save the fetched source and provenance")
    args = ap.parse_args()

    if args.self_test:
        return self_test(args.model)

    model = load_model(args.model)
    records = read_ledger(args.ledger)
    now = now_utc()
    ak_today = now.astimezone(alaska_tz()).strftime("%Y-%m-%d")

    for recovered in recover_calendar_days(records, now):
        if not args.dry_run:
            append_record(args.ledger, recovered)
        records.append(recovered)
        print(f"{recovered['date']}: recorded unavailable storage, no value inferred.")

    date, cingsa, verified, stale, flags, probes = build_record(
        model, records, now, ak_today, args.snapshot_dir)
    paused = maintenance_pause(cingsa, flags, ak_today)
    # A page that loads and parses but has not moved is CINGSA not posting, not a
    # broken collector. A failed fetch or parse keeps its own failure status.
    quiet = stale and cingsa.get("fetch_status") == "ok"
    partial_status = 5 if verified and cingsa.get("field_errors") else 0
    if cingsa.get("field_errors"):
        print("CINGSA fields unavailable: " + ", ".join(cingsa["field_errors"]),
              file=sys.stderr)
    if stale:
        print(f"CINGSA source unchanged since {cingsa['source_timestamp']} Alaska, "
              f"{cingsa['source_age_hours']} hours old.")
    if paused:
        flags.append("announced_maintenance_window")
        print("Source stale during announced shut-in maintenance; storage remains "
              "UNVERIFIED. Collection continues and the end-date guard stays active.")

    # Idempotency, before the remaining fetches so a retry costs one request.
    # A verified record for the day is final and a second run does nothing. An
    # unverified one may be repaired exactly once, by a later run that actually
    # got the number, because a transient CDN failure at 23:20 must not cost the
    # day permanently. Nothing already written is ever rewritten or reordered.
    prior = standing(records, date)
    action, detail = what_to_do(prior, verified,
                                cingsa.get("source_timestamp"), cingsa)
    pending_trueups = unresolved_reconciliation_dates(records, date)
    if action == "skip" and not pending_trueups:
        print(f"{date} needs nothing, {detail}.")
        return partial_status
    if action == "refuse" and not pending_trueups:
        print(f"{date} already has an unverified record and this attempt "
              f"also failed. Not stacking a second failure.")
        for probe in probes:
            if probe.status != "ok":
                print(f"  {probe.name}, {probe.status}, {probe.error}")
        return 4 if paused else (6 if quiet else 3)

    record = finish_record(date, cingsa, verified, flags, probes, model,
                           records, now, prior)
    before = reconciliation_index(records)
    after = reconciliation_index([record])
    resolved_trueups = [
        day for day in pending_trueups
        if reconciliation_quality(after.get(day)) > reconciliation_quality(before.get(day))
    ]
    if action in ("skip", "refuse"):
        if not resolved_trueups:
            if action == "skip":
                print(f"{date} needs nothing, {detail}; unresolved balance "
                      f"dates are still awaiting observed weather.")
                return partial_status
            print(f"{date} already has an unverified record and this attempt "
                  f"also failed. No older balance became resolvable.")
            for probe in probes:
                if probe.status != "ok":
                    print(f"  {probe.name}, {probe.status}, {probe.error}")
            return 4 if paused else (6 if quiet else 3)
        action = "trueup"
        detail = resolved_trueups

    if action == "repair":
        record["supersedes_unverified"] = detail
    elif action == "revision":
        # CINGSA restated the day. Both postings stay in the file, and the
        # record says which one it replaces so the change is auditable.
        record["supersedes_posting"] = detail
        prior_inv = (prior.get("cingsa") or {}).get("inventory_mcf")
        print(f"{date} was restated by CINGSA, posting {detail} to "
              f"{cingsa.get('source_timestamp')}, inventory {prior_inv} to "
              f"{cingsa.get('inventory_mcf')}.")
    elif action == "trueup":
        record["reconciles_dates"] = detail
        print("Recovered observed weather or balance data for " + ", ".join(detail) + ".")
    elif action == "refresh":
        record["supersedes_unverified"] = prior.get("collected_utc")

    if args.dry_run:
        print(json.dumps(record, indent=2))
        return partial_status if verified else (4 if paused else (6 if quiet else 2))

    append_record(args.ledger, record)

    cin, der = record["cingsa"], record["derived"]
    print(f"{record['date']}  {'verified' if verified else 'UNVERIFIED'}")
    if verified:
        withdrawal = cin.get("withdrawal_operating_mcfd")
        capacity = (f"{withdrawal / 1000:.0f} MMcf/d" if withdrawal is not None
                    else "unavailable")
        print(f"  CINGSA {cin['source_timestamp']} "
              f"({cin.get('source_age_hours')}h old)  "
              f"{cin['inventory_mcf'] / 1e6:.2f} Bcf "
              f"({cin['inventory_pct_of_design']} percent of design)  "
              f"withdrawal capacity "
              f"{capacity}")
    else:
        print(f"  CINGSA storage unavailable; fetch {cin.get('fetch_status')}"
              + (f", {cin['error']}" if cin.get('error') else ""))
    if der["peak_forecast_date"]:
        print(f"  peak {der['peak_forecast_date']} HDD "
              f"{der['peak_forecast_hdd']} gives "
              f"{der['peak_modeled_demand_mmcfd']} MMcf/d modeled")
    rec = record["reconciliation"]
    if rec["non_cingsa_supply_mmcfd"] is not None:
        print(f"  {rec['date']} balance, demand "
              f"{rec['modeled_demand_mmcfd']} less storage "
              f"{rec['storage_withdrawal_mmcfd']} gives non CINGSA supply "
              f"{rec['non_cingsa_supply_mmcfd']} MMcf/d")
    if resolved_trueups:
        print(f"  recovered weather or balance for {len(resolved_trueups)} "
              f"{'day' if len(resolved_trueups) == 1 else 'days'}: "
              + ", ".join(resolved_trueups))
    print(f"  flags {', '.join(record['flags']) or 'none'}")

    if not verified:
        print("  record written UNVERIFIED. No number was carried forward.",
              file=sys.stderr)
        return 4 if paused else (6 if quiet else 2)
    return partial_status


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.exit(1)

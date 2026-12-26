#!/usr/bin/env python3
"""What tonight's run cost, where the money went, and how much of it was review.

WHY THIS EXISTS
---------------
The owner, December 7th, 2026: "cost per task is like the most important thing for you and your
system to keep that as low as possible. while keeping output uh, quality high." And December 10th:
"You can spend no more than like ten percent of runs on review." The December 16th run cost $505 and
no run of this routine recorded its own cost, so nothing could say which phase spent it or whether
review stayed under its cap. This is the meter the Alaska film routine has run since 2026-09-30
(alaska-ai-weekly scripts/run_cost.py), ported with the same price table and the same method.

Claude Code keeps the numbers. The session transcript holds one entry per API call with the model and
token usage, and every subagent writes its own transcript beside it. This script prices every call
and splits the run by phase, by agent and by model. It never estimates. Calls Claude Code makes
outside the transcripts (compaction, permission checks, WebFetch summaries) are not in them, so the
session total read afterwards with get_session is the final word, and the line says so.

A METER NEVER STOPS A RUN. Every command exits 0. A missing transcript prints a line and writes
nothing.

USAGE
-----
  python3 scripts/run_cost.py phase 4.6        # at the start of each PHASE (0 starts a new run)
  python3 scripts/run_cost.py report --run-id 2026-12-17
      writes runs/<run-id>/cost.json and out/cost_line.txt and prints the line
  python3 scripts/run_cost.py review-room [--for flow|pixel|caption|film] [--run-dir out/<date>]
      before any review round outside director_room.py: "AT CAP" means ship the best version now.
      Every round but the deck's flow critic stops DECK_REVIEW_RESERVE under the cap until
      out/<date>/flow_review.json exists. Always exits 0.
  python3 scripts/run_cost.py --self-test

PRICES
------
Dollars per million tokens, the film repo's table, which its self-test holds to the CLI's own dollar
figures to the cent (Opus 5.5, Sonnet 5, Haiku 4.5).
"""
import argparse
import datetime as dt
import glob
import json
import os
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PHASES_REL = "out/cost_phases.jsonl"
LINE_REL = "out/cost_line.txt"
STALE_S = 18 * 3600  # a mark this much older than the newest belongs to an earlier run

# The owner, December 10th, 2026: "You can spend no more than like ten percent of runs on review."
# Review is every agent whose job is to judge work another agent made. The fact-checker is counted
# on its own line: it checks claims, it does not grade the craft.
REVIEW_AGENTS = {"video-judge", "pixel-critic", "naive-viewer", "critic-swipe", "critic-craft",
                 "caption-critic", "flow-critic", "room-moderator", "scorer"}
REVIEW_CAP = 0.10
# Below this much spend a share says little: the first look of the first film is always read.
REVIEW_FLOOR_USD = 10.0
# THE DECK'S OWN REVIEW IS RESERVED INSIDE THE CAP (2026-12-24, weekly pass). On No.141, No.142 and
# No.143 (December 22nd to 24th) every other review spent the ten percent first, video judges above all
# ($14.23 of No.143's $23.27), so the deck's flow critic, the one reader that grades the art across
# frames, was skipped AT CAP on all three and the week's digest counted no art cause at all. Until the
# deck's flow review is written (out/<date>/flow_review.json), every other review round ("film",
# "pixel", "caption", anything not named "flow") stops this much under the cap, so the flow critic
# always finds room. The cap itself never moves: nothing here lets review pass ten percent.
DECK_REVIEW_RESERVE = 0.03
DECK_ROLES = ("flow",)

# model id prefix: (input, cache write 5m, cache write 1h, cache read, output), $/MTok
PRICES = {
    "claude-opus-5-5": (4.0, 5.0, 8.0, 0.20, 20.0),
    "claude-opus-5": (5.0, 6.25, 10.0, 0.50, 25.0),
    "claude-sonnet-5-5": (2.0, 2.5, 4.0, 0.20, 10.0),
    "claude-sonnet-5": (2.0, 2.5, 4.0, 0.20, 10.0),
    "claude-haiku-4-5": (1.0, 1.25, 2.0, 0.10, 5.0),
}
WEB_SEARCH_USD = 0.01  # $10 per 1,000 searches


def price_row(model):
    for prefix in sorted(PRICES, key=len, reverse=True):
        if (model or "").startswith(prefix):
            return PRICES[prefix]
    return None


def utc(ts):
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp()


def call_usage(entry):
    """Token counts for one assistant entry, with the cache write split by lifetime."""
    u = entry["message"]["usage"]
    split = u.get("cache_creation") or {}
    w1h = int(split.get("ephemeral_1h_input_tokens") or 0)
    w5m = int(split.get("ephemeral_5m_input_tokens") or 0)
    total_w = int(u.get("cache_creation_input_tokens") or 0)
    if w1h + w5m != total_w:  # an older CLI that does not split: bill as 5m, flagged
        w5m, w1h = total_w - w1h, w1h
    return {
        "input": int(u.get("input_tokens") or 0),
        "write_5m": w5m,
        "write_1h": w1h,
        "read": int(u.get("cache_read_input_tokens") or 0),
        "output": int(u.get("output_tokens") or 0),
        "thinking": int((u.get("output_tokens_details") or {}).get("thinking_tokens") or 0),
        "web_search": int((u.get("server_tool_use") or {}).get("web_search_requests") or 0),
    }


def usd(model, t):
    row = price_row(model)
    if row is None:
        return None
    pi, p5, p1, pr, po = row
    return (t["input"] * pi + t["write_5m"] * p5 + t["write_1h"] * p1 + t["read"] * pr
            + t["output"] * po) / 1e6 + t["web_search"] * WEB_SEARCH_USD


def read_calls(path, agent):
    """One record per API call. A response is written once per content block, all with the
    same message id, so the entry with the most output tokens stands for the call."""
    calls, compactions, cost_state = {}, [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            kind = e.get("type")
            if kind == "cost-state":
                cost_state = e
            elif kind == "system" and e.get("subtype") == "compact_boundary":
                meta = e.get("compactMetadata") or {}
                compactions.append({"at": e.get("timestamp"), "pre_tokens": meta.get("preTokens"),
                                    "post_tokens": meta.get("postTokens"),
                                    "trigger": meta.get("trigger")})
            elif kind == "assistant" and isinstance(e.get("message"), dict) \
                    and e["message"].get("usage") and e.get("timestamp") \
                    and e["message"].get("model") != "<synthetic>":
                key = e["message"].get("id") or e.get("requestId") or e.get("uuid")
                t = call_usage(e)
                if key in calls and calls[key]["tokens"]["output"] >= t["output"]:
                    continue
                calls[key] = {"t": utc(e["timestamp"]), "model": e["message"].get("model"),
                              "tokens": t, "agent": agent}
    return list(calls.values()), compactions, cost_state


IMAGE_TOKENS_EST = 1600  # a full-size still after the API's downscale, roughly


def tool_weights(path):
    """The tool results that filled an agent's context, heaviest first (December 17th: the night's
    cost record said where the money went by agent, not by what each agent read, so the biggest
    lane, $70 of producers, could not be taken apart the next morning)."""
    uses, results = {}, []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            content = (e.get("message") or {}).get("content")
            if not isinstance(content, list):
                continue
            for b in content:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "tool_use":
                    inp = b.get("input") or {}
                    what = inp.get("command") or inp.get("file_path") or inp.get("pattern") \
                        or inp.get("description") or ""
                    uses[b.get("id")] = (b.get("name") or "?", " ".join(str(what).split())[:120])
                elif b.get("type") == "tool_result":
                    body = b.get("content")
                    parts = body if isinstance(body, list) else [{"type": "text", "text": body or ""}]
                    chars = sum(len(str(x.get("text") or "")) for x in parts if isinstance(x, dict))
                    images = sum(1 for x in parts if isinstance(x, dict) and x.get("type") == "image")
                    tool, what = uses.get(b.get("tool_use_id"), ("?", ""))
                    results.append({"tool": tool, "input": what, "chars": chars, "images": images,
                                    "est_tokens": chars // 4 + images * IMAGE_TOKENS_EST})
    results.sort(key=lambda r: -r["est_tokens"])
    return results


def spawn_rows(transcript, limit=15):
    """The costliest single agents of the night, each with what it read most of. Never raises."""
    rows = []
    try:
        sub_dir = transcript.with_suffix("") / "subagents"
        for path in sorted(sub_dir.glob("agent-*.jsonl")) if sub_dir.is_dir() else []:
            meta = {}
            try:
                meta = json.loads(path.with_suffix(".meta.json").read_text())
            except (OSError, ValueError):
                pass
            calls, _, _ = read_calls(path, meta.get("agentType") or "subagent")
            if not calls:
                continue
            cost = sum(usd(c["model"], c["tokens"]) or 0.0 for c in calls)
            ctx = [c["tokens"]["input"] + c["tokens"]["read"] + c["tokens"]["write_5m"]
                   + c["tokens"]["write_1h"] for c in calls]
            weights = tool_weights(path)
            rows.append({
                "agent": meta.get("agentType") or "subagent",
                "description": str(meta.get("description") or "")[:100],
                "calls": len(calls), "usd": round(cost, 2),
                "peak_context": max(ctx), "output": sum(c["tokens"]["output"] for c in calls),
                "images_read": sum(w["images"] for w in weights),
                "tool_result_est_tokens": sum(w["est_tokens"] for w in weights),
                "heaviest": weights[:4],
            })
    except Exception as exc:  # a meter never stops a run
        return [{"error": f"{type(exc).__name__}: {exc}"}]
    rows.sort(key=lambda r: -r["usd"])
    return rows[:limit]


def find_transcript(session_id=None):
    sid = session_id or os.environ.get("CLAUDE_CODE_SESSION_ID")
    root = Path.home() / ".claude" / "projects"
    if sid:
        hits = glob.glob(str(root / "*" / f"{sid}.jsonl"))
        if hits:
            return Path(max(hits, key=os.path.getmtime))
    hits = glob.glob(str(root / "*" / "*.jsonl"))
    return Path(max(hits, key=os.path.getmtime)) if hits else None


def load_session(transcript):
    """Main loop plus every subagent the session spawned."""
    calls, compactions, cost_state = read_calls(transcript, "main")
    sub_dir = transcript.with_suffix("") / "subagents"
    spawns = defaultdict(int)
    for path in sorted(sub_dir.glob("agent-*.jsonl")) if sub_dir.is_dir() else []:
        agent = "subagent"
        meta = path.with_suffix(".meta.json")
        try:
            agent = json.loads(meta.read_text()).get("agentType") or agent
        except (OSError, ValueError):
            pass
        spawns[agent] += 1
        sub_calls, _, _ = read_calls(path, agent)
        calls += sub_calls
    return calls, compactions, cost_state, dict(spawns)


def read_phases(root):
    path = root / PHASES_REL
    marks = []
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                marks.append(json.loads(line))
            except ValueError:
                pass
    return sorted(marks, key=lambda m: m["t"])


def mark_phase(name, root=REPO, now=None):
    path = root / PHASES_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    now = now if now is not None else dt.datetime.now(dt.timezone.utc).timestamp()
    marks = [m for m in read_phases(root) if now - m["t"] < STALE_S]
    if str(name) in ("0", "wake"):
        marks = []  # PHASE 0 starts a run
    marks.append({"phase": str(name), "t": now,
                  "at": dt.datetime.fromtimestamp(now, dt.timezone.utc).isoformat(timespec="seconds")})
    path.write_text("".join(json.dumps(m) + "\n" for m in marks))
    return marks


def summarise(calls, compactions, cost_state, spawns, marks):
    by_model, by_phase, by_agent = {}, {}, {}
    unknown = set()
    fields = ("input", "write_5m", "write_1h", "read", "output", "thinking", "web_search")
    for c in sorted(calls, key=lambda c: c["t"]):
        phase = "before first phase"
        for m in marks:
            if m["t"] <= c["t"]:
                phase = m["phase"]
        cost = usd(c["model"], c["tokens"])
        if cost is None:
            unknown.add(c["model"])
            cost = 0.0
        for table, key in ((by_model, c["model"]), (by_phase, phase), (by_agent, c["agent"])):
            row = table.setdefault(key, {"calls": 0, "usd": 0.0, **{f: 0 for f in fields}})
            row["calls"] += 1
            row["usd"] += cost
            for f in fields:
                row[f] += c["tokens"][f]
    main = [c for c in calls if c["agent"] == "main"]
    ctx = [c["tokens"]["input"] + c["tokens"]["read"] + c["tokens"]["write_5m"]
           + c["tokens"]["write_1h"] for c in main]
    computed = sum(r["usd"] for r in by_model.values())
    cli_total = cost_state.get("totalCostUSD") if cost_state else None
    overpriced = []
    for model, cli in ((cost_state or {}).get("modelUsage") or {}).items():
        mine = by_model.get(model, {}).get("usd", 0.0)
        if mine - cli.get("costUSD", 0.0) > max(0.5, 0.01 * cli.get("costUSD", 0.0)):
            overpriced.append(model)
    for table in (by_model, by_phase, by_agent):
        for row in table.values():
            row["usd"] = round(row["usd"], 2)
    for agent, n in spawns.items():
        by_agent.setdefault(agent, {"calls": 0, "usd": 0.0})["spawns"] = n
    review = round(sum(r["usd"] for a, r in by_agent.items() if a in REVIEW_AGENTS), 2)
    fact = round(by_agent.get("fact-checker", {}).get("usd", 0.0), 2)
    return {
        "transcript_usd": round(computed, 2),
        "cli_total_usd": round(cli_total, 2) if cli_total is not None else None,
        "outside_transcripts_usd": round(cli_total - computed, 2) if cli_total is not None else None,
        "price_rows_to_check": sorted(overpriced),
        "unpriced_models": sorted(m for m in unknown if m),
        "calls": len(calls),
        "review_usd": review,
        "review_share": round(review / computed, 3) if computed else 0.0,
        "review_cap": REVIEW_CAP,
        "fact_check_usd": fact,
        "main_context": {"peak": max(ctx) if ctx else 0,
                         "mean": round(sum(ctx) / len(ctx)) if ctx else 0,
                         "compactions": compactions},
        "by_phase": by_phase, "by_agent": by_agent, "by_model": by_model,
        "phase_marks": marks,
    }


def money(x):
    return f"${x:,.2f}"


def cost_line(report):
    """A few sentences for the email. No colons or semicolons, the email's copy gate reads it."""
    main = report["by_agent"].get("main", {}).get("usd", 0.0)
    subs = round(sum(r["usd"] for a, r in report["by_agent"].items() if a != "main"), 2)
    phases = sorted(((r["usd"], p) for p, r in report["by_phase"].items()), reverse=True)[:3]
    ctx = report["main_context"]
    n = len(ctx["compactions"])
    if report["cli_total_usd"] is not None:
        parts = [f"This session cost {money(report['cli_total_usd'])} by Claude Code's own count. "
                 f"The transcripts account for {money(report['transcript_usd'])}, "
                 f"{money(main)} in the main loop and {money(subs)} in subagents."]
    else:
        parts = [f"The calls in this run's transcripts cost {money(report['transcript_usd'])} up to "
                 f"this report, {money(main)} in the main loop and {money(subs)} in subagents. "
                 "Claude Code's own compaction and permission calls are not in them and are "
                 "counted in the session total."]
    if phases:
        parts.append("Costliest phases were " + ", ".join(
            f"{'phase ' + p if p[:1].isdigit() else p} at {money(u)}" for u, p in phases) + ".")
    parts.append(f"The main context peaked at {ctx['peak'] // 1000}K tokens with "
                 f"{n} compaction{'s' if n != 1 else ''}.")
    share = report.get("review_share", 0.0)
    parts.append(f"Review agents took {money(report.get('review_usd', 0.0))}, {round(share * 100)} percent "
                 f"of the transcripts, against the owner's cap of {round(REVIEW_CAP * 100)} percent"
                 + (", OVER THE CAP." if share > REVIEW_CAP else ".")
                 + f" Fact checks took {money(report.get('fact_check_usd', 0.0))}.")
    if report["price_rows_to_check"] or report["unpriced_models"]:
        parts.append("A price row needs checking for " + ", ".join(
            report["price_rows_to_check"] + report["unpriced_models"]) + ".")
    return " ".join(parts)


def flow_review_owed(run_dir=None):
    """True while the deck's flow review is not written. Without a run directory the reserve holds
    (the tighter reading), so a caller that can't say which run it is never spends the deck's room."""
    if not run_dir:
        return True
    return not (Path(run_dir) / "flow_review.json").exists()


def latest_run_dir(root=None):
    """The newest out/<YYYY-MM-DD>/ that holds a run_state.json: tonight's run, for a review-room call
    that gave no --run-dir (No.144, 2026-12-25: the bare call kept the deck's reserve after
    flow_review.json was written). None when there is no such folder, so the reserve still holds."""
    out = Path(root or REPO) / "out"
    dated = sorted(d for d in out.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]")
                   if (d / "run_state.json").is_file()) if out.is_dir() else []
    return dated[-1] if dated else None


def review_limit(role=None, run_dir=None):
    """The share at which a review round of this role is AT CAP: the owner's ten percent for the deck's
    flow critic, and ten percent less the deck's reserve for every other round while that review is owed.
    Never above REVIEW_CAP."""
    if (role or "").lower() in DECK_ROLES or not flow_review_owed(run_dir):
        return REVIEW_CAP
    return round(REVIEW_CAP - DECK_REVIEW_RESERVE, 4)


def review_now(transcript=None, role=None, run_dir=None):
    """The review share of what this run has spent so far, for the loops that decide whether another
    review round fits under the owner's ten percent. None when no transcript can be read.
    RUN_COST_REVIEW_SHARE overrides it, for tests. `role` and `run_dir` apply the deck's reserve
    (DECK_REVIEW_RESERVE): `limit` is the share this round stops at."""
    limit = review_limit(role, run_dir)
    forced = os.environ.get("RUN_COST_REVIEW_SHARE")
    if forced:
        share = float(forced)
        return {"review_usd": None, "total_usd": None, "share": share, "cap": REVIEW_CAP,
                "limit": limit, "at_cap": share >= limit}
    transcript = Path(transcript) if transcript else find_transcript()
    if not transcript or not transcript.exists():
        return None
    calls, _, _, _ = load_session(transcript)
    total = review = 0.0
    for c in calls:
        cost = usd(c["model"], c["tokens"]) or 0.0
        total += cost
        if c["agent"] in REVIEW_AGENTS:
            review += cost
    share = review / total if total else 0.0
    return {"review_usd": round(review, 2), "total_usd": round(total, 2), "share": round(share, 3),
            "cap": REVIEW_CAP, "limit": limit,
            "at_cap": total >= REVIEW_FLOOR_USD and share >= limit}


def review_room_line(r):
    if r is None:
        return "review room: no transcript to read, so the loop goes on as written."
    pct = round(r["share"] * 100, 1)
    held = r.get("limit", REVIEW_CAP) < REVIEW_CAP
    if r["at_cap"]:
        if held and r["share"] < REVIEW_CAP:
            return (f"review room: AT CAP. Review is {pct} percent of the run so far, and the last "
                    f"{round(DECK_REVIEW_RESERVE * 100)} points under the owner's ten percent are held for the "
                    "deck's flow critic until out/<date>/flow_review.json is written. Ship the best version you "
                    "have now. Do not start another review round.")
        return (f"review room: AT CAP. Review is {pct} percent of the run so far, at the owner's ten percent. "
                "Ship the best version you have now. Do not start another review round.")
    return (f"review room: open. Review is {pct} percent of the run so far, under the owner's ten percent"
            + (f" (this round stops at {round(r['limit'] * 100)}, the rest is the deck flow critic's)." if held
               else "."))


def report(run_id, root=REPO, transcript=None, out=None):
    transcript = Path(transcript) if transcript else find_transcript()
    if not transcript or not transcript.exists():
        print("run_cost: no session transcript found under ~/.claude/projects, nothing written")
        return None
    calls, compactions, cost_state, spawns = load_session(transcript)
    rep = summarise(calls, compactions, cost_state, spawns, read_phases(root))
    remote = os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID", "")
    rep.update({"run_id": run_id, "session": transcript.stem,
                "remote_session": ("session_" + remote.split("_", 1)[1]) if "_" in remote else None,
                "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
    rep["spawns_costliest"] = spawn_rows(transcript)
    try:
        rep["main_heaviest_results"] = tool_weights(transcript)[:10]
    except Exception as exc:  # a meter never stops a run
        rep["main_heaviest_results"] = [{"error": f"{type(exc).__name__}: {exc}"}]
    rep["line"] = cost_line(rep)
    out = Path(out) if out else root / "runs" / run_id / "cost.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=1) + "\n")
    (root / LINE_REL).parent.mkdir(parents=True, exist_ok=True)
    (root / LINE_REL).write_text(rep["line"] + "\n")
    print(rep["line"])
    print("wrote", out)
    return rep


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sess = root / "proj" / "s1.jsonl"
        (root / "proj" / "s1" / "subagents").mkdir(parents=True)

        def call(mid, ts, model, inp, w5, w1, rd, out):
            usage = {"input_tokens": inp, "cache_creation_input_tokens": w5 + w1,
                     "cache_read_input_tokens": rd, "output_tokens": out,
                     "cache_creation": {"ephemeral_5m_input_tokens": w5, "ephemeral_1h_input_tokens": w1}}
            iso = dt.datetime.fromtimestamp(ts, dt.timezone.utc).isoformat().replace("+00:00", "Z")
            return json.dumps({"type": "assistant", "timestamp": iso,
                               "message": {"id": mid, "model": model, "usage": usage}}) + "\n"

        # m1 = 1M 1h write at $8 + 0.1M output at $20 = $10.00, written twice, counted once
        # m2 = 2M reads at $0.20 = $0.40. Judge j1 = 1M 5m write at $5 = $5.00.
        # Fact-checker f1 = 1M input at $4 = $4.00. Total $19.40, review share 5/19.4 = 25.8%.
        main = (call("m1", 1100, "claude-opus-5-5", 0, 0, 1_000_000, 0, 50)
                + call("m1", 1100, "claude-opus-5-5", 0, 0, 1_000_000, 0, 100_000)
                + call("m2", 1300, "claude-opus-5-5", 0, 0, 0, 2_000_000, 0))
        state = {"type": "cost-state", "totalCostUSD": 19.40, "modelUsage": {
            "claude-opus-5-5": {"costUSD": 19.40}}}
        sess.write_text(main + json.dumps(state) + "\n")
        subs = root / "proj" / "s1" / "subagents"
        use = json.dumps({"type": "assistant", "message": {"content": [
            {"type": "tool_use", "id": "t1", "name": "Read", "input": {"file_path": "/w/stills/f0001.png"}}]}})
        res = json.dumps({"type": "user", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t1", "content": [{"type": "image", "source": {}},
                                                                     {"type": "text", "text": "x" * 400}]}]}})
        (subs / "agent-a1.jsonl").write_text(call("j1", 1250, "claude-opus-5-5", 0, 1_000_000, 0, 0, 0)
                                             + use + "\n" + res + "\n")
        (subs / "agent-a1.meta.json").write_text(json.dumps({"agentType": "video-judge"}))
        (subs / "agent-a2.jsonl").write_text(call("f1", 1260, "claude-opus-5-5", 1_000_000, 0, 0, 0, 0))
        (subs / "agent-a2.meta.json").write_text(json.dumps({"agentType": "fact-checker"}))
        mark_phase("0", root, now=1000)
        mark_phase("5", root, now=1200)
        rep = report("2026-01-01", root, transcript=sess, out=root / "cost.json")
        checks = [
            (rep["calls"] == 4, "a response written as two blocks counts as one call"),
            (rep["transcript_usd"] == 19.4 and rep["outside_transcripts_usd"] == 0.0
             and not rep["price_rows_to_check"], "the priced calls add up to the CLI total"),
            (rep["by_phase"]["0"]["usd"] == 10.0, "a call lands in the phase marked before it"),
            (rep["by_phase"]["5"]["usd"] == 9.4, "later calls land in the later phase"),
            (rep["review_usd"] == 5.0 and rep["fact_check_usd"] == 4.0,
             "judges count as review and the fact-checker on its own line"),
            (rep["review_share"] == 0.258 and "OVER THE CAP" in rep["line"],
             "review above ten percent is called out"),
            (rep["by_agent"]["video-judge"]["spawns"] == 1, "a subagent is named by its type"),
            (rep["spawns_costliest"][0]["agent"] == "video-judge"
             and rep["spawns_costliest"][0]["usd"] == 5.0
             and rep["spawns_costliest"][0]["heaviest"][0] == {"tool": "Read", "input": "/w/stills/f0001.png",
                                                               "chars": 400, "images": 1,
                                                               "est_tokens": 100 + IMAGE_TOKENS_EST},
             "each costly agent lists what it read most of"),
            (":" not in rep["line"] and ";" not in rep["line"], "the line has no colon or semicolon"),
        ]
        checks.append((len(mark_phase("0", root, now=2000)) == 1, "PHASE 0 starts the marks over"))
        checks.append((len(mark_phase("1", root, now=2000 + STALE_S + 5)) == 1,
                       "a mark from an earlier run is dropped"))
        now = review_now(sess)
        checks.append((now["share"] == 0.258 and now["at_cap"] and "AT CAP" in review_room_line(now),
                       "review-room reads the share so far and says ship the best version"))
        checks.append((review_now(root / "missing.jsonl") is None and "goes on" in review_room_line(None),
                       "no transcript leaves the loop as written"))
        os.environ["RUN_COST_REVIEW_SHARE"] = "0.04"
        checks.append((not review_now()["at_cap"], "a share under ten percent leaves room"))
        # The deck's reserve (2026-12-24): No.143 reached the cap with video judges before any flow critic.
        rd = root / "out" / "2026-01-01"
        rd.mkdir(parents=True)
        os.environ["RUN_COST_REVIEW_SHARE"] = "0.08"
        checks.append((review_now(role="film", run_dir=rd)["at_cap"]
                       and "held for the deck's flow critic" in review_room_line(review_now(role="film", run_dir=rd)),
                       "a film round at 8 percent stops while the deck's flow review is owed"))
        checks.append((review_now(role="pixel")["at_cap"], "no run dir: the reserve holds"))
        checks.append((latest_run_dir(root) is None, "no run_state.json: no run dir is guessed"))
        (rd / "run_state.json").write_text("{}")
        (root / "out" / "2025-12-31").mkdir()
        (root / "out" / "2025-12-31" / "run_state.json").write_text("{}")
        checks.append((latest_run_dir(root) == rd, "the bare call reads the newest run folder"))
        checks.append((not review_now(role="flow", run_dir=rd)["at_cap"], "the flow critic still has its room"))
        (rd / "flow_review.json").write_text("{}")
        checks.append((not review_now(role="film", run_dir=rd)["at_cap"],
                       "once the flow review is written the reserve is released"))
        os.environ["RUN_COST_REVIEW_SHARE"] = "0.10"
        checks.append((all(review_now(role=r, run_dir=d)["at_cap"] for r in ("flow", "film", None)
                           for d in (rd, None)), "nothing ever passes the owner's ten percent"))
        checks.append((max(review_limit(r, d) for r in ("flow", "film", "pixel", None)
                           for d in (rd, root / "none", None)) == REVIEW_CAP, "no limit is above the cap"))
        del os.environ["RUN_COST_REVIEW_SHARE"]
        checks.append((report("x", root, transcript=root / "missing.jsonl") is None,
                       "a missing transcript writes nothing and does not stop the run"))
        for model, tok, cli in (
                ("claude-opus-5-5", dict(input=762, write_5m=0, write_1h=646572, read=62469688,
                                         output=185639, thinking=0, web_search=0), 21.382341600000004),):
            checks.append((abs(usd(model, tok) - cli) < 0.005, f"{model} row reproduces the CLI's figure"))
    bad = [msg for ok, msg in checks if not ok]
    for ok, msg in checks:
        print(("ok   " if ok else "FAIL ") + msg)
    if bad:
        sys.exit(1)
    print("run_cost self-test passed")


def main():
    ap = argparse.ArgumentParser(description="What tonight's run cost.")
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("phase")
    p.add_argument("name")
    r = sub.add_parser("report")
    r.add_argument("--run-id", required=True)
    r.add_argument("--transcript")
    r.add_argument("--out")
    rr = sub.add_parser("review-room", help="is there room for another review round under the 10 percent cap")
    rr.add_argument("--for", dest="role", default=None,
                    help="flow for the deck's flow critic (the full cap); anything else stops under the "
                         "deck's reserve while out/<date>/flow_review.json is missing")
    rr.add_argument("--run-dir", default=None, help="out/<date>, where the deck's flow_review.json lands "
                    "(default: the newest out/<date> with a run_state.json)")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    try:
        if a.cmd == "phase":
            mark_phase(a.name)
            print(f"phase {a.name} marked")
        elif a.cmd == "review-room":
            rd = a.run_dir or latest_run_dir()
            line = review_room_line(review_now(role=a.role, run_dir=rd))
            print(line if a.run_dir or not rd else f"{line} (run dir {Path(rd).name}, the newest with a run_state.json)")
        elif a.cmd == "report":
            report(a.run_id, transcript=a.transcript, out=a.out)
        else:
            ap.print_help()
    except Exception as exc:  # a meter never stops a run
        print(f"run_cost: {type(exc).__name__}: {exc}, nothing more written")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Offline tests for the five day rule. No network.

Covers the gate itself through its CLI, the ship row in gate_status.py, the
scout feed list in config/news_sources.json, and the prompt text that must
call the gate (a rule changed in a prompt is changed in code in the same PR).
"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import freshness_gate as fg  # noqa: E402
import gate_status  # noqa: E402

RUN = date(2026, 12, 5)


def ev(day, kind="award", url="https://iris-adv.alaska.gov/notice/2026-1600-0073"):
    return {"kind": kind, "date": day, "url": url, "what": "Notice of Intent to Award"}


def run_cli(*args):
    p = subprocess.run([sys.executable, str(HERE / "freshness_gate.py"), *args],
                       capture_output=True, text=True, timeout=60)
    return p.returncode, p.stdout + p.stderr


class CandidateGate(unittest.TestCase):
    def write(self, tmp, stories, run_date="2026-12-05"):
        path = Path(tmp) / "candidates.json"
        path.write_text(json.dumps({"run_date": run_date, "stories": stories}))
        return path

    def test_no133_september_lead_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(tmp, [{"id": "telligen-esa", "role": "lead",
                                     "primary_event": ev("2026-09-04")}])
            code, out = run_cli("candidates", "--date", "2026-12-05", "--file", str(path),
                                "--write", str(Path(tmp) / "freshness.json"))
            self.assertEqual(code, 1, out)
            self.assertIn("LEAD primary event is 92 day(s) old", out)
            verdict = json.loads((Path(tmp) / "freshness.json").read_text())
            self.assertEqual(verdict["verdict"], "FAIL")

    def test_fresh_lead_with_fresh_secondary_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write(tmp, [
                {"id": "lead", "role": "lead", "primary_event": ev("2026-12-03", "vote")},
                {"id": "side", "role": "secondary", "primary_event": ev("2026-11-25", "release")},
                {"id": "old-runner-up", "role": "candidate", "primary_event": ev("2026-09-04")}])
            code, out = run_cli("candidates", "--date", "2026-12-05", "--file", str(path))
            self.assertEqual(code, 0, out)
            self.assertIn("REJECT", out)  # the stale runner-up is named, not fatal

    def test_window_edges(self):
        for day, want in (("2026-11-30", 0), ("2026-11-29", 1)):
            code, _ = fg.evaluate({"stories": [{"id": "x", "role": "lead",
                                                "primary_event": ev(day)}]}, RUN)
            self.assertEqual(code, want, day)
        for day, want in (("2026-11-21", 0), ("2026-11-20", 1)):
            code, _ = fg.evaluate({"stories": [
                {"id": "l", "role": "lead", "primary_event": ev("2026-12-05")},
                {"id": "s", "role": "secondary", "primary_event": ev(day)}]}, RUN)
            self.assertEqual(code, want, day)

    def test_new_development_rescues_only_non_leads(self):
        old_with_dev = {"primary_event": ev("2026-09-04"),
                        "new_development": ev("2026-12-02", "payment")}
        code, _ = fg.evaluate({"stories": [{"id": "l", "role": "lead", **old_with_dev}]}, RUN)
        self.assertEqual(code, 1)
        code, _ = fg.evaluate({"stories": [
            {"id": "l", "role": "lead", "primary_event": ev("2026-12-04")},
            {"id": "s", "role": "secondary", **old_with_dev}]}, RUN)
        self.assertEqual(code, 0)

    def test_repost_and_summary_dates_never_count(self):
        bad = [{"id": "a", "role": "lead", "repost_date": "2026-12-04"},
               {"id": "b", "role": "lead", "primary_event": dict(ev("2026-12-04"), basis="summary")},
               {"id": "c", "role": "lead", "primary_event": ev("2026-12-04", url="https://www.msn.com/x")}]
        for story in bad:
            code, rep = fg.evaluate({"stories": [story]}, RUN)
            self.assertEqual(code, 1, story["id"])

    def test_beat_weight_list_shape_and_pool(self):
        finalists = [
            {"id": "telligen-esa", "headline": "h", "editorial": 8.5, "verified": True,
             "primary_event": ev("2026-09-04")},
            {"id": "kucb-heating-oil", "headline": "h", "editorial": 7.0, "verified": True,
             "primary_event": ev("2026-12-04", "launch")}]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "candidates.json"
            path.write_text(json.dumps(finalists))
            code, out = run_cli("candidates", "--pool", "--date", "2026-12-05", "--file", str(path))
            self.assertEqual(code, 0, out)
            self.assertIn("lead-eligible: kucb-heating-oil", out)
            finalists[0]["role"] = "lead"
            path.write_text(json.dumps(finalists))
            code, out = run_cli("candidates", "--date", "2026-12-05", "--file", str(path))
            self.assertEqual(code, 1, out)
            finalists[0]["role"], finalists[1]["role"] = "candidate", "lead"
            path.write_text(json.dumps(finalists))
            code, out = run_cli("candidates", "--date", "2026-12-05", "--file", str(path))
            self.assertEqual(code, 0, out)
        # beat_weight still ranks the same file.
        import beat_weight
        ranked = beat_weight.rank(finalists, RUN, table={}, lists={})
        self.assertEqual(len(ranked), 2)

    def test_missing_file_fails_closed(self):
        code, out = run_cli("candidates", "--date", "2026-12-05", "--file", "/nonexistent/c.json")
        self.assertEqual(code, 2, out)


class ScoutGate(unittest.TestCase):
    def story(self, day):
        return {"story_title": "t", "primary_event": ev(day, "release")}

    def test_thin_full_and_declared(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "maritime.json").write_text(json.dumps(
                {"beat": "Beat A Maritime & Arctic", "stories": [self.story("2026-12-04")] * 4}))
            (d / "community.json").write_text(json.dumps(
                {"beat": "Beat F Community signal", "stories": [], "nothing_new": {
                    "searched": 12, "queries": ["q%d" % i for i in range(12)],
                    "statement": "searched 12 queries, found nothing new"}}))
            code, out = run_cli("scouts", "--date", "2026-12-05", "--dir", tmp)
            self.assertEqual(code, 0, out)
            (d / "science.json").write_text(json.dumps(
                {"beat": "Beat B", "stories": [self.story("2026-12-04")] * 3}))
            code, out = run_cli("scouts", "--date", "2026-12-05", "--dir", tmp)
            self.assertEqual(code, 1, out)
            self.assertIn("THIN", out)

    def test_old_pub_dates_do_not_fill_a_scout(self):
        doc = {"beat": "Power", "stories": [
            {"story_title": "t", "sources": [{"url": "https://x.y/z", "pub_date": "2026-12-04"}]}] * 5}
        self.assertEqual(fg.judge_scout(doc, RUN)["status"], "THIN")


class ShipRow(unittest.TestCase):
    def row(self, run_dir, require=True):
        rows = gate_status.Rows(require)
        gate_status.freshness_row(rows, Path(run_dir))
        return rows.rows[0]

    def test_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp) / "2026-12-06"
            run.mkdir()
            self.assertEqual(self.row(run)["status"], "FAIL")          # missing at ship
            self.assertEqual(self.row(run, require=False)["status"], "n/a")
            (run / "candidates.json").write_text(json.dumps({"run_date": "2026-12-06", "stories": [
                {"id": "stale", "role": "lead", "primary_event": ev("2026-09-04")}]}))
            self.assertEqual(self.row(run)["status"], "FAIL")
            (run / "candidates.json").write_text(json.dumps({"run_date": "2026-12-06", "stories": [
                {"id": "fresh", "role": "lead", "primary_event": ev("2026-12-05")}]}))
            self.assertEqual(self.row(run)["status"], "PASS")
            old = Path(tmp) / "2026-12-05"
            old.mkdir()
            self.assertEqual(self.row(old)["status"], "n/a")           # predates the rule


class FeedConfig(unittest.TestCase):
    CONFIG = json.loads((REPO / "config" / "news_sources.json").read_text())

    def test_scout_feeds_are_verified_and_typed(self):
        feeds = self.CONFIG["scout_feeds"]
        self.assertGreaterEqual(len(feeds), 10)
        for row in feeds:
            self.assertTrue(row["url"].startswith("https://"), row)
            self.assertTrue(set(row["beats"]) <= set(fg.BEAT_KEYS), row)
            verified = date.fromisoformat(row["verified"])
            newest = date.fromisoformat(row["newest_item_seen"])
            # Only feeds that returned an item inside 14 days when checked.
            self.assertLessEqual((verified - newest).days, 14, row["url"])
            if row["collector"]:
                self.assertIn(row["url"], self.CONFIG["feeds"])

    def test_maritime_and_science_are_covered_and_listed_first(self):
        for beat in ("maritime", "science"):
            self.assertGreaterEqual(len(fg.scout_feeds(beat)), 3, beat)
        first = fg.scout_feeds()[0]
        self.assertIn("maritime", first["beats"])

    def test_every_collector_feed_host_is_a_named_source(self):
        from urllib.parse import urlsplit
        for url in self.CONFIG["feeds"]:
            host = urlsplit(url).hostname
            self.assertTrue(any(host == d or host.endswith("." + d) for d in self.CONFIG["sources"]),
                            url)


class PromptsCallTheGate(unittest.TestCase):
    def test_daily_routine(self):
        text = (REPO / "prompts" / "routine_instructions.md").read_text()
        self.assertIn("freshness_gate.py candidates --date <date>", text)
        self.assertIn("freshness_gate.py scouts --date <date>", text)
        self.assertIn("THE FIVE DAY RULE", text)
        self.assertNotIn("broaden the window to 21 days", text)
        # Maritime and science are spawned first.
        a = text.index("Beat A — Maritime & Arctic")
        c = text.index("Beat C — Power & compute")
        self.assertLess(a, c)

    def test_velocity_routine(self):
        text = (REPO / "prompts" / "velocity_routine.md").read_text()
        self.assertIn("THE FIVE DAY RULE", text)
        self.assertIn("freshness_gate.py candidates --date <Alaska date>", text)

    def test_scout_agent(self):
        text = (REPO / ".claude" / "agents" / "scout.md").read_text()
        self.assertIn('"primary_event"', text)
        self.assertIn('"nothing_new"', text)


if __name__ == "__main__":
    unittest.main()

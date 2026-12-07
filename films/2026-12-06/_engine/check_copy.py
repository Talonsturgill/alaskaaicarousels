#!/usr/bin/env python3
"""Run every word of the December 6th films through the repo's own copy rules.

Checks each caption (facebook, instagram, tiktok), each narration line and each line of
on-screen text in film.html with:
  scripts/caption_gate.py review() in publish mode (rewrite=False), so a dash, colon or
      semicolon is refused, with Facebook's full-post floor
  scripts/voice_mode.py problems()   (never how big the newsroom is or how the work gets done)
  scripts/velocity.py copy_problems()
  scripts/word_ban.py hits()         (gap, matters, pattern)
  scripts/reel_voice.py lint()       (narration only)
  scripts/caption_check.py redundant_year_hits()  (the year is dropped when it is this year)
  scripts/style_lint.py              (prose colon lint)
plus the house rules that have no single function: "can't" never "cannot", no emojis, straight
quotes, ordinal dates, under 6.2 commas per 100 words in captions.
Exit 1 on any problem. Changes nothing.
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import caption_check   # noqa: E402
import caption_gate    # noqa: E402
import reel_voice      # noqa: E402
import velocity        # noqa: E402
import voice_mode      # noqa: E402
import word_ban        # noqa: E402

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
BARE_DATE = re.compile(rf"\b(?:{MONTHS})\s+\d{{1,2}}(?!\d|st|nd|rd|th)\b")
DAY_FIRST = re.compile(rf"\b\d{{1,2}}(?:st|nd|rd|th)?\s+(?:{MONTHS})\b")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️]")
HOW = re.compile(r"\b(agents?|automation|automated|automatic(?:ally)?|newsroom|our team|team of|staff of|one[- ]person|"
                 r"AI[- ]generated|written by AI|made with AI|bots?)\b", re.I)


def general(text: str, label: str, caption: bool) -> list[str]:
    out = []
    out += voice_mode.problems(text, label)
    out += velocity.copy_problems(text, label)
    out += [f"{label} uses a banned word ({h})" for h in word_ban.hits(text)]
    out += [f"{label}: {h}" for h in caption_check.redundant_year_hits(text, 2026, label)]
    if re.search(r"\bcannot\b", text, re.I):
        out.append(f"{label} says cannot")
    if EMOJI.search(text):
        out.append(f"{label} has an emoji")
    if re.search("[‘’“”]", text):
        out.append(f"{label} has curly quotes")
    if re.search("[—–;]", text):
        out.append(f"{label} has a dash or semicolon")
    if BARE_DATE.search(text) or DAY_FIRST.search(text):
        out.append(f"{label} has a date without the ordinal, month first")
    m = HOW.search(text)
    if m:
        out.append(f"{label} mentions {m.group(0)!r} (never team size, agents or automation)")
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "style_lint.py")], input=text, capture_output=True, text=True)
    if r.returncode:
        out.append(f"{label} style_lint: {(r.stdout + r.stderr).strip()[:200]}")
    if caption:
        body = re.sub(r"#\w+", "", text)
        w = len(re.findall(r"[A-Za-z0-9$%']+", body))
        rate = body.count(",") / max(w, 1) * 100
        # digit-group commas (1,375,000) are not prose commas
        prose = len(re.findall(r",(?!\d{3})", body)) / max(w, 1) * 100
        if prose >= 6.2:
            out.append(f"{label} runs {prose:.1f} commas per 100 words (limit 6.2)")
    return out


def screen_text(film_html: Path) -> list[str]:
    s = film_html.read_text()
    body = s.split("<body>", 1)[1].split("<script", 1)[0]
    lines = []
    for m in re.finditer(r"<div class=\"(?:t |src|mark)[^>]*>(.*?)</div>\s*(?=<div|$|\n)", body, re.S):
        t = html.unescape(re.sub(r"<br\s*/?>", " ", m.group(1)))
        t = re.sub(r"<[^>]+>", "", t).replace("✦", "").strip()
        if t:
            lines.append(re.sub(r"\s+", " ", t))
    canvas = re.findall(r"fillText\('([^']+)'", s)
    return lines + canvas


def main() -> int:
    problems, counted = [], 0
    for film in sorted(p for p in ROOT.iterdir() if (p / "film.json").is_file()):
        spec = json.loads((film / "film.json").read_text())
        caps = json.loads((film / "captions.json").read_text())
        for platform, text in caps.items():
            label = f"{film.name} {platform} caption"
            res = caption_gate.review(platform, text, kind="video", rewrite=False)
            problems += [f"{label}: {b}" for b in res.blocks]
            problems += [f"{label}: the gate would rewrite it ({f})" for f in res.fixes]
            if not re.match(r"\s*[$]?\d", text):
                problems.append(f"{label} does not open on a number")
            problems += general(text, label, True)
            counted += 1
        lines = [b["say"] for b in spec["beats"]]
        problems += [f"{film.name} narration: {p}" for p in reel_voice.lint(lines)]
        if not re.match(r"\s*\d", lines[0]):
            problems.append(f"{film.name} narration does not open on a number")
        for i, line in enumerate(lines):
            problems += general(line, f"{film.name} narration line {i + 1}", False)
            counted += 1
        for t in screen_text(film / "film.html"):
            problems += general(t, f"{film.name} on screen {t[:40]!r}", False)
            if ":" in t:
                problems.append(f"{film.name} on screen {t[:40]!r} has a colon")
            counted += 1
        problems += general(spec["headline"], f"{film.name} headline", False)
    for p in problems:
        print("FAIL ", p)
    print(f"check_copy: {counted} strings checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

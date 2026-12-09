#!/usr/bin/env python3
"""Gemini voice takes made in GitHub Actions, for Reels rendered where no key is held.

Owner, December 8th, 2026: "If you need a Gemini API key, then let's just get you a Gemini API
key." He added GEMINI_API_KEY to this repository's Actions secrets that day, so a session
without the routine's environment can still voice a Reel.

How it works. A job is a folder voice_jobs/<id>/ holding a narration.json (the schema in
scripts/reel_voice.py). Push it on a branch named voice/<anything> and
.github/workflows/voice-takes.yml runs this script, which voices every line with the same
reel_voice.take() the routine uses and writes the takes into voice_jobs/<id>/takes/, named by
the cache digest reel_voice computes, plus voice_jobs/<id>/result.json. The workflow commits
them back to the branch. Copy takes/* into .tmp/reel-voice/ and deck_reel.py renders the voiced
Reel with no key, because reel_voice reads its cache before it asks for one.

A job that already has result.json is skipped, so a push never pays twice. A failure is written
to result.json with the reason (never a body, URL or header) and the workflow still commits it,
so the caller reads why from the branch.

  python3 scripts/voice_takes.py voice_jobs/<id>     voice one job
  python3 scripts/voice_takes.py --all               voice every job without result.json

A job may also ask for music (owner, December 6th, 2026, Lyria approved for about one Reel in
four). A music.json of {"key": "<edition>:<lane>", "seconds": 45, "mood": "serious"} makes one
fresh Lyria bed with scripts/fb_music.make(), the same call the routine uses, written to
voice_jobs/<id>/bed.mp3 and kept on the paid-assets branch the moment it returns, with its
record in music_result.json. A job with music_result.json is skipped, so a push never pays twice.
Lyria composes to the length asked and ends on its last bar, so the Reel holds a real ending
(knowledge/VIDEO_PLAYBOOK.md, A9) where a library excerpt only stops.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import reel_voice  # noqa: E402


def run(job: Path) -> dict:
    plan_path = job / "narration.json"
    raw = json.loads(plan_path.read_text())
    lines = [str(x or "") for x in raw.get("lines") or []]
    problems = reel_voice.lint(lines)
    if problems:
        return {"ok": False, "reason": "narration breaks the writing rules", "problems": problems}
    plan = {"lines": lines, "pronunciations": raw.get("pronunciations") or {},
            "voice": raw.get("voice") or reel_voice.VOICE}
    takes = job / "takes"
    try:
        voiced = reel_voice.voice_all(plan, takes)
    except reel_voice.VoiceUnavailable as e:
        return {"ok": False, "reason": str(e)}
    return {"ok": True, "voice": plan["voice"],
            "models": sorted({v["model"] for v in voiced if v["model"]}),
            "seconds": round(sum(v["seconds"] for v in voiced), 2),
            "takes": [{"line": v["line"], "file": Path(v["path"]).name if v["path"] else None,
                       "seconds": v["seconds"], "model": v["model"]} for v in voiced]}


def run_music(job: Path, maker=None) -> dict:
    raw = json.loads((job / "music.json").read_text())
    if maker is None:
        import fb_music
        maker = fb_music.make
    seconds = float(raw.get("seconds") or 0)
    if not 15 <= seconds <= 180 or not str(raw.get("key") or "").strip():
        return {"source": "none", "why": "music.json needs a key and 15 to 180 seconds"}
    record = maker(str(raw["key"]), seconds, job / "bed.mp3", raw.get("mood"))
    if record.get("path"):
        record["path"] = "bed.mp3"
    return record


def main(argv: list[str]) -> int:
    if argv[:1] == ["--all"]:
        root = REPO / "voice_jobs"
        jobs = sorted({p.parent for p in list(root.glob("*/narration.json")) + list(root.glob("*/music.json"))})
    else:
        jobs = [Path(a) for a in argv]
    if not jobs:
        print("voice_takes: no jobs")
        return 0
    bad = 0
    for job in jobs:
        if (job / "music.json").is_file() and not (job / "music_result.json").is_file():
            music = run_music(job)
            (job / "music_result.json").write_text(json.dumps(music, indent=2) + "\n")
            print(f"voice_takes: {job.name} music {music.get('source')} {music.get('why', '')}".rstrip())
            bad += 0 if music.get("source") == "lyria" else 1
        if not (job / "narration.json").is_file():
            continue
        if (job / "result.json").is_file():
            print(f"voice_takes: {job.name} already voiced, skipped")
            continue
        result = run(job)
        (job / "result.json").write_text(json.dumps(result, indent=2) + "\n")
        print(f"voice_takes: {job.name} {'ok' if result['ok'] else 'FAILED ' + result['reason']}")
        bad += 0 if result["ok"] else 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Meter the Alaska AI videos that already posted, from the public copies, the way a phone plays them.

Owner, December 18th, 2026: "every time I go to the video, it's way louder than any other video"
and "I have to turn my phone down because it's just so fucking loud", and the music sits "over the
voice". The render-time numbers live in containers that are gone, so this reads the posted files
themselves. Every story posts to every platform with the same file, and Bluesky serves its videos
publicly, so the Bluesky copy stands in for Facebook and Instagram.

For each posted video it reports the integrated loudness (EBU R128), loudness range, true peak and
the loudest 3-second stretch. With --separate it also splits the voice from the music (Demucs,
two stems) and measures how far the voice sits over the music while it speaks, and how close the
music comes to the voice in the pauses between lines. Those two are estimates: a separated voice
keeps a little of the music, so the real gap is a touch wider than reported.

Run it in CI (.github/workflows/posted-mix-audit.yml); each video's numbers also go out as a
workflow notice so they can be read from the check run.

  python3 scripts/posted_mix_audit.py [--actor alaskaai.bsky.social] [--limit 30] [--separate] [--out report.json]
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sound_check as sc  # noqa: E402

FEED = "https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed"


def posted_videos(actor: str, limit: int) -> list[dict]:
    out, cursor = [], None
    while len(out) < limit:
        q = {"actor": actor, "filter": "posts_with_video", "limit": 50}
        if cursor:
            q["cursor"] = cursor
        with urllib.request.urlopen(FEED + "?" + urllib.parse.urlencode(q), timeout=30) as r:
            page = json.load(r)
        for item in page.get("feed") or []:
            post = item.get("post") or {}
            if item.get("reason"):
                continue  # a repost
            embed = post.get("embed") or {}
            if embed.get("$type", "").startswith("app.bsky.embed.recordWithMedia"):
                embed = embed.get("media") or {}
            playlist = embed.get("playlist")
            if not playlist:
                continue
            out.append({"posted": (post.get("record") or {}).get("createdAt", "")[:16],
                        "text": ((post.get("record") or {}).get("text") or "").split("\n")[0][:70],
                        "url": "https://bsky.app/profile/%s/post/%s" % (actor, post.get("uri", "").rsplit("/", 1)[-1]),
                        "playlist": playlist})
        cursor = page.get("cursor")
        if not cursor:
            break
    return out[:limit]


def loudest(p, seconds: float = 3.0) -> float:
    import numpy as np
    w = int(seconds * sc.RATE)
    if len(p) <= w:
        return sc.lufs_of(p)
    c = np.concatenate([[0.0], np.cumsum(p)])
    best = float(((c[w:] - c[:-w]) / w).max())
    return round(-0.691 + 10 * np.log10(best), 1) if best > 1e-12 else -99.0


def separate(audio: Path, work: Path) -> tuple[Path, Path] | None:
    """Voice and music stems from the posted mix (Demucs htdemucs, two stems)."""
    proc = subprocess.run([sys.executable, "-m", "demucs", "--two-stems", "vocals", "-n", "htdemucs",
                           "-o", str(work), str(audio)], capture_output=True, text=True)
    stem_dir = work / "htdemucs" / audio.stem
    v, m = stem_dir / "vocals.wav", stem_dir / "no_vocals.wav"
    if proc.returncode or not v.is_file() or not m.is_file():
        print(proc.stderr[-1500:], file=sys.stderr)
        return None
    return v, m


def balance(voice: Path, music: Path) -> dict:
    import numpy as np
    v, mu = sc.decode(voice), sc.decode(music)
    n = min(len(v), len(mu))
    v, mu = v[:n], mu[:n]
    spans = sc.voiced_spans(v)
    if not spans:
        return {}
    speaking = sc._mask(spans, n)
    pauses = ~sc._mask(spans, n, pad=0.4)
    pv, pm = sc.power(sc.kweight(v)), sc.power(sc.kweight(mu))
    voice_l = sc.lufs_of(pv[speaking])
    under = sc.lufs_of(pm[speaking])
    gaps = sc.lufs_of(pm[pauses]) if pauses.sum() > sc.RATE // 2 else None
    return {"voice_lufs": voice_l, "music_under_voice_lufs": under,
            "voice_over_music_db": round(voice_l - under, 1),
            "music_in_pauses_lufs": gaps,
            "pause_music_under_voice_db": round(voice_l - gaps, 1) if gaps is not None else None,
            "voiced_seconds": round(float(speaking.sum()) / sc.RATE, 1)}


def audit(video: dict, work: Path, split: bool) -> dict:
    audio = work / "posted.wav"
    got = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video["playlist"], "-map", "0:a:0", "-ac", "2",
                          "-ar", str(sc.RATE), str(audio)], capture_output=True, text=True)
    if got.returncode or not audio.is_file():
        return dict(video, error="could not download: " + got.stderr[-300:])
    meter = sc.ebur128(audio)
    p = sc.power(sc.kweight(sc.decode(audio)))
    row = dict(video, **meter, loudest_3s_lufs=loudest(p), seconds=round(len(p) / sc.RATE, 1))
    if split:
        stems = separate(audio, work)
        if stems:
            row.update(balance(*stems))
        else:
            row["separation"] = "failed"
    return row


def line(r: dict) -> str:
    if r.get("error"):
        return f"{r['posted']}  {r['text'][:40]}  {r['error'][:80]}"
    bits = [f"{r['posted']}", f"I {r['integrated_lufs']} LUFS", f"TP {r['true_peak_dbtp']} dBTP",
            f"LRA {r['lra']}", f"loudest 3s {r['loudest_3s_lufs']}"]
    if r.get("voice_over_music_db") is not None:
        bits.append(f"voice over music {r['voice_over_music_db']} dB")
    if r.get("pause_music_under_voice_db") is not None:
        bits.append(f"music in pauses {r['pause_music_under_voice_db']} dB under the voice")
    return "  ".join(bits) + f"  | {r['text'][:60]}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--actor", default="alaskaai.bsky.social")
    ap.add_argument("--limit", type=int, default=30)
    ap.add_argument("--separate", action="store_true")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--notices", action="store_true", help="also print each row as a GitHub workflow notice")
    a = ap.parse_args()
    if not shutil.which("ffmpeg"):
        raise SystemExit("posted_mix_audit: ffmpeg is needed")
    rows = []
    for v in posted_videos(a.actor, a.limit):
        with tempfile.TemporaryDirectory(prefix="posted_mix_") as tmp:
            r = audit(v, Path(tmp), a.separate)
        rows.append(r)
        print(line(r), flush=True)
        if a.notices:
            print(f"::notice title=posted {r['posted']}::{line(r)}", flush=True)
    if a.out:
        a.out.write_text(json.dumps(rows, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

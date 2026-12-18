#!/usr/bin/env python3
"""Listen to the Internet Archive's netlabel hip-hop releases and count the usable boom bap.

scripts/music_survey.py found 57 netlabel hip-hop releases under CC BY or CC0, none of them tagged
boom bap. This script samples up to three tracks of each release and meters a 40-second clip of
each one. A track counts as usable boom bap for a velocity post when:

- its release is under CC BY (any version) or CC0, and the track runs at least 60 seconds,
- it is an instrumental: Demucs finds the vocals at least 15 dB under the rest of the track, since a
  rapped verse would fight the narration,
- its tempo sits in the boom bap range, 80 to 100 BPM (or 160 to 200 read as double time).

These are meters, not ears. They separate an instrumental at a boom bap tempo from a rap song or a
house track; whether a beat is good enough for the feed still takes a listen.

  python3 scripts/boom_bap_listen.py --part 1/8 --notices
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import music_survey as ms  # noqa: E402

PER_RELEASE = 3
CLIP = 40.0


def releases() -> list[dict]:
    with contextlib.redirect_stdout(io.StringIO()):
        rows = ms.internet_archive()
    import re
    hip = [r for r in rows if ms.licence_ok(r["licence_url"])
           and re.search(r"hip.?hop|beats?\b|instrumental", r["words"], re.I)
           and re.search(r"hip.?hop|rap|boom|trap", r["words"], re.I)]
    return sorted(hip, key=lambda r: -float(r.get("rank") or 0))


def tracks_of(identifier: str) -> list[dict]:
    meta = json.loads(ms.get("https://archive.org/metadata/" + urllib.parse.quote(identifier)))
    files = [f for f in meta.get("files") or [] if "mp3" in str(f.get("format", "")).lower()]
    best = {}
    for f in files:                       # one MP3 per track, the VBR copy when there are two
        key = str(f.get("title") or f["name"].rsplit(".", 1)[0]).lower()
        if key not in best or "vbr" in str(f.get("format", "")).lower():
            best[key] = f
    out = []
    for f in best.values():
        try:
            secs = ms.seconds(f.get("length"))
        except Exception:
            secs = 0.0
        out.append({"name": f["name"], "title": f.get("title") or f["name"], "seconds": secs,
                    "url": f"https://archive.org/download/{urllib.parse.quote(identifier)}/{urllib.parse.quote(f['name'])}"})
    out.sort(key=lambda t: t["name"])
    return out


def pick(tracks: list[dict]) -> list[dict]:
    if len(tracks) <= PER_RELEASE:
        return tracks
    step = (len(tracks) - 1) / (PER_RELEASE - 1)
    return [tracks[round(i * step)] for i in range(PER_RELEASE)]


def listen(track: dict, work: Path) -> dict:
    import track_verify
    import posted_mix_audit as pma
    import sound_check as sc
    start = 30.0 if track["seconds"] >= CLIP + 40 else 5.0
    clip = work / "clip.wav"
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-t", str(CLIP), "-i", track["url"],
                        "-ar", "48000", "-ac", "2", str(clip)], capture_output=True, text=True, timeout=180)
    if r.returncode or not clip.is_file():
        return {"error": "could not read: " + r.stderr.strip()[-160:]}
    out = track_verify.measure(clip)
    stems = pma.separate(clip, work / "demucs")
    if stems:
        v, m = sc.decode(stems[0]), sc.decode(stems[1])
        out["vocals_under_music_db"] = round(sc.lufs_of(sc.power(sc.kweight(m))) - sc.lufs_of(sc.power(sc.kweight(v))), 1)
    return out


def verdict(t: dict, m: dict) -> tuple[bool, str]:
    if m.get("error"):
        return False, m["error"]
    if t["seconds"] and t["seconds"] < 60:
        return False, "under 60 s"
    gap = m.get("vocals_under_music_db")
    if gap is None:
        return False, "vocals not measured"
    if gap < 15:
        return False, f"vocals only {gap} dB under"
    bpm = m.get("tempo_bpm") or 0
    if not (80 <= bpm <= 100 or 160 <= bpm <= 200):
        return False, f"{bpm} BPM"
    return True, f"{bpm} BPM, vocals {gap} dB under, low end {m.get('low_end_share')}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", default="1/1")
    ap.add_argument("--notices", action="store_true")
    a = ap.parse_args()
    i, n = (int(x) for x in a.part.split("/"))
    rel = releases()
    mine = rel[i - 1::n]
    pre = "::notice::" if a.notices else ""
    usable_releases, usable_tracks, sampled = 0, 0, 0
    for r in mine:
        ident = r["page"].rsplit("/", 1)[-1]
        try:
            tracks = tracks_of(ident)
        except Exception as e:
            print(f"{pre}{ident}: metadata unreadable ({e})"[:400])
            continue
        got = []
        for t in pick(tracks):
            with tempfile.TemporaryDirectory() as d:
                m = listen(t, Path(d))
            ok, why = verdict(t, m)
            sampled += 1
            got.append((ok, t["title"], why))
        k = sum(ok for ok, _, _ in got)
        usable_tracks += k
        usable_releases += k > 0
        line = (f"{r['artist']} - {r['title']} [{ident}] ({ms.licence_ok(r['licence_url'])}, {len(tracks)} tracks): "
                f"{k} of {len(got)} sampled usable. " + "; ".join(f"{'YES' if ok else 'no'} {ti}: {why}" for ok, ti, why in got))
        print(pre + line[:1800])
    print(f"{pre}part {a.part}: {len(mine)} releases, {sampled} tracks sampled, {usable_tracks} usable boom bap "
          f"tracks in {usable_releases} releases")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Check every library track that names an archive.org item before it can play under a Reel.

Owner, December 18th, 2026, on the velocity soundtracks: "they sound like computer generated
bullshit instead of like publicly attributable tracks. I want some bangers" and "We can use public
tracks that are publicly usable with attribution. We just got to put that attribution into the very
end of the video". The velocity lane now plays real Creative Commons tracks, credited on the end card
by scripts/deck_reel.py. A credit is only honest when the file that plays is the file the licence
covers, so for each track this script:

- reads the archive.org item's metadata and its licence URL, and fails a track whose licence there
  differs from the one tracks.json credits (an item with no licence URL is reported, not failed:
  the licence then rests on the source named in tracks.json),
- finds the file in the item by its exact size, fails a url that does not name that file,
- downloads it and fails a size mismatch or a track under 60 seconds,
- measures its loudness, loudness range, tempo, low end and brightness, so a reviewer can see what
  the track is before it plays under a post.

The render host downloads the same url, so a track that passes here is the track that plays.

  python3 scripts/track_verify.py [--lane velocity] [--out report.json] [--notices]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TRACKS = REPO / "assets" / "reel" / "music" / "tracks.json"
MIN_SECONDS = 60.0


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def licence_key(url: str | None) -> str:
    """creativecommons.org/licenses/by/4.0 from any spelling of it."""
    if not url:
        return ""
    u = url.strip().lower().replace("http://", "https://").split("//", 1)[-1].rstrip("/")
    u = re.sub(r"/(legalcode|deed\.[a-z]+)$", "", u)
    return u.replace("www.", "")


def measure(path: Path) -> dict:
    import numpy as np
    sys.path.insert(0, str(REPO / "scripts"))
    import sound_check as sc
    out = {}
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    out["seconds"] = round(float(dur), 1) if dur else None
    out.update(sc.ebur128(path))
    x = sc.decode(path, channels=1)[:, 0]
    if not len(x):
        return out
    rate = sc.RATE
    hop, win = rate // 100, 2048
    n = (len(x) - win) // hop
    if n > 200:
        frames = np.lib.stride_tricks.as_strided(x, (n, win), (x.strides[0] * hop, x.strides[0]))
        spec = np.abs(np.fft.rfft(frames * np.hanning(win), axis=1))
        freqs = np.fft.rfftfreq(win, 1 / rate)
        flux = np.maximum(np.diff(np.log1p(spec), axis=0), 0).sum(axis=1)
        flux = flux - np.convolve(flux, np.ones(50) / 50, mode="same")
        flux = np.maximum(flux, 0)
        ac = np.correlate(flux, flux, mode="full")[len(flux) - 1:]
        lags = np.arange(len(ac))
        ok = (lags >= 100 * 60 / 180) & (lags <= 100 * 60 / 70)
        if ok.any():
            lag = lags[ok][np.argmax(ac[ok])]
            out["tempo_bpm"] = round(6000 / lag)
            out["beat_strength"] = round(float(ac[lag] / ac[0]), 2) if ac[0] > 0 else 0.0
        power = (spec ** 2).sum(axis=0)
        total = power.sum() or 1.0
        out["low_end_share"] = round(float(power[freqs < 150].sum() / total), 2)
        out["brightness_hz"] = round(float((power * freqs).sum() / total))
    return out


def verify(track: dict, tmp: Path) -> dict:
    rep = {"id": track["id"], "title": track["title"], "artist": track["artist"], "problems": [], "notes": []}
    item = track.get("archive_item")
    if not item:
        m = re.match(r"https://archive\.org/download/([^/]+)/", track.get("url", ""))
        item = m.group(1) if m else None
    if not item:
        rep["notes"].append("no archive.org item; not checked here")
        return rep
    try:
        meta = get_json(f"https://archive.org/metadata/{urllib.parse.quote(item)}")
    except Exception as e:                      # noqa: BLE001 - any read failure is a problem to report
        rep["problems"].append(f"archive.org metadata for {item} unreadable: {e}")
        return rep
    md = meta.get("metadata") or {}
    lic = md.get("licenseurl")
    rep["item_licence_url"] = lic
    rep["item_title"] = md.get("title")
    rep["item_creator"] = md.get("creator")
    if lic and licence_key(lic) != licence_key(track.get("licence_url")):
        rep["problems"].append(f"archive.org says the licence is {lic}, tracks.json credits {track.get('licence_url')}")
    if not lic:
        rep["notes"].append("the archive.org item names no licence URL")
    files = meta.get("files") or []
    want = int(track["size_bytes"])
    by_size = [f for f in files if str(f.get("size")) == str(want)]
    named = urllib.parse.unquote(track["url"].split(f"/download/{item}/", 1)[-1])
    rep["file_in_item"] = by_size[0]["name"] if by_size else None
    if not by_size:
        rep["problems"].append(f"no file of {want} bytes in {item}; files there: "
                               + ", ".join(f"{f.get('name')} ({f.get('size')})" for f in files
                                           if str(f.get('name', '')).lower().endswith('.mp3'))[:600])
        return rep
    if named != by_size[0]["name"]:
        rep["problems"].append(f"the url names {named!r}, the {want}-byte file is {by_size[0]['name']!r}")
    url = f"https://archive.org/download/{item}/{urllib.parse.quote(by_size[0]['name'])}"
    dst = tmp / f"{track['id']}.mp3"
    subprocess.run(["curl", "-sSL", "--max-time", "180", "-A", "Mozilla/5.0", "-o", str(dst), url], check=False)
    got = dst.stat().st_size if dst.is_file() else 0
    if got != want:
        rep["problems"].append(f"downloaded {got} bytes, want {want}")
        return rep
    rep.update(measure(dst))
    if (rep.get("seconds") or 0) < MIN_SECONDS:
        rep["problems"].append(f"only {rep.get('seconds')} seconds long")
    return rep


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lane", default="velocity", help="check tracks whose lanes include this one (all: every track)")
    ap.add_argument("--tracks", type=Path, default=TRACKS)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--notices", action="store_true", help="print GitHub ::notice and ::error lines")
    ap.add_argument("--part", default="1/1", help="check only this share of the tracks, as i/n (GitHub keeps 10 "
                    "notices a step, so the workflow splits the list across steps)")
    a = ap.parse_args(argv)
    tracks = json.loads(a.tracks.read_text())["tracks"]
    pick = [t for t in tracks if a.lane == "all" or a.lane in (t.get("lanes") or [])]
    i, n = (int(x) for x in a.part.split("/"))
    pick = pick[i - 1::n]
    reports = []
    with tempfile.TemporaryDirectory() as tmp:
        for t in pick:
            r = verify(t, Path(tmp))
            reports.append(r)
            line = (f"{r['artist']} - {r['title']}: {r.get('seconds')}s, {r.get('integrated_lufs')} LUFS, "
                    f"LRA {r.get('lra')}, {r.get('tempo_bpm')} BPM (beat {r.get('beat_strength')}), "
                    f"low end {r.get('low_end_share')}, brightness {r.get('brightness_hz')} Hz, "
                    f"licence {r.get('item_licence_url')}, file {r.get('file_in_item')}")
            if r["notes"]:
                line += "; " + "; ".join(r["notes"])
            if a.notices:
                kind = "error" if r["problems"] else "notice"
                print(f"::{kind} title={r['id']}::{line}" + ("; " + "; ".join(r["problems"]) if r["problems"] else ""))
            else:
                print(("FAIL " if r["problems"] else "ok   ") + line + "".join(f"\n       {p}" for p in r["problems"]))
    if a.out:
        a.out.write_text(json.dumps(reports, indent=1) + "\n")
    bad = [r for r in reports if r["problems"]]
    print(f"track_verify: {len(reports) - len(bad)} of {len(reports)} tracks pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

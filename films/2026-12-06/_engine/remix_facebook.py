#!/usr/bin/env python3
"""Put a Meta Sound Collection track under a film's Facebook copy.

The owner asked for Meta Sound Collection music on the Facebook copies. That library sits behind
a Facebook login (facebook.com/sound/collection shows "Log in or sign up"), so the build could
not download from it. Each film therefore ships with:
  facebook.mp4              the film with an original Google Lyria bed (NOT Meta Sound Collection)
  facebook_voice_only.mp4   the film with the voice and no music, end card with no music credit
  voice_stem.m4a            the narration alone

Once someone signed in to Facebook downloads a Sound Collection track, this makes the copy the
owner asked for, with the same mix the other copies use (scripts/deck_reel.py: voice at -16
LUFS, music under it and ducked while words are spoken, lifted for the end card, whole mix at
-14 LUFS):

  python3 films/2026-12-06/_engine/remix_facebook.py <slug> --bed ~/Downloads/track.mp3 \
      --title "Track name" --artist "Artist name" [--start 8]

It writes films/2026-12-06/<slug>/facebook_meta.mp4 and facebook_meta.json (what was used).
It needs out/2026-12-06-films/work/<slug>/ from the build; if that scratch is gone, run
`python3 films/2026-12-06/_engine/build.py voice <slug>` first (takes are cached or re-voiced).
It publishes nothing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build   # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug")
    ap.add_argument("--bed", type=Path, required=True, help="the downloaded Meta Sound Collection audio file")
    ap.add_argument("--title", required=True)
    ap.add_argument("--artist", required=True)
    ap.add_argument("--start", type=float, default=0.0, help="seconds into the track to start from")
    a = ap.parse_args()
    film, work, spec = build.paths(a.slug)
    timing_path, takes_path = work / "timing.json", work / "takes.json"
    if not (timing_path.is_file() and takes_path.is_file()):
        raise SystemExit(f"remix: run `python3 {HERE / 'build.py'} voice {a.slug}` first")
    timing, takes = json.loads(timing_path.read_text()), json.loads(takes_path.read_text())
    if not a.bed.is_file():
        raise SystemExit(f"remix: {a.bed} is missing")
    total = timing["total"]
    have = build.fb_music.seconds_of(a.bed) - a.start
    cut = work / "bed_meta.wav"
    loop = ["-stream_loop", "-1"] if have < total + 1 else []
    build.sh(["ffmpeg", "-y", "-v", "error", *loop, "-ss", f"{a.start}", "-i", str(a.bed), "-t", f"{total + 1:.2f}",
              "-ac", "2", "-ar", "48000", str(cut)])
    level = build.mix(work, cut, takes, timing, "mix_meta")
    out = film / "facebook_meta.mp4"
    # picture from the voice-only copy: its end card carries no music credit
    build.sh(["ffmpeg", "-y", "-v", "error", "-i", str(film / "facebook_voice_only.mp4"), "-i", str(work / "mix_meta.wav"),
              "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.3f}",
              "-movflags", "+faststart", str(out)])
    rec = {"source": "Meta Sound Collection, downloaded by a signed-in person", "title": a.title, "artist": a.artist,
           "file_sha256": hashlib.sha256(a.bed.read_bytes()).hexdigest(), "start_at_seconds": a.start,
           "lufs": build.deck_reel.loudness(out), **level}
    (film / "facebook_meta.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

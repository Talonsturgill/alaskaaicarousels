#!/usr/bin/env python3
"""Print a tracks.json entry for each (archive.org item, track title) pair: the exact file, its size,
the item's licence and the track's own artist, so a picked track can be added to the rotation with a
correct credit. Read-only.

  python3 scripts/track_entries.py --notices
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import music_survey as ms  # noqa: E402

PICKS = [
    ("fixture", "Critical Anti-Government Love Triangle"), ("fixture", "Tilde"),
    ("buckram017", "sankalpa_trailhead"), ("onmp115", "Yakoezi"), ("BSSP0001", "VHS Sample Pack Demo"),
    ("BSSP0002", "MK31 Sample Pack Demo"), ("ShaggyHaggard-Anthem_201411", "Edn"),
    ("curseofhediscowitchv2", "The Sitter"), ("curseofhediscowitchv2", "yukut"),
    ("20k135", "Luv thru the wind"), ("20k135", "Fooq"), ("pcfree", "Drummo"),
    ("gt390FandorinProjet2", "Back to the Flower Power"), ("GT590", "Царк-брах"),
]


def main() -> int:
    pre = "::notice::" if "--notices" in sys.argv else ""
    half = sys.argv[sys.argv.index("--half") + 1] if "--half" in sys.argv else None
    picks = PICKS if half is None else (PICKS[:7] if half == "1" else PICKS[7:])
    metas = {}
    for item, want in picks:
        if item not in metas:
            metas[item] = json.loads(ms.get("https://archive.org/metadata/" + urllib.parse.quote(item)))
        meta = metas[item]
        md = meta.get("metadata") or {}
        files = [f for f in meta.get("files") or [] if str(f.get("name", "")).lower().endswith(".mp3")
                 and "64kb" not in f["name"].lower()]
        hit = [f for f in files if want.lower() in (str(f.get("title") or "") + " " + f["name"]).lower()]
        if not hit:
            print(f"{pre}{item} / {want}: no matching mp3; files " + ", ".join(f["name"] for f in files)[:600])
            continue
        f = max(hit, key=lambda f: int(f.get("size") or 0))
        creator = md.get("creator")
        creator = creator[0] if isinstance(creator, list) else creator
        entry = {"title": f.get("title") or want, "artist": f.get("artist") or f.get("creator") or creator,
                 "album": md.get("title"), "licence_url": md.get("licenseurl"),
                 "licence": ms.licence_ok(md.get("licenseurl")),
                 "url": f"https://archive.org/download/{item}/{urllib.parse.quote(f['name'])}",
                 "archive_item": item, "size_bytes": int(f.get("size") or 0), "length": f.get("length")}
        print(pre + json.dumps(entry, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

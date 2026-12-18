#!/usr/bin/env python3
"""Count the free, commercially usable tracks for the velocity lanes that are still thin.

Owner, December 18th, 2026: real tracks with the credit at the end, in the styles a 20-year-old
would stop on (modern hip-hop, vibey, electro disco, EDC, boom bap, soul trap). The curated velocity
library is thin on trap, soul trap and boom bap, and no paid library is bought without the owner's
yes, so this script surveys the free sources first and counts what each one carries per lane.

A track counts as usable when its licence lets it play under a monetised post with a credit at the
end, which means CC BY (any version) or CC0 / public domain. CC BY-SA is left out because putting
music to picture is an adaptation, so the whole video would have to carry BY-SA. Anything
NonCommercial or NoDerivatives is left out. It must also run at least 60 seconds.

Sources: ccMixter (its query API), the Internet Archive (advancedsearch), Kevin MacLeod
(incompetech's catalogue file) and the Free Music Archive (its genre pages). Jamendo's API needs a
developer key, which is an account of the owner's, so it is not queried here.

  python3 scripts/music_survey.py --source ccmixter [--notices] [--out survey.json]

With --notices each source prints one GitHub Actions notice per lane, so a workflow run shows the
counts and the top candidates without an artifact.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.parse
import urllib.request

LANES = {
    # lane: terms that put a track in it (matched against tags, genres and titles, lower case)
    "trap": ["trap"],
    "soul_trap": ["soul trap", "soultrap", "soul+trap"],
    "boom_bap": ["boom bap", "boombap", "boom-bap", "boom_bap"],
}
MIN_SECONDS = 60.0
UA = {"User-Agent": "Mozilla/5.0 (music survey)"}


def get(url: str) -> bytes:
    """curl, which tolerates servers that urllib refuses (ccMixter sends an oversized header)."""
    import subprocess
    r = subprocess.run(["curl", "-sSL", "--max-time", "90", "-A", UA["User-Agent"], "-w", "\n%{http_code}", url],
                       capture_output=True)
    body, _, code = r.stdout.rpartition(b"\n")
    if r.returncode or not code.startswith(b"2"):
        raise RuntimeError(f"curl exit {r.returncode}, HTTP {code.decode(errors='replace')}, "
                           f"{r.stderr.decode(errors='replace')[:200]}")
    return body


def licence_ok(url: str | None) -> str | None:
    """'CC BY x' or 'CC0' when the licence allows a credited, monetised sync; otherwise None."""
    u = (url or "").lower()
    if "publicdomain" in u or "/zero/" in u or "cc0" in u:
        return "CC0"
    m = re.search(r"licenses/by/(\d\.\d)", u)
    return f"CC BY {m.group(1)}" if m else None


def seconds(text) -> float:
    if isinstance(text, (int, float)):
        return float(text)
    parts = [float(p) for p in re.findall(r"\d+(?:\.\d+)?", str(text or ""))]
    total = 0.0
    for p in parts[-3:]:
        total = total * 60 + p
    return total


def lanes_of(words: str) -> list[str]:
    w = words.lower().replace("_", " ")
    out = [lane for lane, terms in LANES.items()
           if any(re.search(r"\b" + re.escape(t.replace("_", " ")) + r"\b", w) for t in terms)]
    # soul + trap tagged separately is soul trap too
    if "trap" in out and re.search(r"\bsoul\b", w) and "soul_trap" not in out:
        out.append("soul_trap")
    return out


def ccmixter() -> list[dict]:
    rows = []
    for tags in ("trap", "boom_bap", "soul,trap", "boombap", "soul_trap"):
        q = urllib.parse.urlencode({"tags": tags, "type": "all", "f": "json", "limit": 40, "sort": "rank"})
        items = None
        for base in ("http://ccmixter.org/api/query?", "https://ccmixter.org/api/query?",
                     "http://ccmixter.org/api/query?dataview=default&"):
            try:
                items = json.loads(get(base + q))
                break
            except Exception as e:
                print(f"::notice::ccmixter {tags} via {base}: {e}"[:300])
        if items is None:
            continue
        for it in items:
            files = it.get("files") or []
            dur = max([seconds(((f.get("file_format_info") or {}).get("ps"))) for f in files] or [0])
            rows.append({"source": "ccMixter", "title": it.get("upload_name"), "artist": it.get("user_name"),
                         "page": it.get("file_page_url"), "licence_url": it.get("license_url"),
                         "seconds": dur, "rank": it.get("upload_num_scores") or 0,
                         "words": " ".join([str(it.get("upload_tags") or ""), str(it.get("upload_name") or "")])})
    return rows


def internet_archive() -> list[dict]:
    # Netlabel releases only: open uploads elsewhere carry chart records mislabelled CC0.
    q = ('collection:netlabels AND (subject:trap OR subject:"boom bap" OR subject:boombap OR subject:"soul trap" '
         'OR subject:"hip hop" OR subject:hiphop OR subject:"hip-hop" OR subject:beats OR subject:instrumental) '
         'AND licenseurl:*creativecommons.org*')
    params = [("q", q), ("rows", "2000"), ("output", "json"), ("sort[]", "downloads desc")]
    params += [("fl[]", f) for f in ("identifier", "title", "creator", "licenseurl", "downloads", "subject")]
    data = json.loads(get("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(params)))
    rows = []
    for d in data.get("response", {}).get("docs", []):
        subj = d.get("subject") or []
        subj = subj if isinstance(subj, list) else [subj]
        rows.append({"source": "Internet Archive", "title": d.get("title"), "artist": d.get("creator"),
                     "page": "https://archive.org/details/" + d.get("identifier", ""),
                     "licence_url": d.get("licenseurl"), "seconds": None, "rank": d.get("downloads") or 0,
                     "words": " ".join(map(str, subj + [d.get("title") or ""])), "item": True})
    hip = [r for r in rows if licence_ok(r["licence_url"]) and re.search(r"hip.?hop|beats?\b|instrumental", r["words"], re.I)
           and re.search(r"hip.?hop|rap|boom|trap", r["words"], re.I)]
    print(f"::notice::archive netlabel hip-hop releases with a usable licence {len(hip)}: " + "; ".join(
        f"{r['artist']} - {r['title']} ({licence_ok(r['licence_url'])}, {r['rank']} dl)" for r in hip[:25])[:1800])
    return rows


def macleod() -> list[dict]:
    pieces = json.loads(get("https://incompetech.com/music/royalty-free/pieces.json"))
    genres = {}
    for p in pieces:
        genres[str(p.get("genre"))] = genres.get(str(p.get("genre")), 0) + 1
    print("::notice::macleod genres " + json.dumps(sorted(genres.items(), key=lambda x: -x[1])[:40]))
    print("::notice::macleod sample " + json.dumps(pieces[0])[:800])
    print("::notice::macleod Laser Groove " + json.dumps(next((p for p in pieces if p.get("title") == "Laser Groove"), {}))[:800])
    hh = [p for p in pieces if re.search(r"hip|urban|rap|funk", json.dumps(p), re.I)]
    print("::notice::macleod hip-hop/urban/funk pieces " + str(len(hh)) + ": " + "; ".join(
        f"{p.get('title')} ({p.get('genre')}, {p.get('bpm')} bpm, {p.get('feel')})" for p in hh[:40])[:1800])
    rows = []
    for p in pieces:
        words = " ".join(str(p.get(k) or "") for k in ("genre", "feel", "title", "description"))
        rows.append({"source": "Kevin MacLeod", "title": p.get("title"), "artist": "Kevin MacLeod",
                     "page": "https://incompetech.com/music/royalty-free/index.html?isrc=" + str(p.get("isrc") or ""),
                     "licence_url": "https://creativecommons.org/licenses/by/4.0/",
                     "seconds": seconds(p.get("length")), "rank": 0, "words": words,
                     "genre": p.get("genre"), "bpm": p.get("bpm")})
    return rows


def fma() -> list[dict]:
    rows = []
    for probe in ("https://freemusicarchive.org/genres", "https://freemusicarchive.org/"):
        try:
            text = get(probe).decode("utf-8", "replace")
            links = sorted(set(re.findall(r'href="([^"]*genre[^"]*)"', text, re.I)))
            print(f"::notice::fma {probe}: {len(text)} bytes, genre links " + " ".join(links[:60])[:1500])
        except Exception as e:
            print(f"::notice::fma {probe}: {e}"[:300])
    for genre in ("Trap", "Boom-Bap", "Hip-Hop-Beats"):
        for page in (1, 2, 3):
            url = f"https://freemusicarchive.org/genre/{genre}/?sort=track_interest&d=1&page={page}&pageSize=200"
            try:
                text = get(url).decode("utf-8", "replace")
            except Exception as e:  # a genre that does not exist on FMA is reported, not fatal
                print(f"::notice::fma {genre} page {page}: {e}"[:400])
                break
            infos = re.findall(r"data-track-info='([^']+)'", text) or re.findall(r'data-track-info="([^"]+)"', text)
            if not infos:
                snippet = re.sub(r"\s+", " ", text[:300])
                attrs = sorted(set(re.findall(r"data-[a-z-]+", text)))[:30]
                print(f"::notice::fma {genre} page {page}: no track info in {len(text)} bytes, data attrs "
                      f"{attrs}, starts {snippet}"[:900])
                break
            for raw in infos:
                try:
                    t = json.loads(html.unescape(raw))
                except ValueError:
                    continue
                if page == 1 and not rows:
                    print("fma: track-info keys " + ",".join(sorted(t)), file=sys.stderr)
                lic = t.get("licenseUrl") or t.get("license_url") or t.get("licenseTitle") or ""
                rows.append({"source": "Free Music Archive", "title": t.get("title"), "artist": t.get("artistName"),
                             "page": t.get("url"), "licence_url": lic,
                             "seconds": seconds(t.get("duration") or t.get("length")) or None,
                             "rank": t.get("interest") or t.get("listens") or 0,
                             "words": genre.replace("-", " ") + " " + str(t.get("title") or "")})
    return rows


def producer_beats() -> list[dict]:
    """Producers' own free beats on the Internet Archive (titles like FREE TYPE BEAT), CC BY or CC0.
    Listed for a check of each uploader, since open uploads also carry mislabelled chart records."""
    q = ('mediatype:audio AND (title:"type beat" OR title:"free beat" OR subject:"type beat" OR title:"instrumental" '
         'AND (subject:trap OR subject:"boom bap" OR subject:boombap)) AND licenseurl:*creativecommons.org*')
    params = [("q", q), ("rows", "1000"), ("output", "json"), ("sort[]", "downloads desc")]
    params += [("fl[]", f) for f in ("identifier", "title", "creator", "licenseurl", "downloads", "subject")]
    data = json.loads(get("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(params)))
    rows = []
    for d in data.get("response", {}).get("docs", []):
        subj = d.get("subject") or []
        subj = subj if isinstance(subj, list) else [subj]
        title = str(d.get("title") or "")
        words = " ".join(map(str, subj + [title]))
        if re.search(r"type beat", words, re.I) and not lanes_of(words):
            words += " trap"            # "X type beat" uploads are almost all trap-style instrumentals
        rows.append({"source": "Internet Archive (producer uploads)", "title": title, "artist": d.get("creator"),
                     "page": "https://archive.org/details/" + d.get("identifier", ""),
                     "licence_url": d.get("licenseurl"), "seconds": None, "rank": d.get("downloads") or 0,
                     "words": words})
    return rows


SOURCES = {"ccmixter": ccmixter, "archive": internet_archive, "macleod": macleod, "fma": fma,
           "beats": producer_beats}


def survey(rows: list[dict]) -> dict:
    out = {lane: [] for lane in LANES}
    seen = set()
    for r in sorted(rows, key=lambda r: -float(r.get("rank") or 0)):
        key = (str(r.get("artist")).lower(), str(r.get("title")).lower())
        if key in seen:
            continue
        lic = licence_ok(r.get("licence_url"))
        if not lic:
            continue
        if r.get("seconds") is not None and r["seconds"] and r["seconds"] < MIN_SECONDS:
            continue
        for lane in lanes_of(r.get("words") or ""):
            out[lane].append({**r, "licence": lic})
        seen.add(key)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=sorted(SOURCES), required=True)
    ap.add_argument("--notices", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    try:
        rows = SOURCES[a.source]()
    except Exception as e:
        print(f"::warning::{a.source}: could not read ({type(e).__name__}: {e})"[:900])
        return 0
    lic_counts = {}
    for r in rows:
        lic_counts[licence_ok(r.get("licence_url")) or "not usable"] = lic_counts.get(
            licence_ok(r.get("licence_url")) or "not usable", 0) + 1
    result = survey(rows)
    print(("::notice::" if a.notices else "") + f"{a.source}: {len(rows)} rows read, licences {lic_counts}")
    for lane, items in result.items():
        top = "; ".join(f"{i['artist']} - {i['title']} ({i['licence']}, {i['rank']})" for i in items[:8])
        line = f"{a.source} {lane}: {len(items)} usable. Top: {top}"
        print(("::notice::" if a.notices else "") + line[:1500])
    if a.out:
        with open(a.out, "w") as f:
            json.dump({"rows_read": len(rows), "licences": lic_counts, "lanes": result}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())

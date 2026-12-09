#!/usr/bin/env python3
"""Build assets/geo/ak-gazetteer.json, the checked-in list of Alaska places every map draws from.

Owner, December 9th, 2026: maps must be geographically correct (a map put Nikiski on the wrong
shore of Cook Inlet). Every labeled place on a map now comes from this gazetteer, and every
position in it comes from one named public source:

    U.S. Geological Survey, Geographic Names Information System (GNIS), Domestic Names, Alaska,
    https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/DomesticNames/DomesticNames_AK_Text.zip
    (Text/DomesticNames_AK.txt, release of November 2nd, 2026, NAD83 decimal degrees, the
    feature's primary point).

Nothing here is typed by hand except which GNIS feature ids to take, the display name where GNIS
spells it differently, and the extent rule for areas. To add a place, add its GNIS feature id
below and rebuild:

    curl -sSLO https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/DomesticNames/DomesticNames_AK_Text.zip
    unzip DomesticNames_AK_Text.zip -d gnis
    python3 scripts/gazetteer_build.py gnis/Text/DomesticNames_AK.txt

A point (a town, a base, a cape, a summit) is drawn at its GNIS point. An area (a bay, a sound, a
river, an island, a peninsula, a sea) has no single point, so its label may sit anywhere inside
`extent`, the box around the GNIS points of the feature itself and of the named GNIS features
that bound it (`extent_from`), widened by `margin_km`. scripts/geo_check.py does the checking.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "assets" / "geo" / "ak-gazetteer.json"
SOURCE = {
    "name": "U.S. Geological Survey, Geographic Names Information System (GNIS), Domestic Names, Alaska",
    "url": "https://prd-tnm.s3.amazonaws.com/StagedProducts/GeographicNames/DomesticNames/DomesticNames_AK_Text.zip",
    "file": "Text/DomesticNames_AK.txt",
    "release": "2026-11-02",
    "retrieved": "2026-12-09",
    "datum": "NAD83, decimal degrees, the feature's primary point (prim_lat_dec, prim_long_dec)",
}

# (GNIS feature id, display name or None for the GNIS name, aliases)
POINTS = [
    (1398242, None, []), (1401958, None, []), (1404263, None, []), (1411788, None, []),
    (1407737, None, []), (1413299, None, []), (1414025, None, []), (1413141, None, []),
    (1414598, None, []), (1412465, None, []), (1404875, None, ["Kodiak City"]), (1414736, None, []),
    (1423039, None, []), (1424228, None, []), (1415843, None, []), (1421215, None, []),
    (1398908, None, []), (1407125, None, []), (1413378, None, []),
    (1398635, None, ["Utqiagvik", "Barrow"]), (1408327, None, []), (1866941, None, []),
    (1419424, None, []), (1419726, None, []), (1401203, None, []), (1404738, None, []),
    (1406798, None, []), (1402457, None, []), (1411046, None, []), (1401104, None, []),
    (1403275, None, []), (1410591, None, []), (1415757, None, []), (1422161, None, []),
    (1408110, None, []), (1411728, None, []), (1404349, None, []), (1402276, None, []),
    (1417703, None, ["Eielson AFB", "Eielson"]),
    (2813905, "Joint Base Elmendorf-Richardson", ["JBER", "Elmendorf"]),
    (2512408, None, ["Clear SFS", "Clear"]), (1418109, None, []), (1420670, None, []),
    # Cook Inlet and the Kenai Peninsula
    (1416651, None, []), (1865548, None, []), (1414206, None, []), (1413283, None, []),
    (1413634, None, []), (1414063, None, []), (1421192, None, []), (1417076, None, []),
    (1412797, None, []), (1417063, None, []), (1412516, None, []), (1413937, None, []),
    (1412986, None, []), (1413800, None, []), (1422645, None, []), (1419700, None, []),
    (1414259, None, []), (1412955, None, []), (1413783, None, []), (1412719, None, []),
    # Anchorage and the Mat-Su
    (1401545, None, []), (1400378, None, []), (1401727, None, []), (1404853, None, []),
    (1865561, None, []), (1417146, None, []), (1416613, None, []), (1866933, None, []),
    (1866975, None, []), (1410456, None, []),
    # elsewhere
    (1409106, None, []), (1402463, None, []), (1406940, None, []), (1407230, None, []),
    (1406131, None, []), (1410629, None, []), (1419074, None, []),
    (1397640, None, []), (1408093, None, []), (1399894, None, []), (1399849, None, []),
    # summits
    (1414314, "Denali", ["Mount McKinley"]), (1419236, None, ["Shishaldin"]),
    (1414051, None, ["Spurr"]), (1413853, None, ["Redoubt"]), (1413180, None, ["Iliamna"]),
    (1410444, None, ["Sleeping Lady"]),
]

# (GNIS feature id, display name or None, aliases, GNIS ids that bound it, margin in km)
AREAS = [
    (1400652, None, [], [1404854, 1415450, 1413248, 1419700, 1414259, 1412955, 1413271,
                         1413783, 1413259], 15),
    (1404854, None, [], [1416771, 1404853, 1401727], 8),
    (1415450, None, [], [1422645, 1422161, 1413783], 8),
    (1413248, None, [], [1413141, 1413937], 10),
    (1404582, "Kenai Peninsula", [], [1413783, 1422645, 1414598, 1412986, 1413141, 1416651,
                                      1412719, 1415757], 15),
    (1413302, None, [], [1414025, 1414063, 1421192, 1423027], 8),
    (1416406, None, [], [1410591], 15),
    (1406051, None, [], [1407737, 1410456], 10),
    (1424654, None, [], [1415757, 1412465, 1421215, 1397640], 15),
    (1418276, None, [], [1401203, 1406798, 1404738, 1419074, 1399849], 25),
    (1404877, None, [], [1404875, 1399847, 1411478, 1409620], 30),
    (1411540, None, [], [1419236], 40),
    (1408970, None, [], [1402463, 1409106], 40),
    (1397822, None, [], [1418109, 1419424, 1411540], 150),
    (1413259, None, [], [], 12),
    (1412553, None, [], [], 8),
    (1412459, None, [], [], 6),
    (1413301, None, [], [1421192, 1417076], 40),
    (1416412, None, [], [1402457, 1402276, 1410629], 40),
    (1416402, None, [], [1398908, 1406131], 40),
    (1413097, None, [], [1404875, 1421215, 1414598, 1397640], 300),
    (1397835, None, [], [1407125, 1419424, 1408970, 1418276], 200),
    (1398774, None, [], [1408093, 1404349, 1412442], 150),
    (1412788, None, [], [1408110, 1399894, 1411728, 1408093], 150),
]


def read_gnis(path: Path) -> dict[int, dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        rows = csv.DictReader(fh, delimiter="|")
        return {int(r["feature_id"]): r for r in rows if r.get("state_name") == "Alaska"}


def entry(row: dict, name: str | None, aliases: list[str]) -> dict:
    out = {"name": name or row["feature_name"], "gnis_id": int(row["feature_id"]),
           "class": row["feature_class"], "county": row["county_name"],
           "lat": round(float(row["prim_lat_dec"]), 7), "lon": round(float(row["prim_long_dec"]), 7)}
    if name and name != row["feature_name"]:
        out["gnis_name"] = row["feature_name"]
    if aliases:
        out["aliases"] = aliases
    return out


def build(gnis: dict[int, dict]) -> dict:
    missing = [fid for fid, *_ in POINTS + AREAS if fid not in gnis]
    missing += [a for *_, bounds, _m in AREAS for a in bounds if a not in gnis]
    if missing:
        raise SystemExit(f"GNIS ids not in the file: {sorted(set(missing))}")
    places = []
    for fid, name, aliases in POINTS:
        places.append(dict(entry(gnis[fid], name, aliases), kind="point"))
    for fid, name, aliases, bounds, margin in AREAS:
        e = dict(entry(gnis[fid], name, aliases), kind="area")
        pts = [(e["lon"], e["lat"])] + [(float(gnis[b]["prim_long_dec"]), float(gnis[b]["prim_lat_dec"]))
                                        for b in bounds]
        e["extent"] = [round(min(p[0] for p in pts), 7), round(min(p[1] for p in pts), 7),
                       round(max(p[0] for p in pts), 7), round(max(p[1] for p in pts), 7)]
        e["extent_from"] = bounds
        e["margin_km"] = margin
        places.append(e)
    names = {}
    for p in places:
        for n in [p["name"], *p.get("aliases", [])]:
            if n.lower() in names:
                raise SystemExit(f"two places answer to {n!r}")
            names[n.lower()] = p["gnis_id"]
    return {"_source": SOURCE,
            "_note": "Built by scripts/gazetteer_build.py from the GNIS file named in _source. Never "
                     "edit a position by hand. A point is drawn at lat/lon. An area's label sits inside "
                     "extent [west, south, east, north], widened by margin_km. scripts/geo_check.py "
                     "checks every map against this file.",
            "places": sorted(places, key=lambda p: p["name"])}


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    doc = build(read_gnis(Path(argv[0])))
    OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUT.relative_to(REPO)}: {len(doc['places'])} places")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

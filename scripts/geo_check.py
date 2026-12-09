#!/usr/bin/env python3
"""Maps must be geographically correct (owner, December 9th, 2026).

A map put Nikiski on the wrong shore of Cook Inlet. Nikiski is on the east shore, on the Kenai
Peninsula, at 60.69 N 151.29 W (USGS GNIS feature 1416651). From now on a map's places are never
placed by hand or by eye, and never painted by an image model:

  1. Every labeled place comes from assets/geo/ak-gazetteer.json, built from USGS GNIS by
     scripts/gazetteer_build.py. A place that isn't there can't be labeled until it is added from
     GNIS.
  2. Every place is plotted through a declared projection (`plot` below, AKGeo.place in slide
     code, a map pin's `place` in the video kit). The map declares that projection and each label's
     drawn point, and this script projects the gazetteer point itself and refuses a label drawn
     away from it: a point more than POINT_TOL_KM and POINT_TOL_PX off, an area's label outside
     the area's extent.
  3. A map is code. A request to an image model for a picture of a map is refused
     (`prompt_problems`, called by scripts/paid_outputs.py on every image request).

The map declaration (map.json beside a still, window.__akMap on a carousel slide, the velocity
post's `map`):

    {"projection": {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0],
                    "scale": 1886.74, "translate": [639.6, 1609.3]},
     "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": 595.4, "y": -436.5}]}

`type` is conicEqualArea (d3.geoConicEqualArea, the house projection in assets/js/akgeo.js,
scale and translate as d3 reports them) or plan (an equirectangular plan scaled by cos(lat0),
north up: x = x0 + (lon - lon0) * cos(lat0) * k, y = y0 - (lat - lat0) * k, AKDAY.plan's form).

    python3 scripts/geo_check.py plot --projection '<json>' --place Nikiski --place Kenai
    python3 scripts/geo_check.py check out/velocity/<edition>/map.json
    python3 scripts/geo_check.py svg art.svg --map map.json
    python3 scripts/geo_check.py prompt "<an image prompt>"
    python3 scripts/geo_check.py tables       # the place tables in assets/js and alaska-places.json
    python3 scripts/geo_check.py --self-test
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GAZETTEER = REPO / "assets" / "geo" / "ak-gazetteer.json"
POINT_TOL_KM = 6.0    # a label's point may sit this far from GNIS (a town's spread, a plant beside it)
POINT_TOL_PX = 4.0    # and is never refused for less than this on screen (a statewide map)
EARTH_KM = 6371.0088
KM_PER_DEG = math.pi * EARTH_KM / 180


class MapRefused(ValueError):
    pass


# ------------------------------------------------------------------ the gazetteer


@lru_cache(maxsize=1)
def gazetteer() -> dict:
    return json.loads(GAZETTEER.read_text())


def norm(s: str) -> str:
    s = re.sub(r"[‘’'`.]", "", str(s or "")).lower()
    s = s.replace("ġ", "g")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s).split())


@lru_cache(maxsize=1)
def _index() -> dict:
    out = {}
    for p in gazetteer()["places"]:
        for n in [p["name"], p.get("gnis_name", ""), *p.get("aliases", [])]:
            if n:
                out.setdefault(norm(n), p)
    return out


def lookup(name: str) -> dict | None:
    return _index().get(norm(name))


def km(lon1: float, lat1: float, lon2: float, lat2: float) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_KM * math.asin(min(1.0, math.sqrt(a)))


def in_area(place: dict, lon: float, lat: float) -> bool:
    w, s, e, n = place["extent"]
    m = float(place.get("margin_km", 0))
    dlat = m / KM_PER_DEG
    dlon = m / (KM_PER_DEG * max(0.2, math.cos(math.radians((s + n) / 2))))
    return (w - dlon) <= lon <= (e + dlon) and (s - dlat) <= lat <= (n + dlat)


# ------------------------------------------------------------------ projections


def projector(spec: dict):
    """(forward(lon, lat) -> (x, y), inverse(x, y) -> (lon, lat)) for a declared projection."""
    kind = str((spec or {}).get("type") or "")
    if kind == "conicEqualArea":
        p0, p1 = (math.radians(float(v)) for v in (spec.get("parallels") or [55, 65]))
        rot = spec.get("rotate") or [154, 0]
        if len(rot) > 1 and float(rot[1]) != 0:
            raise MapRefused("conicEqualArea: only a longitude rotation is supported")
        dl = math.radians(float(rot[0]))
        k = float(spec["scale"])
        tx, ty = (float(v) for v in spec["translate"])
        sy0 = math.sin(p0)
        n = (sy0 + math.sin(p1)) / 2
        c = 1 + sy0 * (2 * n - sy0)
        r0 = math.sqrt(c) / n
        # d3.geoConicEqualArea's default center is [0, 33.6442]: that point lands on translate
        ctr = spec.get("center") or [0, 33.6442]
        if float(ctr[0]) != 0:
            raise MapRefused("conicEqualArea: only a latitude center is supported")
        yc = r0 - math.sqrt(c - 2 * n * math.sin(math.radians(float(ctr[1])))) / n

        def fwd(lon, lat):
            lam = math.radians(float(lon)) + dl
            if lam > math.pi:
                lam -= 2 * math.pi
            elif lam < -math.pi:
                lam += 2 * math.pi
            r = math.sqrt(c - 2 * n * math.sin(math.radians(float(lat)))) / n
            x, y = r * math.sin(lam * n), r0 - r * math.cos(lam * n)
            return tx + k * x, ty - k * (y - yc)

        def inv(x, y):
            px, py = (float(x) - tx) / k, yc - (float(y) - ty) / k
            r0y = r0 - py
            lam = math.atan2(px, abs(r0y)) * math.copysign(1, r0y)
            if r0y * n < 0:
                lam -= math.pi * math.copysign(1, px) * math.copysign(1, r0y)
            lam /= n
            s = (c - (px * px + r0y * r0y) * n * n) / (2 * n)
            phi = math.asin(max(-1.0, min(1.0, s)))
            lon = math.degrees(lam - dl)
            lon = (lon + 180) % 360 - 180
            return lon, math.degrees(phi)

        return fwd, inv
    if kind == "plan":
        lon0, lat0 = float(spec["lon0"]), float(spec["lat0"])
        k, x0, y0 = float(spec["k"]), float(spec["x0"]), float(spec["y0"])
        cl = math.cos(math.radians(lat0))

        def fwd(lon, lat):
            return x0 + (float(lon) - lon0) * cl * k, y0 - (float(lat) - lat0) * k

        def inv(x, y):
            return lon0 + (float(x) - x0) / (cl * k), lat0 - (float(y) - y0) / k

        return fwd, inv
    raise MapRefused(f"the map declares no projection this check knows ({kind or 'none'}). "
                     "Use conicEqualArea (AKGeo) or plan")


def plot(spec: dict, names: list[str]) -> list[dict]:
    """The only way a place gets its spot: the gazetteer point through the map's projection."""
    fwd, _ = projector(spec)
    out = []
    for name in names:
        p = lookup(name)
        if not p:
            raise MapRefused(f"{name} is not in assets/geo/ak-gazetteer.json (add it from GNIS first)")
        x, y = fwd(p["lon"], p["lat"])
        out.append({"place": p["name"], "gnis_id": p["gnis_id"], "kind": p["kind"],
                    "x": round(x, 2), "y": round(y, 2)})
    return out


# ------------------------------------------------------------------ checks


def where(p: dict) -> str:
    return f"{abs(p['lat']):.2f} {'N' if p['lat'] >= 0 else 'S'} {abs(p['lon']):.2f} {'W' if p['lon'] < 0 else 'E'}"


def label_problem(fwd, inv, label: dict) -> str | None:
    name = str(label.get("place") or label.get("text") or "").strip()
    p = lookup(name)
    if not p:
        return (f"{name or 'a label'} is not in assets/geo/ak-gazetteer.json, so where it goes can't be "
                "checked. Add it from USGS GNIS with scripts/gazetteer_build.py, or leave it off the map")
    text = str(label.get("text") or "").strip()
    if text and lookup(text) is not None and lookup(text)["gnis_id"] != p["gnis_id"]:
        return f"the label reads {text!r} but is declared as {p['name']}"
    try:
        x, y = float(label["x"]), float(label["y"])
    except (KeyError, TypeError, ValueError):
        return f"{p['name']} has no drawn x and y, so its position can't be checked"
    lon, lat = inv(x, y)
    if p["kind"] == "area":
        if not in_area(p, lon, lat):
            return (f"{p['name']}'s label is drawn at {abs(lat):.2f} N {abs(lon):.2f} W, outside "
                    f"{p['name']} (GNIS {p['gnis_id']} and the features that bound it)")
        return None
    gx, gy = fwd(p["lon"], p["lat"])
    off_px = math.hypot(x - gx, y - gy)
    off_km = km(lon, lat, p["lon"], p["lat"])
    if off_km > POINT_TOL_KM and off_px > POINT_TOL_PX:
        bearing = math.degrees(math.atan2((lon - p["lon"]) * math.cos(math.radians(p["lat"])), lat - p["lat"])) % 360
        side = "NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW N".split()[int(((bearing - 11.25) % 360) // 22.5)]
        return (f"{p['name']} is drawn {off_km:.0f} km {side} of where USGS GNIS puts it ({where(p)}, "
                f"feature {p['gnis_id']}): plot it through the map's projection with geo_check.py plot "
                f"or AKGeo.place, never by hand (it belongs at x {gx:.1f}, y {gy:.1f})")
    return None


def map_problems(m: dict) -> list[str]:
    """Everything wrong with a declared map: no projection, a place not in the gazetteer, a label
    drawn away from its projected point."""
    if not isinstance(m, dict):
        return ["the map declaration is not an object"]
    try:
        fwd, inv = projector(m.get("projection") or {})
    except (MapRefused, KeyError, TypeError, ValueError) as e:
        return [str(e) if isinstance(e, MapRefused) else f"the map's projection is incomplete ({e})"]
    labels = m.get("labels") or []
    if not labels:
        return ["the map declares no labels (a map that names no place needs no declaration)"]
    out = []
    for lab in labels:
        prob = label_problem(fwd, inv, lab)
        if prob:
            out.append(prob)
    return out


def _text_of(el) -> str:
    return " ".join("".join(el.itertext()).split())


def svg_problems(svg: str, m: dict | None = None) -> list[str]:
    """A coded map drawn as SVG: every <text> that names a gazetteer place carries data-place, and
    its drawn point (data-x/data-y, else x/y) is checked against the map's projection. A place
    label without data-place was placed by hand."""
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as e:
        return [f"the SVG doesn't parse ({e})"]
    ns = "{http://www.w3.org/2000/svg}"
    if m is None:
        raw = root.get("data-map")
        m = json.loads(raw) if raw else None
    labels, out = [], []
    parents = {c: p for p in root.iter() for c in p}
    for el in root.iter():
        if el.tag not in ("text", ns + "text"):
            continue
        text = _text_of(el)
        place = el.get("data-place")
        if not place:
            if lookup(text):
                out.append(f"the label {text!r} names a place but carries no data-place, so it was placed "
                           "by hand. Plot it with geo_check.py plot and mark it data-place")
            continue
        x, y = el.get("data-x") or el.get("x"), el.get("data-y") or el.get("y")
        a = parents.get(el)
        moved = False
        while a is not None:
            if a.get("transform"):
                moved = True
            a = parents.get(a)
        if moved and not el.get("data-x"):
            out.append(f"{place}'s label sits inside a transformed group: give it data-x and data-y in map "
                       "coordinates")
            continue
        labels.append({"place": place, "text": text, "x": x, "y": y})
    if labels:
        if not m:
            out.append("the SVG labels places but declares no map (data-map on the root, or --map)")
        else:
            out += map_problems(dict(m, labels=labels))
    return out


MAP_WORDS = re.compile(
    r"\b(maps?|mapped|cartograph\w*|atlas|gazetteer|topograph\w*|locator|"
    r"(aerial|satellite|overhead|top[- ]down|bird'?s[- ]eye|orbital) (view|image|photo|shot|perspective)|"
    r"coast ?lines?|shore ?lines?|(location|position)s? of|pinned|pins? (on|marking)|"
    r"(labeled|labelled) (towns?|places?|cities|communities|villages|sites?)|"
    r"(north|south|east|west)(east|west)? of|across the (inlet|sound|bay|river|strait)|"
    r"(east|west|north|south)(ern)? (shore|side|bank|coast) of)\b", re.I)


def prompt_problems(text: str) -> list[str]:
    """An image model asked to paint a map, a view from above, or where places sit. A map is code."""
    hits = sorted({m.group(0).lower() for m in MAP_WORDS.finditer(str(text or ""))})
    if not hits:
        return []
    return [f"an AI image that depicts a map or where places sit is refused (the prompt says: "
            f"{', '.join(hits[:4])}). Draw the map as code from assets/geo/ak-gazetteer.json through "
            "scripts/geo_check.py (owner, December 9th, 2026)"]


# ------------------------------------------------------------------ the place tables in the repo

TABLE_ROW = re.compile(r"""['"]?([A-Za-z][A-Za-z_ ]*?)['"]?\s*:\s*\[\s*(-1[0-9]{2}(?:\.[0-9]+)?)\s*,\s*([0-9]{2}(?:\.[0-9]+)?)\s*\]""")


def _words(key: str) -> str:
    return norm(re.sub(r"(?<=[a-z])(?=[A-Z])", " ", key).replace("_", " "))


def tables_problems(root: Path = REPO) -> list[str]:
    """Every named [lon, lat] in assets/js and every place in assets/geo/alaska-places.json that the
    gazetteer knows must agree with it: a hand-typed coordinate is how a town lands on the wrong
    shore."""
    out = []
    for js in sorted((root / "assets" / "js").glob("*.js")):
        for m in TABLE_ROW.finditer(js.read_text(errors="replace")):
            p = lookup(_words(m.group(1)))
            if not p or p["kind"] != "point":
                continue
            lon, lat = float(m.group(2)), float(m.group(3))
            d = km(lon, lat, p["lon"], p["lat"])
            if d > POINT_TOL_KM:
                out.append(f"{js.relative_to(root)}: {m.group(1)} is at {lat:.3f} N {abs(lon):.3f} W, "
                           f"{d:.0f} km from USGS GNIS ({where(p)}, feature {p['gnis_id']})")
    places = root / "assets" / "geo" / "alaska-places.json"
    if places.is_file():
        for q in json.loads(places.read_text()).get("places") or []:
            p = lookup(q.get("name", ""))
            if not p or p["kind"] != "point":
                continue
            d = km(float(q["lon"]), float(q["lat"]), p["lon"], p["lat"])
            if d > POINT_TOL_KM:
                out.append(f"assets/geo/alaska-places.json: {q['name']} is {d:.0f} km from USGS GNIS "
                           f"({where(p)}, feature {p['gnis_id']})")
    return out


# ------------------------------------------------------------------ the carousel deck contract


def deck_problems(rec: dict) -> list[str]:
    """One rendered carousel slide (render.py's record): a declared window.__akMap is checked, and a
    slide that loaded geographic data may not print a place label it didn't declare."""
    out = []
    m = rec.get("map")
    declared = set()
    if m:
        labels = []
        for e in m.get("places") or m.get("labels") or []:
            at = e.get("at") or [e.get("x"), e.get("y")]
            labels.append({"place": e.get("place"), "text": e.get("label") or e.get("text") or "",
                           "x": at[0] if at else None, "y": at[1] if at else None})
            p = lookup(str(e.get("place") or ""))
            if p:
                declared.add(p["gnis_id"])
        out += map_problems({"projection": m.get("projection"), "labels": labels})
    if rec.get("geo_loaded") or m:
        seen = set()
        for t in rec.get("text_nodes") or []:
            p = lookup(t.get("text") or "")
            if p and p["gnis_id"] not in declared and p["name"] not in seen:
                seen.add(p["name"])
                out.append(f"the slide draws geography and prints the place label {p['name']!r} without "
                           "declaring it in window.__akMap (place it with AKGeo.place so it is plotted "
                           "from the gazetteer)")
    return out


# ------------------------------------------------------------------ the video kit


def kit_problems(kit: dict, resolve: bool = False) -> list[str]:
    """A video-kit map pin names its gazetteer place and gets its lon and lat from it. A chip that
    prints a place name in a scene with a map is a hand-placed label. With resolve, fills each
    pin's lon and lat from the gazetteer in place."""
    out = []
    for sid, scene in (kit.get("scenes") or {}).items():
        maps = {p.get("id") for p in scene.get("props") or [] if p.get("type") == "map"}
        if not maps:
            continue
        for e in scene.get("events") or []:
            if e.get("prop") not in maps or e.get("act") != "pin":
                continue
            args = e.setdefault("args", {}) if resolve else (e.get("args") or {})
            name = str(args.get("place") or "")
            p = lookup(name) if name else None
            if not p:
                out.append(f"scene {sid}: a map pin needs a place from assets/geo/ak-gazetteer.json "
                           f"(got {name or 'none'}), never a typed lon and lat")
                continue
            if p["kind"] == "area":
                ok = "lon" not in args or in_area(p, float(args["lon"]), float(args["lat"]))
            else:
                ok = "lon" not in args or km(float(args["lon"]), float(args["lat"]), p["lon"], p["lat"]) <= POINT_TOL_KM
            if not ok:
                out.append(f"scene {sid}: the pin for {p['name']} is typed at {args.get('lat')}, {args.get('lon')}, "
                           f"away from USGS GNIS ({where(p)}). Leave lon and lat out and name the place")
                continue
            if resolve:
                args["lon"], args["lat"] = p["lon"], p["lat"]
                args.setdefault("label", p["name"])
        for prop in scene.get("props") or []:
            if prop.get("type") == "chip" and lookup(str((prop.get("args") or {}).get("text") or "")):
                out.append(f"scene {sid}: the chip {prop['args']['text']!r} labels a place beside a map by hand. "
                           "Give the pin a label instead, which the map draws at the projected point")
    return out


# ------------------------------------------------------------------ CLI and self-test


def self_test() -> int:
    fails = []

    def ok(cond, msg):
        print(("ok   " if cond else "FAIL ") + msg)
        if not cond:
            fails.append(msg)

    g = gazetteer()
    ok("GNIS" in g["_source"]["name"] and g["_source"]["url"].startswith("https://"), "the gazetteer names its public source")
    nk = lookup("Nikiski")
    ok(nk and nk["gnis_id"] == 1416651 and abs(nk["lat"] - 60.6903) < 0.001 and abs(nk["lon"] + 151.2889) < 0.001,
       "Nikiski is GNIS 1416651 at 60.69 N 151.29 W, on the Kenai Peninsula")
    ok(nk["county"] == "Kenai Peninsula", "GNIS files Nikiski in the Kenai Peninsula Borough")
    ok(lookup("utqiagvik") and lookup("Barrow") and lookup("JBER"), "aliases answer (Utqiagvik, Barrow, JBER)")
    # the house projection agrees with d3.geoConicEqualArea (values from d3 v7 in node)
    spec = {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "scale": 2400, "translate": [540, 675]}
    fwd, inv = projector(spec)
    for (lon, lat), (x, y) in [((-151.2888889, 60.6902778), (595.3663102847161, -436.4849349450851)),
                               ((-165.4063889, 64.5011111), (335.49555058525925, -613.0321458323206)),
                               ((-134.4197222, 58.3019444), (963.3856391229208, -397.81802897147963))]:
        px, py = fwd(lon, lat)
        ilon, ilat = inv(px, py)
        ok(abs(px - x) < 1e-6 and abs(py - y) < 1e-6 and abs(ilon - lon) < 1e-7 and abs(ilat - lat) < 1e-7,
           f"conicEqualArea matches d3 and inverts at {lat:.2f} N {abs(lon):.2f} W")
    # Cook Inlet at a readable zoom: the full state fitted to 1080 x 1350, zoomed 8x on Kenai
    z = dict(spec, scale=1886.7420198661114 * 8, translate=[0, 0])
    f0, _ = projector(z)
    kx, ky = f0(-151.2583333, 60.5544444)
    z["translate"] = [540 - kx, 675 - ky]
    right = plot(z, ["Nikiski", "Cook Inlet"])
    m = {"projection": z, "labels": [{"place": "Nikiski", "text": "NIKISKI", "x": right[0]["x"], "y": right[0]["y"]}]}
    ok(map_problems(m) == [], "Nikiski plotted through the projection passes")
    fw, iv = projector(z)
    wx, wy = fw(-151.80, 60.70)   # the west shore, across the inlet
    bad = map_problems({"projection": z, "labels": [{"place": "Nikiski", "text": "Nikiski", "x": wx, "y": wy}]})
    ok(bad and "km" in bad[0] and "W" in bad[0].split("km")[1][:5], "Nikiski on the west shore of Cook Inlet is refused, named as west of GNIS")
    ix, iy = fw(-151.9, 60.3)
    ok(map_problems({"projection": z, "labels": [{"place": "Cook Inlet", "x": ix, "y": iy}]}) == [],
       "a Cook Inlet label mid-inlet passes")
    px_, py_ = fw(-147.0, 60.6)
    ok(map_problems({"projection": z, "labels": [{"place": "Cook Inlet", "x": px_, "y": py_}]}) != [],
       "a Cook Inlet label in Prince William Sound is refused")
    ok(map_problems({"projection": z, "labels": [{"place": "Port Nowhere", "x": 1, "y": 1}]}) != [],
       "a place not in the gazetteer is refused")
    ok(map_problems({"labels": [{"place": "Nikiski", "x": 1, "y": 1}]}) != [], "a map with no projection is refused")
    ok(map_problems({"projection": z, "labels": [{"place": "Nikiski", "text": "Kenai", "x": right[0]["x"], "y": right[0]["y"]}]}) != [],
       "a label whose words name another place is refused")
    # plan projection
    plan = {"type": "plan", "lon0": -151.0, "lat0": 60.9, "k": 400, "x0": 540, "y0": 675}
    fp, ip = projector(plan)
    lo, la = ip(*fp(-151.2888889, 60.6902778))
    ok(abs(lo + 151.2888889) < 1e-9 and abs(la - 60.6902778) < 1e-9, "the plan projection inverts")
    # SVG
    nx, ny = right[0]["x"], right[0]["y"]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" data-map=\'{json.dumps({"projection": z})}\'>'
           f'<text data-place="Nikiski" x="{nx}" y="{ny}">NIKISKI</text></svg>')
    ok(svg_problems(svg) == [], "an SVG label marked data-place at its projected point passes")
    ok(svg_problems(svg.replace(f'x="{nx}"', f'x="{wx}"').replace(f'y="{ny}"', f'y="{wy}"')) != [],
       "an SVG label on the wrong shore is refused")
    ok(svg_problems('<svg xmlns="http://www.w3.org/2000/svg"><text x="5" y="5">Nikiski</text></svg>') != [],
       "an SVG place label with no data-place (placed by hand) is refused")
    # prompts
    ok(prompt_problems("A painted map of Cook Inlet with Nikiski and Beluga labeled"), "a painted map prompt is refused")
    ok(prompt_problems("satellite view of the Kenai Peninsula coastline"), "a satellite view prompt is refused")
    ok(prompt_problems("Nikiski on the west shore of Cook Inlet at dawn"), "a prompt placing a town on a shore is refused")
    ok(prompt_problems("A welder in a hard hat checks a power cable reel in a warehouse") == [], "a prompt with no geography passes")
    ok(prompt_problems("the 2027 roadmap on a whiteboard") == [], "roadmap is not a map")
    # video kit
    kit = {"scenes": {"s": {"props": [{"id": "m", "type": "map"}], "events": [
        {"prop": "m", "act": "pin", "at": {"s": 1}, "args": {"place": "Nikiski"}}]}}}
    ok(kit_problems(kit, resolve=True) == [] and kit["scenes"]["s"]["events"][0]["args"]["lon"] == nk["lon"],
       "a kit pin named Nikiski gets GNIS lon and lat")
    typed = {"scenes": {"s": {"props": [{"id": "m", "type": "map"}], "events": [
        {"prop": "m", "act": "pin", "at": {"s": 1}, "args": {"place": "Nikiski", "lon": -151.80, "lat": 60.70}}]}}}
    ok(kit_problems(typed) != [], "a kit pin typed on the west shore is refused")
    ok(kit_problems({"scenes": {"s": {"props": [{"id": "m", "type": "map"}], "events": [
        {"prop": "m", "act": "pin", "args": {"lon": -151.3, "lat": 60.7}}]}}}) != [], "a kit pin with no place is refused")
    ok(kit_problems({"scenes": {"s": {"props": [{"id": "m", "type": "map"}, {"id": "c", "type": "chip", "args": {"text": "Nikiski"}}],
                                      "events": []}}}) != [], "a chip naming a place beside a map is refused")
    # the deck contract
    rec = {"map": {"projection": z, "places": [{"place": "Nikiski", "at": [nx, ny], "label": "NIKISKI"}]},
           "text_nodes": [{"text": "NIKISKI"}, {"text": "Kenai"}], "geo_loaded": True}
    got = deck_problems(rec)
    ok(len(got) == 1 and "Kenai" in got[0], "a deck slide's undeclared place label is refused, a declared one passes")
    ok(deck_problems({"text_nodes": [{"text": "Kenai"}]}) == [], "a slide with no geography is not judged")
    # the repo's own tables
    probs = tables_problems()
    ok(probs == [], "every named [lon, lat] in assets/js and alaska-places.json agrees with GNIS"
       + ("" if not probs else ": " + " | ".join(probs[:3])))
    print(f"geo_check self-test: {'OK' if not fails else str(len(fails)) + ' failing'}")
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("plot")
    p.add_argument("--projection", required=True)
    p.add_argument("--place", action="append", required=True)
    c = sub.add_parser("check")
    c.add_argument("map")
    s = sub.add_parser("svg")
    s.add_argument("svg")
    s.add_argument("--map")
    q = sub.add_parser("prompt")
    q.add_argument("text")
    sub.add_parser("tables")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if a.cmd == "plot":
        try:
            print(json.dumps(plot(json.loads(a.projection), a.place), indent=1))
        except MapRefused as e:
            print(f"REFUSED: {e}", file=sys.stderr)
            return 1
        return 0
    if a.cmd == "check":
        probs = map_problems(json.loads(Path(a.map).read_text()))
    elif a.cmd == "svg":
        probs = svg_problems(Path(a.svg).read_text(), json.loads(Path(a.map).read_text()) if a.map else None)
    elif a.cmd == "prompt":
        probs = prompt_problems(a.text)
    elif a.cmd == "tables":
        probs = tables_problems()
    else:
        ap.print_help()
        return 2
    for x in probs:
        print(f"REFUSED: {x}")
    if not probs:
        print("OK")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""s3-b checks: writes map.json (first frame) and map_last.json (last frame) for geo_check, and measures the
2 mile ring the component draws against true 2 mile points at both zooms (spherical, as d3's projection)."""
import json, math, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
MAP_W, MAP_X, MAP_Y = 39907.410675565625, -24601.400785029175, -12124.635652330013
OX, OY = 470, 760
WF = (-151.7875, 60.7630556)
R_KM = 3.21869
RE = 6371.0088
plan = json.loads((HERE / "scene_plan.json").read_text())
sh = [s for b in plan["beats"] for l in b["lines"] for s in l["shots"] if s["shot_id"] == "s3-b"][0]
f0 = round(sh["start_s"] * 30)
f1 = round((sh["start_s"] + sh["duration_s"]) * 30) - 1
dur = (sh["start_s"] + sh["duration_s"]) * 30 - sh["start_s"] * 30

def ease(t):
    t = max(0, min(1, t)); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

def zoom(frame):
    t = (frame - sh["start_s"] * 30) / max(1, round(dur))
    return 1.0 + 0.35 * ease(t)

def albers(lon, lat, K, tx, ty):
    p1, p2 = math.radians(55), math.radians(65)
    n = (math.sin(p1) + math.sin(p2)) / 2
    C = math.cos(p1) ** 2 + 2 * n * math.sin(p1)
    r0 = math.sqrt(C) / n  # center lat 0 then rotated center [0,50]
    lam = math.radians(lon + 154)
    phi = math.radians(lat)
    rho = math.sqrt(C - 2 * n * math.sin(phi)) / n
    rho0 = math.sqrt(C - 2 * n * math.sin(math.radians(50))) / n
    x = rho * math.sin(n * lam)
    y = rho0 - rho * math.cos(n * lam)
    return tx + K * x, ty - K * y

def dest(lon, lat, brg, d):
    p, l, b, a = math.radians(lat), math.radians(lon), math.radians(brg), d / RE
    p2 = math.asin(math.sin(p) * math.cos(a) + math.cos(p) * math.sin(a) * math.cos(b))
    l2 = l + math.atan2(math.sin(b) * math.sin(a) * math.cos(p), math.cos(a) - math.sin(p) * math.sin(p2))
    return math.degrees(l2), math.degrees(p2)

out = {}
for name, fr in (("map.json", f0), ("map_last.json", f1)):
    z = zoom(fr)
    w = MAP_W * z
    ox, oy = OX + (MAP_X - OX) * z, OY + (MAP_Y - OY) * z
    K = 1746.98335172788 * w / 1000
    tx, ty = 0.33899924254783337 * K, 0.3729431338859395 * K
    wx, wy = albers(*WF, K, tx, ty)
    # the component's radius: mean of the north and east offsets at R_KM / 111.41 km per degree
    n = albers(WF[0], WF[1] + R_KM / 111.41, K, tx, ty)
    e = albers(WF[0] + R_KM / (111.41 * math.cos(math.radians(WF[1]))), WF[1], K, tx, ty)
    r_drawn = (math.hypot(n[0] - wx, n[1] - wy) + math.hypot(e[0] - wx, e[1] - wy)) / 2
    true = [math.hypot(*(a - b for a, b in zip(albers(*dest(*WF, brg, R_KM), K, tx, ty), (wx, wy)))) for brg in range(0, 360, 45)]
    errs = [abs(r_drawn - t) / t * 100 for t in true]
    out[name] = {"frame": fr, "zoom": round(z, 4), "ring_px": round(r_drawn, 2), "true_2mi_px_min_max": [round(min(true), 2), round(max(true), 2)],
                 "max_error_pct": round(max(errs), 2)}
    decl = {"what": f"Shot s3-b of the 2026-12-24 deck Reel at frame {fr} (zoom {z:.4f}); a map of width w drawn at screen x, y.",
            "screen_origin": [ox, oy], "w": w,
            "projection": {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "center": [0, 50], "scale": K,
                           "translate": [tx, ty]},
            "labels": [{"place": "West Foreland", "text": "WEST FORELAND", "x": round(wx, 2), "y": round(wy, 2)}]}
    (HERE / name).write_text(json.dumps(decl, indent=1) + "\n")
    r = subprocess.run([sys.executable, "scripts/geo_check.py", "check", str(HERE / name)], capture_output=True, text=True,
                       cwd=HERE.parent.parent.parent)
    out[name]["geo_check"] = (r.stdout.strip() or r.stderr.strip()).splitlines()[-1:] 
    out[name]["geo_exit"] = r.returncode
print(json.dumps(out, indent=1))

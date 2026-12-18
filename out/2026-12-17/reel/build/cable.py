"""Schematic cable route and gazetteer labels in screen px (house projection), written to custom/V140Data.ts and map.json."""
import json, math, sys
import numpy as np
sys.path.insert(0, '/home/user/alaskaaicarousels/out/2026-12-17/reel/build')
import proj
R = '/home/user/alaskaaicarousels/'
meta = json.load(open(R + 'assets/geo/ak-cookinlet-dem.json'))
dem = np.fromfile(R + 'assets/geo/ak-cookinlet-dem.bin', dtype='<i2').reshape(meta['rows'], meta['cols']).astype(np.float32)
def hat(sx, sy):
    lon, lat = proj.inv_screen(sx, sy)
    i = (lon - meta['west']) / meta['dlon']; j = (meta['north'] - lat) / meta['dlat']
    return dem[int(round(j)), int(round(i))]
gaz = {p['name']: p for p in json.load(open(R + 'assets/geo/ak-gazetteer.json'))['places']}
def scr(name): p = gaz[name]; return proj.screen(p['lon'], p['lat'])
def first_water(p, d):
    x, y = p
    for k in range(600):
        if hat(x + d[0] * k, y + d[1] * k) < 0: return (x + d[0] * k, y + d[1] * k)
    raise SystemExit('no water')
b = scr('Beluga'); nk = scr('Nikiski')
A = first_water((b[0] - 10, b[1] + 10), (0.0, 1.0))            # west shore south of Beluga
B = first_water((nk[0] + 30, nk[1] - 60), (-1.0, 0.0))          # east shore north of Nikiski
target = 35.0 * 1.609344 * 8.5 * (proj.K / 54150)  # 35 statute miles in px (8.5 px per km nominal)
# true px per km at mid point
lon1, lat1 = proj.inv_screen(*A); lon2, lat2 = proj.inv_screen(A[0] + 100, A[1])
km = 6371 * math.radians(abs(lon2 - lon1)) * math.cos(math.radians(lat1))
ppk = 100 / km
target = 35.0 * 1.609344 * ppk
mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
dx, dy = B[0] - A[0], B[1] - A[1]; L = math.hypot(dx, dy); nx, ny = dy / L, -dx / L   # normal (toward east)
def pts(off, N=200):
    c1 = (A[0] + off * 0.8, A[1] + off * 0.6); c2 = (B[0] + off * 0.8, B[1] - off * 0.6)
    out = []
    for i in range(N + 1):
        t = i / N; u = 1 - t
        out.append((u**3*A[0] + 3*u*u*t*c1[0] + 3*u*t*t*c2[0] + t**3*B[0], u**3*A[1] + 3*u*u*t*c1[1] + 3*u*t*t*c2[1] + t**3*B[1]))
    return out
def length(p): return sum(math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]) for i in range(len(p) - 1))
lo, hi = 0, 600
for _ in range(60):
    m = (lo + hi) / 2
    (lo, hi) = (m, hi) if length(pts(m)) < target else (lo, m)
P = pts(lo)
wet = sum(1 for p in P[3:-3] if hat(*p) < 0) / len(P[3:-3])
# wavy chart no.1 submarine cable: amplitude 3, wavelength 18 (resampled by arc length)
acc = [0]
for i in range(len(P) - 1): acc.append(acc[-1] + math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]))
wav = []
s = 0
while s <= acc[-1]:
    k = max(0, min(len(P) - 2, next(i for i in range(len(acc) - 1) if acc[i + 1] >= s) if s < acc[-1] else len(P) - 2))
    f = (s - acc[k]) / max(1e-6, acc[k + 1] - acc[k])
    x = P[k][0] + (P[k + 1][0] - P[k][0]) * f; y = P[k][1] + (P[k + 1][1] - P[k][1]) * f
    tx, ty = P[k + 1][0] - P[k][0], P[k + 1][1] - P[k][1]; tl = math.hypot(tx, ty)
    a = 3 * math.sin(2 * math.pi * s / 18)
    wav.append((x - ty / tl * a, y + tx / tl * a)); s += 1.5
wpath = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in wav)
cpath = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in P[::4] + [P[-1]])
labels = {n: [round(v, 2) for v in scr(n)] for n in ('Anchorage', 'Kenai')}
# Cook Inlet water label point: in water, mid upper inlet
ci = (690.0, 405.0)
assert hat(*ci) < 0, hat(*ci)
lonc, latc = proj.inv_screen(*ci)
ext = gaz['Cook Inlet']['extent']; assert ext[0] <= lonc <= ext[2] and ext[1] <= latc <= ext[3]
data = {"A": [round(A[0], 1), round(A[1], 1)], "B": [round(B[0], 1), round(B[1], 1)], "len_px": round(length(P), 1), "target_px": round(target, 1), "ppk": round(ppk, 3), "wet": round(wet, 3), "labels": labels, "cook": ci}
print(json.dumps(data))
open('/home/user/alaskaaicarousels/out/2026-12-17/reel/build/custom/V140Data.ts', 'w').write(
    '// Cable route (schematic, 35 statute miles of arc) and gazetteer label points in screen px, from build/cable.py (house projection, akProject at x=%s y=%s w=%s).\n' % (-proj.OFFX, -proj.OFFY, round(proj.W_MAP, 3)) +
    f"export const CABLE_WAVY = '{wpath}';\nexport const CABLE_CORE = '{cpath}';\n" +
    f"export const CABLE_MID: [number, number] = [{P[100][0]:.1f}, {P[100][1]:.1f}];\n" +
    f"export const CABLE_A: [number, number] = [{A[0]:.1f}, {A[1]:.1f}];\nexport const CABLE_B: [number, number] = [{B[0]:.1f}, {B[1]:.1f}];\n" +
    f"export const ANCHORAGE: [number, number] = [{labels['Anchorage'][0]}, {labels['Anchorage'][1]}];\n" +
    f"export const KENAI: [number, number] = [{labels['Kenai'][0]}, {labels['Kenai'][1]}];\n" +
    f"export const COOK: [number, number] = [{ci[0]}, {ci[1]}];\n")
# map declaration (map local px = screen + OFF, i.e. akProject with the map at x=-OFFX, y=-OFFY)
decl = {"projection": proj.projection_json(), "labels": [
    {"place": "Anchorage", "text": "ANCHORAGE", "x": round(labels['Anchorage'][0] + proj.OFFX, 2), "y": round(labels['Anchorage'][1] + proj.OFFY, 2)},
    {"place": "Kenai", "text": "KENAI", "x": round(labels['Kenai'][0] + proj.OFFX, 2), "y": round(labels['Kenai'][1] + proj.OFFY, 2)},
    {"place": "Cook Inlet", "text": "Cook Inlet", "x": round(ci[0] + proj.OFFX, 2), "y": round(ci[1] + proj.OFFY, 2)}]}
json.dump(decl, open('/home/user/alaskaaicarousels/out/2026-12-17/reel/build/map.json', 'w'), indent=1)

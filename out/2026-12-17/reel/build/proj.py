"""House projection (d3 conicEqualArea, parallels 55/65, rotate 154, center 0,50), as akProject uses it."""
import math
K = 54150.0
TX, TY = 0.33899924254783337 * K, 0.3729431338859395 * K
p0, p1 = math.radians(55), math.radians(65)
n = (math.sin(p0) + math.sin(p1)) / 2
C = 1 + math.sin(p0) * (2 * n - math.sin(p0))
r0 = math.sqrt(C) / n
def _raw(lam, phi):
    r = math.sqrt(C - 2 * n * math.sin(phi)) / n
    return r * math.sin(lam * n), r0 - r * math.cos(lam * n)
XC, YC = _raw(0, math.radians(50))
def local(lon, lat):
    x, y = _raw(math.radians(lon + 154), math.radians(lat))
    return TX + K * (x - XC), TY - K * (y - YC)
def inv_local(px, py):
    x = (px - TX) / K + XC
    y = YC - (py - TY) / K
    ry = r0 - y
    rho = math.copysign(math.sqrt(x * x + ry * ry), n)
    th = math.atan2(x, ry)
    lam = th / n
    phi = math.asin(max(-1, min(1, (C - rho * rho * n * n) / (2 * n))))
    return math.degrees(lam) - 154, math.degrees(phi)
# screen = local - OFF ; map drawn at x = -OFFX, y = -OFFY  (akProject(lon,lat,{x:-OFFX,y:-OFFY,w:W_MAP}))
W_MAP = K * 1000 / 1746.98335172788
cx, cy = local(-150.85, 60.93)
OFFX, OFFY = round(cx - 540, 2), round(cy - 560, 2)
def screen(lon, lat):
    x, y = local(lon, lat)
    return x - OFFX, y - OFFY
def inv_screen(sx, sy):
    return inv_local(sx + OFFX, sy + OFFY)
def projection_json():
    return {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "center": [0, 50],
            "scale": K, "translate": [TX, TY]}
if __name__ == '__main__':
    print(local(-151.2583333, 60.5544444), local(-149.9002778, 61.2180556))
    print(inv_local(*local(-151.2583333, 60.5544444)))
    print('OFF', OFFX, OFFY, 'W', W_MAP)
    for nm, ll in [('Kenai', (-151.2583333, 60.5544444)), ('Anchorage', (-149.9002778, 61.2180556)), ('Beluga', (-151.0827778, 61.1411111)), ('Nikiski', (-151.2888889, 60.6902778))]:
        print(nm, [round(v, 1) for v in screen(*ll)])

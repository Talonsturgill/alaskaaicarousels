import math
import numpy as np
P1, P2 = math.radians(55), math.radians(65)
N = (math.sin(P1) + math.sin(P2)) / 2
C = 1 + math.sin(P1) * (2 * N - math.sin(P1))
R0 = math.sqrt(C) / N
def raw(lon, lat):
    lam = np.radians(np.asarray(lon, float) + 154.0) * N
    r = np.sqrt(C - 2 * N * np.sin(np.radians(np.asarray(lat, float)))) / N
    return r * np.sin(lam), R0 - r * np.cos(lam)
CX, CY = raw(0.0 - 154.0, 50.0)
def proj(lon, lat, k, tx, ty):
    x, y = raw(lon, lat)
    return tx + k * (x - CX), ty - k * (y - CY)
def inv(sx, sy, k, tx, ty):
    x = (np.asarray(sx, float) - tx) / k + CX
    y = -(np.asarray(sy, float) - ty) / k + CY
    r0y = R0 - y
    r = np.sign(N) * np.sqrt(x * x + r0y * r0y)
    lam = np.arctan2(x, r0y) / N
    lat = np.degrees(np.arcsin(np.clip((C - (r * N) ** 2) / (2 * N), -1, 1)))
    return np.degrees(lam) - 154.0, lat
def fit(lon, lat, sx, sy, km_per_100px=None, px_per_100km=270.0):
    k = px_per_100km * 6371.0 / 100.0
    x, y = proj(lon, lat, k, 0.0, 0.0)
    return k, sx - x, sy - y
def decl(k, tx, ty):
    return {"type": "conicEqualArea", "parallels": [55, 65], "rotate": [154, 0], "center": [0, 50],
            "scale": k, "translate": [tx, ty]}

"""Engraved waterline plates for deck Reel No.148, computed from the committed npacific DEM.
Each plate: land hillshade, 100 exact-distance waterlines at 6 px pitch (alpha falling seaward, lit lip
toward azimuth 315), coast line; a separate gold layer: the 1.65-pitch isoline plus band at 35 percent."""
import json, math, sys
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/alaskaaicarousels/out/2026-12-29/film')
import akproj

ROOT = '/home/user/alaskaaicarousels'
meta = json.load(open(f'{ROOT}/assets/geo/ak-npacific-dem.json'))
DEM = np.fromfile(f'{ROOT}/assets/geo/ak-npacific-dem.bin', '<i2').reshape(meta['rows'], meta['cols']).astype(np.float32)
W, H = 1080, 1920
PITCH = 6.0
NLINES = 100

def sample(lon, lat):
    fx = (lon - meta['west']) / meta['dlon']
    fy = (meta['north'] - lat) / meta['dlat']
    out = (fx < 0) | (fx > meta['cols'] - 1) | (fy < 0) | (fy > meta['rows'] - 1)
    fx = np.clip(fx, 0, meta['cols'] - 1.001); fy = np.clip(fy, 0, meta['rows'] - 1.001)
    x0 = fx.astype(int); y0 = fy.astype(int); ax = fx - x0; ay = fy - y0
    h = (DEM[y0, x0] * (1 - ax) * (1 - ay) + DEM[y0, x0 + 1] * ax * (1 - ay)
         + DEM[y0 + 1, x0] * (1 - ax) * ay + DEM[y0 + 1, x0 + 1] * ax * ay)
    h[out] = -100.0
    return h

def edt(mask, rmax):
    """Exact-enough Euclidean distance to the nearest True cell, capped at rmax (cells)."""
    hh, ww = mask.shape
    big = 1e6
    g = np.where(mask, 0.0, big)
    for y in range(1, hh):
        g[y] = np.minimum(g[y], g[y - 1] + 1)
    for y in range(hh - 2, -1, -1):
        g[y] = np.minimum(g[y], g[y + 1] + 1)
    g2 = np.minimum(g, rmax + 1) ** 2
    best = g2.copy()
    for dx in range(1, int(rmax) + 1):
        d2 = dx * dx
        best[:, dx:] = np.minimum(best[:, dx:], g2[:, :-dx] + d2)
        best[:, :-dx] = np.minimum(best[:, :-dx], g2[:, dx:] + d2)
    return np.sqrt(best)

def upsample(a, f, shape):
    hh, ww = shape
    ys = (np.arange(hh) + 0.5) / f - 0.5; xs = (np.arange(ww) + 0.5) / f - 0.5
    ys = np.clip(ys, 0, a.shape[0] - 1.001); xs = np.clip(xs, 0, a.shape[1] - 1.001)
    y0 = ys.astype(int); x0 = xs.astype(int); ay = (ys - y0)[:, None]; ax = (xs - x0)[None, :]
    return (a[y0][:, x0] * (1 - ax) * (1 - ay) + a[y0][:, x0 + 1] * ax * (1 - ay)
            + a[y0 + 1][:, x0] * (1 - ax) * ay + a[y0 + 1][:, x0 + 1] * ax * ay)

def hexc(s):
    return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32)

def plate(name, lon, lat, sx, sy, pxk, gold_at=None, line_alpha=0.55, min_island_px=0):
    k, tx, ty = akproj.fit(lon, lat, sx, sy, px_per_100km=pxk)
    pitch = PITCH
    f = 3
    pad = 640
    # coarse grid with pad, for the distance field
    cw, ch = (W + 2 * pad) // f, (H + 2 * pad) // f
    gx, gy = np.meshgrid((np.arange(cw) + 0.5) * f - pad, (np.arange(ch) + 0.5) * f - pad)
    clon, clat = akproj.inv(gx, gy, k, tx, ty)
    land_c = sample(clon, clat) > 0
    rmax = NLINES * pitch / f + 2
    d_c = edt(land_c, rmax) * f
    d_c = np.where(land_c, 0, d_c)
    # full res
    X, Y = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    lon_f, lat_f = akproj.inv(X, Y, k, tx, ty)
    h = sample(lon_f, lat_f)
    land = h > 0
    off = pad // f
    d = upsample(d_c, f, (H + 2 * pad, W + 2 * pad))[pad:pad + H, pad:pad + W]
    d = np.where(land, 0, np.maximum(d, 0.01))
    # colours
    rgb = np.zeros((H, W, 3), np.float32) + hexc('#07101A')
    # sea: faint depth tone
    depth = np.clip(-h / 4000.0, 0, 1)
    rgb = rgb * (1 - 0.35 * depth[..., None]) + hexc('#03070C') * (0.35 * depth[..., None])
    # waterlines
    frac = d / pitch
    idx = np.round(frac)
    dist_px = np.abs(frac - idx) * pitch
    line = np.clip(1.0 - (dist_px - 0.35) / 0.7, 0, 1) * ((idx >= 1) & (idx <= NLINES))
    a = line_alpha - (line_alpha - 0.04) * (np.clip(idx, 1, NLINES) - 1) / (NLINES - 1)
    gy_, gx_ = np.gradient(d)
    gn = np.sqrt(gx_ ** 2 + gy_ ** 2) + 1e-6
    lit = (-(gx_ / gn) * (-0.707) + -(gy_ / gn) * (-0.707))  # facing the key (from upper left)
    lip = 0.75 + 0.25 * lit
    wl = (line * a * lip)[..., None]
    rgb = rgb * (1 - wl) + hexc('#B4C3CC') * wl
    # land drop shadow (offset toward 135 deg) and ambient
    sh = np.roll(np.roll(land.astype(np.float32), 4, 0), 4, 1)
    from PIL import ImageFilter
    shb = np.asarray(Image.fromarray((sh * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
    amb = np.asarray(Image.fromarray((land * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28)), np.float32) / 255
    s = np.clip(shb * 0.6 + amb * 0.25, 0, 0.8)[..., None] * (~land)[..., None]
    rgb = rgb * (1 - s) + hexc('#020509') * s
    # hillshade, az 315 el 35, z 3
    mpp = 100000.0 / pxk  # metres per pixel
    hy, hx = np.gradient(np.where(land, h, 0) * 3.0, mpp)
    az, el = math.radians(315), math.radians(35)
    slope = np.arctan(np.hypot(hx, hy)); aspect = np.arctan2(-hx, hy)
    hs = np.sin(el) * np.cos(slope) + np.cos(el) * np.sin(slope) * np.cos(az - math.pi / 2 - aspect)
    hs = np.clip(hs, 0, 1)
    lc = hexc('#04080D')[None, None] * (1 - hs[..., None]) + hexc('#2B3B48')[None, None] * hs[..., None]
    lc = lc * 0.55 + hexc('#0B1520') * 0.45 + hexc('#2B3B48') * 0.45 * hs[..., None] ** 2
    rgb = np.where(land[..., None], lc, rgb)
    # coast
    edge = land ^ np.roll(land, 1, 0) | land ^ np.roll(land, 1, 1)
    eb = np.asarray(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    eb = np.clip(eb * 1.6, 0, 0.9)[..., None]
    rgb = rgb * (1 - eb) + hexc('#F4F8FF') * eb
    # grain
    rng = np.random.default_rng(20261229)
    rgb += rng.normal(0, 2.2, (H, W, 1))
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(f'{OUT}/{name}.png', optimize=True)
    # gold layer: band coast..1.65*pitch at 35 percent plus a 2 px isoline
    gd = 1.65 * pitch
    band = ((d > 0) & (d < gd)).astype(np.float32) * 0.35
    iso = np.clip(1.0 - (np.abs(d - gd) - 0.6) / 0.8, 0, 1) * (~land)
    alpha = np.clip(np.maximum(band, iso), 0, 1)
    g = np.zeros((H, W, 4), np.uint8); g[..., :3] = hexc('#FFC72C').astype(np.uint8); g[..., 3] = (alpha * 255).astype(np.uint8)
    Image.fromarray(g, 'RGBA').save(f'{OUT}/{name}_gold.png', optimize=True)
    # hairline variant: isoline only, 1 px
    iso1 = np.clip(1.0 - (np.abs(d - gd) - 0.2) / 0.7, 0, 1) * (~land)
    g[..., 3] = (iso1 * 255).astype(np.uint8)
    Image.fromarray(g, 'RGBA').save(f'{OUT}/{name}_hair.png', optimize=True)
    return {"name": name, "k": float(k), "tx": float(tx), "ty": float(ty), "projection": akproj.decl(float(k), float(tx), float(ty))}

OUT = sys.argv[1]
WIN = {
    'unalaska': (-166.75, 53.85, 430, 930, 270.0),
    'chain': (-169.5, 53.0, 540, 930, 90.0),
    'portmoller': (-160.58, 55.99, 380, 800, 270.0),
    'kodiak': (-153.483, 57.396, 300, 330, 200.0),
    'kachemak': (-151.45, 59.55, 560, 420, 270.0),
}
which = sys.argv[2:] or list(WIN)
res = {}
try:
    res = json.load(open(f'{OUT}/plates.json'))
except Exception:
    pass
for n in which:
    res[n] = plate(n, *WIN[n])
    print(n, 'done', flush=True)
json.dump(res, open(f'{OUT}/plates.json', 'w'), indent=1)

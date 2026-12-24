"""No.141 Reel: real-DEM relief layers in the house conicEqualArea (akProject, w=3580).
Writes JPEG/PNG files and custom/V141Img.ts with data URIs and their local-px bounds."""
import base64, io, json, math, sys
import numpy as np
from PIL import Image, ImageFilter
from proj import fwd, inv, W0, K, TX, TY, n, c, r0, CX, CY
ROOT = '/home/user/alaskaaicarousels'
OUT = ROOT + '/out/2026-12-23/reel'

def load(name):
    m = json.load(open(f'{ROOT}/assets/geo/{name}.json'))
    a = np.fromfile(f'{ROOT}/assets/geo/{name}.bin', dtype='<i2').reshape(m['rows'], m['cols']).astype(np.float32)
    return m, a

def hillshade(m, a, exag_sea, exag_land, az=315, el=24):
    lat = m['north'] - np.arange(m['rows']) * m['dlat']
    dx = m['dlon'] * 111320 * np.cos(np.radians(lat))[:, None]
    dy = m['dlat'] * 110540
    ex = np.where(a > 0, exag_land, exag_sea)
    z = a * ex
    gy, gx = np.gradient(z)
    gx = gx / dx; gy = -gy / dy   # gy: north positive
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)   # direction of steepest descent... standard form
    azr = math.radians(az); elr = math.radians(el)
    # light vector (x east, y north, z up)
    lx, ly, lz = math.sin(azr) * math.cos(elr), math.cos(azr) * math.cos(elr), math.sin(elr)
    nx, ny, nz = -gx, -gy, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + 1)
    hs = (nx * lx + ny * ly + nz * lz) / nn
    return np.clip(hs, 0, 1)

def inv_vec(sx, sy):
    x = (sx - TX) / K + CX
    y = -(sy - TY) / K + CY
    r0y = r0 - y
    r = np.hypot(x, r0y) * np.sign(n)
    lam = np.arctan2(x, np.abs(r0y)) * np.sign(r0y) / n
    phi = np.arcsin(np.clip((c - r * r * n * n) / (2 * n), -1, 1))
    return np.degrees(lam) - 154, np.degrees(phi)

def sample(m, arr, lon, lat):
    fi = (lon - m['west']) / m['dlon']; fj = (m['north'] - lat) / m['dlat']
    inside = (fi >= 0) & (fi <= m['cols'] - 1) & (fj >= 0) & (fj <= m['rows'] - 1)
    fi = np.clip(fi, 0, m['cols'] - 1.001); fj = np.clip(fj, 0, m['rows'] - 1.001)
    i0 = fi.astype(int); j0 = fj.astype(int); u = fi - i0; v = fj - j0
    out = (arr[j0, i0] * (1 - u) * (1 - v) + arr[j0, i0 + 1] * u * (1 - v)
           + arr[j0 + 1, i0] * (1 - u) * v + arr[j0 + 1, i0 + 1] * u * v)
    return out, inside, np.minimum.reduce([fi, m['cols'] - 1 - fi, fj, m['rows'] - 1 - fj])

def hexc(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255

P = (-151.95, 57.551)
PX, PY = fwd(*P)

def build(region, s, layers):
    x0, y0, x1, y1 = region
    wpx, hpx = int((x1 - x0) * s), int((y1 - y0) * s)
    gx, gy = np.meshgrid(x0 + (np.arange(wpx) + 0.5) / s, y0 + (np.arange(hpx) + 0.5) / s)
    lon, lat = inv_vec(gx, gy)
    z = np.full(lon.shape, np.nan, np.float32); hs = np.full(lon.shape, np.nan, np.float32)
    for (m, a, h, feather) in layers:   # later layers override, feathered at their edges
        zz, ins, edge = sample(m, a, lon, lat)
        hh, _, _ = sample(m, h, lon, lat)
        wgt = np.clip(edge / feather, 0, 1) if feather else np.ones_like(edge)
        wgt = np.where(ins, wgt, 0)
        zz = np.where(ins, zz, np.nan); hh = np.where(ins, hh, np.nan)
        z = np.where(np.isnan(z), zz, np.where(ins, z * (1 - wgt) + zz * wgt, z))
        hs = np.where(np.isnan(hs), hh, np.where(ins, hs * (1 - wgt) + hh * wgt, hs))
    z = np.where(np.isnan(z) & (lat < 52), -5000.0, z)
    z = np.nan_to_num(z, nan=800.0); hs = np.nan_to_num(hs, nan=0.5)
    land = z > 0
    d = np.clip(-z, 0, None)
    shelf, slope_c, abyss, lit = hexc('#14506E'), hexc('#082236'), hexc('#020A12'), hexc('#9FC7D6')
    t1 = np.clip(d / 250, 0, 1)[..., None]; t2 = np.clip((d - 250) / 3500, 0, 1)[..., None]
    sea = shelf * (1 - t1) + slope_c * t1
    sea = sea * (1 - t2) + abyss * t2
    r = np.hypot(gx - PX, gy - PY)
    R = 520.0
    pool = 0.42 + 0.58 * 2 ** (-3.3 * (r / R) ** 2)
    shade = (0.45 + 1.2 * hs)[..., None]
    sea = sea * shade
    litmix = (np.clip(hs - 0.62, 0, 1) * 1.4 * (1 - t2[..., 0]) * 0.55)[..., None]
    sea = sea * (1 - litmix) + lit * litmix
    landc = hexc('#1E2A36') * (0.45 + 0.95 * hs)[..., None]
    snow = (np.clip((z - 1400) / 1500, 0, 0.5))[..., None]
    landc = landc * (1 - snow) + hexc('#8FA3B3') * snow
    rgb = np.where(land[..., None], landc, sea) * pool[..., None]
    southfade = np.clip((lat - 50.6) / 1.4, 0, 1)[..., None]
    rgb = rgb * southfade + hexc('#020A12') * (1 - southfade)
    # coastline in aurora ice
    lm = Image.fromarray((land * 255).astype(np.uint8))
    edge = np.array(lm.filter(ImageFilter.FIND_EDGES)).astype(np.float32) / 255
    edge = np.array(Image.fromarray((edge * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) / 255
    ea = (np.clip(edge * 1.6, 0, 1) * (0.25 + 0.6 * pool))[..., None]
    rgb = rgb * (1 - ea) + hexc('#5AC8F0') * ea
    img = Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
    return img, z, land, gx, gy

def fbm(shape, seed, scales=(64, 32, 16, 8)):
    rng = np.random.default_rng(seed)
    acc = np.zeros(shape, np.float32); tot = 0
    for i, sc in enumerate(scales):
        small = rng.random((max(2, shape[0] // sc), max(2, shape[1] // sc))).astype(np.float32)
        up = np.array(Image.fromarray((small * 255).astype(np.uint8)).resize((shape[1], shape[0]), Image.BICUBIC)).astype(np.float32) / 255
        acc += up * (0.5 ** i); tot += 0.5 ** i
    return acc / tot

def b64(img, fmt, q=84):
    bio = io.BytesIO()
    if fmt == 'jpeg': img.save(bio, 'JPEG', quality=q, optimize=True, progressive=True)
    else: img.save(bio, 'PNG', optimize=True)
    return f'data:image/{fmt};base64,' + base64.b64encode(bio.getvalue()).decode()

if __name__ == '__main__':
    mN, aN = load('ak-npacific-dem'); mK, aK = load('ak-kodiak-dem')
    hN = hillshade(mN, aN, 7, 1.6); hK = hillshade(mK, aK, 7, 1.6)
    G = (1680, 640, 2860, 2350); sG = 1.25
    gimg, gz, gland, _, _ = build(G, sG, [(mN, aN, hN, 0)])
    gimg.save(OUT + '/build/gulf.jpg', quality=88)
    Kr = (2080, 1350, 2400, 1650); sK = 4.0
    kimg, kz, kland, _, _ = build(Kr, sK, [(mN, aN, hN, 0), (mK, aK, hK, 40)])
    kimg.save(OUT + '/build/kodiak.jpg', quality=88)
    # rust error haze over the shelf (0 to -260 m), real shelf from the DEM, fbm thickness
    hs_ = 0.5
    hz = (~gland) & (gz > -260)
    hzf = np.array(Image.fromarray((hz * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
    noise = fbm(hzf.shape, 141)
    alpha = np.clip(hzf * (0.35 + 0.9 * noise), 0, 1)
    rust = np.zeros(hzf.shape + (4,), np.uint8)
    rust[..., 0], rust[..., 1], rust[..., 2] = 184, 74, 40
    rust[..., 3] = (alpha * 200).astype(np.uint8)
    himg = Image.fromarray(rust, 'RGBA').resize((int(hzf.shape[1] * 0.5), int(hzf.shape[0] * 0.5)), Image.LANCZOS)
    himg.save(OUT + '/build/haze.png')
    # shelf break line samples for lattice draping: P's local px
    meta = {'W0': W0, 'P': [PX, PY], 'gulf': list(G), 'kodiak': list(Kr)}
    ts = ['// generated by out/2026-12-23/reel/build/gen_relief.py from assets/geo ak-npacific-dem and ak-kodiak-dem.',
          '// Bounds are map-local px of akProject at w = 3580 (x0, y0, x1, y1).',
          f'export const V141_META = {json.dumps(meta)};',
          f'export const GULF_IMG = "{b64(gimg, "jpeg")}";',
          f'export const KODIAK_IMG = "{b64(kimg, "jpeg")}";',
          f'export const HAZE_IMG = "{b64(himg, "png")}";']
    old = open(OUT + '/custom/V141Img.ts').read() if __import__('os').path.exists(OUT + '/custom/V141Img.ts') else ''
    lat = old[old.index('// survey-track'):] if '// survey-track' in old else ''
    open(OUT + '/custom/V141Img.ts', 'w').write('\n'.join(ts) + '\n' + lat)
    print(meta, gimg.size, kimg.size, himg.size)

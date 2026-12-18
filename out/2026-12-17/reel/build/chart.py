"""Renders the chart sheet raster of upper Cook Inlet from assets/geo/ak-cookinlet-dem (code, house projection).
Screen region x X0..X1, y Y0..Y1 at scale S. Output chart.jpg + V140Chart.ts (data URI)."""
import json, math, base64, io, sys
import numpy as np
from PIL import Image
sys.path.insert(0, '/home/user/alaskaaicarousels/out/2026-12-17/reel/build')
import proj
R = '/home/user/alaskaaicarousels/'
meta = json.load(open(R + 'assets/geo/ak-cookinlet-dem.json'))
dem = np.fromfile(R + 'assets/geo/ak-cookinlet-dem.bin', dtype='<i2').reshape(meta['rows'], meta['cols']).astype(np.float32)
X0, X1, Y0, Y1, S = -160, 1240, 20, 1300, 2
Wd, Hd = int((X1 - X0) * S), int((Y1 - Y0) * S)
sx = X0 + (np.arange(Wd) + 0.5) / S
sy = Y0 + (np.arange(Hd) + 0.5) / S
SX, SY = np.meshgrid(sx, sy)
# vectorised inverse
lx = SX + proj.OFFX; ly = SY + proj.OFFY
x = (lx - proj.TX) / proj.K + proj.XC
y = proj.YC - (ly - proj.TY) / proj.K
ry = proj.r0 - y
rho = np.sqrt(x * x + ry * ry) * np.sign(proj.n)
th = np.arctan2(x, ry)
lon = np.degrees(th / proj.n) - 154
lat = np.degrees(np.arcsin(np.clip((proj.C - rho * rho * proj.n * proj.n) / (2 * proj.n), -1, 1)))
ci = (lon - meta['west']) / meta['dlon']; cj = (meta['north'] - lat) / meta['dlat']
def samp(a):
    i0 = np.clip(np.floor(ci).astype(int), 0, a.shape[1] - 2); j0 = np.clip(np.floor(cj).astype(int), 0, a.shape[0] - 2)
    fi = np.clip(ci - i0, 0, 1); fj = np.clip(cj - j0, 0, 1)
    return (a[j0, i0] * (1 - fi) * (1 - fj) + a[j0, i0 + 1] * fi * (1 - fj) + a[j0 + 1, i0] * (1 - fi) * fj + a[j0 + 1, i0 + 1] * fi * fj)
# light smoothing of the dem for clean lines
from PIL import ImageFilter
def blur(a, r):
    lo, hi = a.min(), a.max()
    im = Image.fromarray(((a - lo) / (hi - lo) * 65535).astype(np.uint16).astype(np.int32), mode='I')
    im = im.convert('F').filter(ImageFilter.GaussianBlur(r)) if False else None
    k = np.exp(-np.arange(-3 * r, 3 * r + 1) ** 2 / (2 * r * r)); k /= k.sum()
    b = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 3 * r, mode='edge'), k, 'valid'), 1, a)
    b = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 3 * r, mode='edge'), k, 'valid'), 0, b)
    return b
dems = blur(dem, 1)
# hillshade on dem grid (az 315, el 50)
cell_x = meta['dlon'] * 111320 * math.cos(math.radians(61)); cell_y = meta['dlat'] * 110540
gy, gx = np.gradient(dems, cell_y, cell_x)
slope = np.arctan(1.6 * np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
az, el = math.radians(315), math.radians(50)
hs = np.sin(el) * np.cos(slope) + np.cos(el) * np.sin(slope) * np.cos(az - aspect - math.pi / 2)
h = samp(dems); shade = samp(hs)
def hexc(s): return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
img = np.zeros((Hd, Wd, 3), np.float32)
land = h > 0.5
deep, mid, shoal = hexc('#FBF9F3'), hexc('#DDEDF3'), hexc('#C4E0EC')
lit, lee, buff = hexc('#F3E8C6'), hexc('#B89F6E'), hexc('#EADBB0')
w = np.where(h < -40, 0, np.where(h < -12, 1, 2))
img[w == 0] = deep; img[w == 1] = mid; img[w == 2] = shoal
t = np.clip((shade - 0.35) / 0.6, 0, 1)[..., None]
relief = lee * (1 - t) + lit * t
hk = np.clip(h / 600, 0, 1)[..., None] * 0.85
landc = buff * (1 - hk) + relief * hk
img = np.where(land[..., None], landc, img)
def line(level_fn, width, color, alpha):
    global img
    f = level_fn
    gyy, gxx = np.gradient(f)
    g = np.hypot(gxx, gyy) + 1e-6
    d = np.abs(f - np.round(f)) / g
    a = (np.clip(1 - (d - width / 2), 0, 1) * alpha * (h > 150))[..., None]
    img = img * (1 - a) + hexc(color) * a
    return a
# land contours every 200 m
line(h / 200.0, 1.1 * S / 2, '#9C7A4E', 0.55)
# depth contours at -12 and -40
for lv, al in ((-12, 0.55), (-40, 0.55)):
    f = (h - lv) / 1000.0 + 0.5
    ff = np.clip(f, 0.0, 1.0)
    gyy, gxx = np.gradient(h); g = np.hypot(gxx, gyy) + 1e-6
    d = np.abs(h - lv) / g
    a = (np.clip(1 - (d - 0.6), 0, 1) * al)[..., None]
    img = img * (1 - a) + hexc('#8FB3C4') * a
# coastline
gyy, gxx = np.gradient(h); g = np.hypot(gxx, gyy) + 1e-6
d = np.abs(h - 0.5) / g
a = (np.clip(1 - (d - 1.3), 0, 1) * 0.95)[..., None]
img = img * (1 - a) + hexc('#1C2531') * a
# paper tooth
rng = np.random.default_rng(20261217)
img += rng.normal(0, 2.2, (Hd, Wd, 1))
img = np.clip(img, 0, 255).astype(np.uint8)
im = Image.fromarray(img)
im.save('/home/user/alaskaaicarousels/out/2026-12-17/reel/build/chart.jpg', quality=84, optimize=True)
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=84, optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
open('/home/user/alaskaaicarousels/out/2026-12-17/reel/build/custom/V140Chart.ts', 'w').write(
    f"// Chart sheet of upper Cook Inlet, rendered by out/2026-12-17/reel/build/chart.py from ak-cookinlet-dem in the house projection.\n"
    f"export const CHART = {{x0: {X0}, y0: {Y0}, w: {X1 - X0}, h: {Y1 - Y0}, src: 'data:image/jpeg;base64,{b64}'}};\n")
print('ok', Wd, Hd, len(b64) // 1024, 'KB')

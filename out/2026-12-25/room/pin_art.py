"""Wordless hero for the Reel's pin: the film's ground cross-section near Fairbanks, drawn in code (no text)."""
import math, sys
from PIL import Image, ImageDraw, ImageFilter
W, H = 1000, 1500
SURF, ACT = 860, 1080
img = Image.new('RGB', (W, H), '#0B141B')
d = ImageDraw.Draw(img)
for y in range(SURF):  # sky gradient
    u = y / SURF
    c = tuple(int(a + (b - a) * u) for a, b in zip((11, 20, 27), (42, 65, 82)))
    d.line([(0, y), (W, y)], fill=c)
# gold seasonal phase curve above the ground (rise in thaw, fall in refreeze)
sm = lambda u: u * u * (3 - 2 * u)
def cy(x):
    if x < 230: return 800
    if x < 420: return 800 - 230 * sm((x - 230) / 190)
    if x < 580: return 570
    if x < 770: return 570 + 230 * sm((x - 580) / 190)
    return 800
pts = [(x, cy(x)) for x in range(0, W + 1, 4)]
glow = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(glow)
gd.polygon(pts + [(W, 800), (0, 800)], fill=40)
img.paste(Image.new('RGB', (W, H), '#FFC72C'), (0, 0), glow)
d.line(pts, fill='#FFC72C', width=12, joint='curve')
# snow
for i in range(110):
    x = (i * 197.3) % W; y = 60 + (i * 83) % (SURF - 120); r = 4 + (i % 3) * 2
    d.ellipse([x - r, y - r, x + r, y + r], fill='#DCE4E6')
# spruce
def tree(x, h):
    w = h * 0.26; poly = [(x, SURF - h)]
    for i in range(1, 6):
        y = SURF - h + h * i / 5.4; ww = w * i / 5
        poly += [(x + ww, y), (x + ww * 0.35, y - 5)]
    poly += [(x + 5, SURF), (x - 5, SURF)]
    for i in range(5, 0, -1):
        y = SURF - h + h * i / 5.4; ww = w * i / 5
        poly += [(x - ww * 0.35, y - 5), (x - ww, y)]
    d.polygon(poly, fill='#0A1310')
for i, (x, h) in enumerate([(20, 150), (110, 120), (200, 170), (300, 110), (390, 160), (480, 130), (600, 175), (690, 115), (790, 165), (880, 125), (970, 150)]):
    tree(x, h)
for i in range(14):
    x = -20 + i * 78 + (i * 37) % 30
    d.ellipse([x - 34, SURF - 24, x + 34, SURF + 12], fill='#3E4B34')
    d.ellipse([x - 26, SURF - 22, x + 26, SURF - 8], fill='#F4F7F6')
d.rectangle([0, SURF - 4, W, SURF + 10], fill='#F4F7F6')
d.rectangle([0, SURF + 10, W, ACT], fill='#5C7581')
for i in range(40):
    x = (i * 211) % W; y = SURF + 20 + (i * 59) % (ACT - SURF - 30)
    d.line([(x, y), (x + 18, y - 7)], fill='#D6E6EE', width=3)
for y in range(ACT, H):
    u = (y - ACT) / (H - ACT)
    c = tuple(int(a + (b - a) * u) for a, b in zip((46, 71, 83), (17, 28, 33)))
    d.line([(0, y), (W, y)], fill=c)
d.line([(0, ACT), (W, ACT)], fill='#A9C7D4', width=3)
import random
rng = random.Random(1225)
for i in range(26):
    x = rng.uniform(-20, W - 40); y = rng.choice([rng.uniform(ACT + 40, ACT + 160), rng.uniform(ACT + 250, H - 40)]); w = rng.uniform(30, 80)
    d.line([(x, y), (x + w, y)], fill='#BFE3F2', width=7)
def wave(y0, amp, lam, phase):
    p = []
    for x in range(0, W + 1, 4):
        env = sum(math.exp(-(((x - c) / 110) ** 2)) for c in (150, 520, 880))
        p.append((x, y0 + math.sin((x - phase) * 2 * math.pi / lam) * amp * min(1, env)))
    d.line(p, fill='#FFC72C', width=8, joint='curve')
wave(ACT - 20, 26, 60, 0)
wave(ACT + 200, 30, 70, 40)
img.save(sys.argv[1])

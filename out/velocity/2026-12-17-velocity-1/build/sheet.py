import sys, glob
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
fs = sorted(glob.glob(f"{d}/f*.png"))
if len(sys.argv) > 3: fs = [f for f in fs if any(x in f for x in sys.argv[3].split(','))]
tw, th, cols = 324, 576, 5
rows = (len(fs) + cols - 1) // cols
S = Image.new("RGB", (tw * cols, (th + 24) * rows), "white")
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB").resize((tw, th))
    x, y = (i % cols) * tw, (i // cols) * (th + 24)
    S.paste(im, (x, y + 24)); ImageDraw.Draw(S).text((x + 4, y + 4), f.split('/')[-1], fill="black")
S.save(out)

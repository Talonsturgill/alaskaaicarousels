import sys, glob
from PIL import Image, ImageDraw
fs = sorted(glob.glob(sys.argv[1] + '/f*.png'))
w, h = 324, 576
cols = 5
rows = (len(fs) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols, h * rows), 'white')
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').resize((w, h))
    ImageDraw.Draw(im).text((5, 5), f[-9:-4], fill='red')
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(sys.argv[2], quality=85)

"""Caption-band stale-paint repair for a muted render.
scan VIDEO        -> prints frames where the caption band changes (card switches), plus 5 after each
splice VIDEO DIR OUT -> replaces frame n with DIR/fNNNN.png for every still present, re-encodes crf 18."""
import subprocess, sys, json, os, glob
import numpy as np
from PIL import Image
W, H = 1080, 1920

def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()

if sys.argv[1] == "scan":
    prev = None; hits = set()
    for i, fr in enumerate(frames(sys.argv[2])):
        band = fr[1120:1245, 60:1020].astype(np.int16)
        if prev is not None:
            d = (np.abs(band - prev).max(axis=2) > 60).sum()
            if d > 400:
                for k in range(i, i + 6):
                    hits.add(k)
        prev = band
    print(",".join(str(x) for x in sorted(hits)))
elif sys.argv[1] == "splice":
    src, d, out = sys.argv[2], sys.argv[3], sys.argv[4]
    rep = {int(os.path.basename(f)[1:5]): f for f in glob.glob(os.path.join(d, "f[0-9][0-9][0-9][0-9].png"))}
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0; used = 0
    for i, fr in enumerate(frames(src)):
        if i in rep:
            im = np.asarray(Image.open(rep[i]).convert("RGB"))
            fr = im; used += 1
        enc.stdin.write(np.ascontiguousarray(fr).tobytes()); n = i + 1
    enc.stdin.close(); enc.wait()
    print(json.dumps({"frames": n, "replaced": used, "out": out}))

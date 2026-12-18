"""Copy the released cut 2 and its sidecars to *_cut2 names (never touches *_cut1)."""
import shutil, pathlib, sys
d = pathlib.Path(__file__).resolve().parent.parent
done = []
for base in ("reel", "reel_square"):
    src = d / f"{base}.mp4"
    for p in sorted(d.glob(f"{base}.mp4*")):
        suffix = p.name[len(f"{base}.mp4"):]
        dst = d / f"{base}_cut2.mp4{suffix}"
        if dst.exists():
            sys.exit(f"refuse: {dst.name} exists")
        shutil.copy2(p, dst)
        done.append(dst.name)
print("\n".join(done))

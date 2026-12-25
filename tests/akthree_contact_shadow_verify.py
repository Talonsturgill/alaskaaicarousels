#!/usr/bin/env python3
"""akthree_contact_shadow_verify.py -- the fixture behind AKT.contactShadow (2026-12-24,
weekly machine pass).

THE THEME. The scorer's "no contact shadow, or an object that floats" reached two real runs in
the week to December 24th: No.142 slide 06's rear tyre "hangs with no contact shadow" and 08's
stake "still floats", No.143 slide 04's fluke "looks like it floats". AKT.contactAO is a
footprint blob; AKT.contactShadow renders the target from below, so the cast follows the shape
where it meets the ground and fades with height.

THE FIXTURES, rendered through the REAL render.py and judged on the pixels (a light ground,
camera straight above, so screen right is world +x and screen down is world +z):
  01 a 0.6 cube on the ground at (+1.2, +0.8) and a sphere floating 1.0 above (-1.2, -0.8),
     no contact shadow                                                     -> the reference
  02 the same scene with AKT.contactShadow(R, group, {height: 0.5})        -> darker ground
     at the cube, in the lower-right quadrant (the orientation is right), nothing at the
     floating sphere (height fades it), nothing outside the decal
And qa.py on 02 raises no coplanar finding for the decal and no page error.

  python3 tests/akthree_contact_shadow_verify.py [--work-dir DIR]   # exit 0 = all hold
No network. Writes only into --work-dir (default a temp directory).
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / ".claude" / "skills" / "carousel-engine"

HEAD = """<!doctype html><html><head><meta charset="utf-8">
<style>*{margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden;background:#c8ccd0}
canvas{position:absolute;inset:0;width:1080px;height:1350px}</style>
</head><body><canvas id="scene" width="2160" height="2700"></canvas>
<script type="module">
window.renderReady = (async () => {
  const THREE = await import('@@ASSETS@@/js/three.module.min.js');
  const AKT = (await import('@@ASSETS@@/js/akthree.js')).init(THREE);
  const R = AKT.setup(document.getElementById('scene'), { w:1080, h:1350, bg:0xc8ccd0, exposure:1.0 });
  AKT.environment(R, { intensity: 1.0 });
  const sun = new THREE.HemisphereLight(0xffffff, 0x888888, 1.6); R.scene.add(sun);
  AKT.ground(R, { color: 0xc0c4c8, y: 0 });
  const g = new THREE.Group();
  const cube = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.6, 0.6), AKT.mat.clay(0x8a6e4a));
  cube.position.set(1.2, 0.3, 0.8); g.add(cube);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(0.3, 48, 24), AKT.mat.clay(0x4a6e8a));
  ball.position.set(-1.2, 1.3, -0.8); g.add(ball);
  R.scene.add(g);
  AKT.frame(R, { from: [0, 9, 0.001], look: [0, 0, 0], fov: 40 });
BODY
  await AKT.snapshot(R);
  return true;
})();
</script></body></html>"""

CASES = [("reference", ""), ("contact", "  AKT.contactShadow(R, g, { height: 0.5 });")]


def lum(p):
    a = np.asarray(Image.open(p).convert("RGB"), dtype=np.float64)
    return a @ np.array([0.2126, 0.7152, 0.0722])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-dir")
    a = ap.parse_args()
    own = not a.work_dir
    tmp = Path(tempfile.mkdtemp(prefix="contact_")) if own else Path(a.work_dir)
    sl = tmp / "slides"
    sl.mkdir(parents=True, exist_ok=True)
    for i, (_, body) in enumerate(CASES, 1):
        (sl / f"slide-0{i}.html").write_text(HEAD.replace("BODY", body))
    checks = []
    try:
        subprocess.run([sys.executable, str(ENGINE / "render.py"), "--slides-dir", str(sl),
                        "--out-dir", str(tmp / "render")], capture_output=True, text=True, timeout=300)
        subprocess.run([sys.executable, str(ENGINE / "qa.py"), "--render-dir", str(tmp / "render")],
                       capture_output=True, text=True, timeout=300)
        qa = json.loads((tmp / "render" / "machine_qa.json").read_text())
        ref, con = lum(tmp / "render" / "slide-01.png"), lum(tmp / "render" / "slide-02.png")
    finally:
        if own:
            shutil.rmtree(tmp, ignore_errors=True)
    h, w = ref.shape
    d = ref - con                     # positive where the contact shadow darkened the frame
    cy, cx = h // 2, w // 2
    lr, ul = d[cy:, cx:], d[:cy, :cx]
    checks.append((lr.max() > 25 and (lr > 8).sum() > 500,
                   "the cube's quadrant (lower right) darkens: max %.1f levels, %d px over 8"
                   % (lr.max(), (lr > 8).sum())))
    checks.append((ul.max() < 4, "the floating sphere's quadrant (upper left) is untouched: max %.1f" % ul.max()))
    checks.append((np.abs(d[:, :cx // 2]).max() < 4, "the left quarter of the frame is untouched: max %.1f"
                   % np.abs(d[:, :cx // 2]).max()))
    checks.append(((d < -4).sum() < 50, "the decal never lightens the ground: %d px" % (d < -4).sum()))
    by = {s["file"]: s for s in qa["slides"]}
    s2 = by.get("slide-02.html", {"warns": [], "fails": ["never rendered"]})
    cop = [x for x in s2["warns"] + s2["fails"] if "coplanar" in x or "z-fight" in x]
    errs = [x for x in s2["fails"] if "error" in x.lower()]
    checks.append((not cop and not errs, "qa on the decal frame: no coplanar finding, no page error %s"
                   % ((cop + errs)[:1] or "")))
    ok = True
    for good, msg in checks:
        ok &= bool(good)
        print("[%s] %s" % ("HOLD" if good else "BROKE", msg))
    print("akthree_contact_shadow_verify:", "ALL HOLD" if ok else "BROKEN")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

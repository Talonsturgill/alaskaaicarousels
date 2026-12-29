#!/usr/bin/env python3
"""Phase 11 step 1 for 2026-12-28: copy the shippable artifacts out/ -> runs/.

Frames only (never slide-NN.canvas.png). No deletes. Refuses to run once
runs/2026-12-28/ already holds converted WebP slides (ship_images ran), so a
second call can't overwrite shipped output. Exits 1 naming any missing source.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path("/home/user/alaskaaicarousels")
DATE = "2026-12-28"
OUT = ROOT / "out" / DATE
RUN = ROOT / "runs" / DATE

if any(RUN.glob("slide-*.webp")):
    sys.exit(f"refuse: {RUN} already holds WebP slides; step 1 already ran")

files = [OUT / "render" / f"slide-{n:02d}.png" for n in range(1, 10)] + [
    OUT / "final" / "carousel.pdf",
    OUT / "final" / "contact_sheet.png",
    OUT / "storyboard.md",
    OUT / "claims.json",
    OUT / "copy.json",
    OUT / "caption.txt",
    OUT / "caption_report.json",
    OUT / "score_report.json",
    OUT / "render" / "machine_qa.json",
    OUT / "final" / "assemble_report.json",
    OUT / "selection.md",
    OUT / "plan.md",
    OUT / "run_state.json",
    OUT / "candidates.json",
    OUT / "freshness.json",
    OUT / "story_guard.json",
    OUT / "cron_health.json",
    OUT / "cron_incidents.json",
    OUT / "gaswatch_health.json",
    OUT / "gaswatch_incident.json",
]
missing = [str(p) for p in files if not p.is_file() or p.stat().st_size == 0]
thumbs = OUT / "final" / "thumbs"
if not thumbs.is_dir():
    missing.append(str(thumbs))
flow = OUT / "flow_review.json"
if missing:
    sys.exit("missing:\n  " + "\n  ".join(missing))

RUN.mkdir(parents=True, exist_ok=True)
for p in files:
    shutil.copy2(p, RUN / p.name)
shutil.copytree(thumbs, RUN / "thumbs", dirs_exist_ok=True)
if flow.is_file():
    (RUN / "reviews").mkdir(exist_ok=True)
    shutil.copy2(flow, RUN / "reviews" / "flow_review.json")
    print("flow_review.json -> reviews/")
else:
    print("NOTE: no flow_review.json in out/; nothing copied to reviews/")
sf = RUN / "social_feedback.json"
if not sf.exists():
    # Phase 5: read_social_feedback.py returned [] tonight (HANDOFF runner 9)
    sf.write_text("[]\n")
canvas = sorted(RUN.glob("slide-*.canvas.png"))
if canvas:
    sys.exit(f"refuse: canvas layers in {RUN}: {[c.name for c in canvas]}")
print(f"OK: {len(files)} files + thumbs/ -> {RUN}")

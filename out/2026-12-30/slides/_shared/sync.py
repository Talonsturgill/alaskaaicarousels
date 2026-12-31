#!/usr/bin/env python3
"""Inline the deck's shared sources into every slide (No.149).

A slide can't load a sibling file (render.py copies each slide alone into .resolved/),
so shared code is authored here and copied INTO each slide between markers:

  CSS:  /* @@SHARED tokens.css BEGIN */ ... /* @@SHARED tokens.css END */   (inside <style>)
  JS:   /* @@SHARED water.js BEGIN */  ... /* @@SHARED water.js END */      (inside a <script>)

Run after editing any file in _shared/:  python3 out/2026-12-30/slides/_shared/sync.py
Only the text between a slide's own markers changes; a slide without a marker is untouched.
"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SLIDES = HERE.parent
only = set(sys.argv[1:])
for f in sorted(SLIDES.glob("slide-*.html")):
    if only and f.name not in only:
        continue
    h = f.read_text()
    new = h
    for src in sorted(HERE.glob("*.css")) + sorted(HERE.glob("*.js")):
        name = src.name
        rx = re.compile(r"(/\* @@SHARED %s BEGIN \*/)(.*?)(/\* @@SHARED %s END \*/)"
                        % (re.escape(name), re.escape(name)), re.S)
        body = src.read_text()
        new = rx.sub(lambda m: m.group(1) + "\n" + body + "\n" + m.group(3), new)
    if new != h:
        f.write_text(new)
        print("synced", f.name)

#!/usr/bin/env python3
"""render.py — deterministic slide renderer for Alaska.Ai LinkedIn carousels.

Renders per-slide HTML files to exact-size PNGs via headless Chromium
(pre-installed in the cloud environment), and extracts an objective in-page
QA report (console/page errors, missing fonts, text-node geometry, clipped
or offscreen text) that downstream gates consume.

Conventions the slide HTML must follow (see SKILL.md for the full contract):
  - One file per slide, named  slide-01.html, slide-02.html, ...
  - Canvas is the viewport: design for exactly 1080x1350 CSS px (4:5).
  - Reference committed assets with the @@ASSETS@@ token, e.g.
      <link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css">
      <script src="@@ASSETS@@/js/noise.js"></script>
      fetch("@@ASSETS@@/geo/alaska-state.geo.json")
    The renderer resolves the token to an absolute file:// path.
  - NO external URLs (no CDNs, no Google Fonts, no http(s) at all).
  - If artwork draws asynchronously (canvas animation frames, fetched
    geodata), set  window.renderReady = new Promise(...)  and resolve it
    when the final frame is painted. The renderer awaits it (30s cap).

Usage:
  python .claude/skills/carousel-engine/render.py \
      --slides-dir out/run/slides --out-dir out/run/render [--scale 2] [--only 2,5]
      [--recycle-every 3]   (a fresh browser every N slides; 0 = never)

Exit codes: 0 = all slides rendered (warnings possible; read the report),
            1 = at least one slide hard-failed (JS error, timeout, missing PNG).
Writes: <out-dir>/slide-XX.png + <out-dir>/render_report.json
"""

import argparse
import base64
import glob
import hashlib
import json
import math
import re
import shutil
import sys
import os
import tempfile
import threading
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[3]
ASSETS_DIR = REPO_ROOT / "assets"

CHROMIUM_ARGS = [
    "--allow-file-access-from-files",   # lets slides fetch() committed geodata
    "--hide-scrollbars",
    "--force-color-profile=srgb",
    "--disable-lcd-text",               # subpixel AA looks wrong in screenshots
    "--font-render-hinting=none",       # fixes headless kerning/letter-spacing bugs
    "--enable-unsafe-swiftshader",      # software WebGL (experimental; probe before relying on it)
]

# Instrument canvas text BEFORE any slide script runs (add_init_script runs
# before all page scripts). Canvas fillText/strokeText ink is a raster bitmap:
# invisible to render.py's DOM walk, to copy_sync_check, to the LinkedIn ranker,
# and to accessibility, and it pixelates in the vector PDF. We record every
# non-empty text call so qa.py can WARN when a slide draws MEANINGFUL text on
# canvas (2026-07-19: S7 loop labels + S8 annotations were cx.fillText and had
# to be converted to DOM by hand; no gate saw the unauthored ones). The wrapper
# only observes and forwards; it never alters the drawn frame.
#
# AND THE INK BOX, SO TWO CANVAS STRINGS CAN BE CAUGHT SHARING IT (2026-09-07,
# run No.53). qa.py's text_collisions() has hard-failed overprinted DOM type
# since the beginning, and canvas type was invisible to it: no node, no line
# box, nothing to intersect. Run No.53 drew most of its type on canvas and paid
# TWO capped scoring rounds for it. Round 1 was capped for overlapping text on
# four slides; the round-2 repair right-aligned a value column to the gutter and
# printed SERVICESHQ003425CE092, a fifth collision the repair itself created,
# and round 2 was capped for that. Five pixel critics found them by eye, twice.
# measureText's actualBoundingBox* give the exact glyph extents from the
# alignment point and the baseline the call is using, so they carry textAlign
# and textBaseline already; multiplied through the transform they are a device
# box qa.py can intersect exactly like a DOM line box.
CANVAS_TEXT_HOOK_JS = """
(() => {
  try {
    window.__akCanvasText = [];
    window.__akCanvasSeq = 0;
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    for (const fn of ['fillText', 'strokeText']) {
      const orig = proto[fn];
      if (typeof orig !== 'function') continue;
      proto[fn] = function (text) {
        try {
          const s = (text == null ? '' : String(text));
          if (s.trim().length && window.__akCanvasText.length < 500) {
            /* MEASURE IT WHERE IT LANDS (2026-08-13). Capturing only the
               string let run No.32 ship a canvas label whose tail ran off the
               right frame edge: the render printed "MORE THAN 20. TWO READS
               DISA" and the claim-id was severed. Canvas has no layout engine,
               so nothing overflowed and nothing warned, and qa.py, copy_sync
               and the aggregate gate all returned clean. The scorer caught it
               by eye. Recording x/y and the measured advance makes the bound
               checkable; qa.py does the checking. */
            var _e = { text: s.slice(0, 80), fn: fn, font: this.font || '' };
            try {
              var _t = this.getTransform ? this.getTransform() : null;
              var _m = this.measureText(s);
              var _w = _m.width;
              _e.x = arguments[1]; _e.y = arguments[2];
              _e.w = _w;
              _e.align = this.textAlign || 'start';
              _e.canvas_w = this.canvas ? this.canvas.width : 0;
              _e.canvas_h = this.canvas ? this.canvas.height : 0;
              _e.canvas_id = this.canvas ? (this.canvas.__akId ||
                (this.canvas.__akId = 'c' + (++window.__akCanvasSeq))) : 'none';
              if (_t) {
                _e.sx = _t.a; _t_b = _t.b;
                _e.skew = (_t.b || 0) !== 0 || (_t.c || 0) !== 0;
                /* device-space span of the laid-out string */
                var _x0 = arguments[1];
                if (_e.align === 'center') _x0 = arguments[1] - _w / 2;
                else if (_e.align === 'right' || _e.align === 'end') _x0 = arguments[1] - _w;
                _e.dev_left = _t.a * _x0 + _t.e;
                _e.dev_right = _t.a * (_x0 + _w) + _t.e;
                /* THE INK BOX, for the canvas-text collision check (2026-09-07).
                   measureText's actualBoundingBox* are measured from the
                   alignment point textAlign gives and the line textBaseline
                   gives, so they already carry both settings and need no
                   correction here. They are the GLYPH extents, tighter than the
                   advance width above, which is what a collision has to be
                   judged on. dev_left/dev_right are left exactly as they were:
                   the off-frame check is fitted to the advance. */
                var _asc = _m.actualBoundingBoxAscent, _dsc = _m.actualBoundingBoxDescent;
                var _il = _m.actualBoundingBoxLeft, _ir = _m.actualBoundingBoxRight;
                if (isFinite(_asc) && isFinite(_dsc) && isFinite(_il) && isFinite(_ir)) {
                  _e.ink_left = _t.a * (arguments[1] - _il) + _t.e;
                  _e.ink_right = _t.a * (arguments[1] + _ir) + _t.e;
                  _e.ink_top = _t.d * (arguments[2] - _asc) + _t.f;
                  _e.ink_bottom = _t.d * (arguments[2] + _dsc) + _t.f;
                  _e.sy = _t.d;
                  /* AND THE SAME BOX AS A QUAD THROUGH THE WHOLE MATRIX
                     (2026-09-13, run No.58). The four numbers above use only
                     a and d, so a ROTATED string records a degenerate box and
                     every check skips it. Run No.58's slide 02 drew its axis
                     label '100 MW' under a 90-degree rotation, the DOM unit
                     guard was moved into its column by a round-two repair, and
                     the deck's defining number was destroyed with every
                     machine gate green. The full affine transform of the ink
                     box's four corners is exact for any rotation and costs
                     eight multiplies, and a polygon is what a rotated
                     collision has to be judged on. */
                  var _cx = [arguments[1] - _il, arguments[1] + _ir,
                             arguments[1] + _ir, arguments[1] - _il];
                  var _cy = [arguments[2] - _asc, arguments[2] - _asc,
                             arguments[2] + _dsc, arguments[2] + _dsc];
                  _e.quad = [];
                  for (var _q = 0; _q < 4; _q++) {
                    _e.quad.push(Math.round(10 * (_t.a * _cx[_q] + _t.c * _cy[_q] + _t.e)) / 10);
                    _e.quad.push(Math.round(10 * (_t.b * _cx[_q] + _t.d * _cy[_q] + _t.f)) / 10);
                  }
                }
              }
            } catch (e2) {}
            window.__akCanvasText.push(_e);
          }
        } catch (e) {}
        return orig.apply(this, arguments);
      };
    }
  } catch (e) {}
})();
"""

# A CIRCULAR GRADIENT POURED INTO AN ELLIPSE (2026-08-26). Canvas has no
# elliptical gradient. The only way to get one is to scale a circle inside a
# transform (translate, scale(1, ry/r), arc), which is what this deck's lit
# pools already do. Run No.41 added a type reserve to six slides written the
# other way -- createRadialGradient(0,0,24, 0,0,r) filled into
# ctx.ellipse(cx,cy,r,ry) with ry well under r -- so the ramp was CIRCULAR and
# the fill was ELLIPTICAL, and vertically the paint stopped while the ramp was
# still carrying about 0.30 alpha. Every one of the six slides got a hard arc
# across its ground. Four independent pixel critics reported that arc as the
# most conspicuous thing in the frame, one bug in one idiom cost a full editing
# round to put back, and no machine gate saw it: the render succeeded, nothing
# overflowed, contrast improved, and the arc is a legitimate shape as far as
# every existing measurement is concerned.
#
# This reads the two numbers that make it a defect. It records a fill only when
# ALL of the following hold, which is why it is quiet on honest drawing:
#   * the path is exactly one ellipse and nothing else,
#   * the fill style is a radial gradient whose LAST stop is transparent, so
#     the author's declared intent was a fade to nothing,
#   * the alpha still standing where the ellipse's SHORT axis cuts the ramp is
#     materially higher than the alpha at the long axis. A fill clipped equally
#     on both axes is a deliberate hard-edged blob and is not reported.
# Everything is measured in user space, where both the path and the gradient
# live, so the current transform distorts them together and cancels out.
# The wrapper only observes and forwards; it never alters the drawn frame.
#
# A RING WITH A FILLED MIDDLE (2026-09-07, run No.53). The same hook, a second
# reading, and it is the same lesson from the other end: canvas has no ring.
# createRadialGradient(x,y,r0, x,y,r1) paints every pixel INSIDE r0 with the
# colour at stop 0, so a concentric ramp whose first stop carries alpha is that
# ramp PLUS a flat disc of radius r0. Run No.53 wrote
#     createRadialGradient(CX,CY,S-6, CX,CY,S+96)   // "atmospheric limb"
# on seven slides and filled it over the frame in `lighter`, which added a flat
# wash across the whole globe and erased the az-142 terminator the entire deck
# argues from. Five pixel critics reported it five different ways -- "flat
# lighting", "no directional terminator", "a centred radial gradient" -- and
# finding the one cause took reading three reports together, two build rounds
# in. Nothing measured it, because every instrument was pointed at ink rather
# than at the ramp that made it. The repair is one line (start the ramp at 0
# and put the transparent stop at r0/r1), which is why catching it in round one
# is worth this much machinery.
#
# Recorded when ALL of these hold, so that honest drawing stays silent:
#   * the two circles are CONCENTRIC (a non-concentric ramp is a cone, which is
#     how this deck's lit spheres are shaded, and its interior is not flat),
#   * r0 > 0 and the alpha at stop 0 is over 0.01, so there IS a flat disc,
#   * the paint reaches past r0 -- a fillRect containing the centre, or a fill
#     of one concentric arc/ellipse at least as big as the core.
# The numbers travel (r0, r1, the stop-0 colour and its alpha, the composite
# operation, the core's share of the frame); qa.py holds every threshold.
GRADIENT_CLIP_HOOK_JS = """
(() => {
  try {
    window.__akGradientClip = [];
    window.__akFlatCore = [];
    window.__akAddGlow = [];
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    const gproto = window.CanvasGradient && window.CanvasGradient.prototype;
    if (!proto || !gproto) return;
    const meta = new WeakMap();
    const ALPHA_GAP = 0.03;   /* ~8/255: the step a hard edge needs to be seen */
    const TAIL_ALPHA = 0.02;  /* below this the author meant "fade to nothing" */

    const origRad = proto.createRadialGradient;
    if (typeof origRad === 'function') {
      proto.createRadialGradient = function (x0, y0, r0, x1, y1, r1) {
        const g = origRad.apply(this, arguments);
        try { meta.set(g, { x0: x0, y0: y0, x1: x1, y1: y1, r0: r0, r1: r1, stops: [] }); } catch (e) {}
        return g;
      };
    }
    const origStop = gproto.addColorStop;
    if (typeof origStop === 'function') {
      gproto.addColorStop = function (off, col) {
        try {
          const m = meta.get(this);
          if (m && m.stops.length < 32) m.stops.push([Number(off), String(col)]);
        } catch (e) {}
        return origStop.apply(this, arguments);
      };
    }

    /* Alpha of a colour string. Anything we cannot read is treated as opaque,
       which can only make the check QUIETER (an opaque tail is not a fade). */
    const alphaOf = (c) => {
      c = (c || '').trim().toLowerCase();
      if (c === 'transparent') return 0;
      let m = c.match(/^rgba?\\(([^)]+)\\)$/);
      if (m) {
        const p = m[1].split(/[,\\/\\s]+/).filter((s) => s.length);
        return p.length >= 4 ? Math.max(0, Math.min(1, parseFloat(p[3]))) : 1;
      }
      m = c.match(/^#([0-9a-f]{8})$/);
      if (m) return parseInt(m[1].slice(6), 16) / 255;
      m = c.match(/^#([0-9a-f]{4})$/);
      if (m) return parseInt(m[1].slice(3) + m[1].slice(3), 16) / 255;
      return 1;
    };
    /* Alpha the ramp is carrying at offset t, linearly between its stops. */
    const alphaAt = (stops, t) => {
      if (!stops.length) return 1;
      const s = stops.slice().sort((a, b) => a[0] - b[0]);
      if (t <= s[0][0]) return alphaOf(s[0][1]);
      if (t >= s[s.length - 1][0]) return alphaOf(s[s.length - 1][1]);
      for (let i = 1; i < s.length; i++) {
        if (t <= s[i][0]) {
          const span = s[i][0] - s[i - 1][0];
          const f = span <= 0 ? 1 : (t - s[i - 1][0]) / span;
          return alphaOf(s[i - 1][1]) * (1 - f) + alphaOf(s[i][1]) * f;
        }
      }
      return alphaOf(s[s.length - 1][1]);
    };

    /* A RING WITH A FILLED MIDDLE (2026-09-07). createRadialGradient paints
       every pixel INSIDE its inner circle with the colour at stop 0. So a
       concentric ramp with r0 > 0 and any alpha at stop 0 is not an annulus:
       it is that annulus plus a flat disc of radius r0. Recorded here with the
       numbers; qa.py holds the thresholds and the verdict. */
    const FLAT_MAX = 24;
    const flatCore = (ctx, how, cover) => {
      try {
        if (window.__akFlatCore.length >= FLAT_MAX) return;
        const m = meta.get(ctx.fillStyle);
        if (!m || !(m.r0 > 0) || !m.stops.length) return;
        if (Math.abs(m.x0 - m.x1) > 0.5 || Math.abs(m.y0 - m.y1) > 0.5) return;
        const a0 = alphaAt(m.stops, 0);
        if (!(a0 > 0.01)) return;
        if (!cover(m)) return;                 /* the paint has to reach past r0 */
        const t = ctx.getTransform ? ctx.getTransform() : null;
        const sx = t ? Math.abs(t.a) : 1, sy = t ? Math.abs(t.d) : 1;
        const cw = (ctx.canvas && ctx.canvas.width) || 0;
        const ch = (ctx.canvas && ctx.canvas.height) || 0;
        const frac = (cw && ch) ? Math.PI * (m.r0 * sx) * (m.r0 * sy) / (cw * ch) : 0;
        const stops = m.stops.slice().sort((p, q) => p[0] - q[0]);
        const key = [Math.round(m.r0), Math.round(m.r1), how,
                     ctx.globalCompositeOperation].join('|');
        const hit = window.__akFlatCore.find((z) => z.key === key);
        if (hit) { hit.n++; return; }
        window.__akFlatCore.push({
          key: key, n: 1, how: how,
          r0: +m.r0.toFixed(1), r1: +m.r1.toFixed(1),
          a0: +a0.toFixed(3), col0: String(stops[0][1]).slice(0, 32),
          op: ctx.globalCompositeOperation, alpha: +(ctx.globalAlpha).toFixed(3),
          core_frac: +frac.toFixed(4),
          cx: Math.round(t ? t.a * m.x1 + t.e : m.x1),
          cy: Math.round(t ? t.d * m.y1 + t.f : m.y1),
          canvas_w: cw, canvas_h: ch
        });
      } catch (e) {}
    };

    /* A LIGHT WITH NO SOURCE (2026-09-14, run No.59). AKHOLD.contact laid a
       SCREENED radial blob down-light of every foot in the deck: the brightest
       region on nine frames out of nine, with nothing in any picture emitting
       it. Five pixel critics reviewing disjoint slides in five separate
       contexts each named it, three of them as "a glowing manhole", and every
       machine gate passed it, because qa.py's contact rule measures the
       DIFFERENCE between two declared rects and a bright pool beside a dark
       hole satisfies a difference test perfectly.
       Measured on the pixels, it is not separable: over this deck's nine
       frames rendered both ways, the brightest region near a contact ran 25 to
       72 L* above its local baseline BEFORE the fix and 18 to 75 after, because
       the neighbourhood is full of legitimately bright objects and type.
       At the BRUSH it is exact and needs no threshold: an additive radial ramp
       IS a painted light, whatever it lands on. So every one of them is
       recorded here, in design space, with no verdict attached -- the house
       paints honest additive radials all the time (window glow, speckle,
       lamp bloom). qa.py holds the one question that can be answered without
       taste: is this light sitting on a region the same slide DECLARED as its
       contact shadow. */
    const GLOW_MAX = 24;
    const ADDITIVE = { 'screen': 1, 'lighter': 1, 'plus-lighter': 1,
                       'lighten': 1, 'color-dodge': 1 };
    const glow = (ctx, how) => {
      try {
        if (window.__akAddGlow.length >= GLOW_MAX) return;
        const op = ctx.globalCompositeOperation;
        if (!ADDITIVE[op]) return;
        const m = meta.get(ctx.fillStyle);
        if (!m || !(m.r1 > 0) || !m.stops.length) return;
        let amax = 0, col = '';
        for (const s of m.stops) {
          const a = alphaOf(s[1]) * (ctx.globalAlpha == null ? 1 : ctx.globalAlpha);
          if (a > amax) { amax = a; col = String(s[1]); }
        }
        if (amax <= 0.05) return;          /* a whisper is not a light */
        const t = ctx.getTransform ? ctx.getTransform() : null;
        const a = t ? t.a : 1, d = t ? t.d : 1;
        let x = t ? (t.a * m.x1 + t.c * m.y1 + t.e) : m.x1;
        let y = t ? (t.b * m.x1 + t.d * m.y1 + t.f) : m.y1;
        let rx = Math.abs(m.r1 * a), ry = Math.abs(m.r1 * d);
        /* into design (CSS) pixels, which is the space every declaration and
           every qa.py rect is written in */
        const cv = ctx.canvas;
        let k = 1, ox = 0, oy = 0;
        if (cv && cv.getBoundingClientRect) {
          const r = cv.getBoundingClientRect();
          if (r.width > 0 && cv.width > 0) {
            k = r.width / cv.width;
            ox = r.left + (window.scrollX || 0);
            oy = r.top + (window.scrollY || 0);
          }
        }
        const e = {
          key: [Math.round(x), Math.round(y), Math.round(m.r1), op, how].join('|'),
          n: 1, how: how, op: op,
          cx: Math.round(ox + x * k), cy: Math.round(oy + y * k),
          rx: +(rx * k).toFixed(1), ry: +(ry * k).toFixed(1),
          a_max: +amax.toFixed(3), col: col.slice(0, 32)
        };
        const hit = window.__akAddGlow.find((z) => z.key === e.key);
        if (hit) { hit.n++; return; }
        window.__akAddGlow.push(e);
      } catch (err) {}
    };

    const path = (ctx) => {
      if (!ctx.__akPath) ctx.__akPath = { ell: [], arcs: [], other: 0 };
      return ctx.__akPath;
    };
    const origBegin = proto.beginPath;
    proto.beginPath = function () {
      try { this.__akPath = { ell: [], arcs: [], other: 0 }; } catch (e) {}
      return origBegin.apply(this, arguments);
    };
    const origRect = proto.fillRect;
    if (typeof origRect === 'function') {
      proto.fillRect = function (x, y, w, h) {
        try {
          flatCore(this, 'fillRect', (m) =>
            x <= m.x1 && m.x1 <= x + w && y <= m.y1 && m.y1 <= y + h &&
            Math.min(Math.abs(w), Math.abs(h)) >= m.r0);
          glow(this, 'fillRect');
        } catch (e) {}
        return origRect.apply(this, arguments);
      };
    }
    const origEllipse = proto.ellipse;
    if (typeof origEllipse === 'function') {
      proto.ellipse = function (x, y, rx, ry) {
        try { path(this).ell.push({ x: x, y: y, rx: Math.abs(rx), ry: Math.abs(ry) }); } catch (e) {}
        return origEllipse.apply(this, arguments);
      };
    }
    const origArc = proto.arc;
    if (typeof origArc === 'function') {
      proto.arc = function (x, y, r) {
        /* `other` still counts, so the ellipse check above is untouched; the
           circle itself is kept for the flat-core cover test. */
        try { const p = path(this); p.other++; p.arcs.push({ x: x, y: y, r: Math.abs(r) }); } catch (e) {}
        return origArc.apply(this, arguments);
      };
    }
    for (const fn of ['arcTo', 'rect', 'roundRect', 'moveTo', 'lineTo',
                      'quadraticCurveTo', 'bezierCurveTo']) {
      const orig = proto[fn];
      if (typeof orig !== 'function') continue;
      proto[fn] = function () {
        try { path(this).other++; } catch (e) {}
        return orig.apply(this, arguments);
      };
    }

    const origFill = proto.fill;
    proto.fill = function () {
      try {
        glow(this, 'fill');
        if (!(arguments.length && arguments[0] && typeof arguments[0] === 'object')) {
          const p = path(this);
          /* one concentric disc, drawn as an arc or an ellipse, is the other
             way a flat core reaches the frame */
          const solo = (p.arcs.length === 1 && p.ell.length === 0 && p.other === 1)
            ? { x: p.arcs[0].x, y: p.arcs[0].y, r: p.arcs[0].r }
            : ((p.ell.length === 1 && p.arcs.length === 0 && p.other === 0)
              ? { x: p.ell[0].x, y: p.ell[0].y, r: Math.min(p.ell[0].rx, p.ell[0].ry) }
              : null);
          if (solo) {
            flatCore(this, 'fill', (m) =>
              Math.hypot(solo.x - m.x1, solo.y - m.y1) <= 1 && solo.r >= m.r0);
          }
          if (p.ell.length === 1 && p.other === 0 &&
              window.__akGradientClip.length < 40) {
            const e = p.ell[0], m = meta.get(this.fillStyle);
            if (m && m.r1 > 0 && Math.abs(e.rx - e.ry) > 0.5 && m.stops.length) {
              const tail = alphaAt(m.stops, 1);
              if (tail <= TAIL_ALPHA) {
                /* Where each axis of the ellipse cuts the ramp, as an offset
                   along the ramp measured from the ramp's own outer centre. */
                const tOf = (px, py) =>
                  Math.hypot(px - m.x1, py - m.y1) / m.r1;
                const tShort = Math.min(
                  e.rx <= e.ry ? tOf(e.x - e.rx, e.y) : tOf(e.x, e.y - e.ry),
                  e.rx <= e.ry ? tOf(e.x + e.rx, e.y) : tOf(e.x, e.y + e.ry));
                const tLong = Math.min(
                  e.rx > e.ry ? tOf(e.x - e.rx, e.y) : tOf(e.x, e.y - e.ry),
                  e.rx > e.ry ? tOf(e.x + e.rx, e.y) : tOf(e.x, e.y + e.ry));
                const aShort = alphaAt(m.stops, tShort), aLong = alphaAt(m.stops, tLong);
                if (aShort - aLong >= ALPHA_GAP) {
                  const key = [e.rx, e.ry, m.r1].map((v) => Math.round(v)).join('|');
                  const hit = window.__akGradientClip.find((z) => z.key === key);
                  if (hit) { hit.n++; } else {
                    window.__akGradientClip.push({
                      key: key, n: 1,
                      rx: +e.rx.toFixed(1), ry: +e.ry.toFixed(1),
                      r1: +m.r1.toFixed(1),
                      t_short: +tShort.toFixed(3), t_long: +tLong.toFixed(3),
                      a_short: +aShort.toFixed(3), a_long: +aLong.toFixed(3),
                      cx: Math.round(e.x), cy: Math.round(e.y)
                    });
                  }
                }
              }
            }
          }
        }
      } catch (e) {}
      return origFill.apply(this, arguments);
    };
  } catch (e) {}
})();
"""

# --- A LAYER OF LIGHT MAY NOT END IN MID-AIR (2026-09-26) --------------------
# Run No.69's CRAFT FLOOR cycle drew slide 08's lamp glow on a 760 px layer and
# composited it in `screen`. The halo still carried a few levels of light at the
# layer's left edge, so the picture got a hard vertical edge at x 492, visible
# in the 432 px thumb, and render, qa and every gate passed it. Light has no
# edge of its own; a layer's bounding box is never where its light stops.
#
# MEASURED, NOT MODELLED. The hook reads the target canvas just before and just
# after every ADDITIVE drawImage and keeps the light the draw actually added,
# premultiplied (on a translucent canvas an additive draw can raise only the
# alpha). A seam is where that added light stops within a pixel: a straight
# row or column with LIT_STEP (1 level) or more one pixel in, past any
# anti-aliasing, and LIT_ZERO (0.25 level) or less two pixels out. A clip, a
# source rect past its source, a canvas filter, a negative size, smoothing and
# the target canvas's own boundary all show up the same way, because they are
# all the place the paint stopped, and a soft falloff never does. EVERY run on
# a line is kept, not only the longest.
#
# Records stay in the target canvas's own pixels until the report is collected,
# because a slide may paint a canvas and append it afterwards. They are placed
# on the page through the canvas's CONTENT box (border and padding removed)
# only when that is exact: object-fit is fill, and the canvas and every
# ancestor carry no transform, rotate, scale or offset-path beyond a positive
# axis-aligned scale and translation. A rotated, skewed or mirrored canvas is
# counted as UNPLACED rather than mapped onto an unrelated line; so is a seam
# on a canvas under a CSS filter or box reflection, which can paint it where
# the line probe does not look; so is a draw whose run, shorter than the floor
# it was measured at, spans LIT_SPAN design px at the canvas's final size. All
# of it is kept in one ledger per canvas and bitmap generation.
# Nothing here is a verdict: a later draw, a DOM plate, stacking order or CSS
# opacity can hide the line, so qa.py confirms the step in the shipped render.
#
# BOUNDED ON PURPOSE. Run No.69 built a wider version and withdrew it after
# eleven review rounds widened it each time (knowledge/FIELD_NOTES.md). This one
# measures axis-aligned seams only: a diagonal cut, from a draw through a
# rotation or a diagonal clip, is not looked for and is not claimed. Reading a
# canvas costs, so LIT_ON measured draws onto on-page canvases and LIT_OFF onto
# off-page ones per slide; a draw past either budget, a readback the browser
# refuses (a tainted canvas) and a seam that can't be placed are each COUNTED
# and reported by qa.py, never dropped in silence. Additive FILLS are not this
# hook's: a radial ramp clipped by its shape is GRADIENT_CLIP_HOOK_JS's.
LIT_EDGE_HOOK_JS = """
(() => {
  try {
    /* framed documents are out of scope (render.py names each visible frame
       instead), so the hook costs them nothing (Codex, PR #403) */
    try { if (window.top !== window) return; } catch (e) { return; }
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto || typeof proto.drawImage !== 'function' ||
        typeof proto.getImageData !== 'function') return;
    /* ONE LEDGER per canvas and bitmap generation, with no entry cap, so no
       count can lose the canvas it belongs to; collection reads each entry
       against the canvas's final state (Codex, PR #403) */
    const book = window.__akLit = new Map(), ids = new WeakMap();
    let nextId = 0, lost = 0;
    const ADDITIVE = { 'screen': 1, 'lighter': 1, 'plus-lighter': 1,
                       'lighten': 1, 'color-dodge': 1 };
    const LIT_ON = 16, LIT_OFF = 24, LIT_RAW = 256, LIT_MAX = 24, LIT_CANDS = 4096, LIT_SHORTS = 512;
    /* the largest bitmap read back, in pixels: three times a 2x slide canvas.
       A larger target is counted, never read (Codex, PR #403) */
    const LIT_AREA = 3 * 2160 * 2700;
    /* the ledger holds each canvas WEAKLY, so a scratch canvas can be
       collected with its bitmap, and it holds at most LIT_BOOK entries; a
       draw that finds it full after a sweep of collected canvases can't be
       attributed, so it is counted as skipped (Codex, PR #403) */
    const LIT_BOOK = 65536, LIT_SWEEP = 4096;
    let sweepIn = 1;
    /* and at most LIT_WORK bitmap pixels read back across the whole slide,
       sixteen 2x slide canvases, which is eight measured draws of that size
       since each reads its target twice (before and after); a draw past it
       is counted as skipped, so the hook's own cost is bounded whatever the
       slide does (Codex, PR #403) */
    const LIT_WORK = 16 * 2160 * 2700;
    let work = 0;
    const LIT_SPAN = 40, LIT_PRE = 8, LIT_STEP = 1.0, LIT_ZERO = 0.25;
    let nOn = 0, nOff = 0;
    const origDraw = proto.drawImage, origGet = proto.getImageData;
    const lum = (d, i) => (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) * d[i + 3] / 255;
    /* SETTING a canvas's width or height, even to the same value, clears its
       bitmap and can change its scale, so every measurement keeps the canvas's
       generation and one from an earlier generation is dropped at collection.
       The generation is counted from ONE MutationObserver on each canvas in the
       ledger, which sees every change to its own width and height content
       attributes (in no namespace, exact local name) whatever API made it: the
       IDL setters, setAttribute, an Attr, a NamedNodeMap. Its queue is flushed
       synchronously before any generation is read (Codex, PR #403). */
    const gens = new WeakMap();
    const flush = (recs) => {
      for (const m of recs)
        if (m.attributeNamespace === null && (m.attributeName === 'width' || m.attributeName === 'height'))
          gens.set(m.target, (gens.get(m.target) || 0) + 1);
    };
    const mo = window.MutationObserver ? new window.MutationObserver(flush) : null;
    const watch = (cv) => {
      try { if (mo) mo.observe(cv, { attributes: true, attributeFilter: ['width', 'height'] }); } catch (e) {}
    };
    const gen = (cv) => { if (mo) flush(mo.takeRecords()); return gens.get(cv) || 0; };
    /* the entry for the canvas's CURRENT bitmap; a new generation starts a
       new entry, because the earlier one's light was erased */
    const entry = (cv) => {
      let id = ids.get(cv);
      if (id === undefined) { id = nextId++; ids.set(cv, id); watch(cv); }
      let e = book.get(id);
      if (!e || e.g !== gen(cv)) {
        if (!e && book.size >= LIT_BOOK) {
          /* a full ledger is swept for collected canvases once per
             LIT_SWEEP draws that find it full, not on every one */
          if (--sweepIn <= 0) {
            sweepIn = LIT_SWEEP;
            for (const [k, z] of book) if (!z.ref.deref()) book.delete(k);
          }
          if (book.size >= LIT_BOOK) return null;
        }
        e = { ref: new WeakRef(cv), g: gen(cv), lit: 0, skipped: 0, over: 0, failed: 0,
              shortV: 0, shortH: 0, raw: [], shorts: [] };
        book.set(id, e);
      }
      return e;
    };
    /* CanvasRenderingContext2D.reset() clears the bitmap as a resize does */
    /* a clearRect or a putImageData can erase or rewrite the light a
       record measured, and neither the rectangle nor the call can say which
       (a clip can keep part of a clear; a full put is also how a slide tone-
       maps its own pixels). So when one touches a record's pixels, the
       canvas is read back once, within the work budget, and a record is kept
       only if its step is still in the bitmap. Past the budget the records
       are retired and the call is counted as unexamined (Codex, PR #403) */
    /* a call that misses the records' bounding box costs four comparisons;
       past LIT_PROBE records the scan is not made and the call is taken as
       touching, so its cost is the readback budget's (Codex, PR #403) */
    const LIT_PROBE = 4096;
    /* and at most LIT_SCANS record comparisons per slide across every probe:
       past it a probe is taken as touching, so a loop of clears between
       sparse seams spends the readback budget (and is counted) instead of
       scanning forever (Codex, PR #403) */
    const LIT_SCANS = 4000000;  let scans = 0;
    const grow = (e, r) => {
      const bx = r.axis === 'v' ? [r.line - 2, r.a0, r.line + 1, r.a1] : [r.a0, r.line - 2, r.a1, r.line + 1];
      if (!e.bb) e.bb = bx;
      else e.bb = [Math.min(e.bb[0], bx[0]), Math.min(e.bb[1], bx[1]), Math.max(e.bb[2], bx[2]), Math.max(e.bb[3], bx[3])];
    };
    const touches = (e, x0, y0, x1, y1) => {
      const b = e.bb;
      if (!b || b[0] > x1 || b[2] < x0 || b[1] > y1 || b[3] < y0) return false;
      const n = e.raw.length + e.shorts.length;
      if (n > LIT_PROBE || scans + n > LIT_SCANS) return true;
      scans += n;
      const hit = (r) =>
        r.axis === 'v' ? (r.line + 1 >= x0 && r.line - 2 <= x1 && r.a1 >= y0 && r.a0 <= y1)
                       : (r.line + 1 >= y0 && r.line - 2 <= y1 && r.a1 >= x0 && r.a0 <= x1);
      return e.raw.some(hit) || e.shorts.some(hit);
    };
    /* a SOFT recheck is for paint that may or may not have covered the light
       (a source-over draw or fill): at most LIT_COVER per slide, and never
       past the budget, where it is simply not made rather than retiring the
       records, so covering paint can't turn a real seam into a gap
       (Codex, PR #403) */
    const LIT_COVER = 4;  let covers = 0;
    const LIT_RECHECKS = 256;  let rechecks = 0;
    const recheck = (ctx, cv, x0, y0, x1, y1, soft) => {
      const id = ids.get(cv), e = id !== undefined && book.get(id);
      if (!e || e.g !== gen(cv)) return;
      const W = cv.width, H = cv.height;
      /* the soft cap is checked before the records are scanned, so a paint
         loop past it costs nothing (Codex, PR #403) */
      if (soft && (covers >= LIT_COVER || work + W * H > LIT_WORK)) return;
      if (!touches(e, x0, y0, x1, y1)) return;
      if (soft) covers++;
      /* and at most LIT_RECHECKS readbacks per slide, whatever their size: a
         loop rewriting a tiny canvas can't make one per call (Codex, PR #403) */
      if (work + W * H > LIT_WORK || ++rechecks > LIT_RECHECKS) {
        gens.set(cv, gen(cv) + 1);
        const z = entry(cv);
        if (z) z.skipped++; else lost++;
        return;
      }
      work += W * H;
      let d;
      try { d = origGet.call(ctx, 0, 0, W, H).data; }
      catch (err) {
        /* the bitmap can't be read back (tainted since it was measured): the
           records are retired and the refusal is counted (Codex, PR #403) */
        gens.set(cv, gen(cv) + 1);
        const z = entry(cv);
        if (z) z.failed++; else lost++;
        return;
      }
      const L = (x, y) => (x < 0 || y < 0 || x >= W || y >= H) ? 0 : lum(d, (y * W + x) * 4);
      /* each record is cut to the stretches where its step (a 5 px running
         mean along the line) still holds, so a seam rewritten in part keeps
         the part that survives (Codex, PR #403) */
      /* the pieces are bounded: never more than the records held before, or
         4096, whichever is more; past that the call is counted (Codex, PR #403) */
      let room = Math.max(e.raw.length + e.shorts.length, 4096), cut = false;
      const pieces = (r) => {
        const lead = r.side === 'left' || r.side === 'top';
        const cin = lead ? r.line : r.line - 1, cout = lead ? r.line - 2 : r.line + 1;
        const n = r.a1 - r.a0, st = new Float32Array(n);
        for (let i = 0; i < n; i++) {
          const a = r.a0 + i;
          st[i] = r.axis === 'v' ? L(cin, a) - L(cout, a) : L(a, cin) - L(a, cout);
        }
        const out = [];
        let start = -1;
        for (let i = 0; i <= n; i++) {
          let ok = false;
          if (i < n) {
            let sum = 0, cnt = 0;
            for (let j = Math.max(0, i - 2); j <= Math.min(n - 1, i + 2); j++) { sum += st[j]; cnt++; }
            ok = sum / cnt >= LIT_STEP;
          }
          if (ok && start < 0) start = i;
          if (!ok && start >= 0) {
            if (room > 0) { out.push(Object.assign({}, r, { a0: r.a0 + start, a1: r.a0 + i })); room--; }
            else cut = true;
            start = -1;
          }
        }
        return out;
      };
      e.raw = e.raw.flatMap(pieces); e.shorts = e.shorts.flatMap(pieces);
      if (cut) e.over++;
      /* every measured seam is gone: the draws that made them no longer count
         toward a crop or placement notice; draws that recorded no seam at
         all (feathered light) still do, since their light may remain for a
         crop to cut (Codex, PR #403) */
      if (!e.raw.length && !e.shorts.length && !cut) e.lit = e.seamless || 0;
    };
    /* a user-space rect in bitmap px, through the current transform; a bent
       transform gives the whole canvas */
    const devRect = (ctx, x, y, w, h) => {
      const cv = ctx.canvas, t = ctx.getTransform ? ctx.getTransform() : null;
      if (t && !(Math.abs(t.b) < 1e-9 && Math.abs(t.c) < 1e-9)) return [0, 0, cv.width, cv.height];
      const ax = t ? t.a : 1, dy = t ? t.d : 1, ex = t ? t.e : 0, fy = t ? t.f : 0;
      return [Math.min(ax * x + ex, ax * (x + w) + ex), Math.min(dy * y + fy, dy * (y + h) + fy),
              Math.max(ax * x + ex, ax * (x + w) + ex), Math.max(dy * y + fy, dy * (y + h) + fy)];
    };
    const origClear = proto.clearRect;
    if (typeof origClear === 'function') proto.clearRect = function (x, y, w, h) {
      const res = origClear.apply(this, arguments);
      try {
        /* the native call coerced its arguments (Web IDL doubles): so do we */
        const [x0, y0, x1, y1] = devRect(this, Number(x), Number(y), Number(w), Number(h));
        recheck(this, this.canvas, x0, y0, x1, y1);
      } catch (err) {}
      return res;
    };
    /* putImageData ignores the transform, the clip and compositing, and
       writes exactly its dirty rectangle */
    const origPut = proto.putImageData;
    if (typeof origPut === 'function') proto.putImageData = function (img, dx, dy) {
      const res = origPut.apply(this, arguments);
      try {
        /* dx and dy are Web IDL longs, coerced as the native call did */
        dx = Number(dx) | 0; dy = Number(dy) | 0;
        let x = 0, y = 0, w = img.width, h = img.height;
        if (arguments.length >= 7) {
          x = +arguments[3] | 0; y = +arguments[4] | 0; w = +arguments[5] | 0; h = +arguments[6] | 0;
          if (w < 0) { x += w; w = -w; }
          if (h < 0) { y += h; h = -h; }
          const xe = Math.min(img.width, x + w), ye = Math.min(img.height, y + h);
          x = Math.max(0, x); y = Math.max(0, y); w = xe - x; h = ye - y;
        }
        if (w > 0 && h > 0) recheck(this, this.canvas, dx + x, dy + y, dx + x + w, dy + y + h);
      } catch (err) {}
      return res;
    };
    const origReset = proto.reset;
    if (typeof origReset === 'function') proto.reset = function () {
      try { if (this.canvas) gens.set(this.canvas, gen(this.canvas) + 1); } catch (e) {}
      return origReset.apply(this, arguments);
    };
    const before = (ctx) => {
      if (!ADDITIVE[ctx.globalCompositeOperation]) return null;
      const cv = ctx.canvas;
      if (!cv || !(cv.width > 0 && cv.height > 0)) return null;
      /* a canvas that is connected but not rendered (display:none, hidden,
         wholly outside the frame) is a staging canvas: it spends the off-page
         budget, and a draw skipped on any canvas is counted only if that
         canvas is shown when the report is taken (Codex, PR #403) */
      const e = entry(cv);
      if (!e) { lost++; return null; }
      /* a draw that no budget can admit is attributed without a layout query:
         a sprite loop past its budget costs a counter, not a reflow per call
         (Codex, PR #403) */
      if (cv.width * cv.height > LIT_AREA || work + 2 * cv.width * cv.height > LIT_WORK ||
          (nOn >= LIT_ON && nOff >= LIT_OFF)) { e.skipped++; return null; }
      /* once EITHER budget is full, a connected canvas's placement is looked
         up at most once per 32 of its draws; a detached one needs no lookup
         (Codex, PR #403) */
      const placed = !cv.isConnected ? false
                   : (nOn >= LIT_ON || nOff >= LIT_OFF
                      ? (e.shownAt > 0 && e.draws - e.shownAt < 32 ? e.placed : null) : null);
      const pl = placed === null ? shown(cv) : placed;
      if (placed === null) { e.placed = pl; e.shownAt = e.draws || 1; }
      e.draws = (e.draws || 0) + 1;
      if (pl ? nOn >= LIT_ON : nOff >= LIT_OFF) { e.skipped++; return null; }
      if (pl) nOn++; else nOff++;
      work += 2 * cv.width * cv.height;
      try {
        return { op: ctx.globalCompositeOperation,
                 d: origGet.call(ctx, 0, 0, cv.width, cv.height).data };
      } catch (err) { e.failed++; return null; }
    };
    const after = (ctx, b) => {
      const cv = ctx.canvas, W = cv.width, H = cv.height;
      const e = entry(cv);
      if (!e) { lost++; return; }
      let a;
      try { a = origGet.call(ctx, 0, 0, W, H).data; }
      catch (err) { e.failed++; return; }
      if (a.length !== b.d.length) return;
      const D = new Float32Array(W * H);
      let any = false;
      for (let p = 0, i = 0; p < D.length; p++, i += 4) {
        const v = lum(a, i) - lum(b.d, i);
        if (v > 0) { D[p] = v; any = true; }
      }
      if (!any) return;
      e.lit++;
      /* the shortest run worth keeping, in canvas px: LIT_SPAN design px at
         the scale the canvas is shown at now, LIT_PRE while that is unknown.
         The longest run dropped under that floor is kept per axis, so
         collection can tell exactly whether the final scale makes it a seam
         of LIT_SPAN design px (Codex, PR #403) */
      let preV = LIT_PRE, preH = LIT_PRE;
      const b0 = cv.isConnected && placeable(cv) ? box(cv) : null;
      if (b0) {
        /* down to one backing pixel: on a canvas enlarged 40x or more a
           single pixel is already a seam (Codex, PR #403) */
        preV = Math.max(1, Math.floor(LIT_SPAN * H / b0.h));
        preH = Math.max(1, Math.floor(LIT_SPAN * W / b0.w));
      }
      const at = (x, y) => (x < 0 || y < 0 || x >= W || y >= H) ? 0 : D[y * W + x];
      /* line c is the boundary between pixel c-1 and pixel c. 'left'/'top':
         the light begins at the line; 'right'/'bottom': it ends there */
      const scan = (axis) => {
        const v = axis === 'v', nLine = v ? W : H, nAlong = v ? H : W, pre = v ? preV : preH;
        const val = v ? ((c, s) => at(c, s)) : ((c, s) => at(s, c));
        const sides = v ? [['left', 1, -2], ['right', -2, 1]] : [['top', 1, -2], ['bottom', -2, 1]];
        /* short runs: the LIT_SHORTS longest are kept by position, in a
           small heap, so a longer run displaces grain and never the reverse,
           and tiles too small alone can still join into a seam; one dropped
           is counted when it is a quarter of the floor or more, or 2 px or
           more while the scale is unknown (Codex, PR #403) */
        const quarter = b0 ? Math.max(1, Math.floor(pre / 4)) : 2;
        const heap = [];
        const hpush = (k) => {
          const len = k[3] - k[2];
          if (heap.length < LIT_SHORTS) {
            heap.push(k);
            for (let i = heap.length - 1; i > 0;) {
              const p = (i - 1) >> 1;
              if (heap[p][3] - heap[p][2] <= len) break;
              [heap[p], heap[i]] = [heap[i], heap[p]]; i = p;
            }
            return null;
          }
          if (heap[0][3] - heap[0][2] >= len) return k;
          const out = heap[0]; heap[0] = k;
          for (let i = 0;;) {
            const l = 2 * i + 1, r = l + 1;
            let m = i;
            if (l < heap.length && heap[l][3] - heap[l][2] < heap[m][3] - heap[m][2]) m = l;
            if (r < heap.length && heap[r][3] - heap[r][2] < heap[m][3] - heap[m][2]) m = r;
            if (m === i) break;
            [heap[m], heap[i]] = [heap[i], heap[m]]; i = m;
          }
          return out;
        };
        const cands = [], shorts = heap;
        let over = false;
        for (let c = 0; c <= nLine; c++) {
          for (const [side, inO, outO] of sides) {
            let run = 0, start = 0, mx = 0;
            for (let s = 0; s <= nAlong; s++) {
              const vin = s < nAlong ? val(c + inO, s) : 0;
              if (s < nAlong && vin >= LIT_STEP && val(c + outO, s) <= LIT_ZERO) {
                if (run === 0) { start = s; mx = 0; }
                run++; if (vin > mx) mx = vin;
              } else {
                /* a run under the floor is kept by position, so collection can
                   join it with the next draw's on the same line (two 30 px
                   draws can make one 60 px seam); past LIT_SHORTS a draw keeps
                   only its longest, tested alone against the final scale
                   (Codex, PR #403) */
                if (run >= 1 && run < pre) {
                  const gone = hpush([side, c, start, start + run, mx]);
                  if (gone && gone[3] - gone[2] >= quarter) {
                    over = true;
                    const gl = gone[3] - gone[2];
                    if (v) { if (gl > e.shortV) e.shortV = gl; }
                    else if (gl > e.shortH) e.shortH = gl;
                  }
                }
                if (run >= pre) {
                  /* bounded before the sort: a fragmented mask can make runs by
                     the hundred thousand; past the bound the draw is counted */
                  if (cands.length < LIT_CANDS) cands.push([side, c, start, start + run, mx]);
                  else over = true;
                }
                run = 0;
              }
            }
          }
        }
        /* the tolerant test lights the lines either side of a seam too; keep
           one per stretch, on the line where the added light jumps most */
        if (over) rawOver = true;
        /* the tolerant test also lights the line either side of a seam. Each
           candidate is first moved to the line within one pixel where the
           added light jumps most, and only candidates that land on the SAME
           line over overlapping stretches are one seam: two real seams two
           backing pixels apart stay two, because a canvas enlarged by CSS can
           put them far apart on the page (Codex, PR #403) */
        const refine = (k) => {
          const lead = k[0] === 'left' || k[0] === 'top';
          let line = k[1], best = -Infinity;
          for (let c = Math.max(0, k[1] - 1); c <= Math.min(nLine, k[1] + 1); c++) {
            let j = 0;
            for (let s = k[2]; s < k[3]; s += (k[3] - k[2] > 8 ? 2 : 1))
              j += lead ? val(c, s) - val(c - 1, s) : val(c - 1, s) - val(c, s);
            if (j > best) { best = j; line = c; }
          }
          return line;
        };
        /* refine every run to its line, then merge runs on the same side and
           line that overlap, in one sorted pass: linear after the sort, never
           a scan of every kept run (Codex, PR #403) */
        const merge = (list) => {
          const rs = list.map((k) => [k[0], refine(k), k[2], k[3], k[4]]);
          rs.sort((p, q) => (p[0] < q[0] ? -1 : p[0] > q[0] ? 1 : 0) || p[1] - q[1] || p[2] - q[2]);
          const out = [];
          for (const r of rs) {
            const z = out[out.length - 1];
            if (z && z[0] === r[0] && z[1] === r[1] && r[2] < z[3]) {
              z[3] = Math.max(z[3], r[3]); z[4] = Math.max(z[4], r[4]);
            } else out.push(r);
          }
          return out;
        };
        for (const k of merge(shorts)) {
          const r = { op: b.op, axis: axis, side: k[0], line: k[1], a0: k[2], a1: k[3], mx: k[4] };
          e.shorts.push(r); grow(e, r);
        }
        /* the longest seams take the draw's LIT_RAW places first; LIT_RAW is
           per DRAW, so no canvas can spend another's (at most LIT_ON + LIT_OFF
           draws are measured, which bounds the total) */
        for (const k of merge(cands).sort((p, q) => (q[3] - q[2]) - (p[3] - p[2]))) {
          if (nRaw >= LIT_RAW) { rawOver = true; continue; }
          nRaw++;
          const r = { op: b.op, axis: axis, side: k[0], line: k[1], a0: k[2], a1: k[3], mx: k[4] };
          e.raw.push(r); grow(e, r);
        }
      };
      let nRaw = 0, rawOver = false;
      const n0 = e.raw.length + e.shorts.length;
      scan('v'); scan('h');
      if (rawOver) e.over++;
      /* a lit draw that recorded no seam: kept apart, so erasing another
         draw's seams can't forget its light (Codex, PR #403) */
      else if (e.raw.length + e.shorts.length === n0) e.seamless = (e.seamless || 0) + 1;
    };
    /* the COMPOSED tree, the one that renders: a slotted element's parent is
       its slot, and a shadow root's parent is its host (Codex, PR #403) */
    const up = (el) => el.assignedSlot || el.parentElement ||
                       (el.parentNode && el.parentNode.host) || null;
    /* which axes an ancestor clips its descendants on: overflow or paint
       containment, and only on a box that has a clipping box at all, so an
       inline or display:contents ancestor clips nothing (Codex, PR #403) */
    const replaced = (el) => !!el && ((window.SVGSVGElement && el instanceof window.SVGSVGElement) ||
      /^(IMG|VIDEO|CANVAS|IFRAME|EMBED|OBJECT|INPUT|SELECT|TEXTAREA|BUTTON)$/.test(el.tagName || ''));
    const clipAxes = (cs, containOnly, el) => {
      /* no clipping box: display:contents or none, or a NON-REPLACED inline
         box; an inline <svg> viewport or other replaced box does clip */
      if (/^(contents|none)$/.test(cs.display || '')) return [false, false];
      if (cs.display === 'inline' && !replaced(el)) return [false, false];
      const cp = /paint|strict|content/.test(cs.contain || '') ||
                 /^(auto|hidden)$/.test(cs.contentVisibility || '');   /* implies paint containment */
      if (containOnly) return [cp, cp];
      return [cp || (cs.overflowX || 'visible') !== 'visible',
              cp || (cs.overflowY || 'visible') !== 'visible'];
    };
    /* an ancestor's clip rectangle in viewport px: its padding box, pushed
       out by overflow-clip-margin (from the box that property names) on each
       axis whose overflow is `clip` (Codex, PR #403) */
    const clipRect = (el, cs, containOnly) => {
      const q = el.getBoundingClientRect();
      /* the scale the box is shown at; an SVG viewport has no offset size, so
         its border-box size is rebuilt from client size and borders (Codex,
         PR #403) */
      const bw = el instanceof HTMLElement ? el.offsetWidth
               : el.clientWidth + el.clientLeft + (parseFloat(cs.borderRightWidth) || 0);
      const bh = el instanceof HTMLElement ? el.offsetHeight
               : el.clientHeight + el.clientTop + (parseFloat(cs.borderBottomWidth) || 0);
      const s = bw ? q.width / bw : 1, t = bh ? q.height / bh : 1;
      let L = q.left + el.clientLeft * s, T = q.top + el.clientTop * t;
      let R = L + el.clientWidth * s, B = T + el.clientHeight * t;
      /* the margin applies to an overflow: clip axis and to a paint
         containment clip (measured in Chromium: contain: paint and
         content-visibility honor it), unless a tighter overflow: hidden,
         scroll or auto clips that axis at the padding box (Codex, PR #403) */
      const pc = /paint|strict|content/.test(cs.contain || '') || /^(auto|hidden)$/.test(cs.contentVisibility || '');
      const mx = (o) => o === 'clip' || (pc && o === 'visible');
      const cx = containOnly ? pc : mx(cs.overflowX), cy = containOnly ? pc : mx(cs.overflowY);
      const m = String(cs.overflowClipMargin || '');
      if ((cx || cy) && m) {
        const f = (k) => parseFloat(cs[k]) || 0;
        const px = parseFloat((m.match(/-?[0-9.]+px/) || ['0'])[0]) || 0;
        let dl = 0, dt = 0, dr = 0, db = 0;
        if (/border-box/.test(m)) {
          dl = f('borderLeftWidth'); dr = f('borderRightWidth'); dt = f('borderTopWidth'); db = f('borderBottomWidth');
        } else if (/content-box/.test(m)) {
          dl = -f('paddingLeft'); dr = -f('paddingRight'); dt = -f('paddingTop'); db = -f('paddingBottom');
        }
        if (cx) { L -= (dl + px) * s; R += (dr + px) * s; }
        if (cy) { T -= (dt + px) * t; B += (db + px) * t; }
      }
      return [L, T, R, B];
    };
    /* the ancestors whose OVERFLOW actually clips an element: an absolutely
       or fixed positioned box escapes every overflow ancestor between it and
       its containing block, which is the nearest positioned ancestor (for
       absolute) or the nearest one with a transform, filter, perspective or
       containment (for fixed, and for absolute too) (Codex, PR #403).
       Transforms and containment don't apply to a non-replaced inline box, so
       there they make no containing block; a size query container is one
       (it implies layout containment) (Codex, PR #403) */
    const fixedCB = (cs, el) => {
      if ((cs.filter || 'none') !== 'none' || (cs.backdropFilter || 'none') !== 'none' ||
          /filter/.test(cs.willChange || '')) return true;
      if (el instanceof HTMLElement && cs.display === 'inline' && !replaced(el)) return false;
      return (cs.transform || 'none') !== 'none' || (cs.perspective || 'none') !== 'none' ||
        (cs.translate || 'none') !== 'none' || (cs.rotate || 'none') !== 'none' ||
        (cs.scale || 'none') !== 'none' ||
        /paint|layout|strict|content/.test(cs.contain || '') ||
        /^(auto|hidden)$/.test(cs.contentVisibility || '') ||      /* implies layout containment */
        /size/.test(cs.containerType || '') ||
        /transform|perspective/.test(cs.willChange || '');
    };
    const clippers = (el0) => {
      const out = [];
      const p0 = getComputedStyle(el0).position;
      let esc = p0 === 'absolute' || p0 === 'fixed' ? p0 : null;
      /* when the root leaves overflow visible, a body's overflow belongs to
         the viewport (which the frame intersection already is) and the body
         box clips nothing (Codex, PR #403) */
      const rs = getComputedStyle(document.documentElement);
      const bodyToViewport = rs.overflowX === 'visible' && rs.overflowY === 'visible';
      for (let el = up(el0); el && el.nodeType === 1; el = up(el)) {
        const cs = getComputedStyle(el);
        if (boxless(cs)) continue;          /* no box: no containing block, no clip */
        const cb = !esc || (esc === 'fixed' ? fixedCB(cs, el) : (cs.position !== 'static' || fixedCB(cs, el)));
        /* a body whose overflow belongs to the viewport still clips by
           paint containment, on both axes, and by nothing else */
        if (cb && !(el === document.body && bodyToViewport)) out.push([el, cs]);
        else if (cb && (/paint|strict|content/.test(cs.contain || '') ||
                        /^(auto|hidden)$/.test(cs.contentVisibility || ''))) out.push([el, cs, true]);
        if (cb) esc = null;
        if (cs.position === 'fixed') esc = 'fixed';
        else if (cs.position === 'absolute' && esc !== 'fixed') esc = 'absolute';
      }
      return out;
    };
    const frame = () => [document.documentElement.clientWidth || window.innerWidth,
                         document.documentElement.clientHeight || window.innerHeight];
    const shown = (cv) => {
      if (!cv || !cv.isConnected) return false;
      if (typeof cv.checkVisibility === 'function' &&
          !cv.checkVisibility({ visibilityProperty: true, opacityProperty: true })) return false;
      /* a filter opacity(0) on the canvas or an ancestor makes it as
         transparent as CSS opacity does: a staging canvas (Codex, PR #403) */
      for (let el = cv; el && el.nodeType === 1; el = up(el)) {
        const f = getComputedStyle(el).filter || 'none';
        if (f === 'none') continue;
        for (const m of f.matchAll(/opacity\(\s*([0-9.]+)(%?)\s*\)/g))
          if (parseFloat(m[1]) === 0) return false;
      }
      const r = cv.getBoundingClientRect(), [fw, fh] = frame();
      /* what is left of the canvas inside the frame and inside every
         ancestor's overflow clip, per clipping axis: a canvas wholly outside
         its wrapper's clip is not in the picture (Codex, PR #403) */
      let L = Math.max(r.left, 0), T = Math.max(r.top, 0);
      let R = Math.min(r.right, fw), B = Math.min(r.bottom, fh);
      for (const [el, cs, only] of clippers(cv)) {
        if (!(R > L && B > T)) break;
        /* a rotated or skewed clipper's padding box can't be read off its
           bounding box, so it never rejects here (cropped() counts it) */
        if (!flatChain(el)) continue;
        const [ox, oy] = clipAxes(cs, only, el);
        if (!ox && !oy) continue;
        const [cl, ct, cr, cb] = clipRect(el, cs, only);
        if (ox) { L = Math.max(L, cl); R = Math.min(R, cr); }
        if (oy) { T = Math.max(T, ct); B = Math.min(B, cb); }
      }
      if (!(r.width > 0 && r.height > 0)) return false;
      /* nothing of the box is left, but a filter that spreads or moves paint
         (a blur, a drop-shadow, an SVG filter) or a reflection can still
         paint it into the picture: kept, so it is counted rather than
         dropped. A colour-only filter paints nothing outside the box
         (Codex, PR #403) */
      if (R > L && B > T) return true;
      /* nothing of the box is left in view: kept only if a filter that
         spreads or moves paint reaches the frame from where it is */
      const ext = spreadExt(cv);
      return ext > 0 && r.right + ext > 0 && r.bottom + ext > 0 && r.left - ext < fw && r.top - ext < fh;
    };
    /* placed by its content box only when nothing on the way up rotates,
       skews, mirrors or bends it and the bitmap fills that box (object-fit
       fill, the default); anything else is counted, not guessed */
    const placeable = (cv) =>
      (getComputedStyle(cv).objectFit || 'fill') === 'fill' && flatChain(cv);
    /* true when nothing from el up rotates, skews, mirrors or bends it, so
       its bounding box is its real box on the page */
    const flatChain = (el0) => {
      for (let el = el0; el && el.nodeType === 1; el = up(el)) {
        const cs = getComputedStyle(el);
        if (boxless(cs)) continue;
        /* transforms don't apply to a non-replaced HTML inline box: inert
           there. An SVG <g> is display inline too, and its transform is live
           (Codex, PR #403) */
        if (el instanceof HTMLElement && cs.display === 'inline' && !replaced(el)) continue;
        const tf = cs.transform || 'none';
        if (tf !== 'none') {
          /* a flat 3D transform (translateZ(0), translate3d, scale3d) is
             serialized as matrix() here; matrix3d only appears with a real Z
             shift or perspective, which can't be placed (measured, PR #403) */
          const m = tf.match(/^matrix\\(([^)]*)\\)$/);
          if (!m) return false;
          const q = m[1].split(',').map(Number);
          if (!(q[0] > 0 && q[3] > 0 && Math.abs(q[1]) < 1e-6 && Math.abs(q[2]) < 1e-6)) return false;
        }
        const rot = cs.rotate || 'none';
        if (rot !== 'none' && !/^0(deg|rad|turn|grad)?$/.test(rot.trim())) return false;
        const sc = cs.scale || 'none';
        if (sc !== 'none' && sc.trim().split(/\\s+/).some((t) => !(parseFloat(t) > 0))) return false;
        const op = cs.offsetPath || 'none';
        if (op !== 'none') return false;
      }
      return true;
    };
    /* the canvas's CONTENT box on the page, where its bitmap is drawn: the
       bounding box less border and padding, scaled by whatever positive
       scale sits above it (Codex, PR #403) */
    const box = (cv) => {
      const r = cv.getBoundingClientRect();
      if (!(r.width > 0 && r.height > 0)) return null;
      const cs = getComputedStyle(cv), f = (q) => parseFloat(cs[q]) || 0;
      const ex = f('borderLeftWidth') + f('paddingLeft'), exR = f('borderRightWidth') + f('paddingRight');
      const ey = f('borderTopWidth') + f('paddingTop'), eyB = f('borderBottomWidth') + f('paddingBottom');
      let cw = parseFloat(cs.width), ch = parseFloat(cs.height);
      if (!(cw > 0 && ch > 0)) { cw = cv.offsetWidth - ex - exR; ch = cv.offsetHeight - ey - eyB; }
      else if (cs.boxSizing === 'border-box') { cw -= ex + exR; ch -= ey + eyB; }
      if (!(cw > 0 && ch > 0)) return null;
      const sx = r.width / (cw + ex + exR), sy = r.height / (ch + ey + eyB);
      return { x: r.left + (window.scrollX || 0) + ex * sx,
               y: r.top + (window.scrollY || 0) + ey * sy, w: cw * sx, h: ch * sy };
    };
    /* a CSS filter or a box reflection on the canvas or an ancestor can paint
       its seam somewhere the line probe does not look (a displaced
       drop-shadow): such a seam is counted, not confirmed (Codex, PR #403) */
    /* `moves`: an effect that can paint the canvas somewhere else (a
       drop-shadow, an SVG filter by url(), a box reflection), which can bring
       even the frame's own edge into the picture, so it is checked before that
       edge is exempted; any other filter only recolours in place */
    /* a display:contents element generates no box, so a filter, a
       reflection, a transform or a clip declared on it does nothing
       (Codex, PR #403) */
    const boxless = (cs) => cs.display === 'contents';
    /* how far a filter can carry paint past the box, in CSS px: three blur
       radii, a drop-shadow's offset plus three of its blur; an SVG filter or
       a reflection can reach anywhere (Codex, PR #403) */
    const spreadExt = (cv) => {
      let ext = 0;
      for (let el = cv; el && el.nodeType === 1; el = up(el)) {
        const cs = getComputedStyle(el);
        if (boxless(cs)) continue;
        if ((cs.webkitBoxReflect || 'none') !== 'none') return Infinity;
        const f = cs.filter || 'none';
        if (f === 'none') continue;
        if (/url\\(/.test(f)) return Infinity;
        /* the extent is in this element's own px: carried into viewport px
           by the scale its box is shown at, and unbounded if bent */
        if (!flatChain(el)) return Infinity;
        /* an SVG element has no offset size to measure its scale by */
        if (!(el instanceof HTMLElement)) return Infinity;
        const q = el.getBoundingClientRect();
        const k = Math.max(el.offsetWidth ? q.width / el.offsetWidth : 1,
                           el.offsetHeight ? q.height / el.offsetHeight : 1);
        for (const m of f.matchAll(/(blur|drop-shadow)\\(((?:[^()]|\\([^()]*\\))*)\\)/g)) {
          const px = (m[2].match(/-?[0-9.]+px/g) || []).map(parseFloat);
          if (m[1] === 'blur') ext += k * 3 * (px[0] || 0);
          else ext += k * (Math.max(Math.abs(px[0] || 0), Math.abs(px[1] || 0)) + 3 * (px[2] || 0));
        }
      }
      return ext;
    };
    const repainted = (cv, moves) => {
      for (let el = cv; el && el.nodeType === 1; el = up(el)) {
        const cs = getComputedStyle(el), f = cs.filter || 'none';
        if (boxless(cs)) continue;
        if ((cs.webkitBoxReflect || 'none') !== 'none') return true;
        if (f !== 'none' && (!moves || /drop-shadow|url\\(/.test(f))) return true;
      }
      return false;
    };
    /* CSS that crops a measured canvas's light where the canvas did not stop
       painting it: a clip-path, a mask, or an ancestor's overflow or paint
       containment whose edge falls inside the canvas and inside the frame.
       Such a canvas's draws are counted, not confirmed (Codex, PR #403). An
       ancestor clip on the frame's own edge, the usual wrapper, is no crop */
    const cropped = (cv, bx) => {
      const [fw, fh] = frame();
      const cuts = (e, lo, hi, fmax) => e > lo + 0.5 && e < hi - 0.5 && e > 1 && e < fmax - 1;
      for (let el = cv; el && el.nodeType === 1; el = up(el)) {
        const cs = getComputedStyle(el);
        if (boxless(cs)) continue;
        if ((cs.clipPath || 'none') !== 'none') return true;
        /* legacy clip: rect() acts only on an absolutely or fixed positioned box */
        if ((cs.clip || 'auto') !== 'auto' && /^(absolute|fixed)$/.test(cs.position)) return true;
        if ((cs.maskImage || cs.webkitMaskImage || 'none') !== 'none') return true;
      }
      for (const [el, cs, only] of clippers(cv)) {
        const [ox, oy] = clipAxes(cs, only, el);
        if (!ox && !oy) continue;
        if (!flatChain(el)) return true;     /* a bent clip can't be located: counted */
        const [vl, vt, vr, vb] = clipRect(el, cs, only), sx = window.scrollX || 0, sy = window.scrollY || 0;
        const L = vl + sx, T = vt + sy, R = vr + sx, B = vb + sy;
        /* each axis crops only where it clips (Codex, PR #403) */
        if ((ox && (cuts(L, bx.x, bx.x + bx.w, fw) || cuts(R, bx.x, bx.x + bx.w, fw))) ||
            (oy && (cuts(T, bx.y, bx.y + bx.h, fh) || cuts(B, bx.y, bx.y + bx.h, fh)))) return true;
      }
      return false;
    };
    window.__akLitShown = shown;
    window.__akLitCollect = () => {
      const recs = [];
      let unplaced = 0, capped = 0, readback = 0;
      const [fw, fh] = frame();
      capped += lost;
      for (const e of book.values()) {
        const cv = e.ref.deref();
        if (!cv) continue;                            /* collected: never in the picture */
        /* erased by a later width or height, or never in the picture */
        if (e.g !== gen(cv) || !shown(cv)) continue;
        capped += e.skipped + e.over; readback += e.failed;
        if (!e.lit) continue;
        /* a run is hard when it spans the floor at the scale it is shown at,
           along its OWN axis (a vertical run by the height scale). object-fit
           scales the bitmap into the content box first (fill per axis;
           contain by the smaller, cover by the larger, none at natural size,
           scale-down the smaller of contain and none); the transforms above
           then scale each axis, read off the bounding box, which is over,
           never under, for a bent canvas (Codex, PR #403) */
        const q = cv.getBoundingClientRect(), ccs = getComputedStyle(cv);
        const ax = cv.offsetWidth ? q.width / cv.offsetWidth : 1, ay = cv.offsetHeight ? q.height / cv.offsetHeight : 1;
        const lx = cv.width ? (cv.clientWidth - (parseFloat(ccs.paddingLeft) || 0) - (parseFloat(ccs.paddingRight) || 0)) / cv.width : 0;
        const ly = cv.height ? (cv.clientHeight - (parseFloat(ccs.paddingTop) || 0) - (parseFloat(ccs.paddingBottom) || 0)) / cv.height : 0;
        const fit = ccs.objectFit || 'fill';
        const u = fit === 'contain' ? Math.min(lx, ly) : fit === 'cover' ? Math.max(lx, ly)
                : fit === 'scale-down' ? Math.min(lx, ly, 1) : 1;
        /* a bent canvas can swap its axes on the page: there both take the
           larger scale, erring high (Codex, PR #403) */
        const bent = !flatChain(cv), am = Math.max(ax, ay);
        const sH = (fit === 'fill' ? lx : u) * (bent ? am : ax), sV = (fit === 'fill' ? ly : u) * (bent ? am : ay);
        /* judged on JOINED stretches, as the placed path joins them: runs on
           the same side and line that touch across draws are one seam
           (Codex, PR #403) */
        const runs = e.raw.concat(e.shorts).sort((p, q2) =>
          (p.side < q2.side ? -1 : p.side > q2.side ? 1 : 0) || p.line - q2.line || p.a0 - q2.a0);
        let hard = e.shortV * sV >= LIT_SPAN || e.shortH * sH >= LIT_SPAN, jz = null;
        for (const r of runs) {
          if (jz && jz.side === r.side && jz.line === r.line && r.a0 <= jz.a1 + 1) jz.a1 = Math.max(jz.a1, r.a1);
          else jz = { side: r.side, axis: r.axis, line: r.line, a0: r.a0, a1: r.a1 };
          if ((jz.a1 - jz.a0) * (jz.axis === 'v' ? sV : sH) >= LIT_SPAN) { hard = true; break; }
        }
        /* a bitmap under 3 px across can't be scanned for a seam across that
           side at all: counted, not passed (Codex, PR #403) */
        if (cv.width < 3 || cv.height < 3) { unplaced += e.lit; continue; }
        const bx = placeable(cv) ? box(cv) : false;
        if (bx === null) continue;                    /* not shown at any size */
        /* can't be placed, or CSS can paint it elsewhere (which can bring even
           the frame's edge in): counted when it measured a hard edge */
        /* a CSS crop can cut a seam into light that had none, so it counts
           here too, measured against the canvas's box (Codex, PR #403) */
        if (!bx || repainted(cv, true)) {
          const cb = bx || box(cv);
          /* object-fit cover crops a bitmap whose proportions differ from its
             box, and none crops one larger than it: a CSS-made edge, like a
             clip-path (Codex, PR #403) */
          const fitCrop = (fit === 'cover' && Math.abs(lx - ly) > 1e-6 * Math.max(lx, ly)) ||
                          (fit === 'none' && (lx < 1 || ly < 1));
          if (hard || fitCrop || (cb && cropped(cv, cb))) unplaced += e.lit;
          continue;
        }
        /* CSS cuts its light where the canvas did not stop painting it */
        if (cropped(cv, bx)) { unplaced += e.lit; continue; }
        let counted = false;
        const kx = bx.w / cv.width, ky = bx.h / cv.height;
        /* a run past LIT_SHORTS, kept only as a length, that the final scale
           makes a seam: counted, since its position was not kept */
        if (e.shortV * ky >= LIT_SPAN || e.shortH * kx >= LIT_SPAN) { unplaced += e.lit; counted = true; }
        /* every draw's stretches on one line, kept and short alike, joined
           where they touch, then held to LIT_SPAN at the final scale */
        const segs = e.raw.concat(e.shorts).sort((p, q) =>
          (p.axis < q.axis ? -1 : p.axis > q.axis ? 1 : 0) ||
          (p.side < q.side ? -1 : p.side > q.side ? 1 : 0) || p.line - q.line || p.a0 - q.a0);
        const joined = [];
        for (const r of segs) {
          const last = joined[joined.length - 1];
          if (last && last.axis === r.axis && last.side === r.side && last.line === r.line &&
              r.a0 <= last.a1 + 1) {
            last.a1 = Math.max(last.a1, r.a1); last.mx = Math.max(last.mx, r.mx);
            if (last.op !== r.op && !last.op.split(', ').includes(r.op)) last.op += ', ' + r.op;
          } else joined.push(Object.assign({}, r));
        }
        const tint = repainted(cv, false);
        let tinted = false;
        for (const r of joined) {
          const v = r.axis === 'v', kA = v ? ky : kx, kC = v ? kx : ky;
          const page = (v ? bx.x : bx.y) + r.line * kC;
          /* only the part of the stretch inside the frame (Codex, PR #403) */
          const from = Math.max(0, (v ? bx.y : bx.x) + r.a0 * kA);
          const to = Math.min(v ? fh : fw, (v ? bx.y : bx.x) + r.a1 * kA);
          if (to - from < LIT_SPAN) continue;
          if (!(page > 1 && page < (v ? fw : fh) - 1)) continue;   /* the frame's own edge */
          if (tint) { tinted = true; continue; }
          recs.push({ side: r.side, axis: r.axis, at: page, from: from, to: to,
                      op: r.op, lit_max: r.mx / 255, n: 1 });
        }
        if (tinted && !counted) unplaced += e.lit;       /* each draw once */
      }
      /* one record per stretch of a line: records on the same side of the
         same line (within 1 design px) whose stretches overlap or touch are
         merged, so layered draws warn once and do not fill the cap */
      recs.sort((p, q) => (p.side < q.side ? -1 : p.side > q.side ? 1 : 0) || p.from - q.from);
      /* in one pass: each record is checked only against the latest group on
         its own line and the two lines beside it, so the merge is linear in
         the records and never a scan of everything before (Codex, PR #403) */
      const out = [], latest = new Map();
      for (const r of recs) {
        const a = Math.round(r.at);
        let hit = null;
        for (const k of [a - 1, a, a + 1]) {
          const z = latest.get(r.side + '|' + k);
          if (z && Math.abs(z.at - r.at) <= 1 && r.from <= z.to + 1 && z.from <= r.to + 1) { hit = z; break; }
        }
        if (hit) {
          hit.from = Math.min(hit.from, r.from); hit.to = Math.max(hit.to, r.to);
          hit.lit_max = Math.max(hit.lit_max, r.lit_max); hit.n += r.n;
          if (hit.op !== r.op) hit.op = hit.op + ', ' + r.op;
          continue;
        }
        const g = Object.assign({}, r);
        out.push(g); latest.set(r.side + '|' + a, g);
      }
      if (out.length > LIT_MAX) { capped += out.length - LIT_MAX; out.length = LIT_MAX; }
      for (const z of out) {
        z.at = +z.at.toFixed(1); z.from = +z.from.toFixed(1); z.to = +z.to.toFixed(1);
        z.lit_max = +z.lit_max.toFixed(4);
      }
      return { edges: out, capped: capped, unplaced: unplaced, readback: readback };
    };
    /* a draw that can take light away (copy, the in/out/atop family, xor)
       is treated as a clear of the whole canvas: some of these clear outside
       the source too (Codex, PR #403) */
    const ERASING = { 'copy': 1, 'source-in': 1, 'source-out': 1, 'destination-in': 1,
                      'destination-out': 1, 'destination-atop': 1, 'xor': 1 };
    /* a source-over or source-atop draw or fillRect can cover light too when
       it is opaque; one that covers a quarter of the canvas or more gets a
       soft recheck over where it lands. Measured over 73 corpus slides: 44
       make such a drawImage, none more than 5; smaller sprites can't take a
       long seam away and are not rechecked (Codex, PR #403) */
    const COVERING = { 'source-over': 1, 'source-atop': 1 };
    const destRect = (ctx, a) => {
      const n = a.length, img = a[0];
      /* an SVG <image>'s width and height are SVGAnimatedLength, not numbers
         (Codex, PR #403) */
      const dim = (v) => typeof v === 'number' ? v : (v && v.baseVal ? v.baseVal.value : 0);
      const iw = img && (img.naturalWidth || img.videoWidth || img.displayWidth || dim(img.width)) || 0;
      const ih = img && (img.naturalHeight || img.videoHeight || img.displayHeight || dim(img.height)) || 0;
      const dx = n >= 9 ? +a[5] : +a[1], dy = n >= 9 ? +a[6] : +a[2];
      const dw = n >= 9 ? +a[7] : n >= 5 ? +a[3] : iw, dh = n >= 9 ? +a[8] : n >= 5 ? +a[4] : ih;
      return devRect(ctx, dx, dy, dw, dh);
    };
    proto.drawImage = function () {
      let b = null;
      try { b = before(this); } catch (e) { b = null; }
      const res = origDraw.apply(this, arguments);
      if (!b) {
        try {
          const cv = this.canvas, op = this.globalCompositeOperation;
          if (cv && ERASING[op]) recheck(this, cv, 0, 0, cv.width, cv.height);
          else if (cv && COVERING[op] && ids.get(cv) !== undefined) {
            const [x0, y0, x1, y1] = destRect(this, arguments);
            if ((x1 - x0) * (y1 - y0) >= 0.25 * cv.width * cv.height) recheck(this, cv, x0, y0, x1, y1, true);
          }
        } catch (err) {}
      }
      /* a measurement that throws is counted as unmeasured, not swallowed */
      if (b) { try { after(this, b); } catch (err) { try { const z = entry(this.canvas); if (z) z.failed++; else lost++; } catch (e2) {} } }
      return res;
    };
    /* a fill, stroke or text painted with an op that can take light away
       rechecks the canvas like an erasing drawImage (Codex, PR #403) */
    for (const name of ['fillRect', 'strokeRect', 'fill', 'stroke', 'fillText', 'strokeText']) {
      const orig = proto[name];
      if (typeof orig !== 'function') continue;
      proto[name] = function () {
        const res = orig.apply(this, arguments);
        try {
          const cv = this.canvas, op = this.globalCompositeOperation;
          if (cv && ERASING[op]) recheck(this, cv, 0, 0, cv.width, cv.height);
          else if (cv && name === 'fillRect' && COVERING[op] && ids.get(cv) !== undefined) {
            const [x0, y0, x1, y1] = devRect(this, +arguments[0], +arguments[1], +arguments[2], +arguments[3]);
            if ((x1 - x0) * (y1 - y0) >= 0.25 * cv.width * cv.height) recheck(this, cv, x0, y0, x1, y1, true);
          }
        } catch (err) {}
        return res;
      };
    }
  } catch (e) {}
})();
"""

# --- A PER-PIXEL LAYER DRAWN UP TO THE 2x CANVAS (2026-10-25) ---------------
# Run No.96 spent pixel rounds 1 to 3 on "upscale blur", "stair-steps" and "a
# cell lattice" on every terrain frame (01, 02, 05, 06, 07, 09 at 5.0 to 6.4).
# One cause of the three was a hillshade computed per pixel into a 1080 x 1350
# ImageData, put on a 1x offscreen canvas and drawImage'd into the 2x frame
# canvas at (0, 0, 1080, 1350): every computed pixel printed as a 2 x 2 block,
# smoothed. qa.py already FAILs a canvas ELEMENT whose backing is under 1.5x
# (the three.js setSize trap); a 1x LAYER drawn into a 2x element is the same
# defect one level down and nothing saw it.
#
# So: a canvas that received a putImageData covering a quarter of it or more is
# a per-pixel layer. When one is drawn with a device magnification of 1.05 or
# more onto a tenth of the destination or more, the draw is recorded with the
# source's own detail (mean absolute neighbour step in luminance, 0 to 255,
# sampled on a stride), because a smooth field (a fog ramp) loses nothing to
# magnification and a hillshade loses its whole point (premultiplied, so a black
# alpha mask measures zero). A draw under destination-in or destination-out is a
# mask and is not recorded. A per-pixel layer copied 1:1 into another canvas
# passes the mark on. Stack-free, wraps only
# drawImage and putImageData, reads with the original getImageData.
UPSCALE_HOOK_JS = """
(() => {
  try {
    window.__akUpscale = [];
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto || typeof proto.drawImage !== 'function' || typeof proto.putImageData !== 'function') return;
    const origPut = proto.putImageData, origDraw = proto.drawImage, origGet = proto.getImageData;
    const marked = new WeakMap();          /* canvas -> covered fraction */
    let measured = 0;
    const MEASURE_CAP = 16, REC_CAP = 24;
    const isCanvas = (c) => c && ((window.HTMLCanvasElement && c instanceof HTMLCanvasElement) ||
                                  (window.OffscreenCanvas && c instanceof OffscreenCanvas));
    proto.putImageData = function (img) {
      const res = origPut.apply(this, arguments);
      try {
        const cv = this.canvas;
        if (cv && img && cv.width && cv.height) {
          let w = img.width, h = img.height;
          if (arguments.length >= 7) { w = Math.min(w, Math.abs(+arguments[5])); h = Math.min(h, Math.abs(+arguments[6])); }
          const f = Math.min(1, (w * h) / (cv.width * cv.height));
          if (f >= 0.25 && f > (marked.get(cv) || 0)) marked.set(cv, f);
        }
      } catch (e) {}
      return res;
    };
    function detail(src, sx, sy, sw, sh) {
      /* mean |step| between horizontal and vertical neighbours, luminance */
      try {
        const x0 = Math.max(0, Math.floor(sx)), y0 = Math.max(0, Math.floor(sy));
        const w = Math.min(src.width - x0, Math.ceil(sw)), h = Math.min(src.height - y0, Math.ceil(sh));
        if (w < 4 || h < 4) return -1;
        const g = src.getContext('2d');
        if (!g) return -1;
        const d = origGet.call(g, x0, y0, w, h).data;
        const stride = Math.max(1, Math.round(Math.sqrt(w * h / 250000)));
        /* premultiplied, so a black alpha mask reads as no detail at all */
        let sum = 0, n = 0;
        const L = (i) => (0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]) * d[i + 3] / 255;
        for (let y = 0; y < h - 1; y += stride) {
          for (let x = 0; x < w - 1; x += stride) {
            const i = (y * w + x) * 4, l = L(i);
            sum += Math.abs(L(i + 4) - l) + Math.abs(L(i + w * 4) - l); n += 2;
          }
        }
        return n ? sum / n : -1;
      } catch (e) { return -1; }
    }
    proto.drawImage = function () {
      const res = origDraw.apply(this, arguments);
      try {
        const a = arguments, src = a[0], cv = this.canvas, n = a.length;
        if (!isCanvas(src) || !cv || !marked.has(src)) return res;
        /* a mask: these two ops read only the source's alpha, and a soft mask
           magnified is still a soft mask (No.96's land and stroke masks) */
        const op = this.globalCompositeOperation;
        if (op === 'destination-in' || op === 'destination-out') return res;
        const sx = n >= 9 ? +a[1] : 0, sy = n >= 9 ? +a[2] : 0;
        const sw = n >= 9 ? Math.abs(+a[3]) : src.width, sh = n >= 9 ? Math.abs(+a[4]) : src.height;
        const dw = n >= 9 ? Math.abs(+a[7]) : n >= 5 ? Math.abs(+a[3]) : src.width;
        const dh = n >= 9 ? Math.abs(+a[8]) : n >= 5 ? Math.abs(+a[4]) : src.height;
        if (!(sw > 0 && sh > 0 && dw > 0 && dh > 0)) return res;
        const t = this.getTransform ? this.getTransform() : { a: 1, b: 0, c: 0, d: 1 };
        const kx = Math.hypot(t.a, t.b), ky = Math.hypot(t.c, t.d);
        const devW = dw * kx, devH = dh * ky;
        const mag = Math.min(devW / sw, devH / sh);
        const share = Math.min(1, (devW * devH) / (cv.width * cv.height));
        if (mag < 1.05) {
          /* a 1:1 copy keeps the layer a per-pixel layer */
          if (mag > 0.95 && share >= 0.25 && share > (marked.get(cv) || 0)) marked.set(cv, share);
          return res;
        }
        if (share < 0.10) return res;
        let det = -2;
        if (measured < MEASURE_CAP) { measured++; det = detail(src, sx, sy, sw, sh); }
        if (window.__akUpscale.length < REC_CAP) {
          window.__akUpscale.push({
            src_w: Math.round(sw), src_h: Math.round(sh),
            dev_w: Math.round(devW), dev_h: Math.round(devH),
            mag: +mag.toFixed(2), share: +share.toFixed(3),
            dest_w: cv.width, dest_h: cv.height,
            dest_id: (cv.id || ''), onscreen: !!(cv.isConnected),
            smoothing: this.imageSmoothingEnabled !== false, op: op,
            detail: +(+det).toFixed(2)
          });
        }
      } catch (e) {}
      return res;
    };
  } catch (e) {}
})();
"""

# --- A DRAWING ROUTINE THAT PAINTED NOTHING (2026-09-01) ---------------------
# Run No.47's slide 07 solved nine analytic shadow tips and drew none of them.
# A clip test asked whether each cast point was left of a surveyed cut and broke
# at s = 0 for every marker, so every wedge was built base-to-base, filled at
# zero length, and the slide's declared focal point was never in the picture.
# render.py, qa.py, dossier_check and bespoke_check all passed it; a pixel critic
# caught it a full review round after it shipped into the first render. It is the
# same family as the 2026-08-25 buried motif and the 2026-08-31 clipped marks:
# the code is right, the picture is wrong, and every instrument was pointed at
# the code. Those two ask whether declared ink SURVIVED. This asks the cheaper,
# earlier question nothing was asking: did the canvas ever have anything to
# survive?
#
# So every fill() is measured. The wrapper accumulates the current path's
# bounding box from the path-building calls, and on fill() records, PER CALL
# SITE, how many fills that site made and how many of them enclosed nothing.
# Degeneracy is affine invariant, so the box is kept in user space and the
# current transform never has to be unwound.
#
# ALL of it in one line: an isolated degenerate fill is ordinary (a mesh
# triangle seen edge on, a bar whose value is zero), and it is a call site whose
# fills ALL painted nothing that means a routine ran for nothing. Measured over
# 22 known-good slides from three decks (out/2026-09-01, runs/2026-08-31,
# examples/demo-deck), 10,999 fills across 155 call sites: exactly ONE
# degenerate fill anywhere, ak3d.js's triangle rasteriser at 1 of 9,216 at that
# site, a ratio of 0.0001 against the 0.8 the gate needs and 1 against the 3.
# The reconstruction of slide 07 hits 9 of 9. qa.py sets the two thresholds.
#
# COST, measured on the 9,386-fill stress slide (examples/demo-deck/slide-04):
# 60 ms of a 280 ms render, all of it the per-fill stack. Error.stackTraceLimit
# is deliberately left alone, because lowering it to 4 saved nothing measurable
# and it would have truncated the page-error stacks this same run collects.
#
# THE CALL SITE IS FOUND BY WALKING THE STACK, NOT BY INDEXING IT (2026-09-19,
# run No.63, repairing a gate that had been dead for a week). This hook read the
# caller as stack frame [2], which was correct on 2026-09-01 when it was the only
# thing wrapping fill(). INK_HOOK_JS (2026-09-12) also wraps fill(), and it is
# installed AFTER this one, so the page calls the ink wrapper, the ink wrapper
# calls this one, and frame [2] became the ink wrapper's own `orig.apply` line
# instead of the slide's drawing routine. Every fill on every frame then keyed to
# one synthetic site, `proto.<computed> [as fill] (<anonymous>:138:21)`, and a
# ratio that is only ever measured WITHIN a site can never reach 0.8 once every
# fill in the document shares one. MEASURED on the unfixed engine: run No.63's
# nine shipped slides reported 31,956 fills at sites=1 on every single frame, and
# examples/demo-deck the same, against the 155 sites over 22 slides this gate was
# calibrated on. tests/empty_paint_verify.py returned the identical census for its
# good fixture and its 9-of-9 defect fixture, which is what a dead gate looks like
# from the outside: not a false PASS you can see, but no difference at all.
#
# So the frame is SEARCHED rather than counted. Every hook in this file is
# injected by add_init_script, which Chromium reports with no source URL, as
# `<anonymous>:line:col`; slide code and everything under assets/ is always a
# file:// (or http(s)://) URL. Walking down to the first frame that carries a
# real source URL therefore skips this wrapper and any number of sibling
# wrappers, whatever order they are installed in, which is the property the fixed
# index did not have. A future hook on fill() cannot re-break it.
PAINT_HOOK_JS = """
(() => {
  try {
    const rep = window.__akPaint = { fills: 0, sites: {}, site_cap: false };
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    const SITE_MAX = 400;
    const FLAT = 0.35;              /* under a third of a pixel encloses nothing */
    const boxes = new WeakMap();
    const box = (c) => {
      let b = boxes.get(c);
      if (!b) { b = { x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity, n: 0 }; boxes.set(c, b); }
      return b;
    };
    const pt = (c, x, y) => {
      if (!isFinite(x) || !isFinite(y)) return;
      const b = box(c);
      b.n++;
      if (x < b.x0) b.x0 = x;
      if (x > b.x1) b.x1 = x;
      if (y < b.y0) b.y0 = y;
      if (y > b.y1) b.y1 = y;
    };
    const wrap = (name, fn) => {
      const orig = proto[name];
      if (typeof orig !== 'function') return;
      proto[name] = function () {
        try { fn(this, arguments); } catch (e) {}
        return orig.apply(this, arguments);
      };
    };
    const origBegin = proto.beginPath;
    if (typeof origBegin === 'function') {
      proto.beginPath = function () {
        try { const b = box(this); b.x0 = Infinity; b.y0 = Infinity; b.x1 = -Infinity; b.y1 = -Infinity; b.n = 0; } catch (e) {}
        return origBegin.apply(this, arguments);
      };
    }
    wrap('moveTo', (c, a) => pt(c, a[0], a[1]));
    wrap('lineTo', (c, a) => pt(c, a[0], a[1]));
    wrap('quadraticCurveTo', (c, a) => { pt(c, a[0], a[1]); pt(c, a[2], a[3]); });
    wrap('bezierCurveTo', (c, a) => { pt(c, a[0], a[1]); pt(c, a[2], a[3]); pt(c, a[4], a[5]); });
    wrap('arcTo', (c, a) => { pt(c, a[0], a[1]); pt(c, a[2], a[3]); });
    wrap('rect', (c, a) => { pt(c, a[0], a[1]); pt(c, a[0] + a[2], a[1] + a[3]); });
    wrap('roundRect', (c, a) => { pt(c, a[0], a[1]); pt(c, a[0] + a[2], a[1] + a[3]); });
    wrap('arc', (c, a) => { pt(c, a[0] - a[2], a[1] - a[2]); pt(c, a[0] + a[2], a[1] + a[2]); });
    wrap('ellipse', (c, a) => {
      const r = Math.max(Math.abs(a[2]), Math.abs(a[3]));
      pt(c, a[0] - r, a[1] - r); pt(c, a[0] + r, a[1] + r);
    });
    const origFill = proto.fill;
    if (typeof origFill !== 'function') return;
    proto.fill = function () {
      try {
        rep.fills++;
        /* fill(path2d) draws a path this hook never saw; only the context's
           own current path is measurable here. A string argument is a fill
           rule and is fine. */
        const arg = arguments[0];
        const foreign = (arg && typeof arg === 'object');
        const b = box(this);
        if (!foreign && b.n > 0) {
          let site = '?';
          try {
            /* Frame 0 is "Error", frame 1 is this wrapper. Walk down past every
               OTHER init-script wrapper on fill() (INK_HOOK_JS is one) to the
               first frame that names a real source, which is the slide's own
               drawing routine or the asset library it called. An injected hook
               has no source URL and reports as <anonymous>. */
            const st = (new Error()).stack.split('\\n');
            for (let i = 2; i < st.length; i++) {
              if (/(?:file|https?|blob):/.test(st[i])) { site = st[i]; break; }
            }
            if (site === '?' && st[2]) site = st[2];
          } catch (e) {}
          site = site.trim();
          site = site.replace(/^at\\s+/, '').replace(/file:\\/\\/\\S*?([^\\/]+:\\d+:\\d+)/, '$1').slice(0, 160);
          let s = rep.sites[site];
          if (!s) {
            if (Object.keys(rep.sites).length >= SITE_MAX) { rep.site_cap = true; s = null; }
            else s = rep.sites[site] = { n: 0, bad: 0, w: 0, h: 0 };
          }
          if (s) {
            s.n++;
            const w = b.x1 - b.x0, h = b.y1 - b.y0;
            if (Math.min(w, h) < FLAT) {
              s.bad++;
              s.w = Math.round(w * 100) / 100;
              s.h = Math.round(h * 100) / 100;
            }
          }
        }
      } catch (e) {}
      return origFill.apply(this, arguments);
    };
  } catch (e) {}
})();
"""

# --- THE INK CENSUS: WHICH COLOURS THIS FRAME ACTUALLY PAINTED WITH ----------
# (2026-09-12, run No.57, three defects in one deck and no gate could see any.)
#
# That deck's whole argument was one auditable sentence: #FFC72C is what the
# record knows, #7D8F94 is what it does not. The first build broke it three ways
# and passed claims, dossier, aggregate, plan-drift, copy-sync and machine QA at
# zero fails and zero warns.
#   1. AKICE.rays DEFAULTED to [255,199,44], so three frames called it with no
#      rgb and two shipped a warm fan across drawn geometry the deck itself
#      marks [design], the one category the law forbids warmth.
#   2. The provenance mark, a fixture on all nine frames, was set in the
#      undetermined ink, which takes that ink's meaning away from the phantom
#      dashes and from UND.
#   3. Slide 03's eight gold source ticks rendered as ZERO gold pixels: a 0.75
#      degree arc at r 46 is six tenths of a pixel and a degenerate subpath gets
#      no cap, so the deck's gold thread simply skipped its third frame.
#
# THE OBVIOUS INSTRUMENT DOES NOT WORK, AND THIS WAS MEASURED BEFORE THIS HOOK
# WAS WRITTEN. "Count the pixels near each law hex" catches only the third.
# Reconstructed on this run's own slides and measured:
#   - Gold rays put back on slides 01 and 08 changed 81k and 242k pixels and
#     moved the count of gold-hued pixels by 0 and by 0. Gold at alpha 0.34 over
#     cool ice composites to a desaturated green: [70,142,155] becomes
#     [81,136,125], which is nowhere near #FFC72C at any hue tolerance and any
#     chroma floor. The eye reads it as warmth because warmth is RELATIVE; the
#     absolute pixel value is not gold at all.
#   - #7D8F94 is unfindable by tolerance: the anti-aliased edge of every light
#     cool ink in the deck passes through it, so frames that never used it carry
#     1,727 to 40,027 pixels within dE 4 of it. There is no threshold there.
# So the forbidden direction is answered at the SOURCE OF THE PAINT, where it is
# exact and needs no threshold: what colour was the brush. The pixel side then
# answers only the question it is good at, whether a promised ink survived to
# the frame, and qa.py holds both verdicts.
#
# This records, per distinct colour, the number of drawing ops that used it, the
# highest effective alpha any of them carried (colour alpha times globalAlpha)
# and whether it came from a canvas fill, a canvas stroke, canvas text, a
# gradient stop, DOM text or an SVG attribute. Gradient stops are resolved
# through a WeakMap on addColorStop, because a ramp is how this house paints and
# a string-only census would miss a gold falloff entirely. Ops under the
# destination-*/xor composite family are skipped: those paint no colour, only
# geometry, so their brush is not evidence of anything.
INK_HOOK_JS = """
(() => {
  try {
    const rep = window.__akInkCensus = { inks: {}, cap: false, ops: 0 };
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    const MAX = 160;
    const stops = new WeakMap();
    const gp = window.CanvasGradient && window.CanvasGradient.prototype;
    if (gp && typeof gp.addColorStop === 'function') {
      const origStop = gp.addColorStop;
      gp.addColorStop = function (o, c) {
        try {
          let a = stops.get(this);
          if (!a) { a = []; stops.set(this, a); }
          if (a.length < 16) a.push(String(c));
        } catch (e) {}
        return origStop.apply(this, arguments);
      };
    }
    /* AN INK IS ITS RGB AND NOT ITS ALPHA, which is what makes this census
       small enough to carry. A ramp writes rgba(255,199,44,0.98) then 0.973
       then 0.914, and keying on the literal made six of this run's nine frames
       blow a 160-entry cap on one gold and one grey. So every colour is
       normalised to an rgb triple through the browser's own parser (which also
       reads `gold`, `hsl()`, `#abc4` and anything else CSS accepts), the entry
       is keyed on that, and the alpha travels as the highest EFFECTIVE alpha
       (colour alpha times globalAlpha) any op carried with it. Unreadable
       colours count as opaque, which can only make the census louder. */
    let nctx = null;
    const ncache = new Map();
    const norm = (c) => {
      const key = String(c == null ? '' : c).trim().toLowerCase();
      if (!key) return null;
      if (ncache.has(key)) return ncache.get(key);
      let v = null;
      try {
        if (!nctx) nctx = document.createElement('canvas').getContext('2d');
        nctx.fillStyle = '#000000';
        nctx.fillStyle = key;
        const got = String(nctx.fillStyle);
        let m = got.match(/^#([0-9a-f]{6})$/);
        if (m) {
          v = [parseInt(m[1].slice(0, 2), 16), parseInt(m[1].slice(2, 4), 16),
               parseInt(m[1].slice(4, 6), 16), 1];
        } else {
          m = got.match(/^rgba?\\(([^)]+)\\)$/);
          if (m) {
            const p = m[1].split(/[,\\/\\s]+/).filter((s) => s.length).map(parseFloat);
            if (p.length >= 3 && p.every((n) => isFinite(n))) {
              v = [Math.round(p[0]), Math.round(p[1]), Math.round(p[2]),
                   p.length >= 4 ? Math.max(0, Math.min(1, p[3])) : 1];
            }
          }
        }
      } catch (e) { v = null; }
      if (ncache.size < 600) ncache.set(key, v);
      return v;
    };
    const ERASE = { 'destination-out': 1, 'destination-in': 1, 'destination-atop': 1,
                    'xor': 1 };
    /* THE LAW'S OWN INKS ARE PINNED (2026-09-18, run No.62). The cap above is
       what keeps this report bounded, and it evicts by ARRIVAL: once 160
       distinct colours are recorded, colour 161 is dropped. A deck's gold is
       one to three marks on a frame and it is often drawn LAST, so it is
       exactly the colour a flood evicts. No.62's first build lerped aerial
       perspective per row, minted a fresh literal on every row of the hachure,
       filled the census, and qa.py then FAILED two frames for "no brush on
       this frame ever carried #FFC72C" on frames that plainly had gold on
       them. A gate that returns a false FAIL costs a render cycle and sends
       the repair at the art instead of at the instrument.
       So every hex named in this frame's own data-ink law is admitted past the
       cap. That is a handful of entries, the report stays bounded, and the one
       colour the ink law exists to look for is the one colour it cannot lose.
       It does not soften the law: the same pin is what lets a FORBIDDEN ink be
       seen after a flood too, and the census is read before it is judged.
       Read lazily because this is an init script and <body> does not exist
       yet; `pinned` stays null until it does, so a later op tries again. */
    let pinned = null;
    const PIN_MAX = 12;
    const pins = () => {
      if (pinned) return pinned;
      if (!document.body) return null;
      pinned = new Set();
      try {
        const raw = document.body.getAttribute('data-ink');
        if (raw) {
          const law = JSON.parse(raw);
          if (Array.isArray(law)) {
            for (const d of law) {
              if (pinned.size >= PIN_MAX) break;
              const v = norm(d && d.hex);
              if (v) pinned.add(v[0] + ',' + v[1] + ',' + v[2]);
            }
          }
        }
      } catch (e) {}
      return pinned;
    };
    const note = (col, kind, mul) => {
      const v = norm(col);
      if (!v) return;
      const alpha = v[3] * mul;
      const key = kind + '|' + v[0] + ',' + v[1] + ',' + v[2];
      let e = rep.inks[key];
      if (!e) {
        if (Object.keys(rep.inks).length >= MAX) {
          const p = pins();
          if (!(p && p.has(v[0] + ',' + v[1] + ',' + v[2]))) { rep.cap = true; return; }
          rep.pinned = (rep.pinned || 0) + 1;
        }
        e = rep.inks[key] = { kind: kind, rgb: [v[0], v[1], v[2]],
                              color: String(col).trim().toLowerCase().slice(0, 30),
                              ops: 0, amax: 0 };
      }
      e.ops++;
      rep.ops++;
      if (alpha > e.amax) e.amax = Math.round(alpha * 1000) / 1000;
    };
    const brush = (ctx, style, kind) => {
      try {
        if (ERASE[ctx.globalCompositeOperation]) return;
        const ga = typeof ctx.globalAlpha === 'number' ? ctx.globalAlpha : 1;
        if (!(ga > 0)) return;
        if (style == null) return;
        if (typeof style === 'string') { note(style, kind, ga); return; }
        const ss = stops.get(style);
        if (ss) { for (let i = 0; i < ss.length; i++) note(ss[i], kind, ga); }
      } catch (e) {}
    };
    rep.norm = norm;
    const wrapInk = (name, kind, which) => {
      const orig = proto[name];
      if (typeof orig !== 'function') return;
      proto[name] = function () {
        try { brush(this, which === 'f' ? this.fillStyle : this.strokeStyle, kind); } catch (e) {}
        return orig.apply(this, arguments);
      };
    };
    wrapInk('fill', 'fill', 'f');
    wrapInk('fillRect', 'fill', 'f');
    wrapInk('stroke', 'stroke', 's');
    wrapInk('strokeRect', 'stroke', 's');
    wrapInk('fillText', 'canvas-text', 'f');
    wrapInk('strokeText', 'canvas-text', 's');
  } catch (e) {}
})();
"""

# A PATH THROWN AWAY, AND A RESERVE THAT IS INSIDE AGAIN (2026-09-09, run
# No.54). Two defects, one hook, because they are the same idiom read from both
# ends. The idiom is the attached cast:
#
#     cx.beginPath(); cx.rect(0, 0, W, H); <the object's outline>;
#     cx.clip('evenodd');                  // the object is now a HOLE
#
# 1. A GEOMETRY HELPER NEVER OPENS ITS OWN PATH. No.54 refactored the cockled
#    sheet outline of four slides onto a shared sheetPath(), and that helper
#    opened with cx.beginPath(). Canvas throws the current path away on
#    beginPath, so the full-frame rect vanished, the clip became the object
#    rather than everything-but-the-object, and the cast shadows of slides 02,
#    03, 04 and 08 were drawn INSIDE their own sheets where the sheet's own fill
#    covered them. Every render succeeded and every frame looked plausible,
#    because a missing shadow is an absence and not an artefact. qa.py's contact
#    gate caught two of the four, and only because their declared rects happened
#    to sample the band the cast should have been in.
#    So: a path that is BUILT and then discarded by a beginPath() with nothing
#    painted from it is recorded, and the full-frame ones are the ones qa.py
#    fails on. A full-frame subpath is never built by accident and never thrown
#    away on purpose: it is either the outer ring of a reserve or the whole
#    picture, and neither is something a helper's housekeeping should delete.
#
# 2. EVEN-ODD CANNOT RESERVE OVERLAPPING BOXES. The same run reserved type out
#    of a band field by adding one rect per element to an even-odd clip. Two of
#    the elements overlapped, and a region covered by the outer shape plus two
#    rects has THREE crossings, which is odd, which is inside again -- so the
#    art painted back into the reserve exactly where the two elements touched,
#    reading as a broken glyph at the slide's own declared focal point. qa.py
#    reported it as "busy art under text", the right flag with the wrong cause,
#    which would never have led anyone to the fix.
#    So: on every even-odd clip() and fill(), the AXIS-ALIGNED RECT subpaths are
#    intersected pairwise. Rects only, and axis-aligned only, because for those
#    the bounding box IS the geometry and an overlap is a proof rather than a
#    guess. Everything else in the path is counted and not judged.
#
# The wrapper only observes and forwards; it never alters the drawn frame. The
# current transform is cached per context and invalidated by the eight calls
# that can change it, so the hot path (moveTo/lineTo in a stipple loop) costs a
# WeakMap lookup and six multiplies rather than a DOMMatrix allocation. A stack
# is taken only once a record is already going to be written.
CLIP_RULE_HOOK_JS = """
(() => {
  try {
    window.__akPathDiscard = [];   /* full-frame paths thrown away unpainted */
    window.__akDiscardCount = 0;   /* every unpainted discard, full-frame or not */
    window.__akEvenOdd = [];       /* every even-odd clip/fill, with its subpaths */
    const proto = window.CanvasRenderingContext2D && window.CanvasRenderingContext2D.prototype;
    if (!proto) return;
    const CAP = 12;
    const OPS_CAP = 24;
    const SUB_CAP = 400;
    const FULL_EDGE = 2;      /* device px of slack on each side of a full frame */
    const MIN_OVER = 1.0;     /* device px in BOTH axes before two rects overlap */
    const st = new WeakMap();
    const stateOf = (c) => {
      let s = st.get(c);
      if (!s) { s = { subs: [], painted: true, t: null }; st.set(c, s); }
      return s;
    };
    const xf = (s, c) => {
      if (s.t === null) {
        try { s.t = c.getTransform ? c.getTransform() : false; } catch (e) { s.t = false; }
      }
      return s.t;
    };
    /* The first stack frame that is NOT one of this hook's own wrappers. The
       hook is installed by add_init_script, so every frame it owns reports as
       <anonymous>; the slide's own code always carries its file:// URL. */
    const site = (skip) => {
      try {
        const ls = (new Error()).stack.split('\\n');
        let seen = 0;
        for (let i = 1; i < ls.length && i < 12; i++) {
          const l = ls[i].trim();
          if (l.indexOf('<anonymous>') >= 0) continue;
          if (seen++ < skip) continue;
          return l.replace(/^at\\s+/, '')
                  .replace(/file:\\/\\/\\S*?([^\\/]+:\\d+:\\d+)/, '$1').slice(0, 160);
        }
      } catch (e) {}
      return '?';
    };
    const axisAligned = (t) => !t || (Math.abs(t.b) < 1e-6 && Math.abs(t.c) < 1e-6);
    const open = (c, kind) => {
      const s = stateOf(c);
      s.painted = false;
      if (s.subs.length >= SUB_CAP) return s.subs[s.subs.length - 1];
      s.subs.push({ kind: kind, closed: (kind === 'rect'), axis: true,
                    x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity });
      return s.subs[s.subs.length - 1];
    };
    const tip = (c, kind) => {
      const s = stateOf(c);
      s.painted = false;
      const last = s.subs[s.subs.length - 1];
      if (!last || last.closed) return open(c, kind);
      return last;
    };
    const put = (sp, t, x, y) => {
      if (!sp || !isFinite(x) || !isFinite(y)) return;
      const dx = t ? (t.a * x + t.c * y + t.e) : x;
      const dy = t ? (t.b * x + t.d * y + t.f) : y;
      if (dx < sp.x0) sp.x0 = dx;
      if (dx > sp.x1) sp.x1 = dx;
      if (dy < sp.y0) sp.y0 = dy;
      if (dy > sp.y1) sp.y1 = dy;
    };
    const wrap = (name, fn) => {
      const orig = proto[name];
      if (typeof orig !== 'function') return;
      proto[name] = function () {
        try { fn(this, arguments); } catch (e) {}
        return orig.apply(this, arguments);
      };
    };
    /* Anything that can move the pen's frame of reference drops the cache. */
    for (const name of ['save', 'restore', 'setTransform', 'transform',
                        'translate', 'scale', 'rotate', 'resetTransform']) {
      wrap(name, (c) => { stateOf(c).t = null; });
    }
    wrap('moveTo', (c, a) => { const s = stateOf(c); put(open(c, 'open'), xf(s, c), a[0], a[1]); });
    wrap('lineTo', (c, a) => { const s = stateOf(c); put(tip(c, 'open'), xf(s, c), a[0], a[1]); });
    wrap('quadraticCurveTo', (c, a) => {
      const s = stateOf(c), sp = tip(c, 'open'), t = xf(s, c);
      put(sp, t, a[0], a[1]); put(sp, t, a[2], a[3]);
    });
    wrap('bezierCurveTo', (c, a) => {
      const s = stateOf(c), sp = tip(c, 'open'), t = xf(s, c);
      put(sp, t, a[0], a[1]); put(sp, t, a[2], a[3]); put(sp, t, a[4], a[5]);
    });
    wrap('arcTo', (c, a) => {
      const s = stateOf(c), sp = tip(c, 'open'), t = xf(s, c);
      put(sp, t, a[0], a[1]); put(sp, t, a[2], a[3]);
    });
    const boxIn = (sp, t, x, y, w, h) => {
      put(sp, t, x, y); put(sp, t, x + w, y);
      put(sp, t, x, y + h); put(sp, t, x + w, y + h);
    };
    for (const name of ['rect', 'roundRect']) {
      wrap(name, (c, a) => {
        const s = stateOf(c), t = xf(s, c), sp = open(c, 'rect');
        sp.axis = axisAligned(t);
        boxIn(sp, t, a[0], a[1], a[2], a[3]);
      });
    }
    wrap('arc', (c, a) => {
      const s = stateOf(c), sp = tip(c, 'arc'), t = xf(s, c), r = Math.abs(a[2]);
      sp.axis = false;
      boxIn(sp, t, a[0] - r, a[1] - r, 2 * r, 2 * r);
    });
    wrap('ellipse', (c, a) => {
      const s = stateOf(c), sp = tip(c, 'arc'), t = xf(s, c);
      const r = Math.max(Math.abs(a[2]), Math.abs(a[3]));
      sp.axis = false;
      boxIn(sp, t, a[0] - r, a[1] - r, 2 * r, 2 * r);
    });
    wrap('closePath', (c) => {
      const last = stateOf(c).subs[stateOf(c).subs.length - 1];
      if (last) last.closed = true;
    });

    const real = (s) => s.subs.filter((sp) => isFinite(sp.x0));
    const fullIndex = (subs, cw, ch) => {
      for (let i = 0; i < subs.length; i++) {
        const sp = subs[i];
        if (sp.x0 <= FULL_EDGE && sp.y0 <= FULL_EDGE &&
            sp.x1 >= cw - FULL_EDGE && sp.y1 >= ch - FULL_EDGE) return i;
      }
      return -1;
    };
    /* THE OUTER SHAPE OF AN EVEN-ODD RESERVE IS THE BIGGEST ONE. It is often
       the full frame and just as often a region (a sheet, a band, a foot), and
       either way every hole is inside it, so it necessarily has the largest
       box. Excluding it by AREA rather than by full-frame-ness is what keeps
       the overlap test quiet on a correct deck: measured across run No.54's
       ten shipped slides, four of them punch reserves out of a region rect and
       a full-frame-only rule reported all four as overlapping their own outer
       shape. It also reads the case where the outer shape is not a rect at
       all, which the hole test alone cannot see. */
    const outerIndex = (subs) => {
      let best = -1, area = -1;
      for (let i = 0; i < subs.length; i++) {
        const a = (subs[i].x1 - subs[i].x0) * (subs[i].y1 - subs[i].y0);
        if (a > area) { area = a; best = i; }
      }
      return best;
    };

    const origBegin = proto.beginPath;
    if (typeof origBegin === 'function') {
      proto.beginPath = function () {
        try {
          const s = stateOf(this);
          if (!s.painted && s.subs.length) {
            const subs = real(s);
            if (subs.length) {
              window.__akDiscardCount++;
              const cw = (this.canvas && this.canvas.width) || 0;
              const ch = (this.canvas && this.canvas.height) || 0;
              const f = fullIndex(subs, cw, ch);
              const k = (f >= 0) ? f : outerIndex(subs);
              const rec = {
                full: f >= 0, n: subs.length, canvas_w: cw, canvas_h: ch,
                x0: Math.round(subs[k].x0), y0: Math.round(subs[k].y0),
                x1: Math.round(subs[k].x1), y1: Math.round(subs[k].y1),
                discarded_at: site(0), built_at: site(1) };
              /* A full-frame discard is the one qa.py fails on, so it always
                 gets a slot even if a dozen ordinary ones came first. */
              if (window.__akPathDiscard.length < CAP) {
                window.__akPathDiscard.push(rec);
              } else if (rec.full) {
                for (let i = 0; i < window.__akPathDiscard.length; i++) {
                  if (!window.__akPathDiscard[i].full) {
                    window.__akPathDiscard[i] = rec;
                    break;
                  }
                }
              }
            }
          }
          s.subs = [];
          s.painted = true;
          s.t = null;
        } catch (e) {}
        return origBegin.apply(this, arguments);
      };
    }

    const record = (c, op, args) => {
      /* fill(path2d) / clip(path2d) draw a path this hook never saw. */
      if (args[0] && typeof args[0] === 'object') return;
      const rule = (typeof args[0] === 'string') ? args[0]
                 : (typeof args[1] === 'string') ? args[1] : 'nonzero';
      if (rule !== 'evenodd') return;
      if (window.__akEvenOdd.length >= OPS_CAP) return;
      const s = stateOf(c);
      const subs = real(s);
      if (!subs.length) return;
      const cw = (c.canvas && c.canvas.width) || 0;
      const ch = (c.canvas && c.canvas.height) || 0;
      const f = fullIndex(subs, cw, ch);
      const outer = outerIndex(subs);
      const holes = [];
      for (let i = 0; i < subs.length; i++) {
        if (i === outer) continue;
        if (subs[i].kind === 'rect' && subs[i].axis) holes.push(subs[i]);
      }
      const over = [];
      for (let i = 0; i < holes.length && over.length < 6; i++) {
        for (let j = i + 1; j < holes.length && over.length < 6; j++) {
          const a = holes[i], b = holes[j];
          const iw = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0);
          const ih = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0);
          if (iw >= MIN_OVER && ih >= MIN_OVER) {
            over.push({ ax: Math.round(a.x0), ay: Math.round(a.y0),
                        aw: Math.round(a.x1 - a.x0), ah: Math.round(a.y1 - a.y0),
                        bx: Math.round(b.x0), by: Math.round(b.y0),
                        bw: Math.round(b.x1 - b.x0), bh: Math.round(b.y1 - b.y0),
                        iw: Math.round(iw), ih: Math.round(ih) });
          }
        }
      }
      window.__akEvenOdd.push({
        op: op, n: subs.length, rects: holes.length, full: f >= 0,
        overlaps: over, canvas_w: cw, canvas_h: ch,
        at: over.length ? site(0) : '' });
    };
    for (const name of ['fill', 'clip', 'stroke', 'isPointInPath']) {
      const orig = proto[name];
      if (typeof orig !== 'function') continue;
      proto[name] = function () {
        try {
          if (name === 'fill' || name === 'clip') record(this, name, arguments);
          stateOf(this).painted = true;
        } catch (e) {}
        return orig.apply(this, arguments);
      };
    }
  } catch (e) {}
})();
"""

IN_PAGE_QA_JS = """
() => {
  const W = window.innerWidth, H = window.innerHeight;
  const out = { text_nodes: [], text_composites: [], overflow_warnings: [], fonts_missing: [], body_overflow: false };
  const de = document.documentElement, b = document.body;
  // data-breather on <body> declares this slide a deliberate rest beat, which
  // demotes qa.py's frame-balance FAIL to a WARN. Not a free pass: the dossier
  // gate cross-checks that the storyboard actually declared this slide a
  // breather, so the attribute can only ratify a plan, never invent one.
  out.breather = !!(b && b.hasAttribute("data-breather"));
  if (de.scrollWidth > W + 1 || de.scrollHeight > H + 1 ||
      (b && (b.scrollWidth > W + 1 || b.scrollHeight > H + 1))) {
    out.body_overflow = true;
  }
  /* TYPE NOBODY SIZED (2026-08-21). Run No.39's slide 07 set its headline in an
     <h2> that carried position, width, family, weight, tracking and colour and
     NO font-size, on a page that never loaded aktype.js, so AK.fitText was never
     called on it and Chromium's own user-agent rule typeset the deck's display
     line at 1.5em of an unstyled 16px root: 24 px, the same size as the mono
     labels beside it, dissolved to 9.6 px at the 432 px feed width. It passed
     render, qa.py, dossier_check and copy_sync and reached a pixel critic before
     a human noticed. Every existing gate here measures a RENDERED value against
     a threshold or a declaration, and 24 px trips none of them: it clears the
     24 px mobile floor exactly, it collides with nothing, its contrast is
     excellent, and a slide that never calls fitText declares no fit record to
     grade.
     The defect is not the number, it is that NOBODY CHOSE IT. So this records,
     per text element, whether any author font-size applies anywhere on its
     ancestor chain: an inline style (which is what AK.fitText writes), an SVG
     presentation attribute, or any CSS rule in a readable stylesheet whose
     selector matches. When none does, the size came from the UA stylesheet and
     the 16 px initial value alone, and the browser picked the type size for a
     slide in a hand-built deck. qa.py grades it; unreadable stylesheets are
     counted rather than assumed innocent, so the check reports that it could
     not look instead of passing quietly. */
  const _SVG_NS = "http://www.w3.org/2000/svg";
  const _sizedSel = [];
  out.css_unreadable = 0;
  (() => {
    const visit = (rules) => {
      for (const r of rules) {
        if (r.selectorText !== undefined && r.style) {
          try {
            if (r.style.getPropertyValue("font-size")) _sizedSel.push(r.selectorText);
          } catch (e) {}
        }
        let inner = null;
        try { inner = r.cssRules; } catch (e) { inner = null; }
        if (inner) visit(inner);
      }
    };
    for (const sh of Array.from(document.styleSheets)) {
      let rules = null;
      try { rules = sh.cssRules; } catch (e) { rules = null; }
      if (!rules) { out.css_unreadable++; continue; }
      try { visit(rules); } catch (e) { out.css_unreadable++; }
    }
  })();
  const _authorSized = (e) => {
    try { if (e.style && e.style.fontSize) return true; } catch (e2) {}
    if (e.namespaceURI === _SVG_NS && e.hasAttribute && e.hasAttribute("font-size")) return true;
    for (const sel of _sizedSel) {
      try { if (e.matches(sel)) return true; } catch (e2) {}
    }
    return false;
  };
  const _sizedChain = (e) => {
    for (let p = e; p; p = p.parentElement) {
      if (_authorSized(p)) return true;
    }
    return false;
  };
  /* A <br> IS A SPACE, AND textContent DOES NOT KNOW THAT (2026-09-05).
     `el.textContent` concatenates its text nodes with nothing between them, so
     the authored `FOUR CERTIFIED<br>TICKETS.` -- two words a reader sees on two
     lines -- arrives in the record as `FOUR CERTIFIEDTICKETS`. Run No.51's
     slide 09 shipped exactly that and aggregate_check read it as the count FOUR
     asserted over a noun that does not exist, and hard-failed a line that was
     correct on the page. The gate was measuring a string the slide never drew.
     Every reader of this record (aggregate_check's count detector, copy_sync's
     blob, the QA messages) wants the RENDERED reading, so the glue is removed
     at the source rather than worked around one gate at a time.
     `innerText` would do this and much more besides: it is layout-dependent and
     applies text-transform, so an uppercased block would start arriving in a
     case the author never wrote and every downstream string comparison would
     shift under us. This is textContent with one rule added and nothing else
     changed: a <br> contributes a single space. */
  const _flatText = (el) => {
    let s = "";
    const dive = (n) => {
      for (let c = n.firstChild; c; c = c.nextSibling) {
        if (c.nodeType === 3) s += c.nodeValue;
        else if (c.nodeType === 1) {
          if ((c.tagName || "").toUpperCase() === "BR") s += " ";
          else dive(c);
        }
      }
    };
    dive(el);
    return s;
  };
  /* The same walk, skipping every element the reader can't see, at ANY depth:
     a visible line holding a hidden <em> must not lend the composite its words
     (Codex, PR #422, twice: first the direct children, then the descendants).
     Used only for text_composites, so every recorded text node is unchanged. */
  /* ONE visibility rule for composites, at every level (Codex, PR #422, the
     third finding on it): an element is shown only if it and EVERY ancestor up
     to <body> are displayed, visible and not transparent, and it has a box.
     opacity does not inherit, so a heading inside an opacity:0 wrapper reports
     its own opacity as 1; only walking the ancestors sees it. */
  const _isShown = (node) => {
    const b = node.getBoundingClientRect();
    // what survives of the box: the viewport, then every ancestor that clips
    // (overflow other than visible), so a heading in a height:0 overflow:hidden
    // wrapper is clipped to nothing (Codex, PR #422, the fourth finding on it)
    let l = Math.max(b.left, 0), t = Math.max(b.top, 0),
        r = Math.min(b.right, innerWidth), btm = Math.min(b.bottom, innerHeight);
    for (let p = node; p && p.nodeType === 1 && p !== document.documentElement; p = p.parentElement) {
      const ps = getComputedStyle(p);
      if (ps.display === "none" || ps.visibility === "hidden" || parseFloat(ps.opacity) === 0) return false;
      if (p !== node && ((ps.overflowX || "visible") !== "visible" || (ps.overflowY || "visible") !== "visible")) {
        const q = p.getBoundingClientRect();
        const ql = q.left + p.clientLeft, qt = q.top + p.clientTop;
        if ((ps.overflowX || "visible") !== "visible") { l = Math.max(l, ql); r = Math.min(r, ql + p.clientWidth); }
        if ((ps.overflowY || "visible") !== "visible") { t = Math.max(t, qt); btm = Math.min(btm, qt + p.clientHeight); }
      }
    }
    return r - l > 0 && btm - t > 0;
  };
  const _shownText = (el) => {
    let s = "";
    const dive = (n) => {
      for (let c = n.firstChild; c; c = c.nextSibling) {
        if (c.nodeType === 3) s += c.nodeValue;
        else if (c.nodeType === 1) {
          if ((c.tagName || "").toUpperCase() === "BR") { s += " "; continue; }
          // the same clip-aware rule as the heading and its lines, at every depth (Codex, PR #422)
          if (!_isShown(c)) continue;
          dive(c);
        }
      }
    };
    dive(el);
    return s;
  };
  const seenFam = new Set();
  const recorded = new Map();   // element -> index in out.text_nodes (for ancestry)
  const walk = document.createTreeWalker(document.body || de, NodeFilter.SHOW_ELEMENT);
  let el;
  while ((el = walk.nextNode())) {
    const hasText = Array.from(el.childNodes).some(
      n => n.nodeType === 3 && n.textContent.trim().length > 0);
    if (!hasText) {
      // AN AUTHORED-BREAK HEADING BUILT FROM ONE SPAN PER LINE (2026-10-09,
      // weekly pass; queue item 2026-10-07 at repeat 1). `<h1><span>line
      // one</span><span>line two</span></h1>` holds no direct text, so the
      // element is skipped above and only its spans are recorded; no element
      // carries the headline whole, and copy_sync_check failed every headline
      // of No.80 and No.81 until each was rebuilt with <br> by hand. Record the
      // joined string of such a block in its own list, `text_composites`, which
      // copy_sync_check reads as one more candidate string. It is NOT a text
      // node: no layout, contrast or wrap check reads it, so nothing qa.py
      // judges changes, and the spans are still recorded and checked as before.
      const kids = el.children;
      if (kids.length >= 2 && out.text_composites.length < 40) {
        let spans = 0, inlineOnly = true;
        for (const k of kids) {
          const tg = (k.tagName || "").toUpperCase();
          if (tg === "BR") continue;
          if (["SPAN", "EM", "STRONG", "B", "I", "MARK", "SMALL", "SUB", "SUP"].includes(tg)) spans++;
          else { inlineOnly = false; break; }
        }
        if (inlineOnly && spans >= 2) {
          const ccs = getComputedStyle(el);
          const cr = el.getBoundingClientRect();
          // each child is a line, so the lines join with a space (_flatText
          // would run "ranks" into "the"); the sync check compares letters and
          // digits only, so an inline split mid-word still matches
          // a child the reader can't see contributes no line (Codex, PR #422)
          const full = Array.from(kids).filter(k => _isShown(k)).map(k => _shownText(k)).join(" ")
                         .trim().replace(/\\s+/g, " ").slice(0, 400);
          if (full && _isShown(el)) {
            out.text_composites.push({ full: full, tag: (el.tagName || "").toLowerCase(),
              x: Math.round(cr.x), y: Math.round(cr.y),
              w: Math.round(cr.width), h: Math.round(cr.height) });
          }
        }
      }
      continue;
    }
    const cs = getComputedStyle(el);
    if (cs.display === "none" || cs.visibility === "hidden" || parseFloat(cs.opacity) === 0) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const txt = _flatText(el).trim().replace(/\\s+/g, " ").slice(0, 80);
    const fs = parseFloat(cs.fontSize);
    const fam = cs.fontFamily.split(",")[0].trim().replace(/["']/g, "");
    // For SVG text the ink is `fill`, not CSS `color`; the fill attribute or
    // computed fill is the real text color the contrast check must use.
    const isSvgText = el.namespaceURI === "http://www.w3.org/2000/svg";
    const inkColor = isSvgText ? (cs.fill || cs.getPropertyValue("fill") || cs.color) : cs.color;
    // Per-line rects of the element's DIRECT text nodes: the collision gate
    // compares line boxes, not block bboxes (block bboxes overlap on
    // whitespace and false-positive). SVG text keeps its bbox (single-line
    // labels; Range rects are unreliable in SVG).
    // AND THE WORDS ON EACH OF THOSE LINES (2026-09-13, run No.58). The rects
    // alone say WHERE the lines are and nothing about where they BROKE, so
    // DESIGN_DOCTRINE's oldest typographic rule -- break display type at a
    // sense boundary, never leave a preposition or an article hanging -- has
    // been enforced by eye since the beginning, which means by a pixel critic,
    // which means by a build round. Run No.58 opened with all nine display
    // headlines breaking against meaning and paid two full critic rounds on
    // every frame for it.
    //
    // The technique parked on 2026-09-07 was a Range walk extended one
    // character at a time, O(characters) client-rect calls per block, which is
    // why it was parked. A BISECTION does the same job in O(lines * log
    // characters): getClientRects() on a range from the node start to offset i
    // returns one rect per line touched, and that count is non-decreasing in i,
    // so the offset where a line ends is the smallest i whose count exceeds it.
    // A 60-character headline costs about 18 rect reads instead of 60, and
    // only blocks that actually wrapped are walked at all. qa.py holds the rule
    // set and reports; nothing here judges.
    let lines = [], lineText = [], lineTextOk = true;
    if (!isSvgText) {
      try {
        const range = document.createRange();
        for (const n of el.childNodes) {
          if (n.nodeType === 3 && n.textContent.trim().length > 0) {
            range.selectNodeContents(n);
            const before = lines.length;
            for (const lr of range.getClientRects()) {
              if (lr.width > 1 && lr.height > 1)
                lines.push([Math.round(lr.x), Math.round(lr.y),
                            Math.round(lr.width), Math.round(lr.height)]);
            }
            const nLines = lines.length - before;
            const s = n.textContent;
            if (nLines === 1) {
              lineText.push(s.trim().replace(/\\s+/g, " ").slice(0, 200));
            } else if (nLines > 1 && nLines <= 12 && s.length <= 600) {
              const countTo = (i) => {
                range.setStart(n, 0); range.setEnd(n, i);
                let c = 0;
                for (const lr of range.getClientRects())
                  if (lr.width > 1 && lr.height > 1) c++;
                return c;
              };
              let prev = 0;
              for (let k = 1; k < nLines; k++) {
                let lo = prev + 1, hi = s.length;
                while (lo < hi) {
                  const mid = (lo + hi) >> 1;
                  if (countTo(mid) > k) hi = mid; else lo = mid + 1;
                }
                /* countTo(lo) first exceeds k when the range has swallowed the
                   FIRST INKED CHARACTER of line k+1, so the break is at lo-1,
                   not at lo. Without this the walk reports "...a large-l" and
                   "oad customer ...", which is a line break nobody wrote. */
                const brk = Math.max(prev, lo - 1);
                lineText.push(s.slice(prev, brk).trim().replace(/\\s+/g, " ").slice(0, 200));
                prev = brk;
              }
              lineText.push(s.slice(prev).trim().replace(/\\s+/g, " ").slice(0, 200));
              range.selectNodeContents(n);
            } else {
              lineTextOk = false;
            }
          } else if (n.nodeType === 1 &&
                     (n.tagName || "").toUpperCase() !== "BR") {
            lineTextOk = false;   // a <span> the Range walk above never enters
          }
        }
      } catch (e) { lineTextOk = false; }
    }
    if (!lineTextOk || lineText.length !== lines.length) lineText = null;
    const linesMeasured = lines.length > 0;
    if (!lines.length) lines = [[Math.round(r.x), Math.round(r.y),
                                 Math.round(r.width), Math.round(r.height)]];
    if (lineText && lineText.length !== lines.length) lineText = null;
    // WRAP DRIFT (2026-09-02). An author who writes <br> has DECLARED the line
    // structure of a block, and canvas furniture is routinely counted off that
    // declaration. Run No.48's slide 07 stamped four fields into a 330px plate
    // and placed four markers at py + 42 + f*39; the stamp then wrapped to five
    // rendered lines, every marker slid up one row, and the field deliberately
    // left unstruck (which is how the deck DRAWS "the ordinance carries no
    // fiscal analysis", C06/C31) landed on AMENDABLE . NO. The slide argued the
    // inverse of its own claims and every machine gate passed it, because
    // nothing anywhere compared the authored line count to the rendered one.
    // Record both. Only when the element's element-children are ALL <br> (a
    // <span> would not be reached by the Range walk above, so its lines would
    // undercount and the comparison would be meaningless), and only when the
    // per-line rects were genuinely measured rather than falling back to bbox.
    // A line break is DECLARED two ways in this house: a <br>, or a real
    // newline under a white-space that preserves it (slide 07's spec plate is
    // white-space:pre). Both are counted; anything else (a <span>, an inline
    // <b>) makes the Range walk above undercount, so the block is skipped
    // rather than measured wrong.
    let wrap = null;
    {
      let brs = 0, otherKids = 0;
      for (const k of el.children) {
        if ((k.tagName || "").toUpperCase() === "BR") brs++; else otherKids++;
      }
      const keepsNL = ["pre", "pre-wrap", "pre-line", "break-spaces"]
                        .includes(cs.whiteSpace);
      let authored = 0, cur = "";
      const flush = () => { if (cur.trim().length) authored++; cur = ""; };
      for (const n of el.childNodes) {
        if (n.nodeType === 1 && (n.tagName || "").toUpperCase() === "BR") {
          flush();
        } else if (n.nodeType === 3 && keepsNL) {
          const parts = (n.textContent || "").split("\\n");
          cur += parts[0];
          for (let q = 1; q < parts.length; q++) { flush(); cur = parts[q]; }
        } else {
          cur += n.textContent || "";
        }
      }
      flush();
      if (otherKids === 0 && linesMeasured && authored > 1) {
        wrap = { authored: authored, rendered: lines.length };
      }
    }
    // recorded ancestors, so nested text elements are never compared
    const anc = [];
    for (let p = el.parentElement; p; p = p.parentElement) {
      if (recorded.has(p)) anc.push(recorded.get(p));
    }
    // EVERY TEXT NODE, NOT THE FIRST 80 CHARACTERS OF THEIR JOIN (2026-08-16).
    // `text` above is the element's whole textContent squeezed onto one line
    // and cut at 80 chars, which is right for a QA message and wrong as the
    // record of what was drawn: run No.35's slide 09 set three fact lines in
    // one div with <br>s, the third line began past character 80, and
    // copy_sync_check could not see it at all and reported a FAIL on copy that
    // was on the page. The run split the div into three elements to get past
    // it. Better markup, but the reporting hole stayed open.
    // So record each DIRECT child text node separately (a <br>-separated block
    // is several of them), 200 chars each, 12 nodes max. Nothing downstream
    // that reads `text` changes; readers that need the whole string read
    // `texts`.
    const texts = [];
    for (const n of el.childNodes) {
      if (n.nodeType !== 3) continue;
      const t = n.textContent.trim().replace(/\\s+/g, " ");
      if (t.length && texts.length < 12) texts.push(t.slice(0, 200));
    }
    // THE WHOLE STRING, ONCE, WITH ITS SPANS IN IT (2026-08-27). Neither field
    // above is the string a reader sees. `text` is the whole node cut at 80
    // characters and `texts` is the DIRECT text children only, so a <span>
    // wrapping a unit is dropped from it. Run No.42 built copy.json off this
    // record twice and lost both ways: four bodies pasted in at exactly 80
    // characters, then four labels rebuilt from `texts` as "1 DOT = 0.1OF
    // SILVER IODIDE", the gram gone with its span. copy_sync_check passed both
    // times, because a truncated string IS present in the render and the
    // shredded one matched the space-join of the same `texts` it came from.
    // `full` is the element's whole one-line textContent at 400 characters:
    // the string to copy, and the string a sync check can compare against.
    const node = {
      text: txt,
      texts: texts,
      full: _flatText(el).trim().replace(/\\s+/g, " ").slice(0, 400),
      tag: (el.tagName || "").toLowerCase(),
      // TYPE NOBODY SIZED (2026-08-21): true when no author font-size applies
      // anywhere on this element's ancestor chain, so the UA stylesheet chose
      // the size. See the _sizedChain block above.
      unsized: !_sizedChain(el),
      x: Math.round(r.x), y: Math.round(r.y),
      w: Math.round(r.width), h: Math.round(r.height),
      font_px: Math.round(fs * 10) / 10,
      weight: cs.fontWeight,
      family: fam,
      color: inkColor,
      decorative: el.hasAttribute("data-decorative") ||
                  (el.closest && !!el.closest("[data-decorative]")),
      overlap_ok: el.hasAttribute("data-overlap-ok") ||
                  (el.closest && !!el.closest("[data-overlap-ok]")),
      lines: lines,
      line_text: lineText,
      wrap: wrap,
      anc: anc
    };
    recorded.set(el, out.text_nodes.length);
    out.text_nodes.push(node);
    if (!node.decorative) {
      if (r.x < -1 || r.y < -1 || r.right > W + 1 || r.bottom > H + 1) {
        out.overflow_warnings.push({ kind: "offscreen", text: txt,
          detail: `bbox ${Math.round(r.x)},${Math.round(r.y)} ${Math.round(r.width)}x${Math.round(r.height)} vs ${W}x${H}` });
      }
      if (el.scrollWidth > el.clientWidth + 2 && ["hidden","clip"].includes(cs.overflowX)) {
        out.overflow_warnings.push({ kind: "clipped-x", text: txt,
          detail: `scrollWidth ${el.scrollWidth} > clientWidth ${el.clientWidth}` });
      }
      if (el.scrollHeight > el.clientHeight + 2 && ["hidden","clip"].includes(cs.overflowY)) {
        out.overflow_warnings.push({ kind: "clipped-y", text: txt,
          detail: `scrollHeight ${el.scrollHeight} > clientHeight ${el.clientHeight}` });
      }
      if (fs < 24) {
        out.overflow_warnings.push({ kind: "tiny-text", text: txt,
          detail: `font-size ${fs}px < 24px mobile floor (mark data-decorative if intentional)` });
      }
    }
    // Probe the FACE ACTUALLY USED: include the computed font-style so an
    // italic-only display face (e.g. Instrument Serif italic, the SOFT voice)
    // is checked against its italic @font-face instead of a hardcoded
    // upright-400 that false-FAILs even when the used face is loaded
    // (2026-07-13 fix; the upright probe had forced hidden offscreen
    // upright-loader spans as a hack). Normalize "oblique 14deg" -> "oblique"
    // to keep the shorthand parseable, and key seenFam on style too so upright
    // AND italic of one family are each probed rather than deduped together.
    const styl = /^(italic|oblique)/.test(cs.fontStyle) ? cs.fontStyle.split(" ")[0] : "normal";
    const fkey = fam + "|" + cs.fontWeight + "|" + styl;
    if (!["serif","sans-serif","monospace","system-ui","cursive","fantasy"].includes(fam) &&
        !seenFam.has(fkey)) {
      seenFam.add(fkey);
      let spec = styl + " " + cs.fontWeight + " 32px \\"" + fam + "\\"";
      try {
        if (!document.fonts.check(spec)) out.fonts_missing.push({ family: fam, weight: cs.fontWeight, style: styl });
      } catch (e) {}
    }
  }
  /* TEXT OCCLUDED BY AN OPAQUE PLATE (2026-07-26). qa.py's text_collisions()
     compares GLYPH LINE BOXES only, so an opaque element's BACKGROUND is
     invisible to it: a padded plate can paint over the bottom third of a
     subtitle while every line-box pair stays under the 30% overlap ratio.
     That is exactly how the 2026-07-26 S06 and S02 hard fails (a DEAD plate
     over a subtitle; a note column run 62px past a callout plate) shipped
     past machine QA reporting zero fails and zero warns, twice.

     For each recorded text node, intersect its line boxes with every OPAQUE
     element box that is neither an ancestor nor a descendant of it, then
     confirm PAINT ORDER with elementFromPoint (a temporary
     pointer-events:auto sheet lets the hit test see decorative layers;
     pointer-events never affects pixels, and the sheet is removed before the
     screenshot). If the text paints ABOVE the plate the hit test returns the
     text and nothing is reported, so knockout plates and chips-on-plates stay
     legal. Deliberately conservative: canvas/SVG ink, blended layers, sub-0.9
     alpha and full-bleed ground planes are NOT treated as occluders, so the
     check only speaks when something opaque provably covers type. */
  const _alpha = (col) => {
    const m = /rgba?\(([^)]+)\)/.exec(col || "");
    if (!m) return 0;
    const p = m[1].split(",").map(parseFloat);
    return p.length > 3 ? p[3] : 1;
  };
  const peSheet = document.createElement("style");
  peSheet.textContent = "*{pointer-events:auto !important}";
  (document.head || de).appendChild(peSheet);
  try {
    const solids = [];
    for (const e of document.querySelectorAll("body *")) {
      if (e.namespaceURI === "http://www.w3.org/2000/svg") continue;
      const t = e.tagName;
      if (t === "CANVAS" || t === "SVG" || t === "SCRIPT" || t === "STYLE") continue;
      const cs3 = getComputedStyle(e);
      if (cs3.display === "none" || cs3.visibility === "hidden") continue;
      if (parseFloat(cs3.opacity) < 0.9) continue;
      if (cs3.mixBlendMode && cs3.mixBlendMode !== "normal") continue;
      const solid = _alpha(cs3.backgroundColor) >= 0.9 ||
                    (cs3.backgroundImage && cs3.backgroundImage !== "none") ||
                    t === "IMG";
      if (!solid) continue;
      const rr = e.getBoundingClientRect();
      if (rr.width < 4 || rr.height < 4) continue;
      if (rr.width >= W - 1 && rr.height >= H - 1) continue;  // full-bleed ground plane
      solids.push([e, rr]);
    }
    for (const [tel, idx] of recorded) {
      const tn = out.text_nodes[idx];
      let worst = null;
      for (const [se, sr] of solids) {
        if (se === tel || se.contains(tel) || tel.contains(se)) continue;
        for (const ln of tn.lines) {
          const ix = Math.min(ln[0] + ln[2], sr.right) - Math.max(ln[0], sr.left);
          const iy = Math.min(ln[1] + ln[3], sr.bottom) - Math.max(ln[1], sr.top);
          if (ix < 2 || iy < 2) continue;
          if (worst && ix * iy <= worst._px) continue;
          const x0 = Math.max(ln[0], sr.left), y0 = Math.max(ln[1], sr.top);
          let hits = 0, tries = 0;
          for (const fx of [0.2, 0.5, 0.8]) for (const fy of [0.3, 0.7]) {
            tries++;
            // elementsFromPoint returns the whole stack, TOPMOST FIRST. Compare
            // the plate's depth against the text's: a full-frame grain/edge
            // overlay sits above both and must not decide the answer, which
            // singular elementFromPoint would let it do.
            const stack = document.elementsFromPoint(x0 + ix * fx, y0 + iy * fy);
            let si = -1, ti = -1;
            for (let k = 0; k < stack.length; k++) {
              const nd = stack[k];
              if (si < 0 && (nd === se || se.contains(nd))) si = k;
              if (ti < 0 && (nd === tel || tel.contains(nd))) ti = k;
            }
            if (si >= 0 && (ti < 0 || si < ti)) hits++;
          }
          if (hits * 2 < tries) continue;   // the text paints above the plate: legible
          worst = {
            _px: ix * iy, w: Math.round(ix), h: Math.round(iy),
            frac: Math.round(1000 * (ix * iy) / Math.max(1, ln[2] * ln[3])) / 1000,
            by: (se.getAttribute("class") || se.id || se.tagName).slice(0, 40),
            by_text: (se.textContent || "").trim().replace(/\s+/g, " ").slice(0, 40)
          };
        }
      }
      if (worst) { delete worst._px; tn.occluded = worst; }
    }
    /* TEXT UNDER CANVAS INK (2026-10-16, weekly pass; queue item 2026-10-16).
       Run No.88's AKDOCKET.fixtures painted the wordmark, the counter and the
       site line UNDER a z-index 1 art canvas on all nine frames; they were in
       the DOM, so every DOM gate passed. The check is now PIXEL TRUTH, done in
       Python after the screenshot (canvas_cover_probe): ten review rounds on
       PR #438 showed that modelling CSS compositing in a hit-test probe
       (opacity groups, blend modes, masks, filters, object-fit, pointer-events)
       never converges. Here the page only tags every recorded text element so
       the Python side can recolour exactly those elements. */
    try {
      for (const [tel, idx] of recorded) { try { tel.setAttribute("data-akt-idx", String(idx)); } catch (e) {} }
    } catch (e) {
      try { console.error("canvas-over-text tagging threw: " + e); } catch (e2) {}
    }
  } catch (e) {
    // never fail the render over the probe itself; surface it as a console
    // error, which render.py records and qa.py reports as a WARN.
    try { console.error("text-occlusion probe threw: " + e); } catch (e2) {}
  } finally {
    peSheet.remove();
  }
  /* SVG KNOCKOUT PLATES (2026-07-29). A <rect> painted before a <text> in the
     same <svg>, overlapping it, is that label's knockout plate, and the label
     must sit fully inside it. NOTHING in this file could see that before: SVG
     text has no line boxes (the Range path above is DOM-only), the plate is a
     SIBLING rather than an ancestor, and the occlusion probe hit-tests DOM
     text only. Run 2026-07-29 shipped six labels hanging off their own plates
     through two scoring cycles with machine_qa reporting 0 fails, including a
     chip border rule drawn straight through the 'T' of 'PERMITS'. The root
     cause is arithmetic: JetBrains Mono at 24px with 0.10em tracking advances
     16.8px per character, and the plate widths were hand-sized at roughly 14.
     Measure containment here; qa.py grades it. */
  out.svg_plates = [];
  for (const sv of document.querySelectorAll('svg')) {
    const kids = Array.from(sv.querySelectorAll('text, rect'));
    for (let i = 0; i < kids.length; i++) {
      const t = kids[i];
      if (t.tagName.toLowerCase() !== 'text') continue;
      if (!t.textContent.trim()) continue;
      const tb = t.getBoundingClientRect();
      if (tb.width < 1 || tb.height < 1) continue;
      let plate = null;
      for (let j = 0; j < i; j++) {
        const r = kids[j];
        if (r.tagName.toLowerCase() !== 'rect') continue;
        const rb = r.getBoundingClientRect();
        if (rb.width < 1 || rb.height < 1) continue;
        if (tb.left < rb.right && tb.right > rb.left &&
            tb.top < rb.bottom && tb.bottom > rb.top) plate = rb;
      }
      /* The mirror case, and the one that bit this run twice: a rect painted
         AFTER the text, overlapping it, is painting OVER the label. SVG has no
         z-index, only document order, so a plate appended for the block below
         silently eats the descender of the line above. The DOM occlusion probe
         cannot see it (elementsFromPoint reports the <svg>, not the <rect>). */
      let covered = null;
      for (let j = i + 1; j < kids.length; j++) {
        const r = kids[j];
        if (r.tagName.toLowerCase() !== 'rect') continue;
        const f = (r.getAttribute('fill') || '').trim();
        if (!f || f === 'none') continue;
        const m = f.match(/rgba?\(([^)]+)\)/);
        const alpha = m ? (parseFloat(m[1].split(',')[3]) || 1) : 1;
        if (alpha * (parseFloat(r.getAttribute('fill-opacity')) || 1) < 0.5) continue;
        const rb = r.getBoundingClientRect();
        const ox = Math.min(tb.right, rb.right) - Math.max(tb.left, rb.left);
        const oy = Math.min(tb.bottom, rb.bottom) - Math.max(tb.top, rb.top);
        if (ox > 1 && oy > 1) {
          const area = ox * oy;
          if (!covered || area > covered.area) covered = { area: area, w: Math.round(ox), h: Math.round(oy) };
        }
      }
      /* And the third way to bury an SVG label: a DOM element painted above
         the whole <svg>. The furniture layer is one positioned element, so a
         knockout-plated body div declared after it in the document eats any
         guard line it happens to overlap, with no SVG-level evidence at all.
         Ask the compositor what is actually on top of the label's own box. */
      let domHit = 0, domN = 0;
      const cy = (tb.top + tb.bottom) / 2;
      if (cy >= 0 && cy <= H) {
        for (let s = 0; s <= 10; s++) {
          const px = tb.left + (tb.width * s) / 10;
          if (px < 0 || px > W) continue;
          domN++;
          for (const e of document.elementsFromPoint(px, cy)) {
            if (e === sv || e.contains(sv)) break;
            if (e === t || sv.contains(e)) continue;
            const bg = getComputedStyle(e).backgroundColor || '';
            const mm = bg.match(/rgba?\(([^)]+)\)/);
            const a2 = mm ? (parseFloat(mm[1].split(',')[3]) || 1) : 0;
            if (a2 >= 0.5) { domHit++; break; }
          }
        }
      }
      const domFrac = domN ? domHit / domN : 0;
      if (covered || domFrac > 0.15) {
        out.svg_plates.push({
          text: t.textContent.trim().slice(0, 60),
          covered_px: covered ? [covered.w, covered.h] : null,
          dom_cover_frac: Math.round(domFrac * 100) / 100,
          overrun_px: 0, over: { left: 0, right: 0, top: 0, bottom: 0 },
          decorative: t.hasAttribute('data-decorative'),
          overlap_ok: t.hasAttribute('data-overlap-ok')
        });
      }
      if (!plate) continue;
      const over = {
        left: Math.round(plate.left - tb.left), right: Math.round(tb.right - plate.right),
        top: Math.round(plate.top - tb.top), bottom: Math.round(tb.bottom - plate.bottom)
      };
      const worst = Math.max(over.left, over.right, over.top, over.bottom);
      if (worst > 0) {
        out.svg_plates.push({
          text: t.textContent.trim().slice(0, 60), overrun_px: worst, over: over,
          decorative: t.hasAttribute('data-decorative'),
          overlap_ok: t.hasAttribute('data-overlap-ok')
        });
      }
    }
  }

  /* DECLARED ENCODINGS (2026-07-29). A slide may state, in machine-readable
     form, what its artwork is supposed to SAY without words:

       <body data-encodes='[{"claim":"material change at hour 7",
                             "reads":"differ",
                             "a":[[732,1052,82,98]], "b":[[736,500,74,540]]}]'>

     `reads` is REQUIRED as of 2026-08-08 and is one of "differ" (the two
     regions must be tellable apart) or "same" (an absence or sameness claim).
     qa.py FAILS a declaration that omits it, and FAILS a "differ" whose two
     regions are under 4.0 dE apart at feed scale. Run No.29 authored two probe
     rectangles from the storyboard's camera arithmetic instead of measuring
     them off a render; they landed on empty water 300px from the aperture,
     reported dE 0.9, and gated nothing. MEASURE THE RECTS OFF THE PNG.

     Every gate before this one judged LEGIBILITY. Nothing judged whether the
     picture carried its own argument, so the only reviewer who ever saw a
     failed encoding was the scorer, at the ship gate, too late to rebuild the
     art. Artwork craft was the weakest criterion in 16 of the first 19 runs.

     Two things are measured, because calibration showed one is not enough.
     Run 2026-07-29's hero declared steel below hour 7 and brass above, and
     the scorer said it read as one uniform amber extrusion. It did not fail
     on colour: where the steel is visible it sits 43 dE from the brass, so a
     pure separability check PASSES the defect it was built to catch. What
     actually failed is PROMINENCE: a knockout plate and the base shadow left
     only 29 percent of the declared steel section as visible art, so the
     material change read as a glassy plinth rather than as half the object.
     Hence art_visible_frac, sampled with elementsFromPoint per region. */
  out.encodings = [];
  try {
    const decl = (document.body && document.body.dataset.encodes) || "";
    const specs = decl ? JSON.parse(decl) : [];
    const rectsOf = (v) => {
      if (typeof v === "string") {
        return Array.from(document.querySelectorAll(v)).map(e => {
          const r = e.getBoundingClientRect();
          return [r.x, r.y, r.width, r.height];
        });
      }
      return (Array.isArray(v) && Array.isArray(v[0])) ? v : [v];
    };
    const visibleFrac = (rects) => {
      let hit = 0, n = 0;
      for (const [rx, ry, rw, rh] of rects) {
        const cols = Math.max(3, Math.min(24, Math.round(rw / 8)));
        const rows = Math.max(3, Math.min(24, Math.round(rh / 8)));
        for (let i = 0; i < cols; i++) {
          for (let j = 0; j < rows; j++) {
            const px = rx + (rw * (i + 0.5)) / cols;
            const py = ry + (rh * (j + 0.5)) / rows;
            if (px < 0 || px > W || py < 0 || py > H) continue;
            n++;
            const stack = document.elementsFromPoint(px, py);
            let blocked = false;
            for (const e of stack) {
              const tag = e.tagName.toLowerCase();
              if (tag === "canvas" || tag === "svg" || tag === "body" || tag === "html") break;
              if (e.namespaceURI === "http://www.w3.org/2000/svg") {
                // art drawn as SVG shapes is still the artwork, but an opaque
                // knockout rect is furniture
                const f = (e.getAttribute("fill") || "").trim();
                const m = f.match(/rgba?\(([^)]+)\)/);
                const al = m ? (parseFloat(m[1].split(",")[3]) || 1) : (f && f !== "none" ? 1 : 0);
                if (al >= 0.5 && tag === "rect") { blocked = true; break; }
                continue;
              }
              const bg = getComputedStyle(e).backgroundColor || "";
              const mm = bg.match(/rgba?\(([^)]+)\)/);
              const a2 = mm ? (parseFloat(mm[1].split(",")[3]) || 1) : 0;
              if (a2 >= 0.5) { blocked = true; break; }
            }
            if (!blocked) hit++;
          }
        }
      }
      return n ? hit / n : 0;
    };
    for (const sp of specs) {
      const ra = rectsOf(sp.a), rb = rectsOf(sp.b);
      out.encodings.push({
        claim: String(sp.claim || "").slice(0, 90),
        reads: sp.reads || "any",
        a: ra.map(r => r.map(Math.round)), b: rb.map(r => r.map(Math.round)),
        a_visible_frac: Math.round(visibleFrac(ra) * 100) / 100,
        b_visible_frac: Math.round(visibleFrac(rb) * 100) / 100
      });
    }
  } catch (e) {
    out.encodings.push({ error: String(e).slice(0, 140) });
  }

  /* DECLARED CONTACT SHADOWS (2026-08-05). A shadow is a SUBTRACTION and it
     needs something to subtract FROM. Run No.26 declared the contact corollary
     as its attack, built the two-part shadow exactly as specified in #1A0F08
     at alpha 0.55, and laid it on a table already rendering near #0B0906. The
     composite is a 1.2 L* change. FOUR pixel critics independently returned
     contact_edge_reads: no, the scorer called three of nine slides
     "floating-adjacent", and qa.py passed the deck with zero fails, because
     every gate in it judges legibility, collision or balance and none of them
     asks whether a declared depth cue survived compositing.

     A slide states, in machine-readable form, where its contact shadow is and
     what ground it is supposed to darken:

       <body data-contacts='[{"what":"the shut block on the table",
                              "shadow":[[236,1178,608,26]],
                              "ground":[[236,1246,608,26]]}]'>

     Rects are [x,y,w,h] in design px, a list of rects or a single rect, or a
     CSS selector resolved by getBoundingClientRect (same grammar as
     data-encodes). qa.py measures median L* of each region at feed scale and
     FAILs when the shadow is not meaningfully darker than its own ground.

     Unlike the encoding probe there is no elementsFromPoint pass here: a
     contact shadow is CANVAS PAINT, so occlusion by type is a legitimate
     composition and the only question is what the pixels do. */
  out.contacts = [];
  try {
    const cdecl = (document.body && document.body.dataset.contacts) || "";
    const cspecs = cdecl ? JSON.parse(cdecl) : [];
    const rectsOf2 = (v) => {
      if (typeof v === "string") {
        return Array.from(document.querySelectorAll(v)).map(e => {
          const r = e.getBoundingClientRect();
          return [r.x, r.y, r.width, r.height];
        });
      }
      return (Array.isArray(v) && Array.isArray(v[0])) ? v : [v];
    };
    for (const sp of cspecs) {
      out.contacts.push({
        what: String(sp.what || "").slice(0, 90),
        shadow: rectsOf2(sp.shadow).map(r => r.map(Math.round)),
        ground: rectsOf2(sp.ground).map(r => r.map(Math.round))
      });
    }
  } catch (e) {
    out.contacts.push({ error: String(e).slice(0, 140) });
  }

  /* THE AXIS CENSUS (2026-08-16). A MARK DRAWN ALONG A MEASURED AXIS IS READ
     AS A QUANTITY, whatever the author meant by it. Run No.35 did it twice in
     one deck and every machine gate passed both: slide 07 put three gold place
     ticks under a rail whose x axis means DOLLARS, so three REGIONS were
     printed at three dollar positions; slide 02 put thirteen division ticks on
     a money rail, implying twelve equal months over a budget period that is
     ten months long. Two pixel critics found them by reading; nothing
     mechanical could, because nothing in the run ever wrote down that the axis
     was quantitative or what the marks on it were.

     A slide with a measured axis now says so, and enumerates what sits on it:

       <body data-scale='[{"what":"the award rail","axis":"x","unit":"dollars",
                           "from":[150,0],"to":[930,272174856],
                           "band":[1120,1180],
                           "marks":[{"at":312,"means":"Kodiak, $4.6M"},
                                    {"at":688,"means":"the October close"}]}]'>

     `from`/`to` are [design px, value] on that axis, `band` is the strip the
     scale owns perpendicular to it, and every mark drawn inside that strip is
     listed with what it means. qa.py checks the arithmetic (a mark off its own
     span, a mark that means nothing) and takes a PIXEL CENSUS of the band,
     calibrated on the marks the slide admits to, so a tick nobody declared is
     found and printed with the value its position reads as. */
  out.scales = [];
  try {
    const sdecl = (document.body && document.body.dataset.scale) || "";
    const sspecs = sdecl ? JSON.parse(sdecl) : [];
    for (const sp of sspecs) {
      out.scales.push({
        what: String(sp.what || "").slice(0, 90),
        axis: String(sp.axis || "x").toLowerCase().slice(0, 1),
        unit: String(sp.unit || "").slice(0, 40),
        from: Array.isArray(sp.from) ? sp.from.slice(0, 2) : null,
        to: Array.isArray(sp.to) ? sp.to.slice(0, 2) : null,
        band: Array.isArray(sp.band) ? sp.band.slice(0, 2).map(Math.round) : null,
        /* THE ARITY, AND THE NUMBERS THAT WERE THROWN AWAY (2026-09-10, No.55).
           `band` is TWO numbers, the strip ACROSS the axis. Written as an
           [x,y,w,h] rect it parsed anyway, because the slice above kept the
           first two and qa.py found two numbers where it wanted two. Both
           slides in this run that declared a scale did exactly that, the census
           sampled a strip the rule does not occupy, and every mark reported ink
           0.0 -- which reads as a drawing-weight problem and is not one. So the
           raw declaration travels with the truncation, and qa.py FAILS a band
           that is not exactly two numbers, naming the strip an [x,y,w,h] rect
           was probably meant to say. */
        band_declared: Array.isArray(sp.band)
          ? sp.band.slice(0, 4).map(function (v) {
              return typeof v === "number" && isFinite(v) ? v : null; })
          : null,
        marks: (Array.isArray(sp.marks) ? sp.marks : []).slice(0, 60).map(m => ({
          at: (m && typeof m.at === "number") ? Math.round(m.at) : null,
          means: (m && typeof m.means === "string") ? m.means.trim().slice(0, 90) : ""
        }))
      });
    }
  } catch (e) {
    out.scales.push({ error: String(e).slice(0, 140) });
  }

  /* A DECLARATION ON THE WRONG SURFACE (2026-08-27). The engine reads some
     declarations off the BODY as data attributes (data-scale, data-contacts,
     data-encodes) and others off WINDOW GLOBALS (__akAssert, __akMotifs,
     __akLeaders, __akFit). Nothing enforced which was which, so run No.42
     declared three measured axes as `window.__akScale`, generalising from the
     three globals beside it. The axis pixel census never ran on slides 02, 06
     and 07 and the row still read PASS, because an absent declaration is
     indistinguishable from a slide that has no axis. Converting the three
     immediately surfaced two undeclared marks on the hero, one of them a
     terrain crest drawn fifty metres above the datum it was measured from.
     A gate that is silently off is worse than one never written.

     So the near misses are enumerated on both surfaces, in both directions,
     with the singular/plural variant of each name. This looks only for the
     names the engine ALREADY OWNS on the OTHER surface: an unrelated global
     (a slide's own __akHero, __akProbes, __akStats) is not the machine's
     business and is never reported. qa.py FAILs on anything found here. */
  out.declaration_misses = [];
  try {
    const BODY_CONTRACTS = { contacts: "data-contacts", scale: "data-scale",
                             encodes: "data-encodes", ink: "data-ink" };
    const GLOBAL_CONTRACTS = ["__akAssert", "__akMotifs", "__akLeaders", "__akFit"];
    const variants = (s) => (s.slice(-1) === "s" ? [s, s.slice(0, -1)] : [s, s + "s"]);
    const ds = (document.body && document.body.dataset) || {};
    for (const key of Object.keys(BODY_CONTRACTS)) {
      const pascal = "__ak" + key.charAt(0).toUpperCase() + key.slice(1);
      for (const g of variants(pascal)) {
        if (typeof window[g] !== "undefined" && window[g] !== null) {
          out.declaration_misses.push({
            found: "window." + g, want: BODY_CONTRACTS[key],
            how: "a body attribute, JSON in single quotes on <body>" });
        }
      }
    }
    for (const g of GLOBAL_CONTRACTS) {
      const key = g.slice(4, 5).toLowerCase() + g.slice(5);
      for (const k of variants(key)) {
        if (typeof ds[k] !== "undefined") {
          out.declaration_misses.push({
            found: "data-" + k.toLowerCase(), want: "window." + g,
            how: "a window global, assigned in the slide's own script" });
        }
      }
    }
  } catch (e) {
    out.declaration_misses.push({ error: String(e).slice(0, 140) });
  }

  /* CANVAS TELEMETRY (2026-07-11, the rendered-3D gates): per visible canvas,
     backing resolution vs CSS size (silent-1x detector) and a downsampled
     pixel sample (dead/black-frame detector: a GL context that failed or
     never painted screenshots as uniform ink). GL canvases need
     preserveDrawingBuffer (akthree sets it) for drawImage sampling; when
     sampling fails we report sample_ok:false rather than guessing. */
  out.canvases = [];
  for (const cv of document.querySelectorAll('canvas')) {
    const cs2 = getComputedStyle(cv);
    if (cs2.display === 'none' || cs2.visibility === 'hidden') continue;
    const r2 = cv.getBoundingClientRect();
    if (r2.width < 8 || r2.height < 8) continue;
    const entry = {
      x: Math.round(r2.x), y: Math.round(r2.y),
      w: Math.round(r2.width), h: Math.round(r2.height),
      bw: cv.width, bh: cv.height,
      /* the id the canvas-text hook stamped on this element, so a drawn
         string's device coordinates can be put on the page (2026-09-13) */
      id: cv.__akId || null,
      area_frac: Math.round(1000 * Math.min(1,
        (Math.min(r2.width, W) * Math.min(r2.height, H)) / (W * H))) / 1000,
      backing_ratio: Math.round(100 * Math.min(cv.width / Math.max(1, r2.width),
                                               cv.height / Math.max(1, r2.height))) / 100,
      sample_ok: false, mean: -1, variance: -1
    };
    try {
      const sw = 48, sh = Math.max(8, Math.round(48 * r2.height / r2.width));
      const t = document.createElement('canvas');
      t.width = sw; t.height = sh;
      const tc = t.getContext('2d', { willReadFrequently: true });
      tc.drawImage(cv, 0, 0, sw, sh);
      const px = tc.getImageData(0, 0, sw, sh).data;
      let sum = 0, sum2 = 0, n = sw * sh;
      for (let i = 0; i < px.length; i += 4) {
        const v = (px[i] + px[i + 1] + px[i + 2]) / 3;
        sum += v; sum2 += v * v;
      }
      entry.mean = Math.round(sum / n * 10) / 10;
      entry.variance = Math.round((sum2 / n - (sum / n) * (sum / n)) * 10) / 10;
      entry.sample_ok = true;
    } catch (e) {}
    out.canvases.push(entry);
  }
  /* CANVAS TEXT (2026-07-19): deduped list of strings drawn via fillText/
     strokeText, captured by the add_init_script hook before slide scripts ran.
     qa.py WARNs on the meaningful ones (raster text ships in the vector PDF and
     is invisible to the ranker/copy_sync/a11y). Only present if the hook ran. */
  out.canvas_text = [];
  try {
    const seen = new Set();
    for (const e of (window.__akCanvasText || [])) {
      if (seen.has(e.text)) continue;
      seen.add(e.text);
      out.canvas_text.push(e);
    }
  } catch (e) {}
  /* EMPTY PAINTS (2026-09-01): the call sites whose fill() calls enclosed
     nothing, collected from PAINT_HOOK_JS. Only sites with at least one
     degenerate fill are carried out, capped, worst ratio first; qa.py holds the
     thresholds and does the judging. */
  out.paint = { fills: 0, sites: 0, site_cap: false, empty: [] };
  try {
    const pr = window.__akPaint;
    if (pr && pr.sites) {
      const names = Object.keys(pr.sites);
      out.paint.fills = pr.fills;
      out.paint.sites = names.length;
      out.paint.site_cap = !!pr.site_cap;
      out.paint.empty = names.filter((k) => pr.sites[k].bad > 0)
        .map((k) => ({ site: k, n: pr.sites[k].n, bad: pr.sites[k].bad,
                       w: pr.sites[k].w, h: pr.sites[k].h }))
        .sort((a, b) => (b.bad / b.n) - (a.bad / a.n) || b.bad - a.bad)
        .slice(0, 12);
    }
  } catch (e) {}

  /* THE INK LAW, DECLARED AND CENSUSED (2026-09-12). See INK_HOOK_JS for the
     three defects and for the measurements that ruled out the pixels-only
     instrument. A deck whose argument rests on colour says so per frame:

       <body data-ink='[{"hex":"#FFC72C","means":"what the record knows",
                         "state":"present"},
                        {"hex":"#6EA5FF","means":"a stock with a number",
                         "state":"absent"}]'>

     `state` is "present" (this frame promises the reader this ink) or "absent"
     (the law forbids this ink here). qa.py fails an absent ink that any brush
     used, and a present ink that no brush used or that reached the frame as
     zero pixels. `means` is carried through into the failure text so the message
     names the argument and not just a hex. */
  out.ink_law = [];
  try {
    const idecl = (document.body && document.body.dataset.ink) || "";
    const ispecs = idecl ? JSON.parse(idecl) : [];
    for (const sp of (Array.isArray(ispecs) ? ispecs : [ispecs])) {
      out.ink_law.push({
        hex: String((sp && sp.hex) || "").trim().slice(0, 9),
        means: String((sp && sp.means) || "").trim().slice(0, 90),
        state: String((sp && sp.state) || "").trim().toLowerCase().slice(0, 8),
        min_px: (sp && typeof sp.min_px === "number") ? Math.round(sp.min_px) : null
      });
    }
  } catch (e) {
    out.ink_law.push({ error: String(e).slice(0, 140) });
  }

  /* The census itself: every colour a brush actually carried. Canvas ops come
     from INK_HOOK_JS; DOM text and SVG geometry are read here off the laid-out
     page, because the provenance mark that broke the law this run was CSS on a
     div and slide 09's gold was an SVG fill attribute, and a canvas-only census
     would have been blind to both. */
  out.inks = [];
  out.ink_cap = false;
  try {
    const SVG_INK = { path: 1, rect: 1, circle: 1, ellipse: 1, line: 1,
                      polyline: 1, polygon: 1, text: 1, tspan: 1, use: 1 };
    const acc = {};
    const ir = window.__akInkCensus;
    /* The hook's own normaliser, so a colour named two ways is one ink here and
       there. Absent (hook never ran), the DOM half falls back to the computed
       rgb() string the browser already returns. */
    const norm = (ir && typeof ir.norm === "function") ? ir.norm : function (c) {
      const m = String(c || "").match(/^rgba?\\(([^)]+)\\)$/);
      if (!m) return null;
      const p = m[1].split(/[,\\/\\s]+/).filter((s) => s.length).map(parseFloat);
      if (p.length < 3 || !p.every((n) => isFinite(n))) return null;
      return [Math.round(p[0]), Math.round(p[1]), Math.round(p[2]),
              p.length >= 4 ? p[3] : 1];
    };
    /* The same pin as INK_HOOK_JS, on the export side, where <body> is laid
       out and the law can simply be read. Both caps have to honour it: the
       hook's, which drops by arrival, and this one, which also slices the
       final list by op count -- and a gold mark is one or two ops against a
       flood of thousands, so it loses that sort as surely as it loses the cap.
       (2026-09-18, run No.62.) */
    const PIN = new Set();
    try {
      const rawLaw = document.body && document.body.getAttribute("data-ink");
      if (rawLaw) {
        const law = JSON.parse(rawLaw);
        if (Array.isArray(law)) {
          for (const d of law.slice(0, 12)) {
            const v = norm(String((d && d.hex) || "").trim().toLowerCase());
            if (v) PIN.add(v[0] + "," + v[1] + "," + v[2]);
          }
        }
      }
    } catch (e) {}
    const isPinned = (rgb) => PIN.has(rgb[0] + "," + rgb[1] + "," + rgb[2]);
    const add = (col, kind, mul) => {
      const raw = String(col == null ? "" : col).trim().toLowerCase();
      if (!raw || raw === "none" || raw === "transparent") return;
      const v = norm(raw);
      if (!v) return;
      const k = kind + "|" + v[0] + "," + v[1] + "," + v[2];
      if (!acc[k]) {
        if (Object.keys(acc).length >= 240 && !isPinned(v)) {
          out.ink_cap = true; return;
        }
        acc[k] = { kind: kind, rgb: [v[0], v[1], v[2]], color: raw.slice(0, 30),
                   ops: 0, amax: 0 };
      }
      acc[k].ops++;
      const a = v[3] * mul;
      if (a > acc[k].amax) acc[k].amax = Math.round(a * 1000) / 1000;
    };
    if (ir && ir.inks) {
      for (const k of Object.keys(ir.inks)) {
        const e = ir.inks[k];
        if (!acc[k]) {
          if (Object.keys(acc).length >= 240 && !isPinned(e.rgb)) {
            out.ink_cap = true; continue;
          }
          acc[k] = { kind: e.kind, rgb: e.rgb, color: e.color, ops: 0, amax: 0 };
        }
        acc[k].ops += e.ops;
        if (e.amax > acc[k].amax) acc[k].amax = e.amax;
      }
      if (ir.cap) out.ink_cap = true;
    }
    /* CSS BOX INK: borders, outlines and background colours (2026-09-30, run
       No.73). A gold rule drawn as `border-bottom: 3px solid #FFC72C` under a
       label is a brush like any other, and the census was blind to it, so the
       ink law FAILED slides 06 and 08 for "no brush ever carried #FFC72C" with
       the rule plainly on screen, and the same blindness let a FORBIDDEN ink
       painted as a CSS background through unseen. Only paint a reader can get
       counts: a visible element whose box meets the frame, a border side whose
       style draws and whose width is at least half a pixel, a background
       colour with alpha, and the alpha multiplied down the ancestor opacity
       chain (CSS opacity does not inherit in computed style, but it does
       composite). STATED LIMIT: a colour inside a background-IMAGE gradient
       and a box-shadow colour are not read; draw a law-bearing mark as a
       border, a background colour, SVG or canvas. */
    const VW = window.innerWidth || 1080, VH = window.innerHeight || 1350;
    const opMemo = new Map();
    const effOp = (n) => {
      if (!n || n.nodeType !== 1) return 1;
      if (opMemo.has(n)) return opMemo.get(n);
      const o = parseFloat(getComputedStyle(n).opacity);
      const v = (isFinite(o) ? o : 1) * effOp(n.parentElement);
      opMemo.set(n, v);
      return v;
    };
    const DRAWS = (s) => s && s !== "none" && s !== "hidden";
    const boxInk = (el, cs) => {
      if (cs.visibility === "hidden" || cs.visibility === "collapse") return;
      const r = el.getBoundingClientRect();
      if (r.right <= 0 || r.bottom <= 0 || r.left >= VW || r.top >= VH) return;
      const o = effOp(el);
      if (!(o > 0)) return;
      const put = (col, kind) => {
        const v = norm(String(col || "").trim().toLowerCase());
        if (v && v[3] > 0) add(col, kind, o);
      };
      if (r.width >= 1 && r.height >= 1) put(cs.backgroundColor, "css-bg");
      const seen = new Set();
      for (const [side, len] of [["Top", r.width], ["Right", r.height],
                                 ["Bottom", r.width], ["Left", r.height]]) {
        if (len < 1 || !DRAWS(cs["border" + side + "Style"])) continue;
        if (!(parseFloat(cs["border" + side + "Width"]) >= 0.5)) continue;
        const c = cs["border" + side + "Color"];
        if (seen.has(c)) continue;
        seen.add(c);
        put(c, "css-border");
      }
      if (DRAWS(cs.outlineStyle) && parseFloat(cs.outlineWidth) >= 0.5 &&
          (r.width >= 1 || r.height >= 1)) put(cs.outlineColor, "css-outline");
    };
    for (const el of document.querySelectorAll("body *")) {
      const cs = getComputedStyle(el);
      const tag = el.tagName.toLowerCase();
      /* the <svg> root is a CSS box too; its children are SVG geometry */
      if (!el.ownerSVGElement) boxInk(el, cs);
      if (tag === "svg" || el.ownerSVGElement) {
        /* Only tags that put ink down. A <g> or a <defs> child inherits a black
           fill it never paints with, and counting it would have every slide in
           the house reporting rgb(0,0,0) as an ink it used. */
        if (!SVG_INK[tag]) continue;
        const op = parseFloat(cs.opacity);
        const o = isFinite(op) ? op : 1;
        const fo = parseFloat(cs.fillOpacity), so = parseFloat(cs.strokeOpacity);
        if (cs.fill) add(cs.fill, "svg-fill", o * (isFinite(fo) ? fo : 1));
        if (cs.stroke) add(cs.stroke, "svg-stroke", o * (isFinite(so) ? so : 1));
        continue;
      }
      /* DOM text: only where there is text to ink. An empty positioned div's
         inherited colour paints nothing and is not evidence. */
      let txt = "";
      for (const n of el.childNodes) if (n.nodeType === 3) txt += n.nodeValue;
      if (!txt.trim()) continue;
      const op2 = parseFloat(cs.opacity);
      add(cs.color, "dom-text", isFinite(op2) ? op2 : 1);
    }
    const ranked = Object.keys(acc).map((k) => acc[k])
      .sort((a, b) => b.ops - a.ops);
    out.inks = ranked.slice(0, 160);
    /* and any law ink the op-count sort pushed out goes back on the end, so
       the list the gate reads always contains what the law names */
    for (const e of ranked.slice(160)) {
      if (isPinned(e.rgb) && out.inks.length < 172) out.inks.push(e);
    }
  } catch (e) {
    out.inks = [{ error: String(e).slice(0, 140) }];
  }

  /* ANNOTATION LEADERS (2026-08-07). A leader line that stops in open field
     looks exactly like a leader reaching something small, which is why run
     No.28's slide 06 shipped two detail-circle leaders pointing at void through
     TWO pixel critics and a flow critic: the tails were fixed pixel deltas from
     each circle's own centre (tail:[-70,-70,-150,-150]), so no reviewer and no
     gate could tell what they were supposed to arrive at. Pixels cannot answer
     it either (the leader's own landing tick puts ink at the terminus), so the
     slide DECLARES the arithmetic instead: for every drafting leader, where it
     ends and where the feature it points at actually is. qa.py then checks the
     two agree. Opt-in by construction -- a slide with no leaders declares
     nothing -- but SKILL.md makes the declaration part of the slide contract
     for any leader, callout or detail-circle annotation.

       window.__akLeaders = [{ target: '2024 sliver dimension line',
                               at: [BX + 2, 838],       // the FEATURE's own coords
                               to: [BX + 2, 838],       // where the leader ends
                               from: [420, 948],        // where it meets its LABEL
                               label: 'ONE TICK PER DAY' }];  // that label, verbatim

     BOTH ENDS, ADDED 2026-08-14. The 2026-08-07 contract checked the TARGET end
     only, so a leader could land perfectly on its feature and run back into bare
     sheet at the other end, carrying no value at all. Run No.33 shipped three of
     them and the scorer found all three by reading, S01's leader off the Rhode
     Island ring, S07's dimension call printing none of the values its own type
     spec declared, and S08's stamp leader descending into nothing. Every machine
     gate passed the deck at zero fails. A leader is a sentence with two ends,
     a feature and the words about it, so the declaration now names both and
     qa.py checks that the label was really drawn and really sits where the
     leader arrives. The authoring is again the point, you can't write `label`
     without having written the label.
  */
  /* MAPS MUST BE GEOGRAPHICALLY CORRECT (owner, 2026-12-09). A map put Nikiski on
     the wrong shore of Cook Inlet. A slide that labels places declares them in
     window.__akMap = {projection, places: [{place, at: [x, y], label}]}, which
     AKGeo.place writes as it plots each place from assets/geo/ak-gazetteer.json
     (USGS GNIS) through the slide's own projection. qa.py hands both to
     scripts/geo_check.py: a place drawn away from its projected point, a place
     not in the gazetteer, or a place label printed on a slide that loaded
     geographic data without declaring it, FAILs. */
  out.map = null;
  out.geo_loaded = false;
  try {
    const m = window.__akMap;
    if (m && typeof m === "object") {
      out.map = JSON.parse(JSON.stringify({
        projection: m.projection || null,
        places: (Array.isArray(m.places) ? m.places : []).slice(0, 80) }));
    }
  } catch (e) {
    out.map = { projection: null, places: [], error: String(e).slice(0, 140) };
  }
  try {
    out.geo_loaded = typeof window.AKGeo !== "undefined" ||
      (performance.getEntriesByType("resource") || []).some(
        (r) => String(r.name).indexOf("/geo/") >= 0 && String(r.name).indexOf(".json") >= 0);
  } catch (e) {}

  out.leaders = [];
  try {
    const pt = (v) => Array.isArray(v) && v.length === 2 &&
      v.every((n) => typeof n === "number" && isFinite(n))
        ? [Math.round(v[0] * 10) / 10, Math.round(v[1] * 10) / 10] : null;
    for (const e of (Array.isArray(window.__akLeaders) ? window.__akLeaders : []).slice(0, 60)) {
      out.leaders.push({
        target: (e && typeof e.target === "string" && e.target.trim())
          ? e.target.trim().slice(0, 90) : null,
        to: pt(e && e.to),
        at: pt(e && e.at),
        from: pt(e && e.from),
        label: (e && typeof e.label === "string" && e.label.trim())
          ? e.label.trim().replace(/\\s+/g, " ").slice(0, 90) : null
      });
    }
  } catch (e) {}

  /* TEXT FITS (2026-08-12). AK.fitText records every call it was asked to make
     -- the declared {min, max, maxLines} and what the element actually rendered
     -- on window.__akFit. Collect it verbatim; qa.py grades it. A slide that
     never calls fitText reports an empty list and is never judged here. */
  out.fits = [];
  try {
    for (const f of (Array.isArray(window.__akFit) ? window.__akFit : []).slice(0, 200)) {
      out.fits.push(f);
    }
  } catch (e) {}

  /* SELF-ASSERTED MEASUREMENTS (2026-08-12). Run No.31's slide 05 printed an
     840px dimension that was exact to the pixel over a scene whose two masses
     were 266px apart, so the deck's one load-bearing measurement, twenty feet,
     was drawn as about six -- and every gate passed it, because every gate here
     judges legibility, collision, composition or a declared colour/depth
     relationship, and none of them can know what a printed number is supposed
     to mean. The same run printed two frame widths as typed constants that were
     wrong by 7 and 25 percent against the projections that actually drew the
     maps. Both are the same defect: a NUMBER IN TYPE and the GEOMETRY IT NAMES
     computed independently, in a slide where only one of them is measurable.

     The run also found the answer by accident. Slide 07 wrote its ISOTYPE count
     to window.__akMarkCount and console.error'd on a mismatch; that caught 189,
     then 196, before landing on an exact 200 -- but only because a human was
     reading the console, since a console.error is a WARN here. Generalise it and
     make it a FAIL:

       window.__akAssert = [{ what: "the 20 ft lock, printed as an 840px rule",
                              expect: 840,          // what the type/label claims
                              actual: 20 * FT_PX,   // what the drawing computed
                              tol: 2, unit: "px" }];

     Opt-in, same as the leader and encoding contracts, and the work it does is
     in the authoring: you cannot write `actual` without deriving it from the
     thing that actually drew, which is the step every one of these defects
     skipped. Pure arithmetic on two numbers the slide supplied, so it can never
     false-positive on art the machine does not understand. */
  /* A HOOK THAT IS A COUNT MUST SURVIVE BEING COUNTED (2026-08-25). Run No.40's
     cover printed 750 and drew 24 rows of 30, because row 0's centre sat 20px
     past the bottom edge of the canvas and never painted. Every machine gate
     passed the slide; a pixel critic counted the rows by hand. The 2026-08-12
     assertion contract could not see it either, since a slide that derives
     `actual` from its own loop bound gets 750 from arithmetic that never asks
     where the marks landed.

     So an assertion whose subject is a COUNT declares the marks themselves,
     and the frame does the counting:

       window.__akAssert = [{ what: "750 funded devices, one mark each",
                              expect: 750, points: pts, unit: "marks" }];

     `points` is the array of mark centres IN DESIGN PX that the drawing loop
     actually used (pass the same array to the drawing code; deriving both from
     one list is the whole point). `actual` becomes the number of those centres
     inside the frame, `tol` defaults to 0 because a count is exact, and any
     hand-written `actual` is ignored and reported so the author sees it. */
  /* ... AND COUNTED IN THE PICTURE, NOT ONLY IN THE ARRAY (2026-08-31). Run
     No.46's slide 03 declared eight proud leaves for the FCC's eight
     consecutive AI questions, drew eight, and SHIPPED SIX: the body copy's
     type reserve is applied as an evenodd clip, so the two leftmost leaves
     were never painted. The count above reported 8 of 8 the whole time,
     because "inside the frame" is arithmetic on the declared array and a
     clip erases ink without moving a coordinate. Every machine gate stayed
     green; a human found it by cropping the render and counting by eye.

     So the centres themselves are carried out to qa.py, which samples each
     one on the COMPOSITED png and asks whether a mark is still there. Only
     the centres are exported (the measuring lives in qa.py beside every other
     pixel instrument, on one implementation of _ink_spread rather than a
     second one written in JS), capped and evenly strided so a 750-mark
     census costs a bounded amount of report. */
  /* ... AND A COUNT THAT MEANS EXTENT SAYS SO (2026-09-04). Run No.50's slide
     08 lit 31 of 72 grid cells to stand for 31 sections of two townships whose
     LOCATION is not public, under a label reading EXTENT ONLY. NO BOUNDARY IS
     DRAWN. The build shuffled the 72 cells and took the first 31; they landed
     edge to edge in one township, so the frame drew a parcel with holes in it
     seventy pixels under that label. The count contract reported 31 of 31 and
     every gate was green, because the gate asked HOW MANY and the failure was
     about WHERE. Five pixel critics scored the slide 2.5.

       window.__akAssert = [{ what: "31 of 72 sections, extent only",
                              expect: 31, points: pts, dispersed: true,
                              unit: "marks" }];

     `dispersed: true` is the slide stating that these marks are a scatter
     standing for an extent rather than a drawn shape, and qa.py measures it on
     the same centres (marks_disperse). Opt-in, like everything else here: a
     rank, a row of tally marks and a bar are all legitimately contiguous and
     never carry the flag. */
  const MARK_PROBE_MAX = 240;
  out.asserts = [];
  out.clearances = [];   // {what, rect, canvas} from an assertion's `at`, below
  try {
    const num = (v) => (typeof v === "number" && isFinite(v)) ? v : null;
    for (const a of (Array.isArray(window.__akAssert) ? window.__akAssert : []).slice(0, 60)) {
      const rec = {
        what: (a && typeof a.what === "string" && a.what.trim())
          ? a.what.trim().slice(0, 90) : null,
        expect: num(a && a.expect),
        actual: num(a && a.actual),
        tol: num(a && a.tol),
        unit: (a && typeof a.unit === "string") ? a.unit.trim().slice(0, 16) : "",
        /* A COUNT THAT CLAIMS EXTENT DECLARES IT (2026-09-04). `dispersed:true`
           on a `points` assertion says the marks are a SCATTER standing for an
           extent, not a drawn shape, and qa.py measures that off the same
           centres. See marks_disperse() there for why counting cannot see it. */
        dispersed: !!(a && a.dispersed === true)
      };
      /* A MARK'S SIZE IS NOT ITS VISIBILITY (2026-09-05). Run No.51's slide 09
         asserted the radius of the deck's one filled gold seal -- the ninth
         state of a motif tracked through eight plates -- derived it correctly
         from the deck constant, and passed. The seal was drawn at a coordinate
         that fell inside an opaque mono knockout, so it never reached the page,
         and the assertion could not have noticed: it was arithmetic about how
         BIG the mark is and the defect was about WHERE it is. A pixel critic
         found it on the third build round.

           window.__akAssert = [{ what: "the inked gauge at 0.74x",
                                  expect: GR_EXPECT, actual: GR, tol: 0.01,
                                  unit: "px", at: [880, 960], r: 13 }];

         `at` is the mark's centre in design px and `r` its radius (default 12).
         The pair is turned into exactly the record __akMotifs produces, so the
         same two calibrated instruments run on it -- the elementsFromPoint
         census that names what stands on the spot, and the canvas-versus-page
         ink ratio -- with no second implementation and no new threshold. Opt-in
         like every contract here: give it to anything whose whole job is to be
         seen. */
      const at = (a && Array.isArray(a.at) && a.at.length === 2 &&
                  isFinite(+a.at[0]) && isFinite(+a.at[1])) ? [+a.at[0], +a.at[1]] : null;
      if (at) {
        rec.at = [Math.round(at[0] * 10) / 10, Math.round(at[1] * 10) / 10];
        const rr = Math.max(2, Math.min(200, num(a && a.r) || 12));
        out.clearances.push({
          what: rec.what || "an assertion with no `what`",
          rect: [at[0] - rr, at[1] - rr, 2 * rr, 2 * rr],
          canvas: (a && typeof a.canvas === "string") ? a.canvas : null
        });
      }
      const pts = (a && Array.isArray(a.points)) ? a.points.slice(0, 20000) : null;
      if (pts) {
        let inside = 0, n = 0, bad = 0;
        const xy = [];
        for (const p of pts) {
          const x = Array.isArray(p) ? +p[0] : (p && typeof p === "object" ? +p.x : NaN);
          const y = Array.isArray(p) ? +p[1] : (p && typeof p === "object" ? +p.y : NaN);
          if (!isFinite(x) || !isFinite(y)) { bad++; continue; }
          n++;
          if (x >= 0 && x <= W && y >= 0 && y <= H) {
            inside++;
            xy.push([Math.round(x * 10) / 10, Math.round(y * 10) / 10]);
          }
        }
        rec.points_n = n;
        rec.points_bad = bad;
        rec.offframe = n - inside;
        rec.actual_declared = rec.actual;
        rec.actual = inside;
        if (rec.tol === null) rec.tol = 0;
        /* the centres qa.py will probe: every one when there are few, and an
           even stride through them when there are many, so the sample stays
           spread over the whole field rather than over its first corner. */
        if (xy.length <= MARK_PROBE_MAX) {
          rec.points_xy = xy;
          rec.points_xy_stride = 1;
        } else {
          const step = Math.ceil(xy.length / MARK_PROBE_MAX);
          const s = [];
          for (let i = 0; i < xy.length; i += step) s.push(xy[i]);
          rec.points_xy = s;
          rec.points_xy_stride = step;
        }
      }
      out.asserts.push(rec);
    }
  } catch (e) {}

  /* DOM PAINTS OVER CANVAS (2026-08-25). Run No.40 lost THREE declared motifs
     across three slides and every machine gate stayed green on all three: the
     continuity cell was drawn correctly on slide 07 and then covered by a
     `.lane` plate, drawn on slide 03 and covered by a `.guard` plate, and on
     slide 06 painted out by the channel's own void fill on the very next
     drawing operation. Each time the CODE was right and the PICTURE was empty,
     and twice a repair note claimed the element was visible when nothing was
     on the slide at all. qa.py's "text under an opaque plate" and "label
     crossed by art" checks both look at TEXT; nothing looked at declared ART
     that a plate had buried.

     A slide names a drawn feature and the rect it occupies:

       window.__akMotifs = [{ what: "cell 0016, the continuity stencil",
                              rect: [812, 214, 96, 96] }];   // design px
                              // optional: canvas: "canvas.plate"

     What is recorded here is the evidence, not the verdict. For each motif:
       - `grid`, a small RGB grid read back OUT OF THE CANVAS ITSELF at that
         rect (the ink the slide's own drawing code actually left behind), and
       - `visible_frac` / `blocker`, an elementsFromPoint census of the same
         rect naming the topmost opaque DOM element standing on it.
     qa.py samples the SAME rect out of the composited PNG and compares: ink in
     the canvas and none on the page is a burial, and no ink in the canvas at
     all is a motif that was painted out or never drawn. The comparison is a
     RATIO between two measurements of one slide, so it needs no absolute ink
     threshold and no knowledge of what the motif depicts.

     LIMIT: the canvas readback is mapped through the element's bounding box,
     so a CSS-ROTATED canvas reports the wrong region (the axis-aligned bbox).
     Declare `canvas` explicitly or leave the motif undeclared in that case;
     the DOM census and the PNG side stay valid either way. */
  out.motifs = [];
  try {
    const MOTIF_CELL = 2;      // design px per grid cell, before clamping
    const MOTIF_GRID_MAX = 30; // cells per side (bounds the report size)
    const decl = (Array.isArray(window.__akMotifs) ? window.__akMotifs : []).slice(0, 8);
    const label = (el) => {
      if (!el || !el.tagName) return null;
      const t = el.tagName.toLowerCase();
      const id = el.id ? "#" + el.id : "";
      const cl = (typeof el.className === "string" && el.className.trim())
        ? "." + el.className.trim().split(/\\s+/)[0] : "";
      return (t + id + cl).slice(0, 60);
    };
    /* ONE INSTRUMENT, TWO DECLARATIONS (2026-09-05). The evidence below is
       gathered identically for a __akMotifs rect and for the box an
       assertion's `at` names, so the clearance contract added that day reuses
       this census and this readback rather than growing a second copy. */
    const motifEvidence = (m) => {
      const r = (m && Array.isArray(m.rect) && m.rect.length === 4 &&
                 m.rect.every((n) => typeof n === "number" && isFinite(n)))
        ? m.rect.map(Number) : null;
      const e = {
        what: (m && typeof m.what === "string" && m.what.trim())
          ? m.what.trim().slice(0, 90) : null,
        rect: r ? r.map(Math.round) : null,
        canvas: null, grid: null, gw: 0, gh: 0,
        visible_frac: null, blocker: null
      };
      if (!e.what || !r || r[2] < 3 || r[3] < 3) {
        e.error = "a motif declares {what, rect:[x,y,w,h]} in design px, w/h >= 3";
        return e;
      }
      const [mx, my, mw, mh] = r;
      /* the canvas the motif was drawn on: an explicit selector, else the
         LAST canvas in document order whose box contains the rect (last =
         painted on top of its siblings) */
      let cv = null;
      if (m.canvas && typeof m.canvas === "string") {
        cv = document.querySelector(m.canvas);
      } else {
        for (const c of document.querySelectorAll("canvas")) {
          const b2 = c.getBoundingClientRect();
          if (b2.width < 8 || b2.height < 8) continue;
          if (mx >= b2.x - 1 && my >= b2.y - 1 &&
              mx + mw <= b2.x + b2.width + 1 && my + mh <= b2.y + b2.height + 1) cv = c;
        }
      }
      /* THE DOM CENSUS: what stands on this rect, and how much of it */
      let hit = 0, n = 0;
      const blockers = {};
      const cols = Math.max(3, Math.min(16, Math.round(mw / 6)));
      const rows = Math.max(3, Math.min(16, Math.round(mh / 6)));
      for (let i = 0; i < cols; i++) {
        for (let j = 0; j < rows; j++) {
          const px = mx + (mw * (i + 0.5)) / cols;
          const py = my + (mh * (j + 0.5)) / rows;
          if (px < 0 || px > W || py < 0 || py > H) continue;
          n++;
          let blocked = null;
          for (const el of document.elementsFromPoint(px, py)) {
            if (cv && el === cv) break;
            const tag = el.tagName.toLowerCase();
            if (!cv && (tag === "canvas" || tag === "svg")) break;
            if (tag === "body" || tag === "html") break;
            if (el.namespaceURI === "http://www.w3.org/2000/svg") {
              const f = (el.getAttribute("fill") || "").trim();
              const mm0 = f.match(/rgba?\\(([^)]+)\\)/);
              const al = mm0 ? (parseFloat(mm0[1].split(",")[3]) || 1)
                             : (f && f !== "none" ? 1 : 0);
              if (al >= 0.5 && tag === "rect") { blocked = el; break; }
              continue;
            }
            const cs3 = getComputedStyle(el);
            const mm = (cs3.backgroundColor || "").match(/rgba?\\(([^)]+)\\)/);
            const a2 = mm ? (parseFloat(mm[1].split(",")[3]) || 1) : 0;
            if (a2 >= 0.5 && parseFloat(cs3.opacity || "1") >= 0.5) { blocked = el; break; }
          }
          if (blocked) {
            const k = label(blocked) || "?";
            blockers[k] = (blockers[k] || 0) + 1;
          } else hit++;
        }
      }
      if (n) {
        e.visible_frac = Math.round((hit / n) * 100) / 100;
        let best = null;
        for (const k in blockers) if (!best || blockers[k] > blockers[best]) best = k;
        e.blocker = best;
      }
      /* THE CANVAS READBACK: the ink the drawing code actually left */
      if (cv) {
        e.canvas = label(cv);
        try {
          const b3 = cv.getBoundingClientRect();
          const kx = cv.width / Math.max(1, b3.width), ky = cv.height / Math.max(1, b3.height);
          const sx = (mx - b3.x) * kx, sy = (my - b3.y) * ky;
          const sw = mw * kx, sh = mh * ky;
          const gw = Math.max(3, Math.min(MOTIF_GRID_MAX, Math.round(mw / MOTIF_CELL)));
          const gh = Math.max(3, Math.min(MOTIF_GRID_MAX, Math.round(mh / MOTIF_CELL)));
          const t = document.createElement("canvas");
          t.width = gw; t.height = gh;
          const tc = t.getContext("2d", { willReadFrequently: true });
          tc.imageSmoothingEnabled = true;
          tc.drawImage(cv, sx, sy, sw, sh, 0, 0, gw, gh);
          const px2 = tc.getImageData(0, 0, gw, gh).data;
          const g = [];
          for (let i = 0; i < px2.length; i += 4) g.push(px2[i], px2[i + 1], px2[i + 2]);
          e.grid = g; e.gw = gw; e.gh = gh;
        } catch (e2) {
          e.error = "canvas readback failed (" + String(e2).slice(0, 60) + ")";
        }
      }
      return e;
    };
    for (const m of decl) out.motifs.push(motifEvidence(m));
    /* the clearance contract: an assertion that named where its subject is */
    for (const c of out.clearances.slice(0, 12)) {
      const e = motifEvidence(c);
      e.from_assert = true;
      out.motifs.push(e);
    }
  } catch (e) {
    out.motifs.push({ error: String(e).slice(0, 140) });
  }
  /* Circular ramps poured into ellipses, collected by GRADIENT_CLIP_HOOK_JS
     while the slide drew. qa.py grades them. */
  out.gradient_clips = (Array.isArray(window.__akGradientClip)
                        ? window.__akGradientClip : []).slice(0, 40);
  /* Radial ramps with a filled middle, from the same hook. */
  out.flat_cores = (Array.isArray(window.__akFlatCore)
                    ? window.__akFlatCore : []).slice(0, 24);
  /* Additive radial ramps, i.e. painted lights, in design px. Same hook.
     A MEASUREMENT and not a complaint: qa.py asks the one question about them
     that needs no taste, whether one is sitting on a declared contact shadow. */
  out.add_glows = (Array.isArray(window.__akAddGlow)
                   ? window.__akAddGlow : []).slice(0, 24);
  /* Additive canvas layers whose painted light stops on a straight line, in
     design px, with what the hook could not measure or place. LIT_EDGE_HOOK_JS
     holds the measurement; qa.py confirms each line in the shipped render. */
  out.lit_edges = []; out.lit_edges_capped = 0; out.lit_edges_unplaced = 0;
  out.lit_edges_readback = 0;
  try {
    if (window.__akLitCollect) {
      const le = window.__akLitCollect();
      out.lit_edges = le.edges; out.lit_edges_capped = le.capped;
      out.lit_edges_unplaced = le.unplaced; out.lit_edges_readback = le.readback;
    } else out.lit_edges_readback = -1;       /* the hook never installed */
  } catch (e) { out.lit_edges_readback = -1; }
  /* Full-frame paths thrown away unpainted, and every even-odd clip/fill with
     its subpath census, from CLIP_RULE_HOOK_JS. qa.py holds the verdicts. */
  out.path_discards = (Array.isArray(window.__akPathDiscard)
                       ? window.__akPathDiscard : []).slice(0, 12);
  out.discard_count = window.__akDiscardCount || 0;
  out.evenodd_ops = (Array.isArray(window.__akEvenOdd)
                     ? window.__akEvenOdd : []).slice(0, 24);
  /* Per-pixel layers drawn magnified, from UPSCALE_HOOK_JS. qa.py judges. */
  out.upscaled_layers = (Array.isArray(window.__akUpscale)
                         ? window.__akUpscale : []).slice(0, 24);
  return out;
}
"""



def canvas_cover_probe(page, width, height, nodes):
    """TEXT UNDER CANVAS INK, by pixel truth (2026-10-16, PR #438). Every
    recorded text element (tagged data-akt-idx in the page) is recoloured pure
    magenta and then pure green, once with the canvases shown and once with
    them hidden. Whatever lies UNDER the text is identical in both colours and
    cancels; only what paints ABOVE it shrinks the difference. So, per line box,
    a glyph pixel's coverage is 1 - diff(shown) / diff(hidden): exact for any
    opacity, blend mode, mask, filter, object-fit or pointer-events, with no
    CSS modelled. A pixel at 90 percent or more covered counts as covered.
    Fills node["canvas_over"] in the schema qa.py reads (CANVAS_OVER_*)."""
    try:
        if not page.evaluate("() => document.querySelectorAll('canvas').length"):
            return
        import io
        import numpy as np
        from PIL import Image
    except Exception:
        return
    clip = {"x": 0, "y": 0, "width": width, "height": height}

    def shot():
        return np.asarray(Image.open(io.BytesIO(page.screenshot(clip=clip, type="png"))).convert("RGB")).astype(np.int16)

    # The probe styles go on INLINE with !important, saved and restored, so no author rule (an inline
    # !important colour included) can outrank them. BLENDING IS NEVER TOUCHED: a blend mode changes paint
    # order (it makes a stacking context) and makes a colour difference stop meaning coverage, so text that
    # blends, sits under a blending ancestor, or overlaps a blending canvas is reported UNVERIFIED instead
    # of measured (Codex, PR #438, rounds 12 to 16).
    BLENDED = """() => {
      // blending OR a filter on the text's branch, up to and including <html>: both make stacking contexts
      // and reshape colour, so the probe never restyles them and the text abstains (Codex, PR #438)
      const blends = (el) => { for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
        const cs = getComputedStyle(p), b = cs.mixBlendMode; if (b && b !== 'normal') return true;
        // a backdrop filter reshapes whatever lies beneath it, the text included (Codex, PR #438)
        const bf = cs.backdropFilter || cs.webkitBackdropFilter; if (bf && bf !== 'none') return true;
        if (el.tagName !== 'CANVAS' && cs.filter && cs.filter !== 'none') return true; } return false; };
      const hit = (c, r) => c.left < r.right && c.right > r.left && c.top < r.bottom && c.bottom > r.top;
      // a canvas paints only when it is visible, displayed and not faded to nothing anywhere up its chain
      const paints = (c) => { const cs = getComputedStyle(c); if (cs.visibility === 'hidden' || cs.display === 'none') return false;
        let op = 1; for (let p = c; p && p.nodeType === 1; p = p.parentElement) { const s = getComputedStyle(p); if (s.display === 'none') return false; op *= parseFloat(s.opacity); }
        return op > 0.01; };
      const shownCv = [...document.querySelectorAll('canvas')].filter(paints);
      const all = shownCv.map(c => c.getBoundingClientRect()), bc = shownCv.filter(blends).map(c => c.getBoundingClientRect());
      const out = [], shared = [];
      // the blending or filtering element on the text's branch; when it also holds an overlapping canvas
      // (an <html> filter holds everything) it reshapes the canvas too, and the shown/hidden difference
      // can't say whether that canvas paints (Codex, PR #438)
      const fx = (el) => { const a = []; for (let p = el; p && p.nodeType === 1; p = p.parentElement) {
        const cs = getComputedStyle(p), bf = cs.backdropFilter || cs.webkitBackdropFilter;
        if ((cs.mixBlendMode && cs.mixBlendMode !== 'normal') || (cs.filter && cs.filter !== 'none') || (bf && bf !== 'none')) a.push(p); } return a; };
      for (const t of document.querySelectorAll('[data-akt-idx]')) {
        const r = t.getBoundingClientRect();
        // abstain only where a canvas actually shares pixels with the text (Codex, PR #438)
        let bad = blends(t) && all.some(c => hit(c, r));
        if (!bad) bad = bc.some(c => hit(c, r));
        if (bad) out.push(+t.getAttribute('data-akt-idx'));
        if (bad && fx(t).some(a => shownCv.some(c => a.contains(c) && hit(c.getBoundingClientRect(), r))))
          shared.push(+t.getAttribute('data-akt-idx'));
      }
      return {out, shared, rects: all.map(c => [c.left, c.top, c.right, c.bottom])}; }"""
    try:
        _b = page.evaluate(BLENDED) or {}
        blended, cv_rects = set(_b.get("out") or []), _b.get("rects") or []
        fx_shared = set(_b.get("shared") or [])
    except Exception:
        blended, cv_rects, fx_shared = set(), [], set()
    SET = """(a) => { const [c, hide] = a;
      const keep = (el) => { if (!el.hasAttribute('data-akt-style')) el.setAttribute('data-akt-style', el.getAttribute('style') === null ? '\\u0000' : el.getAttribute('style')); };
      for (const el of document.querySelectorAll('[data-akt-idx], [data-akt-idx] *')) {
        if (el.tagName === 'CANVAS') continue;
        keep(el); const st = el.style;
        st.setProperty('color', c, 'important'); st.setProperty('-webkit-text-fill-color', c, 'important');
        st.setProperty('text-shadow', 'none', 'important'); st.setProperty('-webkit-text-stroke', '0', 'important');

        if (el.tagName === 'text' || el.tagName === 'tspan') { st.setProperty('fill', c, 'important'); st.setProperty('stroke', 'none', 'important'); }
      }
      if (hide) for (const cv of document.querySelectorAll('canvas')) { keep(cv); cv.style.setProperty('visibility', 'hidden', 'important'); }
      return true; }"""
    RESTORE = """() => { for (const el of document.querySelectorAll('[data-akt-style]')) {
        const v = el.getAttribute('data-akt-style'); el.removeAttribute('data-akt-style');
        if (v === '\\u0000') el.removeAttribute('style'); else el.setAttribute('style', v); } return true; }"""
    imgs = []
    try:
        for c, hide in (("#FF00FF", False), ("#00FF00", False), ("#FF00FF", True), ("#00FF00", True)):
            page.evaluate(SET, [c, hide])
            page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
            imgs.append(shot())
    finally:
        page.evaluate(RESTORE)
    d_shown = np.abs(imgs[0] - imgs[1]).max(axis=2)
    d_hidden = np.abs(imgs[2] - imgs[3]).max(axis=2)
    k = d_shown.shape[1] / float(width)
    H, W = d_shown.shape
    # does a canvas actually PAINT in a box? pixel truth again: the shown and hidden shots of one colour differ
    # there (Codex, PR #438: a full-frame transparent canvas paints nothing over a header)
    # both probe colours: a canvas that paints the very colour of one probe hides from that pair alone (Codex, PR #438)
    d_canvas = np.maximum(np.abs(imgs[0] - imgs[2]).max(axis=2), np.abs(imgs[1] - imgs[3]).max(axis=2))

    def canvas_paints(ln):
        x0, y0 = max(0, int(ln[0] * k)), max(0, int(ln[1] * k))
        x1, y1 = min(W, int((ln[0] + ln[2]) * k) + 1), min(H, int((ln[1] + ln[3]) * k) + 1)
        return x1 > x0 and y1 > y0 and int((d_canvas[y0:y1, x0:x1] > 8).sum()) >= 6

    for i, tn in enumerate(nodes or []):
        if i in blended:
            # a blend or filter that also reshapes the canvas can hide its ink from the pixel test, so there
            # the canvas's own box decides (Codex, PR #438)
            def under_cv(ln):
                return (canvas_paints(ln) or (i in fx_shared and any(
                    c[0] < ln[0] + ln[2] and c[2] > ln[0] and c[1] < ln[1] + ln[3] and c[3] > ln[1] for c in cv_rects)))
            nl = sum(1 for ln in (tn.get("lines") or []) if ln and ln[2] >= 8 and ln[3] >= 8 and under_cv(ln))
            if nl:
                tn["canvas_over"] = {"frac": 0.0, "worst_line": 0.0, "unverified": nl, "points": nl,
                                     "worst_unverified_line": 1.0, "by": "blended canvas or text", "z": ""}
            continue
        tot = cov = unver = 0
        worst = worst_unv = 0.0
        for ln in (tn.get("lines") or []):
            if not ln or ln[2] < 2 or ln[3] < 2:
                continue
            x0, y0 = max(0, int(ln[0] * k)), max(0, int(ln[1] * k))
            x1, y1 = min(W, int((ln[0] + ln[2]) * k) + 1), min(H, int((ln[1] + ln[3]) * k) + 1)
            if x1 <= x0 or y1 <= y0:
                continue
            dh, ds = d_hidden[y0:y1, x0:x1], d_shown[y0:y1, x0:x1]
            m = dh >= 24                       # this element's own glyph pixels, canvases hidden; low so faint (down to about 10 percent opacity) marks still count (Codex, PR #438)
            n = int(m.sum())
            if n < 6:
                # a line the probe could not recolour (ink under
                # about 10 percent) is UNVERIFIED, never silently clean (Codex, PR #438)
                # ...and only where a painting canvas actually overlaps the line (Codex, PR #438)
                if ln[2] >= 8 and ln[3] >= 8 and canvas_paints(ln):
                    unver += 1
                    worst_unv = 1.0
                continue
            c = int(((ds[m] / dh[m]) < 0.1).sum())
            tot += n
            cov += c
            worst = max(worst, c / n)
        if (tot and cov) or unver:
            tn["canvas_over"] = {"frac": round(cov / tot, 3) if tot else 0.0, "worst_line": round(worst, 3),
                                 "unverified": unver, "points": max(tot, 1), "worst_unverified_line": worst_unv,
                                 "by": "canvas", "z": ""}


def _can_read_disk(browser):
    """Can this browser fetch() a committed asset over file://?

    The one capability the slide contract depends on and the one a headless
    shell silently lacks. Returns (ok, why). Any error at all is a "no": the
    point is to prefer a browser that demonstrably works, and a probe that
    cannot answer has not demonstrated anything.
    """
    target = REPO_ROOT / "assets" / "geo" / "alaska-state.geo.json"
    if not target.exists():
        cands = sorted((REPO_ROOT / "assets" / "geo").glob("*.json"))
        if not cands:
            return True, "no committed geodata to probe with"
        target = cands[0]
    page = None
    tmp = None
    try:
        tmp = Path(tempfile.mkdtemp(prefix="ak-fileprobe-"))
        probe = tmp / "probe.html"
        probe.write_text(
            "<!doctype html><meta charset=utf-8><script>window.__akProbe="
            "fetch(%r).then(r=>r.ok?'ok':'http '+r.status)"
            ".catch(e=>'fetch blocked: '+e.message);</script>" % target.as_uri())
        page = browser.new_page()
        page.goto(probe.as_uri(), wait_until="load", timeout=15000)
        verdict = page.evaluate("() => window.__akProbe")
        return (verdict == "ok"), str(verdict)
    except Exception as e:
        return False, "%s: %s" % (type(e).__name__, str(e)[:120])
    finally:
        try:
            if page is not None:
                page.close()
        except Exception:
            pass
        if tmp is not None:
            shutil.rmtree(tmp, ignore_errors=True)


def launch_chromium(p):
    """Launch chromium, preferring the FULL browser over the headless shell.

    THE FULL BINARY FIRST, AND THE ORDER IS THE WHOLE FIX (2026-08-27).
    Playwright's default channel is `chrome-headless-shell`, and a recent shell
    (151.0.7922.34, pulled into this container as chromium_headless_shell-1234)
    refuses `fetch()` of a `file://` URL even with
    `--allow-file-access-from-files`, which the full Chromium still honours.
    Measured side by side on the same machine, same flags, same target file:
    full chromium returned the 29 borough features, the shell returned
    "Failed to fetch".

    That single difference silently breaks every slide that reads committed
    geodata, which is the house's own signature move: the SKILL contract
    documents `fetch("@@ASSETS@@/geo/alaska-state.geo.json")` as the way to get
    a map onto a slide, and examples/demo-deck/slide-02 does exactly that. On
    run No.42 the demo deck itself failed to render for this reason, so the
    reference deck the engine ships as its own proof was broken by a browser
    upgrade nothing in the repo asked for.

    The old code tried the default first and only fell back on a launch
    EXCEPTION, so a shell that launches perfectly well and then quietly cannot
    read the disk was never reached by the fallback. Preferring the full binary
    costs nothing when both are present and keeps working when only one is.

    THE ORDER IS NOT ENOUGH ON ITS OWN; PROBE THE CAPABILITY (2026-09-02).
    Playwright 1.57 stopped shipping Chromium and now manages Chrome for
    Testing, headed as `chrome` and headless as `chrome-headless-shell`
    (playwright.dev/docs/release-notes). Two things follow for this repo. The
    binary layout changes, so a glob written for `chromium-*/chrome-linux` can
    stop matching after a container refresh; and when it stops matching, the
    fallback below hands back whatever the default channel is, which since 1.57
    is the shell -- the exact binary that cannot read the disk. That failure is
    SILENT: the browser launches, the page loads, every gate is green, and only
    the geodata is missing.

    Measured on this machine, same flags, same target, 2026-09-02:
      chromium-1194 141.0.7390.37 chrome-linux/chrome         -> fetch OK
      chromium_headless_shell-1194 141.0.7390.37 headless_shell -> Failed to fetch

    So a candidate is not accepted because it launched. It is accepted because
    it launched AND fetched a real committed asset over file://. One extra page
    load per render invocation, roughly 200 ms, once. If NOTHING passes the
    probe the first launchable browser is used anyway with a loud warning,
    because a deck missing one map still beats no deck at all; the run is told
    what it is getting either way.
    """
    pats = ["/opt/pw-browsers/chromium-*/chrome-linux/chrome",
            # the chromium-1243 layout (2026-10-23): reached before only
            # through the /opt/pw-browsers/chromium symlink below
            "/opt/pw-browsers/chromium-*/chrome-linux64/chrome",
            # Chrome for Testing layouts, for after the 1.57 rename lands here
            "/opt/pw-browsers/chrome-*/chrome-linux64/chrome",
            "/opt/pw-browsers/chrome-*/chrome-linux/chrome"]
    candidates = []
    for pat in pats:
        candidates += sorted(glob.glob(pat))
    candidates += ["/opt/pw-browsers/chromium/chrome-linux/chrome", "/opt/pw-browsers/chromium"]
    fallback = None
    for c in candidates:
        if not Path(c).exists():
            continue
        try:
            b = p.chromium.launch(executable_path=c, args=CHROMIUM_ARGS)
        except Exception:
            continue
        ok, why = _can_read_disk(b)
        if ok:
            return b
        if fallback is None:
            fallback = (b, c, why)
        else:
            b.close()
    if fallback is not None:
        b, c, why = fallback
        print("WARN: %s launches but cannot fetch() a file:// asset (%s). Slides "
              "that read committed geodata will render without their maps. Using "
              "it anyway because a deck beats no deck; if a map is missing, this "
              "is why." % (c, why), file=sys.stderr)
        return b
    try:
        b = p.chromium.launch(args=CHROMIUM_ARGS)
    except Exception as exc:
        raise RuntimeError(
            "No launchable Chromium found (tried /opt/pw-browsers then the "
            "playwright default)") from exc
    ok, why = _can_read_disk(b)
    if not ok:
        print("WARN: the playwright default channel cannot fetch() a file:// "
              "asset (%s), which is what chrome-headless-shell does. Slides that "
              "read committed geodata will render without their maps." % why,
              file=sys.stderr)
    return b


# --- DETERMINISM SOURCE SCAN (2026-08-01) -----------------------------------
# SKILL.md's slide contract says "seed all noise (AK.reseed / AK.rng), derive
# the seed from the run date, same inputs must reproduce the same pixels", and
# nothing enforced it. On 2026-08-01 a stipple field shipped through five
# render rounds on Math.random() and was caught by a human running grep, on a
# deck whose subject was a public RECORD. An unseeded field cannot be
# re-rendered: a repair pass on slide 9 silently repaints every dot, so a pixel
# critic's note about one label stops describing the file it was written
# against, and the shipped PNG can never be reproduced from the committed HTML.
#
# The scan reads the slide SOURCE (this is a source-level contract, and the
# defect is invisible in a single screenshot), and only inside INLINE <script>
# blocks: vendored libraries under assets/js are loaded by src= and are not
# read, and a deck that PRINTS the string "Math.random" as body copy is DOM
# text, not script, so it never trips. Comments and their contents are stripped
# before matching.
#   HARD (qa.py FAIL): unseeded randomness. There is no legitimate use of it in
#     a slide; AK.rng(seed) is the drop-in replacement and takes one argument.
#   SOFT (qa.py WARN): clock reads. Usually a timing log, occasionally an
#     animation phase that does feed pixels; the author decides, the machine
#     just refuses to let it pass unseen.
NONDET_HARD = [
    ("Math.random()", re.compile(r"\bMath\s*\.\s*random\s*\(")),
    ("crypto.getRandomValues()", re.compile(r"\bcrypto\s*\.\s*getRandomValues\s*\(")),
    ("crypto.randomUUID()", re.compile(r"\bcrypto\s*\.\s*randomUUID\s*\(")),
]
NONDET_SOFT = [
    ("Date.now()", re.compile(r"\bDate\s*\.\s*now\s*\(")),
    ("new Date()", re.compile(r"\bnew\s+Date\s*\(\s*\)")),
    ("performance.now()", re.compile(r"\bperformance\s*\.\s*now\s*\(")),
]
SCRIPT_RE = re.compile(r"<script\b([^>]*)>(.*?)</script\s*>", re.S | re.I)
JS_TYPE_OK = ("", "text/javascript", "application/javascript", "module")


def _strip_js_comments(js: str) -> str:
    """Blank out // and /* */ comments, preserving length so offsets survive."""
    out = list(js)
    i, n = 0, len(js)
    while i < n:
        two = js[i:i + 2]
        if two == "//":
            j = js.find("\n", i)
            j = n if j < 0 else j
            for k in range(i, j):
                out[k] = " "
            i = j
        elif two == "/*":
            j = js.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k in range(i, j):
                if js[k] != "\n":
                    out[k] = " "
            i = j
        else:
            i += 1
    return "".join(out)


def scan_nondeterminism(html: str, name: str) -> list:
    """Report unseeded-randomness / clock reads in a slide's inline scripts."""
    hits = []
    for m in SCRIPT_RE.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I):
            continue                      # external file: vendored, not ours
        tm = re.search(r"""\btype\s*=\s*["']?([^"'\s>]*)""", attrs, re.I)
        if tm and tm.group(1).strip().lower() not in JS_TYPE_OK:
            continue                      # text/template, application/json, ...
        body_start = m.start(2)
        clean = _strip_js_comments(body)
        for tier, table in (("hard", NONDET_HARD), ("soft", NONDET_SOFT)):
            for api, rx in table:
                for hit in rx.finditer(clean):
                    off = body_start + hit.start()
                    line = html.count("\n", 0, off) + 1
                    src_line = html.splitlines()[line - 1].strip()
                    hits.append({"tier": tier, "api": api, "line": line,
                                 "snippet": src_line[:120]})
    hits.sort(key=lambda h: (h["line"], h["api"]))
    if hits:
        print(f"    [determinism] {name}: "
              + ", ".join(f"{h['api']} line {h['line']}" for h in hits))
    return hits


# --- A PROJECTION FITTED TO A COLLAPSED BOX (2026-08-30) --------------------
# d3's fitExtent/fitSize PRESERVE ASPECT: they fit the SMALLER of the two
# dimensions and centre on the other. So fitting to a box one pixel tall does
# not produce a full-width band, it produces a one-pixel-tall picture, and the
# call succeeds silently. On run No.45 slide 08 declared a full-width grazing
# seam with .fitExtent([[110,0],[980,1]], mainland) and rendered a 27px sliver.
# It cost a hard fail and a whole review round, and nothing in the machine could
# see it: the render is not blank, the projection is valid, and the defect only
# exists relative to an intent that lives in the dossier.
#
# A literal box with a dimension under 8px is never what anyone meant -- there
# is no map, chart or inset that small -- so this is decidable from the source
# alone, with no threshold on taste. Only fully LITERAL boxes are read, so a box
# built from variables is not guessed at; that trades false negatives for the
# certainty that a hit is real. AKGeo.fitAxis() is the supported way to say
# "span this axis exactly and let the other fall where it falls", which is what
# a one-axis projection actually wants.
COLLAPSE_MIN = 8.0
_NUM = r"(-?\d+(?:\.\d+)?)"
FIT_EXTENT_RE = re.compile(
    r"\bfitExtent\s*\(\s*\[\s*\[\s*" + _NUM + r"\s*,\s*" + _NUM +
    r"\s*\]\s*,\s*\[\s*" + _NUM + r"\s*,\s*" + _NUM + r"\s*\]\s*\]")
FIT_SIZE_RE = re.compile(
    r"\bfitSize\s*\(\s*\[\s*" + _NUM + r"\s*,\s*" + _NUM + r"\s*\]")


def scan_collapsed_fit(html: str, name: str) -> list:
    """Report projections fitted to a box with a degenerate dimension."""
    hits = []
    for m in SCRIPT_RE.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I):
            continue
        tm = re.search(r"""\btype\s*=\s*["']?([^"'\s>]*)""", attrs, re.I)
        if tm and tm.group(1).strip().lower() not in JS_TYPE_OK:
            continue
        body_start = m.start(2)
        clean = _strip_js_comments(body)
        for api, rx in (("fitExtent", FIT_EXTENT_RE), ("fitSize", FIT_SIZE_RE)):
            for hit in rx.finditer(clean):
                g = [float(v) for v in hit.groups()]
                w, h = (abs(g[2] - g[0]), abs(g[3] - g[1])) if len(g) == 4 else (abs(g[0]), abs(g[1]))
                if min(w, h) >= COLLAPSE_MIN:
                    continue
                off = body_start + hit.start()
                line = html.count("\n", 0, off) + 1
                hits.append({"api": api, "line": line, "w": round(w, 1),
                             "h": round(h, 1), "axis": "height" if h < w else "width",
                             "snippet": html.splitlines()[line - 1].strip()[:120]})
    hits.sort(key=lambda h: h["line"])
    if hits:
        print(f"    [projection] {name}: "
              + ", ".join(f"{h['api']} box {h['w']}x{h['h']} line {h['line']}" for h in hits))
    return hits


# --- AN ASSERTION THAT CANNOT FAIL (2026-09-01) -----------------------------
# The 2026-08-12 __akAssert contract exists so a number printed in type and the
# geometry it names are compared by the machine instead of by eye, and its whole
# value is in the AUTHORING: "you cannot write `actual` without deriving it from
# the thing that actually drew". Nothing enforced that half. Run No.47's slide 08
# printed that two stamped tags carry the same seven struck rows, built the two
# tags SEPARATELY in 3D, shipped nine rows on one and eight on the other at
# different insets, and declared
#
#     window.__akAssert=[{what:"both tags carry the same seven struck rows",
#                         expect:7, actual:7, tol:0, unit:"rows"}];
#
# which passes for any picture whatsoever. The same run's slide 05 wrote
# `expect:+sidePx.toFixed(2), actual:+sidePx.toFixed(2)`, the same variable on
# both sides. Both read as green in render_report and in machine_qa; a pixel
# critic found the tags by reading the source beside the render.
#
# Two shapes, both decidable from the source with no threshold and no taste:
#   - `actual` is textually IDENTICAL to `expect` (same literal, same variable,
#     same call). x == x is not a measurement.
#   - `actual` is a bare numeric literal. A literal was typed by the author, so
#     it cannot have come from the drawing, which is the one thing this contract
#     asks of it.
# An assertion carrying `points` (the 2026-08-25 count contract) has its `actual`
# computed by the frame and is never read here.
#
# Measured before it was wired in, over the 16 assertions in the four slide sets
# on disk (out/2026-09-01, runs/2026-08-31, runs/2026-08-08, examples/demo-deck):
# 7 carry a hand-written `actual`, 5 of them derived (750-96, dx(139)-dx(49),
# Math.round(window.__G[2]) ...) and silent here, and exactly the 2 above fire.
# Deliberately NOT flagged, and left as SKILL.md guidance instead: an `actual`
# folded out of literals (`actual:750-96`), which is weak but does at least name
# the drawing's own numbers, and which fires on 2 of 7 known-good assertions.
VACUOUS_NUM_RE = re.compile(r"^[+-]?\s*(?:\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|\.\d+)$")


def _js_obj_spans(clean: str, start: int):
    """Yield (s, e) for each top-level {...} in the array literal after `start`."""
    i = clean.find("[", start)
    if i < 0:
        return
    depth, obj_start, j, n = 0, None, 0, len(clean)
    j = i
    while j < n:
        c = clean[j]
        if c in "\"'`":
            q = c
            j += 1
            while j < n and clean[j] != q:
                if clean[j] == "\\":
                    j += 1
                j += 1
        elif c == "{":
            if depth == 0:
                obj_start = j
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0 and obj_start is not None:
                yield obj_start, j + 1
                obj_start = None
        elif c == "]" and depth == 0:
            return
        j += 1


def _js_obj_value(obj: str, key: str):
    """The SOURCE TEXT of `key`'s value in one object literal, whitespace
    normalised, or None when the key is absent."""
    m = re.search(r"[{,]\s*%s\s*:" % key, obj)
    if not m:
        return None
    j, n, depth, out = m.end(), len(obj), 0, []
    while j < n:
        c = obj[j]
        if c in "\"'`":
            q = c
            out.append(c)
            j += 1
            while j < n and obj[j] != q:
                out.append(obj[j])
                if obj[j] == "\\":
                    j += 1
                    out.append(obj[j])
                j += 1
            out.append(q)
        elif c in "([{":
            depth += 1
            out.append(c)
        elif c in ")]}":
            if depth == 0:
                break
            depth -= 1
            out.append(c)
        elif c == "," and depth == 0:
            break
        else:
            out.append(c)
        j += 1
    return " ".join("".join(out).split())


def scan_vacuous_asserts(html: str, name: str) -> list:
    """Report __akAssert entries whose `actual` cannot disagree with `expect`."""
    hits = []
    for m in SCRIPT_RE.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I):
            continue
        tm = re.search(r"""\btype\s*=\s*["']?([^"'\s>]*)""", attrs, re.I)
        if tm and tm.group(1).strip().lower() not in JS_TYPE_OK:
            continue
        body_start = m.start(2)
        clean = _strip_js_comments(body)
        for am in re.finditer(r"__akAssert\s*=", clean):
            for s, e in _js_obj_spans(clean, am.end()):
                obj = clean[s:e]
                if _js_obj_value(obj, "points") is not None:
                    continue          # the frame computes `actual` for a count
                actual = _js_obj_value(obj, "actual")
                if actual is None:
                    continue
                expect = _js_obj_value(obj, "expect")
                if expect is not None and actual == expect:
                    why = "same expression on both sides"
                elif VACUOUS_NUM_RE.match(actual):
                    why = "`actual` is a typed literal, not a measurement"
                else:
                    continue
                what = _js_obj_value(obj, "what") or ""
                hits.append({"why": why, "what": what.strip("\"'")[:90],
                             "expect": (expect or "")[:60], "actual": actual[:60],
                             "line": html.count("\n", 0, body_start + s) + 1})
    hits.sort(key=lambda h: h["line"])
    if hits:
        print(f"    [assert] {name}: "
              + ", ".join(f"vacuous at line {h['line']} ({h['why']})" for h in hits))
    return hits


# --- A MATERIAL FLAG THE SHADER WAS NEVER TOLD ABOUT (2026-09-17) -----------
# Run No.61's chassis built a clay material, set `mat.vertexColors = true`
# afterwards, and never set `mat.needsUpdate`. three.js compiles USE_COLOR into
# the program at FIRST BUILD, so the per-vertex colours were ignored and every
# deposit in the deck rendered at the material's base colour, which was white:
# a bright slab with a hard edge, through a whole revision round. The frame
# rendered, the page threw nothing, and every machine gate was green. The fix
# was one line, and the round spent hunting it was spent because nothing in the
# machine could see a flag that had been set and never applied.
#
# Decidable from the source, no threshold and no taste: a recompile-triggering
# material property assigned as a STATEMENT after construction, with no
# `needsUpdate` on the same receiver anywhere later in the same file. The flag
# list is the documented set of properties that change the compiled program
# (three.js "Materials / needsUpdate"); `transparent`, `side`, `opacity` and
# `wireframe` are uniform-or-state changes and are deliberately absent, because
# flagging them would be noise.
#
# Two deliberate narrowings, both to keep false positives at zero:
#   - Only a RECEIVER THAT LOOKS LIKE A MATERIAL is read (last identifier
#     segment contains "mat"), so `scene.fog = ...` and an options object's
#     `o.map` are not material flags and are never judged.
#   - Only the object-literal form is exempt by construction: `{vertexColors:
#     true}` passed to a constructor compiles correctly and has no `=`, so it
#     never matches.
# Inline scripts AND the house libraries the slide loads (assets/js/ak*.js) are
# both read, because this defect lived in a shared chassis; vendored libraries
# (three, d3, zdog, noise, topojson) are not house code and are not read.
# Measured over the 49 slides on disk (out/2026-09-17, examples/demo-deck, the
# runs/2026-09-1x decks): 1 assignment found, `akdrift.js` line 606, correctly
# paired with its needsUpdate, and 0 hits. The reconstruction with that one line
# deleted fires on all 9 slides of this run's deck, and qa.py FAILs them.
MATERIAL_RECOMPILE_FLAGS = [
    "vertexColors", "flatShading", "fog", "map", "alphaMap", "aoMap",
    "bumpMap", "displacementMap", "emissiveMap", "envMap", "lightMap",
    "metalnessMap", "normalMap", "roughnessMap", "specularMap", "gradientMap",
    "alphaTest", "combine", "blending", "premultipliedAlpha",
]
MAT_FLAG_RE = re.compile(
    r"(?:^|[;{}\)]|\n)\s*((?:[A-Za-z_$][\w$]*)(?:\s*\.\s*[A-Za-z_$][\w$]*)*)"
    r"\s*\.\s*(" + "|".join(MATERIAL_RECOMPILE_FLAGS) + r")\s*=\s*(?!=)")
MAT_RECEIVER_RE = re.compile(r"mat", re.I)


def _scan_material_flags_js(js: str, where: str, line0: int = 0) -> list:
    """Recompile-triggering material flags set with no needsUpdate to follow."""
    clean = _strip_js_comments(js)
    hits = []
    for m in MAT_FLAG_RE.finditer(clean):
        recv, flag = " ".join(m.group(1).split()), m.group(2)
        last = recv.split(".")[-1].strip()
        if not MAT_RECEIVER_RE.search(last):
            continue                       # not a material, not our business
        tail = clean[m.end():]
        pat = re.compile(r"\b" + re.escape(recv).replace(r"\ ", r"\s*")
                         + r"\s*\.\s*needsUpdate\s*=")
        if pat.search(tail):
            continue
        hits.append({"where": where, "receiver": recv, "flag": flag,
                     "line": line0 + clean.count("\n", 0, m.start(2)) + 1})
    return hits


def scan_material_flags(html: str, name: str) -> list:
    """Inline scripts plus the house libraries this slide loads."""
    hits = []
    for m in SCRIPT_RE.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I):
            continue
        tm = re.search(r"""\btype\s*=\s*["']?([^"'\s>]*)""", attrs, re.I)
        if tm and tm.group(1).strip().lower() not in JS_TYPE_OK:
            continue
        hits += _scan_material_flags_js(
            body, name, html.count("\n", 0, m.start(2)))
    for rel, p in asset_refs(html):
        base = p.name
        if p.suffix != ".js" or not base.startswith("ak"):
            continue                       # vendored libraries are not house code
        try:
            hits += _scan_material_flags_js(p.read_text(), rel)
        except OSError:
            continue
    if hits:
        print(f"    [material] {name}: " + ", ".join(
            f"{h['receiver']}.{h['flag']} at {h['where']}:{h['line']} "
            f"with no needsUpdate" for h in hits))
    return hits


# --- TWO LIGHT DIRECTIONS IN ONE FRAME (2026-09-05) -------------------------
# `AK.reliefShade({lights:[{az:205, el:14}]})` resolves, through akrelief.js's
# own lightVec(), to [-0.41, +0.88, 0.24]: a light from the LOWER LEFT, because
# az is a compass bearing (clockwise from up) naming where the light IS. Run
# No.51 wanted the upper right, typed 205 on all nine slides, and hand-shaded
# every drying ring, every debossment and the deck's written "lee-side shadow
# offset down-left" for a light from the upper right. Two light directions
# coexisted in nine frames through three build rounds, five pixel critics and
# every machine gate, and were found only when someone read the library.
# Nothing anywhere resolved the number into a direction a human could disagree
# with, and the plan of record asserted both halves of the contradiction.
#
# So, two things, and the first matters more than the second:
#   1. RESOLVE AND SAY IT. Every declared azimuth is printed as the direction it
#      actually produces ("az 205 -> lit from the lower left, lee falls to the
#      upper right") at render time, on round one, next to the slide's name.
#      There is no threshold in this and it can't be wrong.
#   2. Compare it against the direction the slide's OWN inline-script comments
#      claim. That is prose, so it is a WARN in qa.py and never a FAIL, and it
#      abstains wherever prose is known to invert: an INTERIOR surface (a wall,
#      a groove, the inside of a punch) is lit on the face TOWARD the light, so
#      "the lit inner wall, lower left" is correct under a light from the upper
#      right and reads like a contradiction to a machine. Any comment carrying
#      an interior word is left alone.
# Measured over the 58 slides on disk (out/2026-09-05, runs/2026-09-04,
# runs/2026-09-03, runs/2026-09-02, runs/2026-09-01, runs/2026-08-31,
# examples/demo-deck): 15 azimuths resolved, 37 direction claims read, and 0
# conflicts on shipped art. The reconstruction of this run's SECOND build (the
# same nine slides with az 205 restored) fires 26 conflicts on 8 of the 9; the
# ninth is plate 06, which abstains because every direction word on it is about
# the inside of a punch.
LIGHT_AZ_RE = re.compile(r"\baz\s*:\s*(-?\d+(?:\.\d+)?)")
LIGHT_VEC_RE = re.compile(r"\blightVec\s*\(\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)")
# the four screen diagonals, as they get written in this house's comments
DIR_TOKENS = [
    (r"upper[ -]right|up[ -]right|top[ -]right|north[ -]?east", (1.0, -1.0)),
    (r"upper[ -]left|up[ -]left|top[ -]left|north[ -]?west", (-1.0, -1.0)),
    (r"lower[ -]right|down[ -]right|bottom[ -]right|south[ -]?east", (1.0, 1.0)),
    (r"lower[ -]left|down[ -]left|bottom[ -]left|south[ -]?west", (-1.0, 1.0)),
]
DIR_RE = re.compile("|".join("(?P<d%d>%s)" % (i, p) for i, (p, _) in enumerate(DIR_TOKENS)), re.I)
LIGHT_SENSE_RE = re.compile(r"\b(lit|light|lights|lighting|key|highlight|crest|glint|sheen)\b", re.I)
LEE_SENSE_RE = re.compile(r"\b(lee|shadow|shadows|shadowed|shade|shaded|shading|umbra|dark side)\b", re.I)
# prose about an INTERIOR surface inverts, so it is never read as a claim
LIGHT_INVERTS_RE = re.compile(
    r"\b(wall|walls|inner|interior|inside|cavity|pit|pits|groove|grooves|punch|"
    r"punched|deboss|debossed|debossment|emboss|embossed|concave|convex|bead|"
    r"beads|bowl|well|hollow|counter[ -]?sunk)\b", re.I)
DIR_SENSE_WINDOW = 60      # chars before the token a sense word has to appear in
COMPASS8 = ["up", "the upper right", "the right", "the lower right",
            "down", "the lower left", "the left", "the upper left"]


def _js_comments(js: str):
    """Yield (offset, text) for every // and /* */ comment in a script body."""
    i, n = 0, len(js)
    while i < n:
        two = js[i:i + 2]
        if two == "//":
            j = js.find("\n", i)
            j = n if j < 0 else j
            yield i, js[i + 2:j]
            i = j
        elif two == "/*":
            j = js.find("*/", i + 2)
            j = n if j < 0 else j + 2
            yield i, js[i + 2:max(i + 2, j - 2)]
            i = j
        elif two in ('"', "'") or js[i] in "\"'`":
            q = js[i]
            i += 1
            while i < n and js[i] != q:
                i += 2 if js[i] == "\\" else 1
            i += 1
        else:
            i += 1


def light_from(az_deg: float):
    """The screen-space xy of akrelief.js lightVec(az, el): where the light IS.
    +x right, +y down, so az 25 gives (+0.42, -0.91), the upper right."""
    a = math.radians(az_deg)
    return (math.sin(a), -math.cos(a))


def _dir_name(vx: float, vy: float) -> str:
    """A screen vector as one of eight plain-language directions."""
    k = int(round(math.degrees(math.atan2(vx, -vy)) / 45.0)) % 8
    return COMPASS8[k]


# THE REUSE RECORD (2026-10-06, weekly machine pass). The flow critic named
# cause a, "the same drawing function or texture carrying more than three
# frames", across frames on 6 of 6 decks from September 30th to October 5th (34
# frame mentions: one spruce comb on six frames, one cobble bed on five, one
# lacquer mottle on four). The 2026-10-04 pass deferred it because the repeats
# are SECONDARY drawings the CRAFT PLAN's census does not count, and runs/
# keeps no slide source, so nothing could measure reuse across a week. This is
# the record FIELD_NOTES named as the next step: per slide, the assets/js
# helper calls it makes and a SHAPE hash of every sizeable function it defines
# (comments, whitespace, numbers and strings normalised away, so one drawing
# copied into four slides with new colours and sizes hashes the same). qa.py
# turns it into a per-deck census in machine_qa.json, which runs/ keeps. It is
# a RECORD, never a gate, until two weeks of it are calibrated against the
# critic's own cause a.
REUSE_NS_RE = re.compile(r"\b([A-Za-z_$][\w$]*)\s*\.\s*([A-Za-z_]\w*)\s*\(")
# an ES-module helper is called through whatever name the slide binds it to:
# `const HALL = (await import('@@ASSETS@@/js/akhall.js')).init(THREE)`
REUSE_ALIAS_RE = re.compile(
    r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*\(\s*await\s+import\(\s*['\"]"
    r"@@ASSETS@@/js/([\w.-]+?)(?:\.min)?\.js")
REUSE_FN_RE = re.compile(
    r"\bfunction\s+([A-Za-z_$][\w$]*)\s*\([^)]*\)\s*\{"
    r"|\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*"
    r"(?:async\s+)?(?:function\b[^{(]*\([^)]*\)|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)\s*\{")
REUSE_MIN_CHARS = 300


def _js_body(src: str, open_at: int):
    """The text from the brace at open_at to its match, skipping strings,
    template literals and comments. None when it never closes."""
    depth, i, n = 0, open_at, len(src)
    while i < n:
        c = src[i]
        if c in "'\"`":
            q, i = c, i + 1
            while i < n and src[i] != q:
                i += 2 if src[i] == "\\" else 1
        elif src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        elif src.startswith("/*", i):
            j = src.find("*/", i + 2)
            i = n if j < 0 else j + 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return src[open_at:i + 1]
        i += 1
    return None


def _js_shape(body: str) -> str:
    body = re.sub(r"/\*.*?\*/", " ", body, flags=re.S)
    body = re.sub(r"(?m)//[^\n]*", " ", body)
    body = re.sub(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"|`(?:\\.|[^`\\])*`", '""', body)
    body = re.sub(r"\b0x[0-9a-fA-F]+\b|\b\d+(?:\.\d+)?(?:e[-+]?\d+)?\b|\.\d+\b", "0", body)
    return re.sub(r"\s+", "", body)


def scan_reuse(html: str, name: str) -> dict:
    """{'calls': sorted helper calls, 'fns': [{name, shape, chars}]} for one slide."""
    scripts = "\n".join(re.findall(r"<script\b[^>]*>(.*?)</script>", html, flags=re.S | re.I))
    alias = {m.group(1): m.group(2) for m in REUSE_ALIAS_RE.finditer(scripts)}
    # the classic helpers' globals (AK, AKENGRAVE, AKPOST, ...) by name, the
    # module helpers by the file they were imported from; THREE is three.js
    calls = sorted({"%s.%s" % (alias.get(m.group(1), m.group(1)), m.group(2))
                    for m in REUSE_NS_RE.finditer(scripts)
                    if (m.group(1) in alias or re.match(r"AK[A-Z0-9]*$", m.group(1)))
                    and alias.get(m.group(1)) != "three.module"})
    fns = []
    for m in REUSE_FN_RE.finditer(scripts):
        body = _js_body(scripts, m.end() - 1)
        if not body:
            continue
        shape = _js_shape(body)
        if len(shape) < REUSE_MIN_CHARS:
            continue
        fns.append({"name": m.group(1) or m.group(2),
                    "shape": hashlib.sha1(shape.encode()).hexdigest()[:12],
                    "chars": len(shape)})
    return {"calls": calls, "fns": fns}


def scan_light_direction(html: str, name: str) -> dict:
    """Resolve every declared relief azimuth, and read the slide's own comments
    for directions that contradict it. Returns {lights: [...], conflicts: [...]}."""
    lights, claims = [], []
    for m in SCRIPT_RE.finditer(html):
        attrs, body = m.group(1), m.group(2)
        if re.search(r"\bsrc\s*=", attrs, re.I):
            continue
        tm = re.search(r"""\btype\s*=\s*["']?([^"'\s>]*)""", attrs, re.I)
        if tm and tm.group(1).strip().lower() not in JS_TYPE_OK:
            continue
        body_start = m.start(2)
        clean = _strip_js_comments(body)
        for hit in LIGHT_AZ_RE.finditer(clean):
            lights.append({"az": float(hit.group(1)),
                           "line": html.count("\n", 0, body_start + hit.start()) + 1})
        for hit in LIGHT_VEC_RE.finditer(clean):
            lights.append({"az": float(hit.group(1)),
                           "line": html.count("\n", 0, body_start + hit.start()) + 1})
        for off, text in _js_comments(body):
            if LIGHT_INVERTS_RE.search(text):
                continue                  # an interior surface reverses; abstain
            for dm in DIR_RE.finditer(text):
                idx = [k for k, v in dm.groupdict().items() if v][0]
                vx, vy = DIR_TOKENS[int(idx[1:])][1]
                before = text[max(0, dm.start() - DIR_SENSE_WINDOW):dm.start()]
                lit = LIGHT_SENSE_RE.search(before)
                lee = LEE_SENSE_RE.search(before)
                if not lit and not lee:
                    continue              # a direction about geometry, not light
                sense = "lee" if (lee and (not lit or lee.start() > lit.start())) else "lit"
                claims.append({"sense": sense, "says": dm.group(0).lower(),
                               "v": (vx, vy),
                               "line": html.count("\n", 0, body_start + off) + 1})
    conflicts = []
    for c in claims:
        agrees = False
        for lg in lights:
            lx, ly = light_from(lg["az"])
            if c["sense"] == "lee":
                lx, ly = -lx, -ly
            if c["v"][0] * lx + c["v"][1] * ly > 0:   # within 90 degrees
                agrees = True
                break
        if lights and not agrees:
            az = lights[0]["az"]
            lx, ly = light_from(az)
            conflicts.append({
                "line": c["line"], "sense": c["sense"], "says": c["says"],
                "az": az,
                "resolves": _dir_name(*((lx, ly) if c["sense"] == "lit" else (-lx, -ly)))})
    if lights:
        seen, parts = set(), []
        for lg in lights:
            if lg["az"] in seen:
                continue
            seen.add(lg["az"])
            lx, ly = light_from(lg["az"])
            parts.append("az %g -> lit from %s, lee falls to %s"
                         % (lg["az"], _dir_name(lx, ly), _dir_name(-lx, -ly)))
        print(f"    [light] {name}: " + "; ".join(parts))
    for c in conflicts:
        print("    [light] %s: line %d says the %s is %s, and az %g puts it at %s"
              % (name, c["line"], c["sense"], c["says"], c["az"], c["resolves"]))
    return {"lights": lights, "claims": claims, "conflicts": conflicts}


def resolve_html(src: Path, resolved_dir: Path) -> Path:
    html = src.read_text()
    if re.search(r'src\s*=\s*["\']https?://|href\s*=\s*["\']https?://|url\(\s*["\']?https?://', html):
        raise ValueError(f"{src.name}: external http(s) reference found. Slides must be fully offline.")
    html = html.replace("@@ASSETS@@", ASSETS_DIR.as_uri())
    dst = resolved_dir / src.name
    dst.write_text(html)
    return dst


def source_sha1(p: Path) -> str:
    """Fingerprint the slide SOURCE that produced a PNG (2026-08-14).

    Run No.33 applied two projection-note repairs to source and then re-rendered
    a DIFFERENT slide subset, so both edits were silent no-ops and the flow
    critic reviewed a contact sheet that predated them and reported both repairs
    as still broken. `--only` is a sharp tool and nothing anywhere in the
    pipeline could tell a PNG that matched its source from one that did not.
    Recording the source hash next to the PNG makes that answerable by
    arithmetic, and qa.py FAILs on a mismatch, so a stale render can no longer
    reach a reviewer wearing a fresh render's verdict.
    """
    return hashlib.sha1(p.read_bytes()).hexdigest()


# THE SLIDE IS NOT THE ONLY SOURCE (2026-09-14, run No.59). The hash above
# answers "has this HTML moved since its PNG", and run No.59 proved that is
# only half the question. Round 2 fixed AKHOLD.contact in assets/js/akhold.js,
# a SHARED library, and then re-rendered with `--only` listing the slides whose
# own HTML had changed. Slides 01, 02 and 07 had not changed, so three of the
# nine frames in final/ still carried the exact additive pool the round existed
# to remove, and nothing in the pipeline could say so: their HTML hashes
# matched perfectly. The flow critic caught it by eye on the contact sheet,
# which is luck, and it would have missed it just as easily by reading a
# repaired frame first.
#
# A shared-library fix is exactly the kind a run makes when a defect is
# systemic, which is exactly when a partial re-render is most damaging. So the
# fingerprint of a PNG is now its slide PLUS every committed asset that slide
# loads. Literal @@ASSETS@@ references only, which is what the slide contract
# documents and what every slide in every shipped deck uses; a path built at
# runtime cannot be read from the source and is simply not covered, so this
# widens the existing check and can never narrow it.
ASSET_REF_RE = re.compile(r"@@ASSETS@@/([A-Za-z0-9_./\-]+)")


def asset_refs(html: str):
    """[(repo-relative path, Path)] of the committed assets this slide loads."""
    out, seen = [], set()
    for m in ASSET_REF_RE.finditer(html):
        rel = m.group(1).rstrip(".")
        if rel in seen:
            continue
        seen.add(rel)
        p = (ASSETS_DIR / rel).resolve()
        try:
            p.relative_to(ASSETS_DIR.resolve())
        except ValueError:
            continue                      # never step outside assets/
        if p.is_file():
            out.append((str(p.relative_to(REPO_ROOT)), p))
    return sorted(out)


def source_fingerprint(src: Path) -> dict:
    """The slide's own hash, plus one per asset it references."""
    rec = {"path": str(src), "sha1": source_sha1(src)}
    try:
        html = src.read_text()
    except OSError:
        return rec
    rec["assets"] = [{"path": rel, "sha1": source_sha1(p)}
                     for rel, p in asset_refs(html)]
    return rec


def stale_reasons(src_rec: dict):
    """Why this PNG no longer matches what made it. [] means it still does.

    Pure arithmetic on recorded hashes, so it cannot false-fail. A report
    written before a field existed simply carries no entry for it and is
    skipped, which is how this stayed backward compatible with every shipped
    render report.
    """
    out = []
    sp, sha = src_rec.get("path"), src_rec.get("sha1")
    if sp and sha:
        try:
            if source_sha1(Path(sp)) != sha:
                out.append(sp)
        except OSError:
            pass
    for a in src_rec.get("assets") or []:
        ap, asha = a.get("path"), a.get("sha1")
        if not ap or not asha:
            continue
        p = Path(ap)
        if not p.is_absolute():
            p = REPO_ROOT / ap
        try:
            if source_sha1(p) != asha:
                out.append(ap)
        except OSError:
            pass
    return out


# --- THE CANVAS LAYER, ON ITS OWN (2026-08-30) ------------------------------
# Every collision check in qa.py that can see canvas ink reads the COMPOSITED
# screenshot, where the DOM text is painted on top of the art. That forces each
# of them to mask the glyph ink off before it can say anything about the art,
# and masking is lossy: it eats the pixels immediately around every stroke,
# which is exactly where a mark crossing a line of type lives. On 2026-08-30 a
# registration crosshair sat on top of slide 04's display headline and a row of
# register ticks ran through the last line of slide 08's body copy; machine QA
# reported 9/9 PASS with zero warns on both, and a human critic caught them.
#
# This exports the canvas layer BY ITSELF: every visible canvas composited, in
# DOM order, at its own place in the design frame, with nothing from the DOM on
# top. qa.py then measures a text line box against art that is not hiding under
# type, which is a measurement the composited PNG structurally cannot offer.
#
# Exported at DESIGN resolution, not the 2x backing store: the smallest mark
# this is meant to catch is a hairline rule, which is >= 1px in design space,
# and a 1080x1350 layer of mostly flat paper costs a few hundred KB instead of
# a few MB. Alpha is preserved, so "no canvas ink here" stays distinguishable
# from "canvas ink the colour of paper".
#
# Honesty over coverage: a canvas under a CSS rotation, a CSS filter or a blend
# mode cannot be re-composited faithfully from its bounding box, so the layer
# is marked approximate and qa.py declines to judge it rather than measuring a
# misregistered picture and calling the answer a FAIL.
CANVAS_LAYER_JS = r"""
(dim) => {
  const W = dim[0], H = dim[1];
  const t = document.createElement('canvas');
  t.width = W; t.height = H;
  const tc = t.getContext('2d', { willReadFrequently: true });
  let n = 0, approx = [];
  for (const cv of document.querySelectorAll('canvas')) {
    const cs = getComputedStyle(cv);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const op = parseFloat(cs.opacity);
    if (!(op > 0.02)) continue;
    const r = cv.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) continue;
    // A bounding box only reproduces the canvas's real placement when the
    // element is un-rotated, un-skewed, un-filtered and normally blended.
    const tr = cs.transform || 'none';
    if (tr !== 'none') {
      const m = tr.match(/^matrix\(([^)]*)\)$/);
      const p = m ? m[1].split(',').map(Number) : null;
      if (!p || Math.abs(p[1]) > 1e-3 || Math.abs(p[2]) > 1e-3) approx.push('transform');
    }
    if ((cs.filter || 'none') !== 'none') approx.push('filter');
    const bl = cs.mixBlendMode || 'normal';
    if (bl !== 'normal') approx.push('mix-blend-mode');
    try {
      tc.save();
      tc.globalAlpha = isFinite(op) ? op : 1;
      tc.drawImage(cv, r.x, r.y, r.width, r.height);
      tc.restore();
      n++;
    } catch (e) {
      return { ok: false, canvases: n, error: String(e).slice(0, 140) };
    }
  }
  if (!n) return { ok: true, canvases: 0, data: null };
  let data = null;
  try { data = t.toDataURL('image/png'); }
  catch (e) { return { ok: false, canvases: n, error: String(e).slice(0, 140) }; }
  return { ok: true, canvases: n, approx: Array.from(new Set(approx)), data: data };
}
"""


def render_slide(browser, path: Path, out_png: Path, width: int, height: int,
                 scale: float, timeout_ms: int) -> dict:
    rec = {"file": path.name, "png": out_png.name, "console_errors": [], "page_errors": [],
           "overflow_warnings": [], "fonts_missing": [], "text_nodes": [],
           "text_composites": [],
           "body_overflow": False, "canvas_text": [], "svg_plates": [],
           "encodings": [], "contacts": [], "scales": [], "nondeterminism": [],
           "collapsed_fits": [], "vacuous_asserts": [], "material_flags": [],
           "lights": [], "light_conflicts": [],
           "paint": {"fills": 0, "sites": 0, "empty": []},
           "fits": [], "asserts": [], "motifs": [], "css_unreadable": 0,
           "gradient_clips": [], "flat_cores": [], "add_glows": [],
           "lit_edges": [], "lit_edges_capped": 0, "lit_edges_unplaced": 0,
           "lit_edges_readback": 0, "lit_edges_frames": 0,
           "declaration_misses": [],
           "ink_law": [], "inks": [], "ink_cap": False,
           "canvas_layer": {"ok": False, "reason": "not attempted"},
           "akthree_audit": [], "upscaled_layers": [],
           "render_ms": 0, "ok": False}
    t0 = time.time()
    page = browser.new_page(viewport={"width": width, "height": height},
                            device_scale_factor=scale)
    page.add_init_script(CANVAS_TEXT_HOOK_JS)
    page.add_init_script(GRADIENT_CLIP_HOOK_JS)
    # BEFORE the paint hook, deliberately. Each of these wraps whatever is on
    # the prototype when it runs, so the LAST one installed sits outermost. The
    # paint hook reads its call site off stack frame 2 and would attribute every
    # fill in the deck to this hook's wrapper if this one were outside it; the
    # clip hook walks the stack for the first frame that is not its own, so it
    # does not care which side of the paint hook it is on.
    page.add_init_script(CLIP_RULE_HOOK_JS)
    page.add_init_script(PAINT_HOOK_JS)
    # OUTSIDE the paint hook, deliberately: this one never reads a stack, so it
    # cannot confuse anyone's call-site attribution, and installing it last means
    # it sees the brush for every op the page makes.
    page.add_init_script(INK_HOOK_JS)
    # Also outside the paint hook and stack-free. It wraps only drawImage, which
    # no other hook here wraps, and reads the canvas with the original
    # getImageData, so the order among the rest does not matter to it.
    page.add_init_script(LIT_EDGE_HOOK_JS)
    # Outermost and stack-free, like the two above: drawImage and putImageData
    # only, read back with the original getImageData.
    page.add_init_script(UPSCALE_HOOK_JS)
    page.on("console", lambda m: rec["console_errors"].append(m.text)
            if m.type in ("error",) else None)
    page.on("pageerror", lambda e: rec["page_errors"].append(str(e)))
    try:
        page.goto(path.as_uri(), wait_until="load", timeout=timeout_ms)
        page.evaluate("() => document.fonts.ready.then(() => true)")
        has_ready = page.evaluate("() => typeof window.renderReady !== 'undefined'")
        if has_ready:
            page.evaluate("() => Promise.race([window.renderReady, "
                          "new Promise((_, rej) => setTimeout(() => rej('renderReady timeout'), 30000))])")
        else:
            page.wait_for_timeout(400)
        qa = page.evaluate(IN_PAGE_QA_JS)
        # LIT EDGES IN FRAMES (Codex, PR #403). The hook does not look inside a
        # framed document: every frame embedded in the slide that is visible in
        # the picture is counted, whatever it holds, and qa.py says so. A frame
        # nested in another is covered by its visible ancestor's count.
        frames = 0
        for fr in page.frames:
            if fr.parent_frame != page.main_frame:
                continue
            try:
                # the hook's own shown(): visibility, opacity, the frame and
                # every ancestor's overflow clip (Codex, PR #403); a page whose
                # hook is gone counts the frame
                vis = fr.frame_element().evaluate(
                    "(f) => window.__akLitShown ? window.__akLitShown(f) : true")
            except Exception:
                vis = True
            frames += 1 if vis else 0
        qa["lit_edges_frames"] = frames
        # AKT.audit's findings, pushed by AKT.snapshot (2026-10-09): metals
        # with too little environment to read as metal, transparent shells that
        # cast a shadow or wash what is behind them. Reading only; qa.py WARNs.
        try:
            seen, aud = set(), []
            for f in page.evaluate("() => (window.__aktAudit || []).slice(0, 60)") or []:
                key = (f.get("kind"), f.get("name"))
                if key not in seen:
                    seen.add(key)
                    aud.append(f)
            rec["akthree_audit"] = aud
        except Exception:
            pass
        rec["text_composites"] = qa.get("text_composites") or []
        rec.update({k: qa[k] for k in ("text_nodes", "overflow_warnings",
                                       "fonts_missing", "body_overflow", "canvases",
                                       "canvas_text", "breather", "svg_plates",
                                       "encodings", "contacts", "scales", "leaders",
                                       "fits", "asserts", "motifs", "css_unreadable",
                                       "gradient_clips", "flat_cores",
                                       "add_glows", "lit_edges", "lit_edges_capped",
                                       "lit_edges_unplaced", "lit_edges_readback",
                                       "lit_edges_frames",
                                       "path_discards", "discard_count",
                                       "evenodd_ops", "upscaled_layers",
                                       "declaration_misses", "map", "geo_loaded",
                                       "ink_law", "inks", "ink_cap",
                                       "paint")})
        page.screenshot(path=str(out_png), clip={"x": 0, "y": 0, "width": width, "height": height})
        rec["ok"] = out_png.exists() and out_png.stat().st_size > 10_000
        # text under canvas ink, by pixel truth (recolours the text, so it runs after the frame is saved)
        try:
            canvas_cover_probe(page, width, height, rec.get("text_nodes"))
        except Exception as e:
            rec.setdefault("console_errors", []).append("canvas-over-text pixel probe: %s" % e)
        # the canvas layer on its own, for qa.py's canvas-over-text check
        try:
            cl = page.evaluate(CANVAS_LAYER_JS, [width, height])
            if not cl.get("ok"):
                rec["canvas_layer"] = {"ok": False, "reason": cl.get("error", "export failed")}
            elif not cl.get("canvases"):
                rec["canvas_layer"] = {"ok": True, "canvases": 0, "file": None}
            else:
                lay = out_png.with_suffix("")
                lay = lay.with_name(lay.name + ".canvas.png")
                head, _, b64 = (cl.get("data") or "").partition(",")
                if not b64 or "image/png" not in head:
                    rec["canvas_layer"] = {"ok": False, "reason": "no png payload"}
                else:
                    lay.write_bytes(base64.b64decode(b64))
                    rec["canvas_layer"] = {
                        "ok": True, "canvases": cl["canvases"], "file": lay.name,
                        "approx": cl.get("approx") or [],
                        "w": width, "h": height,
                    }
        except Exception as e:
            rec["canvas_layer"] = {"ok": False, "reason": f"exception: {e}"[:160]}
        if not rec["ok"]:
            rec["page_errors"].append("screenshot missing or suspiciously small")
    except Exception as e:
        rec["page_errors"].append(f"render exception: {e}")
        hint = timeout_remedy(str(e), timeout_ms)
        if hint:
            rec["page_errors"].append(hint)
    finally:
        page.close()
    rec["render_ms"] = int((time.time() - t0) * 1000)
    return rec


# A TIMEOUT NAMES ITS REMEDY (2026-10-06, weekly machine pass; queue items of
# 2026-10-04 and 2026-10-05). Two runs running lost renders to page.goto timing
# out on the load event (No.77 slides 06 and 07, No.78 slide 06), and each time
# the exception named the symptom and not the fix. The slide's own synchronous
# art held the load event. MEASURED 2026-10-06 with --timeout 2000 and a 6 s
# block: the block at the top of a script FAILS; the block right after
# `await load` ALSO FAILS, because it runs in the load continuation and page.goto
# still has not returned; `await load`, then ONE yield (a setTimeout 0), then the
# block PASSES in 6.4 s. That is the remedy printed, beside the record's own
# "render exception" line. tests/render_timeout_verify.py rebuilds all three.
LOAD_TIMEOUT_REMEDY = (
    "remedy: page.goto waited {ms} ms for the load event and the slide's own "
    "synchronous work was still holding it. Inside window.renderReady, `await` "
    "the load event, then yield ONCE (`await new Promise(r => setTimeout(r, 0))`), "
    "and only then run the long draw; resolve straight after it with no further "
    "await (SKILL.md, renderReady). Raising --timeout (milliseconds) only buys "
    "time; it does not fix the order.")
READY_TIMEOUT_REMEDY = (
    "remedy: renderReady did not settle inside render.py's own 30 s cap, which "
    "starts after the page has loaded and is NOT --timeout (that flag bounds the "
    "page load only). Resolve renderReady straight after a long synchronous "
    "block with no further await (technique 120), or make the work after load "
    "faster.")


def timeout_remedy(message: str, timeout_ms: int):
    """The remedy line for a render exception that is one of the two timeout
    shapes above, or None. Pure, so it is tested without a browser."""
    m = message or ""
    if "renderReady timeout" in m:
        return READY_TIMEOUT_REMEDY
    if "Timeout" in m and "exceeded" in m and ("goto" in m or "navigat" in m.lower()):
        return LOAD_TIMEOUT_REMEDY.format(ms=timeout_ms)
    return None


# A METAL WITH NOTHING TO REFLECT, IN A SCENE AKT NEVER SEES (2026-10-09,
# weekly pass; queue item 2026-10-07). AKT.audit catches a weak environment on
# any scene rendered through AKT.snapshot. No.80 built its renderer by hand, so
# that hook never ran: an aluminium conductor at metalness 0.92 with no
# scene.environment and no envMap rendered as a near-black rubber tube and took
# a critic round and a PMREM of the sky to fix. A metal is lit mostly by what it
# reflects, so a slide that loads three, sets a metalness above 0.5, and never
# names an environment, an envMap or a PMREM generator anywhere in its source is
# that defect, read straight off the text. Reported as an akthree_audit entry
# and WARNed by qa.py; a slide that does any of those three things is left to
# the in-page audit.
# every value ABOVE 0.5, the audit's own line: 0.51 and 0.505 match, 0.5 and 0.50 do not (Codex, PR #422)
# the object-literal form AND a later assignment, material.metalness = 0.9 (Codex, PR #422)
METAL_RE = re.compile(r"\bmetalness\s*(?::|=(?!=))\s*(1(?:\.0*)?|0?\.(?:[6-9]\d*|5\d*[1-9]\d*))\b")
# An environment SET UP in script, not the word: a headline reading "the
# environment" once silenced the only warning a hand-rolled scene gets (Codex,
# PR #422). So only <script> bodies are read, and only for an assignment or a
# call that actually gives the scene or a material something to reflect.
# ...and an assignment of null or undefined is the absence of one (Codex, PR #422),
# as is a string, number or boolean: config.environment = "production" names a
# deploy target, never a texture (Codex, PR #422, eighth round). Only when it is
# the WHOLE value, though: `= true && tex` or `= 0 ? null : tex` is a texture
# (Codex, PR #423). Strings arrive here already blanked by _js_code_only.
_ENV_PRIMITIVE = (r"(?!(?:null|undefined|true|false|\d[\w.]*|[\"'][^\"'\n]*[\"']|`[^`]*`)"
                  r"\s*(?:[;,)\]}\n]|$))")
ENV_TOKEN_RE = re.compile(r"\.environment\s*=(?!=)(?>\s*)" + _ENV_PRIMITIVE +
                          r"|\benvMap\s*[:=](?!=)(?>\s*)" + _ENV_PRIMITIVE +
                          r"|\bPMREMGenerator\b|\bRoomEnvironment\b"
                          r"|\.fromScene\s*\(|\.fromEquirectangular\s*\(|\bAKT\.environment\s*\(")
SCRIPT_BODY_RE = re.compile(r"<script\b[^>]*>(.*?)</script>", re.S | re.I)


def _regex_context(js: str, i: int) -> bool:
    """Whether a / at i opens a regex literal rather than dividing: true after an
    operator, an opening bracket, a comma or semicolon, a keyword such as return,
    or at the start, the usual tokenizer heuristic. A // or /* is a comment."""
    if js[i + 1:i + 2] in ("/", "*"):
        return False
    k = i - 1
    while k >= 0 and js[k] in " \t\r\n":
        k -= 1
    if k < 0:
        return True
    if js[k] in "(,=:[!&|?{};+-*%<>~^":
        return True
    m = re.search(r"(?:return|typeof|instanceof|in|of|new|delete|void|throw|case|do|else)$", js[:k + 1])
    return bool(m and (m.start() == 0 or not (js[m.start() - 1].isalnum() or js[m.start() - 1] in "_$")))


def _js_code_only(js: str) -> str:
    """JavaScript with every string, template literal and comment blanked to
    spaces (newlines kept, so line numbers survive). One pass that knows which
    of those it is inside, because a regex cannot: a // inside a URL string is
    not a comment, and a quote inside a comment opens no string (Codex, PR #422,
    after regex fixes for each case in turn kept leaving the next one open).
    A template's ${...} interpolations are code and stay, nested to any depth:
    `${material.metalness = 0.9}` sets a metal (Codex, PR #422, eighth round)."""
    out, i, n = list(js), 0, len(js)
    interp = []  # brace depth inside each open ${ }
    def blank(a, b):
        for k in range(a, min(b, n)):
            if out[k] != "\n":
                out[k] = " "
    def template(a):
        # literal text from a until the closing backtick or the next ${
        j = a
        while j < n:
            if js[j] == "\\":
                j += 2; continue
            if js[j] == "`":
                blank(a, j); return j + 1
            if js.startswith("${", j):
                blank(a, j); interp.append(0); return j + 2
            j += 1
        blank(a, n); return n
    while i < n:
        c, two = js[i], js[i:i + 2]
        if two == "//":
            j = js.find("\n", i); j = n if j < 0 else j
            blank(i, j); i = j
        elif two == "/*":
            j = js.find("*/", i + 2); j = n if j < 0 else j + 2
            blank(i, j); i = j
        elif c == "/" and _regex_context(js, i):
            # a regex literal, so /^https?:\/\// is not a comment (Codex, PR #422)
            j, in_class = i + 1, False
            while j < n and js[j] != "\n":
                ch = js[j]
                if ch == "\\":
                    j += 2; continue
                if ch == "[":
                    in_class = True
                elif ch == "]":
                    in_class = False
                elif ch == "/" and not in_class:
                    break
                j += 1
            blank(i + 1, j); i = j + 1
        elif c == "`":
            i = template(i + 1)
        elif c in "\"'":
            j = i + 1
            while j < n and js[j] != c:
                if js[j] == "\\":
                    j += 1
                elif js[j] == "\n":
                    break
                j += 1
            blank(i + 1, j); i = j + 1
        elif interp and c == "{":
            interp[-1] += 1; i += 1
        elif interp and c == "}":
            if interp[-1]:
                interp[-1] -= 1; i += 1
            else:
                interp.pop(); i = template(i + 1)
        else:
            i += 1
    return "".join(out)


def scan_metal_env(html: str, name: str) -> list:
    if "three.module" not in html:
        return []
    # only script bodies, lexed so strings and comments are not code
    code = _js_code_only("\n".join(SCRIPT_BODY_RE.findall(html)))
    m = METAL_RE.search(code)
    if not m or ENV_TOKEN_RE.search(code):
        return []
    line = code.count("\n", 0, m.start()) + 1
    print(f"    [metal] {name}: metalness {m.group(1)} at line {line} and no "
          f"environment, envMap or PMREM anywhere in the slide")
    return [{"kind": "metal_no_env_static", "name": "line %d" % line,
             "metalness": float(m.group(1)), "env": "none", "effective": 0.0,
             "floor": 0.5}]


# NATIVE CROPS FOR THE PIXEL CRITIC (2026-10-09, weekly machine pass; queue
# item 2026-10-07 at repeat 2). Three runs in a row (No.80, No.81, No.82) every
# pixel-critic report said it judged texture from "the 1600 px view" and could
# not confirm an artifact at native size: the critic reads with the Read tool,
# which hands a 2160x2700 frame over downscaled, so a 1-device-px moire, a hatch
# seam or a stair-step is averaged away before anyone looks. Meanwhile the flow
# critic's cause d (a texture artifact) was on 4 of 6 decks and 10 frames in the
# week to October 9th, every one of them already through that loop.
#
# So every frame render.py writes also gets a grid of NATIVE tiles: the frame's
# own device pixels, uncut and unscaled, each NATIVE_TILE (1080x900 device px,
# 540x450 design px) so that each tile sits under both the long-edge and the
# area limit a vision reader downscales at, and is therefore read at 100
# percent. Six tiles cover a 2160x2700 frame exactly. They are written HERE,
# beside the frame, rather than by assemble.py beside the thumbs, because a fix
# round re-renders and re-reviews without re-assembling (Phase 9 step 3), and a
# crop of the previous render is worse than none. crops/slide-NN.json records
# the sha256 of the frame the tiles were cut from, so critic_brief.py can refuse
# stale ones. They live in render/crops/, a subdirectory, so no
# `render/slide-*.png` glob (assemble, ship_gate, the ship copy) ever sees them.
# Pure bookkeeping: the frame PNG is untouched, and a failure here is recorded
# and never fails a render.
#
# THE FEED THUMB GOES IN THE SAME SET (2026-10-21, weekly machine pass). The
# pixel critic's THUMB TEST judges the 432 px feed read, and the only 432 px
# file was assemble.py's final/thumbs/slide-NN-thumb.png, which exists after
# Phase 9 and is stale for every fix round. No.90's round 4 and 5 critics and
# No.91's round 4 critic said they could not find a thumb and judged the feed
# read from a 1600 px downscale; No.92's showrunner wrote 432 px files by hand
# every round. So the thumb is cut here, beside the tiles, from the frame just
# written, by the same LANCZOS resize assemble.py uses (THUMB_W wide), and the
# manifest records it so critic_brief.py lists it under the same staleness
# check as the tiles.
THUMB_W = 432
NATIVE_TILE = (1080, 900)


def write_native_crops(png: Path, scale: float) -> dict:
    try:
        from PIL import Image
        crops = png.parent / "crops"
        crops.mkdir(exist_ok=True)
        stem = png.stem
        for old in list(crops.glob(stem + "-r*c*.png")) + [crops / (stem + "-thumb.png")]:
            if old.exists():
                old.unlink()
        im = Image.open(png)
        W, H = im.size
        tw, th = NATIVE_TILE
        tiles = []
        for r, y0 in enumerate(range(0, H, th), 1):
            for c, x0 in enumerate(range(0, W, tw), 1):
                x1, y1 = min(W, x0 + tw), min(H, y0 + th)
                name = "%s-r%dc%d.png" % (stem, r, c)
                im.crop((x0, y0, x1, y1)).save(crops / name, compress_level=1)
                tiles.append({"file": name, "px": [x0, y0, x1, y1],
                              "design": [round(v / scale) for v in (x0, y0, x1, y1)]})
        th_h = int(H * THUMB_W / W)
        thumb_name = stem + "-thumb.png"
        im.resize((THUMB_W, th_h), Image.LANCZOS).save(crops / thumb_name)
        h = hashlib.sha256(png.read_bytes()).hexdigest()
        man = {"frame": png.name, "frame_sha256": h, "scale": scale,
               "tile_px": [tw, th], "tiles": tiles,
               "thumb": {"file": thumb_name, "px": [THUMB_W, th_h]}}
        (crops / (stem + ".json")).write_text(json.dumps(man, indent=1))
        return {"ok": True, "dir": "crops", "tiles": len(tiles), "thumb": thumb_name}
    except Exception as e:
        return {"ok": False, "reason": ("%s: %s" % (type(e).__name__, e))[:160]}


def check_timeout_arg(ms: int):
    """--timeout is MILLISECONDS. A value under 1000 is a seconds number typed
    into a milliseconds flag (No.78: `--timeout 300` failed page.goto in 0.4 s
    and read as a broken slide). Returns the error text, or None."""
    if ms < 1000:
        return (f"--timeout is in MILLISECONDS, and {ms} would give each slide "
                f"{ms / 1000:.3g} s to load. Did you mean --timeout {ms * 1000}?")
    return None


# A FRESH BROWSER EVERY FEW SLIDES, AND A RENDER THAT SURVIVES ONE CRASH
# (2026-11-17, weekly machine pass; queue item 2026-11-13, repeat 2). No.114's
# first full render over nine heavy frames (per-pixel ImageData plus
# supersampled akthree canvases) was OOM-killed with exit 137 and took the
# worker with it; batches of three (`--only 1,2,3 --only-exact`) were clean,
# and No.115 and No.117 then rendered every pass in threes by hand. MEASURED
# 2026-11-17 on No.117's nine slides (three akthree softShadows frames, five
# per-pixel frames) in ONE call on a 16 GB container: the summed PSS of the
# render's process tree peaked at 1.62 GB on slide 05 and fell back between
# slides (1.44, 0.92, 1.50, 1.11, 1.62, 1.06, 1.04, 0.97, 1.09 GB), so the
# per-page close already returns what a slide took, and the OOM did not
# reproduce. What No.114 met is therefore not recorded anywhere, and the
# workaround cost three commands per pass. So the workaround becomes the
# default, made by the tool, and the next spike is measured instead of guessed:
#  - the browser is closed and relaunched every --recycle-every slides
#    (default 3, the batch that was clean every time; 0 turns it off), and
#    early whenever MemAvailable is under MEM_FLOOR_MB before a slide;
#  - a browser, or the page's renderer, that dies DURING a slide (the kernel's
#    OOM killer picks the largest process, which is a renderer or the GPU
#    process) gets a fresh browser and that slide is rendered ONCE more, the first attempt's errors kept in its record under
#    `crash_retry`, so one crash no longer costs the whole call;
#  - every record carries `mem` (MemAvailable before the slide and the peak
#    PSS of render.py's process tree during it, sampled every 0.25 s from
#    /proc; absent off Linux) and the status line prints it.
# Nothing here changes a pixel, a check or an exit code.
MEM_FLOOR_MB = 1500
MEM_SAMPLE_S = 0.25


def _mem_available_mb():
    try:
        with open("/proc/meminfo") as f:
            for ln in f:
                if ln.startswith("MemAvailable:"):
                    return int(ln.split()[1]) // 1024
    except OSError:
        return None
    return None


def _tree_pss_mb(root):
    """Summed PSS of `root` and every descendant, in MB (Linux /proc only)."""
    kids = {}
    try:
        names = os.listdir("/proc")
    except OSError:
        return None
    for n in names:
        if not n.isdigit():
            continue
        try:
            with open("/proc/%s/stat" % n) as f:
                ppid = int(f.read().rsplit(")", 1)[1].split()[1])
            kids.setdefault(ppid, []).append(int(n))
        except (OSError, ValueError, IndexError):
            pass
    total, stack = 0, [root]
    while stack:
        pid = stack.pop()
        stack += kids.get(pid, [])
        try:
            with open("/proc/%d/smaps_rollup" % pid) as f:
                for ln in f:
                    if ln.startswith("Pss:"):
                        total += int(ln.split()[1])
                        break
        except OSError:
            pass
    return total // 1024


class _MemSampler:
    """Peak tree PSS while a slide renders, from a daemon thread."""

    def __init__(self):
        self.peak, self._stop = None, threading.Event()
        self._t = threading.Thread(target=self._run, daemon=True)

    def _run(self):
        me = os.getpid()
        while not self._stop.is_set():
            m = _tree_pss_mb(me)
            if m is not None:
                self.peak = m if self.peak is None else max(self.peak, m)
            self._stop.wait(MEM_SAMPLE_S)

    def __enter__(self):
        if Path("/proc/self/smaps_rollup").exists():
            self._t.start()
        return self

    def __exit__(self, *exc):
        self._stop.set()
        if self._t.is_alive():
            self._t.join(timeout=2)
        return False


# Playwright's words for a renderer that died under the page ("Target crashed",
# "Page crashed") and for a browser that went away ("has been closed").
_CRASH_RE = re.compile(r"(target|page) crashed|browser has been closed|"
                       r"target page, context or browser has been closed", re.I)


def _browser_alive(browser):
    try:
        return browser.is_connected()
    except Exception:
        return False


def check_recycle_arg(n: int):
    if n < 0:
        return "--recycle-every is a slide count (0 turns recycling off), got %d" % n
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slides-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--scale", type=float, default=2.0)
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1350)
    ap.add_argument("--only", default="", help="comma-separated slide numbers to re-render, e.g. 2,5; "
                    "any slide whose existing PNG is already STALE is added to it (see --only-exact)")
    ap.add_argument("--only-exact", action="store_true",
                    help="render exactly the --only list, even when other PNGs are stale "
                         "(qa.py still FAILs a stale PNG, so this only defers the re-render)")
    ap.add_argument("--timeout", type=int, default=45000,
                    help="page load budget per slide, in MILLISECONDS (default 45000)")
    ap.add_argument("--recycle-every", type=int, default=3,
                    help="close and relaunch the browser after this many slides (default 3, "
                         "the batch No.114 found clean after a nine-slide OOM; 0 = never). "
                         "It also relaunches early when MemAvailable is under %d MB" % MEM_FLOOR_MB)
    args = ap.parse_args()
    bad_timeout = check_timeout_arg(args.timeout) or check_recycle_arg(args.recycle_every)
    if bad_timeout:
        print("FAIL: " + bad_timeout, file=sys.stderr)
        sys.exit(2)

    slides_dir = Path(args.slides_dir).resolve()
    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    resolved_dir = out_dir / ".resolved"
    resolved_dir.mkdir(exist_ok=True)

    slides = sorted(slides_dir.glob("slide-*.html"))
    if not slides:
        print(f"FAIL: no slide-*.html in {slides_dir}", file=sys.stderr)
        sys.exit(1)
    report_path = out_dir / "render_report.json"
    prior = {}
    if report_path.exists():
        try:
            prior = {r["file"]: r for r in json.loads(report_path.read_text())["slides"]}
        except Exception:
            prior = {}

    if args.only:
        keep = {int(x) for x in args.only.split(",")}
        # `--only` WIDENS TO WHAT IS ALREADY STALE (2026-09-29, run No.72). The
        # STALE notice below and qa.py's stale-render FAIL both exist because a
        # subset re-render after a SHARED-helper edit leaves every other frame
        # showing the old helper. No.72 edited assets/js/akstack.js, re-rendered
        # `--only` the slides it was working on, and came within one command of
        # gating on seven stale PNGs; the only correct next step was always the
        # re-render those two checks demand. So the subset now includes every
        # slide whose existing record is stale by the same hash arithmetic, and
        # says which it added and why. It can only render MORE than asked, so no
        # check reads less; `--only-exact` restores the literal subset, and qa.py
        # still FAILs any PNG that is stale afterwards.
        if not args.only_exact:
            added = []
            for s in slides:
                n = int(re.search(r"slide-(\d+)", s.name).group(1))
                r = prior.get(s.name)
                if n in keep or not r or not (out_dir / (s.stem + ".png")).exists():
                    continue
                why = stale_reasons(r.get("source") or {})
                if why:
                    keep.add(n)
                    added.append("%s (%s)" % (s.name, ", ".join(why)))
            if added:
                print("--only widened to %d stale slide(s): %s. Pass --only-exact "
                      "to render just the list you gave." % (len(added), "; ".join(added)))
        slides = [s for s in slides
                  if int(re.search(r"slide-(\d+)", s.name).group(1)) in keep]

    results = []
    with sync_playwright() as p:
        browser = launch_chromium(p)
        since_launch = 0

        def relaunch(why):
            nonlocal browser, since_launch
            try:
                browser.close()
            except Exception:
                pass
            print("[browser] relaunched: %s" % why)
            browser = launch_chromium(p)
            since_launch = 0

        for s in slides:
            avail = _mem_available_mb()
            if since_launch and args.recycle_every and since_launch >= args.recycle_every:
                relaunch("after %d slide(s) (--recycle-every %d)" % (since_launch, args.recycle_every))
            elif since_launch and avail is not None and avail < MEM_FLOOR_MB:
                relaunch("MemAvailable %d MB is under the %d MB floor" % (avail, MEM_FLOOR_MB))
                avail = _mem_available_mb()
            resolved = resolve_html(s, resolved_dir)
            png = out_dir / (s.stem + ".png")
            with _MemSampler() as ms:
                rec = render_slide(browser, resolved, png, args.width, args.height,
                                   args.scale, args.timeout)
            since_launch += 1
            crashed = [e for e in rec.get("page_errors") or [] if _CRASH_RE.search(str(e))]
            if not _browser_alive(browser) or crashed:
                first = rec.get("page_errors") or ["browser disconnected"]
                relaunch("the %s died during %s (%s)" % (
                    "browser" if not _browser_alive(browser) else "page's renderer",
                    s.name, str((crashed or first)[0])[:120]))
                with _MemSampler() as ms:
                    rec = render_slide(browser, resolved, png, args.width, args.height,
                                       args.scale, args.timeout)
                rec["crash_retry"] = first[:4]
                since_launch += 1
            rec["mem"] = {"available_mb": avail, "peak_pss_mb": ms.peak}
            rec["nondeterminism"] = scan_nondeterminism(s.read_text(), s.name)
            rec["collapsed_fits"] = scan_collapsed_fit(s.read_text(), s.name)
            rec["vacuous_asserts"] = scan_vacuous_asserts(s.read_text(), s.name)
            rec["material_flags"] = scan_material_flags(s.read_text(), s.name)
            light = scan_light_direction(s.read_text(), s.name)
            rec["lights"] = light["lights"]
            rec["light_conflicts"] = light["conflicts"]
            rec["source"] = source_fingerprint(s)
            rec["reuse"] = scan_reuse(s.read_text(), s.name)
            aud = rec.get("akthree_audit") or []
            if not any(a.get("kind") == "metal_unlit" for a in aud):
                aud = aud + scan_metal_env(s.read_text(), s.name)   # hand-rolled scenes
            rec["akthree_audit"] = aud
            if rec["ok"]:
                rec["native_crops"] = write_native_crops(png, args.scale)
            status ="OK " if rec["ok"] and not rec["page_errors"] else "FAIL"
            warn = len(rec["overflow_warnings"])
            memtxt = ""
            if ms.peak is not None:
                memtxt = "  mem=%.2fGB" % (ms.peak / 1024.0)
                if avail is not None:
                    memtxt += " avail=%.1fGB" % (avail / 1024.0)
            print(f"[{status}] {s.name} -> {png.name}  {rec['render_ms']}ms"
                  f"  warnings={warn}  errors={len(rec['page_errors'])}{memtxt}")
            prior[s.name] = rec
            results.append(rec)
        browser.close()
    shutil.rmtree(resolved_dir, ignore_errors=True)

    merged = [prior[k] for k in sorted(prior.keys())]
    report = {
        "canvas": {"width": args.width, "height": args.height, "scale": args.scale,
                   "px": [int(args.width * args.scale), int(args.height * args.scale)]},
        "slides": merged,
    }
    report_path.write_text(json.dumps(report, indent=2))
    print(f"report -> {report_path}")

    # STALE PNGs (2026-08-14, widened to shared assets 2026-09-14). Every record
    # in the merged report names the source that made it and that source's hash,
    # and since run No.59 the hash of every committed asset that slide loads too.
    # Any slide whose HTML *or library* on disk has moved on since is a PNG that
    # no longer shows what its source says, which is what a `--only` subset
    # quietly produces after an edit lands outside the subset. Announced here so
    # the operator sees it at once; qa.py FAILs on it so it can never reach a
    # reviewer or a ship gate unseen.
    stale = []
    for r in merged:
        why = stale_reasons(r.get("source") or {})
        if why:
            stale.append("%s (%s)" % (r["file"], ", ".join(why)))
    if stale:
        print("STALE: these PNGs no longer match what made them -- %s. Re-render "
              "(drop --only, or add the slide to it) before any review or gate "
              "reads these images." % "; ".join(stale), file=sys.stderr)

    hard_fail = any((not r["ok"]) or r["page_errors"] or r["body_overflow"] for r in results)
    if hard_fail:
        print("HARD FAIL: at least one slide has render errors or body overflow "
              "(see render_report.json)", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

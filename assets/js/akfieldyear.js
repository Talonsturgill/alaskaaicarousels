/* akfieldyear.js -- THE FIELD YEAR, Carousel No.144's deck furniture (2026-12-25).
 *
 * One locked ground camera on one 7,560 px stretch of Interior black spruce
 * muskeg, the year moving through it left to right. Every frame shares the
 * camera, the panorama's far and mid spruce planes (pure functions of global
 * x, so seams are exact), the season seam blend, the black spruce builder and
 * the true-angle wedge. It draws no slide: each frame composes its own hero,
 * its own lower third and its own type. bespoke_check strips <script src> as
 * harness on purpose, the same reasoning as akrail.js and aknight.js.
 *
 *   FY.W, FY.H, FY.HZ (horizon y 790), FY.F (1384 px focal), FY.CAM (1.6 m)
 *   FY.groundY(d) / FY.depth(y) / FY.px(h, d)      camera arithmetic
 *   FY.gx(slide, lx)                               global panorama x
 *   FY.seasonW(lx)                                 {prev, next} seam weights
 *   FY.mix(a, b, t) -> '#rrggbb'                    sRGB lerp, hex in and out
 *   FY.sky(cx, slide, stops, prevStops, nextStops) sky drawn in 4 px columns
 *   FY.plane(slide, k)                              far/mid spruce of plane k
 *   FY.spruce(cx, o)                                one Picea mariana
 *   FY.ground(cx, o)                                per-pixel muskeg ground
 *   FY.wedge(cx, o)                                 the true-angle wedge
 *   FY.lineRects(sel, pad)                          per-line type boxes
 *
 * Deterministic: AK.rng and AK.simplex2 only (noise.js must load first).
 */
(function (global) {
  "use strict";
  var FY = {};
  FY.W = 1080; FY.H = 1350; FY.HZ = 790; FY.F = 1384; FY.CAM = 1.6;
  FY.SEED = 20261225;
  FY.GOLD = "#FFC72C";

  FY.groundY = function (d) { return FY.HZ + FY.F * FY.CAM / d; };
  FY.depth = function (y) { return FY.F * FY.CAM / Math.max(0.5, y - FY.HZ); };
  FY.px = function (h, d) { return FY.F * h / d; };
  FY.gx = function (slide, lx) { return (slide - 1) * 1080 + lx; };

  function hx(h) {
    return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  }
  function toHex(r, g, b) {
    function c(v) { v = Math.max(0, Math.min(255, Math.round(v))); return (v < 16 ? "0" : "") + v.toString(16); }
    return "#" + c(r) + c(g) + c(b);
  }
  FY.mix = function (a, b, t) {
    var A = hx(a), B = hx(b); t = Math.max(0, Math.min(1, t));
    return toHex(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, A[2] + (B[2] - A[2]) * t);
  };
  FY.rgba = function (h, a) { var p = hx(h); return "rgba(" + p[0] + "," + p[1] + "," + p[2] + "," + a + ")"; };
  FY.hx = hx;

  /* Seam weights: inside 120 px of a cut the frame blends halfway toward its
   * neighbour, so both sides of a cut carry the same mixed colour. */
  FY.seasonW = function (lx) {
    return { prev: lx < 120 ? 0.5 * (1 - lx / 120) : 0, next: lx > 960 ? 0.5 * ((lx - 960) / 120) : 0 };
  };
  FY.blendStops = function (lx, stops, prev, next) {
    var w = FY.seasonW(lx);
    return stops.map(function (s, i) {
      var c = s[1];
      var f = Math.pow(Math.max(0, Math.min(1, s[0] / FY.HZ)), 7);
      if (prev && w.prev > 0) c = FY.mix(c, prev[i][1], w.prev * f);
      if (next && w.next > 0) c = FY.mix(c, next[i][1], w.next * f);
      return [s[0], c];
    });
  };

  /* stops: [[y, '#hex'], ...] from top to the horizon and a little below. */
  FY.sky = function (cx, stops, prev, next, y1) {
    y1 = y1 || FY.HZ + 40;
    for (var x = 0; x < FY.W; x += 4) {
      var st = FY.blendStops(x + 2, stops, prev, next);
      var g = cx.createLinearGradient(0, st[0][0], 0, st[st.length - 1][0]);
      var y0 = st[0][0], yN = st[st.length - 1][0];
      st.forEach(function (s) { g.addColorStop((s[0] - y0) / (yN - y0), s[1]); });
      cx.fillStyle = g;
      cx.fillRect(x, 0, 4.6, y1);
    }
  };

  /* The panorama's shared spruce planes. k: 0 far (120 m), 1 mid (30 m),
   * 2 near-mid (14 m). Positions are pure functions of global x. */
  var PLANES = [
    { d: 120, step: 9, keep: 0.82, h: [3.2, 6.5] },
    { d: 30, step: 34, keep: 0.55, h: [3.0, 6.0] },
    { d: 14, step: 120, keep: 0.38, h: [2.4, 5.2] }
  ];
  var planeCache = {};
  FY.plane = function (slide, k, opt) {
    opt = opt || {};
    var P = PLANES[k];
    if (!planeCache[k]) {
      var R = AK.rng(FY.SEED + 101 * (k + 1)), out = [];
      for (var g = -200; g < 7760; g += P.step * (0.6 + 0.8 * R())) {
        var clump = 0.5 + 0.5 * AK.simplex2(g * 0.0021, 3.3 + k);
        if (R() > P.keep * (0.45 + 0.9 * clump)) continue;
        var hm = P.h[0] + (P.h[1] - P.h[0]) * R();
        out.push({ gx: g, hm: hm, seed: (FY.SEED + k * 7919 + Math.round(g)) >>> 0, d: P.d * (0.92 + 0.16 * R()) });
      }
      planeCache[k] = out;
    }
    var x0 = (slide - 1) * 1080;
    return planeCache[k].filter(function (t) { return t.gx > x0 - 120 && t.gx < x0 + 1200; })
      .map(function (t) {
        return { x: t.gx - x0, base: FY.groundY(t.d), h: FY.px(t.hm, t.d), seed: t.seed, d: t.d, hm: t.hm };
      });
  };

  /* ONE BLACK SPRUCE. A narrow ragged spire about 1:7, a thin stem carrying
   * short drooping boughs, each bough a CLUMP of overlapping needle tufts (filled
   * jittered ellipses, never strokes) that sag toward an upturned tip, ragged
   * gaps, a dense club top-knot in the top 15 percent and a low skirt layering
   * onto the ground. Backlit: the silhouette is laid in rim colour and the body
   * drawn over it shifted away from the light, so every edge facing the sun
   * keeps a thin rim. Optional snow caps (winter) and rime ticks (07).
   *   o = {x, base, h, seed, col, rim, rimA, rimOff, snow, snowA, rime, detail, lean}
   * Returns the silhouette's bounding box. */
  FY.spruce = function (cx, o) {
    var R = AK.rng(o.seed >>> 0);
    var x = o.x, base = o.base, h = o.h, top = base - h;
    var hw = h / (o.slim || 15);
    var detail = o.detail == null ? 1 : o.detail;
    var n = Math.max(6, Math.min(70, Math.round(h / (6.5 / detail))));
    var lean = o.lean || 0;
    var col = o.col || "#1B2620";
    function trunkX(t) { return x + lean * h * t * t + (AK.simplex2(t * 5, o.seed % 31) * h * 0.004); }
    var tufts = [];      // [x, y, rx, ry, rot]
    var minR = Math.max(0.9, h / 420);
    for (var i = 0; i < n; i++) {
      var t = 0.04 + 0.78 * (i / (n - 1)) + (R() - 0.5) * (0.7 / n);
      var ty = base - h * t;
      var prof = (0.5 + 0.5 * Math.pow(1 - t, 1.1)) * (0.45 + 0.8 * R());
      if (R() < 0.16 && t > 0.18 && t < 0.78) prof *= 0.3;      // ragged gaps
      if (t < 0.07) prof *= 1.2;                               // skirt
      for (var s = -1; s <= 1; s += 2) {
        if (R() < 0.15 && t > 0.15) continue;
        var L = hw * prof * (0.7 + 0.6 * R()) * 1.35;
        if (L < minR * 1.5) continue;
        var droop = (0.30 + 0.35 * R()) * (t < 0.09 ? 1.5 : 1);
        var k = Math.max(2, Math.round(L / Math.max(2.2, h / 160)));
        var x0 = trunkX(t);
        for (var j = 0; j < k; j++) {
          var u = (j + 0.5) / k;
          var sag = droop * L * (u * u * 0.9) - (u > 0.82 ? (u - 0.82) * L * 0.5 : 0);  // upturned tip
          var r = Math.max(minR, (L * 0.28) * (1.05 - 0.55 * u) * (0.75 + 0.5 * R()));
          tufts.push([x0 + s * L * u, ty + sag + (R() - 0.5) * r * 0.6, r * (1.1 + 0.4 * R()), r * (0.55 + 0.3 * R()),
                      s * (0.25 + droop * 0.8 * u)]);
        }
      }
      // a few tufts clinging to the stem itself
      if (R() < 0.6) tufts.push([trunkX(t) + (R() - 0.5) * hw * 0.2, ty, hw * 0.18 + minR, hw * 0.12 + minR * 0.7, 0]);
    }
    // the club top-knot: a dense cluster
    var kn = Math.max(7, Math.round(16 * detail));
    for (var q = 0; q < kn; q++) {
      var tq = 0.79 + 0.18 * (q / (kn - 1)) + (R() - 0.5) * 0.025;
      var bulge = Math.sin(Math.PI * (tq - 0.77) / 0.22);
      var kr = hw * (0.16 + 0.22 * bulge) * (0.8 + 0.4 * R()) + minR;
      tufts.push([trunkX(tq) + (R() - 0.5) * hw * 0.5 * bulge, base - h * tq, kr * 1.05, kr * 0.85, (R() - 0.5) * 0.8]);
    }
    function silhouette(dx, dy) {
      cx.beginPath();
      var sw = Math.max(0.7, h / 300);
      cx.moveTo(x - sw + dx, base + 2 + dy);
      cx.lineTo(trunkX(1) - 0.3 + dx, top + dy);
      cx.lineTo(trunkX(1) + 0.3 + dx, top + dy);
      cx.lineTo(x + sw + dx, base + 2 + dy);
      cx.closePath();
      tufts.forEach(function (f) {
        cx.moveTo(f[0] + dx + f[2], f[1] + dy);
        cx.ellipse(f[0] + dx, f[1] + dy, f[2], f[3], f[4], 0, 6.2832);
      });
      cx.fill("nonzero");
    }
    cx.save();
    if (o.alpha != null) cx.globalAlpha = o.alpha;
    if (o.rim) {
      var ro = o.rimOff == null ? Math.max(0.8, Math.min(2.2, h / 380)) : o.rimOff;
      cx.fillStyle = FY.rgba(o.rim, o.rimA == null ? 0.9 : o.rimA);
      silhouette(0, 0);
      cx.fillStyle = col;
      silhouette(ro * 0.35, ro);
    } else {
      cx.fillStyle = col;
      silhouette(0, 0);
    }
    if (o.snow) {
      cx.fillStyle = FY.rgba(o.snow, o.snowA == null ? 0.9 : o.snowA);
      tufts.forEach(function (f) {
        if (R() > (o.snowK == null ? 0.45 : o.snowK) || f[2] < minR * 1.6) return;
        cx.beginPath();
        cx.ellipse(f[0], f[1] - f[3] * 0.45, f[2] * 0.85, f[3] * 0.5, f[4], Math.PI * 1.02, Math.PI * 1.98);
        cx.closePath(); cx.fill();
      });
    }
    if (o.rime) {
      cx.strokeStyle = FY.rgba(o.rime, 0.8); cx.lineWidth = 0.8;
      tufts.forEach(function (f) {
        if (R() > 0.6) return;
        var bx = f[0] + (R() - 0.5) * f[2], by = f[1] - f[3] * 0.8;
        cx.beginPath(); cx.moveTo(bx, by); cx.lineTo(bx + (R() - 0.5) * 1.6, by - 1 - 1.8 * R()); cx.stroke();
      });
    }
    cx.restore();
    return { x0: x - hw * 1.6, x1: x + hw * 1.6, top: top, base: base };
  };

  /* THE MUSKEG GROUND, per pixel. A screen-space height field continuous in
   * global x at every depth (xw = gx * d / F), shaded by the frame's one sun
   * and fogged toward the horizon. o = {slide, y0, y1, lit, lee, far, fog,
   * sunEl (deg), amp, freq, seed, warm (spec col), spec, blend:{prev,next}} */
  FY.ground = function (cx, o) {
    var y0 = Math.max(o.y0, FY.HZ + 1), y1 = o.y1 || FY.H;
    var dpr = 2, Wd = FY.W * dpr, Hd = Math.ceil((y1 - y0) * dpr);
    var img = cx.createImageData(Wd, Hd), D = img.data;
    var el = (o.sunEl || 10) * Math.PI / 180;
    var Ly = Math.sin(el), Lz = Math.cos(el);
    var amp = o.amp == null ? 0.22 : o.amp, fq = o.freq || 0.55;
    var seed = o.seed || FY.SEED;
    var off = (o.slide - 1) * 1080;
    var lit = hx(o.lit), lee = hx(o.lee), fog = hx(o.fog || o.far);
    var prevC = o.blend && o.blend.prev, nextC = o.blend && o.blend.next;
    function H(xw, z) {
      return amp * (AK.simplex2(xw * fq, z * fq + seed % 97) * 0.7 +
                    AK.simplex2(xw * fq * 2.3 + 5.1, z * fq * 2.3) * 0.3);
    }
    var cols = new Array(Wd);
    for (var i = 0; i < Wd; i++) {
      var lx = i / dpr, w = FY.seasonW(lx), L = lit, E = lee;
      if (prevC && w.prev) { L = hx(FY.mix(o.lit, prevC.lit, w.prev)); E = hx(FY.mix(o.lee, prevC.lee, w.prev)); }
      if (nextC && w.next) { L = hx(FY.mix(o.lit, nextC.lit, w.next)); E = hx(FY.mix(o.lee, nextC.lee, w.next)); }
      cols[i] = [L, E];
    }
    for (var j = 0; j < Hd; j++) {
      var y = y0 + j / dpr, d = FY.depth(y);
      var fogT = Math.min(1, Math.pow(Math.max(0, (40 - Math.min(40, (y - FY.HZ))) / 40), 1.6) * (o.fogK == null ? 0.85 : o.fogK) + (d > 60 ? 0.25 : 0));
      var e = Math.max(0.01, 0.002 * d);
      for (var ii = 0; ii < Wd; ii++) {
        var gxx = off + ii / dpr, xw = gxx * d / FY.F, z = d;
        var h0 = H(xw, z);
        var dx = (H(xw + e, z) - h0) / e, dz = (H(xw, z + e) - h0) / e;
        var nl = Math.sqrt(dx * dx + 1 + dz * dz);
        var lam = Math.max(0, (Ly - dz * Lz) / nl);      // light from ahead and above
        var tt = Math.min(1, lam * (o.gain || 1.6));
        var c = cols[ii], p = (j * Wd + ii) * 4;
        var r = c[1][0] + (c[0][0] - c[1][0]) * tt, g = c[1][1] + (c[0][1] - c[1][1]) * tt, b = c[1][2] + (c[0][2] - c[1][2]) * tt;
        r += (fog[0] - r) * fogT; g += (fog[1] - g) * fogT; b += (fog[2] - b) * fogT;
        D[p] = r; D[p + 1] = g; D[p + 2] = b; D[p + 3] = 255;
      }
    }
    var t = cx.getTransform();
    cx.setTransform(1, 0, 0, 1, 0, 0);
    cx.putImageData(img, 0, Math.round(y0 * dpr));
    cx.setTransform(t);
  };

  /* THE TRUE-ANGLE WEDGE. A flat screen-space overlay, never in perspective,
   * so the angle on the page is the true angle. Two tapered rays from one
   * vertex (lower ray horizontal, upper ray rising at ang), a fill, an edge.
   *   o = {vx, vy, r, ang, fill: alpha|0, edge: px, ray: '#hex'|null,
   *        taper: [w0, w1], dash: [..]|null, hatch: {step, angDeg, alpha}|null,
   *        arc: bool}
   * Returns {upper, lower, actual}: actual is the angle MEASURED from the
   * drawn ray endpoints, for __akAssert. */
  FY.wedge = function (cx, o) {
    var vx = o.vx, vy = o.vy, r = o.r, a = o.ang;
    var lower = [vx + r, vy], upper = [vx + r * Math.cos(a), vy - r * Math.sin(a)];
    var gold = o.color || FY.GOLD;
    cx.save();
    function sector() {
      cx.beginPath(); cx.moveTo(vx, vy); cx.lineTo(lower[0], lower[1]);
      cx.arc(vx, vy, r, 0, -a, true); cx.closePath();
    }
    if (o.fill) { sector(); cx.fillStyle = FY.rgba(gold, o.fill); cx.fill(); }
    if (o.hatch) {
      cx.save(); sector(); cx.clip();
      cx.strokeStyle = FY.rgba(gold, o.hatch.alpha || 0.6); cx.lineWidth = o.hatch.w || 1.4;
      var st = o.hatch.step || 5, an = (o.hatch.angDeg || 45) * Math.PI / 180;
      var ca = Math.cos(an), sa = Math.sin(an);
      cx.beginPath();
      for (var k = -r * 1.5; k < r * 1.5; k += st) {
        cx.moveTo(vx + k * sa - r * ca, vy - k * ca - r * sa);
        cx.lineTo(vx + k * sa + r * 1.2 * ca, vy - k * ca + r * 1.2 * sa);
      }
      cx.stroke(); cx.restore();
    }
    if (o.edge) {
      cx.strokeStyle = gold; cx.lineWidth = o.edge;
      if (o.dash) cx.setLineDash(o.dash);
      cx.beginPath(); cx.moveTo(lower[0], lower[1]); cx.lineTo(vx, vy); cx.lineTo(upper[0], upper[1]);
      if (o.arc !== false) cx.arc(vx, vy, r, -a, 0, false);
      cx.stroke(); cx.setLineDash([]);
    }
    if (o.ray) {
      var tw = o.taper || [2, 4];
      [lower, upper].forEach(function (e) {
        var dx = e[0] - vx, dy = e[1] - vy, l = Math.hypot(dx, dy), nx = -dy / l, ny = dx / l;
        cx.beginPath();
        cx.moveTo(vx + nx * tw[0] / 2, vy + ny * tw[0] / 2);
        cx.lineTo(e[0] + nx * tw[1] / 2, e[1] + ny * tw[1] / 2);
        cx.lineTo(e[0] - nx * tw[1] / 2, e[1] - ny * tw[1] / 2);
        cx.lineTo(vx - nx * tw[0] / 2, vy - ny * tw[0] / 2);
        cx.closePath(); cx.fillStyle = o.ray; cx.fill();
      });
    }
    cx.restore();
    var actual = Math.atan2(vy - upper[1], upper[0] - vx) - Math.atan2(vy - lower[1], lower[0] - vx);
    return { upper: upper, lower: lower, actual: actual };
  };

  /* Per-line type boxes (after fonts.ready). */
  FY.lineRects = function (sel, pad) {
    pad = pad || 0;
    var out = [];
    document.querySelectorAll(sel).forEach(function (el) {
      var rg = document.createRange(); rg.selectNodeContents(el);
      Array.prototype.forEach.call(rg.getClientRects(), function (r) {
        if (r.width > 2 && r.height > 2) out.push([r.left - pad, r.top - pad, r.width + 2 * pad, r.height + 2 * pad]);
      });
    });
    return out;
  };

  global.FY = FY;
})(typeof window !== "undefined" ? window : globalThis);

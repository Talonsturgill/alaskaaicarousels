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
 *   FY.dome / FY.cushion / FY.treeWell / FY.farBand  modelled masses (Phase 8)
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
      // o.varied (craft cycle 2026-12-25, opt-in): Picea mariana, not a stack of
      // discs. Tier spacing, length and droop vary much more, with more bare gaps.
      var vr = !!o.varied;
      var t = 0.04 + 0.78 * (i / (n - 1)) + (R() - 0.5) * ((vr ? 1.7 : 0.7) / n);
      var ty = base - h * t;
      var prof = (0.5 + 0.5 * Math.pow(1 - t, 1.1)) * (vr ? (0.22 + 0.95 * R()) : (0.45 + 0.8 * R()));
      if (R() < (vr ? 0.28 : 0.16) && t > 0.18 && t < 0.78) prof *= 0.3;      // ragged gaps
      if (t < 0.07) prof *= 1.2;                               // skirt
      for (var s = -1; s <= 1; s += 2) {
        if (R() < 0.15 && t > 0.15) continue;
        var L = hw * prof * (0.7 + 0.6 * R()) * 1.35;
        if (L < minR * 1.5) continue;
        var droop = (vr ? (0.3 + 0.8 * R()) : (0.30 + 0.35 * R())) * (t < 0.09 ? 1.5 : 1);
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
    // o.skirt: the lowest boughs rest ON the snow and hide the stem foot
    if (o.skirt) {
      for (var sk = 0; sk < 4; sk++) {
        var st = 0.006 + 0.04 * sk / 3;
        for (var ss = -1; ss <= 1; ss += 2) {
          var SL = hw * (0.95 + 0.4 * R()) * 1.35 * (1 - sk * 0.08), kk = Math.max(3, Math.round(SL / Math.max(2.2, h / 160)));
          for (var jj = 0; jj < kk; jj++) {
            var uu = (jj + 0.5) / kk, rr = Math.max(minR, SL * 0.22 * (1.05 - 0.5 * uu) * (0.75 + 0.5 * R()));
            var yy = Math.min(base - rr * (0.5 - 0.9 * R()), base - h * st + SL * 0.45 * uu * uu);
            tufts.push([trunkX(st) + ss * SL * uu, yy, rr * 1.25, rr * 0.6, ss * 0.35]);
          }
        }
      }
    }
    // the club top-knot: a dense cluster
    var big = Math.max(1, h / 320), kn = Math.max(7, Math.round(16 * detail * big));
    for (var q = 0; q < kn; q++) {
      var tq = 0.79 + 0.18 * (q / (kn - 1)) + (R() - 0.5) * 0.025;
      var bulge = Math.sin(Math.PI * (tq - 0.77) / 0.22);
      var kr = (hw * (0.16 + 0.22 * bulge) * (0.8 + 0.4 * R())) / Math.sqrt(big) + minR;
      tufts.push([trunkX(tq) + (R() - 0.5) * hw * 0.7 * bulge, base - h * tq, kr * (0.9 + 0.5 * R()), kr * (0.55 + 0.3 * R()), (R() - 0.5) * 1.2]);
    }
    function silhouette(dx, dy) { silhouettePath(dx, dy); cx.fill("nonzero"); }
    function silhouettePath(dx, dy) {
      cx.beginPath();
      var sw = Math.max(0.7, h / 300);
      var sb = o.skirt ? -h * 0.03 : 2;     // a skirted tree hides its stem foot (no drip under the skirt)
      cx.moveTo(x - sw + dx, base + sb + dy);
      cx.lineTo(trunkX(1) - 0.3 + dx, top + dy);
      cx.lineTo(trunkX(1) + 0.3 + dx, top + dy);
      cx.lineTo(x + sw + dx, base + sb + dy);
      cx.closePath();
      tufts.forEach(function (f) {
        cx.moveTo(f[0] + dx + f[2], f[1] + dy);
        cx.ellipse(f[0] + dx, f[1] + dy, f[2], f[3], f[4], 0, 6.2832);
      });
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
    if (o.needles) {
      // o.needles (craft cycle, opt-in): short needle ticks off the LOWER edge of
      // every sizable bough pad, in the body colour, so the edge reads as
      // needles and not as a smooth ellipse. Own rng: the tree's shape is unchanged.
      var NR = AK.rng((o.seed * 7 + 3) >>> 0);
      cx.strokeStyle = col; cx.lineWidth = Math.max(0.6, h / 700); cx.lineCap = "round";
      cx.beginPath();
      tufts.forEach(function (f) {
        if (f[2] < minR * 2.2) return;
        var m = Math.round(f[2] / 1.6), cr = Math.cos(f[4]), sr = Math.sin(f[4]);
        for (var q = 0; q < m; q++) {
          var a = Math.PI * (0.08 + 0.84 * NR()), ex = Math.cos(a) * f[2], ey = Math.sin(a) * f[3];
          var px = f[0] + ex * cr - ey * sr, py = f[1] + ex * sr + ey * cr;
          var tl = (1.2 + 2.6 * NR()) * Math.max(1, h / 500), ta = a + (NR() - 0.5) * 0.6 + f[4];
          cx.moveTo(px - Math.cos(ta) * 0.8, py - Math.sin(ta) * 0.8); cx.lineTo(px + Math.cos(ta) * tl * 0.6, py + Math.abs(Math.sin(ta)) * tl);
        }
      });
      cx.stroke();
    }
    if (o.frost) {
      // round 3 (07): frost ONLY on the upper edges. Inside the body's own
      // silhouette, a pale band of o.frost.w px is left between the rim and
      // the body by refilling the body shifted down, so no frost mark ever
      // crosses a pad face. o.frost = {col, a, w}
      var fo = o.frost, fr = o.rim ? (o.rimOff == null ? Math.max(0.8, Math.min(2.2, h / 380)) : o.rimOff) : 0;
      cx.save(); silhouettePath(fr * 0.35, fr); cx.clip();
      cx.fillStyle = FY.rgba(fo.col, fo.a == null ? 0.5 : fo.a); cx.fillRect(x - h, top - 10, h * 2, h + 20);
      cx.fillStyle = col; silhouette(fr * 0.35, fr + (fo.w || 3));
      cx.restore();
    }
    if (o.snow) {
      // round 3: each cap is ONE soft crescent lying level on the top of its
      // own tuft (rotation damped, so caps never cross), clipped to that tuft,
      // lit on top and falling toward o.snowLee at its lower edge, no dark band
      // and no outline. Round 2's tilted two-tone slivers crossed as scratches.
      var sa = o.snowA == null ? 0.9 : o.snowA, sLee = o.snowLee || FY.mix(o.snow, col, 0.35);
      tufts.forEach(function (f) {
        if (R() > (o.snowK == null ? 0.45 : o.snowK) || f[2] < minR * 1.8) return;
        var rot = f[4] * 0.2, cy = f[1] - f[3] * 0.25, cw = f[2] * (0.72 + 0.2 * R()), ch = Math.max(0.8, f[3] * 0.42);
        // o.capBreak (craft cycle, opt-in): caps break into irregular PARTIAL
        // crescents, off centre, some thin, some boughs left bare
        var a0 = Math.PI, a1 = 2 * Math.PI, ox = 0;
        if (o.capBreak) {
          if (R() < 0.45) return;
          a0 = Math.PI + R() * 0.9; a1 = 2 * Math.PI - R() * 0.9; ox = (R() - 0.5) * f[2] * 0.5;
          cw *= 0.35 + 0.55 * R(); ch *= 0.35 + 0.6 * R();
        }
        cx.save(); cx.beginPath(); cx.ellipse(f[0], f[1], f[2], f[3], f[4], 0, 6.2832); cx.clip();
        var sg = cx.createLinearGradient(0, cy - ch, 0, cy + ch * 0.5);
        sg.addColorStop(0, FY.rgba(o.snow, sa)); sg.addColorStop(1, FY.rgba(sLee, sa * 0.85));
        cx.fillStyle = sg; cx.beginPath();
        cx.ellipse(f[0] + ox, cy, cw, ch, rot, a0, a1);
        cx.ellipse(f[0] + ox, cy, cw, ch * 0.35, rot, a1, a0, true);
        cx.closePath(); cx.fill(); cx.restore();
      });
    }
    if (o.hoar) {
      // hoarfrost: a thin soft coat riding the UPPER edge of each bough pad
      // only (clipped to the pad, a 3 to 5 px band), windward side heavier
      var ha = o.hoarA == null ? 0.35 : o.hoarA, wind = o.windward == null ? -1 : o.windward;
      cx.save(); cx.filter = "blur(" + (o.hoarBlur == null ? 1.2 : o.hoarBlur) + "px)";
      tufts.forEach(function (f) {
        if (f[2] < minR * 2.2 || R() < 0.4) return;
        var side = (f[0] - x) * wind > 0 ? 1.3 : 0.7;
        var band = Math.min(3.5, Math.max(1.5, f[3] * 0.3));
        cx.save(); cx.beginPath(); cx.ellipse(f[0], f[1], f[2], f[3], f[4], 0, 6.2832); cx.clip();
        cx.fillStyle = FY.rgba(o.hoar, Math.min(0.9, ha * side));
        cx.beginPath(); cx.ellipse(f[0], f[1] - f[3] * 0.15, f[2] * 1.02, f[3], f[4], Math.PI, 0);
        cx.ellipse(f[0], f[1] - f[3] * 0.15 + band, f[2] * 1.02, f[3], f[4], 0, Math.PI, true);
        cx.closePath(); cx.fill(); cx.restore();
      });
      cx.restore();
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


  /* ---- MODELLED MASSES (Phase 8 round 1, 2026-12-25) ----------------------
   * Round 1's critics named one failure on every frame: snow domes, tussocks
   * and sphagnum cushions drawn as an outline filled with one vertical ramp,
   * which reads as a pancake, a basket or a granite slab whatever the outline.
   * These builders shade the FORM instead: every device pixel inside a mass
   * gets a surface normal from the shape's own geometry (an ellipsoid dome or a
   * surface of revolution), lit by the frame's one light, with a bump field for
   * the material, and the base is blended into whatever ground is already on
   * the canvas (read back, never a fixed plate colour). No strokes, no rings. */
  function clamp01(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function sstep(a, b, v) { var t = clamp01((v - a) / (b - a)); return t * t * (3 - 2 * t); }
  function norm3(v) { var l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  function devBox(cx, x0, y0, x1, y1) {
    var t = cx.getTransform(), s = t.a || 1;
    var X0 = Math.max(0, Math.floor(x0 * s + t.e)), Y0 = Math.max(0, Math.floor(y0 * s + t.f));
    var X1 = Math.min(cx.canvas.width, Math.ceil(x1 * s + t.e)), Y1 = Math.min(cx.canvas.height, Math.ceil(y1 * s + t.f));
    return { X0: X0, Y0: Y0, w: X1 - X0, h: Y1 - Y0, s: s, e: t.e, f: t.f };
  }
  /* shade(n) -> [r,g,b] from a unit normal (x right, y up, z to camera). */
  function shader(o) {
    var L = norm3(o.light || [-0.5, 0.6, 0.35]);
    var lit = hx(o.lit), body = hx(o.body || FY.mix(o.lit, o.lee, 0.5)), lee = hx(o.lee);
    var rim = o.rim ? hx(o.rim) : null, rimK = o.rimK == null ? 0.7 : o.rimK;
    var back = o.backlit ? 1 : 0;
    return function (n) {
      var lam = Math.max(0, n[0] * L[0] + n[1] * L[1] + n[2] * L[2]);
      var sky = 0.5 + 0.5 * n[1];
      var c0 = lee, c1 = body, t = clamp01(sky * 0.9 + lam * 0.4);
      var r = c0[0] + (c1[0] - c0[0]) * t, g = c0[1] + (c1[1] - c0[1]) * t, b = c0[2] + (c1[2] - c0[2]) * t;
      var k = Math.pow(lam, 1.4);
      r += (lit[0] - r) * k; g += (lit[1] - g) * k; b += (lit[2] - b) * k;
      if (rim) {
        // a rim only where the surface turns away from the camera AND faces the light
        var edge = Math.pow(1 - Math.max(0, n[2]), 3);
        var face = back ? clamp01(0.35 + n[1] * 0.8 + n[0] * L[0]) : clamp01(n[0] * L[0] + n[1] * L[1]);
        var q = clamp01(edge * face * rimK * 1.6);
        r += (rim[0] - r) * q; g += (rim[1] - g) * q; b += (rim[2] - b) * q;
      }
      return [r, g, b];
    };
  }

  /* FY.dome: a buried tussock or drift under snow, seen from 1.6 m.
   *   o = {x, y (base centre), rx, ry (height), seed, lit, body, lee,
   *        light, rim, rimK, backlit, lobes (1|2), bump (0..1), melt (base
   *        blend 0..0.4), cast: {col, a, dx (+right), len}}
   * The profile is an uneven 1 or 2 lobed curve (never a flat top), the
   * shading is per pixel from an ellipsoid normal plus a lumpy bump, and the
   * base melts into the snow already drawn. Returns {x0,x1,top,base}. */
  FY.dome = function (cx, o) {
    var x = o.x, y = o.y, rx = o.rx, ry = o.ry;
    if (rx < 1) return null;
    var R = AK.rng((o.seed || 1) >>> 0), nz = R() * 50, lobes = o.lobes || (R() < 0.4 ? 2 : 1);
    var skew = (R() - 0.5) * 0.5, lobeP = 0.3 + R() * 0.4, pw = o.pw || (0.62 + R() * 0.35);
    var melt = o.melt == null ? 0.22 : o.melt, bump = o.bump == null ? 0.5 : o.bump;
    function hgt(u) {          // u in [-1,1]
      var a = 1 - u * u; if (a <= 0) return 0;
      var hh = Math.pow(a, pw) * (1 + skew * u);
      if (lobes === 2) hh *= 0.78 + 0.22 * Math.abs(Math.cos((u * 0.5 + 0.5 - lobeP) * Math.PI * 1.6));
      hh *= 1 + 0.07 * AK.simplex2(u * 2.6 + nz, 3.1);
      return hh;
    }
    if (o.cast) {
      var cs = o.cast, cl = cs.len == null ? 0.7 : cs.len;
      cx.save(); cx.translate(x + (cs.dx == null ? 0.35 : cs.dx) * rx, y + ry * 0.04); cx.scale(1, 0.2);
      var cg = cx.createRadialGradient(0, 0, 0, 0, 0, rx * (0.8 + cl));
      cg.addColorStop(0, FY.rgba(cs.col, cs.a == null ? 0.45 : cs.a)); cg.addColorStop(0.55, FY.rgba(cs.col, (cs.a == null ? 0.45 : cs.a) * 0.4));
      cg.addColorStop(1, FY.rgba(cs.col, 0));
      cx.fillStyle = cg; cx.beginPath(); cx.arc(0, 0, rx * (0.8 + cl), 0, 6.2832); cx.fill(); cx.restore();
    }
    var top = y - ry * 1.6, bot = y + ry * melt + 1;
    var B = devBox(cx, x - rx - 2, top, x + rx + 2, bot);
    if (B.w < 1 || B.h < 1) return null;
    var img = cx.getImageData(B.X0, B.Y0, B.w, B.h), D = img.data, sh = shader(o);
    var bs = Math.max(3, Math.min(16, rx * (o.bumpScale || 0.45)));     // bump cell in design px
    for (var j = 0; j < B.h; j++) {
      var py = (B.Y0 + j + 0.5 - B.f) / B.s, w = (y - py) / ry;
      for (var i = 0; i < B.w; i++) {
        var pxx = (B.X0 + i + 0.5 - B.e) / B.s, u = (pxx - x) / rx;
        if (u <= -1 || u >= 1) continue;
        var hu = hgt(u); if (hu <= 0) continue;
        var cov = clamp01((hu - w) * ry * B.s);                 // AA on the crest
        cov *= clamp01((1 - Math.abs(u)) * rx * B.s);
        var a = cov * sstep(-melt, melt * 0.6, w);               // the base melts into the snow
        if (a <= 0.003) continue;
        var wv = Math.max(0, w) / hu, zz = 1 - u * u - wv * wv;
        var n = [u, wv * 0.9 + 0.1, Math.sqrt(Math.max(0.03, zz))];
        if (bump) {
          var bx = pxx / bs, by = py / bs;
          var e1 = AK.simplex2(bx + nz, by), e2 = AK.simplex2(bx + nz + 0.3, by), e3 = AK.simplex2(bx + nz, by + 0.3);
          n[0] += (e2 - e1) * bump * 1.2; n[1] -= (e3 - e1) * bump * 1.2;
        }
        n = norm3(n);
        var c = sh(n), p = (j * B.w + i) * 4;
        var ao = 0.62 + 0.38 * sstep(-0.05, 0.4, w);           // occlusion where the dome meets the snow
        c[0] *= ao; c[1] *= ao; c[2] *= ao;
        D[p] += (c[0] - D[p]) * a; D[p + 1] += (c[1] - D[p + 1]) * a; D[p + 2] += (c[2] - D[p + 2]) * a;
      }
    }
    cx.putImageData(img, B.X0, B.Y0);
    return { x0: x - rx, x1: x + rx, top: y - ry, base: y };
  };

  /* FY.cushion: a tussock pedestal or sphagnum hummock as a surface of
   * revolution. Narrow at the base (waist), widest at belly height, a rounded
   * crown, an optional lean. Normals come from the profile, so the sun face,
   * the lee face and the crown model across the form. Material bump:
   *   'fiber' slumped curved leaf-base ribbons that follow the bulge
   *   'moss'  clustered capitulum rosettes, lighter on the upper half
   *   o = {x, base, R (half width at belly), H, seed, lit, body, lee, foot,
   *        light, rim, rimK, waist, belly, lean, tex, texK, cellPx, melt}
   * foot is the colour the lowest 14 percent darkens toward (wet base or
   * moss contact). Returns {x0,x1,top,base}. */
  FY.cushion = function (cx, o) {
    var X = o.x, base = o.base, Rr = o.R, Hh = o.H;
    var Rn = AK.rng((o.seed || 7) >>> 0), nz = Rn() * 60;
    var waist = o.waist == null ? 0.72 : o.waist, tb = o.belly == null ? 0.55 : o.belly, lean = o.lean || 0;
    var melt = o.melt == null ? 0.06 : o.melt, texK = o.texK == null ? 1 : o.texK;
    var foot = o.foot ? hx(o.foot) : null, sh = shader(o);
    var cell = o.cellPx || Math.max(2, Rr * 0.07);
    var asym = (Rn() - 0.5) * 0.16;
    function rad0(t) {
      var r;
      if (t <= tb) r = waist + (1 - waist) * Math.sin(Math.PI / 2 * t / tb);
      else { var q = (t - tb) / (1 - tb); r = o.dome ? Math.sqrt(Math.max(0, 1 - q * q)) : Math.sqrt(Math.max(0, 1 - q * q * q * 0.85 - q * 0.15)); }
      return Rr * r;
    }
    // the silhouette carries a slow wobble; the NORMAL reads the clean profile,
    // so the wobble never turns into horizontal shading bands
    function rad(t) { return rad0(t) * (1 + 0.05 * AK.simplex2(t * 3 + nz, 1.7)); }
    function cxt(t) { return X + lean * Hh * t; }
    var B = devBox(cx, X - Rr * 1.15 - Math.abs(lean) * Hh, base - Hh - 2, X + Rr * 1.15 + Math.abs(lean) * Hh, base + Hh * melt + 1);
    if (B.w < 1 || B.h < 1) return null;
    var img = cx.getImageData(B.X0, B.Y0, B.w, B.h), D = img.data, dt = 0.01;
    for (var j = 0; j < B.h; j++) {
      var py = (B.Y0 + j + 0.5 - B.f) / B.s, t = (base - py) / Hh;
      if (t > 1 || t < -melt) continue;
      var tc = Math.max(0, t), r = rad(tc), rp = (rad0(Math.min(1, tc + dt)) - rad0(Math.max(0, tc - dt))) / (2 * dt * Hh);
      if (r <= 0.3) continue;
      var c0 = cxt(tc);
      for (var i = 0; i < B.w; i++) {
        var pxx = (B.X0 + i + 0.5 - B.e) / B.s;
        var sgn = pxx < c0 ? -1 : 1, rg = o.rag ? 1 + o.rag * (AK.simplex2(t * 26 + nz, sgn * 3.3) * 0.7 + AK.simplex2(t * 61 + nz, sgn * 7.1) * 0.3) : 1;
        var u = (pxx - c0) / (r * rg * (1 + asym * sgn));
        if (u <= -1 || u >= 1) continue;
        var cov = clamp01((1 - Math.abs(u)) * r * B.s * 0.9);
        if (t > 0.9) cov *= clamp01((1 - t) * Hh * B.s + (1 - Math.abs(u)) * 2);
        var a = cov * sstep(-melt, melt + 0.01, t);
        if (o.baseCurve) { var bcu = o.baseCurve * u * u; a *= sstep(bcu - 0.01, bcu + 0.05, t); }   // the base curves under
        if (a <= 0.003) continue;
        var sz = Math.sqrt(1 - u * u), n = [u, -rp * 1.0 + 0.05, sz], tex = 0;
        if (o.tex === "fiber") {
          // ribbons: high frequency across the form, slumping outward with height
          // shaggy dead leaf bases: short irregular streaks hanging off the
          // crown, fanning a little outward with depth, never a regular weave
          var ph = Math.asin(u) * (0.8 + 0.5 * (1 - t)) + lean * t * 2;
          var f = AK.simplex2(ph * 7 + nz, t * 3.4) * 0.6 + AK.simplex2(ph * 17 + nz + 4.1, t * 7.5) * 0.4;
          var clumpF = AK.simplex2(ph * 2.2 + nz, t * 1.3);
          n[0] += f * 0.35 * texK; tex = (f * 0.09 + clumpF * 0.07) * texK;
        } else if (o.tex === "moss") {
          // capitula: a jittered cell lattice, each cell a tiny lit dome (the
          // rosette head), crevices dark between them, caps lighter up top
          var mx = pxx / cell, my = py / (cell * 0.8), ci = Math.floor(mx), cj = Math.floor(my), bd = 9, bdx = 0, bdy = 0;
          for (var qi = -1; qi <= 1; qi++) for (var qj = -1; qj <= 1; qj++) {
            var hi = ci + qi, hj = cj + qj, h1 = Math.sin(hi * 127.1 + hj * 311.7 + nz) * 43758.5453, h2 = Math.sin(hi * 269.5 + hj * 183.3 + nz) * 43758.5453;
            var ox = hi + 0.5 + 0.7 * (h1 - Math.floor(h1) - 0.5), oy = hj + 0.5 + 0.7 * (h2 - Math.floor(h2) - 0.5);
            var ddx = mx - ox, ddy = my - oy, dd = ddx * ddx + ddy * ddy;
            if (dd < bd) { bd = dd; bdx = ddx; bdy = ddy; }
          }
          var dr = Math.sqrt(bd) / 0.62, dome = clamp01(1 - dr * dr);
          n[0] += bdx * 1.4 * texK * dome; n[1] -= bdy * 1.4 * texK * dome;
          var up = 0.4 + 0.6 * clamp01(t * 1.3);
          tex = ((dome > 0 ? 0.05 + 0.12 * dome * up : 0) - 0.16 * (1 - sstep(0.75, 1.0, 1 - dr * 0.8))) * texK;
        }
        n = norm3(n);
        var c = sh(n);
        if (tex) { c[0] *= 1 + tex; c[1] *= 1 + tex; c[2] *= 1 + tex; }
        if (foot) { var fk = (1 - sstep(0, o.footH || 0.16, t)) * (o.footK || 0.75); c[0] += (foot[0] - c[0]) * fk; c[1] += (foot[1] - c[1]) * fk; c[2] += (foot[2] - c[2]) * fk; }
        var p = (j * B.w + i) * 4;
        D[p] += (c[0] - D[p]) * a; D[p + 1] += (c[1] - D[p + 1]) * a; D[p + 2] += (c[2] - D[p + 2]) * a;
      }
    }
    cx.putImageData(img, B.X0, B.Y0);
    return { x0: X - Rr, x1: X + Rr, top: base - Hh, base: base };
  };

  /* FY.treeWell: the hollow a spruce holds open in the snow, drawn BEFORE the
   * tree. A filled depression darker toward the trunk and a soft lit far lip
   * as a filled crescent. Never a stroked ring.
   *   o = {x, y (trunk foot), w (half width), deep, hollow, lip, lipA, a} */
  FY.treeWell = function (cx, o) {
    var x = o.x, y = o.y, w = o.w, ry = w * (o.flat || 0.2), a = o.a == null ? 0.85 : o.a;
    cx.save(); cx.translate(x, y + ry * 0.15); cx.scale(1, ry / w);
    var g = cx.createRadialGradient(w * 0.05, 0, 0, 0, 0, w);
    g.addColorStop(0, FY.rgba(o.deep, a)); g.addColorStop(0.45, FY.rgba(o.hollow, a * 0.75));
    g.addColorStop(0.8, FY.rgba(o.hollow, a * 0.25)); g.addColorStop(1, FY.rgba(o.hollow, 0));
    cx.fillStyle = g; cx.beginPath(); cx.arc(0, 0, w, 0, 6.2832); cx.fill(); cx.restore();
    if (o.lip) {
      // the far lip: the band between two offset ellipses, fading at both ends
      cx.save();
      cx.beginPath(); cx.ellipse(x, y - ry * 0.55, w * 0.86, ry * 0.9, 0, Math.PI, 0); cx.ellipse(x, y - ry * 0.2, w * 0.8, ry * 0.75, 0, 0, Math.PI, true);
      cx.closePath(); cx.clip();
      var lg = cx.createLinearGradient(x - w, 0, x + w, 0), la = o.lipA == null ? 0.45 : o.lipA;
      lg.addColorStop(0, FY.rgba(o.lip, 0)); lg.addColorStop(0.3, FY.rgba(o.lip, la)); lg.addColorStop(0.7, FY.rgba(o.lip, la));
      lg.addColorStop(1, FY.rgba(o.lip, 0));
      cx.filter = "blur(" + Math.max(0.6, w / 60) + "px)";
      cx.fillStyle = lg; cx.fillRect(x - w, y - ry * 2, w * 2, ry * 2.2); cx.restore();
    }
  };

  /* FY.farBand: the 120 m spruce plane as ONE fogged silhouette (round 3,
   * 2026-12-25). Round 2's band was a flat strip with triangular spires on a
   * straight canopy line, and three critics read it as a saw blade on card.
   * Now: no strip, no straight top, no triangles and no lower edge. An uneven
   * canopy (three octaves of noise) carries clumped crowns built from filled
   * needle-tuft ellipses (a club top, ragged tiers, seeded lean), all in one
   * path, painted with a vertical gradient that is hazed toward o.haze at the
   * tips, holds its value through the canopy and fades to nothing below, so
   * the band dissolves into the ground already drawn. The canopy sits a few
   * px above the horizon, covering the sky/ground seam.
   *   o = {col, haze, hazeK (tip haze 0..1), hk (height scale), canopy (px),
   *        fade (px of fade below the canopy line), alpha, x1 (stop x)} */
  FY.farBand = function (cx, slide, o) {
    o = o || {};
    var x0 = (slide - 1) * 1080, haze = o.haze || FY.mix(o.col, "#C8CCCC", 0.5), col = FY.mix(o.col, haze, o.lowK == null ? 0.22 : o.lowK);
    var line = o.base || FY.HZ + 3, can = o.canopy || 9, fade = o.fade == null ? 30 : o.fade;
    var xEnd = o.x1 == null ? FY.W : o.x1;
    cx.save();
    if (o.alpha != null) cx.globalAlpha = o.alpha;
    cx.beginPath();
    // the canopy: an uneven low mass, never a ruled line
    cx.moveTo(-4, line + fade + 2);
    var minTop = line;
    for (var x = -4; x <= xEnd + 4; x += 2) {
      var g = x0 + x;
      var t = line - can * (0.35 + 0.65 * (0.5 + 0.5 * AK.simplex2(g * 0.009, 8.8)))
              - 4.5 * Math.max(0, AK.simplex2(g * 0.05, 2.4)) - 2 * Math.abs(AK.simplex2(g * 0.16, 5.7));
      if (t < minTop) minTop = t;
      cx.lineTo(x, t);
    }
    cx.lineTo(xEnd + 4, line + fade + 2); cx.closePath();
    // crowns: clumped, uneven, tuft-built (filled ellipses in the same path)
    FY.plane(slide, 0).forEach(function (tr) {
      if (tr.x > xEnd + 6) return;
      var R = AK.rng(tr.seed), clump = 0.5 + 0.5 * AK.simplex2((x0 + tr.x) * 0.006, 1.9);
      if (R() > 0.55 + 0.45 * clump) return;
      var hh = tr.h * (o.hk || 1) * (0.25 + 0.6 * R()) * (0.55 + 0.5 * clump), hw = Math.max(1.8, hh / (4.2 + 2.5 * R()));
      var lean = (R() - 0.5) * 0.16, bx = tr.x, by = line - can * (0.3 + 0.5 * R());
      // one spindle path per crown: ragged edges (noise per side), a narrow
      // club just under a rounded tip, never a straight-sided triangle
      var NS = 14, L = [], Rt = [], ph = R() * 40;
      for (var k = 0; k <= NS; k++) {
        var sv = k / NS;
        var club = 0.12 * Math.exp(-Math.pow((sv - 0.84) / 0.07, 2));
        var w = hw * (0.6 * Math.pow(1 - sv, 0.75) + club + 0.12) ;
        var cxk = bx + lean * hh * sv, cyk = by - hh * sv;
        L.push([cxk - w * (0.75 + 0.5 * Math.abs(AK.simplex2(sv * 9 + ph, 1.1))), cyk]);
        Rt.push([cxk + w * (0.75 + 0.5 * Math.abs(AK.simplex2(sv * 9 + ph, 4.4))), cyk]);
      }
      var tip = [bx + lean * hh, by - hh - hw * 0.35];
      cx.moveTo(L[0][0], L[0][1] + 2);
      for (var k = 0; k <= NS; k++) cx.lineTo(L[k][0], L[k][1]);
      cx.quadraticCurveTo(L[NS][0], tip[1], tip[0], tip[1]);
      cx.quadraticCurveTo(Rt[NS][0], tip[1], Rt[NS][0], Rt[NS][1]);
      for (var k = NS; k >= 0; k--) cx.lineTo(Rt[k][0], Rt[k][1]);
      cx.lineTo(Rt[0][0], Rt[0][1] + 2); cx.closePath();
      if (tip[1] < minTop) minTop = tip[1];
    });
    var gr = cx.createLinearGradient(0, minTop, 0, line + fade);
    var tipC = FY.mix(col, haze, o.hazeK == null ? 0.45 : o.hazeK);
    var span = (line + fade) - minTop, kc = Math.max(0.05, Math.min(0.9, (line - can - minTop) / span));
    var kl = Math.max(kc + 0.01, Math.min(0.95, (line + 2 - minTop) / span));
    gr.addColorStop(0, FY.rgba(tipC, 1));
    gr.addColorStop(kc, FY.rgba(col, 1));
    gr.addColorStop(kl, FY.rgba(col, 0.92));
    gr.addColorStop(Math.min(0.99, kl + (1 - kl) * 0.5), FY.rgba(col, 0.35));
    gr.addColorStop(1, FY.rgba(col, 0));
    cx.fillStyle = gr; cx.fill("nonzero");
    cx.restore();
  };

  global.FY = FY;
})(typeof window !== "undefined" ? window : globalThis);

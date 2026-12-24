/* akiceroad.js (2026-12-22, No.142 "The Crane Shot on One Road"): deck chassis.
 * Classic script, global AKICE. Needs noise.js first.
 *
 * WHAT IT IS. One sun and one snow for a deck set on Beaufort fast ice in low
 * late-winter light. The plan-view frames (straight down) are a HEIGHTFIELD lit
 * by a sun 9 degrees up, so every form on them is carried by a raking shade and
 * a cast shadow 6.3 times its height, never by an outline.
 *
 *   var G = AKICE.grid(1080, 1350, function (x, y) { return heightPx; });
 *   AKICE.shade(cx, G, {albedo: A});       // device-px ImageData, replaces pixels
 *   cx.setTransform(2, 0, 0, 2, 0, 0);     // putImageData ignores the transform
 *
 * Heights are in DESIGN px of relief. A slope of 0.05 away from the sun loses a
 * third of its light at this elevation, so sastrugi want amplitudes well under
 * one px; a berm or a pressed hollow wants 1 to 3.
 *
 * AZIMUTH IS WHERE THE LIGHT IS, CLOCKWISE FROM UP (the akrelief convention):
 * az 232 lights from the lower left and its lee falls to the upper right.
 *
 * The upsample from the design-px lattice to the 2x backing is a uniform cubic
 * B-spline (C2), evaluated with its analytic gradient, the same sampler as
 * AKPOST.field: a bilinear or smoothstep blend prints the lattice in the shade.
 */
(function (global) {
  "use strict";
  var I = {};
  I.PAL = { snow: "#EEF3F6", lit: "#FAFCFD", road: "#BCCDD4", shadow: "#8FA9C4",
            deep: "#5D7891", ink: "#15212D", steel: "#4A5E70", water: "#1F3A52",
            machine: "#3A4652", seal: "#6B6660", ring: "#A8A49C", gold: "#FFC72C" };
  I.SUN = { az: 232, el: 9 };

  function rgb(h) { return [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]; }
  I.rgb = rgb;
  function ss(a, b, x) { var t = (x - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  I.ss = ss;
  I.lightVec = function (az, el) {
    var a = az * Math.PI / 180, e = el * Math.PI / 180;
    return [Math.cos(e) * Math.sin(a), -Math.cos(e) * Math.cos(a), Math.sin(e)];
  };
  /* unit screen vector a shadow travels along (away from the sun) */
  I.lee = function (az) { var a = (az == null ? I.SUN.az : az) * Math.PI / 180; return [-Math.sin(a), Math.cos(a)]; };
  /* shadow length in px for an object h px tall */
  I.reach = function (h, el) { return h / Math.tan((el == null ? I.SUN.el : el) * Math.PI / 180); };

  I.grid = function (W, H, fn) {
    var gw = W + 1, gh = H + 1, a = new Float32Array(gw * gh);
    for (var j = 0; j < gh; j++) for (var i = 0; i < gw; i++) a[j * gw + i] = fn(i, j);
    return { data: a, cols: gw, rows: gh, w: W, h: H };
  };

  /* Wind-carved snow: ridges elongated along the wind, steep on one side.
   * Returns height(x, y) in px. o.wind is degrees clockwise from up. */
  I.sastrugi = function (o) {
    o = o || {};
    var w = (o.wind == null ? 62 : o.wind) * Math.PI / 180, cw = Math.cos(w), sw = Math.sin(w);
    var amp = o.amp == null ? 0.5 : o.amp, len = o.len || 150, wid = o.wid || 26, off = o.off || 0;
    var swell = o.swell == null ? 0.9 : o.swell;
    return function (x, y) {
      var u = (x * sw - y * cw), v = (x * cw + y * sw);      // u along the wind
      var wob = 9 * AK.simplex2(u / 310 + off, v / 260 - off);
      var n = AK.fbm2(u / len + 3.1 + off, (v + wob) / wid - 1.7, { octaves: 3 });
      var r = 1 - Math.sqrt(n * n + 0.004); r = r < 0 ? 0 : r; r = r * r * (0.55 + 0.45 * r);
      var tq = n * 11; tq = tq / Math.sqrt(1 + tq * tq); r *= 0.7 + 0.3 * tq;              // steep lee, long windward back: one lit face, one cast shadow  // crest lines, rounded so they read as drifts not scratches
      var n2 = AK.fbm2(u / (len * 0.45) - 8.2, (v - wob) / (wid * 0.42) + 4.4 + off, { octaves: 2 });
      var patch = 0.28 + 0.72 * ss(-0.55, 0.6, AK.simplex2(x / 420 + 11 + off, y / 380 - 5));   // bare polished patches between drifts
      return amp * patch * (r * 1.0 + 0.2 * n2) + swell * AK.simplex2(x / 540 - 2 + off, y / 470 + 6);
    };
  };

  /* 0..1 mask that is 0 deep inside any rect and 1 well outside, for tapering
   * relief under type. rects are [x, y, w, h]; feather in px. */
  I.quiet = function (rects, feather, floor) {
    feather = feather || 60; floor = floor == null ? 0.08 : floor;
    return function (x, y) {
      var m = 1;
      for (var k = 0; k < rects.length; k++) {
        var r = rects[k];
        var dx = Math.max(r[0] - x, 0, x - (r[0] + r[2])), dy = Math.max(r[1] - y, 0, y - (r[1] + r[3]));
        var d = Math.sqrt(dx * dx + dy * dy);
        d *= 1 + 0.6 * AK.simplex2(x / 190 + 3.3 + k, y / 170 - 7.1);
        var t = floor + (1 - floor) * ss(0, feather, d);
        if (t < m) m = t;
      }
      return m;
    };
  };

  /* Distance to a polyline through pts (Catmull-Rom smoothed). Returns
   * {dist(x, y), pts: dense samples, at(t)}. */
  I.path = function (pts, o) {
    o = o || {};
    var dense = [], n = pts.length, per = o.per || 24;
    function P(i) { return pts[i < 0 ? 0 : i >= n ? n - 1 : i]; }
    for (var i = 0; i < n - 1; i++) {
      var p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2);
      for (var s = 0; s < per; s++) {
        var t = s / per, t2 = t * t, t3 = t2 * t;
        dense.push([0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                    0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]);
      }
    }
    dense.push(pts[n - 1].slice());
    function dist(x, y) {
      var best = 1e18;
      for (var k = 0; k < dense.length - 1; k++) {
        var a = dense[k], b = dense[k + 1], vx = b[0] - a[0], vy = b[1] - a[1];
        var wx = x - a[0], wy = y - a[1], L2 = vx * vx + vy * vy;
        var t = L2 > 0 ? (wx * vx + wy * vy) / L2 : 0; t = t < 0 ? 0 : t > 1 ? 1 : t;
        var ex = wx - t * vx, ey = wy - t * vy, d = ex * ex + ey * ey;
        if (d < best) best = d;
      }
      return Math.sqrt(best);
    }
    /* A lattice of distances, exact within maxD of the line and maxD beyond it. */
    function lattice(W, H, maxD) {
      var gw = W + 1, gh = H + 1, out = new Float32Array(gw * gh), c = 24;
      var cw = Math.ceil(gw / c), ch = Math.ceil(gh / c), coarse = new Uint8Array(cw * ch);
      for (var k = 0; k < dense.length; k++) {
        var i0 = Math.floor((dense[k][0] - maxD - c) / c), i1 = Math.floor((dense[k][0] + maxD + c) / c);
        var j0 = Math.floor((dense[k][1] - maxD - c) / c), j1 = Math.floor((dense[k][1] + maxD + c) / c);
        for (var j = Math.max(0, j0); j <= Math.min(ch - 1, j1); j++)
          for (var i = Math.max(0, i0); i <= Math.min(cw - 1, i1); i++) coarse[j * cw + i] = 1;
      }
      for (var y = 0; y < gh; y++) for (var x = 0; x < gw; x++) {
        out[y * gw + x] = coarse[Math.floor(y / c) * cw + Math.floor(x / c)] ? Math.min(maxD, dist(x, y)) : maxD;
      }
      return { data: out, cols: gw, rows: gh, w: W, h: H };
    }
    return { dist: dist, pts: dense, lattice: lattice };
  };

  /* Cross-section of a scraped road with a windrow berm each side: d is the
   * distance from the centreline, half the half width. Returns px of relief. */
  I.roadProfile = function (d, half, o) {
    o = o || {};
    var cut = o.cut == null ? 0.7 : o.cut, bh = o.berm == null ? 1.5 : o.berm, bw = o.bermW || half * 0.5;
    if (d <= half - 1) return -cut;
    if (d < half + bw) {
      var t = (d - (half - 1)) / (bw + 1);
      return -cut * (1 - ss(0, 0.22, t)) + bh * Math.pow(Math.sin(Math.PI * Math.min(1, t * 1.02)), 1.4);
    }
    return 0;
  };

  /* Cast shadows on the lattice: 1 lit, 0 in full shadow. */
  function cast(G, az, el, maxD, soft) {
    var gw = G.cols, gh = G.rows, h = G.data, out = new Float32Array(gw * gh);
    var a = az * Math.PI / 180, dx = Math.sin(a), dy = -Math.cos(a), tanEl = Math.tan(el * Math.PI / 180);
    for (var j = 0; j < gh; j++) {
      for (var i = 0; i < gw; i++) {
        var h0 = h[j * gw + i], occ = 0;
        for (var s = 1; s <= maxD; s += (s < 10 ? 1 : 2)) {
          var x = i + dx * s, y = j + dy * s;
          if (x < 0 || y < 0 || x > gw - 1 || y > gh - 1) break;
          var xi = x | 0, yi = y | 0, fx = x - xi, fy = y - yi;
          if (xi >= gw - 1) { xi = gw - 2; fx = 1; } if (yi >= gh - 1) { yi = gh - 2; fy = 1; }
          var p = yi * gw + xi;
          var hs = (h[p] * (1 - fx) + h[p + 1] * fx) * (1 - fy) + (h[p + gw] * (1 - fx) + h[p + gw + 1] * fx) * fy;
          var d = hs - (h0 + s * tanEl);
          if (d > occ) { occ = d; if (occ > soft) break; }
        }
        out[j * gw + i] = 1 - ss(0, soft, occ);
      }
    }
    /* two separable box passes: the march decides lit or not per lattice node,
     * and an unblurred decision prints the lattice as a staircase on every edge */
    var tmp = new Float32Array(gw * gh);
    for (var pass = 0; pass < 3; pass++) {
      for (j = 0; j < gh; j++) for (i = 0; i < gw; i++) {
        var q = j * gw + i;
        tmp[q] = (out[q - (i > 0 ? 1 : 0)] + 2 * out[q] + out[q + (i < gw - 1 ? 1 : 0)]) * 0.25;
      }
      for (j = 0; j < gh; j++) for (i = 0; i < gw; i++) {
        q = j * gw + i;
        out[q] = (tmp[q - (j > 0 ? gw : 0)] + 2 * tmp[q] + tmp[q + (j < gh - 1 ? gw : 0)]) * 0.25;
      }
    }
    return out;
  }

  function hash(x, y, s) { var n = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return n - Math.floor(n); }
  I.hash = hash;

  /* Shade a lattice onto the whole 2x backing of ctx. o: az, el, maxCast,
   * albedo (a lattice, 0 snow to 1 road ice), tint (a lattice 0..1 toward
   * o.tintTo), pal overrides, seed, sparkle, exposure (a multiplier on direct
   * light), ambient colour shift for dusk via pal. */
  I.shade = function (ctx, G, o) {
    o = o || {};
    var az = o.az == null ? I.SUN.az : o.az, el = o.el == null ? I.SUN.el : o.el;
    var L = I.lightVec(az, el), Lx = L[0], Ly = L[1], Lz = L[2];
    var pal = o.pal || {};
    var cS = rgb(pal.snow || I.PAL.snow), cH = rgb(pal.lit || I.PAL.lit), cD = rgb(pal.shadow || I.PAL.shadow);
    var rS = rgb(pal.road || I.PAL.road), rH = rgb(pal.roadLit || "#E3EDF1"), rD = rgb(pal.roadShadow || "#6F8BA6");
    var tT = rgb(o.tintTo || I.PAL.water);
    var gw = G.cols, gh = G.rows, H = G.data;
    var S = cast(G, az, el, o.maxCast == null ? 40 : o.maxCast, o.soft == null ? 0.22 : o.soft);
    var A = o.albedo ? o.albedo.data : null, T = o.tint ? o.tint.data : null;
    var cv = ctx.canvas, DW = cv.width, DH = cv.height, k = DW / G.w;
    var img = ctx.createImageData(DW, DH), dd = img.data;
    var seed = o.seed || 20261222, sparkle = o.sparkle == null ? 0.0016 : o.sparkle, gain = o.exposure || 1;
    function bsW(t) { var t2 = t * t, t3 = t2 * t, u = 1 - t; return [u * u * u / 6, (3 * t3 - 6 * t2 + 4) / 6, (-3 * t3 + 3 * t2 + 3 * t + 1) / 6, t3 / 6]; }
    function bsD(t) { var t2 = t * t, u = 1 - t; return [-u * u / 2, (3 * t2 - 4 * t) / 2, (-3 * t2 + 2 * t + 1) / 2, t2 / 2]; }
    var wxT = [], dxT = [];
    for (var q = 0; q < k; q++) { var f = (q + 0.5) / k; wxT.push(bsW(f)); dxT.push(bsD(f)); }
    for (var py = 0; py < DH; py++) {
      var yy = (py + 0.5) / k, j = Math.floor(yy), wy = wxT[py % k], dy = dxT[py % k];
      if (k !== Math.round(k)) { wy = bsW(yy - j); dy = bsD(yy - j); }
      for (var px = 0; px < DW; px++) {
        var xx = (px + 0.5) / k, i = Math.floor(xx), wx = wxT[px % k], dxw = dxT[px % k];
        if (k !== Math.round(k)) { wx = bsW(xx - i); dxw = bsD(xx - i); }
        var gx = 0, gy = 0, sh = 0, al = 0, ti = 0;
        for (var b = 0; b < 4; b++) {
          var jj = j - 1 + b; jj = jj < 0 ? 0 : jj >= gh ? gh - 1 : jj;
          var row = jj * gw, r = 0, rd = 0, rs = 0, ra = 0, rt = 0;
          for (var a = 0; a < 4; a++) {
            var ii = i - 1 + a; ii = ii < 0 ? 0 : ii >= gw ? gw - 1 : ii;
            var v = H[row + ii], w = wx[a];
            r += w * v; rd += dxw[a] * v; rs += w * S[row + ii];
            if (A) ra += w * A[row + ii];
            if (T) rt += w * T[row + ii];
          }
          gx += wy[b] * rd; gy += dy[b] * r; sh += wy[b] * rs; al += wy[b] * ra; ti += wy[b] * rt;
        }
        var ndl = (-gx * Lx - gy * Ly + Lz) / Math.sqrt(gx * gx + gy * gy + 1);
        var d = (ndl > 0 ? ndl / Lz : 0) * (sh < 0 ? 0 : sh > 1 ? 1 : sh) * gain;
        var lo = d < 1 ? d * d * (3 - 2 * d) : 1, hi = d > 1 ? Math.min(1, (d - 1) / 1.6) : 0;
        al = al < 0 ? 0 : al > 1 ? 1 : al;
        var bR = cS[0] + (rS[0] - cS[0]) * al, bG = cS[1] + (rS[1] - cS[1]) * al, bB = cS[2] + (rS[2] - cS[2]) * al;
        var sR = cD[0] + (rD[0] - cD[0]) * al, sG = cD[1] + (rD[1] - cD[1]) * al, sB = cD[2] + (rD[2] - cD[2]) * al;
        var hR = cH[0] + (rH[0] - cH[0]) * al, hG = cH[1] + (rH[1] - cH[1]) * al, hB = cH[2] + (rH[2] - cH[2]) * al;
        var R = sR + (bR - sR) * lo + (hR - bR) * hi, Gc = sG + (bG - sG) * lo + (hG - bG) * hi, B = sB + (bB - sB) * lo + (hB - bB) * hi;
        if (T) { ti = ti < 0 ? 0 : ti > 1 ? 1 : ti; R += (tT[0] - R) * ti; Gc += (tT[1] - Gc) * ti; B += (tT[2] - B) * ti; }
        var hsh = hash(px, py, seed);
        if (sparkle && d > 1.04 && al < 0.5 && hsh > 1 - sparkle * (1 + 6 * hi)) { R = 255; Gc = 255; B = 255; }
        var n = (hash(px + 17, py + 5, seed + 3) - 0.5) * 2.2;
        var p4 = (py * DW + px) * 4;
        dd[p4] = R + n; dd[p4 + 1] = Gc + n; dd[p4 + 2] = B + n; dd[p4 + 3] = 255;
      }
    }
    ctx.putImageData(img, 0, 0);
    return { cast: S };
  };

  /* ---- plan-view marks, drawn in design px on a context scaled 2x -------- */

  /* A long cast shadow from a base point: a tapered quad that softens with
   * distance. len in px, w the object's width across the sun. */
  I.longShadow = function (ctx, x, y, w, len, o) {
    o = o || {};
    var d = I.lee(o.az), nx = -d[1], ny = d[0], col = rgb(o.color || I.PAL.deep), a0 = o.alpha == null ? 0.78 : o.alpha;
    var ex = x + d[0] * len, ey = y + d[1] * len, w1 = w * (o.spread == null ? 1.5 : o.spread);
    var sc = ctx.getTransform().a || 1;
    ctx.save();
    var g = ctx.createLinearGradient(x, y, ex, ey);
    g.addColorStop(0, "rgba(" + col + "," + a0 + ")");
    g.addColorStop(0.7, "rgba(" + col + "," + a0 * 0.72 + ")");
    g.addColorStop(1, "rgba(" + col + ",0)");
    ctx.fillStyle = g;
    ctx.filter = "blur(" + ((o.blur == null ? 1.2 : o.blur) * sc) + "px)";
    ctx.beginPath();
    ctx.moveTo(x + nx * w / 2, y + ny * w / 2); ctx.lineTo(ex + nx * w1 / 2, ey + ny * w1 / 2);
    ctx.lineTo(ex - nx * w1 / 2, ey - ny * w1 / 2); ctx.lineTo(x - nx * w / 2, y - ny * w / 2);
    ctx.closePath(); ctx.fill();
    ctx.restore();
  };

  /* A survey lath seen from above with its shadow. s scales it; the gold top
   * is drawn by stakeGold AFTER the grade. */
  I.stakeTop = function (ctx, x, y, s, o) {
    o = o || {}; s = s || 1;
    I.longShadow(ctx, x, y, 5 * s, (o.len == null ? I.reach(14 * s) : o.len), { alpha: 0.8, blur: 0.8 * s, spread: 1.25 });
    ctx.save();
    ctx.fillStyle = "rgba(93,120,145,0.55)"; ctx.beginPath(); ctx.ellipse(x + 1.2 * s, y - 0.8 * s, 6 * s, 4.4 * s, 0, 0, 6.2832); ctx.fill();
    ctx.fillStyle = "#C9B08A"; ctx.fillRect(x - 4 * s, y - 4 * s, 8 * s, 8 * s);
    ctx.strokeStyle = I.PAL.ink; ctx.lineWidth = 1.2 * Math.max(0.8, s * 0.6); ctx.strokeRect(x - 4 * s, y - 4 * s, 8 * s, 8 * s);
    ctx.restore();
  };
  I.stakeGold = function (ctx, x, y, s) {
    s = s || 1;
    ctx.save();
    ctx.fillStyle = I.PAL.gold; ctx.fillRect(x - 3.2 * s, y - 3.2 * s, 6.4 * s, 6.4 * s);
    ctx.strokeStyle = I.PAL.ink; ctx.lineWidth = Math.max(1, 0.9 * s); ctx.strokeRect(x - 4 * s, y - 4 * s, 8 * s, 8 * s);
    ctx.restore();
  };

  /* A ringed seal from above: len px nose to tail, ang radians (0 = nose right). */
  I.sealTop = function (ctx, x, y, len, ang, o) {
    o = o || {};
    var w = len * 0.36, lee = I.lee(), rnd = AK.rng(o.seed || 142);
    ctx.save();
    var sc = ctx.getTransform().a || 1;
    ctx.save(); ctx.translate(x + lee[0] * len * 0.2, y + lee[1] * len * 0.2); ctx.rotate(ang);
    ctx.filter = "blur(" + (len * 0.05 * sc) + "px)"; ctx.fillStyle = "rgba(93,120,145,0.85)";
    ctx.beginPath(); ctx.ellipse(0, 0, len * 0.56, w * 0.66, 0, 0, 6.2832); ctx.fill(); ctx.restore();
    ctx.translate(x, y); ctx.rotate(ang);
    function body() {
      ctx.beginPath();
      ctx.moveTo(len * 0.5, 0);
      ctx.bezierCurveTo(len * 0.46, -w * 0.42, len * 0.2, -w * 0.56, 0, -w * 0.52);
      ctx.bezierCurveTo(-len * 0.26, -w * 0.48, -len * 0.4, -w * 0.2, -len * 0.5, -w * 0.1);
      ctx.quadraticCurveTo(-len * 0.57, -w * 0.15, -len * 0.61, -w * 0.07); ctx.lineTo(-len * 0.61, w * 0.07); ctx.quadraticCurveTo(-len * 0.57, w * 0.15, -len * 0.5, w * 0.1);
      ctx.bezierCurveTo(-len * 0.4, w * 0.2, -len * 0.26, w * 0.48, 0, w * 0.52);
      ctx.bezierCurveTo(len * 0.2, w * 0.56, len * 0.46, w * 0.42, len * 0.5, 0);
      ctx.closePath();
    }
    /* fore flippers */
    ctx.fillStyle = "#4F4B47";
    ctx.beginPath(); ctx.ellipse(len * 0.14, -w * 0.6, len * 0.13, w * 0.2, -0.7, 0, 6.2832); ctx.fill();
    ctx.beginPath(); ctx.ellipse(len * 0.14, w * 0.6, len * 0.13, w * 0.2, 0.7, 0, 6.2832); ctx.fill();
    body();
    /* lit from the sun side: gradient across the body in screen space */
    var L = I.lightVec(I.SUN.az, 30), ca = Math.cos(-ang), sa = Math.sin(-ang);
    var lx = L[0] * ca - L[1] * sa, ly = L[0] * sa + L[1] * ca;
    var g = ctx.createLinearGradient(lx * w * 0.6, ly * w * 0.6, -lx * w * 0.6, -ly * w * 0.6);
    g.addColorStop(0, "#9A958C"); g.addColorStop(0.45, I.PAL.seal); g.addColorStop(1, "#3E3B38");
    ctx.fillStyle = g; ctx.fill();
    ctx.save(); body(); ctx.clip();
    ctx.strokeStyle = "rgba(168,164,156,0.8)"; ctx.lineWidth = Math.max(0.6, len * 0.014);
    for (var k = 0; k < 16; k++) {
      var rx = (rnd() - 0.5) * len * 0.78, ry = (rnd() - 0.5) * w * 0.8, rr = len * (0.022 + rnd() * 0.03);
      ctx.beginPath(); ctx.ellipse(rx, ry, rr * 1.3, rr, rnd() * 3, 0, 6.2832); ctx.stroke();
    }
    ctx.restore();
    ctx.fillStyle = "#15120F"; ctx.beginPath(); ctx.arc(len * 0.4, -w * 0.16, Math.max(0.7, len * 0.018), 0, 6.2832); ctx.fill();
    ctx.beginPath(); ctx.arc(len * 0.4, w * 0.16, Math.max(0.7, len * 0.018), 0, 6.2832); ctx.fill();
    ctx.restore();
  };

  /* A breathing hole: dark water with a wet rim. The raised lip belongs in the
   * heightfield (AKICE.holeHeight) so it shades with the sun. */
  I.holeHeight = function (x, y, cx0, cy0, r) {
    var d = Math.sqrt((x - cx0) * (x - cx0) + (y - cy0) * (y - cy0));
    if (d > r * 2.4) return 0;
    return 1.1 * Math.exp(-Math.pow((d - r * 1.15) / (r * 0.34), 2)) - 1.6 * (1 - ss(r * 0.55, r * 1.0, d));
  };
  I.holeWater = function (ctx, x, y, r) {
    ctx.save();
    var g = ctx.createRadialGradient(x - r * 0.2, y + r * 0.2, r * 0.1, x, y, r);
    g.addColorStop(0, "#0E2233"); g.addColorStop(0.8, I.PAL.water); g.addColorStop(1, "rgba(31,58,82,0)");
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill();
    ctx.strokeStyle = "rgba(250,252,253,0.55)"; ctx.lineWidth = Math.max(0.6, r * 0.07);
    ctx.beginPath(); ctx.arc(x, y, r * 0.62, 3.6, 5.2); ctx.stroke();
    ctx.restore();
  };

  /* The deck's light grade: keeps the snow where it was painted and adds a fine
   * masked grain. Call with the context at setTransform(2,0,0,2,0,0). */
  I.grade = function (ctx, o) {
    o = o || {};
    var g = { w: 1080, h: 1350, exposure: o.exposure || 0, saturation: o.saturation == null ? 1.04 : o.saturation,
              contrast: o.contrast == null ? 1.03 : o.contrast, filmic: false, dither: true,
              grain: { amount: o.grain == null ? 0.012 : o.grain, size: 1, seed: o.seed || 20261222 }, sharpen: o.sharpen == null ? 0.18 : o.sharpen };
    if (o.vignette != null) g.vignette = o.vignette;
    return AKPOST.grade(ctx, g);
  };

  global.AKICE = I;
})(typeof window !== "undefined" ? window : globalThis);

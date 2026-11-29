/* akglass.js — the sea-glass sheet bench (No.127, 2026-11-28).
 *
 * WHAT IT DRAWS. A bathymetric chart printed on backlit sea glass: light comes
 * UP through the water, so shallow shelves glow and the trench goes to ink.
 * Water luminance falls with depth as 10^(-d / k) (transmission through a
 * column of tinted glass), coloured along an OKLCH-interpolated ramp, with a
 * faint seafloor hillshade from the deck's one key so seamounts and slope walls
 * read. Land is umber relief lit from the same key.
 *
 * WHY A BENCH AND NOT A TEMPLATE. This file owns the physics every map frame
 * shares (the projection, reading the DEM, the per-pixel shade, the coast
 * trace, rejection-sampling marks on water of a given depth). It owns no
 * composition: each slide picks its window, its scale, its marks and its type.
 *
 * DATA HONESTY. Depths and heights come from AWS Terrain Tiles (terrarium),
 * resampled into assets/geo and sampled with the monotone bicubic (AKS-style),
 * so no cell lattice prints under the shade. Luminance is FORM, never a
 * printed quantity.
 *
 * USAGE (classic script; needs d3 for the projection):
 *   const dem  = await AKGLASS.loadDEM('@@ASSETS@@/geo/ak-npacific-dem');
 *   const proj = AKGLASS.projection({west:-176,east:-144,south:51,north:62}, [[0,0],[1080,1350]]);
 *   const sheet = AKGLASS.field(dem, proj, 1080, 1350);         // per design px heights
 *   AKGLASS.paint(cx, sheet, {keyAz:315, keyEl:28});             // water + land into a 2x canvas
 *   AKGLASS.coast(cx, sheet, {...});                              // marching squares at 0 m
 *   const pts = AKGLASS.sampleWater(sheet, {n:1901, minD:15, maxD:200, spacing:7, seed:1});
 */
(function (global) {
  "use strict";
  var G = global.AKGLASS || (global.AKGLASS = {});

  /* Steffen monotone cubic, unit spacing (same construction as AKS.cubicSampler) */
  function stTan(a, b, c) {
    var s0 = b - a, s1 = c - b;
    return (Math.sign(s0) + Math.sign(s1)) * Math.min(Math.abs(s0), Math.abs(s1), Math.abs(s0 + s1) / 4);
  }
  function steffen(y0, y1, y2, y3, t) {
    var d1 = stTan(y0, y1, y2), d2 = stTan(y1, y2, y3), t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * y1 + (t3 - 2 * t2 + t) * d1 + (-2 * t3 + 3 * t2) * y2 + (t3 - t2) * d2;
  }

  G.loadDEM = async function (base) {
    var meta = await (await fetch(base + ".json")).json();
    var a = new Int16Array(await (await fetch(base + ".bin")).arrayBuffer());
    if (a.length !== meta.cols * meta.rows) throw new Error("AKGLASS: DEM " + base + " size mismatch");
    var C = meta.cols, R = meta.rows;
    function cubic(lon, lat) {
      var fi = (lon - meta.west) / meta.dlon - 0.5, fj = (meta.north - lat) / meta.dlat - 0.5;
      if (!(fi >= 0 && fj >= 0 && fi <= C - 1 && fj <= R - 1)) return NaN;
      var i = Math.min(C - 2, Math.floor(fi)), j = Math.min(R - 2, Math.floor(fj));
      var fx = fi - i, fy = fj - j, rv = [0, 0, 0, 0];
      var c0 = Math.max(0, i - 1), c3 = Math.min(C - 1, i + 2);
      for (var b = 0; b < 4; b++) {
        var jj = Math.max(0, Math.min(R - 1, j - 1 + b)) * C;
        rv[b] = steffen(a[jj + c0], a[jj + i], a[jj + i + 1], a[jj + c3], fx);
      }
      return steffen(rv[0], rv[1], rv[2], rv[3], fy);
    }
    return { meta: meta, data: a, sampleCubic: cubic };
  };

  /* The house projection for Alaska (DESIGN_DOCTRINE 6): conic equal-area,
   * parallels 55/65, rotate 154, fitted so the lon/lat box fills `extent`. */
  G.projection = function (box, extent, opts) {
    opts = opts || {};
    var ring = [];
    var n = 24, k;
    for (k = 0; k <= n; k++) ring.push([box.west + (box.east - box.west) * k / n, box.south]);
    for (k = 0; k <= n; k++) ring.push([box.east, box.south + (box.north - box.south) * k / n]);
    for (k = 0; k <= n; k++) ring.push([box.east - (box.east - box.west) * k / n, box.north]);
    for (k = 0; k <= n; k++) ring.push([box.west, box.north - (box.north - box.south) * k / n]);
    var feat = { type: "Feature", geometry: { type: "Polygon", coordinates: [ring.reverse()] } };
    var p = d3.geoConicEqualArea().parallels([55, 65]).rotate([opts.rotate != null ? opts.rotate : 154, 0]);
    if (opts.cover) {
      /* cover: scale so the box covers the extent rather than fits inside it */
      p.fitExtent(extent, feat);
      var b = d3.geoPath(p).bounds(feat), ew = extent[1][0] - extent[0][0], eh = extent[1][1] - extent[0][1];
      var s = Math.max(ew / (b[1][0] - b[0][0]), eh / (b[1][1] - b[0][1])) / Math.min(ew / (b[1][0] - b[0][0]), eh / (b[1][1] - b[0][1]));
      p.scale(p.scale() * s);
      var b2 = d3.geoPath(p).bounds(feat), t = p.translate();
      p.translate([t[0] + (extent[0][0] + ew / 2) - (b2[0][0] + b2[1][0]) / 2,
                   t[1] + (extent[0][1] + eh / 2) - (b2[0][1] + b2[1][1]) / 2]);
    } else {
      p.fitExtent(extent, feat);
    }
    return p;
  };

  /* Heights per design pixel over a W x H frame. lon/lat is inverted on a
   * coarse lattice (every `step` px) and interpolated, which is exact enough
   * for a smooth conic and 16x cheaper than inverting every pixel. */
  G.field = function (dem, proj, W0, H0, opts) {
    opts = opts || {};
    /* scale 2 computes the field at the 2x backing (one height per DEVICE px),
       so the shade is drawn 1:1 and never upscaled; proj stays in design px */
    var sc = opts.scale || 1, W = Math.round(W0 * sc), H = Math.round(H0 * sc);
    var step = opts.step || 4, gw = Math.ceil(W / step) + 1, gh = Math.ceil(H / step) + 1;
    var LON = new Float64Array(gw * gh), LAT = new Float64Array(gw * gh), x, y;
    for (y = 0; y < gh; y++) for (x = 0; x < gw; x++) {
      var ll = proj.invert([x * step / sc, y * step / sc]);
      LON[y * gw + x] = ll ? ll[0] : NaN; LAT[y * gw + x] = ll ? ll[1] : NaN;
    }
    var z = new Float32Array(W * H), lon = new Float32Array(W * H), lat = new Float32Array(W * H);
    var fill = opts.fill != null ? opts.fill : -4000;
    for (y = 0; y < H; y++) {
      var gy = y / step, j = Math.min(gh - 2, Math.floor(gy)), v = gy - j;
      for (x = 0; x < W; x++) {
        var gx = x / step, i = Math.min(gw - 2, Math.floor(gx)), u = gx - i, q = j * gw + i;
        var lo = LON[q] * (1 - u) * (1 - v) + LON[q + 1] * u * (1 - v) + LON[q + gw] * (1 - u) * v + LON[q + gw + 1] * u * v;
        var la = LAT[q] * (1 - u) * (1 - v) + LAT[q + 1] * u * (1 - v) + LAT[q + gw] * (1 - u) * v + LAT[q + gw + 1] * u * v;
        var h = dem.sampleCubic(lo, la);
        if (opts.fallback) {
          /* blend into a wider, coarser DEM across the fine grid's last 0.3 degree (smoothstep), so no tile edge prints */
          var mm = dem.meta, e = Math.min(lo - mm.west, mm.east - lo, (la - mm.south) * 1.8, (mm.north - la) * 1.8);
          var bw = opts.blend || 0.3;
          if (isNaN(h) || e < bw) {
            var h2 = opts.fallback.sampleCubic(lo, la);
            if (isNaN(h)) h = h2; else if (!isNaN(h2)) { var wgt = Math.max(0, Math.min(1, e / bw)); wgt = wgt * wgt * (3 - 2 * wgt); h = h * wgt + h2 * (1 - wgt); }
          }
        }
        z[y * W + x] = isNaN(h) ? fill : h; lon[y * W + x] = lo; lat[y * W + x] = la;
      }
    }
    /* metres per design pixel at the frame centre (equal-area, so near constant) */
    var a = proj.invert([W0 / 2, H0 / 2]), b = proj.invert([W0 / 2 + 100, H0 / 2]);
    var mpp = d3.geoDistance(a, b) * 6371000 / 100 / sc;
    return { W: W, H: H, W0: W0, H0: H0, scale: sc, z: z, lon: lon, lat: lat, mpp: mpp, proj: proj,
             /* height at a DESIGN px coordinate */
             at: function (x, y) { var i = Math.max(0, Math.min(W - 1, Math.round(x * sc))), j = Math.max(0, Math.min(H - 1, Math.round(y * sc))); return z[j * W + i]; } };
  };

  /* OKLCH-ish ramp: interpolate in OKLab between hex stops (perceptual, no
   * grey dead zone), t in [0,1]. */
  function hex2lin(h) {
    var n = parseInt(h.slice(1), 16), r = (n >> 16 & 255) / 255, g = (n >> 8 & 255) / 255, b = (n & 255) / 255;
    function l(c) { return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
    return [l(r), l(g), l(b)];
  }
  function lin2oklab(c) {
    var l = 0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2];
    var m = 0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2];
    var s = 0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2];
    l = Math.cbrt(l); m = Math.cbrt(m); s = Math.cbrt(s);
    return [0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s];
  }
  function oklab2srgb(L) {
    var l = L[0] + 0.3963377774 * L[1] + 0.2158037573 * L[2];
    var m = L[0] - 0.1055613458 * L[1] - 0.0638541728 * L[2];
    var s = L[0] - 0.0894841775 * L[1] - 1.2914855480 * L[2];
    l = l * l * l; m = m * m * m; s = s * s * s;
    var r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s;
    var g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s;
    var b = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s;
    function e(c) { c = Math.max(0, Math.min(1, c)); return 255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055); }
    return [e(r), e(g), e(b)];
  }
  G.ramp = function (stops, n) {
    n = n || 256;
    var labs = stops.map(function (h) { return lin2oklab(hex2lin(h)); }), out = new Uint8ClampedArray(n * 3);
    for (var i = 0; i < n; i++) {
      var t = i / (n - 1) * (labs.length - 1), k = Math.min(labs.length - 2, Math.floor(t)), f = t - k;
      var L = [0, 1, 2].map(function (c) { return labs[k][c] * (1 - f) + labs[k + 1][c] * f; });
      var rgb = oklab2srgb(L); out[i * 3] = rgb[0]; out[i * 3 + 1] = rgb[1]; out[i * 3 + 2] = rgb[2];
    }
    return out;
  };

  G.WATER = ["#030A14", "#071A2B", "#0F4250", "#3E9C97", "#9FE3D6"];
  G.LAND = ["#0D0B08", "#1B1712", "#3B3227", "#6B5A44", "#A08A68"];

  /* Paint the sheet into a canvas context scaled for design px. Returns the
   * ImageData-backed offscreen at design size so a slide can composite it. */
  G.paint = function (cx, sheet, o) {
    o = o || {};
    var W = sheet.W, H = sheet.H, z = sheet.z;
    var az = (o.keyAz != null ? o.keyAz : 315) * Math.PI / 180, el = (o.keyEl != null ? o.keyEl : 28) * Math.PI / 180;
    /* direction toward the light in screen space (x right, y down, z up) */
    var lx = Math.sin(az) * Math.cos(el), ly = -Math.cos(az) * Math.cos(el), lz = Math.sin(el);
    var kDepth = o.kDepth || 900, lift = o.lift != null ? o.lift : 0.04, gainW = o.gain != null ? o.gain : 0.62;
    var exL = o.landEx || 2.0, exS = o.seaEx || 1.0, seaShade = o.seaShade != null ? o.seaShade : 0.18;
    var wr = G.ramp(o.water || G.WATER), lr = G.ramp(o.land || G.LAND);
    var mpp = sheet.mpp;
    /* WATER SHADES FROM A SMOOTHED DEPTH FIELD (No.127 round 1: the z7 terrarium
       bathymetry is blocky, and through a steep 10^(-d/k) ramp every cell step
       printed as a stair or a blotch). Land is clamped to 0 first so the coast
       never bleeds into the sea; the coast itself is still classified and traced
       from the unsmoothed heights, so it stays crisp. Three box passes ~ a
       gaussian of sigma about r px. */
    var sr = o.smoothR != null ? o.smoothR : Math.round(6 * (sheet.scale || 1));
    var zs = new Float32Array(W * H);
    for (var k0 = 0; k0 < W * H; k0++) zs[k0] = Math.min(z[k0], 0);
    if (sr > 0) {
      var tmp = new Float32Array(W * H);
      var n = 2 * sr + 1;
      for (var pass = 0; pass < 3; pass++) {
        /* running box sum with the edge value repeated sr times beyond each border */
        for (var yy = 0; yy < H; yy++) { var row = yy * W, acc = 0;
          for (var i = -sr; i <= sr; i++) acc += zs[row + Math.max(0, Math.min(W - 1, i))];
          for (var xx = 0; xx < W; xx++) { tmp[row + xx] = acc / n;
            acc += zs[row + Math.min(W - 1, xx + sr + 1)] - zs[row + Math.max(0, xx - sr)]; } }
        for (var xx2 = 0; xx2 < W; xx2++) { var acc2 = 0;
          for (var j = -sr; j <= sr; j++) acc2 += tmp[Math.max(0, Math.min(H - 1, j)) * W + xx2];
          for (var yy2 = 0; yy2 < H; yy2++) { zs[yy2 * W + xx2] = acc2 / n;
            acc2 += tmp[Math.min(H - 1, yy2 + sr + 1) * W + xx2] - tmp[Math.max(0, yy2 - sr) * W + xx2]; } }
      }
    }
    var deepGlow = o.deepGlow != null ? o.deepGlow : 0.06;
    var off = document.createElement("canvas"); off.width = W; off.height = H;
    var oc = off.getContext("2d"), img = oc.createImageData(W, H), d = img.data;
    for (var y = 0; y < H; y++) {
      for (var x = 0; x < W; x++) {
        var k = y * W + x, h = z[k], land = h > 0, F = (land || h < -(o.rawBelow || 800)) ? z : zs, hh = F[k];
        var xl = x > 0 ? F[k - 1] : hh, xr = x < W - 1 ? F[k + 1] : hh;
        var yu = y > 0 ? F[k - W] : hh, yd = y < H - 1 ? F[k + W] : hh;
        var ex = land ? exL : exS;
        var gx = (xr - xl) / (2 * mpp) * ex, gy = (yd - yu) / (2 * mpp) * ex;
        var nl = Math.sqrt(gx * gx + gy * gy + 1);
        var shade = (-gx * lx - gy * ly + lz) / nl;           /* n . l */
        var flat = lz;                                        /* n . l of a flat cell */
        var r, g, b, t, idx;
        if (land) {
          t = Math.max(0, Math.min(1, 0.14 + 0.82 * (shade - 0.15) / 0.85 + Math.min(0.2, h / 4000)));
          idx = Math.round(t * 255) * 3; r = lr[idx]; g = lr[idx + 1]; b = lr[idx + 2];
        } else {
          var dep = -hh;
          var L = lift + gainW * Math.pow(10, -dep / kDepth) + deepGlow * Math.pow(10, -dep / 2500);
          /* soft shoulder: shoals never blow out past the lit-disc value */
          var top = 0.04 + 0.62 * 0.8; if (L > top) L = top + (L - top) * 0.35;
          L += seaShade * (shade - flat);
          /* a FIXED normalisation (the house ramp's full scale), so a lower gain really dims the water */
          t = Math.max(0, Math.min(1, L / (o.norm || 0.66)));
          if (o.waterCurve) t = o.waterCurve(t, dep);
          idx = Math.round(t * 255) * 3; r = wr[idx]; g = wr[idx + 1]; b = wr[idx + 2];
        }
        d[k * 4] = r; d[k * 4 + 1] = g; d[k * 4 + 2] = b; d[k * 4 + 3] = 255;
      }
    }
    oc.putImageData(img, 0, 0);
    if (cx) {
      cx.save(); cx.imageSmoothingEnabled = true; cx.imageSmoothingQuality = "high";
      cx.drawImage(off, 0, 0, sheet.W0 || W, sheet.H0 || H); cx.restore();
    }
    return off;
  };

  /* Marching squares on the height field at level `lev`, returned as an array
   * of [x0,y0,x1,y1] segments in design px, then chained into polylines. */
  G.contour = function (sheet, lev) {
    var W = sheet.W, H = sheet.H, z = sheet.z, segs = [];
    function lerp(a, b) { return (lev - a) / (b - a); }
    for (var y = 0; y < H - 1; y++) for (var x = 0; x < W - 1; x++) {
      var a = z[y * W + x], b = z[y * W + x + 1], c = z[(y + 1) * W + x + 1], dd = z[(y + 1) * W + x];
      var m = (a > lev ? 8 : 0) | (b > lev ? 4 : 0) | (c > lev ? 2 : 0) | (dd > lev ? 1 : 0);
      if (m === 0 || m === 15) continue;
      var T = [x + lerp(a, b), y], R = [x + 1, y + lerp(b, c)], B = [x + lerp(dd, c), y + 1], L = [x, y + lerp(a, dd)];
      var tab = { 1: [[L, B]], 2: [[B, R]], 3: [[L, R]], 4: [[T, R]], 5: [[T, L], [B, R]], 6: [[T, B]], 7: [[T, L]],
                  8: [[T, L]], 9: [[T, B]], 10: [[T, R], [L, B]], 11: [[T, R]], 12: [[L, R]], 13: [[B, R]], 14: [[L, B]] };
      var q = 1 / (sheet.scale || 1); tab[m].forEach(function (s) { segs.push([(s[0][0] + 0.5) * q, (s[0][1] + 0.5) * q, (s[1][0] + 0.5) * q, (s[1][1] + 0.5) * q]); });
    }
    /* chain segments by shared endpoints (keyed to 1/100 px) */
    var key = function (px, py) { return Math.round(px * 100) + "," + Math.round(py * 100); };
    var ends = new Map(), used = new Uint8Array(segs.length);
    segs.forEach(function (s, i) {
      [key(s[0], s[1]), key(s[2], s[3])].forEach(function (kk) { if (!ends.has(kk)) ends.set(kk, []); ends.get(kk).push(i); });
    });
    var lines = [];
    for (var i = 0; i < segs.length; i++) {
      if (used[i]) continue;
      used[i] = 1;
      var line = [[segs[i][0], segs[i][1]], [segs[i][2], segs[i][3]]];
      for (var dir = 0; dir < 2; dir++) {
        var grow = true;
        while (grow) {
          grow = false;
          var tip = dir === 0 ? line[line.length - 1] : line[0];
          var cand = ends.get(key(tip[0], tip[1])) || [];
          for (var c2 = 0; c2 < cand.length; c2++) {
            var j = cand[c2]; if (used[j]) continue;
            var s2 = segs[j], p0 = [s2[0], s2[1]], p1 = [s2[2], s2[3]];
            var nxt = key(p0[0], p0[1]) === key(tip[0], tip[1]) ? p1 : p0;
            if (dir === 0) line.push(nxt); else line.unshift(nxt);
            used[j] = 1; grow = true; break;
          }
        }
      }
      lines.push(line);
    }
    return lines;
  };

  /* Chaikin smoothing for a traced polyline (two passes keep corners honest) */
  G.smooth = function (line, passes) {
    var p = line;
    for (var n = 0; n < (passes || 2); n++) {
      var q = [p[0]];
      for (var i = 0; i < p.length - 1; i++) {
        var a = p[i], b = p[i + 1];
        q.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25]);
        q.push([a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]);
      }
      q.push(p[p.length - 1]); p = q;
    }
    return p;
  };

  G.strokeLines = function (cx, lines, minLen) {
    cx.beginPath();
    lines.forEach(function (ln) {
      if (ln.length < (minLen || 6)) return;
      cx.moveTo(ln[0][0], ln[0][1]);
      for (var i = 1; i < ln.length; i++) cx.lineTo(ln[i][0], ln[i][1]);
    });
    cx.stroke();
  };

  /* Rejection-sample `n` points on water between minD and maxD metres deep,
   * inside an optional predicate, at least `spacing` px apart. Deterministic. */
  G.sampleWater = function (sheet, o) {
    var W = sheet.W0 || sheet.W, H = sheet.H0 || sheet.H, sc = sheet.scale || 1, z = sheet.z, R = AK.rng(o.seed || 1), pts = [], tries = 0;
    var sp = o.spacing || 6, cell = sp, gw = Math.ceil(W / cell), grid = new Map();
    var x0 = o.x0 || 0, y0 = o.y0 || 0, x1 = o.x1 || W, y1 = o.y1 || H;
    var maxT = o.maxTries || o.n * 400;
    while (pts.length < o.n && tries < maxT) {
      tries++;
      var x = x0 + R() * (x1 - x0), y = y0 + R() * (y1 - y0);
      var k = Math.floor(y * sc) * sheet.W + Math.floor(x * sc), dep = -z[k];
      if (!(dep >= (o.minD || 0) && dep <= (o.maxD || 200))) continue;
      if (o.accept && !o.accept(x, y, sheet.lon[k], sheet.lat[k], dep)) continue;
      var gx = Math.floor(x / cell), gy = Math.floor(y / cell), ok = true;
      for (var j = -1; j <= 1 && ok; j++) for (var i = -1; i <= 1 && ok; i++) {
        var lst = grid.get((gy + j) * gw + gx + i);
        if (lst) for (var m = 0; m < lst.length; m++) {
          var p = lst[m]; if ((p[0] - x) * (p[0] - x) + (p[1] - y) * (p[1] - y) < sp * sp) { ok = false; break; }
        }
      }
      if (!ok) continue;
      var kk = gy * gw + gx; if (!grid.has(kk)) grid.set(kk, []); grid.get(kk).push([x, y]);
      pts.push([+x.toFixed(2), +y.toFixed(2)]);
    }
    return pts;
  };


  /* The index-map locator (continuity device): the whole sheet small, with a
   * snow rectangle on the current window. Draws into a canvas element sized
   * w x h CSS px at 2x backing. */
  G.locator = async function (canvas, dem, frameBox, o) {
    o = o || {};
    var w = canvas.clientWidth || 152, h = canvas.clientHeight || 104;
    canvas.width = w * 2; canvas.height = h * 2;
    var c = canvas.getContext("2d"); c.scale(2, 2);
    var proj = G.projection(o.sheetBox || { west: -176, east: -144, south: 51.5, north: 61.8 }, [[2, 2], [w - 2, h - 2]]);
    var sh = G.field(dem, proj, w, h, { step: 2, scale: 2 });
    G.paint(c, sh, { kDepth: 260, gain: 0.52, lift: 0.05, seaShade: 0.2, landEx: 1.6, seaEx: 3 });
    var co = G.contour(sh, 0);
    c.strokeStyle = "rgba(205,178,122,0.8)"; c.lineWidth = 0.6; G.strokeLines(c, co, 4);
    var fb = frameBox, ring = [[fb.west, fb.south], [fb.east, fb.south], [fb.east, fb.north], [fb.west, fb.north]], k, pts = [];
    for (k = 0; k < 4; k++) { var a = ring[k], b = ring[(k + 1) % 4]; for (var t = 0; t <= 10; t++) pts.push(proj([a[0] + (b[0] - a[0]) * t / 10, a[1] + (b[1] - a[1]) * t / 10])); }
    c.strokeStyle = "#F4F8FF"; c.lineWidth = 1.4; c.beginPath(); pts.forEach(function (p, i) { if (i) c.lineTo(p[0], p[1]); else c.moveTo(p[0], p[1]); }); c.closePath(); c.stroke();
    c.strokeStyle = "rgba(169,188,192,0.6)"; c.lineWidth = 1; c.strokeRect(0.5, 0.5, w - 1, h - 1);
  };

  /* Grain tile (house instinct: a small repeating tile, never full-frame turbulence) */
  G.grain = function (cx, W, H, o) {
    o = o || {};
    /* a prime-size tile (509 px) so the repeat never lines up with the device grid into a lattice */
    var t = document.createElement("canvas"), s = o.size || 509; t.width = s; t.height = s;
    var tc = t.getContext("2d"), im = tc.createImageData(s, s), R = AK.rng(o.seed || 7);
    for (var i = 0; i < s * s; i++) { var v = 128 + (R() - 0.5) * 255 * (o.amount || 0.5); im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
    tc.putImageData(im, 0, 0);
    cx.save(); cx.globalAlpha = Math.min(o.alpha || 0.04, 0.035); cx.globalCompositeOperation = "overlay";
    cx.fillStyle = cx.createPattern(t, "repeat"); cx.fillRect(0, 0, W, H); cx.restore();
  };
})(typeof window !== "undefined" ? window : globalThis);

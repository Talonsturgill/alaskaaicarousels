/* akwaterline.js, THE HUNDRED WATERLINES, Carousel No.148's chart bench (2026-12-29).
 *
 * DECK FURNITURE, shared on purpose and kept in a module so bespoke_check
 * strips it as harness, like akstack.js and akrailbelt.js. It supplies the
 * physics of one engraved chart (projection at a stated scale, the land mask,
 * the exact distance field, the waterline isolines, the hillshaded land plate,
 * the knockout and the chart furniture). Every slide's own primary mark
 * (engraving, stipple, terraces, hachure, the relief model) and its own
 * composition stay in the slide.
 *
 * Admiralty waterlining computed exactly: a land mask from the committed DEM,
 * the Felzenszwalb distance transform (AKSTACK.edt), and isolines of that field
 * at a fixed 6 px pitch. One key light for the deck, azimuth 315 (upper left,
 * clockwise from screen up), elevation 35.
 *
 * Needs d3, akgeo.js, akcorridor.js (AKCOR.loadDEM), akstack.js (AKSTACK.edt)
 * and akpost.js (AKPOST.field). Deterministic: no Math.random anywhere. */
(function (global) {
  "use strict";
  var WL = {};
  var DW = 1080, DH = 1350, PI = Math.PI, D2R = PI / 180;
  WL.PAL = {
    plate: "#03070C", sea: "#07101A", land: "#0B1520", hiL: "#2B3B48", hiS: "#04080D",
    shadow: "#020509", silver: "#B4C3CC", lip: "#DCE6EC", snow: "#F4F8FF", pend: "#7E8E98",
    furn: "#8A99A3", txt: "#F4F8FF", txt2: "#A7B4BC", fix: "#46545F", gold: "#FFC72C"
  };
  WL.SEED = 20261229;
  WL.KEY = { az: 315, el: 35 };
  WL.PITCH = 6;          /* design px between waterlines */
  WL.FEE = 1.65;         /* C03: the gold isoline sits at 1.65 pitches, 9.9 px */

  function hexRGB(h) { h = h.replace("#", ""); return [parseInt(h.substr(0, 2), 16), parseInt(h.substr(2, 2), 16), parseInt(h.substr(4, 2), 16)]; }
  WL.rgb = hexRGB;
  WL.lightVec = function (az, el) {
    var a = az * D2R, e = el * D2R;
    return [Math.cos(e) * Math.sin(a), -Math.cos(e) * Math.cos(a), Math.sin(e)];
  };

  /* ---- data -------------------------------------------------------------- */
  WL.load = async function (A, dems) {
    var st = await (await fetch(A + "/geo/alaska-state.geo.json")).json();
    var gaz = await (await fetch(A + "/geo/ak-gazetteer.json")).json();
    var D = {};
    for (var i = 0; i < dems.length; i++) D[dems[i]] = await global.AKCOR.loadDEM(A, dems[i]);
    return { state: st, gaz: gaz, dem: D };
  };
  /* round 3: a uniform cubic B-spline over a DEM's posts, for SHADING only.
   * The loader's monotone cubic (Steffen) holds the posts exactly but flattens
   * its tangents at every local extremum, so a slope read off it per device
   * pixel prints the z7 cells as square blocks. The B-spline is C2 and never
   * shows the grid; it smooths by about one post, which the hillshade wants
   * and the coast (still taken from the field) never sees. */
  WL.bspline = function (dem) {
    var m = dem.meta, at = dem.at;
    var wt = function (t, w) { var t2 = t * t, t3 = t2 * t, u = 1 - t; w[0] = u * u * u / 6; w[1] = (3 * t3 - 6 * t2 + 4) / 6; w[2] = (-3 * t3 + 3 * t2 + 3 * t + 1) / 6; w[3] = t3 / 6; };
    var wx = [0, 0, 0, 0], wy = [0, 0, 0, 0];
    return function (lon, lat) {
      var fi = (lon - m.west) / m.dlon, fj = (m.north - lat) / m.dlat, i = Math.floor(fi), j = Math.floor(fj);
      wt(fi - i, wx); wt(fj - j, wy);
      var s = 0;
      for (var b = 0; b < 4; b++) { var r = 0; for (var a = 0; a < 4; a++) r += wx[a] * at(i - 1 + a, j - 1 + b); s += wy[b] * r; }
      return s;
    };
  };
  /* first DEM in the list that covers the point wins; NaN off every DEM.
   * fn.shade is the same choice through WL.bspline, which WL.relief uses */
  WL.sampler = function (list) {
    var fn = function (lon, lat) {
      for (var i = 0; i < list.length; i++) if (list[i].inside(lon, lat)) return list[i].sample(lon, lat);
      return NaN;
    };
    var bs = list.map(function (d) { return WL.bspline(d); });
    fn.shade = function (lon, lat) {
      for (var i = 0; i < list.length; i++) if (list[i].inside(lon, lat)) return bs[i](lon, lat);
      return NaN;
    };
    return fn;
  };

  /* round 3: a fine DEM over a coarse one with no seam. Inside `fine`, the
   * weight ramps from 0 at its border to 1 at `ramp` degrees in (0.04), so the
   * z10 relief fades into the z7 field instead of printing a straight edge */
  WL.blendSampler = function (fine, coarse, ramp) {
    ramp = ramp || 0.04;
    var m = fine.meta;
    var mk = function (fs, cs) {
      return function (lon, lat) {
        var hc = coarse.inside(lon, lat) ? cs(lon, lat) : NaN;
        if (!fine.inside(lon, lat)) return hc;
        var e = Math.min(lon - m.west, m.east - lon, (lat - m.south) * 1.7, (m.north - lat) * 1.7);
        var w = Math.max(0, Math.min(1, e / ramp)); w = w * w * (3 - 2 * w);
        var hf = fs(lon, lat);
        if (hc !== hc) return hf;
        return hf * w + hc * (1 - w);
      };
    };
    var fn = mk(fine.sample, coarse.sample);
    fn.shade = mk(WL.bspline(fine), WL.bspline(coarse));
    return fn;
  };

  /* ---- projection at a stated scale -------------------------------------- */
  function kmStep(lon, lat, brg, km) {
    var R = 6371.0088, b = brg * D2R, d = km / R, la = lat * D2R, lo = lon * D2R;
    var la2 = Math.asin(Math.sin(la) * Math.cos(d) + Math.cos(la) * Math.sin(d) * Math.cos(b));
    var lo2 = lo + Math.atan2(Math.sin(b) * Math.sin(d) * Math.cos(la), Math.cos(d) - Math.sin(la) * Math.sin(la2));
    return [lo2 / D2R, la2 / D2R];
  }
  WL.kmStep = kmStep;
  function dist(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]); }
  WL.pxPerKm = function (proj, c) {
    var e = proj(kmStep(c[0], c[1], 90, 50)), w = proj(kmStep(c[0], c[1], 270, 50));
    var n = proj(kmStep(c[0], c[1], 0, 50)), s = proj(kmStep(c[0], c[1], 180, 50));
    return (dist(e, w) + dist(n, s)) / 200;
  };
  /* the full-state canonical fit, then zoomed so 100 km at `center` measures
   * `px100` design px and `center` lands at screen `at` */
  WL.chart = function (state, center, at, px100) {
    var proj = global.AKGeo.alaskaProjection(state, [[0, 0], [DW, DH]]);
    var k = WL.pxPerKm(proj, center);
    global.AKGeo.zoomTo(proj, state, center, at, px100 / 100 / k);
    return proj;
  };
  /* local north at a point, degrees clockwise from screen up */
  WL.north = function (proj, ll) {
    var p0 = proj(ll), p1 = proj([ll[0], ll[1] + 0.1]);
    return Math.atan2(p1[0] - p0[0], p0[1] - p1[1]) / D2R;
  };

  /* ---- the field: heights, land mask, exact distance -----------------------
   * o: {cell: design px per post (1.5), pad: design px beyond the frame (620),
   *     minKm2: drop land components under this, px100: the chart scale,
   *     outside: height off every DEM (-50, sea)} */
  WL.field = function (proj, sample, o) {
    o = o || {};
    var cell = o.cell || 1.5, pad = o.pad == null ? 620 : o.pad;
    var gx0 = -pad, gy0 = -pad;
    var cols = Math.ceil((DW + 2 * pad) / cell) + 1, rows = Math.ceil((DH + 2 * pad) / cell) + 1;
    var S = 8, cc = Math.ceil(cols / S) + 2, cr = Math.ceil(rows / S) + 2;
    var LON = new Float64Array(cc * cr), LAT = new Float64Array(cc * cr), i, j, k;
    for (j = 0; j < cr; j++) for (i = 0; i < cc; i++) {
      var ll = proj.invert([gx0 + i * S * cell, gy0 + j * S * cell]);
      LON[j * cc + i] = ll[0]; LAT[j * cc + i] = ll[1];
    }
    var outside = o.outside == null ? -50 : o.outside;
    var h = new Float32Array(cols * rows);
    for (j = 0; j < rows; j++) {
      var fj = j / S, jj = Math.floor(fj), v = fj - jj;
      for (i = 0; i < cols; i++) {
        var fi = i / S, ii = Math.floor(fi), u = fi - ii, q = jj * cc + ii;
        var lon = (LON[q] * (1 - u) + LON[q + 1] * u) * (1 - v) + (LON[q + cc] * (1 - u) + LON[q + cc + 1] * u) * v;
        var lat = (LAT[q] * (1 - u) + LAT[q + 1] * u) * (1 - v) + (LAT[q + cc] * (1 - u) + LAT[q + cc + 1] * u) * v;
        var hv = sample(lon, lat);
        /* round 3: no-data is sea. Off every DEM (NaN) and a terrarium no-data
         * value (the int16 limits, below the deepest trench or above Denali)
         * both read as open water, so a DEM's border never seeds land or a
         * medial ridge in the distance field */
        h[j * cols + i] = (hv !== hv || hv < -11500 || hv > 9000) ? outside : hv;
      }
    }
    var mask = new Uint8Array(cols * rows);
    for (k = 0; k < mask.length; k++) mask[k] = h[k] > 0 ? 1 : 0;
    var ppk = o.px100 ? o.px100 / 100 : WL.pxPerKm(proj, proj.invert([DW / 2, DH / 2]));
    var dropped = 0;
    if (o.minKm2) {
      var minCells = o.minKm2 * (ppk * ppk) / (cell * cell);
      var lab = new Int32Array(cols * rows), stack = new Int32Array(cols * rows), id = 0;
      for (k = 0; k < mask.length; k++) {
        if (!mask[k] || lab[k]) continue;
        id++; var sp = 0, members = [k]; stack[sp++] = k; lab[k] = id;
        while (sp) {
          var c = stack[--sp], cx = c % cols, cy = (c - cx) / cols;
          var nb = [cx > 0 ? c - 1 : -1, cx < cols - 1 ? c + 1 : -1, cy > 0 ? c - cols : -1, cy < rows - 1 ? c + cols : -1];
          for (var t = 0; t < 4; t++) { var n = nb[t]; if (n >= 0 && mask[n] && !lab[n]) { lab[n] = id; stack[sp++] = n; members.push(n); } }
        }
        if (members.length < minCells) { for (t = 0; t < members.length; t++) { mask[members[t]] = 0; h[members[t]] = -1; } dropped++; }
      }
    }
    /* o.closePx (round 3): a morphological closing of the land mask by this
     * many design px, before fillKm2. A z7 DEM cuts the Peninsula with
     * channels and lagoon mouths a few cells wide; closing seals mouths under
     * 2 x closePx so the lagoons behind them become enclosed holes that
     * fillKm2 then fills. Cells the closing adds become land at 1 m. */
    var closed = 0;
    if (o.closePx) {
      var Rc = o.closePx / cell;
      var dl = global.AKSTACK.edt(mask, cols, rows), dil = new Uint8Array(cols * rows);
      for (k = 0; k < mask.length; k++) dil[k] = dl[k] - 0.5 <= Rc ? 1 : 0;
      var inv = new Uint8Array(cols * rows); for (k = 0; k < mask.length; k++) inv[k] = dil[k] ? 0 : 1;
      var de = global.AKSTACK.edt(inv, cols, rows);
      for (k = 0; k < mask.length; k++) if (!mask[k] && dil[k] && de[k] - 0.5 > Rc) { mask[k] = 1; h[k] = 1; closed++; }
    }
    /* o.fillKm2 (round 2): sea holes under this area that never reach the
     * grid edge (lagoons, a z7 DEM's pits) become flat land at 1 m, so the
     * coast, the waterlines and the gold don't scribble round them */
    var filled = 0;
    if (o.fillKm2) {
      var maxCells = o.fillKm2 * (ppk * ppk) / (cell * cell);
      var lab2 = new Uint8Array(cols * rows), st2 = new Int32Array(cols * rows);
      for (k = 0; k < mask.length; k++) {
        if (mask[k] || lab2[k]) continue;
        var sp2 = 0, mem = [k], edge = false; st2[sp2++] = k; lab2[k] = 1;
        while (sp2) {
          var c2 = st2[--sp2], x2 = c2 % cols, y2 = (c2 - x2) / cols;
          if (x2 === 0 || y2 === 0 || x2 === cols - 1 || y2 === rows - 1) edge = true;
          var nb2 = [x2 > 0 ? c2 - 1 : -1, x2 < cols - 1 ? c2 + 1 : -1, y2 > 0 ? c2 - cols : -1, y2 < rows - 1 ? c2 + cols : -1];
          for (var t2 = 0; t2 < 4; t2++) { var n2 = nb2[t2]; if (n2 >= 0 && !mask[n2] && !lab2[n2]) { lab2[n2] = 1; st2[sp2++] = n2; if (mem.length <= maxCells) mem.push(n2); } }
        }
        if (!edge && mem.length <= maxCells) { for (t2 = 0; t2 < mem.length; t2++) { mask[mem[t2]] = 1; h[mem[t2]] = 1; } filled++; }
      }
    }
    var dCells = global.AKSTACK.edt(mask, cols, rows);
    var d = new Float32Array(cols * rows);
    for (k = 0; k < d.length; k++) d[k] = mask[k] ? 0 : Math.max(0, (dCells[k] - 0.5)) * cell;
    /* a light 3x3 box twice over the sea side, the 1.5 px Gaussian of the recipe,
     * so the isolines carry no stair of the integer distances */
    for (var pass = 0; pass < 2; pass++) {
      var src = Float32Array.from(d);
      for (j = 1; j < rows - 1; j++) for (i = 1; i < cols - 1; i++) {
        k = j * cols + i; if (mask[k]) continue;
        d[k] = (src[k - cols - 1] + src[k - cols] + src[k - cols + 1] + src[k - 1] + src[k] + src[k + 1] + src[k + cols - 1] + src[k + cols] + src[k + cols + 1]) / 9;
      }
    }
    return { cols: cols, rows: rows, cell: cell, gx0: gx0, gy0: gy0, h: h, mask: mask, d: d, ppk: ppk, dropped: dropped, filled: filled, closed: closed,
      /* round 3: the projection and the sampler ride along, so WL.relief can
       * shade at the device pixel straight from the DEM */
      proj: proj, sample: sample, outside: outside,
      /* nearest post value at a design point */
      hAt: function (x, y) { var ii2 = Math.round((x - gx0) / cell), jj2 = Math.round((y - gy0) / cell); if (ii2 < 0 || jj2 < 0 || ii2 >= cols || jj2 >= rows) return outside; return h[jj2 * cols + ii2]; },
      dAt: function (x, y) { var ii2 = Math.round((x - gx0) / cell), jj2 = Math.round((y - gy0) / cell); if (ii2 < 0 || jj2 < 0 || ii2 >= cols || jj2 >= rows) return 1e9; return d[jj2 * cols + ii2]; } };
  };

  /* ---- isolines ------------------------------------------------------------
   * which: 'd' (distance to land, design px; a ring at v encloses land and the
   * sea within v of it) or 'h' (height, metres). crop is [x0,y0,x1,y1] in
   * design px; keep it outside the frame so d3's closure along the crop edge is
   * never on the picture. Returns [{value, rings:[[[x,y],...],...]}]. */
  function chaikin(r, n) {
    for (var p = 0; p < n; p++) {
      var o = [], L = r.length;
      for (var i = 0; i < L; i++) {
        var a = r[i], b = r[(i + 1) % L];
        o.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]);
      }
      r = o;
    }
    return r;
  }
  WL.chaikin = chaikin;
  function ringArea(r) { var s = 0; for (var i = 0, L = r.length; i < L; i++) { var a = r[i], b = r[(i + 1) % L]; s += a[0] * b[1] - b[0] * a[1]; } return Math.abs(s / 2); }
  function ringLen(r) { var s = 0; for (var i = 0, L = r.length; i < L; i++) { var a = r[i], b = r[(i + 1) % L]; s += Math.hypot(b[0] - a[0], b[1] - a[1]); } return s; }
  WL.ringLen = ringLen;
  WL.ringArea = ringArea;
  /* round 3, THE LAY CULL: a lifted lay bunches where the land is steep, and
   * lines closer than about 1.6 design px print as moire. Given a lay line's
   * integer level and the local spacing between levels (design px, 1 / the
   * gradient of the level field), keep only every 2^k-th level, the smallest
   * k that spaces the kept lines at least `min` (1.6) px apart. Coarsening
   * by powers of two keeps the surviving lines continuous as the slope eases. */
  WL.layKeep = function (level, spacing, min) {
    min = min == null ? 1.6 : min;
    var k = 1; while (spacing * k < min && k < 64) k *= 2;
    var n = Math.round(level - 0.5); return ((n % k) + k) % k === 0;
  };
  /* round 3, THE GENERALISED ISOLINE: the v px isoline of the land mask closed
   * by R design px, so a line that must run as one clean coastline (the gold)
   * steps across inlet mouths and lagoon channels narrower than 2R instead of
   * scribbling into them. o.where(x, y) -> bool limits the closing to a region
   * (the rest keeps the true coast). Returns rings like WL.isolines. */
  WL.closedRings = function (F, v, R, o) {
    o = o || {};
    var cols = F.cols, rows = F.rows, n = cols * rows, k, Rc = R / F.cell;
    var dl = global.AKSTACK.edt(F.mask, cols, rows), inv = new Uint8Array(n);
    for (k = 0; k < n; k++) inv[k] = dl[k] - 0.5 <= Rc ? 0 : 1;
    var de = global.AKSTACK.edt(inv, cols, rows), m = new Uint8Array(n);
    for (k = 0; k < n; k++) {
      m[k] = F.mask[k];
      if (!m[k] && !inv[k] && de[k] - 0.5 > Rc) {
        if (!o.where) m[k] = 1; else { var cx = k % cols, cy = (k - cx) / cols; if (o.where(F.gx0 + cx * F.cell, F.gy0 + cy * F.cell)) m[k] = 1; }
      }
    }
    var dc = global.AKSTACK.edt(m, cols, rows), d = new Float32Array(n);
    for (k = 0; k < n; k++) d[k] = m[k] ? 0 : Math.max(0, dc[k] - 0.5) * F.cell;
    for (var pass = 0; pass < 2; pass++) { var src = Float32Array.from(d);
      for (var j = 1; j < rows - 1; j++) for (var i = 1; i < cols - 1; i++) { k = j * cols + i; if (m[k]) continue;
        d[k] = (src[k - cols - 1] + src[k - cols] + src[k - cols + 1] + src[k - 1] + src[k] + src[k + 1] + src[k + cols - 1] + src[k + cols] + src[k + cols + 1]) / 9; } }
    WL._lastClosed = m;
    return WL.isolines({ cols: cols, rows: rows, cell: F.cell, gx0: F.gx0, gy0: F.gy0, h: F.h, mask: m, d: d }, "d", [v], o)[0].rings;
  };
  WL.isolines = function (F, which, values, o) {
    o = o || {};
    var crop = o.crop || [-24, -24, DW + 24, DH + 24];
    var i0 = Math.max(0, Math.floor((crop[0] - F.gx0) / F.cell)), j0 = Math.max(0, Math.floor((crop[1] - F.gy0) / F.cell));
    var i1 = Math.min(F.cols, Math.ceil((crop[2] - F.gx0) / F.cell)), j1 = Math.min(F.rows, Math.ceil((crop[3] - F.gy0) / F.cell));
    var cw = i1 - i0, ch = j1 - j0, data = new Float64Array(cw * ch), src = which === "d" ? F.d : F.h, sg = which === "d" ? -1 : 1;
    for (var j = 0; j < ch; j++) for (var i = 0; i < cw; i++) data[j * cw + i] = sg * src[(j + j0) * F.cols + i + i0];
    var gen = global.d3.contours().size([cw, ch]).smooth(true);
    /* round 3: o.minLen (24 design px by default) culls rings shorter than
     * that before smoothing, the faceted specks and bullseye pips a z7 DEM's
     * single cells leave in the waterline field; pass 0 to keep them */
    var minArea = o.minArea == null ? 12 : o.minArea, sm = o.smooth == null ? 2 : o.smooth, minLen = o.minLen == null ? 24 : o.minLen;
    var out = [];
    for (var t = 0; t < values.length; t++) {
      var g = gen.contour(data, sg * values[t]), rings = [];
      for (var p = 0; p < g.coordinates.length; p++) for (var q = 0; q < g.coordinates[p].length; q++) {
        var r = g.coordinates[p][q];
        if (r.length < 5) continue;
        var rr = new Array(r.length - 1);
        for (var m = 0; m < r.length - 1; m++) rr[m] = [F.gx0 + (i0 + r[m][0] - 0.5) * F.cell, F.gy0 + (j0 + r[m][1] - 0.5) * F.cell];
        if (ringArea(rr) < minArea) continue;
        if (minLen > 0 && ringLen(rr) < minLen) continue;
        rings.push(sm ? chaikin(rr, sm) : rr);
      }
      out.push({ value: values[t], rings: rings });
    }
    return out;
  };
  WL.tracePath = function (cx, rings) { for (var i = 0; i < rings.length; i++) { var r = rings[i]; cx.moveTo(r[0][0], r[0][1]); for (var k = 1; k < r.length; k++) cx.lineTo(r[k][0], r[k][1]); cx.closePath(); } };
  WL.svgD = function (rings) {
    var s = "";
    for (var i = 0; i < rings.length; i++) { var r = rings[i]; s += "M" + r[0][0].toFixed(1) + " " + r[0][1].toFixed(1); for (var k = 1; k < r.length; k++) s += "L" + r[k][0].toFixed(1) + " " + r[k][1].toFixed(1); s += "Z"; }
    return s;
  };

  /* ---- the grooves: 0.75 px silver with a 0.5 px lit lip toward the key ----
   * o: {n: 100, a0: 0.55, a1: 0.04, width, lip, from: first index} */
  WL.grooves = function (cx, F, o) {
    o = o || {};
    var n = o.n || 100, a0 = o.a0 == null ? 0.55 : o.a0, a1 = o.a1 == null ? 0.04 : o.a1, from = o.from || 1;
    var vals = []; for (var k = from; k <= n; k++) vals.push(k * WL.PITCH);
    var iso = WL.isolines(F, "d", vals, o);
    var L = WL.lightVec(WL.KEY.az, WL.KEY.el), lx = L[0] / Math.hypot(L[0], L[1]) * 0.5, ly = L[1] / Math.hypot(L[0], L[1]) * 0.5;
    cx.save(); cx.lineJoin = "round"; cx.lineCap = "round";
    for (var t = 0; t < iso.length; t++) {
      var idx = from + t, a = a0 + (a1 - a0) * (idx - 1) / (n - 1);
      if (o.alphaAt) a = o.alphaAt(idx, a);
      if (a <= 0.004) continue;
      /* the groove's floor: a hair of plate shadow on the lee side */
      cx.beginPath(); WL.tracePath(cx, iso[t].rings);
      cx.strokeStyle = "rgba(2,5,9," + Math.min(0.9, a * 1.3).toFixed(3) + ")"; cx.lineWidth = 0.9;
      cx.save(); cx.translate(-lx, -ly); cx.stroke(); cx.restore();
      cx.strokeStyle = o.ink || WL.PAL.silver; cx.globalAlpha = a; cx.lineWidth = o.width || 0.75; cx.stroke();
      cx.save(); cx.translate(lx * 0.7, ly * 0.7);
      cx.strokeStyle = WL.PAL.lip; cx.globalAlpha = a * 0.85; cx.lineWidth = o.lip || 0.5; cx.stroke(); cx.restore();
      cx.globalAlpha = 1;
    }
    cx.restore();
    return iso;
  };

  /* ---- the land plate: hillshade at the device pixel ----------------------
   * Draws onto a fresh 2x canvas the size of the frame and returns it.
   * o: {az, el, z (vertical exaggeration), ramp: [[t, hex]...], hyps: metres
   * for the full snow lift, region [x,y,w,h] design px, ao} */
  WL.relief = function (F, o) {
    o = o || {};
    var cv = document.createElement("canvas"); cv.width = DW * 2; cv.height = DH * 2;
    var c = cv.getContext("2d"), reg = o.region || [0, 0, DW, DH];
    var px0 = Math.max(0, Math.floor(reg[0] * 2)), py0 = Math.max(0, Math.floor(reg[1] * 2));
    var px1 = Math.min(DW * 2, Math.ceil((reg[0] + reg[2]) * 2)), py1 = Math.min(DH * 2, Math.ceil((reg[1] + reg[3]) * 2));
    var W = px1 - px0, H = py1 - py0;
    if (W <= 0 || H <= 0) return cv;
    var img = c.createImageData(W, H), od = img.data;
    var fld = global.AKPOST.field(F.h, F.cols, F.rows, { mode: "bspline" });
    /* the slope is read off a lightly smoothed copy (o.smooth posts) so the z7
     * DEM's cells never print as blotches; the coast still comes from the raw */
    var gfl = o.smooth ? global.AKPOST.field(boxBlurF(F.h, F.cols, F.rows, o.smooth), F.cols, F.rows, { mode: "bspline" }) : fld;
    var L = WL.lightVec(o.az == null ? WL.KEY.az : o.az, o.el == null ? WL.KEY.el : o.el);
    var z = o.z == null ? 3 : o.z, cellM = F.cell / F.ppk * 1000;
    var ramp = (o.ramp || [[0, "#04080D"], [0.4, "#0F1B27"], [0.62, "#1A2938"], [0.82, "#314556"], [1, "#7A8FA0"]]).map(function (s) { return [s[0], hexRGB(s[1])]; });
    var snow = hexRGB(o.snow || "#8E9FAC"), hyps = o.hyps || 1800, ao = o.ao == null ? 0.35 : o.ao;
    var flat = L[2];
    /* a coarse land test so open sea costs nothing */
    var near = function (gx, gy) { var ii = Math.round(gx), jj = Math.round(gy); for (var dj = -2; dj <= 2; dj++) for (var di = -2; di <= 2; di++) { var a = ii + di, b = jj + dj; if (a >= 0 && b >= 0 && a < F.cols && b < F.rows && F.mask[b * F.cols + a]) return true; } return false; };
    var blur = null;
    if (ao > 0) blur = global.AKPOST.field(boxBlurF(F.h, F.cols, F.rows, Math.max(2, Math.round(10 / F.cell))), F.cols, F.rows, { mode: "bspline" });
    /* ROUND 3, THE DEVICE-PIXEL HILLSHADE. Round 2 read the slope off the
     * field's 1.5 design px posts through a B-spline (and o.smooth posts of
     * box blur on top), so a z7 DEM printed as a stretched raster with
     * blooming streaks. Now, when the field carries its projection and
     * sampler (every WL.field since round 3), each device pixel gets its own
     * height straight from the DEM (through the sampler's .shade, a cubic
     * B-spline, when it has one; o.shade overrides), and the slope is the
     * central difference of those heights, one device px apart. No canvas is
     * scaled up and no blur is applied; o.smooth is ignored in this mode.
     * The coast (coverage) still comes from the field, so it matches the
     * coast stroke, the waterlines and the dropped or filled components.
     * o.device: false restores round 2's path. */
    var HD = null, mpd = 1000 / (F.ppk * 2);
    if (o.device !== false && F.sample && F.proj) {
      HD = new Float32Array(W * H); HD.fill(NaN);
      var shadeS = o.shade || F.sample.shade || F.sample;
      var LS = 8, lc = Math.ceil(W / LS) + 2, lr = Math.ceil(H / LS) + 2, LO = new Float64Array(lc * lr), LA = new Float64Array(lc * lr);
      for (var lj = 0; lj < lr; lj++) for (var li = 0; li < lc; li++) { var q0 = F.proj.invert([(px0 + li * LS) / 2, (py0 + lj * LS) / 2]); LO[lj * lc + li] = q0[0]; LA[lj * lc + li] = q0[1]; }
      for (var yy = 0; yy < H; yy++) {
        var ty = yy / LS, tj = Math.floor(ty), tv = ty - tj, gyy = ((py0 + yy + 0.5) / 2 - F.gy0) / F.cell;
        for (var xx = 0; xx < W; xx++) {
          if (!near((((px0 + xx + 0.5) / 2) - F.gx0) / F.cell, gyy)) { continue; }
          var tx = xx / LS, ti = Math.floor(tx), tu = tx - ti, qq = tj * lc + ti;
          var lon2 = (LO[qq] * (1 - tu) + LO[qq + 1] * tu) * (1 - tv) + (LO[qq + lc] * (1 - tu) + LO[qq + lc + 1] * tu) * tv;
          var lat2 = (LA[qq] * (1 - tu) + LA[qq + 1] * tu) * (1 - tv) + (LA[qq + lc] * (1 - tu) + LA[qq + lc + 1] * tu) * tv;
          var hs2 = shadeS(lon2, lat2);
          HD[yy * W + xx] = (hs2 !== hs2 || hs2 < 0 || hs2 > 9000) ? 0 : hs2;
        }
      }
    }
    var hdAt = function (x, y) { if (x < 0 || y < 0 || x >= W || y >= H) return NaN; return HD[y * W + x]; };
    for (var y = 0; y < H; y++) {
      var dy = (py0 + y + 0.5) / 2, gy = (dy - F.gy0) / F.cell;
      for (var x = 0; x < W; x++) {
        var dx = (px0 + x + 0.5) / 2, gx = (dx - F.gx0) / F.cell;
        if ((x & 3) === 0 || true) { if (!near(gx, gy)) { x += 3; continue; } }
        var hv = fld.at(gx, gy);
        var g0 = fld.grad(gx, gy), gr = gfl === fld ? g0 : gfl.grad(gx, gy);
        var gm = Math.hypot(g0[0], g0[1]) / F.cell * 0.5;     /* metres per device px */
        var sd = hv / Math.max(gm, 0.4);                        /* signed device px to the coast */
        var cov = sd > 1 ? 1 : sd < -1 ? 0 : (sd + 1) / 2;
        if (cov <= 0) continue;
        var hx = gr[0] / cellM * z, hy = gr[1] / cellM * z, hsh = hv;
        if (HD) {
          var c0 = HD[y * W + x];
          if (c0 === c0) {
            var xl = hdAt(x - 1, y), xr = hdAt(x + 1, y), yu = hdAt(x, y - 1), ydn = hdAt(x, y + 1);
            if (xl !== xl) xl = c0; if (xr !== xr) xr = c0; if (yu !== yu) yu = c0; if (ydn !== ydn) ydn = c0;
            hx = (xr - xl) / 2 / mpd * z; hy = (ydn - yu) / 2 / mpd * z; hsh = c0;
          }
        }
        var nl = 1 / Math.sqrt(hx * hx + hy * hy + 1);
        var lam = (-hx * L[0] - hy * L[1] + L[2]) * nl;
        var tt = 0.62 + (lam - flat) * 1.25;
        if (blur) { var cav = (blur.at(gx, gy) - hv) / 220; tt -= ao * Math.max(0, Math.min(1, cav)); }
        tt = tt < 0 ? 0 : tt > 1 ? 1 : tt;
        var col = rampAt(ramp, tt);
        var sn = Math.max(0, Math.min(1, (hsh - hyps * 0.45) / (hyps * 0.55))) * Math.max(0.2, Math.min(1, tt * 1.4));
        var o4 = (y * W + x) * 4;
        od[o4] = col[0] + (snow[0] - col[0]) * sn * 0.6; od[o4 + 1] = col[1] + (snow[1] - col[1]) * sn * 0.6; od[o4 + 2] = col[2] + (snow[2] - col[2]) * sn * 0.6;
        od[o4 + 3] = cov * 255;
      }
    }
    c.putImageData(img, px0, py0);
    return cv;
  };
  function rampAt(r, t) {
    for (var i = 1; i < r.length; i++) if (t <= r[i][0]) {
      var a = r[i - 1], b = r[i], u = (t - a[0]) / (b[0] - a[0]);
      return [a[1][0] + (b[1][0] - a[1][0]) * u, a[1][1] + (b[1][1] - a[1][1]) * u, a[1][2] + (b[1][2] - a[1][2]) * u];
    }
    return r[r.length - 1][1];
  }
  WL.rampAt = rampAt;
  function boxBlurF(src, W, H, R) {
    var tmp = new Float32Array(W * H), out = new Float32Array(W * H), n = 2 * R + 1, x, y, acc;
    var cl = function (v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; };
    for (y = 0; y < H; y++) { acc = 0; for (x = -R; x <= R; x++) acc += src[y * W + cl(x, 0, W - 1)];
      for (x = 0; x < W; x++) { tmp[y * W + x] = acc / n; acc += src[y * W + cl(x + R + 1, 0, W - 1)] - src[y * W + cl(x - R, 0, W - 1)]; } }
    for (x = 0; x < W; x++) { acc = 0; for (y = -R; y <= R; y++) acc += tmp[cl(y, 0, H - 1) * W + x];
      for (y = 0; y < H; y++) { out[y * W + x] = acc / n; acc += tmp[cl(y + R + 1, 0, H - 1) * W + x] - tmp[cl(y - R, 0, H - 1) * W + x]; } }
    return out;
  }
  WL.boxBlur = boxBlurF;

  /* the plate lifted off the sea: drop shadow 4 px toward 135 degrees, blur 10,
   * #020509 at 0.6, plus a wide 28 px ambient at 0.25. ctx is a 2x canvas. */
  WL.lift = function (ctx, plate, o) {
    o = o || {};
    var s = o.scale || 1;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.shadowColor = "rgba(2,5,9," + (o.ambient == null ? 0.25 : o.ambient) + ")"; ctx.shadowBlur = 56 * s; ctx.shadowOffsetX = 0; ctx.shadowOffsetY = 0;
    ctx.drawImage(plate, 0, 0);
    ctx.shadowColor = "rgba(2,5,9," + (o.drop == null ? 0.6 : o.drop) + ")"; ctx.shadowBlur = 20 * s;
    ctx.shadowOffsetX = 4 * Math.sin(135 * D2R) * 2 * s; ctx.shadowOffsetY = -4 * Math.cos(135 * D2R) * 2 * s;
    ctx.drawImage(plate, 0, 0);
    ctx.restore();
  };

  /* ---- the plate RAISED (round 2): the land lifts off the sea ---------------
   * Round 1's WL.lift drew a 4 px shadow under a plate whose own edge was soft,
   * and every critic said the land did not lift. WL.raise draws, on a 2x
   * context: a wide ambient, a drop shadow o.off design px toward 135 degrees,
   * the plate, then two crisp one-sided rims cut from the plate's own
   * silhouette, a lit lip on the faces toward the key (northwest) and a dark
   * lee rim on the faces away from it. WL.shadowCut erases the grooves under
   * the shadow's footprint so the plate visibly stands above the engraving.
   * o: {off: 7, blur: 12, drop: 0.8, ambient: 0.3, amb: 26, rim: 1.4,
   *     rimLit: 0.55, rimLee: 0.65, lip: hex, mask: a koMask that thins the rims} */
  function silhouette(plate, color, alpha, dx, dy, blur) {
    var c = document.createElement("canvas"); c.width = plate.width; c.height = plate.height;
    var x = c.getContext("2d");
    if (blur) x.filter = "blur(" + blur + "px)";
    x.drawImage(plate, dx || 0, dy || 0); x.filter = "none";
    x.globalCompositeOperation = "source-in"; x.globalAlpha = alpha; x.fillStyle = color; x.fillRect(0, 0, c.width, c.height);
    return c;
  }
  WL.silhouette = silhouette;
  WL.raise = function (ctx, plate, o) {
    o = o || {};
    var off = (o.off == null ? 7 : o.off) * 2, sx = off * Math.SQRT1_2, sy = off * Math.SQRT1_2;
    var rim = (o.rim == null ? 1.4 : o.rim) * 2;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.drawImage(silhouette(plate, WL.PAL.shadow, o.ambient == null ? 0.3 : o.ambient, 0, 0, (o.amb == null ? 26 : o.amb) * 2 * 0.5), 0, 0);
    ctx.drawImage(silhouette(plate, WL.PAL.shadow, o.drop == null ? 0.8 : o.drop, sx, sy, (o.blur == null ? 12 : o.blur)), 0, 0);
    ctx.drawImage(plate, 0, 0);
    var lit = silhouette(plate, o.lip || WL.PAL.lip, o.rimLit == null ? 0.55 : o.rimLit, 0, 0, 0);
    var lx = lit.getContext("2d"); lx.globalCompositeOperation = "destination-out"; lx.globalAlpha = 1; lx.drawImage(plate, rim * Math.SQRT1_2, rim * Math.SQRT1_2);
    var lee = silhouette(plate, WL.PAL.shadow, o.rimLee == null ? 0.65 : o.rimLee, 0, 0, 0);
    var ex = lee.getContext("2d"); ex.globalCompositeOperation = "destination-out"; ex.globalAlpha = 1; ex.drawImage(plate, -rim * Math.SQRT1_2, -rim * Math.SQRT1_2);
    /* o.mask, a koMask: the rims are strokes too, so they thin round type */
    if (o.mask) { WL.koApply(lit, o.mask); WL.koApply(lee, o.mask); }
    ctx.filter = "blur(0.6px)"; ctx.drawImage(lit, 0, 0); ctx.drawImage(lee, 0, 0); ctx.filter = "none";
    ctx.restore();
  };
  WL.shadowCut = function (grooves, plate, o) {
    o = o || {};
    var off = (o.off == null ? 7 : o.off) * 2;
    var sh = silhouette(plate, "#000", 1, off * Math.SQRT1_2, off * Math.SQRT1_2, (o.blur == null ? 12 : o.blur) * 1.2);
    WL.koApply(grooves, sh, o.k == null ? 0.6 : o.k);
  };

  /* ---- the cartographic knockout: everything art stops `gap` short of every
   * text rect, feathered. Punches a 2x art canvas with destination-out. */
  WL.rectsOf = function (sel, extra) {
    var out = [];
    document.querySelectorAll(sel).forEach(function (el) { var b = el.getBoundingClientRect(); if (b.width > 0 && b.height > 0) out.push([b.left, b.top, b.width, b.height]); });
    return out.concat(extra || []);
  };
  /* the rendered LINE boxes of each element's text (a Range per text node),
   * so a short last line does not reserve the whole block's width */
  WL.lineRects = function (sel, gap) {
    var out = [];
    document.querySelectorAll(sel).forEach(function (el) {
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n;
      while ((n = w.nextNode())) {
        if (!n.textContent.trim()) continue;
        var rg = document.createRange(); rg.selectNodeContents(n);
        var rs = rg.getClientRects();
        for (var i = 0; i < rs.length; i++) if (rs[i].width > 0) {
          /* trim the half-leading: reserve the glyphs, not the line box */
          var fs = parseFloat(getComputedStyle(el).fontSize), lh = rs[i].height, pad = Math.max(0, (lh - fs * 1.05) / 2);
          out.push([rs[i].left, rs[i].top + pad, rs[i].width, lh - 2 * pad, gap]);
        }
      }
    });
    return out;
  };
  /* the knockout, revised in Phase 8 (2026-12-29 showrunner note 1). A 14 px
   * feather on square rects printed as dark boxy plates behind the type. Now
   * the knockout follows the LETTERING: any rect that is a line box or the
   * box of a text element (.t) is replaced by that element's own glyphs,
   * dilated by a halo of min(gap, 6 + 0.2 x font size) px, the cartographer's
   * mask, so the waterlines end cleanly around the letters. Rects that are
   * not text (needle, scale bar, legend frames, a timeline band) become
   * rounded shapes (a 92 px square needle box becomes a disc). Everything then
   * fades over o.fade px (22) with a seeded value-noise edge (o.irregular). */
  function hash2(i, j, s) { var h = (i * 374761393 + j * 668265263 + s * 2147483647) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; h = h ^ (h >>> 16); return (h >>> 0) / 4294967295; }
  function vnoise(x, y, s) {
    var i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j;
    u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v);
    var a = hash2(i, j, s), b = hash2(i + 1, j, s), c = hash2(i, j + 1, s), d = hash2(i + 1, j + 1, s);
    return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v;
  }
  WL.vnoise = vnoise;
  function textEls() {
    var out = [];
    document.querySelectorAll(".t").forEach(function (el) { if (!el.textContent.trim()) return; var b = el.getBoundingClientRect(); if (b.width > 0 && b.height > 0) out.push({ el: el, b: b }); });
    return out;
  }
  function ownerOf(r, els) {
    var cx = r[0] + r[2] / 2, cy = r[1] + r[3] / 2;
    for (var i = 0; i < els.length; i++) {
      var b = els[i].b;
      /* a line box can overhang a tight line-height vertically: test x containment, y by centre */
      var inEl = cx >= b.left - 1 && cx <= b.right + 1 && cy >= b.top - 2 && cy <= b.bottom + 2 && r[0] >= b.left - 3 && r[0] + r[2] <= b.right + 3;
      var holds = r[0] <= b.left + 1 && r[1] <= b.top + 1 && r[0] + r[2] >= b.right - 1 && r[1] + r[3] >= b.bottom - 1 && r[2] * r[3] <= b.width * b.height * 1.6;
      if (inEl || holds) return els[i];
    }
    return null;
  }
  function drawGlyphs(c, el, grow, box) {
    var cs = getComputedStyle(el), fs = parseFloat(cs.fontSize), up = cs.textTransform === "uppercase";
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) {
      var pcs = getComputedStyle(n.parentElement), font = pcs.fontStyle + " " + pcs.fontWeight + " " + pcs.fontSize + " " + pcs.fontFamily;
      c.font = font; c.textBaseline = "alphabetic";
      var txt = n.textContent;
      for (var i = 0; i < txt.length; i++) {
        var ch = txt[i]; if (!ch.trim()) continue;
        var rg = document.createRange(); rg.setStart(n, i); rg.setEnd(n, i + 1);
        var rs = rg.getClientRects(); if (!rs.length) continue;
        var q = rs[0], g = up ? ch.toUpperCase() : ch, m = c.measureText(g);
        var asc = m.fontBoundingBoxAscent || fs * 0.8, desc = m.fontBoundingBoxDescent || fs * 0.2;
        var y = q.top + (q.height - (asc + desc)) / 2 + asc;
        c.lineWidth = 2 * grow; c.strokeText(g, q.left, y); c.fillText(g, q.left, y);
        /* box: the character's own line box too, so the reserve between the
         * cap line and the top of the box thins with the glyphs (per line) */
        if (box) { var pv = 0.12 * fs; c.fillRect(q.left - 2, q.top - pv, q.width + 4, q.height + 2 * pv); }
      }
    }
  }
  /* ---- THE KNOCKOUT, v2 (Phase 8 round 2, 2026-12-30) ----------------------
   * Every round-1 critic read the v1 knockout as a dark plate: it cleared the
   * whole line box and a wide halo to bare sea, and bare sea is darker than a
   * field of silver grooves, so the eye saw a box. v2 never clears a box and
   * never paints a fill. It builds an ERASE AMOUNT per device pixel, per text
   * line, from the glyphs themselves:
   *   core   the glyphs dilated by core(fs) px: erased fully (1.0);
   *   thin   the glyphs dilated by core + feather(fs) px, blurred, its edge
   *          broken by two octaves of seeded value noise: erased only up to
   *          o.thin (0.72), so the grooves THIN toward the type and keep some
   *          of their tone, and no edge can read as a rectangle;
   *   shapes non-text reserves (needle, scale bar, a leader end) get a soft
   *          noisy ellipse that thins to o.shapeThin (0.5) at its centre and
   *          is never cleared, so no pill or disc shows under the furniture.
   * The mask is applied ONLY to stroke layers (grooves, stipple, burin lines,
   * the coast stroke, and through koSvg the gold isoline). Never apply it to a
   * land plate or the sea plate: the ground under type stays the ground.
   * WL.koMask(rects, o) -> 2x canvas, alpha = erase amount
   * WL.koApply(canvas, mask, k)  destination-out at strength k (default 1)
   * WL.koSvg(svg, mask) -> 'url(#id)' for an SVG mask attribute
   * WL.knockout(art, rects, o)   = koApply(art, koMask(rects, o)); returns mask
   * rects: [x, y, w, h, gap] in design px, as WL.lineRects / WL.rectsOf give
   * them; a rect owned by a .t element becomes that element's glyphs. */
  function smooth01(a, b, t) { t = (t - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  WL.koMask = function (rects, o) {
    o = o || {};
    var CW = DW * 2, CH = DH * 2;
    var coreF = o.core || function (fs) { return Math.max(4, Math.min(16, 3 + 0.07 * fs)); };
    var featF = o.feather || function (fs) { return Math.max(14, Math.min(44, 10 + 0.2 * fs)); };
    var thin = o.thin == null ? 0.72 : o.thin, shapeThin = o.shapeThin == null ? 0.5 : o.shapeThin;
    var irr = o.irregular == null ? 0.5 : o.irregular, seed = o.seed == null ? 7 : o.seed;
    var els = textEls(), owned = new Map(), shapes = [];
    for (var i = 0; i < rects.length; i++) {
      var r = rects[i], own = o.glyphs === false ? null : ownerOf(r, els);
      if (own) owned.set(own.el, true); else shapes.push(r);
    }
    /* the glyph masks are masks, never type on the frame: they are drawn on
     * OffscreenCanvases and only ever subtract, as in v1 */
    var mk = function () { var c = typeof OffscreenCanvas !== "undefined" ? new OffscreenCanvas(CW, CH) : document.createElement("canvas"); c.width = CW; c.height = CH; var x = c.getContext("2d"); x.setTransform(2, 0, 0, 2, 0, 0); x.fillStyle = "#000"; x.strokeStyle = "#000"; x.lineJoin = "round"; x.lineCap = "round"; return [c, x]; };
    var K = mk(), Wd = mk(), Sh = mk();
    var featMax = 0;
    owned.forEach(function (v, el) {
      var fs = parseFloat(getComputedStyle(el).fontSize), cr = coreF(fs), fe = featF(fs);
      featMax = Math.max(featMax, fe);
      drawGlyphs(K[1], el, cr);
      drawGlyphs(Wd[1], el, cr + fe * 0.55, o.lineBox !== false);
    });
    shapes.forEach(function (r) {
      var g = r[4] == null ? 10 : r[4], cxp = r[0] + r[2] / 2, cyp = r[1] + r[3] / 2;
      Sh[1].beginPath(); Sh[1].ellipse(cxp, cyp, r[2] / 2 + g * 0.5, r[3] / 2 + g * 0.5, 0, 0, Math.PI * 2); Sh[1].fill();
    });
    var blurInto = function (src, rad) { var c = document.createElement("canvas"); c.width = CW; c.height = CH; var x = c.getContext("2d"); x.filter = "blur(" + rad + "px)"; x.drawImage(src, 0, 0); return x.getImageData(0, 0, CW, CH).data; };
    var kd = blurInto(K[0], 2), wd = blurInto(Wd[0], Math.max(8, featMax * 0.8)), sd = blurInto(Sh[0], 18);
    var m = document.createElement("canvas"); m.width = CW; m.height = CH;
    var mc = m.getContext("2d"), img = mc.createImageData(CW, CH), d = img.data;
    for (var y = 0; y < CH; y++) for (var x = 0; x < CW; x++) {
      var k4 = (y * CW + x) * 4 + 3, a = kd[k4] / 255, w = wd[k4] / 255, s = sd[k4] / 255;
      if (a <= 0.002 && w <= 0.002 && s <= 0.002) continue;
      var e = a > 0.5 ? 1 : a * 2;
      if (w > 0.002 || s > 0.002) {
        var nz = 0.62 * vnoise(x / 46, y / 46, seed) + 0.38 * vnoise(x / 13, y / 13, seed + 11) - 0.5;
        if (w > 0.002) e = Math.max(e, thin * smooth01(0.08, 0.92, w + irr * nz * 2 * (1 - Math.abs(2 * w - 1))));
        if (s > 0.002) e = Math.max(e, shapeThin * smooth01(0.05, 0.95, s + irr * nz * 2 * (1 - Math.abs(2 * s - 1))));
      }
      d[k4] = Math.round(e * 255);
    }
    mc.putImageData(img, 0, 0);
    return m;
  };
  WL.koApply = function (canvas, mask, k) {
    var c = canvas.getContext("2d"); c.save(); c.setTransform(1, 0, 0, 1, 0, 0);
    c.globalCompositeOperation = "destination-out"; c.globalAlpha = k == null ? 1 : k; c.drawImage(mask, 0, 0); c.restore();
  };
  var koN = 0;
  WL.koSvg = function (svg, mask) {
    var c = document.createElement("canvas"); c.width = mask.width; c.height = mask.height;
    var x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height);
    x.globalCompositeOperation = "destination-out"; x.drawImage(mask, 0, 0);
    var id = "akko" + (++koN), defs = svg.querySelector("defs") || el(svg, "defs", {});
    var mk = document.createElementNS(NS, "mask");
    mk.setAttribute("id", id); mk.setAttribute("maskUnits", "userSpaceOnUse"); mk.setAttribute("x", 0); mk.setAttribute("y", 0); mk.setAttribute("width", DW); mk.setAttribute("height", DH);
    var im = document.createElementNS(NS, "image");
    im.setAttribute("href", c.toDataURL("image/png")); im.setAttribute("x", 0); im.setAttribute("y", 0); im.setAttribute("width", DW); im.setAttribute("height", DH);
    mk.appendChild(im); defs.appendChild(mk);
    return "url(#" + id + ")";
  };
  WL.knockout = function (art, rects, o) {
    var m = WL.koMask(rects, o);
    WL.koApply(art, m);
    return m;
  };

  /* ---- one island's own isoline (2026-12-29, note 9) -----------------------
   * The distance field of the single land component nearest `pt` only, so the
   * gold can ring one island without merging across its neighbours. Returns
   * rings at design-px distance v, like WL.isolines(F, 'd', [v]). */
  WL.islandRings = function (F, pt, v, o) {
    o = o || {};
    var cols = F.cols, rows = F.rows, i0 = Math.round((pt[0] - F.gx0) / F.cell), j0 = Math.round((pt[1] - F.gy0) / F.cell), s = -1;
    for (var r = 0; r < 60 && s < 0; r++) for (var dj = -r; dj <= r && s < 0; dj++) for (var di = -r; di <= r; di++) {
      var a = i0 + di, b = j0 + dj; if (a < 0 || b < 0 || a >= cols || b >= rows) continue;
      if (F.mask[b * cols + a]) { s = b * cols + a; break; }
    }
    var m = new Uint8Array(cols * rows);
    /* o.keep(x, y), design px: a cut the flood never crosses (round 2), for
     * an island the z7 DEM fuses to its neighbour across a narrow pass */
    var keep = o.keep ? function (c) { var cx = c % cols, cy = (c - cx) / cols; return o.keep(F.gx0 + cx * F.cell, F.gy0 + cy * F.cell); } : function () { return true; };
    if (s >= 0) { var st = [s]; m[s] = 1; while (st.length) { var c = st.pop(), cx = c % cols, cy = (c - cx) / cols;
      var nb = [cx > 0 ? c - 1 : -1, cx < cols - 1 ? c + 1 : -1, cy > 0 ? c - cols : -1, cy < rows - 1 ? c + cols : -1];
      for (var t = 0; t < 4; t++) { var n = nb[t]; if (n >= 0 && F.mask[n] && !m[n] && keep(n)) { m[n] = 1; st.push(n); } } } }
    WL._lastIsland = m;
    var dc = global.AKSTACK.edt(m, cols, rows), d = new Float32Array(cols * rows);
    for (var k = 0; k < d.length; k++) d[k] = m[k] ? 0 : Math.max(0, dc[k] - 0.5) * F.cell;
    for (var pass = 0; pass < 2; pass++) { var src = Float32Array.from(d);
      for (var j = 1; j < rows - 1; j++) for (var i = 1; i < cols - 1; i++) { k = j * cols + i; if (m[k]) continue;
        d[k] = (src[k - cols - 1] + src[k - cols] + src[k - cols + 1] + src[k - 1] + src[k] + src[k + 1] + src[k + cols - 1] + src[k + cols] + src[k + cols + 1]) / 9; } }
    var F2 = { cols: cols, rows: rows, cell: F.cell, gx0: F.gx0, gy0: F.gy0, h: F.h, mask: m, d: d };
    return WL.isolines(F2, "d", [v], o)[0].rings;
  };

  /* ---- the sea plate, flat #07101A, with the frame's plate-black rim -------- */
  WL.seaPlate = function (cx, o) {
    o = o || {};
    cx.fillStyle = o.color || WL.PAL.sea; cx.fillRect(0, 0, DW, DH);
    var g = cx.createLinearGradient(0, 0, 0, DH);
    g.addColorStop(0, "rgba(3,7,12,0)"); g.addColorStop(0.7, "rgba(3,7,12,0)"); g.addColorStop(1, "rgba(3,7,12," + (o.foot == null ? 0.35 : o.foot) + ")");
    cx.fillStyle = g; cx.fillRect(0, 0, DW, DH);
  };

  /* ---- chart furniture (SVG, vector) ---------------------------------------- */
  var NS = "http://www.w3.org/2000/svg";
  function el(svg, tag, attrs) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); svg.appendChild(e); return e; }
  WL.svgEl = el;
  /* the double-rule neatline at a 56 px inset, broken around the fixture type
   * (o.breaks: [x,y,w,h] rects) and, given o.field, around land, with
   * longitude ticks every o.tick degrees */
  WL.neatline = function (svg, proj, o) {
    o = o || {};
    var I = 56, breaks = o.breaks || [], col = WL.PAL.furn;
    var segs = function (x0, y0, x1, y1) {
      /* split an axis-aligned rule around the break rects */
      var horiz = y0 === y1, cuts = [];
      breaks.forEach(function (b) {
        if (horiz && y0 >= b[1] - 4 && y0 <= b[1] + b[3] + 4) cuts.push([b[0] - 12, b[0] + b[2] + 12]);
        if (!horiz && x0 >= b[0] - 4 && x0 <= b[0] + b[2] + 4) cuts.push([b[1] - 12, b[1] + b[3] + 12]);
      });
      /* a chart breaks its border for land (round 2): o.field, the WL.field,
       * cuts the rule wherever land lies within o.landGap (7) px of it */
      if (o.field) {
        var lg = o.landGap == null ? 7 : o.landGap, run = null, lo0 = horiz ? x0 : y0, hi0 = horiz ? x1 : y1;
        for (var t = lo0; t <= hi0 + 2; t += 2) {
          var land = false;
          for (var q = -lg; q <= lg && !land; q += 1.5) land = horiz ? o.field.hAt(t, y0 + q) > 0 : o.field.hAt(x0 + q, t) > 0;
          if (land && run == null) run = t; else if (!land && run != null) { cuts.push([run - lg, t + lg - 2]); run = null; }
        }
        if (run != null) cuts.push([run - lg, hi0 + 12]);
      }
      cuts.sort(function (a, b) { return a[0] - b[0]; });
      var a = horiz ? x0 : y0, z = horiz ? x1 : y1, out = [];
      cuts.forEach(function (c) { if (c[0] > a) out.push([a, Math.min(c[0], z)]); a = Math.max(a, c[1]); });
      if (a < z) out.push([a, z]);
      return out.map(function (s) { return horiz ? [s[0], y0, s[1], y1] : [x0, s[0], x1, s[1]]; });
    };
    [[0, 0.75, 0.5], [4, 0.5, 0.42]].forEach(function (rr) {
      var d = I + rr[0], w = rr[1];
      [[d, d, DW - d, d], [d, DH - d, DW - d, DH - d], [d, d, d, DH - d], [DW - d, d, DW - d, DH - d]].forEach(function (L) {
        segs(L[0], L[1], L[2], L[3]).forEach(function (s) { el(svg, "line", { x1: s[0], y1: s[1], x2: s[2], y2: s[3], stroke: col, "stroke-width": w, "stroke-opacity": rr[2] }); });
      });
    });
    /* meridian ticks on the top and bottom rules */
    var step = o.tick || 0.5, ticks = [];
    if (proj) {
      var lonAt = function (y, lon) {
        var lo = 40, hi = 75;
        for (var it = 0; it < 40; it++) { var mid = (lo + hi) / 2, p = proj([lon, mid]); if (p[1] > y) lo = mid; else hi = mid; }
        return proj([lon, (lo + hi) / 2]);
      };
      var c0 = proj.invert([0, DH / 2])[0], c1 = proj.invert([DW, DH / 2])[0];
      for (var lon = Math.ceil(Math.min(c0, c1) / step) * step - step * 4; lon <= Math.max(c0, c1) + step * 4; lon += step) {
        [[I, 1], [DH - I, -1]].forEach(function (yy) {
          var p = lonAt(yy[0], lon);
          if (p[0] < I + 6 || p[0] > DW - I - 6) return;
          var blocked = breaks.some(function (b) { return p[0] > b[0] - 14 && p[0] < b[0] + b[2] + 14 && yy[0] > b[1] - 8 && yy[0] < b[1] + b[3] + 8; });
          if (blocked) return;
          if (o.field) { for (var q2 = -8; q2 <= 14; q2 += 2) if (o.field.hAt(p[0], yy[0] + yy[1] * q2) > 0) return; }
          var len = Math.abs(lon - Math.round(lon)) < 1e-6 ? 10 : 6;
          el(svg, "line", { x1: p[0], y1: yy[0], x2: p[0], y2: yy[0] + yy[1] * len, stroke: col, "stroke-width": 0.75, "stroke-opacity": 0.6 });
          ticks.push([p[0], yy[0]]);
        });
      }
    }
    return ticks;
  };
  /* a 64 px drafting needle turned to `deg` (clockwise from up), centred at x,y */
  WL.needle = function (svg, x, y, deg, o) {
    o = o || {};
    var g = el(svg, "g", { transform: "translate(" + x + " " + y + ") rotate(" + deg.toFixed(2) + ")" });
    var col = o.color || WL.PAL.silver;
    el(g, "circle", { cx: 0, cy: 0, r: 9, fill: "none", stroke: col, "stroke-width": 1, "stroke-opacity": 0.8 });
    el(g, "path", { d: "M0 -32 L5 -4 L0 0 L-5 -4 Z", fill: col, "fill-opacity": 0.85 });
    el(g, "path", { d: "M0 32 L5 4 L0 0 L-5 4 Z", fill: "none", stroke: col, "stroke-width": 1, "stroke-opacity": 0.8 });
    el(g, "line", { x1: 0, y1: -32, x2: 0, y2: -44, stroke: col, "stroke-width": 1, "stroke-opacity": 0.8 });
    return [x - 46, y - 46, 92, 92];
  };
  /* scale bar: `km` long at `ppk`, alternating plate and silver halves */
  WL.scaleBar = function (svg, x, y, ppk, km) {
    var L = ppk * km, col = WL.PAL.silver;
    el(svg, "rect", { x: x, y: y - 3, width: L / 2, height: 6, fill: col, "fill-opacity": 0.85 });
    el(svg, "rect", { x: x + L / 2, y: y - 3, width: L / 2, height: 6, fill: "none", stroke: col, "stroke-width": 1, "stroke-opacity": 0.85 });
    return { len: L, rect: [x - 6, y - 10, L + 12, 20] };
  };
  /* gold, after the grade: a ring set and an optional band between coast and ring */
  WL.gold = function (svg, ringD, o) {
    o = o || {};
    if (o.bandD) el(svg, "path", { d: o.bandD, fill: WL.PAL.gold, "fill-opacity": o.bandAlpha == null ? 0.35 : o.bandAlpha, "fill-rule": "evenodd", stroke: "none" });
    return el(svg, "path", { d: ringD, fill: "none", stroke: WL.PAL.gold, "stroke-width": o.width || 2, "stroke-opacity": o.alpha == null ? 1 : o.alpha, "stroke-linejoin": "round", "stroke-linecap": "round" });
  };

  /* degrees to a chart coordinate string, minutes rounded */
  WL.dm = function (lon, lat) {
    var f = function (v, p, n) { var a = Math.abs(v), d = Math.floor(a), m = Math.round((a - d) * 60); if (m === 60) { d++; m = 0; } return d + "\u00B0" + (m < 10 ? "0" : "") + m + "'" + (v >= 0 ? p : n); };
    return f(lat, "N", "S") + " " + f(lon, "E", "W");
  };

  global.AKWL = WL;
})(typeof window !== "undefined" ? window : globalThis);

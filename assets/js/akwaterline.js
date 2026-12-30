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
  /* first DEM in the list that covers the point wins; NaN off every DEM */
  WL.sampler = function (list) {
    return function (lon, lat) {
      for (var i = 0; i < list.length; i++) if (list[i].inside(lon, lat)) return list[i].sample(lon, lat);
      return NaN;
    };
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
        h[j * cols + i] = (hv !== hv) ? outside : hv;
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
    return { cols: cols, rows: rows, cell: cell, gx0: gx0, gy0: gy0, h: h, mask: mask, d: d, ppk: ppk, dropped: dropped,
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
  WL.isolines = function (F, which, values, o) {
    o = o || {};
    var crop = o.crop || [-24, -24, DW + 24, DH + 24];
    var i0 = Math.max(0, Math.floor((crop[0] - F.gx0) / F.cell)), j0 = Math.max(0, Math.floor((crop[1] - F.gy0) / F.cell));
    var i1 = Math.min(F.cols, Math.ceil((crop[2] - F.gx0) / F.cell)), j1 = Math.min(F.rows, Math.ceil((crop[3] - F.gy0) / F.cell));
    var cw = i1 - i0, ch = j1 - j0, data = new Float64Array(cw * ch), src = which === "d" ? F.d : F.h, sg = which === "d" ? -1 : 1;
    for (var j = 0; j < ch; j++) for (var i = 0; i < cw; i++) data[j * cw + i] = sg * src[(j + j0) * F.cols + i + i0];
    var gen = global.d3.contours().size([cw, ch]).smooth(true);
    var minArea = o.minArea == null ? 12 : o.minArea, sm = o.smooth == null ? 2 : o.smooth;
    var out = [];
    for (var t = 0; t < values.length; t++) {
      var g = gen.contour(data, sg * values[t]), rings = [];
      for (var p = 0; p < g.coordinates.length; p++) for (var q = 0; q < g.coordinates[p].length; q++) {
        var r = g.coordinates[p][q];
        if (r.length < 5) continue;
        var rr = new Array(r.length - 1);
        for (var m = 0; m < r.length - 1; m++) rr[m] = [F.gx0 + (i0 + r[m][0] - 0.5) * F.cell, F.gy0 + (j0 + r[m][1] - 0.5) * F.cell];
        if (ringArea(rr) < minArea) continue;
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
        var hx = gr[0] / cellM * z, hy = gr[1] / cellM * z;
        var nl = 1 / Math.sqrt(hx * hx + hy * hy + 1);
        var lam = (-hx * L[0] - hy * L[1] + L[2]) * nl;
        var tt = 0.62 + (lam - flat) * 1.25;
        if (blur) { var cav = (blur.at(gx, gy) - hv) / 220; tt -= ao * Math.max(0, Math.min(1, cav)); }
        tt = tt < 0 ? 0 : tt > 1 ? 1 : tt;
        var col = rampAt(ramp, tt);
        var sn = Math.max(0, Math.min(1, (hv - hyps * 0.45) / (hyps * 0.55))) * Math.max(0.2, Math.min(1, tt * 1.4));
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
  function drawGlyphs(c, el, grow) {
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
      }
    }
  }
  WL.knockout = function (art, rects, o) {
    o = o || {};
    var gap = o.gap == null ? 28 : o.gap, W = o.fade == null ? 22 : o.fade, irr = o.irregular == null ? 0.45 : o.irregular;
    var seed = o.seed == null ? 7 : o.seed, els = textEls(), done = new Map();
    /* the glyph mask is a mask, never type on the frame: it is drawn on an
     * OffscreenCanvas and only ever SUBTRACTS (destination-out), so no glyph of
     * it reaches the picture. Every visible string stays DOM type. */
    var A = (typeof OffscreenCanvas !== "undefined") ? new OffscreenCanvas(art.width, art.height) : document.createElement("canvas");
    if (!A.width) { A.width = art.width; A.height = art.height; }
    var ac0 = A.getContext("2d"); ac0.setTransform(2, 0, 0, 2, 0, 0); ac0.fillStyle = "#000"; ac0.strokeStyle = "#000"; ac0.lineJoin = "round"; ac0.lineCap = "round";
    for (var i = 0; i < rects.length; i++) {
      var r = rects[i], g = r[4] == null ? gap : r[4], own = o.glyphs === false ? null : ownerOf(r, els);
      if (own) {
        done.set(own.el, Math.max(done.get(own.el) || 0, g));
        /* the line's own glyph box is clear too (counters, word spaces); its edges sit
         * inside the glyph halo, so no rectangle shows */
        var ofs = parseFloat(getComputedStyle(own.el).fontSize), ex = Math.max(0, r[3] - 0.95 * ofs);
        ac0.fillRect(r[0] - W / 2, r[1] + ex * 0.6 - W / 2, r[2] + W, r[3] - ex + W);
        continue;
      }
      var e = g + W / 2;
      ac0.beginPath();
      var half = Math.min((r[2] + 2 * e) / 2, (r[3] + 2 * e) / 2), rad = ((r[2] <= 140 && r[3] <= 140) || Math.min(r[2], r[3]) <= 24) ? half : Math.min(half, e);
      if (ac0.roundRect) ac0.roundRect(r[0] - e, r[1] - e, r[2] + 2 * e, r[3] + 2 * e, rad); else ac0.rect(r[0] - e, r[1] - e, r[2] + 2 * e, r[3] + 2 * e);
      ac0.fill();
    }
    done.forEach(function (g, el) {
      var fs = parseFloat(getComputedStyle(el).fontSize), h = Math.min(g, 6 + 0.2 * fs);
      drawGlyphs(ac0, el, h + W / 2);
    });
    var m = document.createElement("canvas"); m.width = art.width; m.height = art.height;
    var mc = m.getContext("2d");
    mc.filter = "blur(" + (W / 2) + "px)"; mc.drawImage(A, 0, 0); mc.filter = "none";
    if (irr > 0) {
      var img = mc.getImageData(0, 0, m.width, m.height), d = img.data, MW = m.width, MH = m.height;
      for (var y = 0; y < MH; y++) for (var x = 0; x < MW; x++) {
        var k = (y * MW + x) * 4 + 3, a = d[k] / 255;
        if (a <= 0.004 || a >= 0.996) continue;
        var nz = 0.65 * vnoise(x / 40, y / 40, seed) + 0.35 * vnoise(x / 15, y / 15, seed + 11) - 0.5;
        var a2 = a + irr * 2 * nz * 4 * a * (1 - a);
        d[k] = Math.max(0, Math.min(255, Math.round(a2 * 255)));
      }
      mc.putImageData(img, 0, 0);
    }
    var ac = art.getContext("2d"); ac.save(); ac.setTransform(1, 0, 0, 1, 0, 0); ac.globalCompositeOperation = "destination-out"; ac.drawImage(m, 0, 0); ac.restore();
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
    if (s >= 0) { var st = [s]; m[s] = 1; while (st.length) { var c = st.pop(), cx = c % cols, cy = (c - cx) / cols;
      var nb = [cx > 0 ? c - 1 : -1, cx < cols - 1 ? c + 1 : -1, cy > 0 ? c - cols : -1, cy < rows - 1 ? c + cols : -1];
      for (var t = 0; t < 4; t++) { var n = nb[t]; if (n >= 0 && F.mask[n] && !m[n]) { m[n] = 1; st.push(n); } } } }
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
   * (o.breaks: [x,y,w,h] rects), with longitude ticks every o.tick degrees */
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

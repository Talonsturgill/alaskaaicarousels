/* akchart.js -- THE CORRECTED CHART, Carousel No.140's deck furniture (2026-12-17).
 *
 * WHAT THIS IS. One printed nautical chart sheet of upper Cook Inlet, drawn in
 * code from the committed DEM (assets/geo/ak-cookinlet-dem, AWS Terrain Tiles,
 * bathymetry included), that nine frames look at through different windows.
 * This file owns only what must be identical on every frame so the deck reads
 * as one sheet: the projection recipe (AKGeo's conic, zoomed to a stated
 * scale in px per statute mile), the chart's printed layers (water tint bands
 * by depth, land buff with Lambert relief, 100 m contours, the coastline), the
 * schematic cable, the DOLLAR SCALE and the compass rose. It owns no
 * composition: each slide chooses its window, its scale and its own marks, so
 * bespoke_check sees nine drawings. Same reasoning as akinlet.js, akrail.js
 * and akscribe.js.
 *
 * DATA HONESTY.
 *  - The cable is SCHEMATIC. Its two ends are unnamed shore points (one on the
 *    west shore near Beluga, one on the Kenai shore), joined by one smooth
 *    quadratic bow solved so its arc length is 35.0 statute miles (claim C59).
 *    It is drawn whole, in one uniform magenta, on every frame. No landfall
 *    town is printed by this file.
 *  - The dollar scale is $413 million over its length (C46): federal $206.5M
 *    (C47), secured $64.2M (C48), to be found $142.3M (C49). Its four ticks
 *    sit BELOW the bar at the three boundaries and both ends, and are the only
 *    marks in the band each slide declares on <body data-scale>.
 *  - Relief is FORM shading from real heights and never carries a quantity.
 *    Water tints are stepped by DEM depth (0 to 10 m, 10 to 20 m, deeper) and
 *    are unlabelled: there are no soundings on this chart.
 *
 * USAGE
 *   const D = await CH.load('@@ASSETS@@');                // {ak, gaz, dem}
 *   const V = CH.view(D.ak, [-151.2, 60.9], 13, [540, 880]);   // {proj, ppm}
 *   CH.paint(cx, V, D.dem, {x:0, y:600, w:1080, h:560});  // the printed chart
 *   const cab = CH.cable(V);  CH.drawCable(cx, cab);      // the schematic cable
 *   ... the slide's own art ..., AKPOST.grade(...), then gold:
 *   CH.dollarScale(cx, CH.STD);  CH.rose(cx, 930, 700, 60);
 */
(function (global) {
  "use strict";
  var CH = {};

  CH.PAL = {
    paper: "#F4EFE3", deep: "#FBF9F3", mid: "#DDEDF3", shoal: "#C4E0EC",
    land: "#EADBB0", lit: "#F3E8C6", lee: "#B89F6E", contour: "#9C7A4E",
    magenta: "#A81F7D", ink: "#1C2531", phantom: "#8A8D91", sepia: "#7A5A3A",
    fixture: "#8B8577", gold: "#FFC72C"
  };
  CH.SEED = 20261217;
  var EARTH_MI = 3958.7613;

  function rgb(h) { h = h.replace("#", ""); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function clamp(v, lo, hi) { return v < lo ? lo : v > hi ? hi : v; }
  function sstep(e0, e1, x) { var t = clamp((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t); }
  CH.rgb = rgb; CH.mix = mix; CH.sstep = sstep;

  CH.load = async function (A) {
    var r = await Promise.all([
      fetch(A + "/geo/alaska-state.geo.json").then(function (x) { return x.json(); }),
      fetch(A + "/geo/ak-gazetteer.json").then(function (x) { return x.json(); }),
      AKS.loadDEM(A + "/geo/ak-cookinlet-dem")
    ]);
    /* terrain tiles store whole metres: smooth one cell twice so a flat
     * lowland does not print the 1 m steps as stripes (akscribe smoothDEM) */
    return { ak: r[0], gaz: r[1], dem: AKS.smoothDEM(r[2], 1, 2) };
  };

  /* The projection: AKGeo's canonical conic (so geo_check can read it),
   * zoomed so `ppm` design px measure one statute mile at `center`, with
   * `center` landing on screen point `xy`. */
  CH.view = function (ak, center, ppm, xy) {
    var proj = AKGeo.alaskaProjection(ak, [[0, 0], [1080, 1350]]);
    var dLat = 0.1, a = proj(center), b = proj([center[0], center[1] + dLat]);
    var miles = d3.geoDistance(center, [center[0], center[1] + dLat]) * EARTH_MI;
    var cur = Math.hypot(b[0] - a[0], b[1] - a[1]) / miles;
    AKGeo.zoomTo(proj, ak, center, xy, ppm / cur);
    return { proj: proj, ppm: ppm, center: center, xy: xy };
  };
  /* px per statute mile actually delivered at a lon/lat (for the record) */
  CH.measurePpm = function (V, at) {
    var a = V.proj(at), b = V.proj([at[0] + 0.05, at[1]]);
    return Math.hypot(b[0] - a[0], b[1] - a[1]) / (d3.geoDistance(at, [at[0] + 0.05, at[1]]) * EARTH_MI);
  };

  /* Keep a window inside the DEM (round 2, 2026-12-17). Slides 02, 05 and 06
   * of round 1 ran their windows past the DEM's edge, where the sampler
   * clamps and the hillshade smeared into streaks before fading to paper.
   * CH.fit slides the view (never rescales it) until every point of `rect`
   * lies `m` degrees inside the DEM, and returns the new view with .shift.
   * CH.coverage reports the worst overshoot in px, 0 when the window fits. */
  CH.coverage = function (V, dem, r, m) {
    m = m === undefined ? 0.01 : m;
    var mt = dem.meta, L = 0, Rr = 0, T = 0, B = 0, n = 24;
    for (var i = 0; i <= n; i++) {
      var pts = [[r.x, r.y + r.h * i / n], [r.x + r.w, r.y + r.h * i / n], [r.x + r.w * i / n, r.y], [r.x + r.w * i / n, r.y + r.h]];
      pts.forEach(function (p) {
        var g = V.proj.invert(p);
        if (g[0] < mt.west + m) L = Math.max(L, V.proj([mt.west + m, g[1]])[0] - p[0]);
        if (g[0] > mt.east - m) Rr = Math.max(Rr, p[0] - V.proj([mt.east - m, g[1]])[0]);
        if (g[1] > mt.north - m) T = Math.max(T, V.proj([g[0], mt.north - m])[1] - p[1]);
        if (g[1] < mt.south + m) B = Math.max(B, p[1] - V.proj([g[0], mt.south + m])[1]);
      });
    }
    return { left: L, right: Rr, top: T, bottom: B, worst: Math.max(L, Rr, T, B) };
  };
  CH.fit = function (ak, V, dem, r, m) {
    var xy = [V.xy[0], V.xy[1]], W = V;
    for (var it = 0; it < 4; it++) {
      var c = CH.coverage(W, dem, r, m);
      if (c.worst < 0.5) break;
      xy[0] += (c.right - c.left) + (c.left > 0 && c.right > 0 ? 0 : (c.left > 0 ? -1 : c.right > 0 ? 1 : 0));
      xy[1] += (c.bottom - c.top) + (c.top > 0 ? -1 : c.bottom > 0 ? 1 : 0);
      W = CH.view(ak, V.center, V.ppm, xy);
    }
    W.shift = [W.xy[0] - V.xy[0], W.xy[1] - V.xy[1]];
    W.coverage = CH.coverage(W, dem, r, m);
    return W;
  };

  /* ---- the printed chart ------------------------------------------------- */
  /* Paints water bands, land relief, mute and haze for rect o.{x,y,w,h} at the
   * DEVICE pixel (2x), sampling heights with the C1 cubic. Returns the design
   * px height grid ({w, h, z}) the contour passes read. Options:
   *   exag (1.6), az (315, light from the upper left), el (50),
   *   mute 0..1 toward paper, haze(x, y) -> 0..1 toward paper,
   *   water: false to paint land only (water left transparent) */
  CH.paint = function (cx, V, dem, o) {
    var S = 2, X = o.x, Y = o.y, W = o.w, H = o.h, DW = W * S, DH = H * S;
    var m = dem.meta, eps = 1e-7, smp = dem.sampleCubic;
    var step = 8, gw = Math.ceil(DW / step) + 3, gh = Math.ceil(DH / step) + 3;
    var LON = new Float64Array(gw * gh), LAT = new Float64Array(gw * gh);
    for (var j = 0; j < gh; j++) for (var i = 0; i < gw; i++) {
      var p = V.proj.invert([X + (i * step - 1) / S, Y + (j * step - 1) / S]);
      LON[j * gw + i] = p[0]; LAT[j * gw + i] = p[1];
    }
    var EW = DW + 2, EH = DH + 2, Z = new Float32Array(EW * EH), OUT = new Float32Array(EW * EH);
    for (var y = 0; y < EH; y++) {
      var fy = y / step, jy = Math.floor(fy), ty = fy - jy;
      for (var x = 0; x < EW; x++) {
        var fx = x / step, ix = Math.floor(fx), tx = fx - ix, k = jy * gw + ix;
        var lon = (LON[k] * (1 - tx) + LON[k + 1] * tx) * (1 - ty) + (LON[k + gw] * (1 - tx) + LON[k + gw + 1] * tx) * ty;
        var lat = (LAT[k] * (1 - tx) + LAT[k + 1] * tx) * (1 - ty) + (LAT[k + gw] * (1 - tx) + LAT[k + gw + 1] * tx) * ty;
        var ox = Math.max(m.west - lon, lon - m.east, 0) * 0.486, oy = Math.max(m.south - lat, lat - m.north, 0);
        OUT[y * EW + x] = Math.max(ox, oy);
        lon = clamp(lon, m.west + eps, m.east - eps); lat = clamp(lat, m.south + eps, m.north - eps);
        Z[y * EW + x] = smp(lon, lat);
      }
    }
    var exag = o.exag || 1.6, az = (o.az === undefined ? 315 : o.az) * Math.PI / 180,
        el = (o.el === undefined ? 50 : o.el) * Math.PI / 180;
    var Lx = Math.cos(el) * Math.sin(az), Ly = -Math.cos(el) * Math.cos(az), Lz = Math.sin(el), flat = Lz;
    var mpp = 1609.344 / (V.ppm * S);
    var P = CH.PAL, cLand = rgb(P.land), cLit = rgb(P.lit), cLee = rgb(P.lee), cPaper = rgb(P.paper),
        cDeep = rgb(P.deep), cMid = rgb(P.mid), cShoal = rgb(P.shoal);
    var mute = o.mute || 0, haze = o.haze || null, water = o.water !== false;
    var lowGain = o.lowGain === undefined ? 5 : o.lowGain;
    /* CRAFT CYCLE (2026-12-17, scorer): two opt-in options, both off by default
     * so every frame that does not ask renders exactly as before.
     *   bandSoft: half-width in metres over which the 10 m and 20 m depth
     *     tints grade into each other (a printed graded tint, not hard stripes).
     *   dark 0..1: the sheet in lee shade, land toward the lee buff and water
     *     toward a slate tint, for the deck's one dark frame. Form only. */
    var bandSoft = o.bandSoft || 0, dark = o.dark || 0, cSlate = [150, 176, 188];
    var img = new ImageData(DW, DH), d = img.data;
    for (y = 0; y < DH; y++) {
      for (x = 0; x < DW; x++) {
        var q = (y + 1) * EW + (x + 1), z = Z[q], c, a = 255;
        if (z > 0.5) {
          var s = 1;
          if (!(OUT[q] > 0)) {                       // past the DEM's edge the clamped sample would smear: no relief there
            var gx = (Z[q + 1] - Z[q - 1]) / (2 * mpp) * exag, gy = (Z[q + EW] - Z[q - EW]) / (2 * mpp) * exag;
            var nl = 1 / Math.sqrt(gx * gx + gy * gy + 1);
            s = ((-gx) * Lx + (-gy) * Ly + Lz) * nl / flat;
            /* LOWLAND GAIN (round 2, 2026-12-17): low country has slopes of a
             * few tenths of a percent, so at one shared exaggeration the Kenai
             * and Susitna lowlands printed as flat buff. The tone deviation is
             * multiplied up where the land is low, fading out by 500 m, so the
             * lowland carries the same lit face and lee as the hills. Form only. */
            var gain = 1 + lowGain * (1 - sstep(60, 500, z));
            s = 1 + (s - 1) * gain;
          }
          c = s >= 1 ? mix(cLand, cLit, clamp((s - 1) * 2.6, 0, 1)) : mix(cLee, cLand, Math.pow(clamp(s, 0, 1), 1.15));
          if (dark) { c = mix(c, cLee, dark * 0.55); c = [c[0] * (1 - 0.14 * dark), c[1] * (1 - 0.15 * dark), c[2] * (1 - 0.17 * dark)]; }
          /* no shoal-tint foot on land: the water tint stops at the coastline
           * the ink draws (it bled past the ink on tidal flats in round 1) */
        } else if (water) {
          var dep = -z;
          if (bandSoft) c = mix(mix(cShoal, cMid, sstep(10 - bandSoft, 10 + bandSoft, dep)), cDeep, sstep(20 - bandSoft, 20 + bandSoft * 1.5, dep));
          else c = dep < 10 ? mix(cShoal, cMid, sstep(9.4, 10.6, dep)) : mix(cMid, cDeep, sstep(19.4, 20.6, dep));
          if (dark) c = mix(c, cSlate, dark * 0.5);
        } else { c = cPaper; a = 0; }
        var off = OUT[q];                            // past the DEM's edge the sheet fades to paper
        if (off > 0) { c = mix(c, cPaper, sstep(0, 0.05, off)); a = Math.round(a * (water ? 1 : 1 - sstep(0, 0.05, off))); }
        if (mute) c = mix(c, cPaper, mute);
        if (haze) { var hz = haze(X + x / S, Y + y / S); if (hz > 0) c = mix(c, cPaper, hz); }
        var n4 = (y * DW + x) * 4;
        d[n4] = c[0]; d[n4 + 1] = c[1]; d[n4 + 2] = c[2]; d[n4 + 3] = a;
      }
    }
    var sc = document.createElement("canvas"); sc.width = DW; sc.height = DH;
    sc.getContext("2d").putImageData(img, 0, 0);
    cx.save(); cx.setTransform(1, 0, 0, 1, 0, 0); cx.drawImage(sc, X * S, Y * S); cx.restore();
    // the design px grid for contours (every second device sample)
    var g = new Float64Array(W * H), go = new Float32Array(W * H);
    for (y = 0; y < H; y++) for (x = 0; x < W; x++) { g[y * W + x] = Z[(y * 2 + 1) * EW + (x * 2 + 1)]; go[y * W + x] = OUT[(y * 2 + 1) * EW + (x * 2 + 1)]; }
    return { x: X, y: Y, w: W, h: H, z: g, out: go };
  };

  /* Stroke iso-lines of the grid at `levels` (metres; negative for depth
   * curves). Segments that run along the grid's own border are skipped, so a
   * contour never draws the window's edge. */
  CH.iso = function (cx, G, levels, o) {
    var neg = levels[0] < 0, vals = neg ? Float64Array.from(G.z, function (v) { return -v; }) : G.z;
    var th = levels.map(function (l) { return neg ? -l : l; });
    var polys = d3.contours().size([G.w, G.h]).thresholds(th)(vals);
    cx.save();
    cx.strokeStyle = o.color; cx.lineWidth = o.width || 0.6; cx.globalAlpha = o.alpha === undefined ? 1 : o.alpha;
    if (o.dash) cx.setLineDash(o.dash);
    cx.lineJoin = "round"; cx.lineCap = "round";
    var W = G.w, H = G.h;
    function edge(p) {
      if (p[0] <= 0.6 || p[1] <= 0.6 || p[0] >= W - 0.6 || p[1] >= H - 0.6) return true;
      return G.out && G.out[Math.min(H - 1, Math.floor(p[1])) * W + Math.min(W - 1, Math.floor(p[0]))] > 0;   // no line off the DEM
    }
    polys.forEach(function (mp) {
      var wide = o.index && Math.round(mp.value) % o.index === 0;
      cx.lineWidth = (o.width || 0.6) * (wide ? 1.8 : 1);
      cx.beginPath();
      mp.coordinates.forEach(function (poly) {
        poly.forEach(function (ring) {
          /* round 2: a ring smaller than minExtent design px is a DEM speck
           * (a one-cell lake or islet), not cartography: skip it */
          var mx = o.minExtent === undefined ? 5 : o.minExtent;
          if (mx > 0) {
            var x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
            for (var r = 0; r < ring.length; r++) { var q = ring[r]; if (q[0] < x0) x0 = q[0]; if (q[0] > x1) x1 = q[0]; if (q[1] < y0) y0 = q[1]; if (q[1] > y1) y1 = q[1]; }
            if (x1 - x0 < mx && y1 - y0 < mx) return;
          }
          var pen = false;
          for (var i = 0; i < ring.length; i++) {
            var p = ring[i], prev = ring[i - 1];
            if (edge(p) || (prev && edge(prev) && edge(p))) { pen = false; continue; }
            if (!pen) { cx.moveTo(G.x + p[0], G.y + p[1]); pen = true; }
            else cx.lineTo(G.x + p[0], G.y + p[1]);
          }
        });
      });
      cx.stroke();
    });
    cx.restore();
    return polys.length;
  };

  /* ---- the schematic cable ----------------------------------------------- */
  CH.CABLE_ENDS = [[-151.052, 61.168], [-151.392, 60.716]];   // unnamed shore points
  CH.CABLE_MILES = 35.0;
  CH.cable = function (V) {
    var A = CH.CABLE_ENDS[0], B = CH.CABLE_ENDS[1], lat0 = (A[1] + B[1]) / 2;
    var kx = Math.cos(lat0 * Math.PI / 180) * 69.172, ky = 69.054;   // miles per degree
    var a = [0, 0], b = [(B[0] - A[0]) * kx, (B[1] - A[1]) * ky];
    var mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], L = Math.hypot(b[0], b[1]);
    var nrm = [-b[1] / L, b[0] / L];                 // bows toward the inlet's east side
    function pts(sag, n) {
      var c = [mid[0] + nrm[0] * 2 * sag, mid[1] + nrm[1] * 2 * sag], out = [];
      for (var i = 0; i <= n; i++) {
        var t = i / n, u = 1 - t;
        out.push([u * u * a[0] + 2 * u * t * c[0] + t * t * b[0], u * u * a[1] + 2 * u * t * c[1] + t * t * b[1]]);
      }
      return out;
    }
    function len(P) { var s = 0; for (var i = 1; i < P.length; i++) s += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]); return s; }
    var lo = 0, hi = L;
    for (var it = 0; it < 60; it++) { var md = (lo + hi) / 2; if (len(pts(md, 400)) < CH.CABLE_MILES) lo = md; else hi = md; }
    var mi = pts((lo + hi) / 2, 400);
    var ll = mi.map(function (p) { return [A[0] + p[0] / kx, A[1] + p[1] / ky]; });
    var xy = ll.map(function (p) { return V.proj(p); });
    var px = 0; for (var i = 1; i < xy.length; i++) px += Math.hypot(xy[i][0] - xy[i - 1][0], xy[i][1] - xy[i - 1][1]);
    return { lonlat: ll, xy: xy, miles: len(mi), lengthPx: px, ppm: V.ppm };
  };
  /* The Chart No.1 submarine cable symbol: a wavy magenta line, the wave laid
   * along arc length so its pitch is the same everywhere. */
  CH.drawCable = function (cx, cab, o) {
    o = o || {};
    var P = cab.xy, wl = o.wave || 18, amp = o.amp || 3, acc = 0;
    cx.save();
    cx.strokeStyle = o.color || CH.PAL.magenta; cx.lineWidth = o.width || 2.5;
    cx.lineJoin = "round"; cx.lineCap = "round";
    cx.beginPath();
    for (var i = 0; i < P.length; i++) {
      var a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)];
      var tx = b[0] - a[0], ty = b[1] - a[1], tl = Math.hypot(tx, ty) || 1;
      if (i > 0) acc += Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]);
      var off = amp * Math.sin(acc / wl * 2 * Math.PI);
      var x = P[i][0] - ty / tl * off, y = P[i][1] + tx / tl * off;
      if (i === 0) cx.moveTo(x, y); else cx.lineTo(x, y);
    }
    cx.stroke();
    cx.restore();
  };

  /* ---- the dollar scale --------------------------------------------------- */
  CH.TOTAL = 413.0; CH.FED = 206.5; CH.SEC = 64.2; CH.FIND = 142.3;
  CH.STD = { x0: 120, x1: 960, y: 1184, h: 16 };
  CH.HERO = { x0: 80, x1: 1000, y: 600, h: 44 };
  /* Returns the drawn boundaries {x0, xFed, xSec, x1, tickTop, tickBot}. Draw
   * it AFTER AKPOST.grade: the secured segment is the flag gold. */
  CH.dollarScale = function (cx, g, o) {
    o = o || {};
    var P = CH.PAL, k = (g.x1 - g.x0) / CH.TOTAL;
    var xF = g.x0 + CH.FED * k, xS = xF + CH.SEC * k, y = g.y, h = g.h;
    var lw = g.h > 30 ? 1.6 : 1.25;
    cx.save();
    // federal: solid ink
    cx.fillStyle = P.ink; cx.fillRect(g.x0, y, xF - g.x0, h);
    // secured: gold, cased in ink
    cx.fillStyle = P.gold; cx.fillRect(xF, y, xS - xF, h);
    cx.strokeStyle = P.ink; cx.lineWidth = 2; cx.strokeRect(xF + 1, y + 1, xS - xF - 2, h - 2);
    // to be found: paper interior, phantom dash outline
    cx.fillStyle = o.phantomFill || P.paper; cx.fillRect(xS, y, g.x1 - xS, h);
    /* round 2: on the small scale the empty third carries a pencil hatch so
     * it reads at the feed thumb as a trough, not a hairline (wordless claim) */
    var hatch = o.hatch === undefined ? g.h < 30 : o.hatch;
    if (hatch) {
      cx.save(); cx.beginPath(); cx.rect(xS + 2, y, g.x1 - xS - 2, h); cx.clip();
      cx.strokeStyle = P.phantom; cx.globalAlpha = 0.5; cx.lineWidth = 0.9;
      cx.beginPath();
      for (var hx = xS - h; hx < g.x1 + h; hx += 5) { cx.moveTo(hx, y + h); cx.lineTo(hx + h, y); }
      cx.stroke(); cx.restore();
    }
    /* the phantom outline starts at the gold casing's outer edge and has no
     * left side of its own, so there is no double rule at the junction */
    var plw = hatch ? 2 : lw;
    cx.strokeStyle = P.phantom; cx.lineWidth = plw; cx.setLineDash([30, 5, 6, 5, 6, 5]);
    cx.beginPath();
    cx.moveTo(xS + 1, y + plw / 2); cx.lineTo(g.x1 - plw / 2, y + plw / 2); cx.lineTo(g.x1 - plw / 2, y + h - plw / 2); cx.lineTo(xS + 1, y + h - plw / 2);
    cx.stroke();
    cx.setLineDash([]);
    // the four ticks, below the bar, the only marks in the declared band
    var t0 = y + h + 2, t1 = y + h + (g.h > 30 ? 16 : 12);
    cx.strokeStyle = P.ink; cx.lineWidth = 1.4; cx.lineCap = "butt";
    [g.x0, xF, xS, g.x1].forEach(function (x) { cx.beginPath(); cx.moveTo(x, t0); cx.lineTo(x, t1); cx.stroke(); });
    cx.restore();
    return { x0: g.x0, xFed: xF, xSec: xS, x1: g.x1, y: y, h: h, tickTop: t0, tickBot: t1, pxPerM: k };
  };

  /* ---- compass rose with the gold Polaris (draw after the grade) ---------- */
  CH.rose = function (cx, X, Y, R, o) {
    o = o || {};
    var P = CH.PAL;
    cx.save();
    cx.translate(X, Y);
    /* round 2: the rose is ink; magenta is reserved for the cable */
    cx.strokeStyle = P.ink; cx.globalAlpha = o.alpha === undefined ? 0.7 : o.alpha;
    cx.lineWidth = 0.9;
    cx.beginPath(); cx.arc(0, 0, R, 0, Math.PI * 2); cx.stroke();
    cx.beginPath(); cx.arc(0, 0, R * 0.84, 0, Math.PI * 2); cx.stroke();
    for (var i = 0; i < 72; i++) {
      var a = i / 72 * Math.PI * 2, r0 = R * (i % 9 === 0 ? 0.74 : i % 3 === 0 ? 0.79 : 0.82);
      cx.beginPath(); cx.moveTo(Math.sin(a) * r0, -Math.cos(a) * r0); cx.lineTo(Math.sin(a) * R * 0.84, -Math.cos(a) * R * 0.84); cx.stroke();
    }
    // the four points, half inked
    for (i = 0; i < 4; i++) {
      var t = i * Math.PI / 2, len = R * 0.7, wd = R * 0.12;
      cx.save(); cx.rotate(t);
      cx.fillStyle = P.ink; cx.globalAlpha = 0.8;
      cx.beginPath(); cx.moveTo(0, -len); cx.lineTo(wd, 0); cx.lineTo(0, 0); cx.closePath(); cx.fill();
      cx.strokeStyle = P.ink; cx.lineWidth = 0.8;
      cx.beginPath(); cx.moveTo(0, -len); cx.lineTo(-wd, 0); cx.lineTo(0, 0); cx.closePath(); cx.stroke();
      cx.restore();
    }
    cx.globalAlpha = 1;
    // the Polaris: a cased gold star above north
    var sy = -R - R * 0.2, sr = R * 0.17;
    cx.beginPath();
    for (i = 0; i < 10; i++) {
      var aa = i / 10 * Math.PI * 2, rr = i % 2 ? sr * 0.42 : sr;
      cx.lineTo(Math.sin(aa) * rr, sy - Math.cos(aa) * rr);
    }
    cx.closePath();
    cx.fillStyle = P.gold; cx.fill();
    cx.strokeStyle = P.ink; cx.lineWidth = 1.6; cx.stroke();
    cx.restore();
    return { polaris: [X, Y + sy, sr] };
  };

  /* ---- the neatline: a printed double rule round the chart window -------- */
  CH.neatline = function (cx, r, o) {
    o = o || {};
    cx.save();
    cx.strokeStyle = CH.PAL.ink; cx.lineWidth = 1.4;
    cx.strokeRect(r.x + 0.7, r.y + 0.7, r.w - 1.4, r.h - 1.4);
    cx.lineWidth = 0.6; cx.globalAlpha = 0.8;
    cx.strokeRect(r.x - 5, r.y - 5, r.w + 10, r.h + 10);
    cx.restore();
  };

  /* ---- a place dot for a gazetteer label ---------------------------------- */
  CH.dot = function (cx, xy, o) {
    o = o || {};
    cx.save();
    cx.fillStyle = o.fill || CH.PAL.ink;
    cx.beginPath(); cx.arc(xy[0], xy[1], o.r || 3.2, 0, Math.PI * 2); cx.fill();
    if (o.ring) { cx.strokeStyle = CH.PAL.ink; cx.lineWidth = 0.9; cx.beginPath(); cx.arc(xy[0], xy[1], (o.r || 3.2) + 3, 0, Math.PI * 2); cx.stroke(); }
    cx.restore();
  };

  /* Place a DOM label beside a gazetteer point: AKGeo.place declares it for
   * geo_check, and the label is set at an offset (dx, dy) from the point. */
  CH.label = function (layer, V, gaz, name, text, dx, dy, cls, opts) {
    var xy = AKGeo.place(V.proj, gaz, name, text, opts);
    var el = document.createElement("div");
    el.className = cls || "topo"; el.textContent = text;
    /* round 2: a solid paper halo so a coastline or contour never runs
     * through the glyphs (labels sat on the coast in round 1) */
    var hc = (opts && opts.halo) || (cls === "water" ? "#E9F2F4" : CH.PAL.lit);
    if (!(opts && opts.halo === false))
      el.style.textShadow = [1, 1, 2, 2, 3, 5].map(function (b) { return "0 0 " + b + "px " + hc; }).join(",");
    el.style.left = (xy[0] + dx) + "px"; el.style.top = (xy[1] + dy) + "px";
    layer.appendChild(el);
    return { xy: xy, el: el };
  };

  /* ---- the locator: the whole sheet at thumbnail scale, this window boxed --
   * Domain is the DEM's own extent (equirectangular, cos lat corrected), land
   * filled from a coarse contour of the same heights, the frame's window drawn
   * as an ink box. `box` is the window rect in design px under V. */
  CH.locator = function (cx, dem, r, V, box) {
    var m = dem.meta, kx = Math.cos(60.85 * Math.PI / 180), spanX = (m.east - m.west) * kx, spanY = (m.north - m.south);
    var s = Math.min(r.w / spanX, r.h / spanY), ox = r.x + (r.w - spanX * s) / 2, oy = r.y + (r.h - spanY * s) / 2;
    function ll(lon, lat) { return [ox + (lon - m.west) * kx * s, oy + (m.north - lat) * s]; }
    var P = CH.PAL, DW = Math.round(r.w * 2), DH = Math.round(r.h * 2), img = new ImageData(DW, DH), d = img.data;
    var cl = rgb(P.land), cw = rgb(P.shoal), cp = rgb(P.paper);
    for (var y = 0; y < DH; y++) for (var x = 0; x < DW; x++) {
      var lon = m.west + ((r.x + x / 2) - ox) / (kx * s), lat = m.north - ((r.y + y / 2) - oy) / s;
      var z = dem.sample(lon, lat), c = !isFinite(z) ? cp : z > 0.5 ? cl : cw, n = (y * DW + x) * 4;
      d[n] = c[0]; d[n + 1] = c[1]; d[n + 2] = c[2]; d[n + 3] = 255;
    }
    var sc = document.createElement("canvas"); sc.width = DW; sc.height = DH; sc.getContext("2d").putImageData(img, 0, 0);
    cx.save(); cx.setTransform(1, 0, 0, 1, 0, 0); cx.drawImage(sc, Math.round(r.x * 2), Math.round(r.y * 2)); cx.restore();
    var c = [[box.x, box.y], [box.x + box.w, box.y], [box.x + box.w, box.y + box.h], [box.x, box.y + box.h]];
    cx.save();
    cx.beginPath(); cx.rect(r.x, r.y, r.w, r.h); cx.clip();
    cx.beginPath();
    c.forEach(function (p, k) { var g = V.proj.invert(p), q = ll(g[0], g[1]); if (k === 0) cx.moveTo(q[0], q[1]); else cx.lineTo(q[0], q[1]); });
    cx.closePath();
    cx.strokeStyle = P.ink; cx.lineWidth = 1.6; cx.stroke();
    cx.restore();
    cx.save(); cx.strokeStyle = P.ink; cx.lineWidth = 0.9; cx.strokeRect(r.x + 0.45, r.y + 0.45, r.w - 0.9, r.h - 0.9); cx.restore();
  };

  /* ---- a feathered flood arrow / plain ebb arrow (NOAA Chart No.1) -------- */
  CH.arrow = function (cx, x, y, ang, len, o) {
    o = o || {};
    cx.save();
    cx.translate(x, y); cx.rotate(ang);
    cx.strokeStyle = o.color || CH.PAL.ink; cx.fillStyle = o.color || CH.PAL.ink;
    cx.lineWidth = o.width || 1.6; cx.lineCap = "round";
    cx.beginPath(); cx.moveTo(-len / 2, 0); cx.lineTo(len / 2 - 8, 0); cx.stroke();
    cx.beginPath(); cx.moveTo(len / 2, 0); cx.lineTo(len / 2 - 13, -5.5); cx.lineTo(len / 2 - 10, 0); cx.lineTo(len / 2 - 13, 5.5); cx.closePath(); cx.fill();
    if (o.flood) {
      for (var k = 0; k < 3; k++) {
        var fx = -len / 2 + 2 + k * 7;
        cx.beginPath(); cx.moveTo(fx, 0); cx.lineTo(fx - 7, -7); cx.stroke();
      }
    }
    cx.restore();
  };

  global.CH = CH;
})(typeof window !== "undefined" ? window : globalThis);

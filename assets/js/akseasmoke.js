/* akseasmoke.js -- one registered Alaska for No.146 (2026-12-27), THE SHEET OVER THE LAND.
 *
 * It holds the WORLD only, so every frame of the deck stands on the same ground under the
 * same light: the house conic in kilometres, the DEM samplers, the one northwest key, the
 * camera-fan terrain mesh the lit 3D frames are built from, and the per-device-pixel field
 * loop the Canvas 2D frames shade from. It draws no slide. Each slide composes its own
 * picture, its own sheet, its own fog and its own type.
 *
 *   SM.SEED, SM.PAL, SM.KEY            deck constants (palette hex from the storyboard)
 *   SM.projKm()                        d3 conic (parallels 55/65, rotate 154), 1 unit = 1 km
 *   SM.dems(base, names)               {name: AKS dem} via AKS.loadDEM (akscribe.js), base is
 *                                      the slide's @@ASSETS@@ root (the token is resolved in slides only)
 *   SM.heightAt(list)                  h(lon, lat) in metres: the first DEM that holds the point
 *   SM.keyWorld()                      unit vector TOWARD the key in three's world (x east,
 *                                      y up, z south): northwest, elevation 26 degrees
 *   SM.fan(THREE, o)                   a BufferGeometry laid out in the camera's own fan
 *                                      (distance rows, bearing columns) so screen density is
 *                                      even from the foreground to the horizon
 *   SM.fieldLoop(W, H, o)              device-pixel loop with lon/lat interpolated from a
 *                                      coarse inverse grid (the conic is smooth)
 *   SM.frameProj(c, kmpp, at)          the canonical conic scaled and pinned for a flat frame
 *   SM.heights / SM.shadeField         device-pixel heights and Lambert (optional cast) under the key
 *   SM.hex(h) / SM.mix(a, b, t)        colour arithmetic in linear-ish sRGB triples
 */
(function (global) {
  "use strict";
  var SM = {};
  SM.SEED = 20261227;
  SM.PAL = {
    deep: "#050E1A", sea: "#0B2033", smoke: "#2C4C5E", fogTop: "#4F7184",
    zenith: "#08162A", horizon: "#1E3550",
    lee: "#39444D", mid: "#8A9BA6", snow: "#E6ECEF", tundra: "#5E6C72",
    glint: "#8FE3F0", sheet: "#CFE6EE", ink: "#E6ECEF",
    type: "#F4F8FF", type2: "#A9B6C0", fixture: "#46545F", gold: "#FFC72C"
  };
  /* the deck key: northwest, clockwise from north 315, elevation 26 degrees */
  SM.KEY = { az: 315, el: 26, warm: [1.04, 0.98, 0.92], sky: [0.42, 0.56, 0.72] };

  SM.projKm = function () {
    return d3.geoConicEqualArea().parallels([55, 65]).rotate([154, 0]).scale(6371.0088).translate([0, 0]);
  };

  SM.dems = async function (base, names, smooth) {
    var out = {};
    for (var i = 0; i < names.length; i++) {
      var d = await AKS.loadDEM(base + "/geo/ak-" + names[i] + "-dem");
      if (smooth && smooth[names[i]]) d = AKS.smoothDEM(d, smooth[names[i]][0], smooth[names[i]][1]);
      out[names[i]] = d;
    }
    return out;
  };
  /* heights in metres from the first DEM in the list that holds (lon, lat); NaN off all of them */
  SM.heightAt = function (list, cubic) {
    return function (lon, lat) {
      for (var i = 0; i < list.length; i++) {
        var m = list[i].meta;
        var inset = 1.5;
        if (lon > m.west + m.dlon * inset && lon < m.east - m.dlon * inset &&
            lat < m.north - m.dlat * inset && lat > m.south + m.dlat * inset) {
          return cubic === false ? list[i].sample(lon, lat) : list[i].sampleCubic(lon, lat);
        }
      }
      return NaN;
    };
  };

  /* toward the key, three's world: x east, y up, z south */
  SM.keyWorld = function () {
    var az = SM.KEY.az * Math.PI / 180, el = SM.KEY.el * Math.PI / 180;
    var x = Math.sin(az) * Math.cos(el), n = Math.cos(az) * Math.cos(el);
    return [x, Math.sin(el), -n];
  };
  /* toward the key in screen space for a plan frame (north up, y down) */
  SM.keyScreen = function () {
    var az = SM.KEY.az * Math.PI / 180, el = SM.KEY.el * Math.PI / 180;
    return [Math.sin(az) * Math.cos(el), -Math.cos(az) * Math.cos(el), Math.sin(el)];
  };

  /* THE CAMERA FAN. o: {cam:[x, z] km, heading deg (compass), half deg, d0, d1, rows, cols,
   * height(x, z) -> world y (already exaggerated), colour(x, z, y, d) -> [r, g, b] 0..1 }.
   * Rows are spaced geometrically in distance, columns evenly in bearing, so a cell covers
   * about the same number of screen pixels everywhere and the foreground is not faceted. */
  SM.fan = function (THREE, o) {
    var rows = o.rows, cols = o.cols, H = (o.heading * Math.PI) / 180, half = (o.half * Math.PI) / 180;
    var pos = new Float32Array(rows * cols * 3), col = new Float32Array(rows * cols * 3);
    var uv = new Float32Array(rows * cols * 2);
    var lr = Math.log(o.d1 / o.d0);
    for (var j = 0; j < rows; j++) {
      var d = o.d0 * Math.exp(lr * j / (rows - 1));
      for (var i = 0; i < cols; i++) {
        var b = H - half + (2 * half * i) / (cols - 1);
        var x = o.cam[0] + Math.sin(b) * d, z = o.cam[1] - Math.cos(b) * d;
        var y = o.height(x, z, d);
        var k = j * cols + i;
        pos[k * 3] = x; pos[k * 3 + 1] = y; pos[k * 3 + 2] = z;
        var c = o.colour ? o.colour(x, z, y, d) : [0.8, 0.8, 0.8];
        col[k * 3] = c[0]; col[k * 3 + 1] = c[1]; col[k * 3 + 2] = c[2];
        uv[k * 2] = i / (cols - 1); uv[k * 2 + 1] = j / (rows - 1);
      }
    }
    var idx = new Uint32Array((rows - 1) * (cols - 1) * 6), q = 0;
    for (j = 0; j < rows - 1; j++) for (i = 0; i < cols - 1; i++) {
      var a = j * cols + i, b2 = a + 1, c2 = a + cols, d2 = c2 + 1;
      idx[q++] = a; idx[q++] = b2; idx[q++] = c2; idx[q++] = b2; idx[q++] = d2; idx[q++] = c2;
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setAttribute("color", new THREE.BufferAttribute(col, 3));
    g.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
    g.setIndex(new THREE.BufferAttribute(idx, 1));
    g.computeVertexNormals();
    return g;
  };

  /* DEVICE-PIXEL FIELD LOOP for the 2D frames. o: {proj (screen d3 projection), step (device
   * px per inverse post, default 8), dpr 2}. Calls fn(x, y, lon, lat, i) for every device pixel,
   * x and y in DESIGN px, i the pixel index. lon/lat are interpolated from an inverse grid, so
   * the projection is inverted (W*H)/step^2 times rather than once per pixel. */
  SM.fieldLoop = function (W, H, o, fn) {
    var dpr = o.dpr || 2, step = o.step || 8, DW = W * dpr, DH = H * dpr;
    var gw = Math.ceil(DW / step) + 1, gh = Math.ceil(DH / step) + 1;
    var GL = new Float64Array(gw * gh), GA = new Float64Array(gw * gh);
    for (var gj = 0; gj < gh; gj++) for (var gi = 0; gi < gw; gi++) {
      var p = o.proj.invert([(gi * step) / dpr, (gj * step) / dpr]);
      GL[gj * gw + gi] = p ? p[0] : NaN; GA[gj * gw + gi] = p ? p[1] : NaN;
    }
    for (var py = 0; py < DH; py++) {
      var fy = py / step, j0 = Math.min(gh - 2, Math.floor(fy)), v = fy - j0;
      for (var px = 0; px < DW; px++) {
        var fx = px / step, i0 = Math.min(gw - 2, Math.floor(fx)), u = fx - i0, k = j0 * gw + i0;
        var lon = (GL[k] * (1 - u) + GL[k + 1] * u) * (1 - v) + (GL[k + gw] * (1 - u) + GL[k + gw + 1] * u) * v;
        var lat = (GA[k] * (1 - u) + GA[k + 1] * u) * (1 - v) + (GA[k + gw] * (1 - u) + GA[k + gw + 1] * u) * v;
        fn(px / dpr, py / dpr, lon, lat, py * DW + px);
      }
    }
  };

  SM.hex = function (h) {
    var n = parseInt(h.slice(1), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  };
  SM.mix = function (a, b, t) {
    return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  };
  SM.smooth = function (e0, e1, x) {
    var t = Math.max(0, Math.min(1, (x - e0) / (e1 - e0)));
    return t * t * (3 - 2 * t);
  };
  /* a ramp lookup over evenly spaced hex stops, t in 0..1, returns [r, g, b] 0..255 */
  SM.ramp = function (hexes) {
    var c = hexes.map(SM.hex), n = c.length - 1;
    return function (t) {
      t = Math.max(0, Math.min(1, t)) * n;
      var i = Math.min(n - 1, Math.floor(t));
      return SM.mix(c[i], c[i + 1], t - i);
    };
  };


  /* the canonical conic for a flat frame: km per design px, a lon/lat centre pinned to a design point */
  SM.frameProj = function (center, kmpp, anchor) {
    var p = SM.projKm().scale(6371.0088 / kmpp);
    var c = p(center);
    return p.translate([anchor[0] - c[0], anchor[1] - c[1]]);
  };
  /* heights (metres, NaN off every DEM) at device resolution for a W x H design frame */
  SM.heights = function (W, H, proj, hfn, o) {
    o = o || {};
    var dpr = o.dpr || 2, DW = W * dpr, DH = H * dpr, h = new Float32Array(DW * DH);
    SM.fieldLoop(W, H, { proj: proj, dpr: dpr, step: o.step || 8 }, function (x, y, lon, lat, i) { h[i] = hfn(lon, lat); });
    return { h: h, DW: DW, DH: DH, dpr: dpr };
  };
  /* Lambert under the deck key for a height buffer: zpx is design px of relief per metre. Returns
   * {lam, slope} per device pixel; cast: true marches toward the key for a soft cast shadow. */
  SM.shadeField = function (F, zpx, o) {
    o = o || {};
    var DW = F.DW, DH = F.DH, h = F.h, dpr = F.dpr, k = zpx * dpr;
    var az = ((o.az != null ? o.az : SM.KEY.az) * Math.PI) / 180, el = ((o.el != null ? o.el : SM.KEY.el) * Math.PI) / 180;
    var L = [Math.sin(az) * Math.cos(el), -Math.cos(az) * Math.cos(el), Math.sin(el)];
    var lam = new Float32Array(DW * DH), slope = new Float32Array(DW * DH);
    var at = function (i, j) { i = i < 0 ? 0 : i >= DW ? DW - 1 : i; j = j < 0 ? 0 : j >= DH ? DH - 1 : j; var v = h[j * DW + i]; return v > 0 ? v : 0; };
    for (var j = 0; j < DH; j++) for (var i = 0; i < DW; i++) {
      var dx = (at(i + 1, j) - at(i - 1, j)) * k / 2, dy = (at(i, j + 1) - at(i, j - 1)) * k / 2;
      var nl = Math.sqrt(dx * dx + dy * dy + 1), q = j * DW + i;
      lam[q] = Math.max(0, (-dx * L[0] - dy * L[1] + L[2]) / nl);
      slope[q] = Math.sqrt(dx * dx + dy * dy);
    }
    if (o.cast) {
      var lx = L[0] / Math.hypot(L[0], L[1]), ly = L[1] / Math.hypot(L[0], L[1]), tanEl = Math.tan(el), maxT = (o.castLen || 60) * dpr;
      for (j = 0; j < DH; j++) for (i = 0; i < DW; i++) {
        q = j * DW + i; var h0 = at(i, j) * k, vis = 1;
        for (var t = 2; t < maxT; t += 2 + t / 40) {
          var hh = at(Math.round(i + lx * t), Math.round(j + ly * t)) * k, d = hh - (h0 + t * tanEl);
          if (d > 0) { vis = Math.min(vis, Math.max(0, 1 - d / (o.soft || 6))); if (vis <= 0) break; }
        }
        lam[q] *= 0.35 + 0.65 * vis;
      }
    }
    return { lam: lam, slope: slope, L: L };
  };

  /* the phantom trim dash the whole deck uses: 30 5 6 5 6 5 */
  SM.TRIM_DASH = [30, 5, 6, 5, 6, 5];

  global.AKSM = SM;
})(typeof window !== "undefined" ? window : globalThis);

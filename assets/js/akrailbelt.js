/* akrailbelt.js, the Railbelt world module (added 2026-12-28, No.147, "The Line
 * Across the Short Day"). Classic script, global RB. It is WORLD ONLY: it holds
 * the deck's palette, the chained line table, the committed DEM stack, the sun
 * and the camera arithmetic, and it draws no slide. Every slide composes its own
 * picture from these parts.
 *
 *   <script src="@@ASSETS@@/js/akrailbelt.js"></script>
 *   await RB.load('@@ASSETS@@');            // the DEM stack, once
 *   RB.heightAt(lon, lat)                    // metres, highest-priority DEM, seams cross-faded
 *   RB.sun(lat, lon, '2026-12-29T13:05-09:00') // {az, el} degrees, NOAA
 *   RB.dest(lat, lon, bearingDeg, metres)    // [lat, lon] along a great circle
 *   RB.line(ctx, slideNo, o)                 // the cased drafting line, entry and exit from RB.CHAIN
 *   RB.fan(THREE, cam, o)                    // camera-fan terrain BufferGeometry
 *   RB.view(cam, o)                          // CPU column-march height raster for an engraved view
 *
 * HONESTY. The line is a drafting rule standing for the Intertie as a quantity.
 * Nothing here knows the route, and nothing here draws hardware.
 */
(function (global) {
  "use strict";
  var RB = {};
  RB.SEED = 20261228;
  var D2R = Math.PI / 180, R2D = 180 / Math.PI, EARTH = 6371008.8, REFRACT = 0.13;

  RB.PAL = {
    night: "#050B1A", zenith: "#0B1B3A", mid: "#16294F", horizon: "#3B5A8C", rose: "#C98D86",
    alpen: "#E9A48F", snowLit: "#E6EDF6", snowBlue: "#2B4066", snowShadow: "#1B2C4C",
    spruce: "#0A1426", fog: "#6E86A8", inkNight: "#D8E2EE", plate: "#0B1B3A", axis: "#8FA3BC",
    phantom: "#5F7391", core: "#E6EDF6", casing: "#0A1426", text: "#F4F8FF", text2: "#B8C7DA",
    label: "#8FA3BC", fixture: "#6F8294", gold: "#FFC72C"
  };

  /* THE CHAINED LINE. Each exit is the next entry; only 09 ends. y in design px. */
  RB.CHAIN = {
    1: { enter: 812, exit: 790, sag: 28, x0: 96 },
    2: { enter: 790, exit: 772, sag: 24 },
    3: { enter: 772, exit: 790, sag: 30 },
    4: { enter: 790, exit: 790, sag: 0 },
    5: { enter: 790, exit: 806, sag: 16, fork: 560 },
    6: { enter: 806, exit: 784, sag: 22 },
    7: { enter: 784, exit: 790, sag: 6 },
    8: { enter: 790, exit: 790, sag: 0 },
    9: { enter: 790, exit: null, end: [300, 1188] }
  };

  /* ---- DEM stack ---------------------------------------------------------- */
  /* Priority: the nearest, finest grid that holds the point wins. houston is a
   * z12 grid with cell-centre posts (+0.5); the z10 and z7 grids post on the
   * corner. Every seam is cross-faded over 8 cells so no band prints. */
  var STACK = [
    { name: "ak-houston-dem", centre: true },
    { name: "ak-cookinlet-dem" },
    { name: "ak-denali-dem" },
    { name: "ak-corridor149-dem" }
  ];
  RB.dem = [];
  function stTan(a, b, c) { var s0 = b - a, s1 = c - b; return (sgn(s0) + sgn(s1)) * Math.min(Math.abs(s0), Math.abs(s1), Math.abs(s0 + s1) / 4); }
  function sgn(v) { return v > 0 ? 1 : (v < 0 ? -1 : 0); }
  function st(y0, y1, y2, y3, t) {
    var d1 = stTan(y0, y1, y2), d2 = stTan(y1, y2, y3), t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * y1 + (t3 - 2 * t2 + t) * d1 + (-2 * t3 + 3 * t2) * y2 + (t3 - t2) * d2;
  }
  function mkDem(meta, raw, centre) {
    var C = meta.cols, R = meta.rows, off = centre ? 0.5 : 0;
    function at(i, j) { return Math.max(0, raw[Math.min(R - 1, Math.max(0, j)) * C + Math.min(C - 1, Math.max(0, i))]); }
    function fij(lon, lat) { return [(lon - meta.west) / meta.dlon - off, (meta.north - lat) / meta.dlat - off]; }
    return {
      meta: meta, C: C, R: R,
      inside: function (lon, lat) { var f = fij(lon, lat); return f[0] >= 1 && f[1] >= 1 && f[0] <= C - 3 && f[1] <= R - 3; },
      edge: function (lon, lat) { var f = fij(lon, lat); return Math.min(f[0] - 1, f[1] - 1, C - 3 - f[0], R - 3 - f[1]); },
      sample: function (lon, lat) {
        var f = fij(lon, lat), i = Math.floor(f[0]), j = Math.floor(f[1]), tx = f[0] - i, ty = f[1] - j, r = [];
        for (var m = -1; m < 3; m++) r.push(st(at(i - 1, j + m), at(i, j + m), at(i + 1, j + m), at(i + 2, j + m), tx));
        return st(r[0], r[1], r[2], r[3], ty);
      },
      mPerCell: meta.dlat * 111320
    };
  }
  RB.load = async function (assets, names) {
    var want = names || STACK.map(function (s) { return s.name; });
    RB.dem = [];
    for (var k = 0; k < STACK.length; k++) {
      var s = STACK[k];
      if (want.indexOf(s.name) < 0) continue;
      var meta = await (await fetch(assets + "/geo/" + s.name + ".json")).json();
      var raw = new Int16Array(await (await fetch(assets + "/geo/" + s.name + ".bin")).arrayBuffer());
      if (raw.length !== meta.cols * meta.rows) throw new Error("AK CONTRACT: RB.load: " + s.name + " has " + raw.length + " cells, meta says " + meta.cols * meta.rows);
      RB.dem.push(mkDem(meta, raw, !!s.centre));
    }
    return RB.dem;
  };
  /* metres above sea level; the sea and bathymetry read as 0 */
  RB.heightAt = function (lon, lat) {
    var h = null;
    for (var k = RB.dem.length - 1; k >= 0; k--) {
      var d = RB.dem[k];
      if (!d.inside(lon, lat)) continue;
      var v = d.sample(lon, lat);
      if (h === null) { h = v; continue; }
      var e = Math.min(1, d.edge(lon, lat) / 8), w = e * e * (3 - 2 * e);
      h = h + (v - h) * w;
    }
    return h === null ? 0 : Math.max(0, h);
  };

  /* ---- geodesy ------------------------------------------------------------ */
  RB.dest = function (lat, lon, brg, m) {
    var p1 = lat * D2R, l1 = lon * D2R, t = brg * D2R, d = m / EARTH;
    var p2 = Math.asin(Math.sin(p1) * Math.cos(d) + Math.cos(p1) * Math.sin(d) * Math.cos(t));
    var l2 = l1 + Math.atan2(Math.sin(t) * Math.sin(d) * Math.cos(p1), Math.cos(d) - Math.sin(p1) * Math.sin(p2));
    return [p2 * R2D, l2 * R2D];
  };
  /* the drop of the ground below the camera's tangent plane, with refraction */
  RB.drop = function (m) { return m * m / (2 * EARTH) * (1 - REFRACT); };

  /* ---- the sun, NOAA general solar position -------------------------------- */
  RB.sun = function (lat, lon, iso) {
    var t = new Date(iso), jd = t.getTime() / 86400000 + 2440587.5, T = (jd - 2451545) / 36525;
    var L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360;
    var M = 357.52911 + T * (35999.05029 - 0.0001537 * T), e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T);
    var C = Math.sin(M * D2R) * (1.914602 - T * (0.004817 + 0.000014 * T)) + Math.sin(2 * M * D2R) * (0.019993 - 0.000101 * T) + Math.sin(3 * M * D2R) * 0.000289;
    var lam = L0 + C - 0.00569 - 0.00478 * Math.sin((125.04 - 1934.136 * T) * D2R);
    var eps0 = 23 + (26 + (21.448 - T * (46.815 + T * (0.00059 - T * 0.001813))) / 60) / 60;
    var eps = eps0 + 0.00256 * Math.cos((125.04 - 1934.136 * T) * D2R);
    var dec = Math.asin(Math.sin(eps * D2R) * Math.sin(lam * D2R));
    var y = Math.tan(eps * D2R / 2); y *= y;
    var eqt = 4 * R2D * (y * Math.sin(2 * L0 * D2R) - 2 * e * Math.sin(M * D2R) + 4 * e * y * Math.sin(M * D2R) * Math.cos(2 * L0 * D2R) - 0.5 * y * y * Math.sin(4 * L0 * D2R) - 1.25 * e * e * Math.sin(2 * M * D2R));
    var utcMin = t.getUTCHours() * 60 + t.getUTCMinutes() + t.getUTCSeconds() / 60;
    var tst = (utcMin + eqt + 4 * lon + 1440) % 1440, ha = tst / 4 - 180;
    var la = lat * D2R, h = ha * D2R;
    var cz = Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(h);
    var zen = Math.acos(Math.max(-1, Math.min(1, cz)));
    var az = Math.atan2(Math.sin(h), Math.cos(h) * Math.sin(la) - Math.tan(dec) * Math.cos(la)) * R2D + 180;
    return { az: (az + 360) % 360, el: 90 - zen * R2D };
  };

  /* ---- the line ----------------------------------------------------------- */
  /* A catenary under its own weight is a parabola at this sag-to-span ratio.
   * Butt caps, one stroke() per pass: casing first, then the core, so the core
   * is never broken by its own casing. Returns the polyline it drew. */
  RB.lineY = function (c, x, x0, x1) {
    var t = (x - x0) / (x1 - x0);
    return c.enter + (c.exit - c.enter) * t + c.sag * 4 * t * (1 - t);
  };
  RB.line = function (ctx, slide, o) {
    o = o || {};
    var c = RB.CHAIN[slide], x0 = o.x0 != null ? o.x0 : (c.x0 || 0), x1 = o.x1 != null ? o.x1 : 1080;
    var pts = [];
    var a = o.from != null ? o.from : x0, b = o.to != null ? o.to : x1;
    for (var x = a; x <= b + 1e-6; x += 4) pts.push([x, RB.lineY(c, x, c.x0 || 0, 1080)]);
    if (pts[pts.length - 1][0] < b) pts.push([b, RB.lineY(c, b, c.x0 || 0, 1080)]);
    RB.stroke(ctx, pts, o);
    return pts;
  };
  RB.stroke = function (ctx, pts, o) {
    o = o || {};
    ctx.save();
    ctx.lineCap = "butt"; ctx.lineJoin = "round";
    if (o.dash) ctx.setLineDash(o.dash);
    function path() { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (var i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]); }
    if (!o.noCase) { path(); ctx.strokeStyle = o.casing || RB.PAL.casing; ctx.lineWidth = (o.width || 3) + 4; ctx.stroke(); }
    path(); ctx.strokeStyle = o.color || RB.PAL.core; ctx.lineWidth = o.width || 3; ctx.stroke();
    ctx.restore();
  };
  /* the line's own declarations: entry and exit measured off the drawn polyline */
  RB.declareLine = function (slide, pts, extra) {
    var c = RB.CHAIN[slide], A = global.__akAssert || (global.__akAssert = []);
    A.push({ what: "slide " + slide + ": the line enters at y " + c.enter + " (RB.CHAIN)", expect: c.enter, actual: pts[0][1], tol: 0.5, unit: "px" });
    if (c.exit != null && !(extra && extra.noExit)) {
      A.push({ what: "slide " + slide + ": the line exits at y " + c.exit + " (RB.CHAIN)", expect: c.exit, actual: pts[pts.length - 1][1], tol: 0.5, unit: "px" });
    }
    var ys = pts.map(function (p) { return p[1]; });
    var y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
    var M = global.__akMotifs || (global.__akMotifs = []);
    M.push({ what: "the chained line, slide " + slide, rect: [Math.round(pts[0][0]), Math.floor(y0 - 6), Math.round(pts[pts.length - 1][0] - pts[0][0]), Math.ceil(y1 - y0 + 12)] });
  };

  /* ---- cameras ------------------------------------------------------------ */
  /* cam = {lat, lon, alt (m ASL), brg (deg), vfov (deg), pitch (deg)}. Screen
   * focal length in design px for the 1350 px frame height. */
  RB.focal = function (cam) { return 675 / Math.tan(cam.vfov / 2 * D2R); };
  /* screen y of a world point at horizontal distance d and height h (m ASL) */
  RB.screenY = function (cam, d, h) {
    var f = RB.focal(cam), ang = Math.atan2(h - RB.drop(d) - cam.alt, d) - cam.pitch * D2R;
    return 675 - f * Math.tan(ang);
  };

  /* ---- the camera fan ----------------------------------------------------- */
  /* Distance rows (geometric) by bearing columns, so screen density is even
   * from the foreground to the horizon. Local frame: the camera's ground point
   * is the origin, x east, y up, z south. Heights carry the curvature drop.
   * Returns {geometry, lonlat:Float64Array, height:Float32Array, dist:Float32Array}. */
  RB.fan = function (THREE, cam, o) {
    o = o || {};
    var cols = o.cols || 480, rows = o.rows || 640, dN = o.near || 50, dF = o.far || 200000;
    var half = (o.hfov || 30) / 2 + (o.margin == null ? 3 : o.margin);
    var n = cols * rows, pos = new Float32Array(n * 3), ll = new Float64Array(n * 2);
    var hgt = new Float32Array(n), dst = new Float32Array(n);
    var q = Math.log(dF / dN);
    for (var r = 0; r < rows; r++) {
      var d = o.rowDist ? o.rowDist(r / (rows - 1)) : dN * Math.exp(q * r / (rows - 1));
      for (var c = 0; c < cols; c++) {
        var b = cam.brg - half + 2 * half * c / (cols - 1);
        var p = RB.dest(cam.lat, cam.lon, b, d), h = RB.heightAt(p[1], p[0]);
        if (o.relief) h += o.relief(d, b, p, h);
        var k = r * cols + c, br = b * D2R;
        pos[k * 3] = d * Math.sin(br); pos[k * 3 + 1] = h - RB.drop(d); pos[k * 3 + 2] = -d * Math.cos(br);
        ll[k * 2] = p[1]; ll[k * 2 + 1] = p[0]; hgt[k] = h; dst[k] = d;
      }
    }
    var idx = new Uint32Array((rows - 1) * (cols - 1) * 6), t = 0;
    for (var r2 = 0; r2 < rows - 1; r2++) for (var c2 = 0; c2 < cols - 1; c2++) {
      var a = r2 * cols + c2, bq = a + 1, cq = a + cols, dq = cq + 1;
      idx[t++] = a; idx[t++] = bq; idx[t++] = cq; idx[t++] = bq; idx[t++] = dq; idx[t++] = cq;
    }
    var g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3));
    g.setIndex(new THREE.BufferAttribute(idx, 1));
    g.computeVertexNormals();
    return { geometry: g, lonlat: ll, height: hgt, dist: dst, cols: cols, rows: rows };
  };
  /* rowDist helper: piecewise geometric row distances. knots [[t, metres], ...]
   * with t rising 0..1; between knots the distance is geometric, so a fan can
   * spend its rows where the frame looks (near drifts, the far range). */
  RB.rowKnots = function (knots) {
    return function (t) {
      for (var i = 1; i < knots.length; i++) if (t <= knots[i][0] || i === knots.length - 1) {
        var a = knots[i - 1], b = knots[i], u = Math.max(0, Math.min(1, (t - a[0]) / (b[0] - a[0])));
        return a[1] * Math.pow(b[1] / a[1], u);
      }
      return knots[knots.length - 1][1];
    };
  };
  /* maskLights: scale each DIRECTIONAL light per vertex. three sorts shadow
   * casters first, so names[i] is the i-th directional light in that order. Each
   * name is a float vertex attribute (0..1) on the mesh geometry; a null name
   * leaves that light alone. Used for the earth's shadow line (alpenglow only
   * above the terminator height) and for a twilight fill kept off the range. */
  RB.maskLights = function (THREE, mat, names) {
    var prev = mat.onBeforeCompile;
    mat.onBeforeCompile = function (sh, r) {
      if (prev) prev(sh, r);
      var decl = "", pass = "", frag = "", sel = "";
      names.forEach(function (nm, i) {
        if (!nm) return;
        decl += "attribute float " + nm + ";\nvarying float v_" + nm + ";\n";
        pass += "\nv_" + nm + " = " + nm + ";";
        frag += "varying float v_" + nm + ";\n";
        sel += "if (UNROLLED_LOOP_INDEX == " + i + ") directLight.color *= v_" + nm + ";\n";
      });
      sh.vertexShader = decl + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>" + pass);
      var lfb = THREE.ShaderChunk.lights_fragment_begin.replace("getDirectionalLightInfo( directionalLight, directLight );",
        "getDirectionalLightInfo( directionalLight, directLight );\n" + sel);
      sh.fragmentShader = frag + sh.fragmentShader.replace("#include <lights_fragment_begin>", lfb);
    };
    var key = "rbmask:" + names.join(",") + ":" + (prev ? prev.toString().length : 0);
    mat.customProgramCacheKey = function () { return key; };
    return mat;
  };
  /* a black spruce: a narrow tiered lathe with a thin spire, unit height, base
   * at y 0. Seeded tier radii so two stands never share one silhouette. */
  RB.spruceGeo = function (THREE, rnd, segs) {
    var pts = [new THREE.Vector2(0, 0), new THREE.Vector2(0.05, 0.0), new THREE.Vector2(0.05, 0.06)];
    var tiers = 5, y = 0.06, r = 0.26 + 0.06 * rnd();
    for (var i = 0; i < tiers; i++) {
      var top = y + (0.78 - 0.06) / tiers;
      pts.push(new THREE.Vector2(r, y + 0.01));
      pts.push(new THREE.Vector2(r * 0.42, top));
      y = top; r *= 0.78 - 0.06 * rnd();
    }
    pts.push(new THREE.Vector2(0.035, 0.9)); pts.push(new THREE.Vector2(0.012, 1.0)); pts.push(new THREE.Vector2(0, 1.0));
    return new THREE.LatheGeometry(pts, segs || 6);
  };
  /* the local frame position of a lon/lat point for the camera (x east, z south) */
  RB.local = function (cam, lon, lat, h) {
    var dy = (lat - cam.lat) * 111132, dx = (lon - cam.lon) * 111320 * Math.cos(cam.lat * D2R);
    var d = Math.hypot(dx, dy);
    return [dx, (h == null ? RB.heightAt(lon, lat) : h) - RB.drop(d), -dy];
  };
  /* a sun direction (unit, toward the sun) in the same local frame */
  RB.sunDir = function (s) {
    var az = s.az * D2R, el = s.el * D2R;
    return [Math.cos(el) * Math.sin(az), Math.sin(el), -Math.cos(el) * Math.cos(az)];
  };

  /* ---- the snow ramp ------------------------------------------------------ */
  /* slope 0..1 (0 flat), lit 0..1 -> sRGB hex, warm lit to cool lee in OKLab */
  RB.ramp = function (lit, slope) {
    var base = global.AKC ? global.AKC.mixOklab(RB.PAL.snowShadow, RB.PAL.snowLit, Math.max(0, Math.min(1, lit))) : RB.PAL.snowLit;
    if (slope > 0.75 && global.AKC) base = global.AKC.mixOklab(base, "#2A3140", Math.min(1, (slope - 0.75) * 2.4));
    return base;
  };

  /* ---- an engraved VIEW: the column march ---------------------------------- */
  /* For each screen column, march outward in distance and fill the screen rows
   * each sample newly covers (the classic voxel-space render), so every pixel of
   * the view knows its ground point, its height and its lit value. Design px.
   * Returns {w, h, y0, height:Float32Array (m), dist:Float32Array (m),
   * lit:Float32Array (0..1), sky:Uint8Array (1 where no ground)}. */
  RB.view = function (cam, o) {
    o = o || {};
    var W = o.w || 1080, y0 = o.y0 || 0, H = o.h || (1350 - y0);
    var f = RB.focal(cam), hfov = 2 * Math.atan(540 / f) * R2D;
    var sun = o.sun ? RB.sunDir(o.sun) : null;
    var height = new Float32Array(W * H), dist = new Float32Array(W * H), lit = new Float32Array(W * H), sky = new Uint8Array(W * H);
    sky.fill(1);
    var dN = o.near || 30, dF = o.far || 200000, steps = o.steps || 900, q = Math.log(dF / dN);
    for (var x = 0; x < W; x++) {
      var bo = Math.atan((x + 0.5 - 540) / f) * R2D, b = cam.brg + bo, br = b * D2R;
      var ymax = H;            /* rows already covered, from the bottom up (local rows) */
      for (var s = 0; s < steps && ymax > 0; s++) {
        var d = dN * Math.exp(q * s / (steps - 1));
        var dc = d / Math.cos(bo * D2R);
        var p = RB.dest(cam.lat, cam.lon, b, dc), h = RB.heightAt(p[1], p[0]);
        var sy = RB.screenY(cam, d, h) - y0;
        if (sy >= ymax) continue;
        /* lit value: Lambert of the DEM normal under the sun, by central differences at 1/2 sample spacing */
        var Lv = 0.5;
        if (sun) {
          var e = Math.max(30, dc * 0.004);
          var pe = RB.dest(p[0], p[1], 90, e), pn = RB.dest(p[0], p[1], 0, e);
          var hx = (RB.heightAt(pe[1], pe[0]) - h) / e, hz = (RB.heightAt(pn[1], pn[0]) - h) / e;
          var nx = -hx, ny = 1, nz = hz, nl = Math.hypot(nx, ny, nz);   /* z south: north rise -> normal leans south */
          Lv = Math.max(0, (nx * sun[0] + ny * sun[1] + nz * sun[2]) / nl);
        }
        var yA = Math.max(0, Math.floor(sy));
        for (var y = yA; y < ymax; y++) {
          var k = y * W + x;
          height[k] = h; dist[k] = dc; lit[k] = Lv; sky[k] = 0;
        }
        ymax = yA;
      }
    }
    return { w: W, h: H, y0: y0, height: height, dist: dist, lit: lit, sky: sky, f: f, hfov: hfov };
  };


  /* ---- GPU post furniture ---------------------------------------------------
   * underSky: the terrain was rendered over black and its coverage over black in
   * flat white, so the sky goes in premultiplied: out = terrain + (1 - m) * sky.
   * Device px, identity transform. */
  RB.underSky = function (cx, mask, sky) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    var W = cx.canvas.width, H = cx.canvas.height;
    var a = cx.getImageData(0, 0, W, H), d = a.data;
    var m = mask.getContext("2d").getImageData(0, 0, W, H).data, s = sky.getContext("2d").getImageData(0, 0, W, H).data;
    for (var i = 0; i < d.length; i += 4) {
      var k = 1 - m[i] / 255;
      d[i] += k * s[i]; d[i + 1] += k * s[i + 1]; d[i + 2] += k * s[i + 2]; d[i + 3] = 255;
    }
    cx.putImageData(a, 0, 0);
  };
  /* rowBlur: a thin-lens pull whose circle of confusion is a function of the
   * screen row (the ground's distance is). radius(yDesign) -> device px. Built
   * from pre-blurred layers, two blended per row. */
  RB.rowBlur = function (cx, radius, levels) {
    cx.setTransform(1, 0, 0, 1, 0, 0);
    var cv = cx.canvas, W = cv.width, H = cv.height, lv = levels || [0, 3, 6, 12];
    var layers = lv.map(function (r) {
      if (!r) return cx.getImageData(0, 0, W, H).data;
      /* edge-clamped: the frame is extended by its own edge rows and columns
       * before the blur, so the kernel never reads transparent black (a dark
       * rim along the bottom edge otherwise) */
      var P = Math.ceil(r * 2) + 2, e = document.createElement("canvas"); e.width = W + 2 * P; e.height = H + 2 * P;
      var eg = e.getContext("2d");
      eg.drawImage(cv, P, P);
      eg.drawImage(cv, 0, 0, W, 1, P, 0, W, P); eg.drawImage(cv, 0, H - 1, W, 1, P, H + P, W, P);
      eg.drawImage(e, P, 0, 1, H + 2 * P, 0, 0, P, H + 2 * P); eg.drawImage(e, W + P - 1, 0, 1, H + 2 * P, W + P, 0, P, H + 2 * P);
      var c = document.createElement("canvas"); c.width = W; c.height = H;
      var g = c.getContext("2d"); g.filter = "blur(" + (r / 2) + "px)"; g.drawImage(e, -P, -P);
      return g.getImageData(0, 0, W, H).data;
    });
    var out = cx.getImageData(0, 0, W, H), d = out.data, rowLen = W * 4, top = lv[lv.length - 1];
    for (var y = 0; y < H; y++) {
      var r = Math.min(top, Math.max(0, radius(y / 2)));
      if (r <= 0.05) continue;
      var k = 0; while (k < lv.length - 2 && lv[k + 1] < r) k++;
      var t = Math.min(1, (r - lv[k]) / (lv[k + 1] - lv[k])), A = layers[k], B = layers[k + 1];
      for (var i = y * rowLen, e = i + rowLen; i < e; i++) d[i] = A[i] + (B[i] - A[i]) * t;
    }
    cx.putImageData(out, 0, 0);
  };
  /* the coverage pass: every mesh in flat white, no fog, rendered and resolved */
  RB.coverage = async function (AKT, THREE, R, meshes) {
    var c = document.createElement("canvas"); c.width = R.target ? R.target.width : 2160; c.height = R.target ? R.target.height : 2700;
    var white = new THREE.MeshBasicMaterial({ color: 0xffffff, fog: false });
    var keep = meshes.map(function (m) { return m.material; });
    var keepIC = meshes.map(function (m) { return m.instanceColor || null; });
    meshes.forEach(function (m) { m.material = white; if (m.instanceColor) m.instanceColor = null; });
    var fog = R.scene.fog; R.scene.fog = null;
    await AKT.snapshot(R, { resolve: false });
    AKT.drawDown(c.getContext("2d"), R.glCanvas);
    meshes.forEach(function (m, i) { m.material = keep[i]; if (keepIC[i]) m.instanceColor = keepIC[i]; }); R.scene.fog = fog;
    return c;
  };
  /* exponential aerial haze in view depth (three's FogExp2 squares it) */
  RB.expFog = function (THREE) {
    THREE.ShaderChunk.fog_fragment = THREE.ShaderChunk.fog_fragment.replace(
      "float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );",
      "float fogFactor = 1.0 - exp( - fogDensity * vFogDepth );");
  };

  /* coordinates for the footer, minutes rounded, from the gazetteer point */

  /* ---- plans and rasters ---------------------------------------------------
   * plan: the equirectangular plan geo_check reads, north up,
   * x = x0 + (lon - lon0) cos(lat0) k, y = y0 - (lat - lat0) k. */
  RB.plan = function (P) {
    var c = Math.cos(P.lat0 * D2R);
    return {
      spec: { type: "plan", lon0: P.lon0, lat0: P.lat0, k: P.k, x0: P.x0, y0: P.y0 },
      fwd: function (lon, lat) { return [P.x0 + (lon - P.lon0) * c * P.k, P.y0 - (lat - P.lat0) * P.k]; },
      inv: function (x, y) { return [P.lon0 + (x - P.x0) / (c * P.k), P.lat0 - (y - P.y0) / P.k]; },
      mPerPx: 111320 / P.k
    };
  };
  /* a height raster over a design-px region, one post per `step` px, with a
   * bilinear sampler: at(x, y) in metres. fn(x, y) gives the height of a post. */
  RB.raster = function (region, step, fn) {
    var x0 = region[0], y0 = region[1], W = Math.ceil(region[2] / step) + 2, H = Math.ceil(region[3] / step) + 2;
    var a = new Float32Array(W * H);
    for (var j = 0; j < H; j++) for (var i = 0; i < W; i++) a[j * W + i] = fn(x0 + i * step, y0 + j * step);
    return {
      data: a, w: W, h: H,
      at: function (x, y) {
        var fx = Math.max(0, Math.min(W - 1.001, (x - x0) / step)), fy = Math.max(0, Math.min(H - 1.001, (y - y0) / step));
        var i = Math.floor(fx), j = Math.floor(fy), u = fx - i, v = fy - j, k = j * W + i;
        return (a[k] * (1 - u) + a[k + 1] * u) * (1 - v) + (a[k + W] * (1 - u) + a[k + W + 1] * u) * v;
      }
    };
  };
  /* separable box blur of a raster's posts, r posts each way, n passes (about gaussian) */
  RB.smooth = function (ras, r, n) {
    var W = ras.w, H = ras.h, a = ras.data, b = new Float32Array(W * H);
    for (var pass = 0; pass < (n || 2); pass++) {
      for (var j = 0; j < H; j++) for (var i = 0; i < W; i++) {
        var s = 0, c = 0;
        for (var k = -r; k <= r; k++) { var ii = i + k; if (ii < 0 || ii >= W) continue; s += a[j * W + ii]; c++; }
        b[j * W + i] = s / c;
      }
      for (var j2 = 0; j2 < H; j2++) for (var i2 = 0; i2 < W; i2++) {
        var s2 = 0, c2 = 0;
        for (var k2 = -r; k2 <= r; k2++) { var jj = j2 + k2; if (jj < 0 || jj >= H) continue; s2 += b[jj * W + i2]; c2++; }
        a[j2 * W + i2] = s2 / c2;
      }
    }
    return ras;
  };
  /* LIT LAY ON A VIEW. akengrave sets a stroke's width and ink from the form's
   * own normal, which in a perspective view is a screen-space fiction. Here the
   * lay still runs along the form's iso-lines (the walk), but each stroke's width
   * and ink read the real sun from the view's lit raster: lit(x, y) 0..1. White
   * line on a dark plate, so a lit point gets a low engine n.L (thick) and the
   * caller passes inkLo as the BRIGHT end. */
  RB.litLay = function (eng, lit) {
    var walk = eng._walk, own = eng.normalAt, L = eng.L;
    var px = [L[1], -L[0], 0], pl = Math.hypot(px[0], px[1]) || 1; px = [px[0] / pl, px[1] / pl, 0];
    var dirAt = eng._dirAt;
    eng._walk = function (p, sx, sy, dir) { this._w = 1; var r = walk.call(this, p, sx, sy, dir); this._w = 0; return r; };
    eng._dirAt = function (p, x, y) { this._w = 1; var r = dirAt.call(this, p, x, y); this._w = 0; return r; };
    eng.normalAt = function (form, x, y) {
      if (this._w) return own.call(this, form, x, y);
      var c = Math.max(0, Math.min(1, 1 - lit(x, y))), s = Math.sqrt(1 - c * c);
      return [L[0] * c + px[0] * s, L[1] * c + px[1] * s, L[2] * c + px[2] * s];
    };
    return eng;
  };
  /* ---- THE CUT: a per-pixel line engraving (added Phase 8 round 1) ---------
   * Why. Pixel round 1 found every engraved frame (02, 04, 05, 07, 08) reading
   * as flat horizontal hatch: one stroke weight, no lit or lee face, skylines
   * stair-stepped from integer raster rows, and label reserves printing as hard
   * dark rectangles. The cause was one idiom: a walked lay whose width came
   * from a screen-space fiction, clipped by a box mask. THE CUT renders the lay
   * as iso-lines of a scalar field phi (one line per integer of phi), evaluated
   * per DEVICE pixel, so every line is antialiased, its half width is read from
   * the real light at that pixel (wMin hair in lee, wMax swell on lit faces),
   * its ink climbs a dark-to-bright ramp with the same light, and dense lines
   * fade to their mean tone instead of moire. The plate's own coverage (cov) is
   * fractional, so a skyline is antialiased. Reserves never cut a box: `dim`
   * (from RB.softMask) fades the lay softly under a label and leaves the plate.
   *   RB.cut(cx, {region:[x,y,w,h] design, phi(x,y), lit(x,y) 0..1,
   *     cov(x,y) 0..1 (ground coverage, default 1), plate:'#0B1B3A' or null,
   *     inkLo, inkHi, wMin, wMax, gamma, fade(x,y) 0..1, dim(x,y) 0..1,
   *     keep: 0.82 (how much of the lay a full reserve removes)})
   * cx is a 2160x2700 canvas; it is read, composited and written in device px. */
  function hexRgb(h) {
    if (h.charAt(0) === "#") { var n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
    var m = h.match(/[\d.]+/g); return [+m[0], +m[1], +m[2]];
  }
  RB.cut = function (cx, o) {
    var S = 2, R = o.region, X0 = Math.max(0, Math.floor(R[0] * S)), Y0 = Math.max(0, Math.floor(R[1] * S));
    var W = Math.min(cx.canvas.width, Math.ceil((R[0] + R[2]) * S)) - X0, H = Math.min(cx.canvas.height, Math.ceil((R[1] + R[3]) * S)) - Y0;
    var N = W * H, P = new Float32Array(N), L = new Float32Array(N), C = new Float32Array(N);
    var cov = o.cov || function () { return 1; }, fade = o.fade || null, dim = o.dim || null;
    var wMin = o.wMin == null ? 0.3 : o.wMin, wMax = o.wMax == null ? 3.0 : o.wMax, gam = o.gamma == null ? 1.2 : o.gamma;
    var keep = o.keep == null ? 0.82 : o.keep;
    var minGap = o.minGap == null ? 5 : o.minGap, JMP = o.jump == null ? 0.7 : o.jump;
    var ramp = [], K = 48;
    for (var r = 0; r < K; r++) ramp.push(hexRgb(global.AKC ? global.AKC.mixOklab(o.inkLo, o.inkHi, r / (K - 1)) : o.inkHi));
    var plate = o.plate ? hexRgb(o.plate) : null;
    for (var j = 0; j < H; j++) {
      var y = (Y0 + j + 0.5) / S;
      for (var i = 0; i < W; i++) {
        var x = (X0 + i + 0.5) / S, k = j * W + i, c = cov(x, y);
        C[k] = c;
        if (c <= 0) continue;
        P[k] = o.phi(x, y); L[k] = Math.max(0, Math.min(1, o.lit(x, y)));
      }
    }
    /* optional: smooth phi over its own surface (neighbours within `jump`), which
     * takes the row quantisation of a marched view out of the lines */
    for (var sp = 0; sp < (o.smooth || 0); sp++) {
      var Q = new Float32Array(P);
      for (var j3 = 1; j3 < H - 1; j3++) for (var i3 = 1; i3 < W - 1; i3++) {
        var q3 = j3 * W + i3; if (C[q3] <= 0) continue;
        var acc = P[q3] * 2, wn = 2, nb = [q3 - 1, q3 + 1, q3 - W, q3 + W];
        for (var z = 0; z < 4; z++) { var nq = nb[z]; if (C[nq] > 0 && Math.abs(P[nq] - P[q3]) < (o.jump == null ? 0.7 : o.jump)) { acc += P[nq]; wn++; } }
        Q[q3] = acc / wn;
      }
      P = Q;
    }
    var img = cx.getImageData(X0, Y0, W, H), d = img.data;
    function dd(a, b) { var v = b - a; return Math.abs(v) > JMP ? null : v; }
    for (var j2 = 0; j2 < H; j2++) for (var i2 = 0; i2 < W; i2++) {
      var q = j2 * W + i2, cq = C[q];
      if (cq <= 0) continue;
      var p = P[q], gx = null, gy = null, t;
      if (i2 > 0 && C[q - 1] > 0) gx = dd(P[q - 1], p);
      if (i2 < W - 1 && C[q + 1] > 0) { t = dd(p, P[q + 1]); if (t !== null && (gx === null || Math.abs(t) < Math.abs(gx))) gx = t; }
      if (j2 > 0 && C[q - W] > 0) gy = dd(P[q - W], p);
      if (j2 < H - 1 && C[q + W] > 0) { t = dd(p, P[q + W]); if (t !== null && (gy === null || Math.abs(t) < Math.abs(gy))) gy = t; }
      var g = Math.hypot(gx || 0, gy || 0) || 1e-4, s = 1 / g;
      /* LOD: where the lines crowd under minGap device px, every second line is
       * dropped (blended over one octave), so a steep face keeps open burin lines */
      var lt = L[q], hw0 = (wMin + (wMax - wMin) * Math.pow(lt, gam)) * S / 2;
      var lvl = s < minGap ? Math.log(minGap / s) / Math.LN2 : 0, nL = Math.floor(lvl), fL = lvl - nL;
      var a = 0;
      for (var e2 = 0; e2 < 2; e2++) {
        var wgt = e2 ? fL : 1 - fL;
        if (wgt <= 0) continue;
        var per = Math.pow(2, nL + e2), pp = p / per, gg = g / per, ss = 1 / gg;
        var fr = pp - Math.floor(pp), dl = Math.min(fr, 1 - fr) / gg;
        var hw = Math.min(hw0, (o.capFrac || 0.3) * ss);
        var ae = hw >= 0.5 ? Math.max(0, Math.min(1, hw - dl + 0.5)) : Math.max(0, 1 - dl) * hw * 2;
        a += wgt * ae;
      }
      var xd = (X0 + i2 + 0.5) / S, yd = (Y0 + j2 + 0.5) / S;
      if (fade) a *= fade(xd, yd);
      if (dim) a *= 1 - keep * dim(xd, yd);
      a *= cq;
      var o4 = q * 4, br = d[o4], bg = d[o4 + 1], bb = d[o4 + 2];
      if (plate) { br += (plate[0] - br) * cq; bg += (plate[1] - bg) * cq; bb += (plate[2] - bb) * cq; }
      var ink = ramp[Math.min(K - 1, Math.round(lt * (K - 1)))];
      d[o4] = br + (ink[0] - br) * a; d[o4 + 1] = bg + (ink[1] - bg) * a; d[o4 + 2] = bb + (ink[2] - bb) * a; d[o4 + 3] = 255;
    }
    cx.putImageData(img, X0, Y0);
    return { w: W, h: H };
  };
  /* a soft reserve: rounded boxes (pad, radius) blurred by `feather`, sampled
   * 0..1 in design px. Boxes are [x, y, w, h] design. */
  RB.softMask = function (boxes, o) {
    o = o || {};
    var pad = o.pad == null ? 14 : o.pad, rad = o.radius == null ? 20 : o.radius, fe = o.feather == null ? 28 : o.feather;
    var a = document.createElement("canvas"); a.width = 1080; a.height = 1350;
    var g = a.getContext("2d"); g.fillStyle = "#fff";
    boxes.forEach(function (b) {
      var p = b[4] == null ? pad : b[4];
      g.beginPath();
      if (g.roundRect) g.roundRect(b[0] - p, b[1] - p, b[2] + 2 * p, b[3] + 2 * p, rad); else g.rect(b[0] - p, b[1] - p, b[2] + 2 * p, b[3] + 2 * p);
      g.fill();
    });
    var c = document.createElement("canvas"); c.width = 1080; c.height = 1350;
    var h = c.getContext("2d"); h.filter = "blur(" + (fe / 2) + "px)"; h.drawImage(a, 0, 0);
    var px = h.getImageData(0, 0, 1080, 1350).data, m = new Float32Array(1080 * 1350);
    for (var i = 0; i < m.length; i++) m[i] = px[i * 4 + 3] / 255;
    return function (x, y) {
      var fx = Math.max(0, Math.min(1078.999, x - 0.5)), fy = Math.max(0, Math.min(1348.999, y - 0.5));
      var i0 = fx | 0, j0 = fy | 0, u = fx - i0, v = fy - j0, k = j0 * 1080 + i0;
      return (m[k] * (1 - u) + m[k + 1] * u) * (1 - v) + (m[k + 1080] * (1 - u) + m[k + 1081] * u) * v;
    };
  };
  /* an engraved VIEW at device rows, with the skyline kept as a float per
   * column so RB.cut can antialias it. Same march as RB.view (left untouched,
   * 01, 03 and 06 use it); rows are o.s per design px. Returns design-px
   * samplers: at(name, x, y) with x interpolated between columns where the
   * ground is continuous, cov(x, y) the skyline coverage, and top[] per column. */
  RB.view2 = function (cam, o) {
    o = o || {};
    var Wc = o.cols || 1080, CX = Wc / 1080, y0 = o.y0 || 0, Hd = o.h || (1350 - y0), s = o.s || 2, H = Hd * s;
    var f = RB.focal(cam), sun = o.sun ? RB.sunDir(o.sun) : null;
    var height = new Float32Array(Wc * H), dist = new Float32Array(Wc * H), lit = new Float32Array(Wc * H), top = new Float32Array(Wc);
    var dN = o.near || 30, dF = o.far || 200000, steps = o.steps || 900, q = Math.log(dF / dN), lx = o.litRelief || 1;
    for (var x = 0; x < Wc; x++) {
      var bo = Math.atan(((x + 0.5) / CX - 540) / f) * R2D, b = cam.brg + bo;
      var ymax = H, tp = Hd + y0, pv = null, cb = Math.cos(bo * D2R);
      /* one ground sample at horizontal distance dd: fill the rows it newly
       * covers, interpolating down to the previous visible sample */
      var put = function (dd) {
        var dc = dd / cb, p = RB.dest(cam.lat, cam.lon, b, dc), h = RB.heightAt(p[1], p[0]);
        var syd = RB.screenY(cam, dd, h), sy = (syd - y0) * s;
        if (sy >= ymax) { pv = null; return; }
        var Lv = 0.5;
        if (sun) {
          var e = Math.max(30, dc * 0.004);
          var pe = RB.dest(p[0], p[1], 90, e), pn = RB.dest(p[0], p[1], 0, e);
          var hx = lx * (RB.heightAt(pe[1], pe[0]) - h) / e, hz = lx * (RB.heightAt(pn[1], pn[0]) - h) / e;
          var nx = -hx, ny = 1, nz = hz, nl = Math.hypot(nx, ny, nz);
          Lv = Math.max(0, (nx * sun[0] + ny * sun[1] + nz * sun[2]) / nl);
        }
        var yA = Math.max(0, Math.floor(sy)), lerpOK = pv && pv.sy - sy < 6 * s;
        for (var yy = yA; yy < ymax; yy++) {
          var k = yy * Wc + x;
          if (lerpOK) {
            var tt = Math.max(0, Math.min(1, (yy + 0.5 - sy) / Math.max(1e-3, pv.sy - sy)));
            height[k] = h + (pv.h - h) * tt; dist[k] = dc + (pv.d - dc) * tt; lit[k] = Lv + (pv.L - Lv) * tt;
          } else { height[k] = h; dist[k] = dc; lit[k] = Lv; }
        }
        pv = { sy: sy, h: h, d: dc, L: Lv };
        ymax = yA; tp = Math.max(y0, syd);
      };
      var dPrev = dN;
      for (var st = 0; st < steps && ymax > 0; st++) {
        var dd = dN * Math.exp(q * st / (steps - 1));
        if (st > 0) {
          /* ADAPTIVE: where one step would paint a run of rows (a face seen from
           * in front), cut the step finer so the face is sampled at about one
           * device row a sample, and only there */
          var hq = RB.heightAt.apply(null, (function () { var pp = RB.dest(cam.lat, cam.lon, b, dd / cb); return [pp[1], pp[0]]; })());
          var syq = (RB.screenY(cam, dd, hq) - y0) * s;
          if (syq < ymax - 1.5) {
            var n = Math.min(96, Math.ceil((ymax - Math.max(0, syq)) / 1.2));
            for (var u = 1; u < n; u++) put(dPrev * Math.pow(dd / dPrev, u / n));
          }
        }
        put(dd);
        dPrev = dd;
      }
      top[x] = tp;
    }
    var A = { height: height, dist: dist, lit: lit };
    function topAt(x) { var fx = Math.max(0, Math.min(Wc - 1.001, x * CX - 0.5)), i = fx | 0, u = fx - i; return top[i] * (1 - u) + top[i + 1] * u; }
    return {
      f: f, y0: y0, h: Hd, top: top, topAt: topAt,
      cov: function (x, y) { return Math.max(0, Math.min(1, ((y + 0.5 / s) - topAt(x)) * s)); },
      at: function (name, x, y) {
        var a = A[name], j = Math.max(0, Math.min(H - 1, Math.floor((y - y0) * s)));
        var fx = Math.max(0, Math.min(Wc - 1.001, x * CX - 0.5)), i = fx | 0, u = fx - i;
        var v0 = a[j * Wc + i], v1 = a[j * Wc + i + 1];
        if (name !== "lit") { var d0 = dist[j * Wc + i], d1 = dist[j * Wc + i + 1]; if (!d0 || !d1 || Math.abs(d0 - d1) > 0.08 * Math.min(d0, d1)) return u < 0.5 ? v0 : v1; }
        return v0 * (1 - u) + v1 * u;
      }
    };
  };

  /* a slide's place labels, declared for geo_check: entries {place, label, at:[x,y]} */
  RB.declareMap = function (spec, places) {
    global.__akMap = { projection: spec, places: places };
  };
  RB.dms = function (lat, lon) {
    function one(v, p, n) { var a = Math.abs(v), d = Math.floor(a), m = Math.round((a - d) * 60); if (m === 60) { d++; m = 0; } return d + "\u00B0" + (m < 10 ? "0" : "") + m + "'" + (v >= 0 ? p : n); }
    return one(lat, "N", "S") + " " + (Math.abs(lon) < 100 ? "0" : "") + one(lon, "E", "W");
  };

  global.RB = RB;
})(typeof window !== "undefined" ? window : globalThis);

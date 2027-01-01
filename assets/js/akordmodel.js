/* akordmodel.js -- THE ORDINANCE BLOCK MODEL (No.149, 2026-12-31). The WORLD only, no slide.
 *
 * One architect's data model of an ordinance on a model-maker's bench: 24 unit comment cubes
 * (23 Chena ice, 1 birch) packed 4 x 3 x 2, a calendar strip of day tiles at a pitch of 1 u
 * running along world +z from the block's front left corner (JANUARY 14TH at the block,
 * DECEMBER 17TH farthest), and the 25th cube, a motif that carries no data.
 *
 * World axes: x east, y up, z north. Footprint x 0 to 4, z 0 to 3, y 0 to 2. The key light
 * comes from azimuth 315 (north west, so from -x +z) at elevation 58.
 *
 * Each slide owns its camera, its composition and its type; this file holds the world, the
 * palette, the two parallel projectors the Canvas frames share with the GPU frames, the birch
 * bark, the GPU scene builder and the fixtures (wordmark, Polaris, counter, coordinates, site).
 * Gold lives only in the Polaris, in DOM SVG, so no grade ever touches it.
 *
 *   <script src="@@ASSETS@@/js/akordmodel.js"></script>
 *   const W = AKORD;  W.cubes(); W.tiles(); W.dimetric(s, ox, oy, yaw); W.cabinet(s, ox, oy);
 *   W.buildGL(THREE, AKT, R, {pool: [x, z], fogDensity}) in a module script.
 */
(function (global) {
  "use strict";
  var W = {};

  W.PAL = {
    ground: "#0B1722", elev1: "#132433", elev2: "#1C2E3E", pool: "#22364A", haze: "#7D97A6",
    snow: "#F4F8FF", body: "#C9D4DA", sec: "#9FB0BB",
    ice: "#8ED8E8", iceLit: "#BFEAF2", iceLee: "#4F8FA0",
    birch: "#E3CFAE", birchLit: "#F0E2C8", birchLee: "#A8926E", lenticel: "#3A2F26",
    spruce: "#2F5E55", tile: "#22364A", red: "#F0563A", fixture: "#46545F",
    hatch: "#06101A", gold: "#FFC72C"
  };
  W.SEEDS = { birch: 14901, hachure: 14903, grain: 14909 };

  /* ---- the world -------------------------------------------------------- */
  W.EDGE = 0.96;            // cube edge 1 u, gap 0.04 u
  W.BEVEL = 0.05;
  W.BLOCK = { nx: 4, nz: 3, ny: 2 };
  W.BIRCH = { x: 3, z: 2, y: 1 };   // the top front right corner

  /* the 24 cubes, index order x, z, y; centre in world units */
  W.cubes = function () {
    var out = [];
    for (var y = 0; y < 2; y++) for (var z = 0; z < 3; z++) for (var x = 0; x < 4; x++) {
      out.push({ ix: x, iy: y, iz: z, c: [x + 0.5, y + 0.5, z + 0.5],
                 birch: x === W.BIRCH.x && z === W.BIRCH.z && y === W.BIRCH.y });
    }
    return out;
  };

  /* the calendar strip: 29 tiles, i = 0 is JANUARY 14TH (at the block), i = 28 DECEMBER 17TH */
  var MONTH = ["DECEMBER", "JANUARY"];
  function ord(n) {
    var s = (n % 100 >= 11 && n % 100 <= 13) ? "TH" : ({ 1: "ST", 2: "ND", 3: "RD" }[n % 10] || "TH");
    return n + s;
  }
  W.TILE = { w: 0.9, h: 0.12, station: 0.3, hearing: 0.6, x: 0.5, z0: 3.55, pitch: 1 };
  W.tiles = function (z0) {
    var out = [], Z0 = z0 != null ? z0 : W.TILE.z0;
    for (var i = 0; i < 29; i++) {
      var day = 14 - i, m = 1;             // January 14th minus i days
      if (day < 1) { day += 31; m = 0; }
      var kind = i === 0 ? "hearing" : (i === 7 || i === 14 || i === 28) ? "station" : "day";
      var h = kind === "hearing" ? W.TILE.hearing : kind === "station" ? W.TILE.station : W.TILE.h;
      out.push({ i: i, label: MONTH[m] + " " + ord(day), month: m, day: day, kind: kind, h: h,
                 c: [W.TILE.x, h / 2, Z0 + i * W.TILE.pitch] });
    }
    return out;
  };
  W.STATIONS = { 0: "PUBLIC HEARING", 7: "COMMITTEE", 14: "PACKET POSTED", 28: "INTRODUCED" };

  /* the 25th cube's twelve edges about a centre, edge s */
  W.cubeEdges = function (c, s) {
    var h = s / 2, v = [];
    for (var k = 0; k < 8; k++) v.push([c[0] + (k & 1 ? h : -h), c[1] + (k & 2 ? h : -h), c[2] + (k & 4 ? h : -h)]);
    var e = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
    return e.map(function (p) { return [v[p[0]], v[p[1]]]; });
  };

  /* ---- the key light ------------------------------------------------------ */
  var AZ = 315 * Math.PI / 180, EL = 58 * Math.PI / 180;
  /* azimuth from north (+z) toward east (+x): 315 is north west, -x +z */
  W.KEY = [Math.sin(AZ) * Math.cos(EL), Math.sin(EL), Math.cos(AZ) * Math.cos(EL)];

  /* ---- parallel projectors --------------------------------------------------
   * DIMETRIC, the GPU frames' own camera (yaw 45, pitch 26.565) written for Canvas so the
   * Canvas and GPU frames show the same world: screen x = (x cos yaw - z sin yaw), screen y =
   * (x sin yaw + z cos yaw) sin pitch - y cos pitch, times s px per u, about (ox, oy).
   * Yaw 45 puts +z toward the lower left. It agrees with the storyboard's bbox arithmetic
   * ((4 + 3) cos 45 = 4.95 u wide). Returns fn(x, y, z) -> [sx, sy] with .depth(x, y, z). */
  var PITCH = Math.atan(0.5);   // 26.565 degrees
  W.dimetric = function (s, ox, oy, yawDeg, pitchDeg) {
    var yw = (yawDeg == null ? 45 : yawDeg) * Math.PI / 180;
    var pt = pitchDeg == null ? PITCH : pitchDeg * Math.PI / 180;
    var cy = Math.cos(yw), sy = Math.sin(yw), sp = Math.sin(pt), cp = Math.cos(pt);
    var f = function (x, y, z) {
      return [ox + (x * cy - z * sy) * s, oy + ((x * sy + z * cy) * sp - y * cp) * s];
    };
    f.depth = function (x, y, z) { return (x * sy + z * cy) * cp + y * sp; };   // larger is nearer
    f.s = s;
    return f;
  };
  /* CABINET OBLIQUE: depth at 45 degrees, half scale. x right, y up, z back. */
  W.cabinet = function (s, ox, oy) {
    var k = 0.5 * Math.SQRT1_2;
    var f = function (x, y, z) { return [ox + (x + z * k) * s, oy - (y + z * k) * s]; };
    f.s = s;
    return f;
  };

  /* ---- the same projectors as GPU cameras (round 2, ONE WORLD) ----------------------------
   * orthoCam: an OrthographicCamera that draws world point `tgt` at screen `at` with `px` design
   * px per u, at the yaw and pitch W.dimetric uses, so a Canvas overlay drawn through
   * W.dimetric(px, at[0], at[1], yaw, pitch) about tgt lands on the GPU pixels. */
  W.orthoCam = function (THREE, o) {
    var px = o.px, at = o.at, tgt = o.tgt || [0, 0, 0];
    var yw = (o.yaw == null ? 45 : o.yaw) * Math.PI / 180, pt = o.pitch == null ? PITCH : o.pitch * Math.PI / 180;
    var hw = 540 / px, hh = 675 / px, dx = (at[0] - 540) / px, dy = (at[1] - 675) / px, D = o.dist || 40;
    var cam = new THREE.OrthographicCamera(-hw - dx, hw - dx, hh + dy, -hh + dy, 0.1, D * 2 + 40);
    cam.position.set(tgt[0] + Math.sin(yw) * Math.cos(pt) * D, tgt[1] + Math.sin(pt) * D, tgt[2] + Math.cos(yw) * Math.cos(pt) * D);
    cam.lookAt(tgt[0], tgt[1], tgt[2]); cam.updateProjectionMatrix();
    return cam;
  };
  /* cabinetCam: W.cabinet(s, ox, oy) as a GPU camera. THREE world z points toward the viewer,
   * so a cabinet depth c (back) is z = -c; x right, y up. A shear projection, no perspective. */
  W.cabinetCam = function (THREE, s, ox, oy) {
    var k = 0.5 * Math.SQRT1_2, Dd = 240, cam = new THREE.OrthographicCamera(-1, 1, 1, -1, -240, 240);
    cam.position.set(0, 0, 0); cam.updateMatrixWorld(true);
    var m = new THREE.Matrix4();
    m.set(2 * s / 1080, 0, -2 * s * k / 1080, 2 * ox / 1080 - 1,
          0, 2 * s / 1350, -2 * s * k / 1350, 1 - 2 * oy / 1350,
          -k / Dd, -k / Dd, -1 / Dd, 0,
          0, 0, 0, 1);
    cam.projectionMatrix.copy(m); cam.projectionMatrixInverse.copy(m).invert();
    cam.updateProjectionMatrix = function () {};   /* the shear is the projection: never rebuilt */
    return cam;
  };
  /* a painted Canvas room as the GPU frame's background, so the art behind the model stays the
   * slide's own drawing and the model lands on it with real shadows */
  W.roomBackground = function (THREE, R, canvas) {
    var t = new THREE.CanvasTexture(canvas); t.colorSpace = THREE.SRGBColorSpace;
    R.scene.background = t; return t;
  };

  /* ---- birch bark (seed 14901) ------------------------------------------ */
  W.birchCanvas = function (size, seed, n) {
    var c = document.createElement("canvas"); c.width = c.height = size;
    var g = c.getContext("2d"), rnd = AK.rng(seed || W.SEEDS.birch);
    g.fillStyle = W.PAL.birch; g.fillRect(0, 0, size, size);
    /* a faint warm fibre, full-width horizontal bands (the bark's rings run around the trunk) */
    for (var y = 0; y < size; y += 3) {
      g.globalAlpha = 0.035 + 0.035 * rnd();
      g.fillStyle = rnd() < 0.5 ? "#F6EBD6" : "#D2BE9C";
      g.fillRect(0, y, size, 2);
    }
    /* the lenticels: short horizontal dashes, 2 to 9 px at 512, in loose rows, never a stroke
     * longer than 9 px and never vertical */
    var k = size / 512;
    for (var i = 0; i < (n || 38); i++) {
      var x = 24 * k + rnd() * (size - 48 * k), yy = 24 * k + rnd() * (size - 48 * k);
      var L = (2 + rnd() * 7) * k * 2, T = (0.9 + rnd() * 0.6) * k * 1.5;
      g.globalAlpha = 0.55 + 0.35 * rnd(); g.fillStyle = W.PAL.lenticel;
      g.beginPath(); g.ellipse(x, yy, L, T, 0, 0, Math.PI * 2); g.fill();
      /* the paler lip under each lenticel */
      g.globalAlpha = 0.25; g.fillStyle = "#FBF3E4";
      g.beginPath(); g.ellipse(x, yy + T * 1.6, L * 0.9, T * 0.6, 0, 0, Math.PI * 2); g.fill();
    }
    g.globalAlpha = 1;
    return c;
  };

  /* box-projected UVs: each vertex takes the two coordinates across its dominant normal, so a
   * map sits square on every face of a cube (ExtrudeGeometry's own UVs stretch the side faces) */
  W.boxUV = function (THREE, geo, edge) {
    var pos = geo.attributes.position, nor = geo.attributes.normal, uv = new Float32Array(pos.count * 2);
    for (var i = 0; i < pos.count; i++) {
      var x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
      var ax = Math.abs(nor.getX(i)), ay = Math.abs(nor.getY(i)), az = Math.abs(nor.getZ(i)), u, v;
      if (ay >= ax && ay >= az) { u = x; v = z; } else if (ax >= az) { u = z; v = y; } else { u = x; v = y; }
      uv[i * 2] = u / edge + 0.5; uv[i * 2 + 1] = v / edge + 0.5;
    }
    geo.setAttribute("uv", new THREE.BufferAttribute(uv, 2));
    return geo;
  };

  /* ---- the GPU scene -----------------------------------------------------
   * Adds the bench (the lit pool baked into its map), the 24 cubes and the 29 tiles. Returns
   * {bench, block, cubes, tiles, hearing, birch}. The slide sets the camera, the light and the
   * fog, and draws the 25th cube itself. o.pool = [x, z] the pool centre in world units,
   * o.poolR its radius in u. */
  W.buildGL = function (THREE, AKT, R, o) {
    o = o || {};
    var C = function (h) { return new THREE.Color(h); };
    /* bench, 60 x 60 u, map 2048 px: graphite with the pool baked in */
    var N = 2048, S = 60, bench;
    if (o.bench === "shadow") {
      /* a shadow catcher over the slide's painted room: only the casts print */
      bench = new THREE.Mesh(new THREE.PlaneGeometry(S * 2, S * 2),
        new THREE.ShadowMaterial({ color: 0x030A12, opacity: o.shadowOpacity != null ? o.shadowOpacity : 0.6 }));
      bench.rotation.x = -Math.PI / 2; bench.receiveShadow = true; R.scene.add(bench);
    } else {
    var bc = document.createElement("canvas"); bc.width = bc.height = N;
    var g = bc.getContext("2d");
    g.fillStyle = o.benchEdge || "#101D29"; g.fillRect(0, 0, N, N);
    var pu = o.pool || [2, 1.5], pr = o.poolR || 7;
    var px = (pu[0] + S / 2) / S * N, pz = (pu[1] + S / 2) / S * N, rr = pr / S * N;
    var rad = g.createRadialGradient(px, pz, 0, px, pz, rr);
    rad.addColorStop(0, o.poolCore || "#3A5268"); rad.addColorStop(0.45, o.poolMid || "#2A4055");
    rad.addColorStop(1, "rgba(16,29,41,0)");
    g.fillStyle = rad; g.fillRect(0, 0, N, N);
    /* a fine matte tooth so the bench is a surface, not a fill */
    var rnd = AK.rng(o.seed || 14909);
    var img = g.getImageData(0, 0, N, N), d = img.data;
    for (var q = 0; q < d.length; q += 4) { var t = (rnd() - 0.5) * 7; d[q] += t; d[q + 1] += t; d[q + 2] += t; }
    g.putImageData(img, 0, 0);
    var tex = new THREE.CanvasTexture(bc); tex.colorSpace = THREE.SRGBColorSpace;
    bench = new THREE.Mesh(new THREE.PlaneGeometry(S, S),
      new THREE.MeshStandardMaterial({ map: tex, roughness: 0.9, metalness: 0 }));
    bench.rotation.x = -Math.PI / 2; bench.receiveShadow = true; R.scene.add(bench);
    }

    /* the rounded cube: a rounded square extruded with a bevel, edge 0.96, radius 0.05 */
    function cubeGeo(edge, r) {
      var a = edge / 2 - r, s = new THREE.Shape(), rr2 = r * 0.6;
      s.moveTo(-a + rr2, -a); s.lineTo(a - rr2, -a); s.quadraticCurveTo(a, -a, a, -a + rr2);
      s.lineTo(a, a - rr2); s.quadraticCurveTo(a, a, a - rr2, a); s.lineTo(-a + rr2, a);
      s.quadraticCurveTo(-a, a, -a, a - rr2); s.lineTo(-a, -a + rr2); s.quadraticCurveTo(-a, -a, -a + rr2, -a);
      var geo = new THREE.ExtrudeGeometry(s, { depth: edge - 2 * r, bevelEnabled: true, bevelThickness: r,
        bevelSize: r, bevelSegments: 4, curveSegments: 4 });
      geo.translate(0, 0, -(edge - 2 * r) / 2);
      geo.computeVertexNormals();
      AKT.creaseNormals(geo, 40);
      return geo;
    }
    var geo = cubeGeo(W.EDGE, W.BEVEL);
    var ice = new THREE.MeshStandardMaterial({ color: C(W.PAL.ice), roughness: 0.55, metalness: 0 });
    var bt = new THREE.CanvasTexture(W.birchCanvas(512, W.SEEDS.birch, 38)); bt.colorSpace = THREE.SRGBColorSpace;
    bt.anisotropy = R.renderer && R.renderer.capabilities ? R.renderer.capabilities.getMaxAnisotropy() : 8;
    /* warm multiplier so tone mapping keeps #E3CFAE warm instead of greying it to concrete */
    var birch = new THREE.MeshStandardMaterial({ color: new THREE.Color(1.2, 1.06, 0.86), map: bt, roughness: 0.7, metalness: 0,
      emissive: new THREE.Color(0.05, 0.037, 0.024), emissiveMap: bt });   /* round 2: low enough that the lee face reads as lee, still wood */
    var bgeo = W.boxUV(THREE, cubeGeo(W.EDGE, W.BEVEL), W.EDGE);
    var block = new THREE.Group(), cubes = [], birchMesh = null;
    W.cubes().forEach(function (k) {
      var m = new THREE.Mesh(k.birch ? bgeo : geo, k.birch ? birch : ice);
      m.position.set(k.c[0], k.c[1], k.c[2]); block.add(m); cubes.push(m);
      if (k.birch) birchMesh = m;
    });
    AKT.add(R, block);

    /* the strip */
    /* tiles are clay, a shade lighter than the pool, with a bevel on every edge so the key
     * draws a lit top arris and the lee faces separate from the tops */
    var tileM = {
      day: new THREE.MeshStandardMaterial({ color: C(o.tileDay || "#4C6884"), roughness: 0.7, metalness: 0 }),
      station: new THREE.MeshStandardMaterial({ color: C(o.tileStation || "#3F7A6C"), roughness: 0.7, metalness: 0 }),
      hearing: new THREE.MeshStandardMaterial({ color: C(o.tileHearing || W.PAL.snow), roughness: 0.7, metalness: 0 })
    };
    function tileGeo(w, d, h) {
      var r = Math.min(0.035, h * 0.3), a = w / 2 - r, b = d / 2 - r, sh = new THREE.Shape();
      sh.moveTo(-a, -b); sh.lineTo(a, -b); sh.lineTo(a, b); sh.lineTo(-a, b); sh.lineTo(-a, -b);
      var gg = new THREE.ExtrudeGeometry(sh, { depth: Math.max(0.001, h - 2 * r), bevelEnabled: true, bevelThickness: r,
        bevelSize: r, bevelSegments: 3, curveSegments: 1 });
      gg.translate(0, 0, -(h - 2 * r) / 2); gg.rotateX(-Math.PI / 2); gg.computeVertexNormals();
      AKT.creaseNormals(gg, 40);
      return gg;
    }
    var tgeo = {};
    var strip = new THREE.Group(), tiles = [], hearing = null;
    W.tiles(o.stripZ0).forEach(function (t) {
      /* o.tileDims(t) -> [x width, z depth, height] lets a frame stretch the tile to its layout */
      var dm = o.tileDims ? o.tileDims(t) : [W.TILE.w, W.TILE.w, t.h];
      var gk = dm.map(function (v) { return v.toFixed(3); }).join("x");
      tgeo[gk] = tgeo[gk] || tileGeo(dm[0], dm[1], dm[2]);
      var m = new THREE.Mesh(tgeo[gk], tileM[t.kind]);
      m.position.set(t.c[0], dm[2] / 2, t.c[2]); m.userData.tile = t; m.userData.h = dm[2]; strip.add(m); tiles.push(m);
      if (t.kind === "hearing") hearing = m;
    });
    AKT.add(R, strip);
    return { bench: bench, block: block, cubes: cubes, tiles: tiles, hearing: hearing, birch: birchMesh,
             strip: strip, cubeGeo: cubeGeo };
  };

  /* the key as a DirectionalLight aimed at `at`, with a shadow camera covering `span` u */
  W.keyLight = function (THREE, R, at, o) {
    o = o || {};
    var L = new THREE.DirectionalLight(0xEEF3F7, o.intensity != null ? o.intensity : 2.4);
    var d = o.dist || 30;
    var K = o.dir || W.KEY;   /* a frame whose north is not +z passes the key in its own axes */
    L.position.set(at[0] + K[0] * d, at[1] + K[1] * d, at[2] + K[2] * d);
    L.target.position.set(at[0], at[1], at[2]);
    L.castShadow = true; L.shadow.mapSize.set(2048, 2048);
    var sp = o.span || 12, sc = L.shadow.camera;
    sc.left = -sp; sc.right = sp; sc.top = sp; sc.bottom = -sp; sc.near = 1; sc.far = d * 2 + 20;
    L.shadow.normalBias = 0.02; L.shadow.bias = -0.0004;
    if (R.softShadows) { L.shadow.radius = R.softShadows.radius; L.shadow.blurSamples = R.softShadows.blurSamples; }
    R.scene.add(L); R.scene.add(L.target);
    var H = new THREE.HemisphereLight(0x7D97A6, 0x0B1722, o.fill != null ? o.fill : 0.55);
    R.scene.add(H);
    return { key: L, fill: H };
  };

  /* ---- the designed Canvas fallback for the GPU frames (webglOK() false) ----
   * The same world through W.dimetric: a lit pool, the tiles and the 24 cubes with three-face
   * light (lit top, key-side face, lee face), painted far to near. Not a crash, a drawing. */
  W.paint2D = function (ctx, P, o) {
    o = o || {};
    var pc = P(2, 0, 1.5), R0 = P.s * 5;
    ctx.save(); ctx.translate(pc[0], pc[1]); ctx.scale(1, 0.55);
    var g = ctx.createRadialGradient(0, 0, 0, 0, 0, R0);
    g.addColorStop(0, "#2C4458"); g.addColorStop(0.5, "#1E3244"); g.addColorStop(1, "rgba(11,23,34,0)");
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, R0, 0, Math.PI * 2); ctx.fill(); ctx.restore();
    var items = [];
    W.tiles().forEach(function (t) { items.push({ c: t.c, s: [W.TILE.w, t.h, W.TILE.w], f: t.kind === "hearing" ? [W.PAL.snow, "#D9E2EA", "#9FAEBB"] : t.kind === "station" ? ["#46806F", W.PAL.spruce, "#1C3A33"] : ["#2E4760", W.PAL.tile, "#15273A"] }); });
    W.cubes().forEach(function (k) {
      if (o.skipBlock) return;
      items.push({ c: k.c, s: [W.EDGE, W.EDGE, W.EDGE], f: k.birch ? [W.PAL.birchLit, W.PAL.birch, W.PAL.birchLee] : [W.PAL.iceLit, W.PAL.ice, W.PAL.iceLee] });
    });
    items.sort(function (a, b) { return P.depth(a.c[0], a.c[1], a.c[2]) - P.depth(b.c[0], b.c[1], b.c[2]); });
    items.forEach(function (it) {
      var c = it.c, h = [it.s[0] / 2, it.s[1] / 2, it.s[2] / 2];
      function v(sx, sy, sz) { return P(c[0] + sx * h[0], c[1] + sy * h[1], c[2] + sz * h[2]); }
      function face(pts, col) { ctx.beginPath(); pts.forEach(function (p, i) { if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); }); ctx.closePath(); ctx.fillStyle = col; ctx.fill(); }
      var yawSign = o.yaw != null && o.yaw < 0 ? -1 : 1;
      face([v(-1, 1, -1), v(1, 1, -1), v(1, 1, 1), v(-1, 1, 1)], it.f[0]);
      face([v(-1, -1, 1), v(1, -1, 1), v(1, 1, 1), v(-1, 1, 1)], yawSign > 0 ? it.f[1] : it.f[2]);
      face(yawSign > 0 ? [v(1, -1, -1), v(1, -1, 1), v(1, 1, 1), v(1, 1, -1)] : [v(-1, -1, -1), v(-1, -1, 1), v(-1, 1, 1), v(-1, 1, -1)], yawSign > 0 ? it.f[2] : it.f[1]);
    });
  };

  /* ---- fixtures -------------------------------------------------------- */
  var NS = "http://www.w3.org/2000/svg";
  W.polaris = function (x, y, s) {
    var svg = document.createElementNS(NS, "svg");
    svg.setAttribute("width", s); svg.setAttribute("height", s);
    svg.setAttribute("viewBox", "-50 -50 100 100");
    svg.setAttribute("style", "position:absolute;left:" + (x - s / 2) + "px;top:" + (y - s / 2) +
      "px;z-index:9;overflow:visible;");
    svg.setAttribute("data-decorative", "");
    var p = document.createElementNS(NS, "path");
    p.setAttribute("d", "M0,-50 C4,-14 14,-4 50,0 C14,4 4,14 0,50 C-4,14 -14,4 -50,0 C-14,-4 -4,-14 0,-50 Z");
    p.setAttribute("fill", W.PAL.gold);
    svg.appendChild(p); document.body.appendChild(svg);
    return svg;
  };
  /* wordmark and counter on baseline 84, site and coordinates on baseline 1310 */
  W.fixtures = function (n, o) {
    o = o || {};
    var css = "position:absolute;z-index:9;font-family:'JetBrains Mono',monospace;white-space:nowrap;";
    function add(txt, style, cls) {
      var d = document.createElement("div");
      d.setAttribute("style", css + style); d.textContent = txt; d.setAttribute("data-decorative", "");
      if (cls) d.className = cls;
      document.body.appendChild(d); return d;
    }
    if (o.wordmark !== false) {
      W.polaris(107, 77, 20);
      add("ALASKA.AI", "left:124px;top:66px;font-weight:500;font-size:22px;line-height:22px;letter-spacing:0.08em;color:" + W.PAL.snow + ";");
    }
    add((n < 10 ? "0" : "") + n + " / 08", "right:96px;top:66px;font-weight:500;font-size:22px;line-height:22px;letter-spacing:0.08em;color:" + W.PAL.sec + ";font-variant-numeric:tabular-nums;");
    add("alaskaaihq.com", "left:96px;top:1294px;font-weight:400;font-size:20px;line-height:20px;letter-spacing:0.04em;color:" + W.PAL.fixture + ";");
    if (o.coords !== false)
      add(o.coords || "64\u00b050'N 147\u00b043'W", "right:96px;top:1294px;font-weight:400;font-size:20px;line-height:20px;letter-spacing:0.04em;color:" + W.PAL.fixture + ";");
  };
  /* grain as a DOM tile above the art, below the type */
  W.grain = function (opacity, seed) {
    var d = document.createElement("div");
    d.setAttribute("style", "position:absolute;inset:0;z-index:4;pointer-events:none;mix-blend-mode:overlay;opacity:" + (opacity || 0.08));
    document.body.appendChild(d);
    AK.grainOn(d, { size: 280, strength: 44, seed: seed || W.SEEDS.grain });
    return d;
  };

  /* seeded hachure of a convex or concave polygon: parallel strokes at `deg`, pitch(x,y) px,
   * jittered, broken at intervals. ctx is already scaled to design px. */
  W.hachure = function (ctx, poly, o) {
    var rnd = AK.rng(o.seed || W.SEEDS.hachure), ang = (o.deg || -41) * Math.PI / 180;
    var ux = Math.cos(ang), uy = Math.sin(ang), nx = -uy, ny = ux;
    var xs = poly.map(function (p) { return p[0]; }), ys = poly.map(function (p) { return p[1]; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
    var cxm = (x0 + x1) / 2, cym = (y0 + y1) / 2, R = Math.hypot(x1 - x0, y1 - y0) / 2 + 4;
    ctx.save(); ctx.beginPath();
    poly.forEach(function (p, i) { if (i) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]); });
    ctx.closePath(); ctx.clip();
    ctx.strokeStyle = o.color; ctx.lineWidth = o.width || 1.2; ctx.globalAlpha = o.alpha != null ? o.alpha : 1;
    ctx.lineCap = "butt";
    var t = -R;
    while (t < R) {
      var bx = cxm + nx * t, by = cym + ny * t;
      var pitch = o.pitch ? o.pitch(bx, by) : 6;
      var s = -R;
      ctx.beginPath();
      while (s < R) {
        var seg = (o.breakMin || 60) + rnd() * ((o.breakMax || 140) - (o.breakMin || 60));
        var j = (rnd() - 0.5) * 2 * (o.jitter || 0.4);
        var ax = bx + ux * s + nx * j, ay = by + uy * s + ny * j, e = Math.min(R, s + seg);
        var j2 = (rnd() - 0.5) * 2 * (o.jitter || 0.4);
        ctx.moveTo(ax, ay); ctx.lineTo(bx + ux * e + nx * j2, by + uy * e + ny * j2);
        s = e + (o.gap || 3);
      }
      ctx.stroke();
      t += pitch;
    }
    ctx.restore();
  };

  global.AKORD = W;
})(window);

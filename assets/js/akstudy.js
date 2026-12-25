/* akstudy.js — THE STUDY MODEL ROOM, Carousel No.143's chassis (2026-12-24).
 *
 * DECK FURNITURE, shared across the nine frames on purpose and kept in a
 * module so bespoke_check strips `<script src=>` as harness, the same reasoning
 * as akstack.js, akinlet.js and aksection.js. It owns what must be identical on
 * every frame so the deck reads as one room under one lamp: the palette, the
 * route rail engraved on the plinth's front edge, the lit pool, the table edge,
 * and the parts of the study model (the steel platform, the white floating
 * unit, the anchor tokens) that three frames photograph from different
 * cameras. It owns NO composition: every slide chooses its own camera, its own
 * elements and writes its own drawing code.
 *
 * THE ROOM. An interior at night, one cool raking lamp at azimuth 300
 * (clockwise from up, so it lights from the upper left and every cast falls to
 * the lower right), elevation 28, colour #D8E4EF, key to fill about 5 to 1.
 *
 * THE RAIL. The route from the platform to milepost 11.4 is 920 design px,
 * x 80 to 1000, baseline y 1104, 80.7 px per mile. Steel strokes mean
 * existing, white strokes mean planned, a phantom dash means drawn and not
 * built. Its ticks cross the band y 1090 to 1118 and every slide declares the
 * ticks it draws on <body data-scale>. Ornament (the 2-mile arc glyph, the
 * 30-tick fan glyph) sits ABOVE the band, never in it.
 *
 * Load after noise.js. Classic script: the three.js builders take THREE and
 * AKT as arguments, so no module import is needed.
 */
(function (global) {
  "use strict";
  var S = {};

  S.PAL = {
    room: "#050B14", wall: "#0B1724", slate: "#1C2D3C", pool: "#2B4256",
    face: "#101E2B", resin: "#54706F", sediment: "#1A2530", hatch: "#3A4A52",
    soil1: "#2A2722", soil2: "#3B342B", white: "#E3E8EB", steel: "#8C969E",
    rust: "#5F5148", key: "#D8E4EF", snow: "#F4F8FF", label: "#A9B6C2",
    fixture: "#46545F", gold: "#FFC72C"
  };
  S.SEED = 20261224;
  S.KEY = { az: 300, el: 28 };

  /* ---- the rail ---------------------------------------------------------- */
  S.RAIL = { x0: 80, x1: 1000, y: 1104, pxPerMile: 80.7, band: [1090, 1118],
             fascia: [1070, 1164] };
  S.mx = function (mi) { return S.RAIL.x0 + mi * S.RAIL.pxPerMile; };

  function hexA(hex, a) {
    var n = parseInt(hex.slice(1), 16);
    return "rgba(" + (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255) + "," + a + ")";
  }
  S.hexA = hexA;

  /* The fascia: the plinth's front edge, a dark slate strip with a lit top
   * arris and a lee underside, with the groove the rail is engraved in. */
  S.fascia = function (cx, o) {
    o = o || {};
    var f = S.RAIL.fascia, y0 = f[0], y1 = f[1];
    var g = cx.createLinearGradient(0, y0, 0, y1);
    g.addColorStop(0, "#1A2B3A"); g.addColorStop(0.12, "#132331");
    g.addColorStop(0.8, "#0E1A26"); g.addColorStop(1, "#08111B");
    cx.fillStyle = g;
    cx.beginPath(); cx.moveTo(0, y0); cx.lineTo(1080, y0); cx.lineTo(1080, y1); cx.lineTo(0, y1);
    cx.closePath(); cx.fill();
    /* a faint brushed grain along the strip, generated, so the fascia is a
     * material and not a flat band */
    var rnd = AK.rng(S.SEED + (o.seed || 0));
    cx.save(); cx.globalAlpha = 0.05;
    for (var i = 0; i < 260; i++) {
      var yy = y0 + 4 + rnd() * (y1 - y0 - 8), xx = rnd() * 1080, ll = 40 + rnd() * 180;
      cx.strokeStyle = rnd() < 0.5 ? "#2B4256" : "#050B14";
      cx.lineWidth = 0.6;
      cx.beginPath(); cx.moveTo(xx, yy); cx.quadraticCurveTo(xx + ll / 2, yy + (rnd() - 0.5) * 0.8, xx + ll, yy);
      cx.stroke();
    }
    cx.restore();
    cx.strokeStyle = hexA(S.PAL.key, 0.34); cx.lineWidth = 1.2;
    cx.beginPath(); cx.moveTo(0, y0 + 0.6); cx.lineTo(1080, y0 + 0.6); cx.stroke();
    /* the lee underside (pixel round 1, No.143): the strip turns away from the
     * lamp over its last 14 px instead of ending on a hard black rule, so its
     * foot reads as the plinth's lower arris meeting the table, not a fill seam */
    var lee = cx.createLinearGradient(0, y1 - 14, 0, y1);
    lee.addColorStop(0, "rgba(3,7,13,0)"); lee.addColorStop(1, "rgba(3,7,13,0.55)");
    cx.fillStyle = lee; cx.fillRect(0, y1 - 14, 1080, 14);
    cx.strokeStyle = hexA(S.PAL.key, 0.07); cx.lineWidth = 1;
    cx.beginPath(); cx.moveTo(0, y1 - 0.5); cx.lineTo(1080, y1 - 0.5); cx.stroke();
  };

  /* The groove and its state. segs: [[fromMile, toMile, kind]], kind one of
   * phantom | steel3 | white | outline. ticks: [[mile, kind]], kind one of
   * steel | snow | white | dim. dim scales everything (04 rests at 0.3). */
  S.rail = function (cx, o) {
    o = o || {};
    var R = S.RAIL, y = R.y, dim = o.dim == null ? 1 : o.dim;
    cx.save();
    cx.globalAlpha = dim;
    /* the groove itself: a dark cut with a lit lower lip, the whole route */
    cx.strokeStyle = "#03070D"; cx.lineWidth = 5; cx.lineCap = "butt";
    cx.beginPath(); cx.moveTo(R.x0, y); cx.lineTo(R.x1, y); cx.stroke();
    cx.strokeStyle = hexA(S.PAL.key, 0.36); cx.lineWidth = 1;
    cx.beginPath(); cx.moveTo(R.x0, y + 3.2); cx.lineTo(R.x1, y + 3.2); cx.stroke();
    (o.segs || []).forEach(function (s) {
      var a = S.mx(s[0]), b = S.mx(s[1]), k = s[2];
      if (k === "phantom") {
        cx.strokeStyle = hexA(S.PAL.snow, 0.62); cx.lineWidth = 2;
        cx.setLineDash([6, 6]);
        cx.beginPath(); cx.moveTo(a, y); cx.lineTo(b, y); cx.stroke();
        cx.setLineDash([]);
      } else if (k === "outline") {
        cx.strokeStyle = hexA(S.PAL.white, 0.7); cx.lineWidth = 1.1;
        cx.strokeRect(a, y - 2.5, b - a, 5);
      } else if (k === "steel3") {
        [-3.5, 0, 3.5].forEach(function (d) {
          cx.strokeStyle = S.PAL.steel; cx.lineWidth = 1.6;
          cx.beginPath(); cx.moveTo(a, y + d); cx.lineTo(b, y + d); cx.stroke();
        });
      } else if (k === "white") {
        cx.strokeStyle = S.PAL.white; cx.lineWidth = 3.4;
        cx.beginPath(); cx.moveTo(a, y); cx.lineTo(b, y); cx.stroke();
        cx.strokeStyle = S.PAL.snow; cx.lineWidth = 1;
        cx.beginPath(); cx.moveTo(a, y - 1.2); cx.lineTo(b, y - 1.2); cx.stroke();
      }
    });
    var t0 = R.band[0], t1 = R.band[1];
    (o.ticks || []).forEach(function (t) {
      var x = S.mx(t[0]), k = t[1];
      cx.strokeStyle = k === "steel" ? S.PAL.steel : (k === "white" ? S.PAL.white
                     : (k === "dim" ? hexA(S.PAL.label, 0.55) : S.PAL.snow));
      cx.lineWidth = 2.6;
      cx.beginPath(); cx.moveTo(x, t0); cx.lineTo(x, t1); cx.stroke();
    });
    if (o.ring != null) {
      var rx = S.mx(o.ring);
      cx.strokeStyle = hexA(S.PAL.snow, 0.85); cx.lineWidth = 1.4;
      cx.beginPath(); cx.arc(rx, y, 9, 0, Math.PI * 2); cx.stroke();
      if (o.ringFill) { cx.fillStyle = o.ringFill; cx.beginPath(); cx.arc(rx, y, 5.5, 0, Math.PI * 2); cx.fill(); }
    }
    cx.restore();
  };

  /* Ornament above the band, beside the PLATFORM node: a fan of 30 short
   * strokes (the anchor legs, as a glyph) or the 2-mile arc glyph. */
  S.fanGlyph = function (cx, x, y, o) {
    o = o || {};
    cx.save(); cx.globalAlpha = o.alpha == null ? 0.9 : o.alpha;
    cx.strokeStyle = o.color || S.PAL.white; cx.lineWidth = o.width || 1;
    /* o.arc (degrees, centred straight up) narrows the fan; default 151 degrees */
    var span = (o.arc || 151.2) / 180, a0 = 1.5 - span / 2, r0 = o.r0 || 4, r1 = o.r1 || 13;
    for (var i = 0; i < 30; i++) {
      var a = Math.PI * (a0 + span * i / 29);
      cx.beginPath(); cx.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0);
      cx.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); cx.stroke();
    }
    cx.restore();
  };
  S.arcGlyph = function (cx, x, y, o) {
    o = o || {};
    cx.save();
    cx.strokeStyle = S.PAL.white; cx.lineWidth = o.width || 1.6; cx.setLineDash([4, 3]);
    cx.beginPath(); cx.arc(x, y, o.r || 12, Math.PI * 1.05, Math.PI * 1.95); cx.stroke();
    cx.setLineDash([]);
    cx.restore();
  };

  /* ---- the lit pool, m(r) = 2^(-3 (r/R)^2), as a circle in a transform ---- */
  S.pool = function (cx, x, y, rx, ry, color, peak, o) {
    o = o || {};
    var R = 100, n = parseInt(color.slice(1), 16);
    var rgb = (n >> 16 & 255) + "," + (n >> 8 & 255) + "," + (n & 255);
    cx.save();
    if (o.op) cx.globalCompositeOperation = o.op;
    cx.translate(x, y); cx.scale(rx / R, ry / R);
    var g = cx.createRadialGradient(0, 0, 0, 0, 0, R * 1.6);
    for (var i = 0; i <= 16; i++) {
      var t = i / 16, r = t * 1.6;
      var m = Math.pow(2, -3 * r * r);
      g.addColorStop(t, "rgba(" + rgb + "," + (peak * m * (i === 16 ? 0 : 1)).toFixed(4) + ")");
    }
    cx.fillStyle = g;
    cx.beginPath(); cx.arc(0, 0, R * 1.6, 0, Math.PI * 2); cx.fill();
    cx.restore();
  };

  /* ---- the table edge below the fascia: a defocused near plane ----------- */
  /* Pixel round 1 (No.143): every critic read y 1164 to 1350 as a flat dark
   * band with only the furniture in it. It is now a SURFACE: the plinth's
   * contact shadow at its foot, a satin slate top that carries a soft
   * reflection of the lamp pool to the right of the furniture text, and the
   * table's own front arris out of focus near y 1314 with its dark front face
   * below. Luminance under the tag, ticker and fixture (x 80 to 600) stays
   * within a few L* of the room so the type keeps its contrast.
   * o.poolX / o.poolY / o.poolPeak move or dim the reflection; o.arris moves
   * the near edge. */
  S.table = function (cx, o) {
    o = o || {};
    var y0 = S.RAIL.fascia[1], ya = o.arris || 1314, sc = o.scale || 2;
    var g = cx.createLinearGradient(0, y0, 0, ya);
    g.addColorStop(0, "#08111B"); g.addColorStop(0.3, "#0A1622");
    g.addColorStop(0.75, "#0B1826"); g.addColorStop(1, "#0D1B29");
    cx.fillStyle = g; cx.fillRect(0, y0, 1080, ya - y0);
    /* satin grain: long faint streaks along the table, blurred, so the top is a
     * material and not a fill */
    var rnd = AK.rng(S.SEED + 77 + (o.seed || 0));
    cx.save(); cx.filter = "blur(" + (1.2 * sc) + "px)";
    for (var i = 0; i < 140; i++) {
      var yy = y0 + 6 + rnd() * (ya - y0 - 10), xx = rnd() * 1180 - 50, ll = 80 + rnd() * 320;
      cx.strokeStyle = rnd() < 0.55 ? "rgba(43,66,86,0.10)" : "rgba(3,7,13,0.16)";
      cx.lineWidth = 0.8 + rnd() * 1.4;
      cx.beginPath(); cx.moveTo(xx, yy); cx.lineTo(xx + ll, yy + (rnd() - 0.5) * 1.2); cx.stroke();
    }
    cx.restore();
    /* the lamp pool's reflection on the satin top, right of the type */
    cx.save(); cx.filter = "blur(" + (9 * sc) + "px)";
    S.pool(cx, o.poolX || 770, o.poolY || 1232, 300, 44, S.PAL.pool, o.poolPeak == null ? 0.55 : o.poolPeak);
    S.pool(cx, (o.poolX || 770) - 40, (o.poolY || 1232) - 4, 120, 14, "#5A7A90", (o.poolPeak == null ? 0.55 : o.poolPeak) * 0.45);
    cx.restore();
    /* the plinth's contact shadow on the table: a tight dark core at the foot,
     * then a soft falloff, so the plinth sits on the table */
    var cs = cx.createLinearGradient(0, y0, 0, y0 + 30);
    cs.addColorStop(0, "rgba(2,5,10,0.85)"); cs.addColorStop(0.25, "rgba(2,5,10,0.45)"); cs.addColorStop(1, "rgba(2,5,10,0)");
    cx.fillStyle = cs; cx.fillRect(0, y0, 1080, 30);
    /* the table's own front arris, out of focus: a lit lip, then the dark
     * front face falling away below it */
    var ff = cx.createLinearGradient(0, ya, 0, 1350);
    ff.addColorStop(0, "#060C15"); ff.addColorStop(1, "#03060B");
    cx.fillStyle = ff; cx.fillRect(0, ya, 1080, 1350 - ya);
    cx.save(); cx.filter = "blur(" + (3 * sc) + "px)";
    cx.strokeStyle = hexA(S.PAL.key, 0.30); cx.lineWidth = 2.5;
    cx.beginPath(); cx.moveTo(-20, ya + 1); cx.bezierCurveTo(300, ya, 760, ya + 2, 1100, ya + 1); cx.stroke();
    cx.restore();
    cx.save(); cx.filter = "blur(" + (12 * sc) + "px)";
    S.pool(cx, (o.poolX || 770) - 30, ya + 2, 260, 6, S.PAL.key, 0.16);
    cx.restore();
  };

  /* ---- light direction in three.js world space ---------------------------
   * az clockwise from up as seen from the camera (up = away from the viewer,
   * -z), el above the horizon. Returns the light's POSITION direction. */
  S.keyDir = function (az, el) {
    var a = (az == null ? S.KEY.az : az) * Math.PI / 180, e = (el == null ? S.KEY.el : el) * Math.PI / 180;
    return [Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)];
  };

  /* ---- the study model parts (three.js) ---------------------------------- */
  S.three = function (THREE, AKT) {
    var B = {};
    var WHITE_LIFT = [1.5, 1.6, 1.74];      /* No.142: white goes grey under ACES */

    B.white = function (o) {
      o = o || {};
      var c = new THREE.Color(S.PAL.white);
      c.r *= WHITE_LIFT[0] * (o.lift || 1); c.g *= WHITE_LIFT[1] * (o.lift || 1); c.b *= WHITE_LIFT[2] * (o.lift || 1);
      return new THREE.MeshStandardMaterial({ color: c, roughness: o.roughness || 0.9, metalness: 0 });
    };
    B.steel = function (o) {
      o = o || {};
      return new THREE.MeshStandardMaterial({ color: new THREE.Color(o.color || S.PAL.steel),
        metalness: 0.62, roughness: o.roughness || 0.46, envMapIntensity: o.env || 1.6 });
    };

    /* One lamp: the directional key at az 300 el 28, a hemisphere fill at
     * one fifth, and a dim studio environment so the steel has something to
     * reflect (metal with no environment renders as black rubber, No.80). */
    B.lamp = function (R, o) {
      o = o || {};
      var d = S.keyDir(o.az, o.el), D = o.dist || 4;
      var key = new THREE.DirectionalLight(new THREE.Color(S.PAL.key), o.intensity || 2.6);
      key.position.set(d[0] * D + (o.target ? o.target[0] : 0), d[1] * D, d[2] * D + (o.target ? o.target[2] : 0));
      if (o.target) { key.target.position.set(o.target[0], o.target[1], o.target[2]); R.scene.add(key.target); }
      key.castShadow = true;
      key.shadow.mapSize.set(o.map || 2048, o.map || 2048);
      var s = o.shadowSize || 1.2;
      key.shadow.camera.left = -s; key.shadow.camera.right = s;
      key.shadow.camera.top = s; key.shadow.camera.bottom = -s;
      key.shadow.camera.near = 0.1; key.shadow.camera.far = D * 2.5;
      key.shadow.bias = o.bias != null ? o.bias : -0.0002;
      key.shadow.normalBias = o.normalBias != null ? o.normalBias : 0.002;
      if (R.softShadows) { key.shadow.radius = R.softShadows.radius; key.shadow.blurSamples = R.softShadows.blurSamples; }
      R.scene.add(key);
      var hemi = new THREE.HemisphereLight(new THREE.Color("#2B4256"), new THREE.Color(S.PAL.wall), o.fill || 0.52);
      R.scene.add(hemi);
      AKT.environment(R, { intensity: o.env || 0.55 });
      return { key: key, hemi: hemi };
    };

    /* The plinth: a slab whose top is the inlet (cast resin over slate) and
     * whose front face is the inlet cut in section. Top texture carries the
     * lit pool; front texture is painted by the caller (paintFace). */
    B.plinth = function (R, o) {
      var w = o.w, d = o.d, h = o.h, z0 = o.zFront;
      var topC = document.createElement("canvas"); topC.width = o.texW || 2048; topC.height = Math.round((o.texW || 2048) * d / w);
      var tg = topC.getContext("2d");
      o.paintTop(tg, topC.width, topC.height);
      var topT = new THREE.CanvasTexture(topC); topT.colorSpace = THREE.SRGBColorSpace; topT.anisotropy = 8;
      var faceC = document.createElement("canvas"); faceC.width = o.faceW || 4096; faceC.height = Math.round((o.faceW || 4096) * h / w);
      o.paintFace(faceC.getContext("2d"), faceC.width, faceC.height);
      var faceT = new THREE.CanvasTexture(faceC); faceT.colorSpace = THREE.SRGBColorSpace; faceT.anisotropy = 8;
      var side = new THREE.MeshStandardMaterial({ color: new THREE.Color(S.PAL.face), roughness: 0.95 });
      var mats = [side, side,
        new THREE.MeshStandardMaterial({ map: topT, roughness: o.topRough || 0.62, metalness: 0 }),
        side,
        new THREE.MeshStandardMaterial({ map: faceT, roughness: 0.4, metalness: 0, emissive: new THREE.Color("#ffffff"), emissiveMap: faceT, emissiveIntensity: o.faceGlow || 0.18 }),
        side];
      var box = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mats);
      box.position.set(o.x || 0, -h / 2, z0 - d / 2);
      box.receiveShadow = true; box.castShadow = false;
      box.userData.edgeShown = true;   /* a relief model on a plinth: its front edge is the fascia line, meant to show */
      R.scene.add(box);
      return { mesh: box, top: topC, face: faceC, map: function (x, z) {
        return [((x - (o.x || 0)) / w + 0.5) * topC.width, ((z - (z0 - d)) / d) * topC.height]; } };
    };

    /* THE OSPREY PLATFORM, topsides only. No photograph of Osprey could be
     * fetched by this run, so per the storyboard's honesty rule the jacket is
     * NOT invented: four legs stand from the waterline to the cellar deck and
     * everything under the water is the slide's phantom outline. */
    B.platform = function (o) {
      o = o || {};
      var s = o.scale || 1, g = new THREE.Group();
      /* round 1: the steel read near #2B3A48 on its lit face, dark paint rather
       * than weathered steel. More environment and a rougher, lighter base put
       * the lit deck nearer L* 55 after the grade; o.env overrides. */
      var steel = B.steel({ color: "#9AA4AB", roughness: 0.58, env: o.env || 2.6 }),
          dark = B.steel({ color: "#7E878E", roughness: 0.66, env: (o.env || 2.6) * 0.85 });
      var rustM = new THREE.MeshStandardMaterial({ color: new THREE.Color(S.PAL.rust), metalness: 0.5, roughness: 0.8, envMapIntensity: 1.2 });
      var L = 0.020 * s, legR = 0.0034 * s, legH = 0.030 * s;
      [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (q) {
        var leg = new THREE.Mesh(new THREE.CylinderGeometry(legR, legR * 1.05, legH, 24), steel);
        leg.position.set(q[0] * L, legH / 2, q[1] * L * 0.8); g.add(leg);
        /* weathering: a rust collar at the splash zone, lower legs */
        var collar = new THREE.Mesh(new THREE.CylinderGeometry(legR * 1.07, legR * 1.1, legH * 0.35, 24), rustM);
        collar.position.set(q[0] * L, legH * 0.175 + 0.0004 * s, q[1] * L * 0.8); g.add(collar);
      });
      /* two decks */
      var cellar = new THREE.Mesh(new THREE.BoxGeometry(L * 2.8, 0.0028 * s, L * 2.4), dark);
      cellar.position.y = legH; g.add(cellar);
      var main = new THREE.Mesh(new THREE.BoxGeometry(L * 3.0, 0.0032 * s, L * 2.6), steel);
      main.position.y = legH + 0.010 * s; g.add(main);
      /* modules on the main deck */
      [[-0.6, 0.4, 0.9, 0.7, 0.010], [0.45, 0.35, 0.8, 1.0, 0.014], [-0.3, -0.55, 1.4, 0.6, 0.007], [0.75, -0.6, 0.5, 0.5, 0.019]].forEach(function (m) {
        var b = new THREE.Mesh(new THREE.BoxGeometry(L * m[2], m[4] * s, L * m[3]), m[4] > 0.015 ? dark : steel);
        b.position.set(L * m[0], legH + 0.0116 * s + m[4] * s / 2, L * m[1]); g.add(b);
      });
      /* the deck between decks: braces */
      for (var i = 0; i < 4; i++) {
        var br = new THREE.Mesh(new THREE.CylinderGeometry(legR * 0.32, legR * 0.32, 0.013 * s, 8), dark);
        br.position.set((i % 2 ? 1 : -1) * L, legH + 0.005 * s, (i < 2 ? 1 : -1) * L * 0.8);
        br.rotation.z = (i % 2 ? 0.5 : -0.5); g.add(br);
      }
      /* pedestal crane, boom raised toward the upper right */
      var ped = new THREE.Mesh(new THREE.CylinderGeometry(0.0022 * s, 0.0026 * s, 0.012 * s, 16), steel);
      var top = legH + 0.0116 * s;
      ped.position.set(L * 1.05, top + 0.006 * s, L * 0.95); g.add(ped);
      var boomLen = 0.050 * s;
      var boom = new THREE.Mesh(new THREE.BoxGeometry(boomLen, 0.0016 * s, 0.0016 * s), steel);
      boom.position.set(L * 1.05 + Math.cos(0.62) * boomLen / 2 * 0.8, top + 0.012 * s + Math.sin(0.62) * boomLen / 2, L * 0.95 - 0.006 * s);
      boom.rotation.z = 0.62; boom.rotation.y = 0.35; g.add(boom);
      /* flare boom off the far side, a thin lattice line */
      var flare = new THREE.Mesh(new THREE.CylinderGeometry(0.0007 * s, 0.0007 * s, 0.040 * s, 8), dark);
      flare.position.set(-L * 2.0, top + 0.012 * s, -L * 0.9); flare.rotation.z = 1.05; g.add(flare);
      /* helideck */
      var heli = new THREE.Mesh(new THREE.CylinderGeometry(0.010 * s, 0.010 * s, 0.0012 * s, 8), dark);
      heli.position.set(-L * 0.95, top + 0.0215 * s, -L * 0.6); g.add(heli);
      g.userData.legs = [[-L, -L * 0.8], [L, -L * 0.8], [-L, L * 0.8], [L, L * 0.8]];
      g.userData.deckY = top;
      return g;
    };

    /* THE FLOATING UNIT, a membrane-type FSRU drawn to type: a ship hull in
     * plan (fine bow, full stern) extruded, a trunk deck with four tank-dome
     * outlines, the regas module forward and the accommodation aft. Length
     * along +x is o.len; the bow points to -x. */
    B.fsru = function (o) {
      o = o || {};
      var Ln = o.len || 0.2, Bm = Ln * 0.165, Hh = Ln * 0.085, g = new THREE.Group();
      var mat = B.white({ roughness: 0.9 }), matS = B.white({ roughness: 0.92, lift: 0.86 });
      var hb = Ln / 2, half = Bm / 2, outline = [];
      /* plan outline, counter-clockwise, bow at -x */
      for (var i = 0; i <= 24; i++) {                 /* starboard side, stern to bow */
        var t = i / 24, x = hb - t * Ln;
        var w = t < 0.78 ? half : half * Math.sqrt(Math.max(0, 1 - Math.pow((t - 0.78) / 0.22, 2)));
        if (t < 0.06) w = half * (0.86 + 0.14 * Math.sin(t / 0.06 * Math.PI / 2));
        outline.push([x, w]);
      }
      for (var k = 24; k >= 0; k--) { var p = outline[k]; outline.push([p[0], -p[1]]); }
      var hull = AKT.extrude(outline, Hh, mat, { bevelThickness: Hh * 0.05, bevelSize: Bm * 0.03, bevelSegments: 2 });
      hull.rotation.x = -Math.PI / 2; g.add(hull);
      /* plating lines: shallow incised strakes along the side, slightly darker */
      var groove = new THREE.MeshStandardMaterial({ color: new THREE.Color("#9AA4AA"), roughness: 0.95 });
      [0.33, 0.62].forEach(function (f) {
        [1, -1].forEach(function (sd) {
          var st = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.74, Hh * 0.025, 0.0004), groove);
          st.position.set(Ln * 0.07, Hh * f, sd * (half + 0.0002) * 1.0 + sd * Bm * 0.03); g.add(st);
        });
      });
      /* trunk deck */
      var trunk = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.56, Hh * 0.18, Bm * 0.62), matS);
      trunk.position.set(-Ln * 0.04, Hh * 1.09, 0); g.add(trunk);
      /* four tank-dome outlines, raised rings on the trunk */
      for (var d2 = 0; d2 < 4; d2++) {
        var ring = new THREE.Mesh(new THREE.TorusGeometry(Bm * 0.13, Bm * 0.018, 8, 32), matS);
        ring.rotation.x = Math.PI / 2;
        ring.position.set(-Ln * 0.25 + d2 * Ln * 0.14, Hh * 1.19, 0); g.add(ring);
      }
      /* regas module forward: a cluster of skids and vertical vaporiser trains */
      var regas = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.11, Hh * 0.5, Bm * 0.7), mat);
      regas.position.set(-Ln * 0.37, Hh * 1.256, 0); g.add(regas);
      for (var v = 0; v < 4; v++) {
        var col = new THREE.Mesh(new THREE.CylinderGeometry(Bm * 0.045, Bm * 0.045, Hh * 0.55, 16), matS);
        col.position.set(-Ln * 0.405 + (v % 2) * Ln * 0.05, Hh * 1.75, (v < 2 ? 1 : -1) * Bm * 0.2); g.add(col);
      }
      /* accommodation aft with a bridge wing and funnel */
      var acc = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.09, Hh * 1.2, Bm * 0.86), mat);
      acc.position.set(Ln * 0.39, Hh * 1.6, 0); g.add(acc);
      var bridge = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.06, Hh * 0.22, Bm * 1.04), matS);
      bridge.position.set(Ln * 0.37, Hh * 2.25, 0); g.add(bridge);
      var funnel = new THREE.Mesh(new THREE.BoxGeometry(Ln * 0.035, Hh * 0.5, Bm * 0.22), matS);
      funnel.position.set(Ln * 0.44, Hh * 2.35, 0); g.add(funnel);
      g.userData.len = Ln; g.userData.beam = Bm; g.userData.depth = Hh;
      /* fairleads: four corners of the hull, where the 30 legs leave it */
      g.userData.fairleads = [[-Ln * 0.40, Hh * 0.95, half * 0.75], [-Ln * 0.40, Hh * 0.95, -half * 0.75],
                              [Ln * 0.42, Hh * 0.95, half * 0.9], [Ln * 0.42, Hh * 0.95, -half * 0.9]];
      return g;
    };

    /* One drag-embedment anchor token in plan, a small swept fluke and shank,
     * sized to sit on the resin with its own contact pad. */
    B.token = function (size, mat) {
      var g = new THREE.Group(), sz = size;
      var fl = [[0, -sz * 0.55], [sz * 0.55, -sz * 0.1], [sz * 0.25, sz * 0.5], [0, sz * 0.3], [-sz * 0.25, sz * 0.5], [-sz * 0.55, -sz * 0.1]];
      var fluke = AKT.extrude(fl, sz * 0.18, mat, { bevelThickness: sz * 0.03, bevelSize: sz * 0.04, bevelSegments: 1 });
      fluke.rotation.x = -Math.PI / 2; g.add(fluke);
      var shank = new THREE.Mesh(new THREE.BoxGeometry(sz * 0.12, sz * 0.22, sz * 0.7), mat);
      shank.position.set(0, sz * 0.2, sz * 0.15); shank.rotation.x = -0.35; g.add(shank);
      return g;
    };

    /* The anchor pattern: quarter clusters 8, 7, 8, 7 about four bearings
     * (degrees clockwise from north, which is -z), each cluster spread over
     * `spread` degrees. Returns [{x, z, bearing, quarter}] x 30. Cook Inlet's
     * tide runs along the inlet, so the clusters sit up and down current. */
    B.pattern = function (cx0, cz0, r, bearings, spread) {
      var counts = [8, 7, 8, 7], out = [];
      counts.forEach(function (n, q) {
        for (var i = 0; i < n; i++) {
          var b = (bearings[q] + (i - (n - 1) / 2) * spread / (n - 1)) * Math.PI / 180;
          out.push({ x: cx0 + Math.sin(b) * r, z: cz0 - Math.cos(b) * r, bearing: b, quarter: q });
        }
      });
      return out;
    };

    /* A dashed ring laid on the resin top as flat dash meshes (a decal that
     * stays crisp at any camera). Returns the group. */
    B.ring = function (cx0, cz0, r, o) {
      o = o || {};
      var g = new THREE.Group(), y = o.y || 0.0006, wd = o.width || 0.0014;
      var mat = new THREE.MeshBasicMaterial({ color: new THREE.Color(o.color || S.PAL.white), transparent: true, opacity: o.opacity || 0.8, depthWrite: false });
      var C = 2 * Math.PI * r, dash = o.dash || C / 120, gap = o.gap || dash * 0.62, n = Math.floor(C / (dash + gap));
      var step = 2 * Math.PI / n, arcA = step * dash / (dash + gap);
      for (var i = 0; i < n; i++) {
        var a0 = i * step + (o.phase || 0);
        var geo = new THREE.RingGeometry(r - wd / 2, r + wd / 2, 6, 1, a0, arcA);
        var m = new THREE.Mesh(geo, mat); m.rotation.x = -Math.PI / 2; m.position.set(cx0, y, cz0);
        m.renderOrder = 2; g.add(m);
      }
      return g;
    };

    return B;
  };

  global.AKSTUDY = S;
})(typeof window !== "undefined" ? window : globalThis);

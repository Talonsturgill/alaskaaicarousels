/* akannunciator.js — the alarm annunciator, a shared scene module (No.145, 2026-12-26).
 *
 * One generic window annunciator (the Ronan X11 / Ametek Panalarm class, unbranded, legends
 * blank): a grid of recessed lens windows behind a brushed-steel bezel, a perforated horn
 * grille and three round pushbuttons (TEST, ACK, SILENCE), mounted on a console face above a
 * sloped desk. Each lens window is a STATE: 'off', 'gold', 'oxide' or 'snow'. The deck's data
 * lives in those states, so this module never decides a count: the slide hands it the array.
 *
 * Two builders over ONE geometry, so a count drawn in PBR and a count drawn flat agree:
 *   AKANN.three(THREE, AKT).panel(R, o)   lit PBR meshes (front elevation, orthographic)
 *   AKANN.panel2d(ctx, o)                  Canvas 2D gradient-solid lenses, beveled bezel,
 *                                          two-part cast (small multiples, fallbacks)
 *
 * WORLD AXES FOR THE PBR BUILDER. The console face is the plane y = 0 and +y points at the
 * camera, so AKT.contactShadow (which looks up +y from a ground plane) works on a vertical
 * panel. World x is screen right and world z is screen DOWN. Shapes are authored in "screen
 * math" coordinates (x right, y up, origin anywhere) and laid onto the face by rotation.x =
 * -PI/2, which maps shape (x, y, depth) to world (x, depth, -y).
 *
 * Deterministic (AK.rng from noise.js). No text: every legend is DOM.
 */
(function (global) {
  "use strict";

  var PAL = {
    base: '#0A141E', steel: '#1B2731', steelLit: '#4A5864', lensOff: '#3A464F',
    context: '#8C99A3', galv: '#8C969E', powder: '#5E6B75', term: '#4F6B5E',
    oxide: '#D9542A', oxideSpill: '#7A3420', manila: '#C9B98F', ink: '#2A2A24',
    snow: '#F4F8FF', water: '#46545F', gold: '#FFC72C', lee: '#0E171F'
  };
  var SEED = 20261226;

  /* ---- states ------------------------------------------------------------
   * states(100, {gold: 27, oxide: 50}): gold fills row-major from the top left, oxide fills
   * reverse row-major from the bottom right, snow fills row-major after gold. The two shares
   * never interleave, and a count that does not fit throws rather than overprinting. */
  function states(n, spec) {
    spec = spec || {};
    var a = [], i;
    for (i = 0; i < n; i++) a.push('off');
    var g = spec.gold || 0, o = spec.oxide || 0, s = spec.snow || 0;
    if (g + o + s > n) throw new Error('AK CONTRACT: AKANN.states: ' + (g + o + s) + ' lit of ' + n);
    for (i = 0; i < g; i++) a[i] = 'gold';
    for (i = 0; i < s; i++) a[g + i] = 'snow';
    for (i = 0; i < o; i++) a[n - 1 - i] = 'oxide';
    return a;
  }
  function count(a, k) { var c = 0; for (var i = 0; i < a.length; i++) if (a[i] === k) c++; return c; }

  /* ---- canvas textures ------------------------------------------------------ */
  function canvas(w, h) { var c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

  /* Brushed steel: a horizontal grain of thin streaks at varying value, plus a slow mottle.
   * `pool` lays a lit gradient into the albedo (a work lamp, a key pool) where the direct
   * light alone would print a plane flat. */
  function brushed(w, h, o) {
    o = o || {};
    var c = canvas(w, h), g = c.getContext('2d'), rnd = AK.rng(o.seed || SEED);
    g.fillStyle = o.color || PAL.steel; g.fillRect(0, 0, w, h);
    if (o.grad) {
      var lg = o.grad.diag ? g.createLinearGradient(0, 0, w, h) : g.createLinearGradient(0, 0, o.grad.horizontal ? w : 0, o.grad.horizontal ? 0 : h);
      o.grad.stops.forEach(function (s) { lg.addColorStop(s[0], s[1]); });
      g.fillStyle = lg; g.fillRect(0, 0, w, h);
    }
    streaks(g, w, h, rnd, o.streaks || Math.round(h * 2.2), o.contrast || 0.05);
    return c;
  }
  /* The grain itself. Every streak is also drawn one tile left, right, up and down, so a
   * RepeatWrapping texture tiles with no seam (2026-12-26 fix round: the console face's 3x3
   * repeat printed a vertical seam where streaks stopped at the canvas edge). The random draw
   * order is the one brushed() always used, so a frame keeps its own streaks. */
  function streaks(g, w, h, rnd, n, contrast) {
    for (var i = 0; i < n; i++) {
      var y = rnd() * h, len = w * (0.15 + rnd() * 0.85), x = rnd() * w - len * 0.3;
      var v = rnd() < 0.5 ? 255 : 0, a = 0.015 + rnd() * contrast;
      g.strokeStyle = 'rgba(' + v + ',' + v + ',' + v + ',' + a + ')';
      g.lineWidth = 0.6 + rnd() * 1.4;
      var dy = (rnd() - 0.5) * 1.2;
      for (var ox = -w; ox <= w; ox += w) {
        if (x + ox + len < 0 || x + ox > w) continue;
        for (var oy = -h; oy <= h; oy += h) {
          if (y + oy < -3 || y + oy > h + 3) continue;
          g.beginPath(); g.moveTo(x + ox, y + oy); g.lineTo(x + ox + len, y + oy + dy); g.stroke();
        }
      }
    }
  }
  /* A mitred frame of brushed steel: the lay runs along each member's length, horizontal on
   * the top and bottom rails and vertical on the stiles, meeting on 45 degree mitres. (padU,
   * padV) are the member widths in canvas px. The ramp `grad` is laid over all four members
   * after the grain, so the light runs continuously across the mitres. */
  function brushedFrame(w, h, o) {
    o = o || {};
    var c = canvas(w, h), g = c.getContext('2d'), rnd = AK.rng(o.seed || SEED);
    g.fillStyle = o.color || PAL.steel; g.fillRect(0, 0, w, h);
    var pu = o.padU, pv = o.padV, n = o.streaks || Math.round(h * 2.2), k = o.contrast || 0.05;
    /* rails */
    g.save(); g.beginPath();
    g.moveTo(0, 0); g.lineTo(w, 0); g.lineTo(w - pu, pv); g.lineTo(pu, pv); g.closePath();
    g.moveTo(0, h); g.lineTo(pu, h - pv); g.lineTo(w - pu, h - pv); g.lineTo(w, h); g.closePath();
    g.clip(); streaks(g, w, h, rnd, n, k); g.restore();
    /* stiles: the same grain drawn on a rotated canvas */
    var vc = canvas(h, w), vg = vc.getContext('2d');
    streaks(vg, h, w, rnd, Math.round(n * w / h), k);
    g.save(); g.beginPath();
    g.moveTo(0, 0); g.lineTo(pu, pv); g.lineTo(pu, h - pv); g.lineTo(0, h); g.closePath();
    g.moveTo(w, 0); g.lineTo(w, h); g.lineTo(w - pu, h - pv); g.lineTo(w - pu, pv); g.closePath();
    g.clip(); g.translate(w, 0); g.rotate(Math.PI / 2); g.drawImage(vc, 0, 0); g.restore();
    /* the mitre joints: a hairline of lee where two members meet */
    g.strokeStyle = 'rgba(0,0,0,0.22)'; g.lineWidth = 1.2; g.beginPath();
    g.moveTo(0, 0); g.lineTo(pu, pv); g.moveTo(w, 0); g.lineTo(w - pu, pv);
    g.moveTo(0, h); g.lineTo(pu, h - pv); g.moveTo(w, h); g.lineTo(w - pu, h - pv); g.stroke();
    if (o.grad) {
      var lg = o.grad.diag ? g.createLinearGradient(0, 0, w, h) : g.createLinearGradient(0, 0, 0, h);
      o.grad.stops.forEach(function (s) { lg.addColorStop(s[0], s[1]); });
      g.fillStyle = lg; g.fillRect(0, 0, w, h);
    }
    return c;
  }

  /* A lens diffuser: an emissive square with a bloom centre and a deeper rim, the light of a
   * lamp behind frosted acrylic. Drawn per state so lit gold and lit oxide differ in shape too:
   * only gold carries the white engraved bar (in the mesh, not the texture). */
  function diffuser(state, px) {
    var c = canvas(px, px), g = c.getContext('2d'), h = px / 2;
    var stops = {
      gold: [[0, '#FFE9A6'], [0.38, '#FFD24E'], [0.72, '#FFC72C'], [1, '#D99A12']],
      oxide: [[0, '#F39066'], [0.40, '#E2643A'], [0.75, '#D9542A'], [1, '#9E3519']],
      snow: [[0, '#FFFFFF'], [0.5, '#F4F8FF'], [1, '#C9D3DE']]
    }[state];
    var rg = g.createRadialGradient(h * 0.92, h * 0.88, 0, h, h, h * 1.42);
    stops.forEach(function (s) { rg.addColorStop(s[0], s[1]); });
    g.fillStyle = rg; g.fillRect(0, 0, px, px);
    /* the frosted acrylic's own grain, so a lit window is not a flat swatch at 100 percent */
    var rnd = AK.rng(SEED + px + state.length);
    for (var i = 0; i < px * 6; i++) {
      g.fillStyle = 'rgba(255,255,255,' + (0.03 + rnd() * 0.05) + ')';
      g.fillRect(rnd() * px, rnd() * px, 1, 1);
    }
    return c;
  }
  /* A lit lens as glass in its recess (2026-12-26 fix round, used by B.panel). The diffuser
   * alone filled the whole window edge to edge, so a lit lens printed larger and flatter than
   * an unlit one beside it. Here the emissive field is a radial ramp (a hot core, the ink over
   * the middle, a deeper edge), the window's own recess occludes its rim on every side and
   * hardest at the top and left where the mullion shades it from the key, and a soft glass
   * crescent sits upper left. `rim` is the recess width as a fraction of the lens. */
  function lensLit(state, px, o) {
    o = o || {};
    var c = canvas(px, px), g = c.getContext('2d'), h = px / 2;
    var stops = {
      gold: [[0, '#FFF1C4'], [0.12, '#FFE08A'], [0.30, '#FFD04A'], [0.62, '#FFC72C'], [0.86, '#E2AA1E'], [1, '#B8861A']],
      oxide: [[0, '#F7A57E'], [0.14, '#EE7A4E'], [0.34, '#E2643A'], [0.64, '#D9542A'], [0.86, '#B8451F'], [1, '#8A3016']],
      snow: [[0, '#FFFFFF'], [0.5, '#F4F8FF'], [1, '#C9D3DE']]
    }[state];
    var rg = g.createRadialGradient(h * 0.94, h * 0.9, 0, h, h, h * 1.38);
    stops.forEach(function (s) { rg.addColorStop(s[0], s[1]); });
    g.fillStyle = rg; g.fillRect(0, 0, px, px);
    var rnd = AK.rng(SEED + px + state.length);
    for (var i = 0; i < px * 6; i++) {
      g.fillStyle = 'rgba(255,255,255,' + (0.02 + rnd() * 0.04) + ')';
      g.fillRect(rnd() * px, rnd() * px, 1, 1);
    }
    /* the recess: a dark ring on all four sides, deeper top and left */
    var rim = Math.max(2, Math.round(px * (o.rim != null ? o.rim : 0.075)));
    var dark = state === 'gold' ? '58,34,4' : state === 'oxide' ? '52,16,6' : '30,36,44';
    function edge(x0, y0, x1, y1, w, a) {
      var lg = g.createLinearGradient(x0, y0, x1, y1);
      lg.addColorStop(0, 'rgba(' + dark + ',' + a + ')'); lg.addColorStop(1, 'rgba(' + dark + ',0)');
      g.fillStyle = lg;
      if (x0 === x1) g.fillRect(0, Math.min(y0, y1), px, w); else g.fillRect(Math.min(x0, x1), 0, w, px);
    }
    edge(0, 0, 0, rim * 1.5, rim * 1.5, 0.92);           // top, in the mullion's shadow
    edge(0, 0, rim * 1.5, 0, rim * 1.5, 0.86);           // left
    edge(0, px, 0, px - rim, rim, 0.62);                 // bottom
    edge(px, 0, px - rim, 0, rim, 0.62);                 // right
    g.strokeStyle = 'rgba(' + dark + ',0.95)'; g.lineWidth = Math.max(1.5, rim * 0.45);
    g.strokeRect(g.lineWidth / 2, g.lineWidth / 2, px - g.lineWidth, px - g.lineWidth);
    /* the glass crescent, upper left: a soft lens of white, never a hard dot */
    if (o.specular !== false) {
      g.save();
      g.beginPath(); g.rect(rim, rim, px - 2 * rim, px - 2 * rim); g.clip();
      var cx0 = px * 0.34, cy0 = px * 0.3, r0 = px * 0.3;
      g.beginPath(); g.arc(cx0, cy0, r0, 0, Math.PI * 2);
      g.arc(cx0 + px * 0.07, cy0 + px * 0.07, r0 * 0.92, 0, Math.PI * 2, true);
      var sg = g.createRadialGradient(cx0 - r0 * 0.4, cy0 - r0 * 0.4, 0, cx0, cy0, r0);
      sg.addColorStop(0, 'rgba(255,255,255,0.42)'); sg.addColorStop(0.7, 'rgba(255,255,255,0.22)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = sg; g.fill('evenodd');
      g.restore();
    }
    return c;
  }
  function frosted(px) {
    var c = canvas(px, px), g = c.getContext('2d'), rnd = AK.rng(SEED + 7);
    var rg = g.createRadialGradient(px * 0.4, px * 0.38, 0, px / 2, px / 2, px * 0.75);
    rg.addColorStop(0, '#6A7681'); rg.addColorStop(1, '#3E4952');
    g.fillStyle = rg; g.fillRect(0, 0, px, px);
    for (var i = 0; i < px * 8; i++) {
      var v = rnd() < 0.5 ? 255 : 0;
      g.fillStyle = 'rgba(' + v + ',' + v + ',' + v + ',' + (0.02 + rnd() * 0.05) + ')';
      g.fillRect(rnd() * px, rnd() * px, 1, 1);
    }
    return c;
  }

  /* ======================================================================== PBR */
  function three(THREE, AKT) {
    var B = {};
    function tex(c, srgb) {
      var t = new THREE.CanvasTexture(c);
      if (srgb !== false) t.colorSpace = THREE.SRGBColorSpace;
      t.anisotropy = 8;
      return t;
    }
    function rrect(x, y, w, h, r) {   // shape-space rounded rect, (x, y) the lower-left corner
      var s = new THREE.Shape();
      s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
      s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
      s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
      s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
      return s;
    }
    function holePath(x, y, w, h, r) {
      var p = new THREE.Path();
      p.moveTo(x + r, y); p.quadraticCurveTo(x, y, x, y + r); p.lineTo(x, y + h - r);
      p.quadraticCurveTo(x, y + h, x + r, y + h); p.lineTo(x + w - r, y + h);
      p.quadraticCurveTo(x + w, y + h, x + w, y + h - r); p.lineTo(x + w, y + r);
      p.quadraticCurveTo(x + w, y, x + w - r, y); p.lineTo(x + r, y);
      return p;
    }
    function lay(geo, mat, base) {    // shape geometry -> a mesh lying on the face, raised to `base`
      var m = new THREE.Mesh(geo, mat);
      m.rotation.x = -Math.PI / 2; m.position.y = base || 0;
      return m;
    }
    function extrude(shape, depth, bevel) {
      var geo = new THREE.ExtrudeGeometry(shape, { depth: depth, bevelEnabled: bevel > 0,
        bevelThickness: bevel, bevelSize: bevel, bevelSegments: 3, curveSegments: 6 });
      AKT.creaseNormals(geo, 40);
      return geo;
    }

    B.materials = function (o) {
      o = o || {};
      var face = tex(brushed(1024, 1024, { color: o.faceColor || '#3A4955', contrast: 0.022, streaks: 1400, seed: SEED + 1 }));
      face.wrapS = face.wrapT = THREE.RepeatWrapping; face.repeat.set(3, 3);
      /* the bezel's lit-to-lee ramp lives in its albedo, laid across the extrude's shape-space UVs
       * by B.panel (repeat and offset per panel), because a flat cap under one key prints flat */
      var bez = tex(brushed(1024, 1024, { color: '#5B6873', contrast: 0.07, seed: SEED + 2,
        grad: { stops: [[0, 'rgba(70,84,96,0)'], [1, 'rgba(70,84,96,0)']] } }));
      bez.wrapS = bez.wrapT = THREE.ClampToEdgeWrapping;
      /* lit diffusers are built only when a frame asks for that state, so a frame whose ink
       * law forbids oxide never carries an oxide brush, not even on an offscreen texture */
      var lit = {};
      function litMat(s) {
        if (!lit[s]) lit[s] = new THREE.MeshBasicMaterial({ map: tex(diffuser(s, 128)), toneMapped: false });
        return lit[s];
      }
      var M = {
        lit: litMat,
        face: new THREE.MeshStandardMaterial({ map: face, color: 0xffffff, metalness: 0.25, roughness: 0.62 }),
        bezel: new THREE.MeshStandardMaterial({ map: bez, color: 0xffffff, metalness: 0.72, roughness: 0.38, envMapIntensity: 0.9 }),
        bezelTex: bez,
        mullion: new THREE.MeshStandardMaterial({ color: new THREE.Color('#1A242D'), metalness: 0.3, roughness: 0.6 }),
        well: new THREE.MeshStandardMaterial({ color: new THREE.Color('#080D12'), roughness: 0.9 }),
        off: new THREE.MeshStandardMaterial({ map: tex(frosted(64)), roughness: 0.72, metalness: 0 }),
        bar: new THREE.MeshBasicMaterial({ color: new THREE.Color('#FFF8E6'), toneMapped: false }),
        glass: AKT.mat.glass({ opacity: 0.2, roughness: 0.08, envMapIntensity: 1.4 }),
        screw: new THREE.MeshStandardMaterial({ color: new THREE.Color('#A9B4BC'), metalness: 0.95, roughness: 0.28, envMapIntensity: 2.0 }),
        slot: new THREE.MeshStandardMaterial({ color: new THREE.Color('#0B1015'), roughness: 0.8 }),
        grille: new THREE.MeshStandardMaterial({ color: new THREE.Color('#5C6A75'), metalness: 0.7, roughness: 0.4, envMapIntensity: 1.6 }),
        housing: new THREE.MeshStandardMaterial({ color: new THREE.Color('#05090D'), roughness: 0.95 }),
        collar: new THREE.MeshStandardMaterial({ color: new THREE.Color('#B4BEC6'), metalness: 0.95, roughness: 0.22, envMapIntensity: 2.2 }),
        cap: new THREE.MeshStandardMaterial({ color: new THREE.Color('#3C4853'), metalness: 0.05, roughness: 0.3 }),
        capTest: new THREE.MeshStandardMaterial({ color: new THREE.Color('#6C7984'), metalness: 0.05, roughness: 0.32 }),
        manila: new THREE.MeshStandardMaterial({ color: new THREE.Color('#C9B98F'), roughness: 0.92, metalness: 0 }),
        eyelet: new THREE.MeshStandardMaterial({ color: new THREE.Color('#AEB8C0'), metalness: 0.9, roughness: 0.3, envMapIntensity: 1.6 }),
        wire: new THREE.MeshStandardMaterial({ color: new THREE.Color('#C8D0D6'), metalness: 0.95, roughness: 0.25, envMapIntensity: 2.0 }),
        desk: function (grad) {
          var t = tex(brushed(1024, 512, { color: '#2A3742', contrast: 0.025, streaks: 900, seed: SEED + 3,
            grad: { stops: grad || [[0, 'rgba(120,136,150,0.55)'], [0.55, 'rgba(40,52,62,0.2)'], [1, 'rgba(8,14,20,0.6)']] } }));
          return new THREE.MeshStandardMaterial({ map: t, metalness: 0.3, roughness: 0.5 });
        }
      };
      return M;
    };

    /* The console face: a big brushed plane at y = 0, larger than any frustum this deck uses. */
    B.face = function (R, M, o) {
      o = o || {};
      var m = new THREE.Mesh(new THREE.PlaneGeometry(o.w || 3200, o.h || 3200), M.face);
      m.rotation.x = -Math.PI / 2; m.position.set(o.x || 0, 0, o.z || 0);
      m.receiveShadow = true; R.scene.add(m);
      return m;
    };

    /* The sloped desk, hinged on the face at world z = zHinge and rising 20 degrees toward the
     * camera as it runs down the screen, wide enough to leave the frame left and right. */
    B.desk = function (R, M, o) {
      var len = o.len || 600, w = o.w || 3200, ang = (o.deg || 20) * Math.PI / 180;
      var geo = new THREE.BoxGeometry(w, 6, len);
      var m = new THREE.Mesh(geo, o.mat || M.desk());
      /* rotate about x so the far (+z) end lifts toward the camera, then hinge at zHinge */
      var g = new THREE.Group(); g.add(m); m.position.set(0, -3, len / 2);
      g.rotation.x = -ang; g.position.set(o.x || 0, 0, o.zHinge);
      g.traverse(function (k) { if (k.isMesh) { k.castShadow = false; k.receiveShadow = true; } });
      R.scene.add(g);
      /* the lip where face meets desk: a rounded steel nosing that catches the key */
      var lip = new THREE.Mesh(new THREE.CylinderGeometry(5, 5, w, 24, 1), M.bezel);
      lip.rotation.z = Math.PI / 2; lip.position.set(o.x || 0, 2, o.zHinge);
      lip.receiveShadow = true; R.scene.add(lip);
      return g;
    };

    /* The panel. o: {cx, cz} world centre of the grid; cols, rows, pitch, lens; state[];
     * pad (bezel width), proud (bezel height), recess; buttons, grille: screen-math layout in
     * world units relative to the grid centre. Returns {group, bezel, lenses:[{x,z,state}],
     * buttons:[mesh groups], grille}. */
    B.panel = function (R, M, o) {
      var cols = o.cols, rows = o.rows, P = o.pitch, L = o.lens, st = o.state;
      var pad = o.pad != null ? o.pad : 24, proud = o.proud != null ? o.proud : 24;
      var recess = o.recess != null ? o.recess : 8;
      var gw = cols * P, gh = rows * P;
      var root = new THREE.Group(); root.position.set(o.cx, 0, o.cz);
      /* shape space: x right, y up, origin the grid centre */
      var x0 = -gw / 2, y0 = -gh / 2;

      /* bezel: an outer rounded frame around the grid, beveled, proud of the face */
      var outer = rrect(x0 - pad, y0 - pad, gw + 2 * pad, gh + 2 * pad, 10);
      outer.holes.push(holePath(x0 - 2, y0 - 2, gw + 4, gh + 4, 3));
      var bw = gw + 2 * pad, bh = gh + 2 * pad;
      /* four mitred members, each brushed along its own length (2026-12-26 fix round: one
       * horizontal grain ran across the stiles) */
      var bc = brushedFrame(1024, 1024, { color: '#56636E', contrast: 0.07, seed: SEED + 2,
        padU: 1024 * pad / bw, padV: 1024 * pad / bh, streaks: 2000,
        grad: { diag: true, stops: [[0, 'rgba(176,190,202,0.6)'], [0.4, 'rgba(96,110,122,0.08)'], [1, 'rgba(4,8,12,0.7)']] } });
      /* the ramp runs from the upper-left corner (canvas top-left) to the lower right */
      var bt = tex(bc); bt.repeat.set(1 / bw, 1 / bh); bt.offset.set(-(x0 - pad) / bw, -(y0 - pad) / bh);
      var bmat = M.bezel.clone(); bmat.map = bt; bmat.needsUpdate = true;
      /* the studio environment is cool, and a 0.72 metal mirrors it: a warm tint and a lower
       * env gain hold the bezel at the palette's steel rather than a saturated blue, so the
       * lenses stay the only saturated light on the panel (o.bezelTint, o.bezelEnv) */
      bmat.color = new THREE.Color(o.bezelTint || '#F2E2D2'); bmat.envMapIntensity = o.bezelEnv != null ? o.bezelEnv : 0.75;
      var bezel = lay(extrude(outer, proud - 3, 3), bmat, 0);
      root.add(bezel);
      /* the dark well floor behind the windows */
      var well = new THREE.Mesh(new THREE.PlaneGeometry(gw + 4, gh + 4), M.well);
      well.rotation.x = -Math.PI / 2; well.position.y = proud - recess - 4; root.add(well);
      /* the mullion plate: the grid of window frames, each window a beveled square hole */
      var mshape = rrect(x0, y0, gw, gh, 2);
      var lenses = [];
      for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
        var lx = x0 + c * P + (P - L) / 2, ly = y0 + (rows - 1 - r) * P + (P - L) / 2;
        mshape.holes.push(holePath(lx, ly, L, L, 3));
      }
      var mull = lay(extrude(mshape, recess - 1.5, 1.2), M.mullion, proud - recess - 1.2);
      root.add(mull);
      /* the windows */
      var dGeo = new THREE.PlaneGeometry(L - 2, L - 2);
      var bGeo = new THREE.PlaneGeometry(L * 0.556, Math.max(3, L * 0.074));
      var gGeo = new THREE.PlaneGeometry(L - 1, L - 1, 10, 10);
      (function pillow(geo) {     // a shallow domed cover: the glass catches the key as a dot
        var p = geo.attributes.position, h = (L - 1) / 2;
        for (var i = 0; i < p.count; i++) {
          var u = p.getX(i) / h, v = p.getY(i) / h;
          p.setZ(i, 3.2 * (1 - u * u) * (1 - v * v));
        }
        geo.computeVertexNormals();
      })(gGeo);
      /* lit windows: glass in a recess (lensLit), never the bare diffuser */
      M._lens = M._lens || {};
      function lensMat(s) {
        if (!M._lens[s]) M._lens[s] = new THREE.MeshBasicMaterial({ map: tex(lensLit(s, 128, { rim: o.rim })), toneMapped: false });
        return M._lens[s];
      }
      var idx = 0;
      for (r = 0; r < rows; r++) for (c = 0; c < cols; c++, idx++) {
        var s = st[idx] || 'off';
        var wx = x0 + c * P + P / 2, wy = y0 + (rows - 1 - r) * P + P / 2;
        var d = new THREE.Mesh(dGeo, s === 'off' ? M.off : lensMat(s));
        d.rotation.x = -Math.PI / 2; d.position.set(wx, proud - recess - 3, -wy);
        d.castShadow = false; d.receiveShadow = s === 'off';
        root.add(d);
        if (s === 'gold') {
          var bar = new THREE.Mesh(bGeo, M.bar);
          bar.rotation.x = -Math.PI / 2; bar.position.set(wx, proud - recess - 2.7, -wy);
          root.add(bar);
        }
        var gl = new THREE.Mesh(gGeo, M.glass);
        gl.rotation.x = -Math.PI / 2; gl.position.set(wx, proud - recess - 2.2, -wy);
        root.add(gl);
        lenses.push({ x: o.cx + wx, z: o.cz - wy, y: proud - recess - 3, state: s, row: r, col: c });
      }
      /* four corner screws in the bezel: a domed head with a slot */
      var sgeo = new THREE.SphereGeometry(6, 28, 12, 0, Math.PI * 2, 0, Math.PI / 2);
      [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(function (k, i) {
        var hx = k[0] * (gw / 2 + pad / 2), hy = k[1] * (gh / 2 + pad / 2);
        var head = new THREE.Mesh(sgeo, M.screw);
        head.scale.y = 0.45; head.position.set(hx, proud, -hy); root.add(head);
        var slot = new THREE.Mesh(new THREE.BoxGeometry(10, 1.2, 1.6), M.slot);
        slot.position.set(hx, proud + 2.4, -hy); slot.rotation.y = 0.5 + i * 0.7; root.add(slot);
      });
      AKT.add(R, root);
      /* glass never casts, and the emissive windows stay out of the shadow pass */
      root.traverse(function (k) {
        if (k.isMesh && (k.material.isMeshBasicMaterial)) {
          k.castShadow = false; k.receiveShadow = false;
        }
      });
      return { group: root, bezel: bezel, mullion: mull, lenses: lenses,
               rect: { x0: o.cx + x0 - pad, x1: o.cx - x0 + pad, z0: o.cz + y0 - pad, z1: o.cz - y0 + pad } };
    };

    /* An access cover on the console face (2026-12-26 fix round): a 2 mm groove around a
     * rounded rectangle, dark in its floor with a lit lip on the right and lower walls (the key
     * is upper left), and a domed slotted screw near each corner. World rect {x0, z0, x1, z1}. */
    B.plate = function (R, M, o) {
      var g = new THREE.Group(), w = o.x1 - o.x0, h = o.z1 - o.z0, gw = o.groove || 2;
      g.position.set((o.x0 + o.x1) / 2, 0, (o.z0 + o.z1) / 2);
      var fr = rrect(-w / 2, -h / 2, w, h, 6); fr.holes.push(holePath(-w / 2 + gw, -h / 2 + gw, w - 2 * gw, h - 2 * gw, 5));
      /* groove, louvres and lips are decals on the face: polygon offset, stacked, so the depth
       * test never dithers them against the face or each other */
      var dec = function (m, k) { var c = m.clone(); c.polygonOffset = true; c.polygonOffsetFactor = -k; c.polygonOffsetUnits = -k; return c; };
      var grooveM = M._groove || (M._groove = dec(M.slot, 1));
      var louvM = M._louv || (M._louv = dec(M.slot, 2));
      g.add(lay(new THREE.ShapeGeometry(fr, 8), grooveM, 0.15));
      var lipM = M._lip || (M._lip = dec(new THREE.MeshStandardMaterial({ color: new THREE.Color('#8A97A2'), metalness: 0.6, roughness: 0.4 }), 3));
      var lw = o.lip || 1.1;
      var r1 = new THREE.Mesh(new THREE.PlaneGeometry(lw, h - 2 * gw - 8), lipM);   // right wall
      r1.rotation.x = -Math.PI / 2; r1.position.set(w / 2 - gw + lw / 2 - 0.2, 0.25, 0); g.add(r1);
      var r2 = new THREE.Mesh(new THREE.PlaneGeometry(w - 2 * gw - 8, lw), lipM);   // lower wall
      r2.rotation.x = -Math.PI / 2; r2.position.set(0, 0.25, h / 2 - gw + lw / 2 - 0.2); g.add(r2);
      /* optional ventilation louvres: o.louvres = {n, at (0 top to 1 bottom), pitch, h, w} */
      if (o.louvres) {
        var Lv = o.louvres, lwid = Lv.w || (w - 70), lh = Lv.h || 4, lp = Lv.pitch || 15, n = Lv.n || 8;
        var top = -h / 2 + (Lv.at != null ? Lv.at : 0.62) * h;
        var sl = new THREE.PlaneGeometry(lwid, lh), li = new THREE.PlaneGeometry(lwid - 4, 1.1);
        for (var q = 0; q < n; q++) {
          var zq = top + q * lp;
          var s1 = new THREE.Mesh(sl, louvM); s1.rotation.x = -Math.PI / 2; s1.position.set(0, 0.2, zq); g.add(s1);
          var s2 = new THREE.Mesh(li, lipM); s2.rotation.x = -Math.PI / 2; s2.position.set(0, 0.25, zq + lh / 2 + 0.3); g.add(s2);
        }
      }
      var sgeo = new THREE.SphereGeometry(o.screw || 5, 24, 10, 0, Math.PI * 2, 0, Math.PI / 2), ins = o.inset || 14;
      [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (k, i) {
        var hx = k[0] * (w / 2 - ins), hz = k[1] * (h / 2 - ins);
        var head = new THREE.Mesh(sgeo, M.screw); head.scale.y = 0.45; head.position.set(hx, 0, hz); g.add(head);
        var slot = new THREE.Mesh(new THREE.BoxGeometry((o.screw || 5) * 1.6, 1.0, 1.3), M.slot);
        slot.position.set(hx, (o.screw || 5) * 0.4, hz); slot.rotation.y = 0.3 + i * 0.9; g.add(slot);
      });
      AKT.add(R, g);
      return { group: g };
    };

    /* A perforated horn grille on a dark housing. (x, z) world centre, w x h. */
    B.grille = function (R, M, o) {
      var w = o.w, h = o.h, g = new THREE.Group(); g.position.set(o.x, 0, o.z);
      var hous = lay(extrude(rrect(-w / 2 - 6, -h / 2 - 6, w + 12, h + 12, 5), 5, 1.5), M.grille, 0);
      g.add(hous);
      var inner = new THREE.Mesh(new THREE.PlaneGeometry(w, h), M.housing);
      inner.rotation.x = -Math.PI / 2; inner.position.y = 5.2; g.add(inner);
      var plate = rrect(-w / 2, -h / 2, w, h, 3), pitch = o.pitch || 7, rr = o.hole || 1.6;
      var holes = 0;
      for (var yy = -h / 2 + pitch * 0.75; yy < h / 2 - pitch * 0.5; yy += pitch * 0.866) {
        var odd = Math.round((yy + h / 2) / (pitch * 0.866)) % 2;
        for (var xx = -w / 2 + pitch * (0.75 + 0.5 * odd); xx < w / 2 - pitch * 0.5; xx += pitch) {
          var p = new THREE.Path(); p.absarc(xx, yy, rr, 0, Math.PI * 2, true); plate.holes.push(p); holes++;
        }
      }
      var pm = lay(extrude(plate, 1.6, 0.6), M.grille, 6.2);
      g.add(pm);
      AKT.add(R, g);
      return { group: g, holes: holes, plate: pm };
    };

    /* A 30 mm-class pushbutton: a chrome collar ring and a domed cap standing `proud` mm. */
    B.button = function (R, M, o) {
      var g = new THREE.Group(); g.position.set(o.x, 0, o.z);
      var rc = o.r || 24, rk = o.cap || 17, proud = o.proud || 18;
      var collar = AKT.lathe([[rk + 1.5, 0], [rc, 0], [rc, 3], [rc - 1.5, 6.5], [rk + 3, 8], [rk + 1.5, 8]], M.collar, { segments: 72 });
      g.add(collar);
      var capProfile = [[rk - 0.5, 7], [rk, 7], [rk, proud - 4], [rk * 0.88, proud - 1.6], [rk * 0.55, proud - 0.4], [0.01, proud]];
      var cap = AKT.lathe(capProfile, o.mat || M.cap, { segments: 72 });
      g.add(cap);
      AKT.add(R, g);
      return { group: g, cap: cap, collar: collar };
    };

    /* The manila PROPOSED hang tag on a steel wire. The tag lies a few mm off the face so its
     * cast reads; (x, z) world centre, angle in radians (screen clockwise), holeAt the side of
     * the eyelet ('right' or 'top'). Returns the tag's four screen-math corners for the DOM label. */
    B.tag = function (R, M, o) {
      var w = o.w || 120, h = o.h || 50, ch = Math.min(14, h * 0.3);
      var s = new THREE.Shape();
      /* a shipping tag: clipped corners at the eyelet end (+x) */
      s.moveTo(-w / 2, -h / 2); s.lineTo(w / 2 - ch, -h / 2); s.lineTo(w / 2, -h / 2 + ch);
      s.lineTo(w / 2, h / 2 - ch); s.lineTo(w / 2 - ch, h / 2); s.lineTo(-w / 2, h / 2); s.lineTo(-w / 2, -h / 2);
      var ex = w / 2 - ch - 4;
      var hp = new THREE.Path(); hp.absarc(ex, 0, 3.2, 0, Math.PI * 2, true); s.holes.push(hp);
      var g = new THREE.Group(); g.position.set(o.x, o.lift || 4, o.z); g.rotation.y = -(o.angle || 0);
      var card = lay(extrude(s, 0.5, 0.15), M.manila, 0); g.add(card);
      var eye = new THREE.Mesh(new THREE.TorusGeometry(4.6, 1.3, 12, 36), M.eyelet);
      eye.rotation.x = -Math.PI / 2; eye.position.set(ex, 0.9, 0); g.add(eye);
      AKT.add(R, g);
      g.updateMatrixWorld(true);
      var eyeW = new THREE.Vector3(ex, 0.9, 0).applyMatrix4(g.matrixWorld);
      /* the wire: from the eyelet to the anchor, sagging a little toward the face */
      if (o.anchor) {
        var a = o.anchor, mid = [(eyeW.x + a[0]) / 2, Math.max(eyeW.y, a[1]) + 3, (eyeW.z + a[2]) / 2 + 6];
        var wire = AKT.tube([[eyeW.x, eyeW.y, eyeW.z], mid, a], 0.8, M.wire, { segments: 48, radial: 8 });
        AKT.add(R, wire, { cast: true, receive: false });
      }
      var corners = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(function (p) {
        var v = new THREE.Vector3(p[0], 0.7, -p[1]).applyMatrix4(g.matrixWorld);
        return [v.x, v.y, v.z];
      });
      return { group: g, card: card, eyelet: [eyeW.x, eyeW.y, eyeW.z], corners: corners, text: { w: ex - 10 + w / 2, h: h } };
    };

    /* The deck's key: azimuth 315, elevation 35 over the face, plus a weak front fill so the
     * orthographic frames' vertical bezel faces never print black. */
    B.lights = function (R, o) {
      o = o || {};
      var az = (o.az != null ? o.az : 315) * Math.PI / 180, el = (o.el != null ? o.el : 35) * Math.PI / 180;
      var dir = new THREE.Vector3(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el));
      var key = new THREE.DirectionalLight(new THREE.Color(o.keyColor || '#FFF1DE'), o.key != null ? o.key : 2.6);
      var tgt = o.target || [0, 0, 0];
      key.position.set(tgt[0] + dir.x * 2000, dir.y * 2000, tgt[2] + dir.z * 2000);
      key.target.position.set(tgt[0], 0, tgt[2]);
      key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
      var s = o.shadowSize || 900;
      key.shadow.camera.left = -s; key.shadow.camera.right = s; key.shadow.camera.top = s; key.shadow.camera.bottom = -s;
      key.shadow.camera.near = 100; key.shadow.camera.far = 4200;
      key.shadow.bias = -0.0002; key.shadow.normalBias = 0.6;
      R.scene.add(key); R.scene.add(key.target);
      var fill = new THREE.DirectionalLight(new THREE.Color('#BFD4E6'), o.fill != null ? o.fill : 0.12 * (o.key || 2.6));
      fill.position.set(tgt[0], 2000, tgt[2]); fill.target.position.set(tgt[0], 0, tgt[2]);
      R.scene.add(fill); R.scene.add(fill.target);
      var amb = new THREE.HemisphereLight(new THREE.Color('#9FB3C6'), new THREE.Color('#0A121A'), o.ambient != null ? o.ambient : 0.35);
      R.scene.add(amb);
      return { key: key, fill: fill, amb: amb, dir: dir };
    };

    /* Emissive spill: a short-throw point light over a lit block, so the bezel and desk warm. */
    B.spill = function (R, o) {
      var l = new THREE.PointLight(new THREE.Color(o.color), o.i, o.dist || 520, o.decay != null ? o.decay : 1);
      l.position.set(o.x, o.y || 40, o.z); l.castShadow = false; R.scene.add(l);
      return l;
    };

    /* An orthographic camera on the face, looking down -y, screen up = world -z.
     * scale = world mm per design px; (sx, sy) the screen point where world (wx, wz) lands. */
    B.camera = function (R, o) {
      var k = o.scale || 1, W = R.w, H = R.h;
      var cam = new THREE.OrthographicCamera(-W / 2 * k, W / 2 * k, H / 2 * k, -H / 2 * k, 10, 6000);
      var cx = o.wx - (o.sx - W / 2) * k, cz = o.wz - (o.sy - H / 2) * k;
      cam.up.set(0, 0, -1);
      cam.position.set(cx, 3000, cz); cam.lookAt(cx, 0, cz);
      cam.updateProjectionMatrix(); cam.updateMatrixWorld(true);
      R.camera = cam;
      return { cam: cam, k: k, cx: cx, cz: cz,
               toScreen: function (x, z) { return [W / 2 + (x - cx) / k, H / 2 + (z - cz) / k]; },
               toWorld: function (sx, sy) { return [cx + (sx - W / 2) * k, cz + (sy - H / 2) * k]; } };
    };

    return B;
  }

  /* ======================================================================== 2D
   * panel2d(ctx, o): the same panel, flat. o: {x, y} the grid's top-left in design px; cols,
   * rows, pitch, lens, state[]; pad (bezel); key light from the upper left. Draws, in order: the
   * two-part cast (tight contact + wide ambient, offset down-right), the bezel with a two-step
   * bevel (lit upper-left edge, lee lower-right edge) and brushed grain, the recessed grid floor,
   * every lens as a gradient-solid well with a 2 px inner shadow, lit lenses with a bloom and
   * (gold) the white engraved bar, and a specular dot on every cover. Returns lens centres. */
  function panel2d(ctx, o) {
    var cols = o.cols, rows = o.rows, P = o.pitch, L = o.lens, st = o.state;
    var pad = o.pad != null ? o.pad : Math.round(P * 0.45);
    var gx = o.x, gy = o.y, gw = cols * P, gh = rows * P;
    var bx = gx - pad, by = gy - pad, bw = gw + 2 * pad, bh = gh + 2 * pad, br = Math.max(4, pad * 0.4);
    var rnd = AK.rng(o.seed || SEED);
    function rr(x, y, w, h, r) {
      ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
    }
    /* the cast: wide ambient then tight contact, both offset down-right, as shapes blurred
     * through the canvas shadow (shadowBlur is in bitmap px: the context is 2x, so double it) */
    var sc = (ctx.getTransform ? ctx.getTransform().a : 2) || 2;
    var casts = o.cast || [{ off: 6, blur: 28, a: 0.30 }, { off: 3, blur: 5, a: 0.62 }];
    casts.forEach(function (c) {
      ctx.save();
      ctx.shadowColor = 'rgba(2,5,9,' + c.a + ')'; ctx.shadowBlur = c.blur * sc;
      ctx.shadowOffsetX = c.off * sc; ctx.shadowOffsetY = c.off * 1.3 * sc;
      ctx.fillStyle = '#0E171F'; ctx.beginPath(); rr(bx, by, bw, bh, br); ctx.fill();
      ctx.restore();
    });
    /* bezel body: a brushed steel ramp, lit upper left */
    var bg = ctx.createLinearGradient(bx, by, bx + bw, by + bh);
    bg.addColorStop(0, o.bezelLit || '#5E6C77'); bg.addColorStop(0.5, o.bezelMid || '#3E4B56'); bg.addColorStop(1, o.bezelLee || '#24303A');
    ctx.fillStyle = bg; ctx.beginPath(); rr(bx, by, bw, bh, br); ctx.fill();
    /* brushed grain in the bezel */
    ctx.save(); ctx.beginPath(); rr(bx, by, bw, bh, br); ctx.clip();
    for (var i = 0; i < bh * 1.6; i++) {
      var yy = by + rnd() * bh, a = 0.03 + rnd() * 0.07, v = rnd() < 0.5 ? 255 : 0;
      ctx.strokeStyle = 'rgba(' + v + ',' + v + ',' + v + ',' + a + ')'; ctx.lineWidth = 0.5 + rnd() * 0.8;
      var x1 = bx + rnd() * bw * 0.6;
      ctx.beginPath(); ctx.moveTo(x1, yy); ctx.lineTo(x1 + bw * (0.2 + rnd() * 0.6), yy); ctx.stroke();
    }
    ctx.restore();
    /* two-step bevel: outer lit edge top and left, lee edge bottom and right */
    var bev = Math.max(2, pad * 0.16);
    ctx.lineWidth = bev;
    ctx.strokeStyle = o.bevelLit || '#8E9CA6';
    ctx.beginPath(); ctx.moveTo(bx + br, by + bev / 2); ctx.lineTo(bx + bw - br, by + bev / 2);
    ctx.moveTo(bx + bev / 2, by + br); ctx.lineTo(bx + bev / 2, by + bh - br); ctx.stroke();
    ctx.strokeStyle = o.bevelLee || '#0E171F';
    ctx.beginPath(); ctx.moveTo(bx + br, by + bh - bev / 2); ctx.lineTo(bx + bw - br, by + bh - bev / 2);
    ctx.moveTo(bx + bw - bev / 2, by + br); ctx.lineTo(bx + bw - bev / 2, by + bh - br); ctx.stroke();
    /* the inner step: the grid sits down in the bezel, so its own edge is lee at top-left */
    ctx.fillStyle = '#0B1218'; ctx.fillRect(gx - 2, gy - 2, gw + 4, gh + 4);
    ctx.fillStyle = 'rgba(0,0,0,0.5)'; ctx.fillRect(gx - 2, gy - 2, gw + 4, 3); ctx.fillRect(gx - 2, gy - 2, 3, gh + 4);
    ctx.fillStyle = 'rgba(150,166,178,0.35)'; ctx.fillRect(gx - 2, gy + gh + 1, gw + 4, 1.5); ctx.fillRect(gx + gw + 1, gy - 2, 1.5, gh + 4);
    /* mullions */
    var mg = ctx.createLinearGradient(gx, gy, gx + gw, gy + gh);
    mg.addColorStop(0, '#25313B'); mg.addColorStop(1, '#141D25');
    ctx.fillStyle = mg; ctx.fillRect(gx, gy, gw, gh);
    var centres = [], idx = 0, lr = Math.max(2, L * 0.08);
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++, idx++) {
      var s = st[idx] || 'off';
      var lx = gx + c * P + (P - L) / 2, ly = gy + r * P + (P - L) / 2;
      centres.push([lx + L / 2, ly + L / 2]);
      /* the well */
      var g2;
      if (s === 'off') {
        g2 = ctx.createLinearGradient(lx, ly, lx + L, ly + L);
        g2.addColorStop(0, '#46525C'); g2.addColorStop(0.55, '#38444D'); g2.addColorStop(1, '#2A343C');
      } else {
        var stops = s === 'gold' ? ['#FFE7A0', '#FFC72C', '#D7980F'] : s === 'oxide' ? ['#F08A5E', '#D9542A', '#9C3418'] : ['#F4F8FF', '#D8E0E8', '#A9B5C1'];
        g2 = ctx.createRadialGradient(lx + L * 0.46, ly + L * 0.44, 0, lx + L / 2, ly + L / 2, L * 0.72);
        g2.addColorStop(0, stops[0]); g2.addColorStop(0.55, stops[1]); g2.addColorStop(1, stops[2]);
      }
      ctx.fillStyle = g2; ctx.beginPath(); rr(lx, ly, L, L, lr); ctx.fill();
      /* recess: a 2 px inner shadow along the top and left */
      ctx.save(); ctx.beginPath(); rr(lx, ly, L, L, lr); ctx.clip();
      ctx.fillStyle = s === 'off' ? 'rgba(0,0,0,0.55)' : 'rgba(60,20,0,0.35)';
      ctx.fillRect(lx, ly, L, 2); ctx.fillRect(lx, ly, 2, L);
      ctx.restore();
      if (s === 'gold') {      // the white engraved bar: a lit window differs in SHAPE, not only hue
        ctx.fillStyle = '#FFF8E6';
        ctx.fillRect(lx + L * 0.22, ly + L * 0.46, L * 0.56, Math.max(1.5, L * 0.075));
      }
      /* the cover's specular dot, upper left */
      ctx.fillStyle = s === 'off' ? 'rgba(220,232,242,0.55)' : 'rgba(255,255,255,0.7)';
      ctx.beginPath(); ctx.arc(lx + L * 0.24, ly + L * 0.22, Math.max(0.8, L * 0.055), 0, Math.PI * 2); ctx.fill();
    }
    return { centres: centres, bezel: [bx, by, bw, bh] };
  }

  /* ======================================================================== 2D finishing
   * Painted over a WebGL snapshot (context at 2x, design px), after the 3D pass and before the
   * grade. Added 2026-12-26 pixel round 2: the 3D desk's albedo ramp printed as a neutral black
   * slab darker than the face above it, a directional shadow map printed the bezel's cast as a
   * hard slab, and a 3D access-cover groove read as a hairline UI box. */

  /* desk2d(ctx, o): the sloped desk from the lip down. o: {y0 (top of the desk, under the
   * lip), y1 (default 1350), w (1080), lit, lee, pool: {x, y, r, a, color}, contact: {a, h},
   * leeX (multiply at the right edge, 1 = none), seed}. A sloped desk facing an overhead key is
   * LIGHTER at its lit top than the vertical face above, then falls to lee down the frame. */
  function desk2d(ctx, o) {
    var y0 = o.y0, y1 = o.y1 || 1350, w = o.w || 1080, h = y1 - y0;
    var sc = (ctx.getTransform ? ctx.getTransform().a : 2) || 2;
    var tile = brushed(Math.round(w * sc), Math.round(h * sc), { color: o.lee || PAL.steel, contrast: 0.022,
      streaks: Math.round(h * sc * 5), seed: o.seed || SEED + 9,
      grad: { stops: [[0, o.lit || PAL.steelLit], [0.18, o.mid || '#34424E'], [1, o.lee || PAL.steel]] } });
    ctx.save(); ctx.beginPath(); ctx.rect(0, y0, w, h); ctx.clip();
    ctx.drawImage(tile, 0, y0, w, h);
    /* the overhead-left key pools on the desk's lit half */
    var p = o.pool || { x: 300, y: y0 + 8, r: 380, a: 0.22, color: '106,120,132' };
    ctx.globalCompositeOperation = 'screen';
    var pg = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r);
    pg.addColorStop(0, 'rgba(' + p.color + ',' + p.a + ')'); pg.addColorStop(1, 'rgba(' + p.color + ',0)');
    ctx.fillStyle = pg; ctx.fillRect(0, y0, w, h);
    /* lee toward the right, away from the key */
    ctx.globalCompositeOperation = 'multiply';
    var lx = Math.round(255 * (o.leeX != null ? o.leeX : 0.78));
    var hg = ctx.createLinearGradient(0, 0, w, 0);
    hg.addColorStop(0, '#FFFFFF'); hg.addColorStop(0.35, '#FFFFFF'); hg.addColorStop(1, 'rgb(' + lx + ',' + lx + ',' + lx + ')');
    ctx.fillStyle = hg; ctx.fillRect(0, y0, w, h);
    /* the contact band where the console foot meets the desk */
    ctx.globalCompositeOperation = 'source-over';
    var c = o.contact || { a: 0.5, h: 12 };
    var cg = ctx.createLinearGradient(0, y0, 0, y0 + c.h);
    cg.addColorStop(0, 'rgba(5,9,13,' + c.a + ')'); cg.addColorStop(0.45, 'rgba(5,9,13,' + (c.a * 0.45) + ')'); cg.addColorStop(1, 'rgba(5,9,13,0)');
    ctx.fillStyle = cg; ctx.fillRect(0, y0, w, c.h);
    ctx.restore();
  }

  function rrPath(ctx, x, y, w, h, r) {
    ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  }

  /* cast2d(ctx, rect, o): an object's cast on the face, painted OUTSIDE its own rounded rect
   * so it reads as falling behind it: a tight core plus a wide Gaussian, both down-right.
   * rect [x, y, w, h]; o: {r, core: {dx, dy, blur, a}, wide: {dx, dy, blur, a}, clipOut}. */
  function cast2d(ctx, rect, o) {
    o = o || {};
    var x = rect[0], y = rect[1], w = rect[2], h = rect[3], r = o.r != null ? o.r : 10;
    var sc = (ctx.getTransform ? ctx.getTransform().a : 2) || 2;
    var parts = [o.wide || { dx: 10, dy: 12, blur: 24, a: 0.3 }, o.core || { dx: 3, dy: 4, blur: 4, a: 0.6 }];
    ctx.save();
    ctx.beginPath(); ctx.rect(-50, -50, 2000, 2000); rrPath(ctx, x, y, w, h, r);
    (o.clipOut || []).forEach(function (q) { ctx.rect(q[0], q[1], q[2], q[3]); });
    ctx.clip('evenodd');
    parts.forEach(function (c) {
      ctx.save();
      ctx.shadowColor = 'rgba(3,6,10,' + c.a + ')'; ctx.shadowBlur = c.blur * sc;
      ctx.shadowOffsetX = (c.dx + 4000) * sc; ctx.shadowOffsetY = c.dy * sc;
      ctx.fillStyle = '#000'; ctx.beginPath(); rrPath(ctx, x - 4000, y, w, h, r); ctx.fill();
      ctx.restore();
    });
    ctx.restore();
  }

  /* screw2d: a domed slotted head lit from the upper left, in a dark countersink */
  function screw2d(ctx, x, y, r, ang) {
    ctx.save();
    ctx.fillStyle = 'rgba(3,6,10,0.7)'; ctx.beginPath(); ctx.arc(x + 0.6, y + 0.8, r + 1.2, 0, Math.PI * 2); ctx.fill();
    var g = ctx.createRadialGradient(x - r * 0.4, y - r * 0.45, 0, x, y, r);
    g.addColorStop(0, '#D4DCE2'); g.addColorStop(0.55, '#7D8992'); g.addColorStop(1, '#2C353D');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
    ctx.translate(x, y); ctx.rotate(ang || 0.5);
    ctx.fillStyle = '#0B1015'; ctx.fillRect(-r * 0.8, -0.7, r * 1.6, 1.4);
    ctx.fillStyle = 'rgba(200,212,222,0.45)'; ctx.fillRect(-r * 0.8, 0.7, r * 1.6, 0.6);
    ctx.restore();
  }

  /* plate2d(ctx, o): a screwed steel plate on the face. o: {x, y, w, h, r, lit, lee (face grade
   * upper left to lower right), bevelLit, bevelLee, bevel (1.5), cast {dx, dy, blur, a},
   * screws: [[x, y]], seed}. Returns the face rect. */
  function plate2d(ctx, o) {
    var x = o.x, y = o.y, w = o.w, h = o.h, r = o.r != null ? o.r : 6, bv = o.bevel || 1.5;
    var sc = (ctx.getTransform ? ctx.getTransform().a : 2) || 2;
    var c = o.cast || { dx: 6, dy: 8, blur: 14, a: 0.5 };
    cast2d(ctx, [x, y, w, h], { r: r, wide: c, core: { dx: 1.5, dy: 2, blur: 3, a: 0.55 } });
    var tile = brushed(Math.round(w * sc), Math.round(h * sc), { color: o.lee || '#141E27', contrast: 0.018,
      streaks: Math.round(h * sc * 1.6), seed: o.seed || SEED + 11,
      grad: { diag: true, stops: [[0, o.lit || '#2A3844'], [1, o.lee || '#141E27']] } });
    ctx.save(); ctx.beginPath(); rrPath(ctx, x, y, w, h, r); ctx.clip();
    ctx.drawImage(tile, x, y, w, h);
    ctx.restore();
    /* two-tone bevel: lit top and left, lee bottom and right */
    ctx.save(); ctx.lineWidth = bv;
    ctx.strokeStyle = o.bevelLee || '#05090D';
    ctx.beginPath(); ctx.moveTo(x + w - bv / 2, y + r); ctx.lineTo(x + w - bv / 2, y + h - r);
    ctx.arcTo(x + w - bv / 2, y + h - bv / 2, x + w - r, y + h - bv / 2, r - bv / 2); ctx.lineTo(x + r, y + h - bv / 2); ctx.stroke();
    ctx.strokeStyle = o.bevelLit || '#6A7884';
    ctx.beginPath(); ctx.moveTo(x + bv / 2, y + h - r); ctx.lineTo(x + bv / 2, y + r);
    ctx.arcTo(x + bv / 2, y + bv / 2, x + r, y + bv / 2, r - bv / 2); ctx.lineTo(x + w - r, y + bv / 2); ctx.stroke();
    ctx.restore();
    (o.screws || []).forEach(function (s, i) { screw2d(ctx, s[0], s[1], o.screwR || 5, 0.4 + i * 0.9); });
    return [x, y, w, h];
  }

  /* groove2d(ctx, pts): an engraved line, a dark 2 px floor with a lit lower/right lip */
  function groove2d(ctx, pts, o) {
    o = o || {};
    ctx.save(); ctx.lineCap = 'butt'; ctx.lineJoin = 'miter';
    var path = function (dx, dy) { ctx.beginPath(); pts.forEach(function (p, i) { if (i) ctx.lineTo(p[0] + dx, p[1] + dy); else ctx.moveTo(p[0] + dx, p[1] + dy); }); };
    ctx.strokeStyle = o.lip || 'rgba(150,166,178,0.55)'; ctx.lineWidth = 1; path(1.2, 1.2); ctx.stroke();
    ctx.strokeStyle = o.floor || '#05090D'; ctx.lineWidth = o.w || 2; path(0, 0); ctx.stroke();
    ctx.restore();
  }

  global.AKANN = { PAL: PAL, SEED: SEED, states: states, count: count, brushed: brushed,
                   brushedFrame: brushedFrame, lensLit: lensLit,
                   diffuser: diffuser, three: three, panel2d: panel2d,
                   desk2d: desk2d, cast2d: cast2d, plate2d: plate2d, screw2d: screw2d, groove2d: groove2d };
})(typeof window !== 'undefined' ? window : globalThis);

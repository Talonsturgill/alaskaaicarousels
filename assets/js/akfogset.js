/* akfogset.js -- one outdoor set for No.134 (2026-12-06), the ice-fog pad.
 *
 * A snow pad at the edge of an Interior Alaska town at night: a sealed data
 * hall (12 x 3.2 x 4 m), a ring of twelve survey stakes with lanterns
 * lettered A to L at radius 14 m, a perimeter fence of 180 posts on an
 * ellipse (36 x 31 m semi-axes), a gate on the south side, one sodium mast,
 * and a surveying instrument that always stands OUTSIDE the fence.
 *
 * It holds the WORLD only: coordinates, a 3D builder for akthree frames and a
 * pinhole projector for Canvas 2D frames, so every frame of the deck shows the
 * same place. It draws no slide. Each slide composes its own picture.
 *
 *   FOGSET.world            constants
 *   FOGSET.stakes()         [{letter, x, z, angle}]  A at north, clockwise
 *   FOGSET.posts()          [{x, z, i}] 180 posts, i = 0 at the gate
 *   FOGSET.camera(o)        {from, look, fov, w, h} -> pinhole for 2D frames
 *   FOGSET.build(THREE, AKT, R, state)  adds the set to an akthree scene
 *       state: {lit: 0..12, door: radians, gateLamp: bool, instrument: bool}
 */
(function (global) {
  "use strict";
  var W = {
    hall: { w: 12, h: 3.2, d: 4, x: 0, z: 0 },
    ringR: 14,
    fence: { a: 36, b: 31, n: 180 },
    gateAngle: Math.PI / 2,            // south (+z), where the gate stands
    mast: [12, 9, -10],
    instrument: [0, 0, -36],           // outside the fence ellipse (checked)
    letters: "ABCDEFGHIJKL"
  };

  function stakes() {
    var out = [];
    for (var i = 0; i < 12; i++) {
      var ang = -Math.PI / 2 + i * Math.PI / 6;   // A at north (-z), clockwise
      out.push({ letter: W.letters[i], angle: ang,
                 x: W.ringR * Math.cos(ang), z: W.ringR * Math.sin(ang) });
    }
    return out;
  }

  function posts() {
    var out = [], n = W.fence.n;
    for (var i = 0; i < n; i++) {
      var t = W.gateAngle + i * 2 * Math.PI / n;
      out.push({ i: i, x: W.fence.a * Math.cos(t), z: W.fence.b * Math.sin(t) });
    }
    return out;
  }

  function insideFence(x, z) {
    return (x * x) / (W.fence.a * W.fence.a) + (z * z) / (W.fence.b * W.fence.b) < 1;
  }
  if (insideFence(W.instrument[0], W.instrument[2])) {
    throw new Error("akfogset: the instrument must stand outside the fence");
  }

  /* A pinhole camera for 2D frames: same convention as three.js lookAt
   * (y up), returns screen px in a w x h frame. */
  function camera(o) {
    var f = o.from, l = o.look, w = o.w || 1080, h = o.h || 1350;
    var fz = [l[0] - f[0], l[1] - f[1], l[2] - f[2]];
    var n = Math.hypot(fz[0], fz[1], fz[2]); fz = fz.map(function (v) { return v / n; });
    var up = [0, 1, 0];
    var rx = [fz[1] * up[2] - fz[2] * up[1], fz[2] * up[0] - fz[0] * up[2], fz[0] * up[1] - fz[1] * up[0]];
    n = Math.hypot(rx[0], rx[1], rx[2]); rx = rx.map(function (v) { return v / n; });
    var uy = [rx[1] * fz[2] - rx[2] * fz[1], rx[2] * fz[0] - rx[0] * fz[2], rx[0] * fz[1] - rx[1] * fz[0]];
    var fl = (h / 2) / Math.tan((o.fov || 50) * Math.PI / 360);
    return function (x, y, z) {
      var d = [x - f[0], y - f[1], z - f[2]];
      var cz = d[0] * fz[0] + d[1] * fz[1] + d[2] * fz[2];
      var cx = d[0] * rx[0] + d[1] * rx[1] + d[2] * rx[2];
      var cy = d[0] * uy[0] + d[1] * uy[1] + d[2] * uy[2];
      return { x: w / 2 + fl * cx / cz, y: h / 2 - fl * cy / cz, depth: cz, s: fl / cz };
    };
  }

  /* The 3D set. Materials stay PBR; flag gold is never a lit material here
   * (MeshBasic, toneMapped false), per the deck's ink law. */
  function build(THREE, AKT, R, st) {
    st = st || {};
    var g = new THREE.Group();
    var steel = new THREE.MeshStandardMaterial({ color: 0x1a1f26, roughness: 0.52, metalness: 0.55 });
    var steelLip = new THREE.MeshStandardMaterial({ color: 0x3c444f, roughness: 0.45, metalness: 0.6 });
    var louvreM = new THREE.MeshStandardMaterial({ color: 0x0c0f13, roughness: 0.7, metalness: 0.3 });
    var hw = W.hall.w, hh = W.hall.h, hd = W.hall.d;
    var hall = new THREE.Mesh(new THREE.BoxGeometry(hw, hh, hd), steel);
    hall.position.set(W.hall.x, hh / 2 + 0.004, W.hall.z); g.add(hall);
    var roof = new THREE.Mesh(new THREE.BoxGeometry(hw + 0.3, 0.18, hd + 0.3), steelLip);
    roof.position.set(W.hall.x, hh + 0.09, W.hall.z); g.add(roof);
    var plinth = new THREE.Mesh(new THREE.BoxGeometry(hw + 0.4, 0.22, hd + 0.4),
      new THREE.MeshStandardMaterial({ color: 0x5a5e63, roughness: 0.9 }));
    plinth.position.set(W.hall.x, 0.11, W.hall.z); g.add(plinth);
    // louvre bands on the south face (+z) and the west end (-x), offset outboard
    for (var i = 0; i < 6; i++) {
      var lv = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.9, 0.06), louvreM);
      lv.position.set(-4.6 + i * 1.5 + (i > 2 ? 1.4 : 0), 2.2, hd / 2 + 0.035); g.add(lv);
      for (var k = 0; k < 6; k++) {
        var slat = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.03, 0.05), steelLip);
        slat.position.set(lv.position.x, 1.84 + k * 0.14, hd / 2 + 0.07); g.add(slat);
      }
    }
    for (var j = 0; j < 3; j++) {
      var cool = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.5, 1.2), steelLip);
      cool.position.set(-3.5 + j * 3.2, hh + 0.43, 0); g.add(cool);
    }
    // the door on the south face, hinge on its left edge, opened by st.door
    var doorPivot = new THREE.Group();
    doorPivot.position.set(1.2, 0.22, hd / 2 + 0.02);
    var door = new THREE.Mesh(new THREE.BoxGeometry(1.1, 2.2, 0.08), new THREE.MeshStandardMaterial({ color: 0x55606c, roughness: 0.4, metalness: 0.6 }));
    door.position.set(0.55, 1.1, 0.04); doorPivot.add(door);
    doorPivot.rotation.y = -(st.door || 0); g.add(doorPivot);
    if (st.door) {
      var glowM = new THREE.MeshBasicMaterial({ color: 0xffb46a, toneMapped: false });
      glowM.color.multiplyScalar(1.6);
      var glow = new THREE.Mesh(new THREE.PlaneGeometry(1.04, 2.16), glowM);
      var jamb = new THREE.Mesh(new THREE.BoxGeometry(1.24, 2.3, 0.05), new THREE.MeshStandardMaterial({ color: 0x6a5a48, roughness: 0.5, metalness: 0.5 }));
      jamb.position.set(1.2 + 0.55, 0.22 + 1.12, hd / 2 + 0.004); g.add(jamb);
      glow.position.set(1.2 + 0.55, 0.22 + 1.1, hd / 2 + 0.012); g.add(glow);
      var spot = new THREE.SpotLight(0xffb46a, st.doorLight || 60, 26, 0.55, 0.7, 1.6);
      spot.position.set(1.75, 2.1, hd / 2 + 0.35);
      spot.target.position.set(0.2, 0, hd / 2 + 8);
      spot.castShadow = true; spot.shadow.mapSize.set(1024, 1024);
      g.add(spot); g.add(spot.target);
    }
    // stakes and lanterns
    var stakeM = new THREE.MeshStandardMaterial({ color: 0x6b5a44, roughness: 0.85 });
    var lampOff = new THREE.MeshStandardMaterial({ color: 0x4a5462, roughness: 0.35, metalness: 0.2, emissive: 0x34445a, emissiveIntensity: 1.0 });
    var lit = st.lit || 0;
    stakes().forEach(function (s, idx) {
      var p = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.07, 1.3, 10), stakeM);
      p.position.set(s.x, 0.65, s.z); g.add(p);
      var on = (st.litSet ? st.litSet.indexOf(s.letter) >= 0 : idx < lit);
      var lm = on ? new THREE.MeshBasicMaterial({ color: 0xffd9a0, toneMapped: false }) : lampOff;
      var lamp = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.34, 0.26), on ? lm : new THREE.MeshStandardMaterial({ color: 0x2a3440, roughness: 0.12, metalness: 0.3, emissive: 0x1c2430 }));
      lamp.position.set(s.x, 1.45, s.z); g.add(lamp);
      var frameM = new THREE.MeshStandardMaterial({ color: 0x15181d, roughness: 0.5, metalness: 0.7 });
      [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (c) { var bar = new THREE.Mesh(new THREE.BoxGeometry(0.035, 0.4, 0.035), frameM); bar.position.set(s.x + c[0] * 0.15, 1.45, s.z + c[1] * 0.15); g.add(bar); });
      var base = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.05, 0.34), frameM); base.position.set(s.x, 1.27, s.z); g.add(base);
      var cap = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.05, 0.3), steelLip);
      cap.position.set(s.x, 1.62, s.z); g.add(cap);
      if (on && st.lanternLight !== false) {
        var pl = new THREE.PointLight(0xffc98a, st.lanternI || 3, 6, 2);
        pl.position.set(s.x, 1.5, s.z); g.add(pl);
      }
    });
    // fence posts and two rails
    var postM = new THREE.MeshStandardMaterial({ color: 0x4a4038, roughness: 0.9 });
    var postGeo = new THREE.CylinderGeometry(0.07, 0.08, 1.4, 8);
    posts().forEach(function (q) {
      if (q.i === 0) return;            // the gate stands in post 0's place
      var m = new THREE.Mesh(postGeo, postM); m.position.set(q.x, 0.7, q.z); g.add(m);
    });
    // mast
    var mastM = new THREE.MeshStandardMaterial({ color: 0x2a3038, roughness: 0.6, metalness: 0.5 });
    var mast = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.16, W.mast[1], 10), mastM);
    mast.position.set(W.mast[0], W.mast[1] / 2, W.mast[2]); g.add(mast);
    var head = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.2, 0.4),
      new THREE.MeshBasicMaterial({ color: 0xffa860, toneMapped: false }));
    head.position.set(W.mast[0] - 0.5, W.mast[1], W.mast[2]); g.add(head);
    // gate post and lamp at post 0
    var gp = posts()[0];
    var gate = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.13, 2.4, 12), mastM);
    gate.position.set(gp.x, 1.2, gp.z); if (st.gate !== false) g.add(gate);
    var glass = new THREE.Mesh(new THREE.SphereGeometry(0.16, 16, 12),
      st.gateLamp ? new THREE.MeshBasicMaterial({ color: 0xffc72c, toneMapped: false }) : lampOff);
    glass.position.set(gp.x, 2.55, gp.z); if (st.gate !== false) g.add(glass);
    // the instrument on its tripod, outside the fence
    if (st.instrument !== false) {
      var ix = W.instrument[0], iz = W.instrument[2];
      var legM = new THREE.MeshStandardMaterial({ color: 0x8a8f96, roughness: 0.5, metalness: 0.6 });
      for (var t = 0; t < 3; t++) {
        var a = t * 2 * Math.PI / 3;
        var leg = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.03, 1.6, 6), legM);
        leg.position.set(ix + 0.32 * Math.cos(a), 0.75, iz + 0.32 * Math.sin(a));
        leg.rotation.set(0.38 * Math.sin(a), 0, -0.38 * Math.cos(a)); g.add(leg);
      }
      var instr = new THREE.Mesh(new THREE.BoxGeometry(0.28, 0.34, 0.22),
        new THREE.MeshBasicMaterial({ color: 0x5ac8f0, toneMapped: false }));
      instr.position.set(ix, 1.68, iz); g.add(instr);
    }
    AKT.add(R, g);
    return { group: g, hall: hall, door: doorPivot, gatePos: [gp.x, 2.55, gp.z] };
  }

  global.FOGSET = { world: W, stakes: stakes, posts: posts, camera: camera,
                    build: build, insideFence: insideFence };
})(typeof window !== "undefined" ? window : this);

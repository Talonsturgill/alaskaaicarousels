/* akdome.js — THE DOME TO THE DESK: an EM camera dome on a pollock trawler (No.136, 2026-12-08).
 *
 * ES module, imported beside akthree.js:
 *   const THREE  = await import('@@ASSETS@@/js/three.module.min.js');
 *   const AKT    = (await import('@@ASSETS@@/js/akthree.js')).init(THREE);
 *   const EMDOME = (await import('@@ASSETS@@/js/akdome.js')).init(THREE, AKT);
 *
 * What the GPU frames share, so the dome is the same dome and the boat the same boat:
 *   - EMDOME.dome(o)      a marine EM camera: cast housing, glass hemisphere, a lens inside, a mount plate
 *   - EMDOME.pipe(a,b,r)  a painted steel tube between two points
 *   - EMDOME.aframe(o)    the stern gantry, an A-frame of two legs and a crossbar
 *   - EMDOME.reel(o)      a trawl net reel (drum and flanges) with net wound on it
 *   - EMDOME.trawler(o)   a stern trawler: hull, wheelhouse, mast, gantry, dome at the crossbar
 *   - EMDOME.cable(pts,r) the dome's data cable as a sagging tube
 *   - EMDOME.rng(seed)    the seeded generator every scatter uses
 * World units are metres. +y up. Each slide frames its own camera and writes its own type.
 * Deterministic: no Math.random().
 */
export function init(THREE, AKT) {
  const E = {};
  E.RED = 0x7a2e26; E.STEEL = 0x9aa6ae; E.WHITE = 0xdce6ea; E.HOUSING = 0x5f6a72; E.SEA = 0x2e3d3f;

  E.rng = function (seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };

  // Paint wear as a canvas texture: a base colour with seeded streaks and chips.
  E.wornTexture = function (hex, seed, o) {
    o = o || {};
    const W = 512, H = 512, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const cx = cv.getContext('2d'); const r = E.rng(seed || 7);
    const c = new THREE.Color(hex);
    cx.fillStyle = '#' + c.getHexString(); cx.fillRect(0, 0, W, H);
    for (let i = 0; i < (o.streaks || 60); i++) {           // rust and salt runs, vertical
      const x = r() * W, y = r() * H * 0.6, h = 40 + r() * 220, w = 1 + r() * 4;
      const g = cx.createLinearGradient(x, y, x, y + h);
      const a = 0.05 + r() * 0.14;
      g.addColorStop(0, `rgba(${o.streak || '60,34,24'},${a})`); g.addColorStop(1, 'rgba(0,0,0,0)');
      cx.fillStyle = g; cx.fillRect(x, y, w, h);
    }
    for (let i = 0; i < (o.chips || 90); i++) {             // chipped paint, lighter primer under
      const x = r() * W, y = r() * H, s = 1 + r() * 5;
      cx.fillStyle = `rgba(${o.chip || '200,200,196'},${0.08 + r() * 0.18})`;
      cx.beginPath(); cx.ellipse(x, y, s, s * (0.4 + r() * 0.8), r() * 3, 0, Math.PI * 2); cx.fill();
    }
    const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
    return t;
  };

  E.paint = function (hex, seed, o) {
    o = o || {};
    return new THREE.MeshStandardMaterial({ map: E.wornTexture(hex, seed, o), roughness: o.roughness != null ? o.roughness : 0.58,
      metalness: o.metalness != null ? o.metalness : 0.25, envMapIntensity: o.env != null ? o.env : 0.8 });
  };

  // A painted tube from a to b, radius r.
  E.pipe = function (a, b, r, mat) {
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b);
    const len = A.distanceTo(B);
    const geo = new THREE.CylinderGeometry(r, r, len, 40, 1);
    const m = new THREE.Mesh(geo, mat);
    m.position.copy(A).add(B).multiplyScalar(0.5);
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize());
    return m;
  };

  // The EM camera. Origin at the centre of the mount plate's back face; the dome hangs below (-y).
  // o.scale scales everything (1 = a 0.16 m dome).
  E.dome = function (o) {
    o = o || {};
    const g = new THREE.Group();
    const housingMat = new THREE.MeshStandardMaterial({ color: o.housing || E.HOUSING, roughness: 0.42, metalness: 0.6, envMapIntensity: 1.4 });
    // mount plate with four bolt heads
    const plate = AKT.extrude([[-0.13, -0.13], [0.13, -0.13], [0.13, 0.13], [-0.13, 0.13]], 0.012,
      new THREE.MeshStandardMaterial({ color: 0x8a959c, roughness: 0.5, metalness: 0.7, envMapIntensity: 1.2 }),
      { bevelThickness: 0.003, bevelSize: 0.003 });
    plate.rotation.x = Math.PI / 2; plate.position.y = 0.012; g.add(plate);
    const boltMat = new THREE.MeshStandardMaterial({ color: 0xb8c2c8, roughness: 0.3, metalness: 0.9, envMapIntensity: 1.6 });
    for (const [x, z] of [[-0.1, -0.1], [0.1, -0.1], [0.1, 0.1], [-0.1, 0.1]]) {
      const b = new THREE.Mesh(new THREE.CylinderGeometry(0.011, 0.011, 0.008, 6), boltMat);
      b.position.set(x, -0.004, z); g.add(b);
    }
    // turned housing: a lathe profile, waist then a lip that holds the glass
    const prof = [[0.001, 0], [0.105, 0], [0.112, -0.01], [0.112, -0.055], [0.12, -0.062], [0.122, -0.075], [0.112, -0.08], [0.001, -0.08]];
    const housing = AKT.lathe(prof, housingMat, { segments: 96 }); g.add(housing);
    // lens barrel inside the glass
    const lensBody = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.046, 0.06, 48),
      new THREE.MeshStandardMaterial({ color: 0x101418, roughness: 0.35, metalness: 0.5 }));
    lensBody.position.y = -0.11; lensBody.rotation.x = (o.lensTilt != null ? o.lensTilt : 0.5); g.add(lensBody);
    const lensGlass = new THREE.Mesh(new THREE.CircleGeometry(0.03, 48),
      new THREE.MeshStandardMaterial({ color: 0x0a1a24, roughness: 0.05, metalness: 0.2, envMapIntensity: 3.0 }));
    lensGlass.position.set(0, -0.11 - 0.03 * Math.cos(lensBody.rotation.x), 0.03 * Math.sin(lensBody.rotation.x));
    lensGlass.rotation.x = Math.PI / 2 + lensBody.rotation.x; g.add(lensGlass);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.034, 0.004, 12, 64),
      new THREE.MeshStandardMaterial({ color: 0x3a4248, roughness: 0.3, metalness: 0.8 }));
    ring.position.copy(lensGlass.position); ring.rotation.copy(lensGlass.rotation); g.add(ring);
    // status LED (a small cool point, not gold)
    const led = new THREE.Mesh(new THREE.SphereGeometry(0.004, 12, 8), AKT.mat.emissive(0x6fe3ff, 2.5));
    led.position.set(0.09, -0.068, 0.07); g.add(led);
    // the glass hemisphere
    const glass = new THREE.Mesh(new THREE.SphereGeometry(0.11, 96, 48, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2),
      AKT.mat.glass({ envMapIntensity: 3.2, opacity: 0.24 }));
    glass.position.y = -0.074; g.add(glass);
    g.userData.glass = glass; g.userData.housing = housing; g.userData.lens = lensGlass;
    const s = o.scale || 1; g.scale.setScalar(s);
    return g;
  };

  // Spray beads on the glass: small clear spheres on the hemisphere, seeded.
  E.beads = function (dome, n, seed) {
    const r = E.rng(seed || 3);
    const mat = AKT.mat.glass({ opacity: 0.34, envMapIntensity: 3.0 });
    const grp = new THREE.Group();
    for (let i = 0; i < n; i++) {
      const th = r() * Math.PI * 2, ph = 0.35 + r() * 1.1;          // below the equator
      const rad = 0.111;
      const b = new THREE.Mesh(new THREE.SphereGeometry(0.0015 + r() * 0.0025, 10, 8), mat);
      b.position.set(Math.sin(ph) * Math.cos(th) * rad, -0.074 - Math.cos(ph) * rad, Math.sin(ph) * Math.sin(th) * rad);
      b.scale.y = 0.7; grp.add(b);
    }
    dome.add(grp); return grp;
  };

  E.cable = function (pts, r, color) {
    return AKT.tube(pts, r || 0.008, new THREE.MeshStandardMaterial({ color: color || 0x15191c, roughness: 0.55, metalness: 0.1 }),
      { segments: 160, radial: 14 });
  };

  // The stern A-frame: two legs from the deck to a crossbar at height h, span w, painted red.
  E.aframe = function (o) {
    o = o || {}; const w = o.w || 6, h = o.h || 5.5, r = o.r || 0.16;
    const mat = E.paint(o.color || E.RED, o.seed || 11, { roughness: 0.55, metalness: 0.2 });
    const g = new THREE.Group();
    g.add(E.pipe([-w / 2, 0, 0.4], [-w / 2 + 0.25, h, 0], r, mat));
    g.add(E.pipe([w / 2, 0, 0.4], [w / 2 - 0.25, h, 0], r, mat));
    g.add(E.pipe([-w / 2 + 0.2, h, 0], [w / 2 - 0.2, h, 0], r * 1.15, mat));
    // diagonal braces back to the deck
    g.add(E.pipe([-w / 2 + 0.25, h * 0.92, 0], [-w / 2 + 0.6, 0, -2.0], r * 0.7, mat));
    g.add(E.pipe([w / 2 - 0.25, h * 0.92, 0], [w / 2 - 0.6, 0, -2.0], r * 0.7, mat));
    // sheave block at the crossbar centre
    const sheave = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.07, 16, 48),
      new THREE.MeshStandardMaterial({ color: 0x3b4146, roughness: 0.45, metalness: 0.7, envMapIntensity: 1.2 }));
    sheave.position.set(0, h - 0.45, 0.1); g.add(sheave);
    g.userData.crossbar = { y: h, r: r * 1.15 };
    return g;
  };

  // Net reel: a drum between two flanges, axis along x; net wound as a rough band.
  E.reel = function (o) {
    o = o || {}; const L = o.len || 3.6, R = o.r || 0.9;
    const g = new THREE.Group();
    const steel = E.paint(0x55606a, o.seed || 21, { roughness: 0.6, metalness: 0.4, chip: '150,160,165' });
    for (const s of [-1, 1]) {
      const f = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.25, R * 1.25, 0.08, 64), steel);
      f.rotation.z = Math.PI / 2; f.position.x = s * L / 2; g.add(f);
    }
    // wound net: a lumpy cylinder in green twine
    const netGeo = new THREE.CylinderGeometry(R, R, L * 0.96, 96, 24, false);
    const pos = netGeo.attributes.position; const rr = E.rng(o.seed || 21);
    const bump = []; for (let i = 0; i < 64; i++) bump.push(rr());
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
      const a = Math.atan2(z, x), k = 1 + 0.05 * Math.sin(a * 9 + y * 3) + 0.035 * bump[(Math.floor((a + 4) * 8) + Math.floor(y * 6) + 64) % 64];
      pos.setX(i, x * k); pos.setZ(i, z * k);
    }
    netGeo.computeVertexNormals();
    const net = new THREE.Mesh(netGeo, new THREE.MeshStandardMaterial({ color: 0x3f5a46, roughness: 0.92, metalness: 0 }));
    net.rotation.z = Math.PI / 2; g.add(net);
    return g;
  };

  // A stern trawler, bow toward -x, stern toward +x, length about 40 m. Waterline at y = 0.
  E.trawler = function (o) {
    o = o || {};
    const g = new THREE.Group();
    const L = 40, B = 10, D = 4.2;
    const hullMat = E.paint(o.hull || E.RED, o.seed || 31, { roughness: 0.5, metalness: 0.2, streaks: 120 });
    // hull plan outline, extruded downward then shaped: a pointed bow, a square stern
    const half = [];
    for (let i = 0; i <= 24; i++) { const t = i / 24; const x = -L / 2 + t * L;
      const w = t < 0.32 ? B / 2 * Math.sin((t / 0.32) * Math.PI / 2) : B / 2; half.push([x, w]); }
    const outline = half.map(([x, w]) => [x, w]).concat(half.slice().reverse().map(([x, w]) => [x, -w]));
    const hull = AKT.extrude(outline, D + 2.0, hullMat, { bevelThickness: 0.25, bevelSize: 0.25, bevelSegments: 4 });
    hull.rotation.x = -Math.PI / 2; hull.position.y = -2.0; g.add(hull);
    // waterline boot-top band, dark
    const boot = AKT.extrude(outline.map(([x, y]) => [x * 1.002, y * 1.01]), 0.55,
      new THREE.MeshStandardMaterial({ color: 0x1c2024, roughness: 0.7 }), { bevelThickness: 0.05, bevelSize: 0.05 });
    boot.rotation.x = -Math.PI / 2; boot.position.y = -0.3; g.add(boot);
    // deck
    const deck = AKT.extrude(outline.map(([x, y]) => [x * 0.98, y * 0.95]), 0.15,
      new THREE.MeshStandardMaterial({ color: 0x6d777e, roughness: 0.7, metalness: 0.3 }), { bevel: false });
    deck.rotation.x = -Math.PI / 2; deck.position.y = D + 0.01; g.add(deck);
    // bulwark rail along the sides
    const railMat = E.paint(o.hull || E.RED, (o.seed || 31) + 1);
    for (const s of [-1, 1]) {
      const rail = new THREE.Mesh(new THREE.BoxGeometry(L * 0.72, 1.0, 0.18), railMat);
      rail.position.set(2.2, D + 0.5, s * (B / 2 - 0.15)); g.add(rail);
    }
    // wheelhouse forward of midships, two tiers, white, with dark windows
    const white = E.paint(E.WHITE, 41, { roughness: 0.5, metalness: 0.1, streak: '90,70,50', chip: '120,120,118', streaks: 40 });
    const house1 = new THREE.Mesh(new THREE.BoxGeometry(9, 3.2, 8.2), white); house1.position.set(-7, D + 1.6, 0); g.add(house1);
    const house2 = new THREE.Mesh(new THREE.BoxGeometry(6, 2.6, 7.4), white); house2.position.set(-7.6, D + 4.5, 0); g.add(house2);
    const winMat = new THREE.MeshStandardMaterial({ color: 0x0c1418, roughness: 0.08, metalness: 0.3, envMapIntensity: 2.0,
      emissive: o.lights ? 0xffd9a0 : 0x000000, emissiveIntensity: o.lights ? 0.9 : 0 });
    for (let i = 0; i < 5; i++) {
      const w = new THREE.Mesh(new THREE.BoxGeometry(0.06, 1.0, 1.1), winMat);
      w.position.set(-10.62, D + 4.7, -2.6 + i * 1.3); g.add(w);
      const ws = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.9, 0.06), winMat);
      ws.position.set(-9.2 + i * 1.1, D + 4.7, 3.72); g.add(ws);
    }
    // mast with a crossarm
    const mastMat = E.paint(0xcfd6da, 51, { metalness: 0.3 });
    g.add(E.pipe([-7.6, D + 5.8, 0], [-7.6, D + 12.5, 0], 0.18, mastMat));
    g.add(E.pipe([-7.6, D + 10.4, -2.2], [-7.6, D + 10.4, 2.2], 0.08, mastMat));
    if (o.lights) {
      for (const [y, c] of [[D + 12.6, 0xffffff], [D + 10.5, 0xfff0c0]]) {
        const l = new THREE.Mesh(new THREE.SphereGeometry(0.22, 16, 12), AKT.mat.emissive(c, 4.0));
        l.position.set(-7.6, y, 0); g.add(l);
      }
    }
    // stern gantry, an A-frame across the stern
    const af = E.aframe({ w: B * 0.86, h: 6.2, r: 0.28, seed: 33 });
    af.position.set(L / 2 - 1.2, D, 0); af.rotation.y = Math.PI / 2; g.add(af);
    // the net reel just forward of the gantry
    const reel = E.reel({ len: 4.6, r: 0.95, seed: 35 }); reel.rotation.y = Math.PI / 2;
    reel.position.set(L / 2 - 6.0, D + 1.4, 0); g.add(reel);
    // the dome on the crossbar (big enough to read from a distance only if o.domeScale)
    const dome = E.dome({ scale: o.domeScale || 3.5 });
    dome.position.set(L / 2 - 1.2, D + 6.2 - 0.32, 0); g.add(dome);
    g.userData.dome = dome; g.userData.L = L; g.userData.D = D;
    return g;
  };

  return E;
}

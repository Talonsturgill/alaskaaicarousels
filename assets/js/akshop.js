/* akshop.js — TAB 9: one plywood work bench in a DOT&PF maintenance shop at night (No.135, 2026-12-07).
 *
 * ES module, imported beside akthree.js:
 *   const THREE = await import('@@ASSETS@@/js/three.module.min.js');
 *   const AKT   = (await import('@@ASSETS@@/js/akthree.js')).init(THREE);
 *   const SHOP  = (await import('@@ASSETS@@/js/akshop.js')).init(THREE, AKT);
 *
 * It holds what the GPU frames share so the bench is the same bench on every frame:
 *   - SHOP.plywood(w, h, seed)   a seeded fir plywood canvas (also used flat by 2D frames)
 *   - SHOP.set(R, o)             bench top, pegboard wall, rain window, the hanging work lamp
 *   - SHOP.binder(o)             a three-ring training binder with N divider tabs, one hi-vis
 *   - SHOP.hardhat(o)            a hi-vis lime hard hat with a reflective band
 *   - SHOP.kelvin(k)             lamp colour for a colour temperature
 * World units are metres. The bench top is the plane y = 0, +x right, +z toward the camera.
 * Each slide frames its own camera and writes its own type; nothing here is text.
 * Deterministic: every texture is seeded, no Math.random().
 */
export function init(THREE, AKT) {
  const SHOP = {};
  SHOP.ORANGE = 0xff6a13; SHOP.GALV = 0x8e979e; SHOP.WALL = 0x16222d; SHOP.DARK = 0x0a121a;
  SHOP.PLY = 0xb98a5a; SHOP.PAPER = 0xe9e3d4; SHOP.LIME = 0xc8d400;

  function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  SHOP.rng = rng;

  // Kelvin to sRGB (Tanner Helland's fit), returned as a THREE.Color.
  SHOP.kelvin = function (k) {
    const t = k / 100; let r, g, b;
    if (t <= 66) { r = 255; g = 99.4708025861 * Math.log(t) - 161.1195681661;
      b = t <= 19 ? 0 : 138.5177312231 * Math.log(t - 10) - 305.0447927307; }
    else { r = 329.698727446 * Math.pow(t - 60, -0.1332047592); g = 288.1221695283 * Math.pow(t - 60, -0.0755148492); b = 255; }
    const c = v => Math.max(0, Math.min(255, v)) / 255;
    return new THREE.Color(c(r), c(g), c(b));
  };

  // Fir plywood face: long figured grain, cathedral arches from a warped noise field, seeded.
  // W x H px canvas, grain running along x.
  SHOP.plywood = function (W, H, seed) {
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const cx = cv.getContext('2d'); const r = rng(seed || 1351);
    const G = 256, T = new Float32Array(G * G); for (let i = 0; i < T.length; i++) T[i] = r();
    const sm = t => t * t * t * (t * (t * 6 - 15) + 10);
    const vn = (x, y) => { const xi = Math.floor(x), yi = Math.floor(y), xf = sm(x - xi), yf = sm(y - yi);
      const a = T[((yi & 255) * G) + (xi & 255)], b = T[((yi & 255) * G) + ((xi + 1) & 255)],
            c = T[(((yi + 1) & 255) * G) + (xi & 255)], d = T[(((yi + 1) & 255) * G) + ((xi + 1) & 255)];
      return a + (b - a) * xf + (c - a) * yf + (a - b - c + d) * xf * yf; };
    const fbm = (x, y) => { let v = 0, amp = 0.5, f = 1; for (let o = 0; o < 5; o++) { v += amp * vn(x * f, y * f); f *= 2.03; amp *= 0.5; } return v; };
    const img = cx.createImageData(W, H); const d = img.data;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const u = x / W, v = y / H;
      const warp = fbm(u * 3.0, v * 9.0) * 2.2 + fbm(u * 0.8 + 3.1, v * 2.5) * 3.5;
      const ring = v * 26 + warp * 4.0;
      const fr = ring - Math.floor(ring);
      const late = Math.pow(Math.max(0, Math.sin(fr * Math.PI)), 6);      // latewood bands
      const fleck = fbm(u * 60, v * 400) - 0.5;
      const k = 0.84 - 0.11 * late + 0.05 * fleck + 0.05 * (fbm(u * 2, v * 2) - 0.5);
      const i = (y * W + x) * 4;
      d[i] = 190 * k; d[i + 1] = 142 * k * 0.97; d[i + 2] = 96 * k * 0.9; d[i + 3] = 255;
    }
    cx.putImageData(img, 0, 0);
    return cv;
  };

  // Pegboard: painted masonite with a 25 mm hole pitch.
  function pegboard(W, H, pitchPx) {
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const cx = cv.getContext('2d');
    cx.fillStyle = '#2a3440'; cx.fillRect(0, 0, W, H);
    for (let y = pitchPx / 2; y < H; y += pitchPx) for (let x = pitchPx / 2; x < W; x += pitchPx) {
      cx.fillStyle = '#0b1118'; cx.beginPath(); cx.arc(x, y, pitchPx * 0.16, 0, 6.283); cx.fill();
      cx.fillStyle = 'rgba(200,214,226,0.10)'; cx.beginPath(); cx.arc(x, y + pitchPx * 0.05, pitchPx * 0.16, 0.1, 3.0); cx.fill();
    }
    return cv;
  }

  // Rain glass: dark channel and spruce ridge beyond, drops and runnels, seeded.
  SHOP.rainGlass = function (W, H, seed) {
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const cx = cv.getContext('2d');
    const g = cx.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#1d2c3a'); g.addColorStop(0.55, '#24384a'); g.addColorStop(1, '#0f1b26');
    cx.fillStyle = g; cx.fillRect(0, 0, W, H);
    const r = rng(seed || 1352);
    // the far ridge, spruce silhouettes against low cloud
    cx.fillStyle = '#101c24'; cx.beginPath(); cx.moveTo(0, H * 0.62);
    for (let x = 0; x <= W; x += 6) { const y = H * (0.48 + 0.08 * Math.sin(x * 0.006) + 0.03 * Math.sin(x * 0.021)) + (r() < 0.3 ? -r() * 14 : 0); cx.lineTo(x, y); }
    cx.lineTo(W, H); cx.lineTo(0, H); cx.fill();
    cx.fillStyle = 'rgba(90,200,240,0.07)'; cx.fillRect(0, H * 0.70, W, H * 0.06);   // wet channel sheen
    for (let i = 0; i < 260; i++) {                         // runnels
      const x = r() * W, y0 = r() * H, len = 20 + r() * 120;
      cx.strokeStyle = 'rgba(170,215,240,' + (0.06 + r() * 0.10) + ')'; cx.lineWidth = 1 + r() * 1.5;
      cx.beginPath(); cx.moveTo(x, y0); cx.bezierCurveTo(x + 3, y0 + len * 0.3, x - 3, y0 + len * 0.6, x + 1, y0 + len); cx.stroke();
    }
    for (let i = 0; i < 520; i++) {                         // drops
      const x = r() * W, y = r() * H, rad = 1.5 + r() * 4;
      cx.fillStyle = 'rgba(200,230,250,' + (0.10 + r() * 0.18) + ')'; cx.beginPath(); cx.arc(x, y, rad, 0, 6.283); cx.fill();
      cx.fillStyle = 'rgba(5,10,16,0.35)'; cx.beginPath(); cx.arc(x, y + rad * 0.4, rad * 0.8, 0.2, 2.9); cx.fill();
    }
    return cv;
  };

  // The room: bench, wall, window, lamp. o.k = lamp kelvin, o.lamp = [x,y,z], o.aim = [x,y,z].
  SHOP.set = function (R, o) {
    o = o || {};
    const k = o.k || 3200;
    const plyCv = SHOP.plywood(2048, 1024, o.seed || 1351);
    const plyTex = new THREE.CanvasTexture(plyCv); plyTex.colorSpace = THREE.SRGBColorSpace;
    plyTex.anisotropy = 8;
    const bench = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.04, 1.0),
      new THREE.MeshStandardMaterial({ map: plyTex, roughness: 0.62, metalness: 0 }));
    bench.position.set(0, -0.02, -0.05); bench.receiveShadow = true; bench.castShadow = true; R.scene.add(bench);
    // apron under the top (the lee face)
    const apron = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.12, 0.03),
      new THREE.MeshStandardMaterial({ color: 0x3a2a1c, roughness: 0.8 }));
    apron.position.set(0, -0.1, 0.43); R.scene.add(apron);
    // floor far below
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), new THREE.MeshStandardMaterial({ color: 0x0b1016, roughness: 1 }));
    floor.rotation.x = -Math.PI / 2; floor.position.y = -0.9; floor.receiveShadow = true; R.scene.add(floor);
    // pegboard wall
    const pegTex = new THREE.CanvasTexture(pegboard(2048, 1024, 26)); pegTex.colorSpace = THREE.SRGBColorSpace;
    const wall = new THREE.Mesh(new THREE.PlaneGeometry(4, 2), new THREE.MeshStandardMaterial({ map: pegTex, roughness: 0.9 }));
    wall.position.set(0, 0.9, -0.55); wall.receiveShadow = true; R.scene.add(wall);
    // rain window, upper right, dimly self-lit by the night outside
    if (o.window !== false) {
      const wtex = new THREE.CanvasTexture(SHOP.rainGlass(1024, 768, (o.seed || 1351) + 7)); wtex.colorSpace = THREE.SRGBColorSpace;
      const win = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.66),
        new THREE.MeshStandardMaterial({ map: wtex, emissiveMap: wtex, emissive: 0xffffff, emissiveIntensity: o.windowGlow != null ? o.windowGlow : 0.55, roughness: 0.15 }));
      const wp = o.windowPos || [0.55, 0.78, -0.54];
      win.position.set(wp[0], wp[1], wp[2]); R.scene.add(win);
      const frameMat = new THREE.MeshStandardMaterial({ color: 0x2c3946, roughness: 0.6, metalness: 0.2 });
      [[0, 0.345, 0.96, 0.03], [0, -0.345, 0.96, 0.03], [0.465, 0, 0.03, 0.72], [-0.465, 0, 0.03, 0.72], [0, 0, 0.02, 0.66]].forEach(f => {
        const m = new THREE.Mesh(new THREE.BoxGeometry(f[2], f[3], 0.03), frameMat);
        m.position.set(wp[0] + f[0], wp[1] + f[1], wp[2] + 0.015); R.scene.add(m); });
    }
    // the hanging work lamp: a SpotLight that makes the pool, a weak cool fill from the window side
    const lp = o.lamp || [0.05, 0.95, 0.12], aim = o.aim || [0.05, 0, 0];
    const spot = new THREE.SpotLight(SHOP.kelvin(k), o.lampI != null ? o.lampI : 7.5, 4, o.cone || 0.62, 0.55, 1.4);
    spot.position.set(lp[0], lp[1], lp[2]); spot.target.position.set(aim[0], aim[1], aim[2]);
    spot.castShadow = true; spot.shadow.mapSize.set(4096, 4096); spot.shadow.bias = -0.0003; spot.shadow.normalBias = 0.02;
    if (R.softShadows) { spot.shadow.radius = R.softShadows.radius; spot.shadow.blurSamples = R.softShadows.blurSamples; }
    spot.shadow.camera.near = 0.2; spot.shadow.camera.far = 3;
    R.scene.add(spot); R.scene.add(spot.target);
    const fill = new THREE.DirectionalLight(0x6f8fb0, o.fillI != null ? o.fillI : 0.35);
    fill.position.set(1.5, 1.2, 0.6); R.scene.add(fill);
    R.scene.add(new THREE.AmbientLight(0x1a2634, o.ambI != null ? o.ambI : 0.6));
    if (o.shade !== false) {   // the lamp's own shade, visible when it is in frame
      const shade = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.08, 40, 1, true),
        new THREE.MeshStandardMaterial({ color: 0x1c242c, roughness: 0.5, metalness: 0.6, side: THREE.DoubleSide }));
      shade.position.set(lp[0], lp[1] + 0.03, lp[2]); R.scene.add(shade);
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.022, 24, 16), new THREE.MeshBasicMaterial({ color: SHOP.kelvin(k).multiplyScalar(1.4) }));
      bulb.position.set(lp[0], lp[1] - 0.005, lp[2]); R.scene.add(bulb);
    }
    return { bench, wall, spot, fill, plyCv };
  };

  // Rounded slab helper (a card, a board): w along x, d along z, t thickness along y.
  function slab(w, d, t, rad, mat) {
    const s = new THREE.Shape(); const hw = w / 2, hd = d / 2, r = Math.min(rad, hw, hd);
    s.moveTo(-hw + r, -hd); s.lineTo(hw - r, -hd); s.quadraticCurveTo(hw, -hd, hw, -hd + r);
    s.lineTo(hw, hd - r); s.quadraticCurveTo(hw, hd, hw - r, hd); s.lineTo(-hw + r, hd);
    s.quadraticCurveTo(-hw, hd, -hw, hd - r); s.lineTo(-hw, -hd + r); s.quadraticCurveTo(-hw, -hd, -hw + r, -hd);
    const g = new THREE.ExtrudeGeometry(s, { depth: t, bevelEnabled: true, bevelThickness: Math.min(0.0015, t * 0.3),
      bevelSize: Math.min(0.0015, t * 0.3), bevelSegments: 2, curveSegments: 8 });
    g.rotateX(-Math.PI / 2); g.translate(0, -t / 2, 0);
    AKT.creaseNormals(g, 40);
    const m = new THREE.Mesh(g, mat); return m;
  }
  SHOP.slab = slab;

  // The binder lying flat, spine on the left (-x), fore-edge on the right (+x) where the tabs
  // stand out. o.tabs (15), o.hi (9, 1-based), o.open (false): opened at tab o.hi, the front
  // half of the dividers lying on the left board. Size 0.30 x 0.27 m.
  SHOP.binder = function (o) {
    o = o || {};
    const N = o.tabs || 15, HI = o.hi || 9;
    const W = 0.30, D = 0.27, T = 0.0035, STACK = 0.034;
    const vinyl = new THREE.MeshPhysicalMaterial({ color: 0x1d2128, roughness: 0.38, metalness: 0, clearcoat: 0.45, clearcoatRoughness: 0.3 });
    const card = new THREE.MeshStandardMaterial({ color: SHOP.GALV, roughness: 0.7, metalness: 0.05 });
    const hi = new THREE.MeshStandardMaterial({ color: o.hiColor || 0xff4f0a, roughness: 0.55, metalness: 0, emissive: SHOP.ORANGE, emissiveIntensity: o.hiGlow || 0.04 });
    const tooth = document.createElement('canvas'); tooth.width = tooth.height = 512; { const tc = tooth.getContext('2d'), r = rng(1359), im = tc.createImageData(512, 512);
      for (let i = 0; i < im.data.length; i += 4) { const v = 110 + r() * 70; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } tc.putImageData(im, 0, 0); }
    const toothTex = new THREE.CanvasTexture(tooth); toothTex.wrapS = toothTex.wrapT = THREE.RepeatWrapping; toothTex.repeat.set(3, 3);
    const paperMat = new THREE.MeshStandardMaterial({ color: 0xded7c7, roughness: 0.95, bumpMap: toothTex, bumpScale: 0.6 });
    const nickel = new THREE.MeshStandardMaterial({ color: 0xc9ced3, metalness: 1, roughness: 0.22 });
    const G = new THREE.Group();
    const tabZ = i => -D / 2 + 0.012 + (i + 0.5) * ((D - 0.024) / N);   // staircase along the fore-edge
    if (!o.open) {
      const back = slab(W, D, T, 0.006, vinyl); back.position.set(0, T / 2, 0); G.add(back);
      for (let i = 0; i < N; i++) {
        const y = T + 0.003 + (i / (N - 1)) * (STACK - 0.006);
        const sheet = slab(W - 0.02, D - 0.012, 0.0008, 0.002, card); sheet.position.set(0.004, y, 0); G.add(sheet);
        const protrude = (i === HI - 1) ? (o.proud || 0.024) : (o.tabOut || 0.016);
        const tab = slab(protrude + 0.012, (D - 0.024) / N - 0.0045, 0.0012, 0.0025, (i === HI - 1) ? hi : card);
        tab.position.set(W / 2 - 0.006 + protrude / 2, y, tabZ(i)); G.add(tab);
      }
      const front = slab(W, D, T, 0.006, vinyl); front.position.set(0, STACK + T * 1.5, 0); G.add(front);
      const spine = new THREE.Mesh(new THREE.CylinderGeometry(STACK / 2 + T, STACK / 2 + T, D, 32, 1, false, Math.PI / 2, Math.PI), vinyl);
      spine.rotation.x = Math.PI / 2; spine.position.set(-W / 2, STACK / 2 + T, 0); G.add(spine);
    } else {
      // opened flat: left board with the front dividers 1..HI-1, right board with HI..N on rings
      const gapX = 0.012;
      const left = slab(W, D, T, 0.006, vinyl); left.position.set(-W / 2 - gapX, T / 2, 0); G.add(left);
      const right = slab(W, D, T, 0.006, vinyl); right.position.set(W / 2 + gapX, T / 2, 0); G.add(right);
      const spine = slab(0.05, D, T, 0.003, vinyl); spine.position.set(0, T / 2 - 0.0005, 0); G.add(spine);
      const nL = HI - 1, nR = N - HI + 1;
      for (let i = 0; i < nL; i++) {
        const y = T + 0.0012 + i * 0.0011;
        const sheet = slab(W - 0.03, D - 0.014, 0.0007, 0.002, card); sheet.position.set(-W / 2 - gapX + 0.005, y, 0); G.add(sheet);
        const tab = slab(0.024, (D - 0.024) / N - 0.0012, 0.0008, 0.0025, card);
        tab.position.set(-W - gapX - 0.004, y, tabZ(i)); G.add(tab);
      }
      for (let j = 0; j < nR; j++) {
        const i = N - 1 - j;            // the bottom of the right stack is the last tab
        const y = T + 0.0012 + j * 0.0011;
        const isHi = i === HI - 1;
        const sheet = slab(W - 0.03, D - 0.014, 0.0007, 0.002, isHi ? paperMat : card); sheet.position.set(W / 2 + gapX + 0.008, y, 0); G.add(sheet);
        const tab = slab(0.026, (D - 0.024) / N - 0.0012, 0.0009, 0.0025, isHi ? hi : card);
        tab.position.set(W + gapX + 0.006 + (isHi ? 0.006 : 0), y, tabZ(i)); G.add(tab);
      }
      // three rings standing up on the right board's inner edge
      for (const z of [-0.085, 0, 0.085]) {
        const ring = new THREE.Mesh(new THREE.TorusGeometry(0.016, 0.0022, 20, 64, Math.PI), nickel);
        ring.position.set(gapX + 0.012, T + 0.002, z); ring.rotation.y = 0; G.add(ring);
        const base = new THREE.Mesh(new THREE.BoxGeometry(0.02, 0.003, 0.03), nickel); base.position.set(gapX + 0.012, T + 0.0015, z); G.add(base);
      }
      const plate = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.004, 0.22), nickel); plate.position.set(gapX + 0.012, T + 0.002, 0); G.add(plate);
    }
    G.userData = { W, D, STACK, tabZ };
    return G;
  };

  // A hi-vis hard hat: lathe shell, brim, reflective band.
  SHOP.hardhat = function (o) {
    o = o || {};
    const shell = new THREE.MeshPhysicalMaterial({ color: o.color || SHOP.LIME, roughness: 0.32, clearcoat: 1, clearcoatRoughness: 0.18 });
    const band = new THREE.MeshStandardMaterial({ color: 0xc9d3dc, metalness: 0.9, roughness: 0.28 });
    const G = new THREE.Group();
    const prof = []; for (let i = 0; i <= 32; i++) { const a = (i / 32) * Math.PI / 2; prof.push(new THREE.Vector2(0.105 * Math.cos(a) + 0.0001, 0.115 * Math.sin(a))); }
    const dome = new THREE.Mesh(new THREE.LatheGeometry(prof, 96), shell); dome.scale.set(1, 1, 1.18); dome.position.y = 0.012; G.add(dome);
    const ridge = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.006, 12, 96, Math.PI), shell); ridge.rotation.y = Math.PI / 2; ridge.scale.set(1, 1.04, 1.18); ridge.position.y = 0.012; G.add(ridge);
    // a full-brim shell: the brim rolls down from the dome to a thickened lip
    const brimProf = [new THREE.Vector2(0.103, 0.016), new THREE.Vector2(0.112, 0.008), new THREE.Vector2(0.124, -0.001),
      new THREE.Vector2(0.131, -0.007), new THREE.Vector2(0.134, -0.004), new THREE.Vector2(0.133, 0.0), new THREE.Vector2(0.104, 0.008)];
    const brim = new THREE.Mesh(new THREE.LatheGeometry(brimProf, 128), shell); brim.scale.set(1, 1, 1.18); brim.position.y = 0.019; G.add(brim);
    const bandM = new THREE.Mesh(new THREE.CylinderGeometry(0.1035, 0.1055, 0.018, 128, 1, true), band); bandM.scale.set(1, 1, 1.18); bandM.position.y = 0.034; G.add(bandM);
    return G;
  };

  return SHOP;
}

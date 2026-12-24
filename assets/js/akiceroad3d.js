/* akiceroad3d.js (2026-12-22, No.142): the deck's one ice road as an akthree
 * scene. ES module, metres, the road runs down -z from the camera, +y up.
 * Needs noise.js loaded as a classic script first (window.AK).
 *
 *   const road = build(THREE, AKT, R, {sun: {bearing: -62, el: 9, color: 0xfff4e0, intensity: 7},
 *                                      sky: {zenith: '#9FBBDD', mid: '#C9DAEC', horizon: '#F4F1E8'},
 *                                      hemi: 1.5, fog: [160, 2600]});
 *   road.stake(7.6, -14);            // a survey lath with a gold top at x, z
 *
 * sun.bearing is degrees from straight down the road (-z), positive to the
 * right, and is where the light comes FROM. The snow is two heightfield wings
 * with a windrow berm each side of a scraped strip; nothing overlaps the strip,
 * so the long far plane does not z-fight. */
export function build(THREE, AKT, R, o) {
  o = o || {};
  const AK = window.AK;
  const half = o.half || 6, seed = o.seed || 20261222;
  const sky = Object.assign({ zenith: '#9FBBDD', mid: '#C9DAEC', horizon: '#F4F1E8' }, o.sky || {});
  const sun = Object.assign({ bearing: -62, el: 9, color: 0xfff4e0, intensity: 7 }, o.sun || {});
  const col = h => new THREE.Color(h);
  R.camera.near = 0.2; R.camera.far = 9000; R.camera.updateProjectionMatrix();
  if (o.tone !== 'aces' && THREE.NeutralToneMapping != null) R.renderer.toneMapping = THREE.NeutralToneMapping;

  /* ---- sky dome, graded by elevation, and the same sky as the environment */
  function dome(radius) {
    const g = new THREE.SphereGeometry(radius, 48, 32);
    const c = [], p = g.attributes.position, z = col(sky.zenith), m = col(sky.mid), hz = col(sky.horizon), t = new THREE.Color();
    const glowDir = new THREE.Vector3(Math.sin(sun.bearing * Math.PI / 180), 0, -Math.cos(sun.bearing * Math.PI / 180));
    const glow = o.glow ? col(o.glow) : null;
    for (let i = 0; i < p.count; i++) {
      const y = p.getY(i) / radius, e = Math.max(0, y);
      if (e < 0.12) t.copy(hz).lerp(m, e / 0.12); else t.copy(m).lerp(z, Math.min(1, (e - 0.12) / 0.55));
      if (y < 0) t.copy(hz);
      if (glow) {
        const d = new THREE.Vector3(p.getX(i), 0, p.getZ(i)).normalize().dot(glowDir);
        const w = Math.pow(Math.max(0, d), 3) * Math.exp(-Math.abs(y) * 9) * (o.glowAmt == null ? 0.9 : o.glowAmt);
        t.lerp(glow, Math.min(1, w));
      }
      c.push(t.r, t.g, t.b);
    }
    g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3));
    return new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide, fog: false, depthWrite: false }));
  }
  const skyMesh = dome(6000); skyMesh.renderOrder = -10; R.scene.add(skyMesh);
  try {
    const envScene = new THREE.Scene(); envScene.add(dome(50));
    const floor = new THREE.Mesh(new THREE.CircleGeometry(50, 32), new THREE.MeshBasicMaterial({ color: col(o.envFloor || '#E4ECF2') }));
    floor.rotation.x = -Math.PI / 2; floor.position.y = -0.5; envScene.add(floor);
    const pm = new THREE.PMREMGenerator(R.renderer);
    R.scene.environment = pm.fromScene(envScene, 0.02).texture;
    if ('environmentIntensity' in R.scene) R.scene.environmentIntensity = o.env == null ? 0.9 : o.env;
  } catch (e) { /* no environment: the hemisphere light still carries the sky */ }
  const fog = o.fog || [160, 2600];
  R.scene.fog = new THREE.Fog(col(o.fogColor || sky.horizon), fog[0], fog[1]);

  /* ---- light: one low sun and the sky */
  const b = sun.bearing * Math.PI / 180, e = sun.el * Math.PI / 180;
  const dir = new THREE.Vector3(Math.sin(b) * Math.cos(e), Math.sin(e), -Math.cos(b) * Math.cos(e));
  const key = new THREE.DirectionalLight(sun.color, sun.intensity);
  const tgt = o.shadowAt || [0, 0, -26];
  key.target.position.set(tgt[0], tgt[1], tgt[2]); R.scene.add(key.target);
  key.position.copy(key.target.position).addScaledVector(dir, 260);
  key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
  const S = o.shadowSize || 46;
  key.shadow.camera.left = -S; key.shadow.camera.right = S; key.shadow.camera.top = S; key.shadow.camera.bottom = -S;
  key.shadow.camera.near = 1; key.shadow.camera.far = 700; key.shadow.bias = -0.0006; key.shadow.normalBias = 0.03;
  if (R.softShadows) { key.shadow.radius = R.softShadows.radius; key.shadow.blurSamples = R.softShadows.blurSamples; }
  R.scene.add(key);
  const hemi = new THREE.HemisphereLight(col(o.hemiSky || sky.zenith), col(o.hemiGround || '#DCE6EE'), o.hemi == null ? 1.5 : o.hemi);
  R.scene.add(hemi);

  /* ---- the snow: two wings, with a berm against the strip */
  function profile(ax) {            // ax = |x|, metres
    const d = ax - half;
    if (d < 0) return -0.14;
    if (d < 2.6) return -0.14 + 0.14 * Math.min(1, d / 0.3) + (o.berm == null ? 0.62 : o.berm) * Math.pow(Math.sin(Math.PI * Math.min(1, d / 2.6)), 1.3);
    return 0;
  }
  function groundY(x, z) {
    const ax = Math.abs(x), far = Math.min(1, Math.max(0, (ax - half - 1.2) / 6));
    const u = x * 0.86 + z * 0.5, v = -x * 0.5 + z * 0.86;           // along and across the wind
    const n = AK.fbm2(u / 9 + 3.1, v / 1.7 - 1.7, { octaves: 4 });
    let r = 1 - Math.abs(n); r = r * r * r;
    const patch = Math.min(1, Math.max(0, (AK.simplex2(x / 26 + 11, z / 24 - 5) + 0.25) / 0.6));
    const quiet = o.quiet ? o.quiet(x, z) : 1;
    return profile(ax) + far * quiet * patch * (o.sast == null ? 0.16 : o.sast) * (r + 0.3 * AK.fbm2(u / 4 - 8, v / 0.8 + 4, { octaves: 3 }))
      + far * 0.22 * AK.simplex2(x / 60 - 2, z / 52 + 6) + 0.05 * AK.simplex2(x / 2.2, z / 2.9) * Math.min(1, Math.max(0, ax - half) / 1.5);
  }
  function wing(sign) {
    const xs = [], zs = [];
    let x = half; while (x < 9.5) { xs.push(x); x += 0.16; } while (x < 30) { xs.push(x); x += 0.34 + (x - 9.5) * 0.03; } while (x < 1400) { xs.push(x); x += 1.2 + (x - 30) * 0.09; } xs.push(1400);
    let z = 14; while (z > -70) { zs.push(z); z -= 0.2 + Math.max(0, -z) * 0.004; } while (z > -5200) { zs.push(z); z -= 0.5 + (-z - 70) * 0.02; } zs.push(-5200);
    const nx = xs.length, nz = zs.length, pos = new Float32Array(nx * nz * 3), uv = new Float32Array(nx * nz * 2), idx = [];
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
      const k = (j * nx + i) * 3, X = sign * xs[i];
      pos[k] = X; pos[k + 1] = groundY(X, zs[j]); pos[k + 2] = zs[j];
      uv[(j * nx + i) * 2] = X * 0.8; uv[(j * nx + i) * 2 + 1] = zs[j] * 0.8;
    }
    for (let j = 0; j < nz - 1; j++) for (let i = 0; i < nx - 1; i++) {
      const a = j * nx + i, c = a + 1, d = a + nx, f = d + 1;
      if (sign > 0) idx.push(a, c, d, c, f, d); else idx.push(a, d, c, c, d, f);
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    return g;
  }
  /* fine crust: a tiling normal map so the near snow has grain under a raking sun */
  function crust() {
    const n = 512, c = document.createElement('canvas'); c.width = c.height = n;
    const x = c.getContext('2d'), img = x.createImageData(n, n), d = img.data, hgt = new Float32Array(n * n);
    const per = (u, v) => { const a = u / n * 6.2832, bb = v / n * 6.2832; return AK.fbm2(Math.cos(a) * 1.9 + 7, Math.sin(a) * 1.9 + Math.cos(bb) * 5.2, { octaves: 4 }) + 0.6 * AK.simplex2(Math.sin(bb) * 5.2 + 3, Math.cos(a) * 2.4 + Math.sin(a)); };
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) hgt[j * n + i] = per(i, j);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const hx = hgt[j * n + (i + 1) % n] - hgt[j * n + (i + n - 1) % n], hy = hgt[((j + 1) % n) * n + i] - hgt[((j + n - 1) % n) * n + i];
      const k = (j * n + i) * 4, s = 5.5, inv = 1 / Math.sqrt(hx * hx * s * s + hy * hy * s * s + 1);
      d[k] = (-hx * s * inv * 0.5 + 0.5) * 255; d[k + 1] = (-hy * s * inv * 0.5 + 0.5) * 255; d[k + 2] = (inv * 0.5 + 0.5) * 255; d[k + 3] = 255;
    }
    x.putImageData(img, 0, 0);
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 16; return t;
  }
  const crustTex = crust();
  const snowMat = new THREE.MeshStandardMaterial({ color: col(o.snow || '#F3F6F8'), roughness: 0.93, metalness: 0, normalMap: crustTex, normalScale: new THREE.Vector2(o.crust == null ? 0.2 : o.crust, o.crust == null ? 0.2 : o.crust) });
  for (const s of [-1, 1]) { const m = new THREE.Mesh(wing(s), snowMat); m.receiveShadow = true; m.castShadow = !!o.wingShadow; R.scene.add(m); }

  /* ---- the strip: scraped, polished in the wheel paths, scratched by the grader */
  function stripMaps() {
    const w = 1024, h = 2048, c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d'), rnd = AK.rng(seed + 9);
    x.fillStyle = o.ice || '#AFC4CF'; x.fillRect(0, 0, w, h);
    for (const cxp of [0.2, 0.42, 0.58, 0.8]) {                       // wheel paths, polished darker
      const g = x.createLinearGradient((cxp - 0.07) * w, 0, (cxp + 0.07) * w, 0);
      g.addColorStop(0, 'rgba(120,150,170,0)'); g.addColorStop(0.5, 'rgba(120,150,170,0.55)'); g.addColorStop(1, 'rgba(120,150,170,0)');
      x.fillStyle = g; x.fillRect((cxp - 0.07) * w, 0, 0.14 * w, h);
    }
    for (let i = 0; i < 1500; i++) {                                 // drifted snow dust and scratches
      const px = rnd() * w, py = rnd() * h, L = 30 + rnd() * 260;
      x.strokeStyle = rnd() < 0.6 ? 'rgba(240,246,250,' + (0.06 + rnd() * 0.18) + ')' : 'rgba(90,120,145,' + (0.05 + rnd() * 0.14) + ')';
      x.lineWidth = 0.6 + rnd() * 2.2; x.beginPath(); x.moveTo(px, py); x.lineTo(px + (rnd() - 0.5) * 10, py + L); x.stroke();
    }
    for (const side of [0, 1]) {                                     // a soft dusting of snow along each edge
      const g = x.createLinearGradient(side ? w : 0, 0, side ? w * 0.9 : w * 0.1, 0);
      g.addColorStop(0, 'rgba(243,246,248,0.85)'); g.addColorStop(1, 'rgba(243,246,248,0)');
      x.fillStyle = g; x.fillRect(side ? w * 0.9 : 0, 0, w * 0.1, h);
    }
    const map = new THREE.CanvasTexture(c); map.colorSpace = THREE.SRGBColorSpace;
    const rc = document.createElement('canvas'); rc.width = w; rc.height = h; const rx = rc.getContext('2d');
    rx.fillStyle = '#5a5a5a'; rx.fillRect(0, 0, w, h);                // green channel = roughness
    for (const cxp of [0.2, 0.42, 0.58, 0.8]) { const g = rx.createLinearGradient((cxp - 0.07) * w, 0, (cxp + 0.07) * w, 0); g.addColorStop(0, 'rgba(30,30,30,0)'); g.addColorStop(0.5, 'rgba(30,30,30,0.9)'); g.addColorStop(1, 'rgba(30,30,30,0)'); rx.fillStyle = g; rx.fillRect((cxp - 0.07) * w, 0, 0.14 * w, h); }
    const rr = AK.rng(seed + 10);
    for (let i = 0; i < 2200; i++) { const px = rr() * w, py = rr() * h; rx.strokeStyle = 'rgba(' + (rr() < 0.5 ? '200,200,200' : '20,20,20') + ',' + (0.1 + rr() * 0.3) + ')'; rx.lineWidth = 0.5 + rr() * 1.6; rx.beginPath(); rx.moveTo(px, py); rx.lineTo(px + (rr() - 0.5) * 8, py + 20 + rr() * 200); rx.stroke(); }
    const rough = new THREE.CanvasTexture(rc);
    for (const t of [map, rough]) { t.wrapS = THREE.ClampToEdgeWrapping; t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, 5300 / (o.stripRepeat || 16)); t.anisotropy = 16; }
    return { map, rough };
  }
  const sm = stripMaps();
  const strip = new THREE.Mesh(new THREE.PlaneGeometry(half * 2, 5300, 1, 1),
    new THREE.MeshStandardMaterial({ color: 0xffffff, map: sm.map, roughnessMap: sm.rough, roughness: 1.0, metalness: 0.0, envMapIntensity: o.iceEnv == null ? 1.6 : o.iceEnv }));
  strip.rotation.x = -Math.PI / 2; strip.position.set(0, -0.14, -2600 + 14); strip.receiveShadow = true; R.scene.add(strip);

  /* ---- furniture ---- */
  const wood = new THREE.MeshStandardMaterial({ color: 0xC9B08A, roughness: 0.8 });
  const gold = new THREE.MeshStandardMaterial({ color: 0xFFC72C, roughness: 0.55, emissive: 0xFFC72C, emissiveIntensity: o.goldGlow == null ? 0.35 : o.goldGlow });
  function stake(x, z, opts) {
    opts = opts || {};
    const h = opts.h || 1.4, wdt = opts.w || 0.05, g = new THREE.Group();
    const lath = new THREE.Mesh(new THREE.BoxGeometry(wdt, h, wdt * 0.36), wood); lath.position.y = h / 2;
    const top = new THREE.Mesh(new THREE.BoxGeometry(wdt * 1.04, h * 0.14, wdt * 0.4), gold); top.position.y = h * 0.936; top.userData.part = 'gold';
    g.add(lath, top); g.position.set(x, groundY(x, z) - 0.03, z); g.rotation.y = opts.yaw || 0.5; g.rotation.z = opts.lean || 0.02;
    g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    R.scene.add(g); g.userData.top = top; return g;
  }
  function seal(x, z, yaw, s) {
    s = s || 1; const g = new THREE.Group();
    const skin = new THREE.MeshStandardMaterial({ color: 0x6B6660, roughness: 0.6 });
    const body = new THREE.Mesh(new THREE.SphereGeometry(0.5, 32, 20), skin); body.scale.set(1.35, 0.42, 0.5); body.position.y = 0.2;
    const head = new THREE.Mesh(new THREE.SphereGeometry(0.17, 20, 14), skin); head.position.set(0.66, 0.3, 0);
    const tail = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.5, 12), skin); tail.rotation.z = Math.PI / 2; tail.position.set(-0.78, 0.14, 0); tail.scale.z = 1.8;
    g.add(body, head, tail); g.scale.setScalar(s); g.position.set(x, groundY(x, z), z); g.rotation.y = yaw || 0;
    g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    const hole = new THREE.Mesh(new THREE.CircleGeometry(0.42 * s, 24), new THREE.MeshStandardMaterial({ color: 0x14293a, roughness: 0.15 }));
    hole.rotation.x = -Math.PI / 2; hole.position.set(x - 0.9 * s * Math.cos(yaw || 0), groundY(x, z) + 0.03, z + 0.9 * s * Math.sin(yaw || 0)); R.scene.add(hole);
    R.scene.add(g); return g;
  }
  function pickup(x, z, yaw, opts) {
    opts = opts || {}; const g = new THREE.Group();
    const paint = new THREE.MeshStandardMaterial({ color: 0xF2F4F5, roughness: 0.35, metalness: 0.1 });
    const dark = new THREE.MeshStandardMaterial({ color: 0x20262d, roughness: 0.6 }), glass = new THREE.MeshStandardMaterial({ color: 0x1b2a38, roughness: 0.1, metalness: 0.3 });
    const box = (w, h, d, m, px, py, pz) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(px, py, pz); g.add(b); return b; };
    box(1.95, 0.62, 5.7, paint, 0, 0.86, 0); box(1.86, 0.74, 2.2, paint, 0, 1.52, -0.55); box(1.9, 0.5, 2.0, glass, 0, 1.56, -0.55).scale.set(1.001, 0.82, 1.02);
    box(1.8, 0.42, 1.7, dark, 0, 1.12, 1.9); box(1.97, 0.3, 0.2, dark, 0, 0.62, -2.86);
    for (const wx of [-0.92, 0.92]) for (const wz of [-1.8, 1.75]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.3, 20), dark); w.rotation.z = Math.PI / 2; w.position.set(wx, 0.42, wz); g.add(w); }
    if (opts.doors) for (const s of [-1, 1]) { const d = box(0.06, 1.1, 1.05, paint, s * 1.42, 1.24, -1.05); d.rotation.y = s * 1.05; }
    g.position.set(x, -0.14, z); g.rotation.y = yaw || 0;
    g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });
    R.scene.add(g); return g;
  }
  return { stake, seal, pickup, groundY, key, hemi, skyMesh, dir, snowMat, strip };
}

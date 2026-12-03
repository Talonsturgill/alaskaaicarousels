/* akboard.js — the roll call pegboard (No.130, 2026-12-02), ES module.
 *
 * One machined board, one socket per House member, laid 25 to a row in roll
 * order: yeas, then nays, then members not voting. A yea is a raised enamel
 * peg with a domed cap, a nay a flush dark cap, a member not voting an empty
 * bored socket. One socket can be marked as the gold peg.
 *
 * It builds the OBJECT only. Each slide owns its own camera, light, fog and
 * framing, so the three frames that use it (01 overview, 02 macro, 07 strip)
 * stay three different pictures of one thing.
 *
 *   const THREE = await import('@@ASSETS@@/js/three.module.min.js');
 *   const AKT = (await import('@@ASSETS@@/js/akthree.js')).init(THREE);
 *   const B = (await import('@@ASSETS@@/js/akboard.js')).init(THREE, AKT);
 *   const board = B.build(R, { counts: [249, 176, 8], gold: 140, cols: 25 });
 *   board.centre(i)  -> world [x, y, z] of the top of socket i's peg (or rim)
 *
 * Deterministic: no randomness anywhere. Units: one socket pitch = 1.
 */
export function init(THREE, AKT) {
  const B = {};

  // Brushed anodized roughness, built once as a small canvas texture so the
  // slab is not a flat CG plane (stripes along x, deterministic sine noise).
  function brushedTexture(seed) {
    const c = document.createElement('canvas'); c.width = 512; c.height = 512;
    const g = c.getContext('2d');
    const img = g.createImageData(512, 512);
    let s = seed >>> 0;
    const rnd = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
    const row = new Float32Array(512);
    for (let y = 0; y < 512; y++) row[y] = rnd();
    for (let y = 0; y < 512; y++) {
      for (let x = 0; x < 512; x++) {
        const v = 0.42 + 0.18 * row[y] + 0.05 * Math.sin((x + y * 3.1) * 0.05) + 0.06 * (rnd() - 0.5);
        const k = (y * 512 + x) * 4, b = Math.max(0, Math.min(255, Math.round(v * 255)));
        img.data[k] = img.data[k + 1] = img.data[k + 2] = b; img.data[k + 3] = 255;
      }
    }
    g.putImageData(img, 0, 0);
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(3, 3);
    return t;
  }

  function roundedRect(w, h, r) {
    const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
    s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
    s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    return s;
  }

  /* opts: counts [yea, nay, notVoting], cols, gold (socket index or -1),
   *       rows (optional, default ceil(total/cols)), margin, slab colour,
   *       party (optional array of 'R'|'D'|'I' per socket, shapes caps). */
  B.build = function (R, o) {
    o = o || {};
    const cols = o.cols || 25;
    const counts = o.counts || [249, 176, 8];
    const total = counts[0] + counts[1] + counts[2];
    const rows = o.rows || Math.ceil(total / cols);
    const margin = o.margin != null ? o.margin : 0.9;
    const W = cols - 1 + 2 * margin, D = rows - 1 + 2 * margin;
    const T = o.thickness || 0.6;
    const group = new THREE.Group();

    // slab: rounded, bevelled extrusion lying flat (top face at y = T)
    const geo = new THREE.ExtrudeGeometry(roundedRect(W, D, 0.5),
      { depth: T - 0.16, bevelEnabled: true, bevelThickness: 0.08, bevelSize: 0.16,
        bevelSegments: 6, curveSegments: 10 });
    geo.rotateX(-Math.PI / 2); geo.translate(0, 0.08, 0);
    const rough = brushedTexture(20261202);
    const slab = new THREE.Mesh(AKT.creaseNormals(geo, 40), new THREE.MeshStandardMaterial({
      color: o.slab != null ? o.slab : 0x1c2e44, metalness: 0.6, roughness: 0.46,
      roughnessMap: rough }));
    group.add(slab);

    const pos = (i) => {
      const r = Math.floor(i / cols), c = i % cols;
      return [-(cols - 1) / 2 + c, (rows - 1) / 2 - r];   // x, z (row 0 at the far edge, z negative = far)
    };
    const X = (i) => pos(i)[0], Z = (i) => -pos(i)[1];

    // every socket: a dark bored ring sunk into the top face
    const holeGeo = new THREE.CylinderGeometry(0.36, 0.36, 0.06, 32);
    const holeMat = new THREE.MeshStandardMaterial({ color: 0x03060b, roughness: 0.9, metalness: 0 });
    const holes = new THREE.InstancedMesh(holeGeo, holeMat, total);
    const lipGeo = new THREE.TorusGeometry(0.39, 0.035, 10, 40); lipGeo.rotateX(Math.PI / 2);
    const lipMat = new THREE.MeshStandardMaterial({ color: 0x5d7690, metalness: 0.8, roughness: 0.28 });
    const lips = new THREE.InstancedMesh(lipGeo, lipMat, total);
    const m = new THREE.Matrix4();
    for (let i = 0; i < total; i++) {
      m.makeTranslation(X(i), T - 0.02, Z(i)); holes.setMatrixAt(i, m);
      m.makeTranslation(X(i), T + 0.005, Z(i)); lips.setMatrixAt(i, m);
    }
    group.add(holes); group.add(lips);

    // yea pegs: a cylinder with a domed cap (merged as two instanced meshes)
    const gold = o.gold != null ? o.gold : -1;
    const H = 0.55, r = 0.3;
    const yeaIdx = [], nayIdx = [], nvIdx = [];
    for (let i = 0; i < total; i++) {
      if (i < counts[0]) yeaIdx.push(i); else if (i < counts[0] + counts[1]) nayIdx.push(i); else nvIdx.push(i);
    }
    const enamel = new THREE.MeshPhysicalMaterial({ color: 0xdce6ee, roughness: 0.32,
      metalness: 0.0, clearcoat: 0.7, clearcoatRoughness: 0.18 });
    const goldMat = new THREE.MeshStandardMaterial({ color: 0xffc72c, metalness: 0.82, roughness: 0.3,
      envMapIntensity: 2.6, emissive: 0x3a2600, emissiveIntensity: 0.35 });
    const stemGeo = new THREE.CylinderGeometry(r, r, H, 36);
    const capGeo = new THREE.SphereGeometry(r, 36, 18, 0, Math.PI * 2, 0, Math.PI / 2);
    capGeo.scale(1, 0.62, 1);
    const yeaPlain = yeaIdx.filter(i => i !== gold);
    const stems = new THREE.InstancedMesh(stemGeo, enamel, yeaPlain.length);
    const caps = new THREE.InstancedMesh(capGeo, enamel, yeaPlain.length);
    yeaPlain.forEach((i, k) => {
      m.makeTranslation(X(i), T + H / 2, Z(i)); stems.setMatrixAt(k, m);
      m.makeTranslation(X(i), T + H, Z(i)); caps.setMatrixAt(k, m);
    });
    group.add(stems); group.add(caps);

    // nay: a flush dark cap, barely proud of the face
    const nayGeo = new THREE.CylinderGeometry(r, r, 0.08, 36);
    const nayMat = new THREE.MeshPhysicalMaterial({ color: 0x2e3b4c, roughness: 0.58, clearcoat: 0.12, clearcoatRoughness: 0.4 });
    const nays = new THREE.InstancedMesh(nayGeo, nayMat, nayIdx.length);
    nayIdx.forEach((i, k) => { m.makeTranslation(X(i), T + 0.04, Z(i)); nays.setMatrixAt(k, m); });
    group.add(nays);

    let goldMesh = null;
    if (gold >= 0 && gold < counts[0]) {
      goldMesh = new THREE.Group();
      const gs = new THREE.Mesh(stemGeo, goldMat); gs.position.set(X(gold), T + H / 2, Z(gold));
      const gc = new THREE.Mesh(capGeo, goldMat); gc.position.set(X(gold), T + H, Z(gold));
      goldMesh.add(gs); goldMesh.add(gc); group.add(goldMesh);
    }

    AKT.add(R, group);
    return {
      group, slab, cols, rows, total, counts, gold, W, D, T, H,
      // top of the peg for a yea, top of the face otherwise
      centre(i) {
        const yTop = i < counts[0] ? T + H + r * 0.62 : (i < counts[0] + counts[1] ? T + 0.08 : T);
        return [X(i), yTop, Z(i)];
      },
      base(i) { return [X(i), T, Z(i)]; },
      yea: yeaIdx, nay: nayIdx, notVoting: nvIdx,
    };
  };

  return B;
}

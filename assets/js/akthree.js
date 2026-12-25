/* akthree.js — the GPU illustration bench (three.js + SwiftShader, PROVEN 2026-07-11).
 *
 * Wraps the committed three.module.min.js (r170, MIT) into an opinionated,
 * deterministic, headless-safe editorial-3D kit for slide code. Verified in
 * this container: WebGL2 via ANGLE/SwiftShader "Subzero" renders a full PBR
 * scene (MeshStandardMaterial, 2048px PCFSoft shadow map, ACES tone mapping,
 * antialiasing) at 2160x2700 in ~70ms. Import cost ~60ms. This makes real
 * rendered 3D cheaper than most Canvas-2D art.
 *
 * USAGE (slide code; ES module because three r160+ ships modules only):
 *
 *   <canvas id="scene" width="2160" height="2700"
 *           style="position:absolute;inset:0;width:1080px;height:1350px"></canvas>
 *   <script type="module">
 *     window.renderReady = (async () => {
 *       const THREE = await import('@@ASSETS@@/js/three.module.min.js');
 *       const AKT   = (await import('@@ASSETS@@/js/akthree.js')).init(THREE);
 *       const R = AKT.setup(document.getElementById('scene'),
 *                           { w:1080, h:1350, bg:0x05080f, fog:[0x0b1622, 9, 34], exposure:1.12 });
 *       AKT.environment(R, { intensity: 0.55 });          // procedural IBL (reflections)
 *       AKT.rig(R, AKT.rigs.arcticNight);                 // 3-point illustration lighting
 *       AKT.ground(R, { color: 0x0e2138, y: 0 });
 *       const knot = new THREE.Mesh(new THREE.TorusKnotGeometry(1, .34, 220, 36),
 *                                   AKT.mat.gold());
 *       knot.position.set(0, 1.6, 0); AKT.add(R, knot);   // add() sets shadow flags
 *       AKT.frame(R, { from:[4.5,3.2,7], look:[0,0.9,0], fov:50 });
 *       const shot = await AKT.snapshot(R);              // render + black-frame sentinel
 *       if (!shot.ok) fallbackToCanvasDesign();           // never ship a black frame
 *       return true;
 *     })();
 *   </script>
 *
 * RULES OF THE BENCH
 * - Canvas backing MUST be 2x (width=W*2 etc.); setup() calls setSize(w,h,false)
 *   + setPixelRatio(2) so three renders into the 2x store; screenshots stay crisp.
 *   Dense repeated geometry (rows, grilles, seats at a pitch near 2 device px)
 *   beats into moire at 2x: pass setup(canvas, {supersample: 3}) and snapshot()
 *   area-resolves a 3x render into the 2x canvas (see SUPERSAMPLE below).
 * - Deterministic: nothing here uses Math.random(). If your scene scatters
 *   objects, use AK.rng(seed) from noise.js.
 * - ALWAYS render via snapshot() inside renderReady. One frame; this is a still.
 * - Text stays DOM/SVG (never 3D text): the PDF must keep vector type.
 * - Keep a graceful degrade in mind: probe = AKT.webglOK(canvas) before building;
 *   on false, fall back to an AK3D/Canvas design (has not happened in this
 *   container, but slides must never ship a black rectangle).
 * - Fog color = the slide's sky/haze hue, never gray (DESIGN_DOCTRINE 4).
 * - 3D DATA HONESTY still applies: perspective for scenes/objects, NEVER for
 *   quantity comparisons (bars/volumes stay parallel-projected 2D/cabinet).
 */
export function init(THREE) {
  const AKT = { THREE };

  /* ---- probe ------------------------------------------------------------ */
  // Probe on a THROWAWAY canvas, never the render target: getContext fixes a
  // canvas's context attributes forever, so probing the target would strip
  // preserveDrawingBuffer from the renderer and blind the QA sampler
  // (found by the dead-canvas gate's own reconstruction run, 2026-07-11).
  AKT.webglOK = function () {
    try {
      const c = document.createElement('canvas');
      return !!(c.getContext('webgl2') || c.getContext('webgl'));
    } catch (e) { return false; }
  };

  /* ---- setup ------------------------------------------------------------ */
  // Returns R = {renderer, scene, camera, w, h}
  /* SUPERSAMPLE (2026-10-06, weekly pass; No.79 slides 02 and 05). OPT-IN.
   * Dense instanced geometry whose pitch nears 2 device px (No.79's 10,500
   * seats) BEATS into moire at the 2x backing: MSAA resolves edges, not the
   * sampling rate of the rows, and a blur afterwards only smears the beat.
   * Two pixel-critic rounds named it; rendering the GL pass at 3x and resolving
   * it down cured it. `supersample: 3` does that here instead of by hand:
   * three renders into an OFFSCREEN canvas at w*3 x h*3 (R.glCanvas), and
   * snapshot() resolves it into the canvas you passed, which becomes a 2D
   * canvas at its own size (keep it at the 2x contract, 2160x2700), so 2D
   * marks can go on top of the GL frame in the same canvas afterwards. Leave
   * the option out and NOTHING here changes: same canvas, same context, same
   * pixels as before this option existed. Pass snapshot(R, {resolve: false})
   * to resolve later yourself with AKT.drawDown(ctx, R.glCanvas). */
  /* SOFT SHADOWS (2026-11-08, weekly pass; queue items No.104 and No.106).
   * OPT-IN. three r170's PCFSoftShadowMap, the default below, IGNORES
   * shadow.radius on directional and spot lights (its shader chunk is a fixed
   * 3x3 bilinear kernel; radius is read on the PCF, VSM and point-light
   * paths), so
   * every `key.shadow.radius = 8` written under it has drawn a hard cast.
   * No.106's notice case read as a "hard black offset slab" to round 2 critics
   * until the slide switched to VSM with radius 9 and blurSamples 20; No.104
   * tried PCFShadowMap with radius 10 to 12 and got stepped bands instead.
   * `softShadows: 9` (or true, for 8) sets VSMShadowMap, and AKT.rig gives its
   * key that radius and `blurSamples` (default 20). A light you build yourself
   * needs light.shadow.radius and light.shadow.blurSamples set by hand. VSM's
   * known cost is light bleeding through THIN occluders (a card edge-on to the
   * key): give them thickness, or lower the radius. Leave the option out and
   * nothing changes: PCFSoft, same pixels. AKT.audit names a radius set under
   * PCFSoft (`shadow_radius_ignored`, a qa.py WARN). */
  AKT.setup = function (canvas, opts) {
    opts = opts || {};
    const w = opts.w || 1080, h = opts.h || 1350;
    let soft = null;
    if (opts.softShadows != null && opts.softShadows !== false) {
      const r = opts.softShadows === true ? 8 : Number(opts.softShadows);
      const bs = opts.blurSamples != null ? Number(opts.blurSamples) : 20;
      if (!(r >= 1 && r <= 32) || !(bs >= 2 && bs <= 64)) {
        throw new Error("AK CONTRACT: AKT.setup: softShadows is the VSM blur radius in "
          + "shadow-map texels (1 to 32; No.106 used 9) and blurSamples 2 to 64, got "
          + opts.softShadows + " and " + opts.blurSamples);
      }
      soft = { radius: r, blurSamples: Math.round(bs) };
    }
    let ss = 0, glCanvas = canvas;
    if (opts.supersample != null) {
      ss = Number(opts.supersample);
      if (!(ss >= 2 && ss <= 4)) {
        throw new Error("AK CONTRACT: AKT.setup: supersample is the GL backing ratio "
          + "(2 to 4, 3 is the tested value), got " + opts.supersample);
      }
      glCanvas = document.createElement('canvas');
      glCanvas.width = Math.round(w * ss); glCanvas.height = Math.round(h * ss);
    }
    const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, antialias: opts.antialias !== false,
      preserveDrawingBuffer: true });  // stills only: lets the QA gate sample the frame
    // ORDER MATTERS: pixel ratio BEFORE size, or setSize resets the backing
    // store to 1x and every render silently ships at half resolution.
    const ratio = ss ? ss : ((canvas.width && canvas.width > w) ? canvas.width / w : 2);
    renderer.setPixelRatio(ratio);
    renderer.setSize(w, h, false);                 // buffer becomes w*ratio x h*ratio
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = soft ? THREE.VSMShadowMap : THREE.PCFSoftShadowMap;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    /* THE OTHER HALF OF THE 2026-08-12 UNITS TRAP. This exposure is a
     * MULTIPLIER on three.js toneMappingExposure; AKPOST.grade's exposure is
     * STOPS, and the two are used side by side on the same slide. akpost.js now
     * REFUSES a multiplier passed as stops, because that mistake shipped on
     * eighteen slides across two runs. The mirror mistake -- a stops value
     * passed here, e.g. 0.03, which renders the scene at 3 percent and reads as
     * a near-black canvas -- has not happened yet, so it is reported rather than
     * refused: no threshold gets a hard fail here until a real render earns it.
     * console.error becomes a qa.py WARN, which is enough to find it. */
    if (opts.exposure != null && opts.exposure > 0 && opts.exposure < 0.25) {
      try {
        console.error("AKT.setup: exposure " + opts.exposure + " is a MULTIPLIER " +
          "here (three.js toneMappingExposure), not stops -- this renders the " +
          "scene at " + Math.round(opts.exposure * 100) + " percent and will " +
          "screenshot near black. AKPOST.grade's exposure is the one in stops.");
      } catch (e) {}
    }
    renderer.toneMappingExposure = opts.exposure != null ? opts.exposure : 1.1;
    const scene = new THREE.Scene();
    if (opts.bg != null) scene.background = new THREE.Color(opts.bg);
    if (opts.fog) scene.fog = new THREE.Fog(opts.fog[0], opts.fog[1], opts.fog[2]);
    const camera = new THREE.PerspectiveCamera(opts.fov || 50, w / h, 0.1, 200);
    camera.position.set(5, 4, 8); camera.lookAt(0, 0, 0);
    const R = { renderer, scene, camera, w, h };
    if (ss) { R.supersample = ss; R.glCanvas = glCanvas; R.target = canvas; }
    if (soft) R.softShadows = soft;
    return R;
  };

  /* AREA RESOLVE (box filter) of a supersampled frame into a 2D context, at
   * the context's canvas size. Every destination pixel is the exact
   * area-weighted mean of the source pixels it covers, separable, so a 3x to
   * 2x resolve (ratio 1.5) weighs each source pixel by its true overlap. This
   * is the textbook supersample resolve and it is what removes the beat; the
   * browser's own drawImage downscale is left to the implementation by the
   * spec (whatwg, 2014: "a quality-of-implementation issue"), so it is not
   * relied on. Averaging is in the canvas's sRGB values, as drawImage does.
   * Writes with putImageData, which ignores the transform and the clip: call
   * it first, before any 2D marks. Returns {w, h, ratio} or null. */
  AKT.drawDown = function (ctx, src, o) {
    o = o || {};
    const dw = o.w || ctx.canvas.width, dh = o.h || ctx.canvas.height;
    const sw = src.width, sh = src.height;
    if (!(sw > 0 && sh > 0 && dw > 0 && dh > 0)) return null;
    const tmp = document.createElement('canvas'); tmp.width = sw; tmp.height = sh;
    const tc = tmp.getContext('2d');
    tc.drawImage(src, 0, 0);
    const sd = tc.getImageData(0, 0, sw, sh).data;
    // per-axis overlap weights: dst i covers src [i*k, (i+1)*k)
    function taps(dn, sn) {
      const k = sn / dn, out = [];
      for (let i = 0; i < dn; i++) {
        const a = i * k, b = a + k, list = [];
        for (let j = Math.floor(a); j < Math.min(sn, Math.ceil(b)); j++) {
          const wgt = Math.min(b, j + 1) - Math.max(a, j);
          if (wgt > 1e-9) list.push(j, wgt / k);
        }
        out.push(list);
      }
      return out;
    }
    const tx = taps(dw, sw), ty = taps(dh, sh);
    // horizontal pass into a float buffer sh x dw x 4, then vertical
    const mid = new Float32Array(sh * dw * 4);
    for (let y = 0; y < sh; y++) {
      const srow = y * sw * 4, mrow = y * dw * 4;
      for (let x = 0; x < dw; x++) {
        const t = tx[x]; let r = 0, g = 0, b = 0, a = 0;
        for (let q = 0; q < t.length; q += 2) {
          const p = srow + t[q] * 4, wgt = t[q + 1];
          r += sd[p] * wgt; g += sd[p + 1] * wgt; b += sd[p + 2] * wgt; a += sd[p + 3] * wgt;
        }
        const m = mrow + x * 4; mid[m] = r; mid[m + 1] = g; mid[m + 2] = b; mid[m + 3] = a;
      }
    }
    const img = ctx.createImageData(dw, dh), dd = img.data;
    for (let y = 0; y < dh; y++) {
      const t = ty[y];
      for (let x = 0; x < dw; x++) {
        let r = 0, g = 0, b = 0, a = 0;
        for (let q = 0; q < t.length; q += 2) {
          const m = (t[q] * dw + x) * 4, wgt = t[q + 1];
          r += mid[m] * wgt; g += mid[m + 1] * wgt; b += mid[m + 2] * wgt; a += mid[m + 3] * wgt;
        }
        const d = (y * dw + x) * 4;
        dd[d] = r; dd[d + 1] = g; dd[d + 2] = b; dd[d + 3] = a;   // the clamped array rounds
      }
    }
    ctx.putImageData(img, o.x || 0, o.y || 0);
    return { w: dw, h: dh, ratio: sw / dw };
  };

  AKT.frame = function (R, o) {
    if (o.fov) { R.camera.fov = o.fov; R.camera.updateProjectionMatrix(); }
    if (o.from) R.camera.position.set(o.from[0], o.from[1], o.from[2]);
    const l = o.look || [0, 0, 0];
    R.camera.lookAt(l[0], l[1], l[2]);
  };

  AKT.add = function (R, obj, o) {
    o = o || {};
    obj.traverse ? obj.traverse(m => { if (m.isMesh) { m.castShadow = o.cast !== false; m.receiveShadow = o.receive !== false; } })
                 : null;
    if (obj.isMesh) { obj.castShadow = o.cast !== false; obj.receiveShadow = o.receive !== false; }
    // A material made by AKT.mat.glass() never casts or takes a shadow (see
    // there). Only that helper sets the flag, so every other scene is as before.
    // A mesh may carry a material ARRAY; any glass() entry takes it out (Codex, PR #422).
    const noShadow = m => { if (!m.isMesh || !m.material) return;
      const mats = Array.isArray(m.material) ? m.material : [m.material];
      if (mats.some(mt => mt && mt.userData && mt.userData.aktNoShadow)) { m.castShadow = false; m.receiveShadow = false; } };
    if (obj.traverse) obj.traverse(noShadow); else noShadow(obj);
    R.scene.add(obj);
    return obj;
  };

  /* ---- procedural environment (IBL) ------------------------------------ */
  // A tiny "photo studio" room rendered through PMREMGenerator: emissive
  // panels give PBR materials real reflections without any texture files.
  // intensity scales scene.environmentIntensity (r163+) or panel brightness.
  AKT.environment = function (R, opts) {
    opts = opts || {};
    const env = new THREE.Scene();
    const room = new THREE.Mesh(
      new THREE.BoxGeometry(20, 14, 20),
      new THREE.MeshBasicMaterial({ color: 0x0b1420, side: THREE.BackSide }));
    env.add(room);
    function panel(w, h, color, i, pos, rot) {
      const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h),
        new THREE.MeshBasicMaterial({ color }));
      p.material.color.multiplyScalar(i);
      p.position.set(pos[0], pos[1], pos[2]);
      if (rot) p.rotation.set(rot[0], rot[1], rot[2]);
      env.add(p); return p;
    }
    // key softbox (warm, high left), cool bounce (right), thin rim strip (back)
    panel(7, 5, 0xfff1dc, 6.0, [-5, 5.5, 3], [Math.PI / 3.4, 0.5, 0]);
    panel(5, 4, 0x9fc8e8, 2.2, [6, 3.5, 1], [0, -Math.PI / 2.6, 0]);
    panel(10, 1.1, 0xbfe9ff, 4.0, [0, 5.2, -8.5], [0.35, 0, 0]);
    panel(16, 16, 0x223244, 1.0, [0, -6.9, 0], [-Math.PI / 2, 0, 0]); // floor bounce
    const pm = new THREE.PMREMGenerator(R.renderer);
    const tex = pm.fromScene(env, 0.04).texture;
    R.scene.environment = tex;
    if ('environmentIntensity' in R.scene) R.scene.environmentIntensity = opts.intensity != null ? opts.intensity : 0.6;
    pm.dispose();
    return tex;
  };

  /* ---- lighting rigs ---------------------------------------------------- */
  // Illustration three-point: warm key with soft shadow, cool rim, low ambient.
  AKT.rig = function (R, spec) {
    const made = [];
    const key = new THREE.DirectionalLight(spec.key.color, spec.key.i);
    key.position.set(...spec.key.pos);
    key.castShadow = true;
    key.shadow.mapSize.set(2048, 2048);
    const s = spec.key.shadowSize || 9;
    key.shadow.camera.left = -s; key.shadow.camera.right = s;
    key.shadow.camera.top = s; key.shadow.camera.bottom = -s;
    key.shadow.bias = -0.0004;
    // Under the default PCFSoft this radius draws nothing (see SOFT SHADOWS at
    // setup): the house rigs' 8, 10 and 12 have never softened a cast. It is
    // kept, marked as the rig's own, so the audit names only a radius a slide
    // asked for. Under setup's softShadows the key takes that radius instead.
    key.shadow.radius = spec.key.radius != null ? spec.key.radius : 7;
    key.userData.aktRigRadius = key.shadow.radius;
    if (R.softShadows) {
      key.shadow.radius = R.softShadows.radius;
      key.shadow.blurSamples = R.softShadows.blurSamples;
    }
    R.scene.add(key); made.push(key);
    if (spec.rim) { const rim = new THREE.DirectionalLight(spec.rim.color, spec.rim.i);
      rim.position.set(...spec.rim.pos); R.scene.add(rim); made.push(rim); }
    if (spec.fill) { const fill = new THREE.DirectionalLight(spec.fill.color, spec.fill.i);
      fill.position.set(...spec.fill.pos); R.scene.add(fill); made.push(fill); }
    if (spec.ambient) { R.scene.add(new THREE.AmbientLight(spec.ambient.color, spec.ambient.i)); }
    return made;
  };
  AKT.rigs = {
    // house rigs, colors from brand.yaml's world
    arcticNight: {  // warm sodium key, aurora-ice rim — the default hero rig
      key:  { color: 0xffe9c4, i: 3.2, pos: [6, 9, 5], radius: 8 },
      rim:  { color: 0x5ac8f0, i: 1.6, pos: [-7, 3, -5] },
      fill: { color: 0x35507a, i: 0.7, pos: [-3, 2, 7] },
      ambient: { color: 0x1c2a40, i: 1.1 } },
    goldenHour: {   // low warm key, violet fill — drama beats
      key:  { color: 0xffc27a, i: 3.6, pos: [8, 3.2, 6], radius: 10 },
      rim:  { color: 0x9664e6, i: 1.2, pos: [-6, 5, -6] },
      fill: { color: 0x2c3e60, i: 0.6, pos: [0, 6, -8] },
      ambient: { color: 0x22283c, i: 1.0 } },
    galleryWhite: { // even, soft museum light — light decks / clay renders
      key:  { color: 0xffffff, i: 2.6, pos: [4, 10, 6], radius: 12 },
      rim:  { color: 0xdfe9f5, i: 0.8, pos: [-6, 4, -4] },
      fill: { color: 0xcfd8e6, i: 0.9, pos: [-4, 3, 8] },
      ambient: { color: 0x8894a6, i: 1.4 } },
  };

  /* ---- materials -------------------------------------------------------- */
  AKT.mat = {
    gold:  (o) => new THREE.MeshStandardMaterial(Object.assign(
      { color: 0xffc72c, metalness: 0.9, roughness: 0.24 }, o)),
    steel: (o) => new THREE.MeshStandardMaterial(Object.assign(
      { color: 0xaebfcc, metalness: 0.85, roughness: 0.35 }, o)),
    clay:  (c, o) => new THREE.MeshStandardMaterial(Object.assign(
      { color: c != null ? c : 0xf3a24c, metalness: 0.0, roughness: 0.82 }, o)),
    plastic: (c, o) => new THREE.MeshStandardMaterial(Object.assign(
      { color: c != null ? c : 0x5ac8f0, metalness: 0.05, roughness: 0.38 }, o)),
    ice:   (o) => new THREE.MeshPhysicalMaterial(Object.assign(
      { color: 0xbfe4f5, metalness: 0, roughness: 0.15, transmission: 0.7,
        thickness: 1.2, ior: 1.31, attenuationColor: new THREE.Color(0x7fd0e8),
        attenuationDistance: 2.5 }, o)),   // verify visually; transmission is heavier
    emissive: (c, i, o) => new THREE.MeshStandardMaterial(Object.assign(
      { color: 0x0a0f18, emissive: c != null ? c : 0xffc72c,
        emissiveIntensity: i != null ? i : 2.0, roughness: 0.6 }, o)),
    /* GLASS (2026-10-09, weekly pass; No.82 slide 02, three critic rounds).
     * A thin transparent shell in a rasteriser is NOT glass, and the two
     * obvious settings are two bugs that cancel. (1) A transparent mesh casts
     * a FULL opaque shadow: No.82's 0.22-opacity shells shadowed the broth
     * inside them completely. (2) Its albedo is still LAMBERT-LIT and
     * alpha-blended over everything behind it: at a pale 0xd8e6f2 the broth
     * region measured mean 107 with the shells and 52 without, so the "milk"
     * was the glass's own diffuse term, hidden for a round only because (1)
     * darkened it. So: a near-black albedo (the diffuse term contributes almost
     * nothing), the read carried by the environment reflection
     * (envMapIntensity, which needs AKT.environment or an envMap), depthWrite
     * off so what is inside still draws, and the userData flag AKT.add reads
     * to take the shell out of the shadow pass both ways. These are No.82's
     * shipped values. Override anything with `o`. */
    glass: (o) => {
      const m = new THREE.MeshStandardMaterial(Object.assign(
        { color: 0x0b0e12, roughness: 0.04, metalness: 0.0, transparent: true,
          opacity: 0.26, side: THREE.DoubleSide, depthWrite: false,
          envMapIntensity: 2.4 }, o));
      m.userData.aktNoShadow = true;
      return m;
    },
  };

  /* ---- material audit --------------------------------------------------- */
  /* AKT.audit(R or scene) (2026-10-09, weekly pass). Two material mistakes
   * cost No.80 and No.82 four critic rounds between them, and each is a fact
   * about the scene graph, readable before anyone looks:
   *  - metal_unlit: a metal (metalness > 0.5) is lit almost entirely by what
   *    it reflects, so with no environment, or a weak one, it renders as matte
   *    grey or black rubber. No.80's aluminium conductor had no environment at
   *    all (a 5.5 from round 1's critic); No.82's steel headplate read matte at
   *    envMapIntensity 0.9 under environmentIntensity 0.34 (0.31 effective) and
   *    read as steel at 2.8 (0.95). Flagged under METAL_ENV_FLOOR, 0.5.
   *  - glass_shadow / glass_milk: a transparent mesh under opacity 0.5 that
   *    still casts a shadow, or whose lit albedo is pale enough to wash what is
   *    behind it (see AKT.mat.glass).
   *  - far_clip (2026-10-25, weekly pass): a visible mesh that reaches past
   *    camera.far along the view is cut by the far plane, and the background
   *    shows through the cut. No.96 slide 04 printed its sky as a "tan wedge"
   *    below the horizon for three critic rounds: far was 2000 km and the ice
   *    plane 6000 km. AKT.setup's camera starts at far 200 scene units, so a
   *    scene built in km or metres meets this the first time it frames wide.
   *    Read from R.camera, so it needs R, not a bare scene.
   *  - coplanar (2026-11-27, weekly pass): two meshes share a face plane, so
   *    the depth test dithers it (see coplanar() below).
   * snapshot() runs it on every frame and pushes the findings onto
   * window.__aktAudit, which render.py records and qa.py WARNs on. It only
   * reads the scene: no pixel changes. Returns the list. */
  const METAL_ENV_FLOOR = 0.5, GLASS_OPACITY = 0.5, GLASS_PALE = 0.2;
  /* faceted (2026-11-24, weekly pass): a mesh whose shared corners carry a
   * normal split between FACET_LO and FACET_HI degrees is a curve or bevel
   * shading as flat bands (see AKT.creaseNormals for the measurement and the
   * runs). Under FACET_LO a step does not print: No.118's bore walls read
   * smooth at 72 segments (5 degrees) and banded at 32 (11.25). Over FACET_HI
   * it is a real corner. Reported when at least FACET_MIN corner positions and
   * FACET_FRAC of the mesh's positions step; a deliberate low-poly object sets
   * userData.faceted = true. Geometry over FACET_MAXV vertices is not read. */
  const FACET_LO = 6, FACET_HI = 40, FACET_MIN = 24, FACET_FRAC = 0.05, FACET_MAXV = 300000, FACET_REPORT = 6;
  const facetCache = new WeakMap();
  function faceted(m, found) {
    const geo = m.geometry;
    if (!geo || !geo.attributes || !geo.attributes.normal || !geo.attributes.position) return;
    if ((m.userData && m.userData.faceted) || (geo.userData && geo.userData.aktCreased)) return;
    const pos = geo.attributes.position, nor = geo.attributes.normal, n = pos.count;
    if (n > FACET_MAXV || n < 3) return;
    let st = facetCache.get(geo);
    if (!st) {
      if (!geo.boundingBox) geo.computeBoundingBox();
      const bb = geo.boundingBox, q = 1e-6 * Math.max(1e-9, bb.max.distanceTo(bb.min));
      const groups = new Map();
      for (let i = 0; i < n; i++) {
        const k = Math.round(pos.getX(i) / q) + ',' + Math.round(pos.getY(i) / q) + ',' + Math.round(pos.getZ(i) / q);
        let g = groups.get(k); if (!g) { g = []; groups.set(k, g); } g.push(i);
      }
      const cLo = Math.cos(FACET_LO * Math.PI / 180), cHi = Math.cos(FACET_HI * Math.PI / 180);
      let stepped = 0, worst = 0;
      for (const g of groups.values()) {
        let hit = false;
        for (let a = 0; a < g.length && !hit; a++) for (let b = a + 1; b < g.length; b++) {
          const i = g[a], j = g[b];
          const d = nor.getX(i) * nor.getX(j) + nor.getY(i) * nor.getY(j) + nor.getZ(i) * nor.getZ(j);
          if (d < cLo && d > cHi) { hit = true; worst = Math.max(worst, Math.acos(Math.min(1, d)) * 180 / Math.PI); break; }
        }
        if (hit) stepped++;
      }
      st = { stepped, positions: groups.size, worst };
      facetCache.set(geo, st);
    }
    // at most FACET_REPORT per scene, so a model of many faceted parts can't
    // crowd the metal and glass findings out of render.py's 60-entry read
    if (st.stepped >= FACET_MIN && st.stepped >= FACET_FRAC * st.positions &&
        found.filter(f => f.kind === 'faceted').length < FACET_REPORT) {
      found.push({ kind: 'faceted', name: m.name || (m.material && m.material.name) || ('mesh ' + m.id),
        geometry: geo.type, stepped: st.stepped, positions: st.positions, worst_deg: +st.worst.toFixed(1) });
    }
  }
  /* coplanar (2026-11-27, weekly pass): two opaque meshes with a flat face on
   * the SAME plane, facing the SAME way, over a shared area. The depth test
   * can't order them, so the face prints as a dither of both colours that
   * critics read as texture, stripes or a speckle (the flow critic's cause d,
   * a texture artifact, on four of six runs in the week to November 27th).
   * No.126 08: a stripe box's end face coincided with the bevelled body's at
   * x = 2.06, and the side glass with the cab side, scored as "the vermilion
   * stripe dithers into streaks"; an earlier run's brass body top sat exactly
   * on its type bed and read as a fingerprint speckle for two rounds (FIELD
   * NOTES). Read from geometry, never pixels: a face is the set of vertices ON
   * a bounding-box plane whose normals point out along that axis (within
   * 32 degrees, so creased bevel corners still count) spanning at least
   * COPLANAR_AREA of that box face, so a cylinder's tangent seam never counts.
   * Only pairs whose relative rotation is axis-aligned are compared, so the
   * test is exact where it speaks. A face meant to sit flush (a decal with
   * polygonOffset, a mesh with depthWrite false) is skipped, and a pair can be
   * marked userData.coplanar = true. */
  const COPLANAR_EPS = 1e-4, COPLANAR_AREA = 0.02, COPLANAR_NORMAL = 0.85,
    COPLANAR_MAXV = 200000, COPLANAR_MAXMESH = 1500, COPLANAR_REPORT = 6;
  const faceCache = new WeakMap();
  function flatFaces(geo) {
    let f = faceCache.get(geo);
    if (f) return f;
    f = [[null, null], [null, null], [null, null]];
    const pos = geo.attributes && geo.attributes.position, nor = geo.attributes && geo.attributes.normal;
    if (pos && nor && pos.count <= COPLANAR_MAXV) {
      if (!geo.boundingBox) geo.computeBoundingBox();
      const bb = geo.boundingBox, lo = [bb.min.x, bb.min.y, bb.min.z], hi = [bb.max.x, bb.max.y, bb.max.z];
      const ext = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2], 1e-9), e = 1e-6 * ext;
      const r = [0, 1, 2].map(() => [null, null]);
      const p = [0, 0, 0], n = [0, 0, 0];
      for (let i = 0; i < pos.count; i++) {
        p[0] = pos.getX(i); p[1] = pos.getY(i); p[2] = pos.getZ(i);
        n[0] = nor.getX(i); n[1] = nor.getY(i); n[2] = nor.getZ(i);
        for (let k = 0; k < 3; k++) for (let sd = 0; sd < 2; sd++) {
          const onPlane = Math.abs(p[k] - (sd ? hi[k] : lo[k])) <= e;
          if (!onPlane || (sd ? n[k] : -n[k]) < COPLANAR_NORMAL) continue;
          const u = (k + 1) % 3, v = (k + 2) % 3;
          const q = r[k][sd] || (r[k][sd] = [Infinity, -Infinity, Infinity, -Infinity]);
          q[0] = Math.min(q[0], p[u]); q[1] = Math.max(q[1], p[u]); q[2] = Math.min(q[2], p[v]); q[3] = Math.max(q[3], p[v]);
        }
      }
      for (let k = 0; k < 3; k++) for (let sd = 0; sd < 2; sd++) {
        const q = r[k][sd]; if (!q) continue;
        const u = (k + 1) % 3, v = (k + 2) % 3;
        const full = Math.max(1e-18, (hi[u] - lo[u]) * (hi[v] - lo[v]));
        if ((q[1] - q[0]) * (q[3] - q[2]) >= COPLANAR_AREA * full) {
          // the face as 4 corners in the geometry's own frame
          const c = [];
          for (const [a, b] of [[q[0], q[2]], [q[1], q[2]], [q[0], q[3]], [q[1], q[3]]]) {
            const w = [0, 0, 0]; w[k] = sd ? hi[k] : lo[k]; w[u] = a; w[v] = b; c.push(w);
          }
          f[k][sd] = c;
        }
      }
    }
    faceCache.set(geo, f);
    return f;
  }
  function depthPlain(m) {
    const mats = Array.isArray(m.material) ? m.material : [m.material];
    return mats.every(mt => mt && mt.visible !== false && mt.depthWrite !== false &&
      mt.depthTest !== false && !mt.polygonOffset);
  }
  function coplanar(meshes, found) {
    const items = [];
    for (const m of meshes.slice(0, COPLANAR_MAXMESH)) {
      if (!m.geometry || (m.userData && m.userData.coplanar) || !depthPlain(m)) continue;
      const faces = flatFaces(m.geometry);
      if (!faces.some(fs => fs[0] || fs[1])) continue;
      if (!m.geometry.boundingSphere) m.geometry.computeBoundingSphere();
      const sph = m.geometry.boundingSphere.clone().applyMatrix4(m.matrixWorld);
      items.push({ m, faces, sph, inv: new THREE.Matrix4().copy(m.matrixWorld).invert() });
    }
    const seen = new Set(), M = new THREE.Matrix4(), v = new THREE.Vector3();
    const nm = m => m.name || ('mesh ' + m.id);
    const hex = m => { const mt = Array.isArray(m.material) ? m.material[0] : m.material;
      return mt && mt.color ? '#' + mt.color.getHexString() : null; };
    for (let a = 0; a < items.length; a++) for (let b = a + 1; b < items.length; b++) {
      if (found.filter(f => f.kind === 'coplanar').length >= COPLANAR_REPORT) return;
      const A = items[a], B = items[b];
      if (A.sph.center.distanceTo(B.sph.center) > A.sph.radius + B.sph.radius + 1e-6) continue;
      M.multiplyMatrices(A.inv, B.m.matrixWorld);
      const el = M.elements, perm = [-1, -1, -1], sgn = [0, 0, 0];
      let aligned = true;
      for (let j = 0; j < 3 && aligned; j++) {
        const col = [el[4 * j], el[4 * j + 1], el[4 * j + 2]], len = Math.hypot(col[0], col[1], col[2]);
        const k = [0, 1, 2].find(i => Math.abs(col[i]) >= 0.9999 * len);
        if (!(len > 0) || k === undefined || perm.includes(k)) aligned = false;
        else { perm[j] = k; sgn[j] = Math.sign(col[k]); }
      }
      if (!aligned) continue;
      const bbA = A.m.geometry.boundingBox;
      const extA = Math.max(bbA.max.x - bbA.min.x, bbA.max.y - bbA.min.y, bbA.max.z - bbA.min.z, 1e-9);
      faces: for (let j = 0; j < 3; j++) for (let sd = 0; sd < 2; sd++) {
        const cb = B.faces[j][sd]; if (!cb) continue;
        const k = perm[j], sa = sgn[j] > 0 ? sd : 1 - sd, ca = A.faces[k][sa];
        if (!ca) continue;
        const pts = cb.map(w => v.set(w[0], w[1], w[2]).applyMatrix4(M).toArray());
        const u = (k + 1) % 3, w2 = (k + 2) % 3;
        if (Math.abs(pts[0][k] - ca[0][k]) > COPLANAR_EPS * extA) continue;
        const bu = [Math.min(...pts.map(q => q[u])), Math.max(...pts.map(q => q[u]))];
        const bv = [Math.min(...pts.map(q => q[w2])), Math.max(...pts.map(q => q[w2]))];
        const au = [Math.min(...ca.map(q => q[u])), Math.max(...ca.map(q => q[u]))];
        const av = [Math.min(...ca.map(q => q[w2])), Math.max(...ca.map(q => q[w2]))];
        const ou = Math.min(au[1], bu[1]) - Math.max(au[0], bu[0]), ov = Math.min(av[1], bv[1]) - Math.max(av[0], bv[0]);
        if (!(ou > 0 && ov > 0)) continue;
        const shared = ou * ov / Math.max(1e-18, Math.min((au[1] - au[0]) * (av[1] - av[0]), (bu[1] - bu[0]) * (bv[1] - bv[0])));
        if (shared < COPLANAR_AREA) continue;
        const key = [nm(A.m), hex(A.m), nm(B.m), hex(B.m), k, sa].join('|');
        // a graded clone (same geometry, a fogged colour) is the same finding
        const dims = m => { const bb = m.geometry.boundingBox || (m.geometry.computeBoundingBox(), m.geometry.boundingBox);
          return [bb.max.x - bb.min.x, bb.max.y - bb.min.y, bb.max.z - bb.min.z].map(d => d.toFixed(3)).join('x'); };
        const kind = [A.m.geometry.type, dims(A.m), B.m.geometry.type, dims(B.m)].join('|');
        if (seen.has(key) || seen.has(kind)) continue;
        seen.add(key); seen.add(kind);
        found.push({ kind: 'coplanar', name: nm(A.m), other: nm(B.m),
          geometry: A.m.geometry.type, other_geometry: B.m.geometry.type,
          color: hex(A.m), other_color: hex(B.m),
          plane: (sa ? '+' : '-') + 'xyz'[k], shared: +Math.min(1, shared).toFixed(2) });
        break faces;
      }
    }
  }
  AKT.audit = function (R) {
    const scene = R && R.isScene ? R : (R && R.scene);
    const found = [];
    if (!scene || !scene.traverse) return found;
    const sceneEnv = !!scene.environment;
    const envI = ('environmentIntensity' in scene && scene.environmentIntensity != null)
      ? scene.environmentIntensity : 1;
    const seen = new Set();
    // three.js draws nothing under an invisible ancestor, so neither does the audit (Codex, PR #422)
    const shown = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
    const cam = (R && !R.isScene && R.camera && R.camera.isCamera) ? R.camera : null;
    let camPos = null, camFwd = null, frustum = null;
    if (cam) {
      try {
        cam.updateMatrixWorld(true);
        camPos = new THREE.Vector3().setFromMatrixPosition(cam.matrixWorld);
        camFwd = new THREE.Vector3(); cam.getWorldDirection(camFwd);
        frustum = new THREE.Frustum().setFromProjectionMatrix(
          new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
      } catch (e) { camPos = null; }
    }
    const farClip = m => {
      if (!camPos || !m.geometry) return;
      try {
        if (!m.geometry.boundingSphere) m.geometry.computeBoundingSphere();
        const bs = m.geometry.boundingSphere;
        if (!bs || !isFinite(bs.radius)) return;
        m.updateMatrixWorld(true);
        const sph = bs.clone().applyMatrix4(m.matrixWorld);
        if (frustum && !frustum.intersectsSphere(sph)) return;   // not in the picture
        // the deepest corner of the world-space box, tighter than the sphere for a plane
        if (!m.geometry.boundingBox) m.geometry.computeBoundingBox();
        const bb = m.geometry.boundingBox, v = new THREE.Vector3();
        let reach = -Infinity;
        for (let k = 0; k < 8; k++) {
          v.set(k & 1 ? bb.max.x : bb.min.x, k & 2 ? bb.max.y : bb.min.y, k & 4 ? bb.max.z : bb.min.z)
            .applyMatrix4(m.matrixWorld);
          reach = Math.max(reach, v.sub(camPos).dot(camFwd));
        }
        if (reach > cam.far * 1.001) {
          found.push({ kind: 'far_clip', name: m.name || (m.material && m.material.name) || ('mesh ' + m.id),
            reach: +reach.toFixed(2), far: +cam.far.toFixed(2) });
        }
      } catch (e) { /* never stops the audit */ }
    };
    // shadow_radius_ignored (2026-11-08, weekly pass): a directional or spot
    // light asked for a penumbra under PCFSoftShadowMap, which ignores
    // shadow.radius, so the cast is hard (No.106 01 and 09). The house rig's
    // own default radius is marked and left alone; a slide's radius is named.
    const rend = (R && !R.isScene && R.renderer && R.renderer.shadowMap) ? R.renderer : null;
    if (rend && rend.shadowMap.enabled && rend.shadowMap.type === THREE.PCFSoftShadowMap) {
      scene.traverse(l => {
        try {
          if (!(l.isDirectionalLight || l.isSpotLight) || !l.castShadow || !l.shadow || !shown(l)) return;
          const r = l.shadow.radius;
          if (r > 1 && !(l.userData && l.userData.aktRigRadius === r)) {
            found.push({ kind: 'shadow_radius_ignored', name: l.name || (l.type + ' ' + l.id),
              radius: +Number(r).toFixed(2) });
          }
        } catch (e) { /* never stops the audit */ }
      });
    }
    const solids = [];
    scene.traverse(m => {
      if (!m.isMesh || !shown(m)) return;
      solids.push(m);
      farClip(m);
      try { faceted(m, found); } catch (e) { /* never stops the audit */ }
      const mats = Array.isArray(m.material) ? m.material : [m.material];
      for (const mt of mats) {
        // an invisible material is never drawn, so it is never audited (Codex, PR #422)
        if (!mt || !mt.isMeshStandardMaterial || mt.visible === false) continue;
        const name = mt.name || m.name || ('mesh ' + m.id);
        const emi = mt.envMapIntensity != null ? mt.envMapIntensity : 1;
        if (mt.metalness > 0.5 && !seen.has(mt.uuid + 'm')) {
          const eff = mt.envMap ? emi : (sceneEnv ? emi * envI : 0);
          if (eff < METAL_ENV_FLOOR) {
            seen.add(mt.uuid + 'm');
            found.push({ kind: 'metal_unlit', name: name,
              metalness: +mt.metalness.toFixed(2), env: mt.envMap ? 'envMap' : (sceneEnv ? 'scene' : 'none'),
              effective: +eff.toFixed(3), floor: METAL_ENV_FLOOR });
          }
        }
        if (mt.transparent && mt.opacity < GLASS_OPACITY && !(mt.transmission > 0)) {
          if (m.castShadow && !seen.has(mt.uuid + 's')) {
            seen.add(mt.uuid + 's');
            found.push({ kind: 'glass_shadow', name: name, opacity: +mt.opacity.toFixed(2) });
          }
          const c = mt.color, lum = c ? 0.2126 * c.r + 0.7152 * c.g + 0.0722 * c.b : 0;
          if (mt.metalness < 0.5 && lum > GLASS_PALE && !seen.has(mt.uuid + 'p')) {
            seen.add(mt.uuid + 'p');
            found.push({ kind: 'glass_milk', name: name, opacity: +mt.opacity.toFixed(2),
              albedo: '#' + c.getHexString(), luminance: +lum.toFixed(3), floor: GLASS_PALE });
          }
        }
      }
    });
    try { groundEdge(R, scene, cam, camPos, shown, found); } catch (e) { /* never stops the audit */ }
    try {
      scene.updateMatrixWorld(true);
      coplanar(frustum ? solids.filter(m => {
        if (!m.geometry) return false;
        if (!m.geometry.boundingSphere) m.geometry.computeBoundingSphere();
        return frustum.intersectsSphere(m.geometry.boundingSphere.clone().applyMatrix4(m.matrixWorld));
      }) : solids, found);
    } catch (e) { /* never stops the audit */ }
    return found;
  };

  /* GROUND EDGE AND FOG SEAM (2026-11-17, weekly machine pass). The ground of a
   * GPU frame ends inside the picture, or meets a sky of another colour, and a
   * critic finds the line a round later: No.98 06 (fog 0x070D16 over bg
   * 0x050A12 and a 12 m floor drew a hard tonal edge behind the copy; an 80 m
   * floor and fog set to bg removed it), No.108 01 and 09 (a patch edge, four
   * pixel rounds), No.116 08 (a lighter trapezoid at upper right and a curved
   * mesh boundary along the bottom, the flow critic's cause d at ship). Read from
   * the scene alone, before anyone looks, and only reported:
   *  - ground_edge: rays through a 12 x 15 grid of the frame that point down
   *    meet the ground's height OUTSIDE the ground's footprint while fog still
   *    lets more than EDGE_VIS of the surface through, and no other mesh is in
   *    the way (a raycast), so the background shows where ground should be.
   *  - fog_seam: the frame shows both sky and fogged ground, the background is
   *    a colour, and the fog colour differs from it by more than FOG_SEAM sRGB
   *    levels in any channel, so the horizon prints a step however far the ground runs.
   * The ground is the visible mesh that is flat (thinnest local axis under a
   * quarter of the next) and level (that axis within 25 degrees of world up)
   * with the largest footprint, under the camera. A mesh whose edge is meant to
   * show (a relief model on a plinth) sets userData.edgeShown = true. */
  const EDGE_VIS = 0.04, FOG_SEAM = 3;   // FOG_SEAM in sRGB levels per channel
  function fogKeep(fog, z) {           // three r170's own fog factor, as kept surface
    if (!fog) return 1;
    if (fog.isFogExp2) return Math.exp(-fog.density * fog.density * z * z);
    if (fog.isFog) {
      const t = Math.min(1, Math.max(0, (z - fog.near) / Math.max(1e-6, fog.far - fog.near)));
      return 1 - t * t * (3 - 2 * t);
    }
    return 1;
  }
  function groundEdge(R, scene, cam, camPos, shown, found) {
    if (!cam || !camPos || !cam.isPerspectiveCamera) return;
    const up = new THREE.Vector3(0, 1, 0);
    let ground = null, best = 0, gbox = null;
    scene.traverse(m => {
      if (!m.isMesh || !shown(m) || !m.geometry) return;
      const mats = Array.isArray(m.material) ? m.material : [m.material];
      if (!mats.some(mt => mt && mt.visible !== false && !(mt.transparent && mt.opacity < 0.5))) return;
      if (!m.geometry.boundingBox) m.geometry.computeBoundingBox();
      const bb = m.geometry.boundingBox;
      if (!bb || bb.isEmpty()) return;
      m.updateMatrixWorld(true);
      const sc = new THREE.Vector3().setFromMatrixScale(m.matrixWorld);
      const ext = [(bb.max.x - bb.min.x) * sc.x, (bb.max.y - bb.min.y) * sc.y, (bb.max.z - bb.min.z) * sc.z];
      const order = [0, 1, 2].sort((a, b) => ext[a] - ext[b]);
      if (!(ext[order[0]] <= 0.25 * ext[order[1]])) return;
      const axis = new THREE.Vector3().setComponent(order[0], 1)
        .transformDirection(m.matrixWorld);
      if (Math.abs(axis.dot(up)) < Math.cos(25 * Math.PI / 180)) return;
      const wb = bb.clone().applyMatrix4(m.matrixWorld);
      const area = (wb.max.x - wb.min.x) * (wb.max.z - wb.min.z);
      if (area > best && camPos.y > wb.min.y) { best = area; ground = m; gbox = wb; }
    });
    if (!ground || (ground.userData && ground.userData.edgeShown)) return;
    const h = (gbox.min.y + gbox.max.y) / 2;
    if (camPos.y <= h) return;
    const others = [];
    scene.traverse(m => { if (m.isMesh && m !== ground && shown(m)) others.push(m); });
    const rc = new THREE.Raycaster();
    const fog = scene.fog, bg = scene.background && scene.background.isColor ? scene.background : null;
    const fwd = new THREE.Vector3(); cam.getWorldDirection(fwd);
    let misses = 0, sky = 0, fogged = 0, worst = null, rays = 0;
    const NX = 12, NY = 15, ndc = new THREE.Vector3(), dir = new THREE.Vector3();
    for (let j = 0; j < NY; j++) {
      for (let i = 0; i < NX; i++) {
        ndc.set(-1 + (2 * i + 1) / NX, -1 + (2 * j + 1) / NY, 0.5).unproject(cam);
        dir.copy(ndc).sub(camPos).normalize();
        rays++;
        if (dir.y >= -1e-6) { sky++; continue; }
        const t = (h - camPos.y) / dir.y;
        const hit = camPos.clone().addScaledVector(dir, t);
        const z = hit.clone().sub(camPos).dot(fwd);      // view depth, what three's fog reads
        if (z > cam.far) { sky++; continue; }
        const inside = hit.x >= gbox.min.x && hit.x <= gbox.max.x && hit.z >= gbox.min.z && hit.z <= gbox.max.z;
        const keep = fogKeep(fog, z);
        if (inside) { if (keep < 0.5) fogged++; continue; }
        if (keep <= EDGE_VIS) { sky++; continue; }        // fogged out: reads as sky
        rc.set(camPos, dir); rc.far = t;
        let blocked = false;
        try { blocked = others.length > 0 && rc.intersectObjects(others, false).length > 0; } catch (e) {}
        if (blocked) continue;
        misses++;
        if (!worst || keep > worst.keep) worst = { keep: keep, x: (i + 0.5) / NX, y: 1 - (j + 0.5) / NY };
      }
    }
    const name = ground.name || (ground.material && ground.material.name) || ('mesh ' + ground.id);
    if (misses) {
      found.push({ kind: 'ground_edge', name: name, rays: misses, of: rays,
        surface_kept: +worst.keep.toFixed(2), at: [+worst.x.toFixed(2), +worst.y.toFixed(2)],
        footprint: [+(gbox.max.x - gbox.min.x).toFixed(1), +(gbox.max.z - gbox.min.z).toFixed(1)] });
    }
    if (fog && bg && fog.color && sky && fogged) {
      // compared as the sRGB levels the slide wrote (getHex), not linear floats
      const fh = fog.color.getHex(), bh = bg.getHex();
      let d = 0;
      for (const sh of [16, 8, 0]) d = Math.max(d, Math.abs(((fh >> sh) & 255) - ((bh >> sh) & 255)));
      if (d > FOG_SEAM) {
        found.push({ kind: 'fog_seam', name: name, fog: '#' + fog.color.getHexString(),
          bg: '#' + bg.getHexString(), step: d });
      }
    }
  }

  /* ---- stage furniture -------------------------------------------------- */
  AKT.ground = function (R, o) {
    o = o || {};
    const g = new THREE.Mesh(new THREE.PlaneGeometry(o.size || 60, o.size || 60),
      new THREE.MeshStandardMaterial({ color: o.color != null ? o.color : 0x0e2138,
        roughness: o.roughness != null ? o.roughness : 0.95, metalness: 0 }));
    g.rotation.x = -Math.PI / 2; g.position.y = o.y || 0;
    g.receiveShadow = true; R.scene.add(g);
    return g;
  };

  // CONTACT AO FOR A FLAT OBJECT LYING ON THE GROUND (2026-08-15).
  //
  // A sheet of paper 15 mm thick lying on a floor under a near-overhead key
  // casts a shadow map footprint of essentially zero, so the object reads as a
  // decal pasted onto the render rather than a thing resting on a surface. Run
  // No.34 shipped nine slides whose entire central motif was loose paper, and
  // the scorer's verdict on all of it was "flat grey polygons with no shadow".
  // Shadow maps cannot fix that; the darkening under a flat object is contact
  // occlusion, not a cast shadow, and it has to be authored.
  //
  // Draws a soft elliptical AO decal on the ground just under `mesh`, matched
  // to its footprint and rotation. The gradient canvas is built once per
  // renderer and shared.
  AKT.contactAO = function (R, mesh, o) {
    o = o || {};
    if (!R.__aoTex) {
      const c = document.createElement('canvas'); c.width = c.height = 256;
      const g = c.getContext('2d');
      const rad = g.createRadialGradient(128, 128, 8, 128, 128, 126);
      rad.addColorStop(0.00, 'rgba(0,0,0,0.92)');
      rad.addColorStop(0.42, 'rgba(0,0,0,0.55)');
      rad.addColorStop(0.74, 'rgba(0,0,0,0.16)');
      rad.addColorStop(1.00, 'rgba(0,0,0,0)');
      g.fillStyle = rad; g.fillRect(0, 0, 256, 256);
      R.__aoTex = new THREE.CanvasTexture(c);
    }
    mesh.updateMatrixWorld(true);
    const bb = new THREE.Box3().setFromObject(mesh);
    const sx = (bb.max.x - bb.min.x), sz = (bb.max.z - bb.min.z);
    const spread = o.spread != null ? o.spread : 1.34;
    const m = new THREE.Mesh(
      new THREE.PlaneGeometry(sx * spread, sz * spread),
      new THREE.MeshBasicMaterial({ map: R.__aoTex, transparent: true,
        opacity: o.opacity != null ? o.opacity : 0.72,
        depthWrite: false, blending: THREE.NormalBlending }));
    m.rotation.x = -Math.PI / 2;
    m.position.set((bb.min.x + bb.max.x) / 2, (o.y != null ? o.y : 0.0035),
                   (bb.min.z + bb.max.z) / 2);
    m.renderOrder = -1;
    R.scene.add(m);
    return m;
  };

  /* AKT.contactShadow (2026-12-24, weekly pass): a soft cast measured from the
   * object's own shape where it meets the ground, with no shadow map. The
   * three.js webgl_shadow_contact recipe (https://threejs.org/examples/
   * webgl_shadow_contact.html; drei ContactShadows), re-implemented here with
   * no addon: an orthographic camera at the ground looks UP through `height`
   * scene units, renders only `target` (layer 31) with a depth material whose
   * alpha is (1 - depth) x darkness, so what touches the ground prints darkest
   * and what stands `height` above it prints nothing; two separable 9-tap blur
   * passes (blur, then blur x 0.4) soften it; a ground-plane decal carries it.
   * Why: the scorer's "floats / no contact shadow" theme reached 2 real runs in
   * the week to December 24th (No.142 06's hanging tyre and 08's stake, No.143
   * 04's fluke), the trigger the 2026-11 FIELD_NOTES park named. AKT.contactAO
   * is a footprint blob that ignores shape; this reads the shape: each tyre
   * gets its own pad, a stake its own point.
   *   AKT.contactShadow(R, target, {y: 0, height: 0.5, blur: 3.5, darkness: 1.2,
   *     opacity: 0.85, pad: 1.5, res: 512})  -> the decal mesh (already added)
   * Static: it renders once, so call it after the target is posed and before
   * AKT.snapshot. Lift: the decal sits y + 0.002 to stay off the ground plane
   * (and polygonOffset keeps it out of the coplanar audit's way). Verified by
   * tests/akthree_contact_shadow_verify.py. */
  AKT.contactShadow = function (R, target, o) {
    o = o || {};
    const r = R.renderer, LAYER = 31;
    target.updateMatrixWorld(true);
    const bb = new THREE.Box3().setFromObject(target);
    if (bb.isEmpty()) return null;
    const y = o.y != null ? o.y : 0;
    const pad = o.pad != null ? o.pad : 1.5;
    const size = Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) * pad;
    const cx = (bb.min.x + bb.max.x) / 2, cz = (bb.min.z + bb.max.z) / 2;
    const height = o.height != null ? o.height : Math.max(0.05, (bb.max.y - y) * 0.35);
    const res = o.res || 512;
    const blur = o.blur != null ? o.blur : 3.5;
    const darkness = o.darkness != null ? o.darkness : 1.2;
    const opt = { generateMipmaps: false, depthBuffer: true };
    const rtA = new THREE.WebGLRenderTarget(res, res, opt);
    const rtB = new THREE.WebGLRenderTarget(res, res, opt);
    const cam = new THREE.OrthographicCamera(-size / 2, size / 2, size / 2, -size / 2, 0, height);
    cam.position.set(cx, y, cz);
    cam.up.set(0, 0, 1);
    cam.lookAt(cx, y + 1, cz);   // looking up; screen right = world +x, screen up = world +z
    cam.layers.set(LAYER);
    cam.updateMatrixWorld(true);
    const depthMat = new THREE.MeshDepthMaterial();
    depthMat.side = THREE.DoubleSide;
    depthMat.depthTest = false; depthMat.depthWrite = false;
    depthMat.userData.darkness = { value: darkness };
    depthMat.onBeforeCompile = (sh) => {
      sh.uniforms.darkness = depthMat.userData.darkness;
      sh.fragmentShader = 'uniform float darkness;\n' + sh.fragmentShader.replace(
        'gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );',
        'gl_FragColor = vec4( vec3( 0.0 ), ( 1.0 - fragCoordZ ) * darkness );');
    };
    const blurMat = new THREE.ShaderMaterial({
      uniforms: { tDiffuse: { value: null }, dir: { value: new THREE.Vector2() } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }',
      fragmentShader: 'uniform sampler2D tDiffuse; uniform vec2 dir; varying vec2 vUv;\n' +
        'void main(){ vec4 s = vec4(0.0);\n' +
        ' s += texture2D(tDiffuse, vUv - 4.0*dir) * 0.051; s += texture2D(tDiffuse, vUv - 3.0*dir) * 0.0918;\n' +
        ' s += texture2D(tDiffuse, vUv - 2.0*dir) * 0.12245; s += texture2D(tDiffuse, vUv - dir) * 0.1531;\n' +
        ' s += texture2D(tDiffuse, vUv) * 0.1633;\n' +
        ' s += texture2D(tDiffuse, vUv + dir) * 0.1531; s += texture2D(tDiffuse, vUv + 2.0*dir) * 0.12245;\n' +
        ' s += texture2D(tDiffuse, vUv + 3.0*dir) * 0.0918; s += texture2D(tDiffuse, vUv + 4.0*dir) * 0.051;\n' +
        ' gl_FragColor = s; }',
      depthTest: false, depthWrite: false });
    const quadScene = new THREE.Scene();
    const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), blurMat);
    quad.frustumCulled = false;
    quadScene.add(quad);
    const quadCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    // render state to restore
    const prev = { rt: r.getRenderTarget(), alpha: r.getClearAlpha(), color: new THREE.Color(),
      bg: R.scene.background, over: R.scene.overrideMaterial, auto: r.autoClear };
    r.getClearColor(prev.color);
    const masks = [];
    target.traverse((m) => { masks.push([m, m.layers.mask]); m.layers.enable(LAYER); });
    try {
      R.scene.background = null;
      R.scene.overrideMaterial = depthMat;
      r.autoClear = true;
      r.setClearColor(0x000000, 0);
      r.setRenderTarget(rtA); r.clear();
      r.render(R.scene, cam);
      R.scene.overrideMaterial = prev.over;
      const pass = (amount) => {
        blurMat.uniforms.tDiffuse.value = rtA.texture;
        blurMat.uniforms.dir.value.set(amount / 256, 0);
        r.setRenderTarget(rtB); r.clear(); r.render(quadScene, quadCam);
        blurMat.uniforms.tDiffuse.value = rtB.texture;
        blurMat.uniforms.dir.value.set(0, amount / 256);
        r.setRenderTarget(rtA); r.clear(); r.render(quadScene, quadCam);
      };
      pass(blur);
      pass(blur * 0.4);
    } finally {
      for (const [m, mask] of masks) m.layers.mask = mask;
      R.scene.background = prev.bg;
      R.scene.overrideMaterial = prev.over;
      r.autoClear = prev.auto;
      r.setClearColor(prev.color, prev.alpha);
      r.setRenderTarget(prev.rt);
    }
    rtB.dispose(); blurMat.dispose(); depthMat.dispose(); quad.geometry.dispose();
    const decal = new THREE.Mesh(new THREE.PlaneGeometry(size, size),
      new THREE.MeshBasicMaterial({ map: rtA.texture, transparent: true, depthWrite: false,
        opacity: o.opacity != null ? o.opacity : 0.85, polygonOffset: true,
        polygonOffsetFactor: -1, polygonOffsetUnits: -1, toneMapped: false }));
    // The capture's screen right is world +x and its screen up world +z. A plane
    // laid flat with rotation.x = -PI/2 runs its v along -z, so scale.y = -1
    // turns v to +z (three flips the winding for a mirrored matrix).
    decal.rotation.x = -Math.PI / 2;
    decal.scale.y = -1;
    decal.position.set(cx, y + 0.002, cz);
    decal.renderOrder = 1;
    decal.castShadow = false; decal.receiveShadow = false;
    decal.userData.coplanar = true;
    decal.name = 'contactShadow';
    R.scene.add(decal);
    return decal;
  };

  // THE DECK'S PAPER GRAMMAR, PROJECTED (2026-08-15). Returns the four ground
  // corners of a flat sheet in screen space so a slide can stroke its outline
  // in SVG: SOLID for a record that was fetched and read, DASHED for one that
  // was refused or does not exist. Rendering alone cannot carry that
  // distinction, because two blank sheets under the same light look identical;
  // the outline is the only thing that states it.
  AKT.sheetOutline = function (R, mesh, project) {
    mesh.updateMatrixWorld(true);
    const p = mesh.geometry.parameters;
    const hw = (p.width || 1) / 2, hd = (p.depth || p.height || 1) / 2;
    const y = (p.height && p.depth) ? p.height / 2 : 0.01;
    return [[-hw, y, -hd], [hw, y, -hd], [hw, y, hd], [-hw, y, hd]]
      .map(c => {
        const v = new THREE.Vector3(c[0], c[1], c[2]);
        mesh.localToWorld(v);
        return project(v.x, v.y, v.z);
      });
  };

  /* ---- screen-space annotation ----------------------------------------- */
  /* A DECLARATION POINTING AT NOTHING (2026-08-20, run No.38). Slide 06's four
   * dashed gold origin contours were the deck's most carefully reasoned
   * accuracy device and its worst defect: they were HARDCODED SCREEN ELLIPSES
   * while the parts they name were placed by a 3D camera. Every one of them
   * enclosed bare foam. Nine pixel critics scored that deck 4.28 while machine
   * QA was WARN with zero fails, because no gate can see that a circle drawn at
   * (540, 700) is not around the thing the label says it is around.
   *
   * The repair is arithmetic, not vigilance: ANYTHING POSITIONED IN SCREEN
   * SPACE THAT NAMES SOMETHING POSITIONED BY A CAMERA IS DERIVED FROM THAT
   * THING'S PROJECTED BOUNDING BOX. This is that derivation, committed once so
   * the next slide reaches for it instead of typing coordinates.
   *
   *   const b = AKT.screenBox(R, part);        // one mesh, a group, or an array
   *   cx.ellipse(b.cx, b.cy, b.rx + 20, b.ry + 16, 0, 0, Math.PI * 2);
   *   AK.canvasLabel(cx, b.x + b.w + 12, b.cy, "ORIGIN NOT ESTABLISHED HERE");
   *
   * Returns { x, y, w, h, cx, cy, rx, ry, corners, offscreen, behind } in
   * DESIGN px (the slide's CSS pixel grid, 1080x1350 by default -- NOT the 2x
   * backing store), so the rect drops straight into canvas 2D after the
   * customary cx.scale(2,2), into SVG, or into a data-encodes declaration.
   *
   * WHY THE 8 GEOMETRY CORNERS AND NOT Box3.setFromObject: a world-space AABB
   * projected corner by corner is the AABB of a box that has already been
   * axis-aligned in WORLD space, so a part rotated 40 degrees gets a screen
   * box noticeably larger than its silhouette. Each mesh's OWN local bounding
   * box is transformed by its own matrixWorld, which is the tightest thing
   * available without reading every vertex.
   *
   * `behind` is true when any corner sits behind the camera, where the
   * perspective divide flips sign and a projected point is meaningless. The
   * box is still returned (clamped nowhere) but a slide must not annotate off
   * it; move the camera or the part instead. `offscreen` is true when the box
   * lies entirely outside the frame, which is the other silent way an
   * annotation ends up pointing at nothing.
   */
  AKT.screenBox = function (R, target, o) {
    o = o || {};
    const W = o.w || R.w || 1080, H = o.h || R.h || 1350;
    const padX = o.padX != null ? o.padX : (o.pad || 0);
    const padY = o.padY != null ? o.padY : (o.pad || 0);
    // The camera and every world matrix must be current or this silently
    // projects against last frame's pose.
    R.scene.updateMatrixWorld(true);
    R.camera.updateMatrixWorld(true);
    R.camera.updateProjectionMatrix();

    const meshes = [];
    const collect = (t) => {
      if (!t) return;
      if (Array.isArray(t)) { t.forEach(collect); return; }
      if (t.isMesh && t.geometry) meshes.push(t);
      else if (t.traverse) t.traverse(m => { if (m.isMesh && m.geometry) meshes.push(m); });
    };
    collect(target);
    if (!meshes.length) {
      throw new Error("AK CONTRACT: AKT.screenBox: nothing to bound -- the "
        + "target holds no mesh with geometry, so any annotation derived from "
        + "it would point at nothing (which is the defect this exists to stop)");
    }

    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    let behind = false;
    const corners = [];
    const v = new THREE.Vector3();
    for (const m of meshes) {
      if (!m.geometry.boundingBox) m.geometry.computeBoundingBox();
      const b = m.geometry.boundingBox;
      for (const px of [b.min.x, b.max.x])
        for (const py of [b.min.y, b.max.y])
          for (const pz of [b.min.z, b.max.z]) {
            v.set(px, py, pz).applyMatrix4(m.matrixWorld);
            const cam = v.clone().applyMatrix4(R.camera.matrixWorldInverse);
            if (cam.z > -R.camera.near) behind = true;   // behind the lens
            v.project(R.camera);
            const sx = (v.x * 0.5 + 0.5) * W, sy = (-v.y * 0.5 + 0.5) * H;
            corners.push([sx, sy]);
            if (sx < x0) x0 = sx;
            if (sy < y0) y0 = sy;
            if (sx > x1) x1 = sx;
            if (sy > y1) y1 = sy;
          }
    }
    x0 -= padX; x1 += padX; y0 -= padY; y1 += padY;
    const box = {
      x: x0, y: y0, w: x1 - x0, h: y1 - y0,
      cx: (x0 + x1) / 2, cy: (y0 + y1) / 2,
      rx: (x1 - x0) / 2, ry: (y1 - y0) / 2,
      corners: corners, behind: behind,
      offscreen: (x1 < 0 || y1 < 0 || x0 > W || y0 > H)
    };
    if (behind || box.offscreen) {
      // Loud, because both states produce a rectangle that looks perfectly
      // reasonable in the source and encloses nothing in the render. qa.py
      // FAILS on the AK CONTRACT prefix.
      try {
        console.error("AK CONTRACT: AKT.screenBox: the target is "
          + (behind ? "partly BEHIND the camera" : "entirely OFF the frame")
          + " (box " + [box.x, box.y, box.w, box.h].map(Math.round).join(", ")
          + " in " + W + "x" + H + "), so anything drawn from this box points "
          + "at nothing. Move the camera or the part, do not annotate it.");
      } catch (e) {}
    }
    return box;
  };

  // The single point form, same units: world -> design px.
  AKT.projectPoint = function (R, x, y, z, o) {
    o = o || {};
    const W = o.w || R.w || 1080, H = o.h || R.h || 1350;
    R.camera.updateMatrixWorld(true);
    R.camera.updateProjectionMatrix();
    const v = new THREE.Vector3(x, y, z);
    const cam = v.clone().applyMatrix4(R.camera.matrixWorldInverse);
    v.project(R.camera);
    return { x: (v.x * 0.5 + 0.5) * W, y: (-v.y * 0.5 + 0.5) * H,
             behind: cam.z > -R.camera.near };
  };

  /* ---- geometry helpers ------------------------------------------------- */
  // Tube along a polyline (array of [x,y,z]) — pipes, routes, cables in 3D.
  AKT.tube = function (points, radius, mat, o) {
    o = o || {};
    const curve = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(p[0], p[1], p[2])),
      false, 'catmullrom', o.tension != null ? o.tension : 0.5);
    const geo = new THREE.TubeGeometry(curve, o.segments || 120, radius, o.radial || 20, false);
    return new THREE.Mesh(geo, mat);
  };
  // Lathe from a 2D profile (array of [x,y]) — vessels, turbines, valves.
  AKT.lathe = function (profile, mat, o) {
    o = o || {};
    const pts = profile.map(p => new THREE.Vector2(p[0], p[1]));
    return new THREE.Mesh(new THREE.LatheGeometry(pts, o.segments || 64), mat);
  };
  // Extruded 2D shape (array of [x,y]) — plaques, arrows, silhouettes with depth.
  // Creased by default (2026-11-24): smooth across curve and bevel segments,
  // hard at corners sharper than o.crease degrees (40). o.crease false keeps
  // three's per-face normals, which print every segment as a flat band.
  AKT.extrude = function (outline, depth, mat, o) {
    o = o || {};
    const shape = new THREE.Shape(outline.map(p => new THREE.Vector2(p[0], p[1])));
    const geo = new THREE.ExtrudeGeometry(shape, {
      depth, bevelEnabled: o.bevel !== false,
      bevelThickness: o.bevelThickness || depth * 0.06,
      bevelSize: o.bevelSize || depth * 0.05, bevelSegments: o.bevelSegments || 3 });
    if (o.crease !== false) AKT.creaseNormals(geo, o.crease != null ? o.crease : 40);
    return new THREE.Mesh(geo, mat);
  };

  /* ---- creased normals (2026-11-24, weekly machine pass) -----------------
   * AKT.creaseNormals(geometry, angleDeg = 40) -> the same geometry, in place.
   * three r170's ExtrudeGeometry is NON-INDEXED and computes one normal per
   * face, so every curve segment of a wall and every bevel segment shades as
   * its own flat band: measured on a 32-segment ring with a 2-segment bevel,
   * 6183 shared corners carry a 3 to 35 degree normal split (a facet step) and
   * LatheGeometry or CylinderGeometry carry none. That is No.118 02's "banded
   * bore walls" (two critic rounds, cured by 72 segments), No.123's flat-shaded
   * module edges and No.122's caliper "box primitives": the light catches a
   * polygon where the object is round. This averages the face normals of every
   * corner that shares a position, over faces within angleDeg of the corner's
   * own face, so curves and bevels shade smooth and real corners stay hard.
   * The average is weighted by face AREA (the hard-surface "weighted normals"
   * practice): a large flat cap keeps its own normal at the rim instead of
   * taking the bevel's tilt across the whole face, so it reads flat and the
   * bevel carries the turn. Unweighted, the ring in the test shaded its top
   * as a shallow dome.
   * Indexed geometry is converted to non-indexed first (returned as a new
   * geometry then: use the return value). Same idea as three's addon
   * BufferGeometryUtils.toCreasedNormals, written out here so the bench takes
   * no addon. AKT.audit reports a mesh that still needs it (kind 'faceted'). */
  AKT.creaseNormals = function (geometry, angleDeg) {
    const geo = geometry.index ? geometry.toNonIndexed() : geometry;
    const pos = geo.attributes.position, n = pos.count;
    const cosT = Math.cos((angleDeg != null ? angleDeg : 40) * Math.PI / 180);
    const fx = new Float64Array(n / 3), fy = new Float64Array(n / 3), fz = new Float64Array(n / 3);
    const fa = new Float64Array(n / 3);        // face area: the weight in the average
    for (let f = 0; f < n / 3; f++) {
      const a = 3 * f;
      const ax = pos.getX(a), ay = pos.getY(a), az = pos.getZ(a);
      const ux = pos.getX(a + 1) - ax, uy = pos.getY(a + 1) - ay, uz = pos.getZ(a + 1) - az;
      const vx = pos.getX(a + 2) - ax, vy = pos.getY(a + 2) - ay, vz = pos.getZ(a + 2) - az;
      let cx = uy * vz - uz * vy, cy = uz * vx - ux * vz, cz = ux * vy - uy * vx;
      const l = Math.hypot(cx, cy, cz) || 1;
      fx[f] = cx / l; fy[f] = cy / l; fz[f] = cz / l; fa[f] = l;
    }
    if (!geo.boundingBox) geo.computeBoundingBox();
    const bb = geo.boundingBox, q = 1e-6 * Math.max(1e-9, bb.max.distanceTo(bb.min));
    const key = i => Math.round(pos.getX(i) / q) + ',' + Math.round(pos.getY(i) / q) + ',' + Math.round(pos.getZ(i) / q);
    const groups = new Map();
    for (let i = 0; i < n; i++) {
      const k = key(i); let g = groups.get(k);
      if (!g) { g = []; groups.set(k, g); }
      g.push(i);
    }
    const out = new Float32Array(n * 3);
    for (const g of groups.values()) {
      for (const i of g) {
        const fi = (i / 3) | 0;
        let sx = 0, sy = 0, sz = 0;
        for (const j of g) {
          const fj = (j / 3) | 0;
          if (fx[fi] * fx[fj] + fy[fi] * fy[fj] + fz[fi] * fz[fj] >= cosT) {
            sx += fa[fj] * fx[fj]; sy += fa[fj] * fy[fj]; sz += fa[fj] * fz[fj];
          }
        }
        const l = Math.hypot(sx, sy, sz) || 1;
        out[3 * i] = sx / l; out[3 * i + 1] = sy / l; out[3 * i + 2] = sz / l;
      }
    }
    geo.setAttribute('normal', new THREE.BufferAttribute(out, 3));
    geo.userData.aktCreased = true;
    return geo;
  };

  /* ---- render ------------------------------------------------------------ */
  // Renders one still, waits a paint tick, then ASSERTS the frame is not black
  // (research-documented headless failure modes: first-paint race and silent
  // 2D fallback). Returns {ok, variance, litCount}; on ok=false the slide MUST
  // fall back to its Canvas/AK3D design rather than ship a black rectangle.
  //
  // TWO accept paths, OR'd (purely additive -- a frame the old logic accepted
  // is still accepted, so no existing full-bleed scene regresses):
  //  (1) global 24-sample mean/variance (the historic full-scene check), and
  //  (2) COVERAGE: a dense strided read counts pixels carrying real light; a
  //      lit cluster >= LIT_MIN passes. This fixes the silent false-fail on an
  //      OBJECT HERO that fills only part of the frame over a transparent/dark
  //      empty background (run 2026-07-21 S6: the akthree beluga's lit subject
  //      is a minority of the frame, so the 24 sparse points read ~0 and the
  //      frame was wrongly judged dead, forcing the flat Canvas fallback).
  // The DEAD-CANVAS CONTRACT is preserved: a genuinely black/empty frame has
  // litCount 0 AND fails the mean/variance path, so it still returns ok=false.
  AKT.snapshot = async function (R, o) {
    o = o || {};
    try {
      // the LATEST audit of each scene: a material repaired between two
      // snapshots must not be reported from the first (Codex, PR #422)
      const by = window.__aktAuditByScene || (window.__aktAuditByScene = {});
      by[R.scene.uuid] = AKT.audit(R).slice(0, 60);
      window.__aktAudit = [].concat(...Object.values(by)).slice(0, 60);
    } catch (e) { /* the audit never stops a render */ }
    R.renderer.render(R.scene, R.camera);
    await new Promise(r => requestAnimationFrame(() => r()));
    let ok = true, variance = -1, litCount = -1;
    try {
      const gl = R.renderer.getContext();
      const W = gl.drawingBufferWidth, H = gl.drawingBufferHeight;
      // (1) historic sparse mean/variance (unchanged coordinates + formula)
      const N = 24, px = new Uint8Array(4);
      let sum = 0, sum2 = 0;
      for (let i = 0; i < N; i++) {
        const x = ((i * 2654435761) >>> 8) % W;
        const y = ((i * 40503) >>> 4) % H;
        gl.readPixels(x, y, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
        const v = (px[0] + px[1] + px[2]) / 3;
        sum += v; sum2 += v * v;
      }
      variance = sum2 / N - (sum / N) * (sum / N);
      const meanVarOK = (sum / N > 1) || variance > 1;
      // (2) coverage: one full-buffer read, strided lit-pixel count
      const LIT_FLOOR = o.litFloor != null ? o.litFloor : 12;   // luminance/255
      const STRIDE = o.stride != null ? o.stride : 8;
      const buf = new Uint8Array(W * H * 4);
      gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, buf);
      let sampled = 0, lit = 0;
      for (let y = 0; y < H; y += STRIDE) {
        for (let x = 0; x < W; x += STRIDE) {
          const p = (y * W + x) * 4;
          sampled++;
          if ((buf[p] + buf[p + 1] + buf[p + 2]) / 3 > LIT_FLOOR) lit++;
        }
      }
      litCount = lit;
      // a real lit subject far exceeds this; a dead/black frame gives exactly 0
      const LIT_MIN = o.litMin != null ? o.litMin
        : Math.max(48, Math.round(sampled * 0.0008));
      ok = meanVarOK || lit >= LIT_MIN;
    } catch (e) { /* readPixels unavailable: trust the render */ }
    // SUPERSAMPLE (opt-in, see setup): resolve the offscreen GL frame into the
    // slide's canvas. Only a frame that passed: a failed one leaves the canvas
    // untouched for the slide's own fallback to paint.
    if (R.supersample && R.target && ok && o.resolve !== false) {
      AKT.drawDown(R.target.getContext('2d'), R.glCanvas);
    }
    return { ok, variance, litCount };
  };

  /* ---- object hero ------------------------------------------------------ */
  // Raises the rendered-hero floor for a single foreground object that must
  // read as a SILHOUETTE against a darker background (the backlit-machine
  // case). The failure mode this guards: a dark object under a key+fill+
  // ambient rig reads as a flat blob because nothing carves its contour --
  // run 2026-07-12 S6 (the backlit quadcopter) read as a blob and scored the
  // deck's weakest criterion until a hand-added warm rim from the light
  // direction + a scale bump made the profile read. This encodes both moves.
  //
  //   const g = new THREE.Group(); /* build hero, add to scene */ AKT.add(R,g);
  //   AKT.objectHero(R, g, { toward:[6,2.6,-4], keyColor:0xffb070, height:2.4 });
  //
  // toward = the direction the KEY light comes FROM (so the separation edge
  // reads warm on the same side the key/fire lights it). height (optional) =
  // target world-space height the hero is scaled to fill (the scale bump).
  // The rim is a DirectionalLight placed on the FAR side of the subject from
  // the camera (the geometry that produces a contour-carving backlight; a
  // key-side rim alone leaves the profile flat), leaned toward the key side,
  // aimed at the subject center so it works wherever the hero sits.
  // Returns { rim, center, radius }. Opt-in; existing scenes are unaffected.
  AKT.fitHeight = function (group, worldHeight) {
    group.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(group);
    const size = new THREE.Vector3(); box.getSize(size);
    if (size.y > 1e-6) group.scale.multiplyScalar(worldHeight / size.y);
    return group;
  };
  AKT.objectHero = function (R, group, o) {
    o = o || {};
    if (o.height) AKT.fitHeight(group, o.height);
    group.updateMatrixWorld(true);
    const box = new THREE.Box3().setFromObject(group);
    const center = new THREE.Vector3(); box.getCenter(center);
    const size = new THREE.Vector3(); box.getSize(size);
    const radius = (Math.max(size.x, size.y, size.z) * 0.5) || 1;
    // far side of the subject from the camera = where a rim/backlight lives
    const away = center.clone().sub(R.camera.position).normalize();
    const dist = o.dist != null ? o.dist : Math.max(4, radius * 4);
    const lift = o.lift != null ? o.lift : radius * 1.2;
    const pos = center.clone().add(away.multiplyScalar(dist));
    pos.y += lift;
    if (o.toward) {  // lean the rim toward the key side (stays mostly behind)
      const k = new THREE.Vector3(o.toward[0], o.toward[1], o.toward[2]);
      if (k.lengthSq() > 1e-9) pos.add(k.normalize().multiplyScalar(o.keyLean != null ? o.keyLean : dist * 0.5));
    }
    const rim = new THREE.DirectionalLight(o.keyColor != null ? o.keyColor : 0xffb070,
      o.intensity != null ? o.intensity : 1.7);
    rim.position.copy(pos);
    rim.target.position.copy(center);
    R.scene.add(rim); R.scene.add(rim.target);
    return { rim, center, radius };
  };

  return AKT;
}

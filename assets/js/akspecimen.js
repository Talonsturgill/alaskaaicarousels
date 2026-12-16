/* akspecimen.js — No.138 (2026-12-15), "The Lifted Parcel". Classic script, global AKSPEC.
 *
 * DECK FURNITURE, shared on purpose (bespoke_check strips <script src> as harness, the same
 * reasoning as akparcel.js and akmackenzie.js): a DEM loader that reads both cell conventions,
 * an oblique terrain-specimen renderer that can lift a real outline out of the ground as a slab,
 * a sky-model sky with a Belt of Venus band, survey lath, and a small locator inset. Every frame's
 * composition, camera and copy stay its own code.
 *
 *   const D = await AKSPEC.loadDEM('@@ASSETS@@/geo/ak-houston-dem');
 *   const mask = AKSPEC.maskFromGeo(geo, V, W, H)          // plan-px raster of an outline (1 inside)
 *   AKSPEC.oblique(ctx, {dem: D, V, W, H, plan:[x0,y0,x1,y1], horizon, squash, vePx, step, slab:{mask, lift, thick}, seed})
 *      -> {toScreen(px,py) -> [sx,sy] on the ground, slabTop(px,py)}
 *   AKSPEC.sky(ctx, W, H, {top, mid, horizonY, belt, beltH, teal})
 *   AKSPEC.lath(ctx, x, y, {len, angle, lying, tied, flag})
 *
 * Light is a SKY MODEL: eight azimuths at 35 degrees elevation, equal weights, no key, no sun.
 */
(function (global) {
  "use strict";
  const S = {};
  const KM_PER_DEG_LAT = 111.32;

  S.loadDEM = async function (base) {
    const meta = await (await fetch(base + '.json')).json();
    const buf = await (await fetch(base + '.bin')).arrayBuffer();
    const half = /\(i \+ 0\.5\)/.test(meta.projection || '') ? 0.5 : 0;
    const dem = new Int16Array(buf);
    function at(lon, lat) {
      const m = meta, fx = (lon - m.west) / m.dlon - half, fy = (m.north - lat) / m.dlat - half;
      const i = Math.max(0, Math.min(m.cols - 2, Math.floor(fx))), j = Math.max(0, Math.min(m.rows - 2, Math.floor(fy)));
      const tx = Math.max(0, Math.min(1, fx - i)), ty = Math.max(0, Math.min(1, fy - j)), c = m.cols;
      const a = dem[j * c + i], b = dem[j * c + i + 1], e = dem[(j + 1) * c + i], f = dem[(j + 1) * c + i + 1];
      return (a * (1 - tx) + b * tx) * (1 - ty) + (e * (1 - tx) + f * tx) * ty;
    }
    return { meta, at };
  };

  /* A local equal-scale plan view (east right, north up), kmPx pixels per km. */
  S.view = function (o) {
    const coslat = Math.cos(o.lat0 * Math.PI / 180), pyDeg = KM_PER_DEG_LAT * o.kmPx, pxDeg = pyDeg * coslat;
    return { kmPx: o.kmPx,
      xy: (lon, lat) => [o.x0 + (lon - o.lon0) * pxDeg, o.y0 - (lat - o.lat0) * pyDeg],
      ll: (x, y) => [o.lon0 + (x - o.x0) / pxDeg, o.lat0 - (y - o.y0) / pyDeg] };
  };

  /* Rasterise a GeoJSON outline into a plan-px mask (Uint8, 1 inside). */
  S.maskFromGeo = function (geo, V, W, H) {
    const c = document.createElement('canvas'); c.width = W; c.height = H;
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.beginPath();
    const polys = [];
    (geo.features || [geo]).forEach(f => {
      const g = f.geometry || f;
      if (g.type === 'Polygon') polys.push(g.coordinates);
      else if (g.type === 'MultiPolygon') g.coordinates.forEach(p => polys.push(p));
    });
    polys.forEach(p => p.forEach(r => r.forEach((pt, k) => { const q = V.xy(pt[0], pt[1]); k ? x.lineTo(q[0], q[1]) : x.moveTo(q[0], q[1]); })));
    x.fill('evenodd');
    const d = x.getImageData(0, 0, W, H).data, m = new Uint8Array(W * H);
    for (let i = 0; i < W * H; i++) m[i] = d[i * 4 + 3] > 127 ? 1 : 0;
    return { W, H, m, get: (px, py) => (px < 0 || py < 0 || px >= W || py >= H) ? 0 : m[(py | 0) * W + (px | 0)] };
  };

  function hex(h) { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; }
  function rgb(c, a) { return a == null ? `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})` : `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`; }
  S.hex = hex; S.mix = mix; S.rgb = rgb;

  function rng(seed) { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
  S.rng = rng;

  /* Sky-model diffuse: eight azimuths at 35 degrees elevation, equal weights. */
  const SKY = []; for (let k = 0; k < 8; k++) { const az = k * Math.PI / 4, el = 35 * Math.PI / 180; SKY.push([Math.cos(el) * Math.sin(az), Math.cos(el) * Math.cos(az), Math.sin(el)]); }
  function skyShade(dzdx, dzdy) {
    const nx = -dzdx, ny = -dzdy, nz = 1, l = Math.hypot(nx, ny, nz);
    let s = 0; for (const L of SKY) s += Math.max(0, (nx * L[0] + ny * L[1] + nz * L[2]) / l);
    return s / 8 / Math.sin(35 * Math.PI / 180);   // 1.0 on flat ground
  }
  S.skyShade = skyShade;

  /* The oblique specimen. Plan px (px, py) from the view; screen sx = px*sxk + sx0,
   * sy = horizon + (py - pyTop) * squash - h * vePx. Painted far to near, then the slab on top. */
  S.oblique = function (ctx, o) {
    const V = o.V, step = o.step || 2, sq = o.squash || 0.5, ve = o.vePx || 0.25;
    const [x0, y0, x1, y1] = o.plan, sxk = o.sxk || 1, sx0 = o.sx0 || 0, hz = o.horizon;
    const snowLit = hex(o.snowLit || '#DCE5EE'), snowSh = hex(o.snowShadow || '#8EA2B8'), haze = hex(o.haze || '#34465E');
    const spruce = hex(o.spruce || '#142420'), R = rng(o.seed || 1);
    const H = (px, py) => { const ll = V.ll(px, py); return Math.max(0, o.dem.at(ll[0], ll[1])); };
    const hClamp = o.hClamp || 400;
    const hc = (h) => h > hClamp ? hClamp + (h - hClamp) * 0.25 : h;
    // heights on a grid over the plan, smoothed twice with a 3x3 box, so steep cells never alias into moire
    const G = 4, gx0 = x0 - 3 * G, gy0 = y0 - 3 * G, gw = Math.ceil((x1 - x0) / G) + 7, gh = Math.ceil((y1 - y0) / G) + 7;
    let hg = new Float32Array(gw * gh);
    for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) hg[j * gw + i] = hc(H(gx0 + i * G, gy0 + j * G));
    for (let pass = 0; pass < (o.smooth == null ? 2 : o.smooth); pass++) {
      const t = new Float32Array(gw * gh);
      for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) { let a = 0, n = 0; for (let dj = -1; dj <= 1; dj++) for (let di = -1; di <= 1; di++) { const ii = i + di, jj = j + dj; if (ii >= 0 && jj >= 0 && ii < gw && jj < gh) { a += hg[jj * gw + ii]; n++; } } t[j * gw + i] = a / n; }
      hg = t;
    }
    const hh = (px, py) => {
      const fx = (px - gx0) / G, fy = (py - gy0) / G, i = Math.max(0, Math.min(gw - 2, Math.floor(fx))), j = Math.max(0, Math.min(gh - 2, Math.floor(fy)));
      const tx = Math.max(0, Math.min(1, fx - i)), ty = Math.max(0, Math.min(1, fy - j));
      return (hg[j * gw + i] * (1 - tx) + hg[j * gw + i + 1] * tx) * (1 - ty) + (hg[(j + 1) * gw + i] * (1 - tx) + hg[(j + 1) * gw + i + 1] * tx) * ty;
    };
    const toScreen = (px, py, h) => [px * sxk + sx0, hz + (py - y0) * sq - (h == null ? hh(px, py) : h) * ve];
    const slab = o.slab, mPerPx = 1000 / V.kmPx;
    const forest = o.forest == null ? 0.18 : o.forest, mask = o.textMask || (() => 0);
    const trees = [];
    // ground pass, far to near
    for (let py = y0; py <= y1; py += step) {
      const depth = (py - y0) / Math.max(1, y1 - y0);          // 0 far, 1 near
      const hazeT = Math.pow(1 - depth, 1.4) * (o.hazeAmt == null ? 0.7 : o.hazeAmt);
      for (let px = x0; px <= x1; px += step) {
        const h = hh(px, py), dzdx = (hh(px + step, py) - hh(px - step, py)) / (2 * step * mPerPx), dzdy = -(hh(px, py + step) - hh(px, py - step)) / (2 * step * mPerPx);
        const sh = Math.max(0.42, skyShade(dzdx * (o.reliefK || 6), dzdy * (o.reliefK || 6)));
        const n = (global.AK && AK.fbm2) ? AK.fbm2(px * 0.02, py * 0.05, 3) : 0;
        let c = mix(snowSh, snowLit, Math.max(0, Math.min(1, (sh - 0.55) * 1.6 + n * 0.08)));
        const inS = slab && slab.mask.get(px, py);
        if (inS && slab.lift > 0) {
          const lip = !slab.mask.get(px, py - step * 3);
          c = lip ? mix(hex('#8EA2B8'), snowLit, 0.4) : mix(hex(slab.socket || '#0B1119'), hex('#22303F'), Math.min(1, Math.max(0, (py - y0) % 1) + 0.15));
        }
        c = mix(c, haze, hazeT);
        const [sx, sy] = toScreen(px, py, h);
        ctx.fillStyle = rgb(c); ctx.fillRect(sx, sy, step * sxk + 0.6, step * sq + 2.2);
        const clump = o.clump ? Math.max(0, Math.min(1, (n + o.clump) * 2.4)) : (0.4 + 0.6 * Math.max(0, n + 0.3));
        if (!inS && forest > 0 && R() < forest * clump && !mask(sx, sy)) trees.push([sx, sy, depth, hazeT]);
      }
      // trees of this row after the row's ground, so nearer ground overdraws their bases
      while (trees.length) {
        const [tx, ty, d, ht] = trees.shift(), s = 3 + d * (o.treeScale || 9);
        const col = mix(spruce, haze, ht), cap = mix(snowLit, haze, ht * 0.8);
        ctx.fillStyle = rgb(mix(snowSh, haze, ht), 0.45); ctx.beginPath(); ctx.ellipse(tx + s * 0.35, ty + s * 0.12, s * 0.75, s * 0.22, 0, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = rgb(col);
        ctx.beginPath(); ctx.moveTo(tx, ty - s * 2.4); ctx.lineTo(tx - s * 0.45, ty); ctx.lineTo(tx + s * 0.45, ty); ctx.closePath(); ctx.fill();
        ctx.fillStyle = rgb(cap, 0.85);
        ctx.beginPath(); ctx.moveTo(tx, ty - s * 2.4); ctx.lineTo(tx - s * 0.18, ty - s * 1.5); ctx.lineTo(tx + s * 0.1, ty - s * 1.6); ctx.closePath(); ctx.fill();
      }
    }
    // slab pass, far to near: wall column then lit top
    let bbox = null;
    if (slab) {
      const strata = (slab.strata || ['#DCE5EE', '#3A2A1F', '#77736A', '#5B574F']).map(hex), T = slab.thick || 30, lift = slab.lift || 0;
      for (let py = y0; py <= y1; py += step) for (let px = x0; px <= x1; px += step) {
        if (!slab.mask.get(px, py)) continue;
        const h = hh(px, py), [sx, sy] = toScreen(px, py, h), top = sy - lift;
        const front = !slab.mask.get(px, py + step * 2), side = !slab.mask.get(px + step * 2, py) || !slab.mask.get(px - step * 2, py);
        if (front || side) {
          // wall: snow crust, organic mat, silt, gravel, darker toward the base (sky-occluded)
          const bands = [0.08, 0.28, 0.72, 1.0];
          let yA = top;
          for (let b = 0; b < 4; b++) {
            const yB = top + T * bands[b];
            const occl = 0.55 + 0.45 * (1 - bands[b]);
            const gn = (global.AK && AK.fbm2) ? AK.fbm2(px * 0.08, yA * 0.3 + b * 7, 2) * 0.18 : 0;
            ctx.fillStyle = rgb(mix([6, 10, 16], strata[b], Math.max(0, occl * (front ? 1 : 0.7) + gn)));
            ctx.fillRect(sx, yA, step * sxk + 0.6, yB - yA + 0.6);
            if (b > 0) { ctx.fillStyle = 'rgba(4,7,12,0.55)'; ctx.fillRect(sx, yA, step * sxk + 0.6, 1); }
            yA = yB;
          }
        }
        const dzdx = (hh(px + step, py) - hh(px - step, py)) / (2 * step * mPerPx), dzdy = -(hh(px, py + step) - hh(px, py - step)) / (2 * step * mPerPx);
        const sh = skyShade(dzdx * (o.reliefK || 6), dzdy * (o.reliefK || 6));
        let c = mix(snowSh, snowLit, Math.max(0, Math.min(1, (sh - 0.5) * 1.8)) * 0.85 + 0.15);
        if (slab.topTint) c = mix(c, hex(slab.topTint), 0.25);
        ctx.fillStyle = rgb(c); ctx.fillRect(sx, top, step * sxk + 0.6, step * sq + 1.2);
        if (!bbox) bbox = [sx, top, sx, top + T]; else { bbox[0] = Math.min(bbox[0], sx); bbox[1] = Math.min(bbox[1], top); bbox[2] = Math.max(bbox[2], sx); bbox[3] = Math.max(bbox[3], top + T); }
      }
    }
    return { toScreen, height: hh, slabBox: bbox };
  };

  S.sky = function (ctx, W, H, o) {
    const g = ctx.createLinearGradient(0, 0, 0, o.horizonY);
    g.addColorStop(0, o.top || '#08111E'); g.addColorStop(0.62, o.mid || '#16243A'); g.addColorStop(1, o.horizon || '#34465E');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, o.horizonY + 2);
    if (o.beltH > 0) {
      const b = ctx.createLinearGradient(0, o.horizonY - o.beltH, 0, o.horizonY);
      b.addColorStop(0, 'rgba(199,150,166,0)'); b.addColorStop(0.65, 'rgba(199,150,166,0.42)'); b.addColorStop(1, 'rgba(120,110,150,0.25)');
      ctx.fillStyle = b; ctx.fillRect(0, o.horizonY - o.beltH, W, o.beltH);
    }
    if (o.teal > 0) {
      const b = ctx.createLinearGradient(0, o.horizonY - o.teal, 0, o.horizonY);
      b.addColorStop(0, 'rgba(62,127,134,0)'); b.addColorStop(1, 'rgba(62,127,134,0.55)');
      ctx.fillStyle = b; ctx.fillRect(0, o.horizonY - o.teal, W, o.teal);
    }
  };

  /* A survey lath: a 1x2 stake with a lit east face and a shaded west face, a gold flag.
   * (x, y) is the foot. lying: drawn along `angle` on the ground with a soft sky shadow. */
  S.lath = function (ctx, x, y, o) {
    o = o || {}; const L = o.len || 80, w = o.w || Math.max(3, L * 0.07), a = o.lying ? (o.angle || 0.18) : -Math.PI / 2;
    ctx.save(); ctx.translate(x, y); ctx.rotate(a);
    if (o.lying) { ctx.fillStyle = 'rgba(8,14,24,0.35)'; ctx.beginPath(); ctx.ellipse(L * 0.5, w * 0.9, L * 0.52, w * 0.9, 0, 0, Math.PI * 2); ctx.fill(); }
    else { ctx.save(); ctx.rotate(Math.PI / 2); ctx.fillStyle = 'rgba(8,14,24,0.30)'; ctx.beginPath(); ctx.ellipse(0, 0, w * 2.2, w * 0.7, 0, 0, Math.PI * 2); ctx.fill(); ctx.restore(); }
    const g = ctx.createLinearGradient(0, -w / 2, 0, w / 2); g.addColorStop(0, '#E2CFA6'); g.addColorStop(0.5, '#B89B6E'); g.addColorStop(1, '#6E5A40');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(0, -w / 2); ctx.lineTo(L - w, -w / 2); ctx.lineTo(L, 0); ctx.lineTo(L - w, w / 2); ctx.lineTo(0, w / 2); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(40,30,20,0.35)'; ctx.lineWidth = 0.6; for (let k = 1; k < 5; k++) { ctx.beginPath(); ctx.moveTo(L * k / 5.3, -w / 2 + 0.6); ctx.lineTo(L * k / 5.3 + L * 0.08, -w / 2 + 0.6); ctx.stroke(); }
    if (o.flag !== false) {
      const fx = L * 0.86;
      if (o.tied) {
        ctx.fillStyle = '#FFC72C'; for (let k = 0; k < 4; k++) ctx.fillRect(fx - k * w * 0.9, -w * 0.7, w * 0.55, w * 1.4);
        ctx.fillStyle = '#B8891A'; ctx.fillRect(fx - 3.2 * w * 0.9, w * 0.2, w * 0.4, w * 1.6);
      } else {
        ctx.fillStyle = '#FFC72C'; ctx.beginPath(); ctx.moveTo(fx, -w / 2); ctx.bezierCurveTo(fx - w, -w * 2.2, fx - w * 2.6, -w * 1.0, fx - w * 3.6, -w * 2.6); ctx.lineTo(fx - w * 3.0, -w * 0.2); ctx.bezierCurveTo(fx - w * 2.0, w * 0.4, fx - w * 1.0, -w * 0.4, fx - w * 0.4, w * 0.5); ctx.closePath(); ctx.fill();
        ctx.fillStyle = 'rgba(150,100,10,0.45)'; ctx.fillRect(fx - w * 0.5, -w / 2, w * 0.5, w);
      }
    }
    ctx.restore();
  };

  /* Stipple a set of Poisson-disk points inside a rect, skipping a mask. Returns the points. */
  S.poisson = function (n, rect, r, seed, skip) {
    const R = rng(seed), pts = [], [x, y, w, h] = rect; let tries = 0;
    while (pts.length < n && tries < n * 400) {
      tries++; const p = [x + R() * w, y + R() * h];
      if (skip && skip(p[0], p[1])) continue;
      let ok = true; for (let i = pts.length - 1; i >= 0 && ok; i--) { const q = pts[i]; if (Math.abs(q[0] - p[0]) < r && Math.abs(q[1] - p[1]) < r && Math.hypot(q[0] - p[0], q[1] - p[1]) < r) ok = false; }
      if (ok) pts.push(p);
    }
    return pts;
  };

  /* Draw a per-cell colour field smoothly: fn(x, y) -> [r, g, b] (or null to leave the cell clear),
   * sampled every `step` px over rect, written one pixel per cell to an offscreen canvas and
   * scaled up with high-quality smoothing, so a coarse grid never prints as visible squares. */
  S.rasterize = function (ctx, rect, step, fn) {
    const [rx, ry, rw, rh] = rect, cw = Math.ceil(rw / step) + 1, ch = Math.ceil(rh / step) + 1;
    const c = document.createElement('canvas'); c.width = cw; c.height = ch;
    const x = c.getContext('2d'), im = x.createImageData(cw, ch), d = im.data;
    for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
      const v = fn(rx + i * step, ry + j * step), k = (j * cw + i) * 4;
      if (v) { d[k] = v[0]; d[k + 1] = v[1]; d[k + 2] = v[2]; d[k + 3] = v[3] == null ? 255 : v[3]; }
    }
    x.putImageData(im, 0, 0);
    ctx.save(); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(c, 0, 0, cw, ch, rx - step / 2, ry - step / 2, cw * step, ch * step); ctx.restore();
  };

  /* A gradient or tint laid over a band of the frame (furniture: sky, haze, fades). */
  S.wash = function (ctx, style, x, y, w, h) { ctx.save(); ctx.fillStyle = style; ctx.fillRect(x, y, w, h); ctx.restore(); };

  global.AKSPEC = S;
})(typeof window !== "undefined" ? window : globalThis);

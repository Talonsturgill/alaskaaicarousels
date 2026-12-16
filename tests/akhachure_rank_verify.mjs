/* tests/akhachure_rank_verify.mjs -- hermetic checks on AK.rankHachure in assets/js/akhachure.js
 * (2026-12-15 weekly pass). The defect it answers is "fur": No.138 slide 05 seeded one fall-line
 * stroke per cell of a jittered 6 px lattice, and the flow critic and the scorer both named radial
 * fur tufts. This rebuilds that lattice on a synthetic hill (two ridges, a gully between them, a
 * flat apron) and shows what the ranked strokes hold that the lattice can't: strokes stand apart,
 * start on contours, run shorter on steeper ground, and leave flat ground clean.
 * Run: node tests/akhachure_rank_verify.mjs */
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
require('../assets/js/akhachure.js');
const AK = globalThis.AK;
let fails = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
const ctx = () => { const calls = { strokes: 0 }; return new Proxy(calls, { get: (t, k) => (k in t ? t[k] : (k === 'stroke' ? () => { t.strokes++; } : () => {})), set: (t, k, v) => { t[k] = v; return true; } }); };

const W = 600, Hh = 400;
/* metres: two ridges 900 and 700 m high with a gully between, falling to a flat apron below y = 300 */
const hill = (x, y) => {
  const r1 = 900 * Math.exp(-(((x - 190) / 110) ** 2) - (((y - 150) / 150) ** 2));
  const r2 = 700 * Math.exp(-(((x - 400) / 90) ** 2) - (((y - 160) / 140) ** 2));
  return r1 + r2 + 6 * Math.sin(x * 0.05) * Math.sin(y * 0.04);
};
const grad = (x, y) => [(hill(x + 1.5, y) - hill(x - 1.5, y)) / 3, (hill(x, y + 1.5) - hill(x, y - 1.5)) / 3];

/* minimum distance between sample points of DIFFERENT strokes, by a grid */
function minGap(lines) {
  const cell = 8, g = new Map(); let best = Infinity, close = 0;
  lines.forEach((pts, id) => { for (let n = 0; n < pts.length; n += 2) { const k = Math.floor(pts[n] / cell) + ',' + Math.floor(pts[n + 1] / cell); (g.get(k) || g.set(k, []).get(k)).push(pts[n], pts[n + 1], id); } });
  lines.forEach((pts, id) => { let mine = Infinity; for (let n = 0; n < pts.length; n += 2) { const ci = Math.floor(pts[n] / cell), cj = Math.floor(pts[n + 1] / cell);
    for (let j = cj - 1; j <= cj + 1; j++) for (let i = ci - 1; i <= ci + 1; i++) { const b = g.get(i + ',' + j); if (!b) continue;
      for (let q = 0; q < b.length; q += 3) { if (b[q + 2] === id) continue; const d = Math.hypot(b[q] - pts[n], b[q + 1] - pts[n + 1]); if (d < mine) mine = d; } } }
    if (mine < best) best = mine; if (mine < 1.5) close++; });
  return { best, close };
}

/* the reconstruction: No.138 slide 05's loop, as it shipped (6 px lattice, 4 px jitter, slope-scaled length) */
function lattice() {
  let s = 505; const R = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  const SP = 6, sl = [];
  for (let y = 0; y < Hh; y += SP) for (let x = 0; x < W; x += SP) sl.push(Math.hypot(...grad(x, y)));
  const smax = sl.slice().sort((a, b) => a - b)[Math.floor(sl.length * 0.97)] || 1, lines = [];
  for (let y = 0; y < Hh; y += SP) for (let x = 0; x < W; x += SP) {
    const px = x + (R() - 0.5) * 4, py = y + (R() - 0.5) * 4, [dx, dy] = grad(px, py), s0 = Math.hypot(dx, dy), sn = Math.min(1, s0 / smax);
    if (sn < 0.3) continue;
    const L = 4.5 + 7 * (sn - 0.3) / 0.7, pts = [px, py]; let qx = px, qy = py, run = 0;
    while (run < L) { const [gx, gy] = grad(qx, qy), gs = Math.hypot(gx, gy); if (gs < s0 * 0.35 || (gx * dx + gy * dy) / (gs * s0) < 0.94) break; qx -= gx / gs * 1.5; qy -= gy / gs * 1.5; run += 1.5; pts.push(qx, qy); }
    if (pts.length > 2) lines.push(pts);
  }
  return lines;
}
const lat = lattice(), lg = minGap(lat);
ok(lat.length > 800 && lg.close > lat.length * 0.02, `the lattice reconstruction knots: ${lg.close} of ${lat.length} strokes come within 1.5 px of another (closest ${lg.best.toFixed(2)} px)`);

const c = ctx();
const o = { x: 0, y: 0, w: W, h: Hh, height: hill, interval: 60, sep: 5, maxLen: 16, minLen: 3, seed: 505, returnLines: true };
const st = AK.rankHachure(c, o);
const rg = minGap(st.lines.map(l => l.pts));
ok(st.strokes > 600 && c.strokes === st.strokes, `ranked strokes are drawn (${st.strokes}, in ${st.ranks} ranks, mean ${st.meanLen} px)`);
ok(rg.close === 0 && rg.best >= st.clear - 1e-6 && st.minGap >= st.clear - 1e-6, `no ranked stroke comes within clear (${st.clear} px) of another: closest ${rg.best.toFixed(2)} px, reported ${st.minGap}`);
const onContour = st.lines.filter(l => { const [gx, gy] = grad(l.pts[0], l.pts[1]), gs = Math.hypot(gx, gy);
  return Math.floor(hill(l.pts[0] + gx / gs * 2.2, l.pts[1] + gy / gs * 2.2) / 60) > Math.floor(hill(l.pts[0], l.pts[1]) / 60); }).length;
ok(onContour >= st.strokes * 0.97, `strokes start on a contour: ${onContour} of ${st.strokes}`);
const len = l => (l.pts.length / 2 - 1) * 1.5, slope = l => Math.hypot(...grad(l.pts[0], l.pts[1]));
const by = st.lines.slice().sort((a, b) => slope(a) - slope(b)), q = Math.floor(by.length / 4);
const mean = a => a.reduce((s, l) => s + len(l), 0) / a.length;
ok(mean(by.slice(0, q)) > mean(by.slice(-q)) * 1.5, `length carries slope: gentlest quarter ${mean(by.slice(0, q)).toFixed(1)} px, steepest ${mean(by.slice(-q)).toFixed(1)} px`);
/* every stroke falls most of a contour step, so ground too flat to do that inside maxLen carries none */
const fall = l => hill(l.pts[0], l.pts[1]) - hill(l.pts[l.pts.length - 2], l.pts[l.pts.length - 1]);
const shallow = st.lines.filter(l => fall(l) < 0.4 * 60 * 0.82).length, latShallow = lat.filter(p => hill(p[0], p[1]) - hill(p[p.length - 2], p[p.length - 1]) < 0.4 * 60 * 0.82).length;
ok(shallow === 0 && st.tooFlat > 0, `flat ground stays clean: ${shallow} ranked strokes fall under 0.4 of a contour step (${st.tooFlat} seeds refused as too flat, ${st.stubs} stubs dropped; ${latShallow} of the lattice's ${lat.length} do)`);
const again = AK.rankHachure(ctx(), o);
ok(JSON.stringify(again.lines.map(l => l.pts)) === JSON.stringify(st.lines.map(l => l.pts)), 'the same seed draws the same strokes');
const steep = st.lines.filter(l => l.k > 0.8).length, gentle = st.lines.filter(l => l.k < 0.3).length;
ok(steep > 0 && gentle > 0, `k spans gentle to steep for the style callback (${gentle} under 0.3, ${steep} over 0.8)`);
let threw = 0; for (const bad of [{ interval: 60 }, { height: hill }]) { try { AK.rankHachure(ctx(), Object.assign({ x: 0, y: 0, w: 10, h: 10 }, bad)); } catch (e) { threw++; } }
ok(threw === 2, 'height and interval are required, with no default field');
console.log(fails ? `akhachure rank verify: ${fails} FAILED` : 'akhachure rank verify: all passed');
process.exit(fails ? 1 : 0);

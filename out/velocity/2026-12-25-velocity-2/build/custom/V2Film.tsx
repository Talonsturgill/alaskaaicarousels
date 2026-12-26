import React from 'react';
import {EASE, H, W, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

// 2026-12-25-velocity-2: a deep learning detector maps thaw ponds in Nome, Alaska.
// One component draws every shot. Picture lock: detection, never change (no pond count, area or trend).

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const FPS = 30;

// ---------------------------------------------------------------- palette
const C = {
  tundra: '#6f7448', tundra2: '#5f6a3e', trough: '#3d4628', rim: '#8f9465', moss: '#7d8550',
  water: '#13303d', water2: '#1d4757', sea: '#24475a', sea2: '#2f5a6e', foam: '#cfd8d2',
  teal: '#3fe0c5', amber: '#f0a63a', red: '#ff5a4a', ink: '#0c171c', paper: '#f3efe4', cream: '#f4f0e6',
  sky: '#c9d5da', active: '#6b5137', frozen: '#7f93a0', ice: '#e3f1f8',
};

// ---------------------------------------------------------------- helpers
const rnd = (seed: number) => {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
};
const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9]/g, '');

function wordS(film: FilmData, lineIdx: number, word: string, occ = 1): number {
  const ln: any = (film.timing as any).lines[lineIdx];
  if (!ln) return 0;
  let n = 0;
  for (const w of ln.words || []) {
    const t = norm(w.w ?? w.word ?? '');
    if (t === norm(word)) {
      n += 1;
      if (n === occ) return w.s ?? w.start_s ?? 0;
    }
  }
  return ln.start_s ?? 0;
}
const P = 0.05; // actions land just after their word starts

const ease = (t: number) => EASE.inOut(clamp01(t));
const decel = (t: number) => EASE.decel(clamp01(t));
const pop = (t: number, at: number, d = 0.25) => decel((t - at) / d);

// ---------------------------------------------------------------- the Nome tile (world 1080 x 1920)
type Pond = {x: number; y: number; r: number; missed?: boolean; seed: number};
const PONDS: Pond[] = [
  {x: 300, y: 520, r: 70, seed: 1}, {x: 565, y: 420, r: 48, seed: 2}, {x: 820, y: 560, r: 84, seed: 3},
  {x: 175, y: 765, r: 42, seed: 4}, {x: 480, y: 705, r: 96, seed: 5}, {x: 765, y: 830, r: 56, seed: 6},
  {x: 935, y: 735, r: 28, seed: 7, missed: true}, {x: 300, y: 960, r: 62, seed: 8}, {x: 625, y: 985, r: 45, seed: 9},
  {x: 870, y: 1020, r: 68, seed: 10}, {x: 135, y: 1075, r: 32, seed: 11, missed: true}, {x: 480, y: 1185, r: 52, seed: 12},
  {x: 720, y: 1250, r: 40, seed: 13}, {x: 250, y: 1335, r: 58, seed: 14}, {x: 905, y: 1310, r: 46, seed: 15},
  {x: 405, y: 255, r: 50, seed: 16}, {x: 810, y: 215, r: 38, seed: 17}, {x: 140, y: 330, r: 44, seed: 18},
  {x: 600, y: 1440, r: 36, seed: 19},
];
const DETECTED = PONDS.filter((p) => !p.missed && p.y > 330 && p.y < 1100).sort((a, b) => a.x - b.x);
const MISSED = PONDS.find((p) => p.missed)!;

function blob(cx: number, cy: number, r: number, seed: number, k = 11, wob = 0.28): string {
  const R = rnd(seed * 97 + 13);
  const pts: [number, number][] = [];
  for (let i = 0; i < k; i++) {
    const a = (i / k) * Math.PI * 2;
    const rr = r * (1 - wob / 2 + R() * wob) * (i % 2 ? 0.92 : 1.05);
    pts.push([cx + Math.cos(a) * rr * 1.18, cy + Math.sin(a) * rr * 0.86]);
  }
  let d = '';
  for (let i = 0; i < k; i++) {
    const p0 = pts[i], p1 = pts[(i + 1) % k];
    const mx = (p0[0] + p1[0]) / 2, my = (p0[1] + p1[1]) / 2;
    d += i === 0 ? `M${mx.toFixed(1)},${my.toFixed(1)}` : '';
    const p2 = pts[(i + 2) % k];
    d += ` Q${p1[0].toFixed(1)},${p1[1].toFixed(1)} ${((p1[0] + p2[0]) / 2).toFixed(1)},${((p1[1] + p2[1]) / 2).toFixed(1)}`;
  }
  return d + ' Z';
}

// ice wedge polygons: a jittered lattice
const LAT = (() => {
  const R = rnd(42);
  const cell = 118, cols = 11, rows = 19;
  const pts: [number, number][][] = [];
  for (let j = 0; j <= rows; j++) {
    const row: [number, number][] = [];
    for (let i = 0; i <= cols; i++) {
      row.push([i * cell - 40 + (R() - 0.5) * 54 + (j % 2) * 30, j * cell - 60 + (R() - 0.5) * 54]);
    }
    pts.push(row);
  }
  const cells: {d: string; f: string}[] = [];
  for (let j = 0; j < rows; j++)
    for (let i = 0; i < cols; i++) {
      const a = pts[j][i], b = pts[j][i + 1], c = pts[j + 1][i + 1], d = pts[j + 1][i];
      const v = R();
      cells.push({
        d: `M${a[0]},${a[1]} L${b[0]},${b[1]} L${c[0]},${c[1]} L${d[0]},${d[1]} Z`,
        f: v < 0.33 ? C.tundra : v < 0.66 ? C.tundra2 : C.moss,
      });
    }
  return cells;
})();

const TUSS = (() => {
  const R = rnd(7);
  return Array.from({length: 260}, () => ({x: R() * 1080, y: R() * 1560, r: 3 + R() * 5, o: 0.25 + R() * 0.35}));
})();

const Shore: React.FC<{t: number}> = ({t}) => {
  let d = 'M-40,1600';
  for (let x = -40; x <= 1120; x += 40) d += ` L${x},${1560 + Math.sin(x / 90) * 26 + Math.sin(x / 31) * 9}`;
  d += ' L1120,1960 L-40,1960 Z';
  let f = 'M-40,1600';
  for (let x = -40; x <= 1120; x += 30) f += ` L${x},${1572 + Math.sin(x / 90) * 26 + Math.sin(x / 31 + t * 1.4) * 9}`;
  return (
    <>
      <path d={d} fill={C.sea} />
      <path d={f} fill="none" stroke={C.foam} strokeWidth={5} opacity={0.55} />
      {Array.from({length: 7}, (_, i) => (
        <path key={i} d={`M${-60 + ((i * 190 + t * 40) % 1240)},${1640 + i * 40} q60,-10 120,0`} stroke={C.sea2} strokeWidth={6} fill="none" opacity={0.8} />
      ))}
    </>
  );
};

const Clouds: React.FC<{t: number; o?: number}> = ({t, o = 0.2}) => (
  <g opacity={o}>
    {[0, 1, 2, 3].map((i) => {
      const x = ((i * 420 + t * 38) % 1700) - 400;
      const y = 200 + i * 430 + Math.sin(i * 2.1) * 120;
      return <ellipse key={i} cx={x} cy={y} rx={300 + i * 30} ry={170} fill="#0b1410" filter="url(#v2soft)" />;
    })}
  </g>
);

const PondShape: React.FC<{p: Pond; t: number}> = ({p, t}) => {
  const d = blob(p.x, p.y, p.r, p.seed);
  return (
    <g>
      <path d={d} fill="none" stroke={C.rim} strokeWidth={12} opacity={0.9} />
      <path d={d} fill="url(#v2water)" />
      <path d={blob(p.x - p.r * 0.15, p.y - p.r * 0.12, p.r * 0.45, p.seed + 50)} fill="#ffffff"
        opacity={0.06 + 0.05 * Math.sin(t * 2.2 + p.seed)} />
    </g>
  );
};

const Box: React.FC<{p: Pond; k: number; color?: string}> = ({p, k, color = C.teal}) => {
  if (k <= 0) return null;
  const s = 1 + (1 - k) * 0.5;
  const w = p.r * 2.6 * s, h = p.r * 2.0 * s, x = p.x - w / 2, y = p.y - h / 2, c = Math.min(26, w / 4);
  const br = (x0: number, y0: number, dx: number, dy: number) => `M${x0 + dx * c},${y0} L${x0},${y0} L${x0},${y0 + dy * c}`;
  return (
    <g opacity={Math.min(1, k * 1.4)} stroke={color} fill="none" strokeLinecap="round">
      <rect x={x} y={y} width={w} height={h} strokeWidth={3} opacity={0.7} />
      <path d={br(x, y, 1, 1) + br(x + w, y, -1, 1) + br(x, y + h, 1, -1) + br(x + w, y + h, -1, -1)} strokeWidth={8} />
    </g>
  );
};

const ScanFrame: React.FC<{x: number; y: number; s?: number; t: number; o?: number}> = ({x, y, s = 1, t, o = 1}) => {
  const w = 230 * s, c = 46 * s;
  const sy = y - w / 2 + ((t * 1.6) % 1) * w;
  return (
    <g opacity={o}>
      <rect x={x - w / 2} y={y - w / 2} width={w} height={w} rx={18 * s} fill={C.teal} opacity={0.08} />
      <path
        d={`M${x - w / 2},${y - w / 2 + c} V${y - w / 2} H${x - w / 2 + c} M${x + w / 2 - c},${y - w / 2} H${x + w / 2} V${y - w / 2 + c} M${x + w / 2},${y + w / 2 - c} V${y + w / 2} H${x + w / 2 - c} M${x - w / 2 + c},${y + w / 2} H${x - w / 2} V${y + w / 2 - c}`}
        stroke={C.teal} strokeWidth={9 * s} fill="none" strokeLinecap="round" />
      <line x1={x - w / 2 + 10} x2={x + w / 2 - 10} y1={sy} y2={sy} stroke={C.teal} strokeWidth={4 * s} opacity={0.85} />
    </g>
  );
};

// locator map, top right; label anchors declared for geo_check at the pin itself
const LOC = {x: 706, y: 322, w: 330};
const NOME: [number, number] = [-165.4063889, 64.5011111];
const Locator: React.FC<{t: number; pulseAt?: number}> = ({t, pulseAt}) => {
  const [px, py] = akProject(NOME[0], NOME[1], LOC);
  const k = pulseAt === undefined ? 1 : clamp01((t - pulseAt + 0.05) / 0.5);
  const ring = pulseAt === undefined ? 0 : (t - pulseAt) % 1.6;
  return (
    <g>
      <rect x={LOC.x - 70} y={LOC.y - 16} width={LOC.w + 88} height={LOC.w * 0.5378 + 40} rx={16} fill={C.ink} opacity={0.82} />
      <g transform={`translate(${LOC.x},${LOC.y}) scale(${LOC.w / 1000})`}>
        <path d={AK_GEO_PATH} fill="#cfd6c6" stroke="#ffffff" strokeWidth={2.5} />
      </g>
      {ring >= 0 && pulseAt !== undefined && (
        <circle cx={px} cy={py} r={8 + ring * 34} fill="none" stroke={C.amber} strokeWidth={4} opacity={Math.max(0, 1 - ring / 1.2)} />
      )}
      <circle cx={px} cy={py} r={9 + 5 * (1 - k)} fill={C.amber} stroke={C.ink} strokeWidth={3} />
      <rect x={px - 186} y={py - 34} width={156} height={66} rx={8} fill={C.ink} opacity={0.92} />
      <line x1={px - 30} x2={px - 10} y1={py} y2={py} stroke={C.amber} strokeWidth={4} />
      <text x={px - 108} y={py + 17} textAnchor="middle" fill={C.cream} fontFamily={MONO} fontSize={48} fontWeight={700}>NOME</text>
    </g>
  );
};

const Tile: React.FC<{t: number; boxes?: (p: Pond) => number; dim?: number}> = ({t, boxes, dim = 0}) => (
  <>
    <rect x={-200} y={-200} width={1480} height={2400} fill={C.tundra2} />
    {LAT.map((c, i) => (
      <path key={i} d={c.d} fill={c.f} stroke={C.trough} strokeWidth={9} strokeLinejoin="round" />
    ))}
    {TUSS.map((u, i) => (
      <circle key={i} cx={u.x} cy={u.y} r={u.r} fill="#9aa06c" opacity={u.o} />
    ))}
    <Shore t={t} />
    {PONDS.map((p) => (
      <PondShape key={p.seed} p={p} t={t} />
    ))}
    {boxes && PONDS.map((p) => <Box key={'b' + p.seed} p={p} k={boxes(p)} />)}
    <Clouds t={t} />
    {dim > 0 && <rect x={-200} y={-200} width={1480} height={2400} fill={C.ink} opacity={dim} />}
  </>
);

// ---------------------------------------------------------------- labels (48 px and up)
const Label: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; anchor?: 'start' | 'middle'}> = ({
  x, y, text, k, size = 48, color = C.teal, anchor = 'start',
}) => {
  if (k <= 0) return null;
  const w = text.length * size * 0.61 + 48;
  const x0 = anchor === 'middle' ? x - w / 2 : x;
  return (
    <g opacity={k} transform={`translate(0,${(1 - k) * 14})`}>
      <rect x={x0} y={y - size - 12} width={w} height={size + 34} rx={10} fill={C.ink} opacity={0.86} />
      <rect x={x0} y={y - size - 12} width={8} height={size + 34} rx={3} fill={color} />
      <text x={x0 + 28} y={y + 6} fill={C.cream} fontFamily={MONO} fontSize={size} fontWeight={700}>{text}</text>
    </g>
  );
};

const camT = (z: number, fx: number, fy: number, cx = 540, cy = 700) => `translate(${cx},${cy}) scale(${z}) translate(${-fx},${-fy})`;

// ---------------------------------------------------------------- shots
function S1a(t: number, film: FilmData) {
  const nome = wordS(film, 0, 'nome') + 0.15;
  const z = 1 + 0.05 * ease(t / 1.1);
  return (
    <>
      <g transform={camT(z, 540, 700)}><Tile t={t} /></g>
      <Locator t={t} pulseAt={nome} />
    </>
  );
}

function S1b(t: number, film: FilmData) {
  const at = wordS(film, 0, 'ponds') + P;
  const yrs = wordS(film, 0, '2012') + 0.06;
  const p = PONDS[4];
  const z = 2.6 + 0.12 * ease((t - 1.07) / 2.6);
  const rings = [0, 0.55, 1.1].map((o) => t - at - o);
  return (
    <>
      <g transform={camT(z, p.x + 10 * Math.sin(t * 0.4), p.y, 540, 700)}>
        <Tile t={t} />
        {rings.map((r, i) =>
          r > 0 && r < 2.2 ? (
            <ellipse key={i} cx={p.x} cy={p.y} rx={6 + r * 48} ry={4 + r * 35} fill="none" stroke="#bfe3ea" strokeWidth={2.2}
              opacity={Math.max(0, 0.8 - r / 2.4)} />
          ) : null,
        )}
      </g>
      <g opacity={pop(t, yrs, 0.3)}>
        <line x1={170} x2={910} y1={1010} y2={1010} stroke={C.cream} strokeWidth={6} />
        <line x1={170} x2={170} y1={985} y2={1035} stroke={C.cream} strokeWidth={6} />
        <line x1={910} x2={910} y1={985} y2={1035} stroke={C.cream} strokeWidth={6} />
      </g>
      <Label x={540} y={950} text="STUDY WINDOW 2012 TO 2023" k={pop(t, yrs)} anchor="middle" color={C.amber} />
    </>
  );
}

// cross section, world 1080 wide; surface at y 600
const Section: React.FC<{t: number; bulb?: number; dashT?: number}> = ({t, bulb = 0, dashT = 0}) => {
  const surf = (x: number) => 600 + Math.sin(x / 70) * 5;
  let ground = 'M-300,600';
  for (let x = -300; x <= 1380; x += 30) ground += ` L${x},${x > 360 && x < 720 ? 600 + 70 * Math.sin(((x - 360) / 360) * Math.PI) : surf(x)}`;
  ground += ' L1380,3000 L-300,3000 Z';
  const R = rnd(5);
  const wedges = Array.from({length: 9}, (_, i) => -260 + i * 190 + R() * 40).filter((x) => (x < 330 || x > 760) && (x < 970 || x > 1210));
  const lenses = Array.from({length: 60}, () => ({x: -280 + R() * 1640, y: 790 + R() * 1300, w: 30 + R() * 70}));
  return (
    <>
      <rect x={-300} y={-200} width={1680} height={820} fill="url(#v2sky)" />
      {[0, 1, 2].map((i) => (
        <ellipse key={i} cx={((i * 520 + t * 30) % 1900) - 400} cy={330 + i * 60} rx={170} ry={38} fill="#ffffff" opacity={0.5} />
      ))}
      <path d={ground} fill={C.active} />
      {/* frozen ground below the active layer; a thawed break under the pond makes it discontinuous */}
      <path d="M-300,740 L330,740 Q540,880 760,740 L1380,740 L1380,3000 L-300,3000 Z" fill={C.frozen} />
      <rect x={-300} y={1000} width={1680} height={2000} fill="#5d717e" opacity={0.55} />
      <path d="M1000,740 L1180,740 Q1150,1000 1090,1180 Q1030,1000 1000,740 Z" fill={C.active} opacity={0.9} />
      {wedges.map((x, i) => (
        <path key={i} d={`M${x - 26},742 L${x + 26},742 L${x},${900 + (i % 3) * 40} Z`} fill={C.ice} opacity={0.9} />
      ))}
      {lenses.map((l, i) => (l.x > 990 && l.x < 1190 && l.y < 1200 ? null : <rect key={i} x={l.x} y={l.y} width={l.w} height={7} rx={3} fill={C.ice} opacity={0.75} />))}
      {bulb > 0 && <ellipse cx={540} cy={760} rx={230 + 70 * bulb} ry={120 + 110 * bulb} fill="url(#v2bulb)" opacity={0.35 + 0.65 * bulb} />}
      {/* the pond in its depression */}
      <path d="M372,604 Q540,690 708,604 Z" fill={C.water} />
      <path d={`M372,604 Q${450 + 10 * Math.sin(t * 2)},${608} 540,604 Q${630 - 10 * Math.sin(t * 2)},${600} 708,604`} stroke="#9cc7d3" strokeWidth={4} fill="none" />
      {Array.from({length: 40}, (_, i) => {
        const x = -280 + i * 42;
        if (x > 360 && x < 720) return null;
        const sw = Math.sin(t * 2.4 + i) * 4;
        return <path key={i} d={`M${x},${surf(x)} q${sw},-22 ${4 + sw},-34`} stroke="#9aa86a" strokeWidth={5} fill="none" />;
      })}
      {dashT > 0 && null}
    </>
  );
};

function S1c(t: number, film: FilmData) {
  const lock = wordS(film, 0, 'tracked') + P;
  const pf = wordS(film, 0, 'permafrost') + 0.06;
  const dy = 640 + 160 * ease((t - 3.9) / 3.6);
  const dropK = decel((t - (lock - 0.45)) / 0.45);
  const rk = decel((t - lock) / 0.25);
  const rs = 1.6 - 0.6 * rk;
  return (
    <>
      <g transform={camT(1.05, 540, dy, 540, 700)}>
        <Section t={t} />
        <line x1={540} x2={540} y1={60} y2={60 + 520 * dropK} stroke={C.teal} strokeWidth={6} strokeDasharray="18 16"
          strokeDashoffset={-t * 60} />
        {rk > 0 && (
          <g stroke={C.teal} strokeWidth={8} fill="none" opacity={rk}>
            {[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([sx, sy], i) => (
              <path key={i} d={`M${540 + sx * 120 * rs},${612 + sy * 40 * rs - sy * 30} L${540 + sx * 120 * rs},${612 + sy * 40 * rs} L${540 + sx * 120 * rs - sx * 30},${612 + sy * 40 * rs}`} />
            ))}
          </g>
        )}
      </g>
      <g opacity={pop(t, pf, 0.3)}>
        <line x1={300} x2={300} y1={862} y2={936} stroke={C.ice} strokeWidth={5} />
      </g>
      <Label x={80} y={1060} text="DISCONTINUOUS PERMAFROST" k={pop(t, pf)} color={C.ice} />
    </>
  );
}

const Chip: React.FC<{x: number; y: number; s: number; seed: number; o?: number}> = ({x, y, s, seed, o = 1}) => (
  <g opacity={o}>
    <rect x={x - 60 * s} y={y - 60 * s} width={120 * s} height={120 * s} rx={10 * s} fill={C.tundra} stroke={C.cream} strokeWidth={4} />
    <path d={blob(x, y, 26 * s, seed)} fill={C.water} stroke={C.rim} strokeWidth={4 * s} />
    <path d={blob(x, y, 38 * s, seed + 9, 9, 0.15)} fill="none" stroke={C.amber} strokeWidth={4} strokeDasharray="8 6" />
  </g>
);

const Panel: React.FC<{t: number}> = ({t}) => (
  <g transform={camT(1.3, 540, 760)}><Tile t={t} dim={0.62} /></g>
);

function S2a(t: number, film: FilmData) {
  const at = wordS(film, 1, 'trained') + P;
  const arc = wordS(film, 1, 'a') + 0.05;
  const fx = 540, fy = 720;
  const z = 1 + 0.06 * ease((t - 7.67) / 1.4);
  return (
    <>
      <Panel t={t} />
      <g transform={camT(z, 540, 720)}>
        <rect x={110} y={420} width={860} height={640} rx={22} fill="#122228" stroke="#2c4a52" strokeWidth={4} />
        <rect x={110} y={420} width={860} height={56} rx={22} fill="#1b3138" />
        {[0, 1, 2].map((i) => <circle key={i} cx={150 + i * 34} cy={448} r={10} fill="#3c5960" />)}
        <ScanFrame x={fx} y={fy + 40} s={1.25} t={t} />
        {[0, 1, 2].map((i) => {
          const land = at + i * 0.14;
          const k = clamp01((t - (land - 0.42)) / 0.42);
          const sx = 240 + i * 300;
          const x = sx + (fx - sx) * EASE.accel(k), y = 470 + (fy + 40 - 470) * EASE.accel(k);
          const gone = t > land + 0.05;
          return gone ? null : <Chip key={i} x={x} y={y} s={1 - 0.45 * k} seed={30 + i} />;
        })}
        {t > at && <rect x={fx - 144} y={fy - 104} width={288} height={288} rx={22} fill={C.teal} opacity={Math.max(0, 0.35 - (t - at) * 0.8)} />}
      </g>
      <Label x={130} y={380} text="ARCGIS PRO" k={pop(t, arc)} />
    </>
  );
}

function S2b(t: number, film: FilmData) {
  const at = wordS(film, 1, 'minimal') + P;
  const lab = wordS(film, 1, 'data') + 0.05;
  const slots: [number, number][] = [];
  for (let j = 0; j < 4; j++) for (let i = 0; i < 8; i++) slots.push([150 + i * 112, 860 + j * 66]);
  const filled = [0, 1, 2, 3];
  const k = clamp01((t - (at - 0.45)) / 0.45);
  return (
    <>
      <Panel t={t} />
      <ScanFrame x={540} y={560} s={1.1} t={t} />
      {t > at && <rect x={540 - 127} y={560 - 127} width={254} height={254} rx={20} fill={C.teal} opacity={Math.max(0, 0.4 - (t - at) * 0.8)} />}
      <rect x={90} y={810} width={900} height={300} rx={20} fill={C.ink} opacity={0.8} stroke="#2c4a52" strokeWidth={4} />
      {slots.map(([x, y], i) => (
        <rect key={i} x={x - 44} y={y - 26} width={88} height={52} rx={8} fill="none" stroke="#3b5a60" strokeWidth={3} strokeDasharray="7 7" />
      ))}
      {filled.map((i) => {
        const [x, y] = slots[i];
        if (i === 3) {
          if (t > at + 0.03) return null;
          const xx = x + (540 - x) * EASE.accel(k), yy = y + (560 - y) * EASE.accel(k);
          return <Chip key={i} x={xx} y={yy} s={0.42 + 0.3 * k} seed={40 + i} />;
        }
        return <Chip key={i} x={x} y={y} s={0.42} seed={40 + i} />;
      })}
      <Label x={90} y={760} text="REMOTE SENSING CHIPS" k={pop(t, lab)} />
    </>
  );
}

function scanPath(t: number, t0: number, step: number) {
  // the scan frame travels pond to pond in x order, reaching pond i at t0 + i * step
  const n = DETECTED.length;
  const u = (t - t0) / step;
  if (u <= 0) {
    const k = clamp01(1 + u / 2.5);
    return {x: -150 + (DETECTED[0].x + 150) * k, y: DETECTED[0].y};
  }
  const i = Math.min(n - 1, Math.floor(u)), f = Math.min(1, u - i);
  const a = DETECTED[i], b = DETECTED[Math.min(n - 1, i + 1)];
  const e = ease(f);
  return {x: a.x + (b.x - a.x) * e, y: a.y + (b.y - a.y) * e};
}

function S3a(t: number, film: FilmData) {
  const t0 = wordS(film, 2, 'maps') + P;
  const step = 0.075;
  const order = new Map(DETECTED.map((p, i) => [p.seed, i]));
  const boxes = (p: Pond) => {
    const i = order.get(p.seed);
    if (i === undefined) return 0;
    return decel((t - (t0 + i * step)) / 0.16);
  };
  const s = scanPath(t, t0, step);
  return (
    <g transform={camT(1.32, 560 + 40 * ease((t - 11.85) / 1.1), 760)}>
      <Tile t={t} boxes={boxes} />
      <ScanFrame x={s.x} y={s.y} s={0.95} t={t} />
    </g>
  );
}

function S3b(t: number, film: FilmData) {
  const at = wordS(film, 2, 'thirty') + P;
  const lab = wordS(film, 2, 'fifty') + 0.05;
  const z = 1 + 0.07 * ease((t - 12.95) / 3.4);
  const cell = 76;
  const cells: React.ReactNode[] = [];
  const edge = (y: number) => 520 + Math.sin(y / 160) * 90 + (y - 300) * 0.18;
  for (let j = -4; j < 24; j++)
    for (let i = 0; i < 16; i++) {
      const x = -60 + i * cell, y = 250 + j * cell;
      const water = x + cell / 2 < edge(y + cell / 2);
      const n = Math.sin(i * 12.9898 + j * 78.233) * 43758.5453;
      const v = n - Math.floor(n);
      const sh = water ? 0.5 + 0.5 * Math.sin(t * 2.6 + i * 0.9 + j * 1.3) : 0;
      const fill = water ? `rgb(${19 + v * 8 + sh * 14},${46 + v * 10 + sh * 18},${60 + v * 12 + sh * 22})` : `rgb(${95 + v * 30},${104 + v * 26},${62 + v * 18})`;
      cells.push(<rect key={`${i}-${j}`} x={x} y={y} width={cell} height={cell} fill={fill} />);
    }
  const hx = -60 + 8 * cell, hy = 250 + 5 * cell;
  const hk = decel((t - at) / 0.22);
  return (
    <>
      <rect x={0} y={0} width={W} height={H} fill={C.ink} />
      <g transform={camT(z, hx + cell / 2, hy + cell / 2, 540, 700)}>
        {cells}
        {Array.from({length: 17}, (_, i) => (
          <line key={'v' + i} x1={-60 + i * cell} x2={-60 + i * cell} y1={250 - 4 * cell} y2={250 + 24 * cell} stroke="#0c171c" strokeWidth={2} opacity={0.55} />
        ))}
        {Array.from({length: 29}, (_, j) => (
          <line key={'h' + j} x1={-60} x2={-60 + 16 * cell} y1={250 + (j - 4) * cell} y2={250 + (j - 4) * cell} stroke="#0c171c" strokeWidth={2} opacity={0.55} />
        ))}
        {hk > 0 && (
          <g opacity={hk}>
            <rect x={hx} y={hy} width={cell} height={cell} fill={C.teal} opacity={0.55} />
            <rect x={hx - 3} y={hy - 3} width={cell + 6} height={cell + 6} fill="none" stroke={C.teal} strokeWidth={6} />
            <path d={`M${hx},${hy - 22} V${hy - 46} M${hx + cell},${hy - 22} V${hy - 46} M${hx},${hy - 34} H${hx + cell}`} stroke={C.cream} strokeWidth={5} />
          </g>
        )}
      </g>
      <Label x={90} y={1060} text="30 TO 50 CM PIXELS" k={pop(t, lab)} />
    </>
  );
}

const Gauge: React.FC<{cx: number; cy: number; r: number; v: number; name: string; value: string; shown: number; color: string; ghost?: number}> = ({
  cx, cy, r, v, name, value, shown, color, ghost,
}) => {
  const ang = (x: number) => Math.PI * (1 - x);
  const pt = (x: number, rr: number) => [cx + Math.cos(ang(x)) * rr, cy - Math.sin(ang(x)) * rr];
  const arc = (a: number, b: number, rr: number) => {
    const [x0, y0] = pt(a, rr), [x1, y1] = pt(b, rr);
    return `M${x0},${y0} A${rr},${rr} 0 0 1 ${x1},${y1}`;
  };
  const [nx, ny] = pt(v, r * 0.86);
  return (
    <g>
      <path d={arc(0, 1, r)} stroke="#2a3f45" strokeWidth={r * 0.13} fill="none" strokeLinecap="round" />
      <path d={arc(0, Math.max(0.001, v), r)} stroke={color} strokeWidth={r * 0.13} fill="none" strokeLinecap="round" />
      {ghost !== undefined && <path d={arc(ghost, Math.max(ghost + 0.001, v), r * 1.17)} stroke={C.amber} strokeWidth={r * 0.05} fill="none" opacity={0.9} />}
      {Array.from({length: 11}, (_, i) => {
        const [a0, b0] = pt(i / 10, r * 0.74), [a1, b1] = pt(i / 10, r * (i % 5 ? 0.8 : 0.84));
        return <line key={i} x1={a0} y1={b0} x2={a1} y2={b1} stroke={C.cream} strokeWidth={i % 5 ? 3 : 6} opacity={0.7} />;
      })}
      <line x1={cx} y1={cy} x2={nx} y2={ny} stroke={C.cream} strokeWidth={Math.max(6, r * 0.035)} strokeLinecap="round" />
      <circle cx={cx} cy={cy} r={r * 0.07} fill={C.cream} />
      <text x={cx} y={cy + r * 0.32} textAnchor="middle" fill={C.cream} fontFamily={MONO} fontSize={Math.max(48, r * 0.2)} fontWeight={700}>{name}</text>
      <text x={cx} y={cy + r * 0.32 + Math.max(60, r * 0.34)} textAnchor="middle" fill={color} fontFamily={MONO}
        fontSize={Math.max(64, r * 0.36)} fontWeight={800} opacity={shown}>{value}</text>
    </g>
  );
};

function S4a(t: number, film: FilmData) {
  const at = wordS(film, 3, 'seven') + P;
  const v = 0.7 * ease((t - (at - 1.1)) / 1.1);
  const z = 1 + 0.03 * Math.sin(t * 0.8);
  return (
    <>
      <Panel t={t} />
      <g transform={camT(z, 540, 700)}>
        <rect x={90} y={360} width={900} height={720} rx={26} fill={C.ink} opacity={0.82} />
        <Gauge cx={540} cy={790} r={330} v={v} name="F1" value="0.70" shown={pop(t, at, 0.12)} color={C.teal} />
      </g>
    </>
  );
}

function S4b(t: number, film: FilmData) {
  const at = wordS(film, 3, 'eight', 2) + P;
  const v = 0.88 * ease((t - (at - 0.85)) / 0.85);
  return (
    <>
      <Panel t={t} />
      <rect x={40} y={420} width={1000} height={640} rx={26} fill={C.ink} opacity={0.82} />
      <Gauge cx={290} cy={760} r={200} v={0.7} name="F1" value="0.70" shown={1} color={C.teal} />
      <Gauge cx={790} cy={760} r={200} v={v} name="PRECISION" value="0.88" shown={pop(t, at, 0.12)} color={C.amber} />
    </>
  );
}

function S4c(t: number, film: FilmData) {
  const at = wordS(film, 3, 'misses') + P;
  const lab = wordS(film, 3, 'ponds') + 0.05;
  const z = 1.25 + 0.25 * ease((t - 20.87) / 2.6);
  const p = MISSED;
  const sx = 520 + (p.x - 520) * ease((t - (at - 0.9)) / 0.9) + 260 * ease((t - at - 0.2) / 1.2);
  const sy = 760 + (p.y - 760) * ease((t - (at - 0.9)) / 0.9);
  const rk = t - at;
  return (
    <g transform={camT(z, 640 + 160 * ease((t - 20.87) / 2.6), 790)}>
      <Tile t={t} boxes={(q) => (q.missed || q.y < 330 || q.y > 1100 ? 0 : 1)} />
      <ScanFrame x={sx} y={sy} s={0.8} t={t} o={0.9} />
      {rk > 0 && (
        <g>
          <ellipse cx={p.x} cy={p.y} rx={p.r * 1.9} ry={p.r * 1.5} fill="none" stroke={C.red} strokeWidth={6} strokeDasharray="14 10" />
          <ellipse cx={p.x} cy={p.y} rx={p.r * (1.9 + (rk % 1.2) * 1.4)} ry={p.r * (1.5 + (rk % 1.2) * 1.1)} fill="none" stroke={C.red}
            strokeWidth={4} opacity={Math.max(0, 1 - (rk % 1.2) / 1.2)} />
        </g>
      )}
      <g transform={`translate(${p.x + p.r * 1.9 + 8},${p.y + 22}) scale(${1 / z})`}>
        <Label x={0} y={0} text="NO BOX" k={pop(t, lab)} color={C.red} />
      </g>
    </g>
  );
}

function S5a(t: number, film: FilmData) {
  const at = wordS(film, 4, 'crucial') + P;
  const lab = wordS(film, 4, 'authors') + 0.05;
  const hx = 0.45 + 0.55 * ease((t - (at - 0.45)) / 0.45);
  const tx = -20 * ease((t - 23.51) / 2.0);
  const R = rnd(3);
  const bars = Array.from({length: 13}, (_, i) => ({y: 470 + i * 46, w: 560 + R() * 220})).filter((b) => b.y < 640 || b.y > 900);
  return (
    <>
      <Panel t={t} />
      <g transform={`translate(${tx},0) rotate(-1.2 540 760)`}>
        <rect x={100} y={400} width={880} height={700} rx={8} fill={C.paper} />
        {bars.map((b, i) => <rect key={i} x={150} y={b.y} width={b.w} height={16} rx={8} fill="#c9c3b3" />)}
        <rect x={150} y={668} width={(SERIF ? 470 : 470) * (t > at - 0.45 ? hx : 0)} height={70} fill="#ffe46b" opacity={0.85} />
        <text x={150} y={720} fill="#1b1b1b" fontFamily={SERIF} fontSize={56} fontWeight={600}>"... a crucial aspect of</text>
        <text x={150} y={792} fill="#1b1b1b" fontFamily={SERIF} fontSize={56} fontWeight={600}>mitigating infrastructure</text>
        <text x={150} y={864} fill="#1b1b1b" fontFamily={SERIF} fontSize={56} fontWeight={600}>risk in Arctic regions ..."</text>
      </g>
      <Label x={100} y={350} text="FROM THE ABSTRACT" k={pop(t, lab)} />
    </>
  );
}

function S5b(t: number, film: FilmData) {
  const at = wordS(film, 4, 'risk') + P;
  const lab = wordS(film, 4, 'arctic') + 0.05;
  const bulb = ease((t - 25.49) / (at - 25.49));
  const z = 0.98 - 0.12 * ease((t - 25.49) / 3.2);
  return (
    <>
      <g transform={camT(z, 540, 820, 540, 720)}>
        <Section t={t} bulb={bulb} />
      </g>
      <Label x={60} y={420} text="PONDS SIGNAL PERMAFROST MELT" k={pop(t, lab)} color={C.amber} />
    </>
  );
}

function S6a(t: number, film: FilmData) {
  const at = wordS(film, 5, 'paper') + P;
  const f = ease((t - (at - 0.3)) / 0.3);
  const sx = Math.abs(Math.cos(Math.PI * (1 - f)));
  const front = f > 0.5;
  return (
    <>
      <Panel t={t} />
      <g transform={`translate(540,760) scale(${Math.max(0.02, sx)},1) translate(-540,-760)`}>
        <rect x={130} y={470} width={820} height={580} rx={18} fill={front ? C.paper : '#16343c'} stroke={front ? '#d9d2c0' : C.teal} strokeWidth={4} />
        {!front && Array.from({length: 8}, (_, i) => <line key={i} x1={170} x2={910} y1={520 + i * 66} y2={520 + i * 66} stroke={C.teal} strokeWidth={3} opacity={0.25} />)}
        {front && (
          <>
            <text x={540} y={610} textAnchor="middle" fill="#1b1b1b" fontFamily={SERIF} fontSize={62} fontWeight={700}>JOURNAL OF WATER</text>
            <text x={540} y={690} textAnchor="middle" fill="#1b1b1b" fontFamily={SERIF} fontSize={62} fontWeight={700}>AND CLIMATE CHANGE</text>
            <line x1={210} x2={870} y1={740} y2={740} stroke="#8a8270" strokeWidth={3} />
            <text x={540} y={830} textAnchor="middle" fill="#3b3a34" fontFamily={MONO} fontSize={48} fontWeight={700}>PUBLISHED ONLINE</text>
            <text x={540} y={920} textAnchor="middle" fill="#3b3a34" fontFamily={MONO} fontSize={48}>THAW PONDS, NOME</text>
          </>
        )}
      </g>
    </>
  );
}

function S6b(t: number, film: FilmData) {
  const at = wordS(film, 5, '23rd') + P;
  const cite = wordS(film, 5, 'water') + 0.05;
  const k = clamp01((t - (at - 0.14)) / 0.14);
  const s = 1.5 - 0.5 * EASE.accel(k);
  const settle = t > at ? 1 + 0.04 * Math.exp(-(t - at) * 9) * Math.sin((t - at) * 40) : 1;
  return (
    <>
      <g transform={camT(1, 540, 700)}>
        <Tile t={t} boxes={(q) => (q.missed || q.y < 330 || q.y > 1100 ? 0 : 1)} />
      </g>
      <Locator t={t} />
      {k > 0 && (
        <g transform={`translate(300,880) rotate(-7) scale(${s * settle})`} opacity={k}>
          <rect x={-190} y={-95} width={380} height={190} rx={14} fill={C.ink} opacity={0.55} />
          <rect x={-190} y={-95} width={380} height={190} rx={14} fill="none" stroke={C.amber} strokeWidth={9} />
          <text x={0} y={34} textAnchor="middle" fill={C.amber} fontFamily={MONO} fontSize={104} fontWeight={800}>DEC 23</text>
        </g>
      )}
      <Label x={110} y={1060} text="PUBLISHED ONLINE" k={pop(t, cite)} color={C.amber} />
    </>
  );
}

const SHOTS: Record<string, (t: number, film: FilmData) => React.ReactNode> = {
  s1a: S1a, s1b: S1b, s1c: S1c, s2a: S2a, s2b: S2b, s3a: S3a, s3b: S3b,
  s4a: S4a, s4b: S4b, s4c: S4c, s5a: S5a, s5b: S5b, s6a: S6a, s6b: S6b,
};

const V2Film: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const draw = SHOTS[shot.shot_id] || S1a;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2water" cx="45%" cy="40%" r="70%">
          <stop offset="0%" stopColor={C.water2} />
          <stop offset="100%" stopColor={C.water} />
        </radialGradient>
        <linearGradient id="v2sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#9fb4be" />
          <stop offset="100%" stopColor={C.sky} />
        </linearGradient>
        <radialGradient id="v2bulb" cx="50%" cy="30%" r="60%">
          <stop offset="0%" stopColor={C.amber} stopOpacity={0.95} />
          <stop offset="100%" stopColor={C.amber} stopOpacity={0} />
        </radialGradient>
        <filter id="v2soft" x="-50%" y="-50%" width="200%" height="200%">
          <feGaussianBlur stdDeviation={60} />
        </filter>
      </defs>
      <rect x={0} y={0} width={W} height={H} fill={C.ink} />
      {draw(t, film)}
    </svg>
  );
};
export default V2Film;

import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

// 2026-12-31-velocity-1: 64 next-day fire spread models for Alaska and Canada.
// Every shot is drawn here; the kit adds the grade, the ILLUSTRATION tag and the captions.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BG = '#121a1f';
const INKD = '#0b1114';
const EMBER = '#ff7a2f';
const FLAME = '#ffb347';
const TEAL = '#52d6c8';
const TEALD = '#1f6f69';
const PAPER = '#efe6d6';
const INKP = '#1d232a';
const RED = '#b5311f';
const STAMP = '#a52a1c';
const TERRAIN = '#2a3326';

const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
const E = (x: number) => EASE.standard(clamp01(x));
const D = (x: number) => EASE.decel(clamp01(x));
const back = (x: number) => {
  const u = clamp01(x);
  const c = 1.9;
  return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2);
};

function blob(cx: number, cy: number, r: number, seed: number, wob = 0.22, t = 0, n = 20, sx = 1, sy = 1): string {
  if (r <= 0.2) return '';
  const pts: [number, number][] = [];
  for (let k = 0; k < n; k++) {
    const a = (k / n) * Math.PI * 2;
    const rr = r * (1 + wob * (0.55 * Math.sin(3 * a + seed) + 0.3 * Math.sin(5 * a + seed * 1.7 + t) + 0.15 * Math.sin(8 * a + seed * 2.3 - t * 1.3)));
    pts.push([cx + Math.cos(a) * rr * sx, cy + Math.sin(a) * rr * sy]);
  }
  let d = '';
  for (let k = 0; k < n; k++) {
    const p = pts[k];
    const q = pts[(k + 1) % n];
    const mx = (p[0] + q[0]) / 2;
    const my = (p[1] + q[1]) / 2;
    if (k === 0) {
      const z = pts[n - 1];
      d += `M ${((z[0] + p[0]) / 2).toFixed(1)} ${((z[1] + p[1]) / 2).toFixed(1)} `;
    }
    d += `Q ${p[0].toFixed(1)} ${p[1].toFixed(1)} ${mx.toFixed(1)} ${my.toFixed(1)} `;
  }
  return d + 'Z';
}

// A dashed forecast line that draws on like a pen: a solid stroke reveals the dashes.
const DashDraw: React.FC<{id: string; d: string; k: number; w?: number; dash?: string}> = ({id, d, k, w = 6, dash = '16 10'}) => {
  if (k <= 0) return null;
  return (
    <g>
      <mask id={id} maskUnits="userSpaceOnUse" x={0} y={0} width={W} height={H}>
        <path d={d} fill="none" stroke="#fff" strokeWidth={w * 4} pathLength={1000} strokeDasharray={`${1000 * clamp01(k)} 2000`} />
      </mask>
      <path d={d} fill="none" stroke={TEAL} strokeWidth={w} strokeDasharray={dash} mask={`url(#${id})`} />
    </g>
  );
};

// ---------------------------------------------------------------- shared layers

const Defs: React.FC = () => (
  <defs>
    <radialGradient id="v1glow" cx="50%" cy="42%" r="70%">
      <stop offset="0%" stopColor="#fff3e0" stopOpacity={0.07} />
      <stop offset="60%" stopColor="#000" stopOpacity={0.1} />
      <stop offset="100%" stopColor="#000" stopOpacity={0.5} />
    </radialGradient>
    <filter id="v1soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="38" />
    </filter>
    <filter id="v1bloom" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="9" />
    </filter>
    <filter id="v1blur6" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <pattern id="v1hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <line x1="0" y1="0" x2="0" y2="16" stroke="#3d4a44" strokeWidth="3" />
    </pattern>
  </defs>
);

// Smoke that drifts on its own, so the picture is never a still under a move.
const Smoke: React.FC<{f: number; warm?: number}> = ({f, warm = 0.5}) => {
  const t = f / FPS;
  const blobs = [];
  for (let i = 0; i < 7; i++) {
    const sp = 18 + rnd(i) * 30;
    const x = ((rnd(i + 11) * 1400 + t * sp * (i % 2 ? 1 : -1)) % 1500 + 1500) % 1500 - 210;
    const y = 250 + rnd(i + 21) * 1000 + Math.sin(t * 0.6 + i) * 70;
    const r = 170 + rnd(i + 31) * 160;
    const w = rnd(i + 41) < warm;
    blobs.push(<ellipse key={i} cx={x} cy={y} rx={r * 1.3} ry={r} fill={w ? '#ff9a5a' : '#000'} opacity={w ? 0.1 : 0.28} filter="url(#v1soft)" />);
  }
  return <g>{blobs}</g>;
};

const Embers: React.FC<{f: number; n?: number}> = ({f, n = 34}) => {
  const t = f / FPS;
  const out = [];
  for (let i = 0; i < n; i++) {
    const life = 3 + rnd(i) * 3;
    const ph = ((t + rnd(i + 5) * life) % life) / life;
    const x = 60 + rnd(i + 9) * 960 + Math.sin(t * 1.3 + i) * 26;
    const y = 1120 - ph * 900;
    const a = Math.sin(ph * Math.PI) * 0.85;
    out.push(<circle key={i} cx={x} cy={y} r={2 + rnd(i + 3) * 3.5} fill={i % 3 ? EMBER : FLAME} opacity={a} />);
  }
  return <g>{out}</g>;
};

const Back: React.FC<{f: number; warm?: number; bg?: string}> = ({f, warm, bg = BG}) => (
  <>
    <rect x={0} y={0} width={W} height={H} fill={bg} />
    <rect x={0} y={0} width={W} height={H} fill="url(#v1glow)" />
    <Smoke f={f} warm={warm} />
  </>
);

// A small square of terrain with a burn on it (a daily image tile, drawn).
const Tile: React.FC<{x: number; y: number; s: number; seed: number; burn: number; f: number; stroke?: string; fc?: number; sy?: number}> = ({x, y, s, seed, burn, f, stroke = '#3b4a40', fc, sy}) => {
  const h = s * (sy || 1);
  const cx = x + s * (0.4 + rnd(seed) * 0.2);
  const cy = y + h * (0.4 + rnd(seed + 1) * 0.2);
  const r = s * 0.3 * burn;
  const fr = f * 0.12;
  return (
    <g>
      <rect x={x} y={y} width={s} height={h} rx={s * 0.06} fill={TERRAIN} stroke={stroke} strokeWidth={Math.max(1.5, s * 0.02)} />
      <path d={blob(x + s * 0.3, y + h * 0.7, s * 0.2, seed + 4, 0.3)} fill="#34402f" />
      {r > 0.5 && <path d={blob(cx, cy, r, seed, 0.28, fr * 0.2)} fill="#5a2a1c" />}
      {r > 0.5 && <path d={blob(cx, cy, r * 0.82, seed + 0.5, 0.3, fr * 0.3)} fill={EMBER} opacity={0.9} />}
      {r > 0.5 && <path d={blob(cx, cy, r * 0.45, seed + 1.5, 0.35, fr * 0.5)} fill={FLAME} opacity={0.85} />}
      {fc !== undefined && fc > 0 && (
        <path d={blob(cx + r * 0.12, cy - r * 0.05, r * 1.28, seed + 0.2, 0.2)} fill="none" stroke={TEAL} strokeWidth={Math.max(2.5, s * 0.025)}
          strokeDasharray={`${s * 0.06} ${s * 0.04}`} pathLength={1000} strokeDashoffset={0} opacity={1}
          style={{}} clipPath={undefined}
        >
        </path>
      )}
    </g>
  );
};

// The 8 x 8 grid of the 64 models. lit(i) is 0..1 per cell.
const GX = 162;
const GY = 340;
const GC = 84;
const GG = 12;
const Grid: React.FC<{f: number; lit: (i: number, j: number) => number; flash?: number; dim?: number}> = ({f, lit, flash = 0, dim = 1}) => {
  const cells = [];
  for (let j = 0; j < 8; j++) {
    for (let i = 0; i < 8; i++) {
      const k = j * 8 + i;
      const L = clamp01(lit(i, j));
      const x = GX + i * (GC + GG);
      const y = GY + j * (GC + GG);
      const pulse = 0.5 + 0.5 * Math.sin(f * 0.18 + k * 0.7);
      const a = (0.18 + 0.62 * L + 0.2 * flash) * dim;
      cells.push(
        <g key={k}>
          <rect x={x} y={y} width={GC} height={GC} rx={10} fill={L > 0.02 ? '#0f2a2c' : '#111b1f'} stroke={TEAL} strokeOpacity={a} strokeWidth={3 + 2 * flash} />
          <path d={blob(x + GC / 2, y + GC / 2, 13 + 9 * L, k * 1.37, 0.3, f * 0.05 + k)} fill={EMBER} opacity={(0.25 + 0.65 * L) * dim} />
          {L > 0.05 && (
            <path d={blob(x + GC / 2 + 3, y + GC / 2 - 2, (18 + 12 * L) * (0.96 + 0.04 * pulse), k * 1.37 + 0.3, 0.2)} fill="none" stroke={TEAL}
              strokeWidth={2.5} strokeDasharray="7 5" opacity={L * dim} />
          )}
        </g>,
      );
    }
  }
  return <g>{cells}</g>;
};
// The opening sweep, as a function of frames since the film start.
const sweep = (f: number) => (i: number, j: number) => (f + 9 - (i + j) * 2.2) / 7;

// ---------------------------------------------------------------- shots

// ---------------------------------------------------------------- the balance (the film's question and answer)
// Left pan: the fire's own burn history (a stack of daily tiles). Right pan: the 64 models (a mini grid).
// ang < 0 drops the left (history) pan. The same geometry opens the film (s1), answers it (s7, s8) and closes it (s13).
const PVX = 540;
const PVY = 500;
const BL = 230;
const BH = 300;
const ends = (ang: number) => {
  const r = (ang * Math.PI) / 180;
  return {lx: PVX - Math.cos(r) * BL, ly: PVY - Math.sin(r) * BL, rx: PVX + Math.cos(r) * BL, ry: PVY + Math.sin(r) * BL};
};
// the opening rock: level at frame 0, moving, never settled (the question is open)
const rock = (f: number) => 4 * Math.sin(f * 0.16);

// 64 cell positions relative to the pan top centre, for four wirings: grid, two towers, a U, two rings
const cellPos = (k: number, lay: number): [number, number] => {
  if (lay === 0) {
    const i = k % 8;
    const j = Math.floor(k / 8);
    return [(i - 3.5) * 28, -(7 - j) * 28 - 14];
  }
  if (lay === 1) {
    const t = k < 32 ? -1 : 1;
    const q = k % 32;
    return [t * 76 + ((q % 4) - 1.5) * 28, -(7 - Math.floor(q / 4)) * 28 - 14];
  }
  if (lay === 2) {
    if (k < 22) return [-118 + (k % 2) * 26, -14 - Math.floor(k / 2) * 20];
    if (k < 42) {
      const q = k - 22;
      return [-66 + Math.floor(q / 2) * 14.7, -14 - (q % 2) * 26];
    }
    const q = k - 42;
    return [92 + (q % 2) * 26, -14 - Math.floor(q / 2) * 20];
  }
  const ring = k < 32 ? 104 : 60;
  const a = ((k % 32) / 32) * Math.PI * 2 + (k < 32 ? 0 : 0.1);
  return [Math.cos(a) * ring, -118 + Math.sin(a) * ring];
};
const MiniGrid: React.FC<{cx: number; cy: number; f: number; lit: (i: number, j: number) => number; layout?: number; flash?: number}> = ({cx, cy, f, lit, layout = 0, flash = 0}) => {
  const a = Math.floor(layout);
  const u = EASE.inOut(clamp01(layout - a));
  const out = [];
  for (let k = 0; k < 64; k++) {
    const p = cellPos(k, Math.min(a, 3));
    const q = cellPos(k, Math.min(a + 1, 3));
    const x = cx + lerp(p[0], q[0], u);
    const y = cy + lerp(p[1], q[1], u);
    const L = clamp01(lit(k % 8, Math.floor(k / 8)));
    out.push(
      <g key={k}>
        <rect x={x - 12} y={y - 12} width={24} height={24} rx={4} fill={L > 0.02 ? '#0f2a2c' : '#111b1f'} stroke={TEAL} strokeOpacity={0.3 + 0.7 * L + 0.2 * flash} strokeWidth={2.5} />
        <circle cx={x} cy={y} r={3 + 3.5 * L} fill={EMBER} opacity={0.35 + 0.6 * L} />
      </g>,
    );
  }
  return <g>{out}</g>;
};
const Balance: React.FC<{f: number; ang: number; lit: (i: number, j: number) => number; layout?: number; flash?: number; thud?: number}> = ({f, ang, lit, layout = 0, flash = 0, thud = 0}) => {
  const {lx, ly, rx, ry} = ends(ang);
  const lp = ly + BH;
  const rp = ry + BH;
  const pan = (x: number, y: number) => `M ${x - 140} ${y} L ${x + 140} ${y} L ${x + 110} ${y + 26} L ${x - 110} ${y + 26} Z`;
  return (
    <g>
      <path d={`M ${PVX - 100} 1060 L ${PVX + 100} 1060 L ${PVX + 18} ${PVY + 10} L ${PVX - 18} ${PVY + 10} Z`} fill="#2c3632" />
      <rect x={PVX - 150} y={1052} width={300} height={22} rx={8} fill="#2c3632" />
      <line x1={lx} y1={ly} x2={lx - 128} y2={lp} stroke="#c9c0ae" strokeWidth={3} />
      <line x1={lx} y1={ly} x2={lx + 128} y2={lp} stroke="#c9c0ae" strokeWidth={3} />
      <line x1={rx} y1={ry} x2={rx - 128} y2={rp} stroke="#c9c0ae" strokeWidth={3} />
      <line x1={rx} y1={ry} x2={rx + 128} y2={rp} stroke="#c9c0ae" strokeWidth={3} />
      <line x1={lx} y1={ly} x2={rx} y2={ry} stroke="#c9c0ae" strokeWidth={14} strokeLinecap="round" />
      <circle cx={PVX} cy={PVY} r={20} fill="#c9c0ae" />
      <path d={pan(lx, lp)} fill="#c9c0ae" />
      <path d={pan(rx, rp)} fill="#c9c0ae" />
      <Stack x={lx - 100} y={lp - 139} s={190} f={f} land={[-999, -999, -999]} big />
      <MiniGrid cx={rx} cy={rp} f={f} lit={lit} layout={layout} flash={flash} />
      {thud > 0 && thud < 2 && <ellipse cx={lx} cy={lp + 30} rx={170 * clamp01(thud)} ry={22} fill={FLAME} opacity={0.5 * (1 - thud / 2)} filter="url(#v1bloom)" />}
    </g>
  );
};

const S1: React.FC<{f: number; film: FilmData}> = ({f, film}) => {
  const four = resolveAt({line: 'l1', word: 'four'}, film.timing);
  const models = resolveAt({line: 'l1', word: 'models'}, film.timing);
  const flash = Math.exp(-Math.abs(f - models) / 6) * (f >= models - 4 ? 1 : 0);
  const k = back((f - four) / 9);
  const op = clamp01((f - four + 3) / 4);
  const z = 1 + 0.03 * E(f / 38);
  const ang = rock(f);
  const {rx, ry} = ends(ang);
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      <Balance f={f} ang={ang} lit={sweep(f)} flash={flash} />
      <g opacity={op} transform={`translate(${rx} ${ry + 10}) scale(${lerp(1.35, 1, k)})`}>
        <rect x={-105} y={-66} width={210} height={132} rx={18} fill={INKD} opacity={0.97} stroke={TEAL} strokeWidth={4} />
        <text x={0} y={40} textAnchor="middle" fontFamily={SERIF} fontSize={112} fontWeight={700} fill="#f4efe6">64</text>
      </g>
    </g>
  );
};

const FIRE: [number, number] = [-147.2, 65.3];
const S2: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const mx = 40;
  const my = 400;
  const mw = 1000;
  const sc = mw / 1000;
  const ak = resolveAt({line: 'l1', word: 'Alaska'}, film.timing);
  const fire = resolveAt({line: 'l1', word: 'fire'}, film.timing);
  const spread = resolveAt({line: 'l1', word: 'spread'}, film.timing);
  const ahead = resolveAt({line: 'l1', word: 'ahead'}, film.timing);
  const draw = 0.4 + 0.6 * E((f - from) / (ak - from));
  const fill = E((f - ak + 4) / 10);
  const [fx, fy] = akProject(FIRE[0], FIRE[1], {x: mx, y: my, w: mw});
  const burnR = 30 * D((f - fire + 2) / 9) + 2 * Math.sin(f * 0.5);
  const ring = D((f - spread + 1) / 20);
  const ringDraw = E((f - spread + 1) / 16);
  const lab = E((f - ahead + 2) / 8);
  const border: string[] = [];
  for (let la = 69.65; la >= 60.3; la -= 0.5) {
    const [x, y] = akProject(-141, la, {x: mx, y: my, w: mw});
    border.push(`${border.length ? 'L' : 'M'} ${x.toFixed(1)} ${y.toFixed(1)}`);
  }
  const z = 1 + 0.08 * E((f - from) / 88);
  const pen = ringDraw > 0 && ringDraw < 1;
  const rr = 30 + 46 * ring;
  const ang = ringDraw * Math.PI * 2 - Math.PI / 2;
  return (
    <>
    <g transform={`translate(${fx} ${fy}) scale(${z}) translate(${-fx} ${-fy})`}>
      <path d={AK_GEO_PATH} transform={`translate(${mx} ${my}) scale(${sc})`} fill="#26322c" fillOpacity={0.15 + 0.75 * fill}
        stroke="#9fb8ad" strokeWidth={2.4 / sc} pathLength={1000} strokeDasharray="1000" strokeDashoffset={1000 * (1 - draw)} />
      <g opacity={fill}>
        <circle cx={fx} cy={fy} r={80} fill={EMBER} opacity={0.18 * clamp01(burnR / 30)} filter="url(#v1bloom)" />
        <path d={blob(fx, fy, burnR, 2.1, 0.3, f * 0.06)} fill={EMBER} />
        <path d={blob(fx, fy, burnR * 0.5, 3.1, 0.35, f * 0.09)} fill={FLAME} />
        {ringDraw > 0 && (
          <DashDraw id="v1m2" d={blob(fx - 16 * ring, fy + 8 * ring, rr, 2.4, 0.22, 0, 24, 1.25, 0.95)} k={ringDraw} w={6} dash="18 10" />
        )}
        {pen && <circle cx={fx - 16 * ring + Math.cos(ang) * rr * 1.25} cy={fy + 8 * ring + Math.sin(ang) * rr * 0.95} r={9} fill={TEAL} filter="url(#v1bloom)" />}
      </g>
    </g>
    <g opacity={lab}>
      <line x1={fx - 30} y1={fy + 75} x2={300} y2={1000} stroke={TEAL} strokeWidth={3} />
      <text x={150} y={1058} fontFamily={MONO} fontSize={54} fontWeight={700} fill={TEAL}>NEXT DAY EDGE</text>
    </g>
    </>
  );
};

const S3: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const tested = resolveAt({line: 'l1', word: 'tested'}, film.timing);
  const fires = resolveAt({line: 'l1', word: 'fires'}, film.timing);
  const there = resolveAt({line: 'l1', word: 'there'}, film.timing);
  const canada = resolveAt({line: 'l1', word: 'Canada'}, film.timing);
  const t1 = E((f - (from - 4)) / ((tested - from + 4) * 2));
  const t2 = E((f - canada + 2) / 20);
  const tilt = E((f - (there + 6)) / 24);
  const dy = -40 * tilt;
  const tileA = {x: 130, y: 360, s: 400, sy: 0.78};
  const tileB = {x: 130, y: 720, s: 400, sy: 0.78};
  const trace = (tl: typeof tileA, seed: number, k: number) => {
    const h = tl.s * tl.sy;
    const cx = tl.x + tl.s * (0.4 + rnd(seed) * 0.2);
    const cy = tl.y + h * (0.4 + rnd(seed + 1) * 0.2);
    const r = tl.s * 0.3;
    return (
      <g>
        <DashDraw id={`v1m${seed}`} d={blob(cx + r * 0.1, cy - r * 0.06, r * 1.12, seed + 0.2, 0.24)} k={k} />
      </g>
    );
  };
  const focusA = 1 - 0.55 * tilt;
  const focusB = 0.45 + 0.55 * tilt;
  const lb = E((f - fires + 2) / 7);
  const lf = E((f - there + 2) / 7);
  return (
    <g transform={`translate(0 ${dy})`}>
      <g opacity={focusA}>
        <Tile x={tileA.x} y={tileA.y} s={tileA.s} sy={tileA.sy} seed={7} burn={1} f={f} stroke="#566659" />
        {trace(tileA, 7, t1)}
      </g>
      <g opacity={focusB}>
        <Tile x={tileB.x} y={tileB.y} s={tileB.s} sy={tileB.sy} seed={19} burn={1} f={f} stroke="#566659" />
        {trace(tileB, 19, t2)}
      </g>
      <g opacity={lb}>
        <rect x={590} y={470} width={90} height={44} rx={8} fill={EMBER} />
        <text x={590} y={580} fontFamily={MONO} fontSize={50} fontWeight={700} fill="#f4efe6">ACTUAL</text>
        <text x={590} y={640} fontFamily={MONO} fontSize={50} fontWeight={700} fill="#f4efe6">BURN</text>
      </g>
      <g opacity={lf}>
        <line x1={590} y1={740} x2={690} y2={740} stroke={TEAL} strokeWidth={8} strokeDasharray="18 10" />
        <text x={590} y={820} fontFamily={MONO} fontSize={50} fontWeight={700} fill={TEAL}>FORECAST</text>
      </g>
    </g>
  );
};

const S4: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const draws = resolveAt({line: 'l2', word: 'draws'}, film.timing);
  const on = resolveAt({line: 'l2', word: 'on'}, film.timing);
  const cols = 14;
  const rows = 11;
  const s = 56;
  const g = 6;
  const x0 = (W - (cols * (s + g) - g)) / 2;
  const y0 = 330;
  const tiles = [];
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      const k = r * cols + c;
      // the crest of the cascade passes the middle rows on "draws"
      const tk = r < 3 ? from - 10 : draws + (r - rows / 2) * 2.2 + rnd(k) * 5 - 2;
      const u = D((f - tk) / 7);
      if (u <= 0) continue;
      tiles.push(
        <g key={k} opacity={u} transform={`translate(0 ${(1 - u) * -60})`}>
          <Tile x={x0 + c * (s + g)} y={y0 + r * (s + g)} s={s} seed={k * 3.1 + 2} burn={0.35 + rnd(k + 70) * 0.75} f={f + k * 7} />
        </g>,
      );
    }
  }
  const z = lerp(1.14, 1.0, E((f - from) / 70));
  const lab = E((f - on + 2) / 8);
  // the two test tiles from s3 shrink into their slots (row 1, columns 4 and 9)
  const fly = E((f - from) / 11);
  const flyers = [
    {sx: 130, sy: 320, seed: 7, c: 4, r: 1},
    {sx: 130, sy: 680, seed: 19, c: 9, r: 1},
  ].map((t, i) => {
    const gx = 540 + (x0 + t.c * (s + g) - 540) * z;
    const gy = 330 + (y0 + t.r * (s + g) - 330) * z;
    const ss = lerp(400, s * z, fly);
    return (
      <g key={'fly' + i} opacity={1 - clamp01((fly - 0.85) / 0.15)}>
        <Tile x={lerp(t.sx, gx, fly)} y={lerp(t.sy, gy, fly)} s={ss} sy={lerp(0.78, 1, fly)} seed={t.seed} burn={1} f={f} stroke="#566659" />
      </g>
    );
  });
  return (
    <g>
      <g transform={`translate(540 330) scale(${z}) translate(-540 -330)`}>{tiles}</g>
      {flyers}
      <g opacity={lab}>
        <rect x={120} y={1020} width={790} height={76} rx={12} fill={INKD} opacity={0.9} />
        <text x={140} y={1076} fontFamily={MONO} fontSize={50} fontWeight={700} fill={FLAME}>8,131 DAILY IMAGE TILES</text>
      </g>
    </g>
  );
};

const S5: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const fif = resolveAt({line: 'l2', word: 'fifteen'}, film.timing);
  const fires = resolveAt({line: 'l2', word: 'fires'}, film.timing);
  const k = back((f - fif + 1) / 8);
  const op = f >= fif - 2 ? 1 : 0;
  const burst = D((f - fires + 2) / 18);
  const dots = [];
  for (let i = 0; i < 1115; i++) {
    const a = rnd(i) * Math.PI * 2;
    const rr = 60 + Math.sqrt(rnd(i + 2000)) * 520;
    const x = 540 + Math.cos(a) * rr * 0.95 * burst + Math.sin(f * 0.05 + i) * 3;
    const y = 700 + Math.sin(a) * rr * 0.7 * burst;
    if (y < 300 || y > 1100) continue;
    dots.push(<circle key={i} cx={x} cy={y} r={3.2} fill={i % 4 ? EMBER : FLAME} opacity={0.35 + 0.6 * burst} />);
  }
  const z = 1 + 0.06 * E((f - from) / 40);
  const col = E(clamp01((f - from) / 5));
  const mosaic = [];
  if (col < 1) {
    const s = 56;
    const g = 6;
    const x0 = (W - (14 * (s + g) - g)) / 2;
    for (let k = 0; k < 154; k++) {
      const c = k % 14;
      const r = Math.floor(k / 14);
      const tx = x0 + c * (s + g);
      const ty = 330 + r * (s + g);
      const ss = lerp(s, 8, col);
      mosaic.push(
        <g key={k} opacity={1 - col * 0.7}>
          <Tile x={lerp(tx, 540 - ss / 2, col)} y={lerp(ty, 700 - ss / 2, col)} s={ss} seed={k * 3.1 + 2} burn={0.35 + rnd(k + 70) * 0.75} f={f + k * 7} />
        </g>,
      );
    }
  }
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      <g>{mosaic}</g>
      <g>{dots}</g>
      <g opacity={op} transform={`translate(540 700) scale(${lerp(1.12, 1, k)}) translate(-540 -700)`}>
        <rect x={190} y={570} width={700} height={250} rx={24} fill={INKD} opacity={0.88} />
        <text x={540} y={780} textAnchor="middle" fontFamily={SERIF} fontSize={230} fontWeight={700} fill="#f4efe6">1,115</text>
      </g>
    </g>
  );
};

const S6: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const a = resolveAt({line: 'l2', word: 'twenty', occurrence: 1}, film.timing);
  const to = resolveAt({line: 'l2', word: 'to'}, film.timing);
  const b = resolveAt({line: 'l2', word: 'nineteen'}, film.timing);
  const xs = [200, 355, 510, 665, 820];
  const cur = lerp(xs[0], xs[4], EASE.inOut(clamp01((f - a) / (b - a))));
  const dx = lerp(10, -10, E((f - from) / 85));
  // the fire dots from s5 pour down onto the seasons in the first frames
  const pour = EASE.accel(clamp01((f - from) / 10));
  const rain = [];
  if (pour < 1) {
    for (let i = 0; i < 260; i++) {
      const a0 = rnd(i) * Math.PI * 2;
      const rr = 60 + Math.sqrt(rnd(i + 2000)) * 520;
      const sx = 540 + Math.cos(a0) * rr * 0.95 * 1.06;
      const sy = 700 + Math.sin(a0) * rr * 0.7 * 1.06;
      const tx = xs[i % 5] - 50 + rnd(i + 7) * 100;
      rain.push(<circle key={i} cx={lerp(sx, tx, pour) - dx} cy={lerp(sy, 735, pour)} r={3.2} fill={i % 4 ? EMBER : FLAME} opacity={0.95 * (1 - pour)} />);
    }
  }
  const seasons = xs.map((x, i) => {
    const lit = clamp01((cur - x + 30) / 40);
    const flames = [];
    for (let q = 0; q < 9; q++) {
      const h = 40 + rnd(i * 20 + q) * 150;
      const fx = x - 50 + q * 12.5;
      flames.push(
        <path key={q} d={blob(fx, 730 - h * (0.4 + 0.6 * lit) / 2, 7 + 5 * lit, i * 9 + q, 0.3, f * 0.2, 12, 1, 1 + h / 40)} fill={q % 3 ? EMBER : FLAME}
          opacity={0.25 + 0.75 * lit} />,
      );
    }
    return (
      <g key={i}>
        {flames}
        <line x1={x} y1={745} x2={x} y2={785} stroke="#9fb8ad" strokeWidth={4} />
      </g>
    );
  });
  // each end year stays hidden until the cursor lights its season, then shows at full contrast
  const litAt = (x: number) => clamp01((cur - x + 30) / 40);
  const la = f >= a - 1 ? clamp01((litAt(xs[0]) - 0.3) / 0.3) : 0;
  const lb = clamp01((litAt(xs[4]) - 0.3) / 0.3);
  return (
    <g transform={`translate(${dx} 0)`}>
      {rain}
      <line x1={150} y1={765} x2={880} y2={765} stroke="#9fb8ad" strokeWidth={4} />
      {seasons}
      <line x1={cur} y1={420} x2={cur} y2={800} stroke={TEAL} strokeWidth={5} />
      <circle cx={cur} cy={765} r={14} fill={TEAL} filter="url(#v1bloom)" />
      <circle cx={cur} cy={765} r={9} fill={TEAL} />
      <text x={200} y={870} textAnchor="middle" fontFamily={MONO} fontSize={56} fontWeight={700} fill="#f4efe6" opacity={la > 0.5 ? 1 : 0}>2015</text>
      <text x={820} y={870} textAnchor="middle" fontFamily={MONO} fontSize={56} fontWeight={700} fill="#f4efe6" opacity={lb > 0.5 ? 1 : 0}>2019</text>
    </g>
  );
};

const Stack: React.FC<{x: number; y: number; s: number; f: number; land: number[]; big?: boolean}> = ({x, y, s, f, land, big}) => {
  const out = [];
  for (let i = 0; i < 3; i++) {
    const u = D((f - land[i] + 6) / 6);
    const yy = y - i * s * 0.16 - (1 - u) * 260;
    out.push(
      <g key={i} opacity={clamp01(u * 2)}>
        <rect x={x + i * s * 0.05 + 6} y={yy + 8} width={s} height={s * 0.72} rx={s * 0.06} fill="#000" opacity={0.35} />
        <Tile x={x + i * s * 0.05} y={yy} s={s} sy={0.72} seed={31} burn={0.5 + i * 0.25} f={f} stroke={big ? '#7d8e82' : '#566659'} />
      </g>,
    );
  }
  return <g>{out}</g>;
};

const S7a: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const rep = resolveAt({line: 'l3', word: 'report'}, film.timing);
  const sh = resolveAt({line: 'l3', word: 'short'}, film.timing);
  const z = 1 + 0.07 * E((f - from) / 45);
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      <Stack x={300} y={640} s={440} f={f} land={[from - 8, rep, sh]} big />
    </g>
  );
};

const Blocks: React.FC<{cx: number; cy: number; s: number; layout: number; f: number; op?: number}> = ({cx, cy, s, layout, f, op = 1}) => {
  // three illustrative wirings of six blocks: stacked layers, a U shape, a chain
  const L: [number, number][][] = [
    [[-1, -1.2], [0, -1.2], [1, -1.2], [-1, 0.2], [0, 0.2], [1, 0.2]],
    [[-1.2, -1.2], [-1.2, 0], [-0.4, 1.1], [0.4, 1.1], [1.2, 0], [1.2, -1.2]],
    [[-1.5, 0], [-0.9, -0.6], [-0.3, 0], [0.3, -0.6], [0.9, 0], [1.5, -0.6]],
  ];
  const a = Math.floor(layout);
  const u = EASE.inOut(layout - a);
  const A = L[Math.min(a, 2)];
  const B = L[Math.min(a + 1, 2)];
  const pts = A.map((p, i) => [lerp(p[0], B[i][0], u) * s + cx, lerp(p[1], B[i][1], u) * s + cy]);
  const w = s * 0.62;
  return (
    <g opacity={op}>
      {pts.slice(1).map((p, i) => (
        <line key={'l' + i} x1={pts[i][0]} y1={pts[i][1]} x2={p[0]} y2={p[1]} stroke={TEAL} strokeWidth={4} strokeDasharray="10 8" strokeDashoffset={-f * 2} opacity={0.8} />
      ))}
      {pts.map((p, i) => (
        <rect key={i} x={p[0] - w / 2} y={p[1] - w / 2} width={w} height={w} rx={10} fill="#123a3a" stroke={TEAL} strokeWidth={4} />
      ))}
    </g>
  );
};

// the beam rocks until "outweighs", then the history pan drops and the model pan rises
const tipAng = (f: number, out: number) => {
  const tip = (f - out + 3) / 10;
  if (tip < 0) return rock(f);
  return lerp(rock(out - 3), -14, back(tip));
};
const TRAINED = () => 0.8;

const S7: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const hist = resolveAt({line: 'l3', word: 'history'}, film.timing);
  const out = resolveAt({line: 'l3', word: 'outweighs'}, film.timing);
  const tip = (f - out + 3) / 10;
  const ang = tipAng(f, out);
  const lab = E((f - hist + 2) / 8);
  const z = 1.12 + 0.05 * E((f - from) / 50);
  const shake = tip > 0 && tip < 1.6 ? Math.sin(f * 2.3) * 5 * (1.6 - tip) : 0;
  const {lx, ly} = ends(ang);
  const sx = 540 + (lx - 540) * z;
  const sy = 720 + (ly + BH - 200 - 720) * z + shake;
  return (
    <>
      <g transform={`translate(0 ${shake}) translate(540 720) scale(${z}) translate(-540 -720)`}>
        <Balance f={f} ang={ang} lit={TRAINED} thud={tip} />
      </g>
      <g opacity={lab}>
        <line x1={250} y1={412} x2={sx} y2={sy - 8} stroke={FLAME} strokeWidth={3} />
        <rect x={116} y={338} width={570} height={74} rx={12} fill={INKD} opacity={0.9} />
        <text x={130} y={392} fontFamily={MONO} fontSize={52} fontWeight={700} fill={FLAME}>PAST DAYS OF BURN</text>
      </g>
    </>
  );
};

// close on the raised model pan: the 64 cells rewire, the pan bobs and settles high again each time
const S8: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const m1 = resolveAt({line: 'l3', word: 'model', occurrence: 1}, film.timing);
  const arch = resolveAt({line: 'l3', word: 'architecture'}, film.timing);
  const way = resolveAt({line: 'l3', word: 'way'}, film.timing);
  const m2 = resolveAt({line: 'l3', word: 'model', occurrence: 2}, film.timing);
  const built = resolveAt({line: 'l3', word: 'built'}, film.timing);
  const steps = [arch, m2, built];
  const layout = steps.reduce((acc, t) => acc + clamp01((f - t + 2) / 9), 0);
  const bob = steps.reduce((acc, t) => acc + Math.sin(clamp01((f - t + 2) / 16) * Math.PI) * 3, 0);
  const ang = -14 + bob + Math.sin(f * 0.11) * 0.4;
  const ref = ends(-14);
  const zc = 1.4 + 0.05 * E((f - from) / 96);
  const l1 = E((f - m1 + 2) / 8);
  const l2 = E((f - way + 2) / 8);
  return (
    <>
      <g transform={`translate(680 730) scale(${zc}) translate(${-ref.rx} ${-(ref.ry + BH)})`}>
        <Balance f={f} ang={ang} lit={TRAINED} layout={layout} />
      </g>
      <g opacity={l1}>
        <text x={680} y={852} textAnchor="middle" fontFamily={MONO} fontSize={50} fontWeight={700} fill={TEAL}>MODEL DESIGN</text>
      </g>
      <g opacity={l2}>
        <rect x={120} y={995} width={700} height={76} rx={12} fill={INKD} opacity={0.92} />
        <text x={140} y={1051} fontFamily={MONO} fontSize={50} fontWeight={700} fill="#f4efe6">REWIRED, STILL LIGHTER</text>
      </g>
    </>
  );
};

const S9: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const dec = resolveAt({line: 'l4', word: 'December'}, film.timing);
  const th = resolveAt({line: 'l4', word: 'thirtieth'}, film.timing);
  const team = resolveAt({line: 'l4', word: 'team'}, film.timing);
  const flip = E((f - from) / Math.max(4, dec - from));
  const ring = D((f - th + 2) / 7);
  const v1 = E((f - team + 2) / 7);
  const z = 1 + 0.05 * E((f - th) / 12);
  return (
    <g transform={`translate(540 680) scale(${z}) translate(-540 -680)`}>
      <rect x={272} y={372} width={560} height={640} rx={18} fill="#000" opacity={0.35} />
      <rect x={260} y={360} width={560} height={640} rx={18} fill={PAPER} />
      <rect x={260} y={360} width={560} height={120} rx={18} fill={RED} />
      <rect x={260} y={440} width={560} height={40} fill={RED} />
      <text x={540} y={445} textAnchor="middle" fontFamily={MONO} fontSize={60} fontWeight={700} fill="#fff6ea">DECEMBER</text>
      <text x={540} y={760} textAnchor="middle" fontFamily={SERIF} fontSize={168} fontWeight={700} fill={INKP}>30TH</text>
      {ring > 0 && (
        <ellipse cx={540} cy={700} rx={235 * (1.25 - 0.25 * ring)} ry={130 * (1.25 - 0.25 * ring)} fill="none" stroke={RED} strokeWidth={12}
          opacity={ring} transform="rotate(-6 540 690)" />
      )}
      <text x={540} y={930} textAnchor="middle" fontFamily={MONO} fontSize={52} fontWeight={700} fill={INKP} opacity={v1}>VERSION 1</text>
      {flip < 1 && (
        <g transform={`translate(0 ${360}) scale(1 ${1 - flip}) translate(0 ${-360})`}>
          <rect x={260} y={360} width={560} height={640} rx={18} fill="#e2d8c6" stroke="#cbbfa9" strokeWidth={3} />
          <rect x={260} y={360} width={560} height={120} rx={18} fill={RED} />
        </g>
      )}
    </g>
  );
};

const S10: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const rel = resolveAt({line: 'l4', word: 'released'}, film.timing);
  const code = resolveAt({line: 'l4', word: 'code'}, film.timing);
  const trained = resolveAt({line: 'l4', word: 'trained'}, film.timing);
  const models = resolveAt({line: 'l4', word: 'models'}, film.timing);
  const dy = 5 - 20 * E((f - from) / 80);
  const lines = [];
  for (let i = 0; i < 6; i++) {
    const t0 = from - 8 + i * ((code - from + 8) / 6);
    const u = clamp01((f - t0) / 6);
    const ind = (i % 3) * 40;
    const w1 = 120 + rnd(i) * 200;
    const w2 = 80 + rnd(i + 9) * 240;
    lines.push(
      <g key={i}>
        <rect x={160 + ind} y={395 + i * 38} width={w1 * u} height={18} rx={9} fill={i % 2 ? TEAL : '#c9c0ae'} opacity={0.85} />
        <rect x={160 + ind + w1 + 16} y={395 + i * 38} width={w2 * clamp01(u * 1.6 - 0.6)} height={18} rx={9} fill={i % 3 ? FLAME : '#7f9189'} opacity={0.8} />
      </g>,
    );
  }
  const cells = [];
  for (let k = 0; k < 64; k++) {
    const i = k % 8;
    const j = Math.floor(k / 8);
    const sx = 660 + i * 30;
    const sy = 650 + j * 30;
    const t0 = models - 10 + (k % 16) * 0.6;
    const u = EASE.accel(clamp01((f - t0) / 10));
    const tx = 540 + (i - 3.5) * 8;
    const ty = 900;
    const x = lerp(sx, tx, u);
    const y = lerp(sy, ty, u) - Math.sin(u * Math.PI) * 90;
    cells.push(<rect key={k} x={x - 11} y={y - 11} width={22} height={22} rx={4} fill="#0f2a2c" stroke={TEAL} strokeWidth={2.5} opacity={1 - 0.9 * clamp01(u * 1.2 - 0.2)} />);
  }
  const land = clamp01((f - models) / 8);
  const lab = E((f - trained + 2) / 8);
  // the s9 page, ring and all, lifts off to the upper right (no lettering on it, so nothing reads off the frame)
  const lift = E((f - from) / 12);
  const page = lift < 1 ? (
    <g opacity={1 - lift} transform={`translate(${lerp(0, -520, lift)} ${lerp(0, -420, lift)}) translate(540 680) scale(${lerp(1.05, 0.45, lift)}) rotate(${-12 * lift}) translate(-540 -680)`}>
      <rect x={272} y={372} width={560} height={640} rx={18} fill="#000" opacity={0.35} />
      <rect x={260} y={360} width={560} height={640} rx={18} fill={PAPER} />
      <rect x={260} y={360} width={560} height={120} rx={18} fill={RED} />
      <rect x={260} y={440} width={560} height={40} fill={RED} />
      <ellipse cx={540} cy={700} rx={235} ry={130} fill="none" stroke={RED} strokeWidth={12} transform="rotate(-6 540 690)" />
      <g opacity={1 - clamp01(lift * 3)}>
        <text x={540} y={445} textAnchor="middle" fontFamily={MONO} fontSize={60} fontWeight={700} fill="#fff6ea">DECEMBER</text>
        <text x={540} y={760} textAnchor="middle" fontFamily={SERIF} fontSize={168} fontWeight={700} fill={INKP}>30TH</text>
        <text x={540} y={930} textAnchor="middle" fontFamily={MONO} fontSize={52} fontWeight={700} fill={INKP}>VERSION 1</text>
      </g>
    </g>
  ) : null;
  return (
    <>
    <g transform={`translate(0 ${dy})`}>
      <rect x={120} y={340} width={840} height={270} rx={16} fill={INKD} stroke="#3d4a44" strokeWidth={3} />
      <circle cx={150} cy={365} r={7} fill={RED} />
      <circle cx={174} cy={365} r={7} fill={FLAME} />
      <circle cx={198} cy={365} r={7} fill={TEAL} />
      {lines}
      <g>
        <rect x={380} y={860} width={320} height={190} rx={16} fill="#2b2a26" stroke="#c9c0ae" strokeWidth={4} />
        <rect x={360} y={830} width={360} height={46} rx={10} fill="#3a3832" stroke="#c9c0ae" strokeWidth={4} />
        <rect x={520} y={840} width={40} height={26} rx={4} fill="#c9c0ae" />
        <circle cx={540} cy={950} r={50 + 30 * land} fill={TEAL} opacity={0.35 * Math.sin(land * Math.PI)} filter="url(#v1bloom)" />
        <path d={blob(540, 955, 34, 5, 0.25, f * 0.05)} fill={TEAL} opacity={0.15 + 0.7 * land} />
      </g>
      {cells}
      <g opacity={lab}>
        <text x={130} y={1095} fontFamily={MONO} fontSize={48} fontWeight={700} fill="#f4efe6">CHECKPOINTS, 1.1 GB</text>
      </g>
    </g>
    {page}
    </>
  );
};

const S11: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const free = resolveAt({line: 'l4', word: 'free'}, film.timing);
  const rise = E((f - from) / 22);
  const open = back((f - free + 2) / 8);
  const by = lerp(900, 760, rise);
  const nodes: [number, number][] = [[540, 420], [300, 470], [780, 470], [200, 620], [880, 620], [420, 372], [660, 372]];
  const pulse = (f * 0.04) % 1;
  return (
    <g transform={`translate(0 ${lerp(40, 0, rise)})`}>
      {nodes.slice(1).map((n, i) => (
        <line key={i} x1={nodes[0][0]} y1={nodes[0][1]} x2={n[0]} y2={n[1]} stroke={TEAL} strokeWidth={3} opacity={0.55} />
      ))}
      {nodes.slice(1).map((n, i) => (
        <circle key={'p' + i} cx={lerp(nodes[0][0], n[0], (pulse + i * 0.17) % 1)} cy={lerp(nodes[0][1], n[1], (pulse + i * 0.17) % 1)} r={6} fill={TEAL} />
      ))}
      {nodes.map((n, i) => (
        <circle key={'n' + i} cx={n[0]} cy={n[1]} r={i ? 20 : 34} fill="#123a3a" stroke={TEAL} strokeWidth={4} />
      ))}
      <line x1={540} y1={454} x2={540} y2={by - 70} stroke={TEAL} strokeWidth={5} strokeDasharray="12 9" strokeDashoffset={f * 3} />
      <g>
        <rect x={380} y={by} width={320} height={190} rx={16} fill="#2b2a26" stroke="#c9c0ae" strokeWidth={4} />
        <g transform={`rotate(${-14 * open} 360 ${by - 30})`}>
          <rect x={360} y={by - 30} width={360} height={46} rx={10} fill="#3a3832" stroke="#c9c0ae" strokeWidth={4} />
        </g>
        <path d={blob(540, by + 95, 34, 5, 0.25, f * 0.05)} fill={TEAL} opacity={0.85} />
        <g transform={`translate(540 ${by + 150})`}>
          <rect x={-34} y={-10} width={68} height={54} rx={8} fill={FLAME} />
          <path d={`M -20 -10 L -20 -34 A 20 20 0 0 1 20 -34 L 20 ${-10 - 30 * open}`} fill="none" stroke={FLAME} strokeWidth={9}
            transform={`translate(0 ${-18 * open})`} />
        </g>
        {open > 0.05 && <circle cx={540} cy={by + 60} r={120 * clamp01(open)} fill={TEAL} opacity={0.3 * (1 - clamp01((f - free) / 18))} filter="url(#v1bloom)" />}
      </g>
    </g>
  );
};

const S12: React.FC<{f: number; film: FilmData; from: number}> = ({f, film, from}) => {
  const nb = resolveAt({line: 'l5', word: 'notebooks'}, film.timing);
  const pre = resolveAt({line: 'l5', word: 'preprocessing'}, film.timing);
  const tr = resolveAt({line: 'l5', word: 'training'}, film.timing);
  const te = resolveAt({line: 'l5', word: 'testing'}, film.timing);
  const fan = back((f - nb + 4) / 12);
  const z = lerp(1.06, 1.0, E((f - from) / 110));
  const rise = E((f - from) / Math.max(6, nb - 4 - from));
  const boxOp = 1 - clamp01((fan - 0.2) / 0.5);
  const cards = [0, 1, 2, 3, 4].map((i) => {
    const x = lerp(540 + (i - 2) * 14, 200 + i * 170, fan);
    const rot = lerp((i - 2) * 3, (i - 2) * 6, fan);
    const y = lerp(lerp(800, 600, rise), 470, clamp01(fan));
    return (
      <g key={i} transform={`translate(${x} ${y}) rotate(${rot})`}>
        <rect x={-72} y={-98} width={144} height={196} rx={12} fill={PAPER} stroke="#c9c0ae" strokeWidth={3} />
        <rect x={-72} y={-98} width={144} height={30} rx={12} fill={TEAL} />
        {[0, 1, 2, 3].map((q) => (
          <rect key={q} x={-54} y={-50 + q * 34} width={60 + rnd(i * 5 + q) * 48} height={14} rx={7} fill={q % 2 ? '#8a8272' : INKP} opacity={0.7} />
        ))}
      </g>
    );
  });
  const step = (t0: number) => E((f - t0 + 2) / 8);
  const p1 = step(pre);
  const p2 = step(tr);
  const p3 = step(te);
  // step 1: tiles sorting into rows
  const s1 = [];
  for (let k = 0; k < 9; k++) {
    const gx = 165 + (k % 3) * 70;
    const gy = 740 + Math.floor(k / 3) * 70;
    const rx = 150 + rnd(k) * 190;
    const ry = 730 + rnd(k + 4) * 190;
    s1.push(
      <g key={k} transform={`translate(${lerp(rx, gx, p1)} ${lerp(ry, gy, p1)}) rotate(${(1 - p1) * (rnd(k + 8) * 60 - 30)})`}>
        <Tile x={0} y={0} s={58} seed={k * 2.3} burn={0.6} f={f} />
      </g>,
    );
  }
  // step 2: the model grid learning
  const s2 = [];
  for (let k = 0; k < 16; k++) {
    const i = k % 4;
    const j = Math.floor(k / 4);
    const L = clamp01((f - tr - (i + j) * 2) / 8);
    s2.push(<rect key={k} x={440 + i * 52} y={740 + j * 52} width={42} height={42} rx={7} fill={L > 0.05 ? '#0f2a2c' : '#111b1f'} stroke={TEAL} strokeOpacity={0.25 + 0.75 * L} strokeWidth={3} />);
  }
  const link = (x: number, k: number) => <line x1={x} y1={575} x2={x} y2={705} stroke={TEAL} strokeWidth={3} strokeDasharray="8 7" opacity={k} />;
  const box = boxOp > 0 ? (
    <g opacity={boxOp}>
      <rect x={380} y={760} width={320} height={190} rx={16} fill="#2b2a26" stroke="#c9c0ae" strokeWidth={4} />
      <g transform="rotate(-14 360 730)">
        <rect x={360} y={730} width={360} height={46} rx={10} fill="#3a3832" stroke="#c9c0ae" strokeWidth={4} />
      </g>
      <g transform="translate(540 910)">
        <rect x={-34} y={-10} width={68} height={54} rx={8} fill={FLAME} />
        <path d="M -20 -10 L -20 -34 A 20 20 0 0 1 20 -34 L 20 -40" fill="none" stroke={FLAME} strokeWidth={9} transform="translate(0 -18)" />
      </g>
    </g>
  ) : null;
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      {cards}
      {link(270, p1)}
      {link(540, p2)}
      {link(810, p3)}
      <g opacity={0.3 + 0.7 * p1}>{s1}</g>
      <g opacity={0.3 + 0.7 * p2}>{s2}</g>
      <g opacity={0.3 + 0.7 * p3}>
        <Tile x={700} y={740} s={210} sy={0.95} seed={44} burn={1} f={f} />
        <DashDraw id="v1m12" d={blob(808, 838, 74, 44.2, 0.24)} k={p3} w={5} dash="12 8" />
      </g>
      {box}
    </g>
  );
};

const S13: React.FC<{f: number; film: FilmData; from: number; end: number}> = ({f, film, from, end}) => {
  const fr = resolveAt({line: 'l5', word: 'free'}, film.timing);
  const reuse = resolveAt({line: 'l5', word: 'reuse'}, film.timing);
  const mit = resolveAt({line: 'l5', word: 'MIT'}, film.timing);
  const inn = E((f - from) / 12);
  const leave = E((f - (end - 9)) / 8);
  const card = inn * (1 - clamp01(leave * 2.5));
  const a = E((f - fr + 2) / 7);
  const b = E((f - reuse + 2) / 7);
  const st = back((f - mit + 1) / 8);
  const sto = clamp01((f - mit + 2) / 3);
  // the balance: small and still tipped to the burn history while the record is up,
  // then back to frame 0's framing, angle and sweep as the card drops away (the loop)
  const bal = 1 - leave;
  const k = lerp(1, 0.62, bal);
  const py = lerp(500, 350, bal);
  const ang = lerp(0, -14 + Math.sin(f * 0.11) * 0.4, bal);
  const lit = (i: number, j: number) => lerp(sweep(0)(i, j), 0.8, bal);
  return (
    <g>
      <g transform={`translate(540 ${py}) scale(${k}) translate(-540 -500)`}>
        <Balance f={f} ang={ang} lit={lit} />
      </g>
      <g opacity={card} transform={`translate(0 ${(1 - inn) * 60 + 0})`}>
        <rect x={182} y={732} width={720} height={380} rx={18} fill="#000" opacity={0.35} />
        <rect x={170} y={720} width={720} height={380} rx={18} fill={PAPER} />
        <rect x={170} y={720} width={720} height={14} rx={7} fill={TEAL} />
        <g opacity={a}>
          <text x={200} y={792} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INKP}>RELEASE RECORD</text>
          <text x={200} y={850} fontFamily={MONO} fontSize={48} fontWeight={700} fill="#5e584b">VERSION 1</text>
        </g>
        <g opacity={b}>
          <rect x={200} y={876} width={660} height={3} fill="#cbbfa9" />
          <text x={200} y={938} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INKP}>CODE</text>
          <text x={200} y={996} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INKP}>64 TRAINED MODELS</text>
          <text x={200} y={1054} fontFamily={MONO} fontSize={48} fontWeight={700} fill={INKP}>FIVE NOTEBOOKS</text>
        </g>
        <g opacity={sto} transform={`translate(772 824) rotate(-7) scale(${lerp(1.25, 1, st)})`}>
          <rect x={-130} y={-75} width={260} height={150} rx={14} fill="none" stroke={STAMP} strokeWidth={9} />
          <text x={0} y={-8} textAnchor="middle" fontFamily={MONO} fontSize={60} fontWeight={800} fill={STAMP}>MIT</text>
          <text x={0} y={50} textAnchor="middle" fontFamily={MONO} fontSize={52} fontWeight={800} fill={STAMP}>LICENSE</text>
        </g>
      </g>
    </g>
  );
};

// each shot its own ground, so every cut reads as a new place
const BGS: Record<string, string> = {
  s1: '#10202a', s2: '#34495a', s3: '#0c1013', s4: '#4a3222', s5: '#08090b', s6: '#22364e', s7a: '#121010',
  s7: '#44544c', s8: '#0d1316', s9: '#6a3426', s10: '#0e1216', s11: '#1f4d4f', s12: '#55503f', s13: '#10202a',
};

const V1Fire: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const from = shot.from;
  const end = shot.from + shot.dur;
  const f = frame;
  let body: React.ReactNode = null;
  let warm = 0.5;
  if (id === 's1') body = <S1 f={f} film={film} />;
  else if (id === 's2') body = <S2 f={f} film={film} from={from} />;
  else if (id === 's3') body = <S3 f={f} film={film} from={from} />;
  else if (id === 's4') body = <S4 f={f} film={film} from={from} />;
  else if (id === 's5') body = <S5 f={f} film={film} from={from} />;
  else if (id === 's6') body = <S6 f={f} film={film} from={from} />;
  else if (id === 's7a') body = <S7a f={f} film={film} from={from} />;
  else if (id === 's7') body = <S7 f={f} film={film} from={from} />;
  else if (id === 's8') body = <S8 f={f} film={film} from={from} />;
  else if (id === 's9') body = <S9 f={f} film={film} from={from} />;
  else if (id === 's10') body = <S10 f={f} film={film} from={from} />;
  else if (id === 's11') body = <S11 f={f} film={film} from={from} />;
  else if (id === 's12') body = <S12 f={f} film={film} from={from} />;
  else if (id === 's13') body = <S13 f={f} film={film} from={from} end={end} />;
  if (id === 's1' || id === 's13' || id === 's10' || id === 's11' || id === 's12') warm = 0.35;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Back f={f} warm={warm} bg={BGS[id] || BG} />
      {body}
      <Embers f={f} n={id === 's13' || id === 's1' ? 22 : 30} />
    </svg>
  );
};
export default V1Fire;

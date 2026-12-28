import React from 'react';
import {staticFile} from 'remotion';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akHeight, akProject} from '../../lib/akgeo';

// 2026-12-27 deck Reel, replan v2. ONE SPACE: a dark navy desk holding Alaska's map, the open 2025
// draft and the sealed final rule. The gold Alaska page (the clause) is the one character.
// Box language: a dashed empty box is a date nobody has; a solid gold box is a fixed date.
// Every string sits inside x 120 to 900, y 240 to 1248, at least 48 px. Cues key to film.json word times.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const FontStyles = () => (
  <style>{`@font-face{font-family:'Instrument Serif';src:url('${staticFile('fonts/InstrumentSerif-Regular.ttf')}') format('truetype');font-style:normal;font-display:block;}@font-face{font-family:'Archivo';src:url('${staticFile('fonts/Archivo-Var.ttf')}') format('truetype');font-weight:100 900;font-stretch:62% 125%;font-display:block;}`}</style>
);

const SERIF = "'Instrument Serif', Georgia, serif";
const SANS = "'Archivo', 'Helvetica Neue', Arial, sans-serif";

const C = {
  desk: '#0A1828', desk2: '#0E2134', land: '#2A4458', landEdge: '#8BA2B2', ink: '#F4F8FF', ink2: '#B9C6CF',
  gold: '#FFC72C', goldDeep: '#B8860B', paper: '#E9EEF1', paperInk: '#0B2033', bar: '#9AA7B0',
  cover: '#2F4558', coverInk: '#E6ECEF', strap: '#1A2937', metal: '#A8B4BD', cyan: '#5FD4E6', stamp: '#E0675B',
};

const ENT = EASE.decel; // cubic-bezier(0.05, 0.7, 0.1, 1), entrances
const MOV = EASE.standard; // cubic-bezier(0.2, 0, 0, 1), moves
const ent = (t: number, t0: number, d: number) => ENT(clamp01((t - t0) / d));
const mov = (t: number, t0: number, d: number) => MOV(clamp01((t - t0) / d));
const AKH = (w: number) => akHeight(w);
const breathe = (t: number) => 1 + 0.01 * Math.sin((2 * Math.PI * t) / 3);
// a two-axis move on an arc: bulge perpendicular to the chord
const arc = (a: [number, number], b: [number, number], k: number, bulge: number): [number, number] => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const len = Math.hypot(dx, dy) || 1;
  const s = Math.sin(Math.PI * k) * bulge;
  return [a[0] + dx * k - (dy / len) * s, a[1] + dy * k + (dx / len) * s];
};

type CamS = {s: number; fx: number; fy: number; sx: number; sy: number; rot?: number};
const CAM_ID: CamS = {s: 1, fx: 540, fy: 960, sx: 540, sy: 960, rot: 0};
const camTf = (c: CamS) => `translate(${c.sx} ${c.sy}) rotate(${c.rot || 0}) scale(${c.s}) translate(${-c.fx} ${-c.fy})`;
const toS = (c: CamS, p: [number, number]): [number, number] => [c.sx + (p[0] - c.fx) * c.s, c.sy + (p[1] - c.fy) * c.s];

// ---------- defs
const Defs: React.FC = () => (
  <defs>
    <pattern id="v0hatch" patternUnits="userSpaceOnUse" width="18" height="18" patternTransform="rotate(40)">
      <rect width="18" height="18" fill="#D9A21E" />
      <rect width="7" height="18" fill="#FFD45A" />
    </pattern>
    <pattern id="v0grain" patternUnits="userSpaceOnUse" width="420" height="64">
      <rect width="420" height="64" fill={C.desk} />
      <path d="M0 9 C120 5 260 14 420 8" stroke="#13283D" strokeWidth="3" fill="none" />
      <path d="M0 31 C90 36 300 26 420 33" stroke="#0D1F31" strokeWidth="5" fill="none" />
      <path d="M0 52 C150 48 280 57 420 51" stroke="#122639" strokeWidth="2" fill="none" />
    </pattern>
    <radialGradient id="v0lamp" cx="0.5" cy="0.42" r="0.62">
      <stop offset="0" stopColor="#2B4A66" stopOpacity="0.55" />
      <stop offset="1" stopColor="#2B4A66" stopOpacity="0" />
    </radialGradient>
    <linearGradient id="v0land" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0" stopColor="#3A5870" />
      <stop offset="1" stopColor={C.land} />
    </linearGradient>
    <filter id="v0soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="12" /></filter>
    <filter id="v0soft2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="26" /></filter>
    <filter id="v0frost" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="8" /></filter>
    <clipPath id="v0akclip"><path d={AK_GEO_PATH} /></clipPath>
  </defs>
);

const Desk: React.FC = () => (
  <g>
    <rect x={-2200} y={-2200} width={5600} height={6400} fill="url(#v0grain)" />
  </g>
);

// Alaska drawn at (x, y) with width w; local box 1000 x 537.8
const akTf = (x: number, y: number, w: number) => `translate(${x} ${y}) scale(${w / 1000})`;
const Land: React.FC<{x: number; y: number; w: number; op?: number}> = ({x, y, w, op = 1}) => (
  <g opacity={op}>
    <path d={AK_GEO_PATH} transform={akTf(x + 8, y + 12, w)} fill="#040C16" opacity={0.6} />
    <path d={AK_GEO_PATH} transform={akTf(x, y, w)} fill="url(#v0land)" />
    <path d={AK_GEO_PATH} transform={akTf(x, y, w)} fill="none" stroke={C.landEdge} strokeWidth={1.6}
      vectorEffect="non-scaling-stroke" opacity={0.8} />
  </g>
);

// THE CLAUSE: one gold page cut to Alaska's outline, centred at (cx, cy)
const Page: React.FC<{cx: number; cy: number; w: number; t: number; rot?: number; lift?: number; curl?: number; op?: number; breath?: boolean}> = ({
  cx, cy, w, t, rot = 0, lift = 0, curl = 0, op = 1, breath = true,
}) => {
  const h = AKH(w);
  const sc = (breath ? breathe(t) : 1) * (1 + 0.05 * lift);
  const inner = `rotate(${rot}) scale(${sc}) translate(${-w / 2} ${-h / 2}) scale(${w / 1000})`;
  // north-east corner of the page curls up (border meets the Arctic coast)
  const a = akProject(-141.0, 69.64, {x: 0, y: 0, w: 1000});
  const b = akProject(-141.0, 67.2, {x: 0, y: 0, w: 1000});
  const c = akProject(-146.2, 70.1, {x: 0, y: 0, w: 1000});
  const k = 0.35 + 0.65 * curl;
  const pb: [number, number] = [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k];
  const pc: [number, number] = [a[0] + (c[0] - a[0]) * k, a[1] + (c[1] - a[1]) * k];
  const fold: [number, number] = [pb[0] + pc[0] - a[0] - 10 * curl, pb[1] + pc[1] - a[1] + 10 * curl];
  return (
    <g transform={`translate(${cx} ${cy})`} opacity={op}>
      <g transform={`translate(${10 + 46 * lift} ${16 + 70 * lift})`} opacity={0.55 - 0.2 * lift}>
        <path d={AK_GEO_PATH} transform={inner} fill="#02070D" filter={lift > 0.05 ? 'url(#v0soft2)' : 'url(#v0soft)'} />
      </g>
      <g transform={inner}>
        <path d={AK_GEO_PATH} fill="url(#v0hatch)" />
        <path d={AK_GEO_PATH} fill="none" stroke={C.gold} strokeWidth={6} vectorEffect="non-scaling-stroke" />
        {curl > 0 && (
          <g>
            <path d={`M${a[0]} ${a[1]} L${pb[0]} ${pb[1]} L${pc[0]} ${pc[1]} Z`} fill={C.desk} opacity={0.85} />
            <path d={`M${pb[0]} ${pb[1]} L${fold[0]} ${fold[1]} L${pc[0]} ${pc[1]} Z`} fill="#FFE08A"
              stroke={C.gold} strokeWidth={4} vectorEffect="non-scaling-stroke" />
          </g>
        )}
      </g>
    </g>
  );
};

const Slot: React.FC<{x: number; y: number; w: number; color?: string; op?: number}> = ({x, y, w, color = C.coverInk, op = 1}) => (
  <path d={AK_GEO_PATH} transform={akTf(x, y, w)} fill="none" stroke={color} strokeWidth={3.5} strokeDasharray="14 10"
    vectorEffect="non-scaling-stroke" opacity={op} />
);

const Paper: React.FC<{x: number; y: number; w: number; h: number; rot?: number; fill?: string; children?: React.ReactNode}> = ({
  x, y, w, h, rot = 0, fill = C.paper, children,
}) => (
  <g transform={`rotate(${rot} ${x + w / 2} ${y + h / 2})`}>
    <rect x={x + 16} y={y + 24} width={w} height={h} rx={6} fill="#02070D" opacity={0.6} filter="url(#v0soft)" />
    <rect x={x} y={y} width={w} height={h} rx={6} fill={fill} />
    <rect x={x + 1} y={y + 1} width={w - 2} height={h - 2} rx={6} fill="none" stroke="#ffffff" strokeOpacity={0.25} strokeWidth={2} />
    {children}
  </g>
);
const Bars: React.FC<{x: number; y: number; w: number; n: number; seed: number; gap?: number; color?: string}> = ({
  x, y, w, n, seed, gap = 30, color = C.bar,
}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const r = Math.abs(Math.sin(seed * 31 + i * 12.9898) * 43758.5453) % 1;
      const ww = i % 6 === 5 ? w * (0.3 + 0.3 * r) : w * (0.8 + 0.2 * r);
      return <rect key={i} x={x} y={y + i * gap} width={ww} height={10} rx={3} fill={color} opacity={0.6} />;
    })}
  </g>
);

// The open 2025 draft, with an Alaska-shaped hole where the clause was cut out
const Draft: React.FC<{x: number; y: number; w: number; h: number; hole: [number, number, number]; rot?: number; head?: number}> = ({
  x, y, w, h, hole, rot = 0, head = 0,
}) => (
  <Paper x={x} y={y} w={w} h={h} rot={rot}>
    {head > 0 && (
      <text x={x + 70} y={y + 110} fontFamily={SANS} fontWeight={700} fontSize={56} fill={C.paperInk}
        style={{fontStretch: '75%'}} letterSpacing={1} opacity={head}>AUGUST 7TH, 2025</text>
    )}
    <Bars x={x + 70} y={y + 150} w={w - 140} n={5} seed={3} />
    <path d={AK_GEO_PATH} transform={akTf(hole[0], hole[1], hole[2])} fill={C.desk} />
    <path d={AK_GEO_PATH} transform={akTf(hole[0], hole[1], hole[2])} fill="none" stroke="#5B6A75" strokeWidth={2.5}
      vectorEffect="non-scaling-stroke" />
    <Bars x={x + 70} y={hole[1] + AKH(hole[2]) + 60} w={w - 140} n={40} seed={9} />
  </Paper>
);

// The sealed final rule. Local layout (cover origin top-left, 920 wide):
// title rows y 110/185; stamp centre (580, 210); PUBLISHED box (90,350)-(450,470); IN EFFECT box (500,350)-(860,470);
// dashed Alaska slot at (70, 620) w 520; clasp strap y 700 to 790, buckle (640,670)-(760,820).
const FW = 920;
const Folder: React.FC<{
  x: number; y: number; s?: number; rot?: number; title?: boolean; stamp?: number; stampBlock?: number;
  pubLabel?: boolean; effLabel?: boolean; effDraw?: number; slot?: boolean; strapK?: number; labelOp?: number;
}> = ({x, y, s = 1, rot = 0, title = true, stamp = 0, stampBlock = 0, pubLabel = true, effLabel = true, effDraw = 1, slot = true, strapK = 0, labelOp = 1}) => {
  const boxPath = (bx: number, by: number, bw: number, bh: number) => `M${bx} ${by} H${bx + bw} V${by + bh} H${bx} Z`;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      <rect x={18} y={28} width={FW} height={1900} rx={10} fill="#02070D" opacity={0.6} filter="url(#v0soft)" />
      <rect x={0} y={0} width={FW} height={1900} rx={10} fill={C.cover} />
      <rect x={0} y={0} width={FW} height={14} rx={6} fill="#4A6276" />
      <rect x={24} y={24} width={FW - 48} height={1852} rx={6} fill="none" stroke="#6E8698" strokeOpacity={0.35} strokeWidth={2} />
      {title && labelOp > 0 && (
        <g opacity={labelOp} fontFamily={SANS} fontWeight={700} fontSize={64} fill={C.coverInk} style={{fontStretch: '75%'}} letterSpacing={1}>
          <text x={90} y={110}>FAA DRONE RULE</text>
          <text x={90} y={185}>FINAL</text>
        </g>
      )}
      {stamp > 0 && (
        <g transform={`translate(580 210) rotate(-5) scale(${lerp(1.25, 1, stamp)})`} opacity={Math.min(1, stamp * 1.4)}>
          <rect x={-222} y={-56} width={444} height={100} rx={8} fill="none" stroke={C.stamp} strokeWidth={6} />
          <text x={0} y={20} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={56} fill={C.stamp}
            style={{fontStretch: '75%'}} letterSpacing={2}>DECEMBER 22ND</text>
        </g>
      )}
      {stampBlock > 0 && (
        <g transform={`translate(580 ${210 - 260 * (1 - stampBlock)}) rotate(-5)`} opacity={stampBlock}>
          <rect x={-215} y={-70} width={430} height={130} rx={14} fill="#1B1F24" />
          <rect x={-60} y={-250} width={120} height={190} rx={22} fill="#5A3A2A" />
        </g>
      )}
      {pubLabel && labelOp > 0 && (
        <text opacity={labelOp} x={90} y={330} fontFamily={SANS} fontWeight={700} fontSize={52} fill={C.coverInk} style={{fontStretch: '75%'}}
          letterSpacing={1}>PUBLISHED</text>
      )}
      <path d={boxPath(90, 350, 360, 120)} fill="none" stroke={C.coverInk} strokeWidth={4} strokeDasharray="16 11" />
      {effLabel && labelOp > 0 && (
        <text opacity={labelOp} x={500} y={330} fontFamily={SANS} fontWeight={700} fontSize={52} fill={C.coverInk} style={{fontStretch: '75%'}}
          letterSpacing={1}>IN EFFECT</text>
      )}
      <mask id={`v0effm${Math.round(x)}${Math.round(y)}`}>
        <path d={boxPath(500, 350, 360, 120)} fill="none" stroke="#fff" strokeWidth={10} pathLength={1}
          strokeDasharray={`${effDraw} 1`} />
      </mask>
      <path d={boxPath(500, 350, 360, 120)} fill="none" stroke={C.coverInk} strokeWidth={4} strokeDasharray="16 11"
        mask={`url(#v0effm${Math.round(x)}${Math.round(y)})`} />
      {slot && <Slot x={70} y={620} w={520} />}
      {/* the clasp: a strap across the middle with a buckle */}
      <g transform={`translate(0 ${strapK * 6})`}>
        <rect x={-6} y={700} width={FW + 12} height={90} fill={C.strap} />
        <line x1={0} x2={FW} y1={712} y2={712} stroke="#3A4C5C" strokeWidth={2} strokeDasharray="10 8" />
        <line x1={0} x2={FW} y1={778} y2={778} stroke="#3A4C5C" strokeWidth={2} strokeDasharray="10 8" />
        <rect x={640} y={670} width={120} height={150} rx={14} fill={C.metal} />
        <rect x={662} y={692} width={76} height={106} rx={8} fill={C.strap} />
        <rect x={690} y={700} width={20} height={90} rx={6} fill="#D7DEE3" />
      </g>
    </g>
  );
};

// the 165 day ruler; scan 0..1 along it; cap 0..1 drops the gold end cap
const DAYS = 165;
const Ruler: React.FC<{x0: number; x1: number; y: number; scan: number; lit: number; cap: number; op?: number}> = ({
  x0, x1, y, scan, lit, cap, op = 1,
}) => {
  const ticks = [];
  for (let i = 0; i < DAYS; i++) {
    const tx = x0 + (i * (x1 - x0)) / (DAYS - 1);
    const on = i / (DAYS - 1) <= scan + 1e-6;
    const last = i === DAYS - 1;
    const hh = (i % 5 === 0 ? 30 : 17) + (last ? 20 * lit : 0);
    ticks.push(
      <line key={i} x1={tx} x2={tx} y1={y} y2={y - hh} stroke={last && lit > 0 ? C.gold : on ? '#DDE6EC' : '#3C566B'}
        strokeWidth={last ? 3 + 2 * lit : i % 5 === 0 ? 2.2 : 1.4} />,
    );
  }
  const sx = x0 + scan * (x1 - x0);
  return (
    <g opacity={op}>
      <rect x={x0 - 26} y={y - 56} width={x1 - x0 + 52} height={78} rx={6} fill="#132A3F" opacity={0.9} />
      <line x1={x0 - 26} x2={x1 + 26} y1={y + 2} y2={y + 2} stroke="#4C657A" strokeWidth={2} />
      {ticks}
      {lit > 0 && <circle cx={x1} cy={y - 28} r={34 * lit} fill={C.gold} opacity={0.22} />}
      <rect x={sx - 4} y={y - 64} width={8} height={84} rx={3} fill={C.gold} />
      <circle cx={sx} cy={y - 66} r={9} fill={C.gold} />
      {cap > 0 && (
        <g transform={`translate(0 ${-220 * (1 - cap)})`}>
          <rect x={x1 + 4} y={y - 70} width={34} height={98} rx={5} fill={C.gold} />
          <rect x={x1 + 4} y={y - 70} width={34} height={14} rx={4} fill="#FFE08A" />
        </g>
      )}
    </g>
  );
};

// screen-space caps label
const Txt: React.FC<{x: number; y: number; text: string; k?: number; size?: number; color?: string; anchor?: 'start' | 'middle' | 'end'; stretch?: string; weight?: number; font?: string}> = ({
  x, y, text, k = 1, size = 56, color = C.ink, anchor = 'start', stretch = '75%', weight = 700, font = SANS,
}) => (
  <text x={x} y={y + (1 - k) * 26} textAnchor={anchor} fontFamily={font} fontWeight={weight} fontSize={size} fill={color}
    opacity={k} style={{fontStretch: stretch}} letterSpacing={1}>{text}</text>
);

const Chip: React.FC = () => (
  <g>
    <rect x={528} y={222} width={372} height={64} rx={10} fill="#06111D" opacity={0.92} stroke="#8BA2B2" strokeOpacity={0.6} strokeWidth={2} />
    <text x={714} y={270} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={48} fill="#F4F8FF"
      style={{fontStretch: '70%'}} letterSpacing={3}>ILLUSTRATION</text>
  </g>
);

// faint December snow, the top layer
const h01s = (i: number, k: number) => {
  const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453;
  return v - Math.floor(v);
};
const Snow: React.FC<{t: number}> = ({t}) => {
  const fl = [];
  for (let i = 0; i < 70; i++) {
    const sp = 40 + 60 * h01s(i, 1);
    const y = ((h01s(i, 2) * (H + 80) + sp * t) % (H + 80)) - 40;
    const x = ((h01s(i, 3) * (W + 60) + 14 * t + 22 * Math.sin(t * 0.7 + i)) % (W + 60)) - 30;
    fl.push(<circle key={i} cx={x} cy={y} r={1.6 + 2.6 * h01s(i, 4)} fill="#EAF2F6" opacity={0.18 + 0.22 * h01s(i, 5)} />);
  }
  return <g>{fl}</g>;
};

// grids for the national rule sheet
const Grid: React.FC<{x: number; y: number; w: number; h: number; step: number; color: string; sw?: number; op?: number}> = ({
  x, y, w, h, step, color, sw = 2, op = 1,
}) => {
  const ls = [];
  for (let gx = x; gx <= x + w; gx += step) ls.push(<line key={`x${gx}`} x1={gx} x2={gx} y1={y} y2={y + h} />);
  for (let gy = y; gy <= y + h; gy += step) ls.push(<line key={`y${gy}`} x1={x} x2={x + w} y1={gy} y2={gy} />);
  return <g stroke={color} strokeWidth={sw} opacity={op}>{ls}</g>;
};

// gazetteer points (assets/geo/ak-gazetteer.json)
const GZ: Record<string, [number, number]> = {
  ANCHORAGE: [-149.9002778, 61.2180556],
  BETHEL: [-161.7558333, 60.7922222],
  NOME: [-165.4063889, 64.5011111],
  KOTZEBUE: [-162.5966667, 66.8983333],
};
// the routes map (s4-b), declared in map.json
const RMX = -160, RMY = 700, RMW = 1300;
const RP = (n: string) => akProject(GZ[n][0], GZ[n][1], {x: RMX, y: RMY, w: RMW});
const qd = (a: [number, number], b: [number, number], bend: number) => {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  return `M${a[0]} ${a[1]} Q${mx - dy * bend} ${my + dx * bend} ${b[0]} ${b[1]}`;
};

const Pin: React.FC<{p: [number, number]; k: number; color?: string}> = ({p, k, color = C.cyan}) => (
  <g transform={`translate(${p[0]} ${p[1] - 60 * (1 - k)})`} opacity={k > 0 ? 1 : 0}>
    <circle cx={0} cy={0} r={13} fill={color} stroke={C.desk} strokeWidth={4} />
    <circle cx={0} cy={0} r={26 * (1 - k) + 13} fill="none" stroke={color} strokeWidth={2} opacity={1 - k} />
  </g>
);

// ---------- shots
const V0Rule: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const at = (line: string, word: string, occurrence?: number) =>
    resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing) / FPS;
  const t0 = shot.from / FPS;
  const t1 = (shot.from + shot.dur) / FPS;
  const id = shot.shot_id;

  let cam: CamS = {...CAM_ID};
  let world: React.ReactNode = null;
  let text: React.ReactNode = null;

  if (id === 's1-a') {
    const tDays = at('l1', 'days');
    const tRev = at('l1', 'review');
    const scan = lerp(0.34, 1, ENT(clamp01(t / tRev)));
    const lit = ent(t, tRev - 0.03, 0.25);
    const push = mov(t, tRev, t1 - tRev + 0.4);
    const drift = ENT(clamp01(t / tRev));
    cam = {s: 1.0 + 0.04 * drift + 0.05 * push, fx: 540, fy: 1100, sx: 540 - 30 * (1 - drift), sy: 1100 - 40 * push};
    world = (
      <>
        <Draft x={40} y={1440} w={470} h={900} rot={3} hole={[90, 1560, 360]} />
        <Folder x={570} y={1420} s={0.5} rot={-2} title={false} pubLabel={false} effLabel={false} />
        <Land x={40} y={820} w={1000} />
        <Page cx={548} cy={1092} w={940} t={t} rot={lerp(-4.5, -1.5, drift)} curl={0.05 + 0.2 * drift + 0.1 * push} />
      </>
    );
    text = (
      <>
        <Ruler x0={140} x1={900} y={680} scan={scan} lit={lit} cap={0} />
        <text x={130} y={540} fontFamily={SERIF} fontSize={300} fill={C.ink} letterSpacing={-4}>165</text>
        <Txt x={146} y={612} text="DAYS IN REVIEW" k={ent(t, tDays - 0.12, 0.32)} />
      </>
    );
  } else if (id === 's1-b') {
    const tCl = at('l1', 'clause');
    const tDr = at('l1', 'draft');
    const lift = ent(t, tCl - 0.12, 0.7);
    cam = {s: 1, fx: 540, fy: 960, sx: 540, sy: 960 + 90 * mov(t, tCl - 0.05, 1.0)};
    world = (
      <>
        <Draft x={30} y={1620} w={500} h={900} rot={2} hole={[90, 1740, 380]} />
        <Land x={-190} y={700} w={1460} />
        <Page cx={540 + 30 * lift} cy={1092 - 150 * lift} w={1387} t={t} rot={-1.5 - 7 * lift} lift={lift}
          curl={0.35 + 0.4 * lift} />
      </>
    );
    text = <Txt x={130} y={330} text="2025 DRAFT, ALASKA SECTION" size={48} k={ent(t, tDr - 0.12, 0.32)} />;
  } else if (id === 's1-c') {
    const tL = at('l1', 'limbo');
    const k = clamp01((t - t0) / (t1 - t0));
    // the page swings from the draft's hole toward the sealed rule, highest on "limbo"
    const kk = MOV(k);
    const kp = clamp01((t - t0) / (tL - t0));
    const px = lerp(280, 600, MOV(Math.min(1, k * 1.15)));
    const py = 930 - 300 * Math.sin(Math.PI * 0.5 * Math.min(1, kp)) + (t > tL ? 60 * mov(t, tL, 0.8) : 0);
    const prot = 10 * Math.sin(Math.PI * (k * 1.4 + 0.1));
    cam = {s: 1, fx: 540, fy: 960, sx: 540 - 70 * kk, sy: 960};
    world = (
      <>
        <Draft x={40} y={820} w={470} h={1200} rot={2} hole={[85, 900, 380]} />
        <Folder x={575} y={800} s={0.5} rot={-2} title={false} pubLabel={false} effLabel={false} />
        <Page cx={px} cy={py} w={380} t={t} rot={prot} lift={0.8} />
      </>
    );
    text = <>
      <g transform={`translate(${-70 * kk} 0) rotate(-2 805 1100)`}>
        <Txt x={612} y={890} size={48} text="FAA DRONE RULE" color={C.coverInk} />
        <Txt x={612} y={946} size={48} text="FINAL" color={C.coverInk} />
      </g>
      <Txt x={540} y={470} anchor="middle" size={64} text="KEPT OR CUT?" k={ent(t, tL + 0.03, 0.32)} />
    </>;
  } else if (id === 's2-a') {
    const tF = at('l2', 'finished');
    const cap = clamp01((t - (tF - 0.1)) / 0.1);
    const capK = cap * cap;
    const jolt = t > tF ? 16 * Math.exp(-(t - tF) * 9) * Math.sin((t - tF) * 46) : 0;
    cam = {s: 1, fx: 540, fy: 960, sx: 540, sy: 960 + jolt};
    // insert: the last 34 days of the ruler, big, along the folder's spine
    const ticks = [];
    for (let i = 131; i <= 165; i++) {
      const tx = 870 - (165 - i) * 22;
      const last = i === 165;
      const hh = i % 5 === 0 ? 92 : 54;
      ticks.push(<line key={i} x1={tx} x2={tx} y1={980} y2={980 - hh - (last ? 30 : 0)} stroke={last ? C.gold : '#DDE6EC'}
        strokeWidth={last ? 8 : i % 5 === 0 ? 5 : 3} />);
    }
    world = (
      <>
        <Folder x={60} y={1040} s={1.1} title={false} pubLabel={false} effLabel={false} />
        <rect x={-40} y={850} width={1160} height={160} rx={8} fill="#132A3F" />
        <line x1={-40} x2={1120} y1={984} y2={984} stroke="#4C657A" strokeWidth={4} />
        {ticks}
        <circle cx={870} cy={890} r={50} fill={C.gold} opacity={0.2} />
        <rect x={864} y={840} width={12} height={160} rx={4} fill={C.gold} />
        <g transform={`translate(0 ${-700 * (1 - capK)})`}>
          <rect x={846} y={820} width={110} height={200} rx={10} fill={C.gold} />
          <rect x={846} y={820} width={110} height={26} rx={8} fill="#FFE08A" />
        </g>
      </>
    );
    const k = ent(t, tF + 0.05, 0.3);
    text = (
      <>
        <Txt x={140} y={560} text="WHITE HOUSE REVIEW" k={k} />
        <Txt x={140} y={640} text="DONE" color={C.gold} k={k} />
      </>
    );
  } else if (id === 's2-b') {
    const tFaa = at('l2', 'FAA');
    const tDec = at('l2', 'December');
    const rise = mov(t, t0, 0.9);
    cam = {s: 1, fx: 540, fy: 960, sx: 540, sy: 960 + 520 * (1 - rise)};
    const press = tFaa + 0.25;
    const pin = ent(t, t0, press - t0);
    const bump = t > press ? Math.exp(-(t - press) * 6) * Math.sin((t - press) * 18) : 0;
    const stampDown = t < tDec ? ent(t, tDec - 0.55, 0.5) : 1 - mov(t, tDec + 0.05, 0.5);
    world = (
      <>
        <Folder x={80} y={260} stamp={t >= tDec ? ent(t, tDec, 0.14) : 0} stampBlock={stampDown} />
        <Page cx={lerp(640, 420, pin) + 18 * bump} cy={lerp(1400, 1160, pin) - 22 * bump} w={520} t={t} rot={lerp(-10, -2, pin)}
          lift={0.6 - 0.5 * pin} />
      </>
    );
  } else if (id === 's3-a') {
    const tPub = at('l3', 'published');
    // the page pushes into the slot, hits the clasp and bounces back a hand's width
    const inK = ent(t, t0, tPub - t0);
    const back = mov(t, tPub, 0.45);
    const py = lerp(780, 1010, inK) - 110 * back;
    cam = {s: 1.06, fx: 540, fy: 900, sx: 540, sy: 900, rot: -3};
    world = (
      <>
        <Folder x={80} y={260} stamp={0} strapK={t > tPub ? Math.exp(-(t - tPub) * 8) : 0} />
        <Page cx={lerp(300, 420, inK) - 20 * back} cy={py} w={520} t={t} rot={lerp(6, 0, inK) - 4 * back} lift={0.5 - 0.3 * inK + 0.3 * back} />
      </>
    );
  } else if (id === 's3-b') {
    const tEff = at('l3', 'effect');
    const draw = mov(t, t0 + 0.05, tEff - t0 - 0.05);
    // insert on the IN EFFECT box: world (580,610)-(940,730)
    cam = {s: 2.1, fx: 760, fy: 640, sx: 540, sy: 900 + 20 * mov(t, t0, t1 - t0)};
    world = <Folder x={80} y={260} title={false} effDraw={draw} pubLabel={false} />;
  } else if (id === 's3-c') {
    const tRead = at('l3', 'read');
    const slide = mov(t, t0, tRead - t0);
    const frost = ent(t, tRead - 0.08, 0.35);
    cam = {s: 1, fx: 540, fy: 960, sx: 570, sy: 960};
    const lc = arc([760, 520], [440, 1000], slide, 60);
    const r = 250;
    // the cover's type fades out while the dark overlay comes in, so no text ever sits under it (T5)
    const dim = mov(t, t0, 0.3);
    world = (
      <>
        <Folder x={80} y={260} stamp={0} labelOp={1 - clamp01(dim * 2.5)} />
      </>
    );
    text = (
      <>
        <defs>
          <mask id="v0lensm">
            <rect x={0} y={0} width={W} height={H} fill="#fff" />
            <circle cx={lc[0]} cy={lc[1]} r={r} fill="#000" />
          </mask>
          <clipPath id="v0lensc"><circle cx={lc[0]} cy={lc[1]} r={r} /></clipPath>
        </defs>
        <rect x={0} y={0} width={W} height={H} fill="#030A12" opacity={0.72 * dim} mask="url(#v0lensm)" />
        {/* what the lens shows: the dashed outline magnified, then frosted white, nothing to read */}
        <g clipPath="url(#v0lensc)">
          <g transform={`translate(${lc[0]} ${lc[1]}) scale(1.5) translate(${-(lc[0] - 30)} ${-lc[1]})`}>
            <Folder x={80} y={260} stamp={0} title={false} pubLabel={false} effLabel={false} />
          </g>
          <rect x={lc[0] - r} y={lc[1] - r} width={2 * r} height={2 * r} fill="#F2F7FA" opacity={0.88 * frost} />
          <circle cx={lc[0] - 70} cy={lc[1] - 80} r={90} fill="#ffffff" opacity={0.35 * frost} filter="url(#v0frost)" />
        </g>
        <circle cx={lc[0]} cy={lc[1]} r={r} fill="none" stroke="#C8D3DA" strokeWidth={18} />
        <circle cx={lc[0]} cy={lc[1]} r={r + 9} fill="none" stroke="#5E6E7A" strokeWidth={4} />
        <rect x={lc[0] + r * 0.62} y={lc[1] + r * 0.62} width={60} height={300} rx={22} fill="#2B2F35"
          transform={`rotate(-45 ${lc[0] + r * 0.7} ${lc[1] + r * 0.7})`} />
      </>
    );
  } else if (id === 's4-a') {
    const tDr = at('l4', 'draft');
    const swing = mov(t, t0, 1.25);
    const drop = ent(t, tDr - 0.35, 0.35);
    const settle = t > tDr ? Math.exp(-(t - tDr) * 7) * Math.sin((t - tDr) * 22) : 0;
    const c = arc([1450, 960], [540, 960], swing, -90);
    cam = {s: 1, fx: c[0], fy: c[1], sx: 540, sy: 960};
    // the page is carried with the camera, then dropped into its hole
    const hold: [number, number] = [c[0] + 0, c[1] - 60];
    const fit: [number, number] = [540, 660 + AKH(740) / 2];
    const p = t < tDr - 0.35 ? hold : [lerp(hold[0], fit[0], drop), lerp(hold[1], fit[1], drop)];
    world = (
      <>
        <Folder x={1180} y={260} title={false} pubLabel={false} effLabel={false} />
        <Draft x={100} y={280} w={880} h={1900} hole={[170, 660, 740]} head={ent(t, t0 + 1.0, 0.35)} />
        <Page cx={p[0]} cy={p[1] + 4 * settle} w={740 * lerp(1.08, 1, drop)} t={t} lift={lerp(0.7, 0, drop)} rot={lerp(-4, 0, drop)}
          breath={drop >= 1} />
      </>
    );
  } else if (id === 's4-b') {
    const tAff = at('l4', 'affect');
    const tIn = at('l4', 'intrastate');
    const tAv = at('l4', 'aviation');
    const zoom = mov(t, t0, 0.45);
    const push = mov(t, tAv, t1 - tAv + 0.3);
    const beth = RP('BETHEL');
    const mc: [number, number] = [RMX + RMW / 2, RMY + AKH(RMW) / 2];
    const s0 = 740 / RMW;
    // matched from the page in the draft's hole (screen centre 540, 859) to the coastline
    if (t < tAv) {
      cam = {s: lerp(s0, 1, zoom), fx: lerp(mc[0], 540, zoom), fy: lerp(mc[1], 960, zoom), sx: 540, sy: lerp(859, 960, zoom)};
    } else {
      const ss = 1 + 0.12 * push;
      cam = {s: ss, fx: beth[0], fy: beth[1], sx: beth[0], sy: beth[1]};
    }
    const spread = ent(t, tAff - 0.1, 1.0);
    const anc = RP('ANCHORAGE');
    const dests = ['BETHEL', 'NOME', 'KOTZEBUE'];
    world = (
      <>
        <Folder x={590} y={1500} s={0.5} rot={-2} title={false} pubLabel={false} effLabel={false} />
        <Land x={RMX} y={RMY} w={RMW} />
        <g clipPath="url(#v0akclip4)">
          <path d={AK_GEO_PATH} transform={akTf(RMX, RMY, RMW)} fill="none" stroke="url(#v0hatch)" strokeWidth={720 * spread}
            opacity={0.55} />
        </g>
        <defs><clipPath id="v0akclip4"><path d={AK_GEO_PATH} transform={akTf(RMX, RMY, RMW)} /></clipPath></defs>
        <path d={AK_GEO_PATH} transform={akTf(RMX, RMY, RMW)} fill="none" stroke={C.gold} strokeWidth={6} vectorEffect="non-scaling-stroke" />
        {dests.map((d, i) => {
          const k = mov(t, tIn - 0.1 + 0.12 * i, 0.6);
          return (
            <path key={d} d={qd(anc, RP(d), d === 'BETHEL' ? -0.16 : 0.16)} fill="none" stroke={C.cyan} strokeWidth={7} strokeLinecap="round" pathLength={1}
              strokeDasharray={`${k} 1`} />
          );
        })}
        <Pin p={anc} k={1} color={C.ink} />
        <Pin p={RP('BETHEL')} k={ent(t, tAv - 0.1, 0.3)} />
        <Pin p={RP('NOME')} k={ent(t, tAv - 0.05, 0.3)} />
        <Pin p={RP('KOTZEBUE')} k={ent(t, tAv, 0.3)} />
      </>
    );
    const sa = toS(cam, anc), sb = toS(cam, RP('BETHEL')), sn = toS(cam, RP('NOME'));
    const kp = ent(t, tAv - 0.1, 0.3);
    const ks = ent(t, tIn + 0.27, 0.32);
    text = (
      <>
        <Txt x={sa[0] - 20} y={sa[1] - 34} anchor="end" text="ANCHORAGE" />
        <Txt x={sb[0] - 26} y={sb[1] + 20} anchor="end" text="BETHEL" k={kp} color={C.cyan} />
        <Txt x={sn[0] - 26} y={sn[1] + 18} anchor="end" text="NOME" k={kp} color={C.cyan} />
        <Txt x={140} y={380} text="STARTS AND ENDS" k={ks} />
        <Txt x={140} y={452} text="IN ALASKA" k={ks} color={C.gold} />
      </>
    );
  } else if (id === 's5-a') {
    const tAsk = at('l5', 'asked');
    const back = mov(t, t0, 0.9);
    cam = {s: lerp(1.15, 1, back), fx: 540, fy: 960, sx: 540, sy: 960};
    const pinK = ent(t, tAsk - 0.3, 0.3);
    const cp = arc([700, 300], [540, 1000], pinK, 60);
    world = (
      <>
        <Land x={40} y={800} w={1000} />
        <Page cx={540} cy={800 + AKH(1000) / 2} w={1000} t={t} />
        {/* the clear national sheet, running off the right edge */}
        <rect x={-30} y={600} width={1300} height={980} rx={14} fill="#CFE6EE" opacity={0.1} />
        <Grid x={-30} y={600} w={1300} h={980} step={64} color="#BFE3EE" sw={2} op={0.4} />
        <rect x={-30} y={600} width={1300} height={980} rx={14} fill="none" stroke="#BFE3EE" strokeWidth={4} opacity={0.8} />
        <text x={200} y={690} fontFamily={SANS} fontWeight={700} fontSize={52} fill="#DDF2F8" style={{fontStretch: '75%'}}
          letterSpacing={2}>NATIONAL RULE</text>
        <g transform={`translate(${cp[0]} ${cp[1]}) rotate(${lerp(-8, -1.5, pinK)})`} opacity={pinK > 0 ? 1 : 0}>
          <rect x={-320} y={-62} width={640} height={124} rx={8} fill="#02070D" opacity={0.5} filter="url(#v0soft)" />
          <rect x={-330} y={-70} width={660} height={124} rx={8} fill={C.paper} />
          <text x={0} y={12} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={56} fill={C.paperInk}
            style={{fontStretch: '75%'}} letterSpacing={1}>SAME RULE IN ALASKA?</text>
          <circle cx={0} cy={-70} r={14 + 10 * (1 - pinK)} fill={C.gold} stroke={C.desk} strokeWidth={4} />
        </g>
      </>
    );
  } else if (id === 's5-b') {
    const tDiff = at('l5', 'differently');
    const tIns = at('l5', 'inside');
    const re = mov(t, tDiff - 0.1, 0.8);
    const up = t < tDiff - 0.1 ? 0 : t < 25.9 ? ent(t, tDiff - 0.1, 0.4) : 1 - mov(t, 25.9, 0.8);
    const push = mov(t, t0, t1 - t0);
    cam = {s: 1 + 0.08 * push, fx: 560, fy: 1000, sx: 540, sy: 1000};
    const MX5 = -280, MY5 = 640, MW5 = 1500;
    const lf = mov(t, t1 - 0.68, 0.68 - 1 / FPS);
    const pEnd: [number, number] = [(680 - cam.sx) / cam.s + cam.fx, (1440 - cam.sy) / cam.s + cam.fy];
    const xf = clamp01(lf * 4);
    const pg = arc([MX5 + MW5 / 2, MY5 + AKH(MW5) / 2], pEnd, lf, 90);
    const step = lerp(60, 104, re);
    world = (
      <>
        <defs>
          <clipPath id="v0ak5"><path d={AK_GEO_PATH} transform={akTf(MX5, MY5, MW5)} /></clipPath>
          <mask id="v0ak5out">
            <rect x={-500} y={-500} width={2200} height={3000} fill="#fff" />
            <path d={AK_GEO_PATH} transform={akTf(MX5, MY5, MW5)} fill="#000" />
          </mask>
        </defs>
        <Land x={MX5} y={MY5} w={MW5} />
        <Page cx={MX5 + MW5 / 2} cy={MY5 + AKH(MW5) / 2} w={MW5} t={t} breath={false} op={0.75 * (1 - xf)} />
        <rect x={-200} y={200} width={1500} height={1900} fill="#CFE6EE" opacity={0.08} mask="url(#v0ak5out)" />
        <g mask="url(#v0ak5out)"><Grid x={-220} y={200} w={1500} h={1900} step={60} color="#BFE3EE" op={0.45} /></g>
        {/* Alaska's piece of the sheet lifts, re-spaces to its own gold grid, and settles back */}
        <g transform={`translate(${-14 * up} ${-34 * up})`}>
          <path d={AK_GEO_PATH} transform={akTf(MX5 + 16 * up, MY5 + 30 * up, MW5)} fill="#02070D" opacity={0.45 * up} filter="url(#v0soft)" />
          <g clipPath="url(#v0ak5)">
            <rect x={-300} y={600} width={1600} height={900} fill="#CFE6EE" opacity={0.1} />
            <Grid x={-300 + ((t * 0) % 1)} y={600} w={1600} h={900} step={step} color={re > 0.5 ? C.gold : '#BFE3EE'} sw={lerp(2, 4, re)}
              op={lerp(0.45, 0.9, re)} />
          </g>
          <path d={AK_GEO_PATH} transform={akTf(MX5, MY5, MW5)} fill="none" stroke={C.gold} strokeWidth={6} vectorEffect="non-scaling-stroke" />
        </g>
        {/* the gold page lifts off the map and is carried, on an arc, to the spot s6-a holds it (screen 680, 1440, 380 wide) */}
        {lf > 0 && (
          <Page cx={pg[0]} cy={pg[1]} w={lerp(MW5, 380 / cam.s, lf)} t={t} breath={false} op={lerp(0.75, 1, lf) * xf}
            rot={0} lift={0.25 * lf} />
        )}
      </>
    );
    const k = ent(t, tIns - 0.12, 0.32);
    text = (
      <>
        <Txt x={140} y={400} size={64} text="ALASKA'S" k={k} color={C.gold} />
        <Txt x={140} y={480} size={64} text="OWN VERSION?" k={k} />
      </>
    );
  } else if (id === 's6-a' || id === 's6-b' || id === 's6-c') {
    const tGr = at('l6', 'grants');
    const tDate = at('l6', 'date');
    const tGov = at('l6', 'governments');
    const tTr = at('l6', 'Tribal');
    const tAp = at('l6', 'apply');
    const tFeb = at('l6', 'February');
    const tTw = at('l6', 'twenty', 1);
    const gold = ent(t, tDate - 0.1, 0.3);
    // a tear-off calendar flipping blank leaves from "date" until it lands on "February"
    const flip = t >= tDate && t < tFeb ? ((t - tDate) * 3.2) % 1 : 0;
    const Calendar: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
      <g transform={`translate(${x} ${y}) scale(${s})`}>
        <rect x={0} y={0} width={150} height={170} rx={10} fill={C.paper} />
        <rect x={0} y={0} width={150} height={40} rx={10} fill={C.paperInk} />
        <circle cx={40} cy={20} r={7} fill={C.paper} />
        <circle cx={110} cy={20} r={7} fill={C.paper} />
        {flip > 0 && (
          <rect x={0} y={40} width={150} height={130 * (1 - flip)} fill="#DCE3E8" stroke="#9AA7B0" strokeWidth={2}
            transform={`translate(0 ${-40 * flip})`} />
        )}
      </g>
    );
    if (id === 's6-a') {
      const k = ent(t, tGr - 0.12, 0.32);
      cam = {s: 1, fx: 540, fy: 960, sx: 540, sy: 960, rot: 0};
      const tilt = ent(t, tDate - 0.1, 0.4);
      world = (
        <>
          <Folder x={80} y={760} rot={1} stamp={0} />
          <g transform="translate(0 64)">
          <Paper x={110} y={260} w={860} h={720} rot={-1.2}>
            <text x={170} y={360} fontFamily={SANS} fontWeight={700} fontSize={56} fill={C.paperInk} style={{fontStretch: '75%'}}
              letterSpacing={1} opacity={k} transform={`translate(0 ${(1 - k) * 24})`}>USDOT DRONE GRANTS</text>
            <rect x={170} y={410} width={740} height={260} rx={10} fill={C.gold} opacity={gold} />
            <rect x={170} y={410} width={740} height={260} rx={10} fill="none" stroke={C.paperInk} strokeWidth={4} />
            {t >= tDate - 0.1 && <Calendar x={210} y={455} s={1} />}
            {[0, 1, 2].map((i) => (
              <g key={i}>
                <rect x={170} y={730 + i * 76} width={44} height={44} rx={6} fill="none" stroke={C.paperInk} strokeWidth={4} />
                <rect x={236} y={744 + i * 76} width={[360, 560, 640][i]} height={16} rx={5} fill={C.bar} opacity={0.75} />
              </g>
            ))}
          </Paper>
          </g>
          <Page cx={680} cy={1440} w={380} t={t} rot={lerp(0, -14, tilt)} lift={0.25 + 0.3 * tilt} />
        </>
      );
    } else if (id === 's6-b') {
      cam = {s: 1, fx: 540, fy: 960, sx: 540, sy: 1030 - 40 * mov(t, t0, t1 - t0)};
      const c1 = ent(t, tGov - 0.1, 0.25);
      const c2 = ent(t, tTr - 0.1, 0.25);
      const Row: React.FC<{y: number; text: string; check: number}> = ({y, text: s, check}) => (
        <g>
          <rect x={130} y={y - 46} width={54} height={54} rx={8} fill="none" stroke={C.paperInk} strokeWidth={5} />
          {check > 0 && (
            <path d={`M${140} ${y - 20} L${154} ${y - 4} L${178} ${y - 38}`} fill="none" stroke={C.goldDeep} strokeWidth={9}
              strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={`${check} 1`} />
          )}
          <text x={208} y={y} fontFamily={SANS} fontWeight={700} fontSize={56} fill={C.paperInk} style={{fontStretch: '62%'}}
            letterSpacing={0}>{s}</text>
        </g>
      );
      world = (
        <>
          <Paper x={60} y={200} w={980} h={1900} rot={-0.6}>
            <rect x={130} y={300} width={760} height={150} rx={10} fill={C.gold} />
            <rect x={130} y={300} width={760} height={150} rx={10} fill="none" stroke={C.paperInk} strokeWidth={4} />
            <Row y={640} text="GOVERNMENTS ONLY" check={c1} />
            <Row y={800} text="TRIBAL GOVERNMENTS ELIGIBLE" check={c2} />
            <Row y={960} text="UP TO 50 PERCENT UNLESS WAIVED" check={0} />
            <Bars x={130} y={1120} w={760} n={26} seed={5} />
          </Paper>
        </>
      );
    } else {
      // payoff hold: the solid gold due box, the closed ruler, the sealed rule with PUBLISHED still dashed.
      // Then the loop: in the last 0.6 s the grant card slides off the top, the rule shrinks back to its corner,
      // the page settles back on the map, the draft slides in, and the ruler rewinds to frame 0's open count,
      // so the last frame is frame 0 (s1-a at t = 0).
      const back = mov(t, tTw - 0.13, t1 - (tTw - 0.13));
      const L = mov(t, t1 - 0.62, 0.62 - 1 / FPS);
      cam = {s: lerp(lerp(1.03, 1, back), 1, L), fx: 540, fy: lerp(760, 1100, L), sx: lerp(540, 510, L), sy: lerp(820, 1100, L)};
      const land = ent(t, tFeb - 0.1, 0.3);
      const turn = ent(t, tAp - 0.1, 0.45);
      const ky = ent(t, tTw - 0.25, 0.32);
      const pc = arc([410, 1080 + AKH(520) / 2], [548, 1092], L, 70);
      world = (
        <>
          <Land x={40} y={820} w={1000} op={L} />
          <Draft x={40} y={1440 + 700 * (1 - L)} w={470} h={900} rot={3} hole={[90, 1560 + 700 * (1 - L), 360]} />
          <Folder x={lerp(80, 570, L)} y={lerp(460, 1420, L)} s={lerp(1, 0.5, L)} rot={lerp(0, -2, L)} stamp={0}
            labelOp={1 - clamp01(L * 3)} />
          <Page cx={pc[0]} cy={pc[1]} w={lerp(520, 940, L)} t={t} breath={L < 0.5} rot={lerp(lerp(8, -6, turn), -4.5, L)}
            lift={lerp(0.35 * (1 - turn) + 0.15, 0, L)} curl={0.05 * L} />
          <g transform={`translate(0 ${-760 * L * L})`}>
            <Paper x={100} y={292} w={880} h={366} rot={-0.6}>
              <rect x={140} y={316} width={800} height={170} rx={10} fill={C.gold} />
              <rect x={140} y={316} width={800} height={170} rx={10} fill="none" stroke={C.paperInk} strokeWidth={4} />
              {t < tFeb && <Calendar x={170} y={324} s={0.9} />}
              <g opacity={land} transform={`translate(0 ${(1 - land) * -40})`}>
                <text x={540} y={442} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={110} fill={C.paperInk}
                  style={{fontStretch: '62%'}} letterSpacing={1}>FEBRUARY 19TH</text>
              </g>
              <text x={540} y={590} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={56} fill={C.paperInk}
                style={{fontStretch: '75%'}} letterSpacing={1} opacity={ky} transform={`translate(0 ${(1 - ky) * 24})`}>2027, 5 P.M. EASTERN</text>
            </Paper>
          </g>
        </>
      );
      text = (
        <>
          <Ruler x0={140} x1={900} y={lerp(820 - 80 * lerp(1.03, 1, back), 680, L)}
            scan={lerp(1, 0.34, L)} lit={1 - L} cap={1 - L} />
          {L > 0 && (
            <text x={130} y={540} fontFamily={SERIF} fontSize={300} fill={C.ink} letterSpacing={-4} opacity={L}>165</text>
          )}
        </>
      );
    }
  }

  return (
    <>
      <FontStyles />
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
        <Defs />
        <g transform={camTf(cam)}>
          <Desk />
          {world}
        </g>
        <rect x={0} y={0} width={W} height={H} fill="url(#v0lamp)" />
        {text}
        <Snow t={t} />
        <Chip />
      </svg>
    </>
  );
};

export default V0Rule;

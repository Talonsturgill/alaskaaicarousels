import React from 'react';
import {EASE, clamp01, resolveAt, sec} from '../core';
import type {FilmData} from '../core';

export const C = {
  night: '#121a2c', night2: '#1b2640', wall: '#1f2b47', table: '#7a5233', tableTop: '#8d6140',
  tableEdge: '#5a3a22', wire: '#c9b48a', bulb: '#ffd36b', glow: '#ffbf3c', dark: '#3a3f4c',
  red: '#e5483b', teal: '#47c9bd', violet: '#9b84f0', paper: '#f1e9d8', ink: '#1d2230',
  green: '#6fd08c', skin: '#e0b48f', skin2: '#c98f68', shirt: '#2f6f8f', hair: '#3a2a20',
};
export const SANS = 'DejaVu Sans, Arial, Helvetica, sans-serif';
export const MONO = 'DejaVu Sans Mono, Menlo, monospace';

export const wf = (film: FilmData, line: string, word: string, occurrence?: number) =>
  resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing);
export const landK = (f: number, at: number, d = 0.35) => EASE.standard(clamp01((f - at) / sec(d)));
export const fromK = (f: number, at: number, d = 0.25) => EASE.decel(clamp01((f - at) / sec(d)));
export const outK = (f: number, at: number, d = 0.3) => 1 - EASE.accel(clamp01((f - at) / sec(d)));
export const pulse = (f: number, seed: number, period = 1.6) => 0.5 + 0.5 * Math.sin((f / 30) * (2 * Math.PI / period) + seed * 1.7);

// the long thin model grid on the table: a chain of buses with a few short spurs (illustrative)
export const CHAIN: [number, number][] = [
  [150, 760], [225, 742], [300, 728], [375, 716], [450, 706], [525, 700], [600, 698],
  [675, 702], [750, 712], [825, 726], [900, 744], [960, 766]];
export const SPURS: [number, number, number][] = [[2, 285, 650], [5, 540, 625], [8, 760, 640], [10, 915, 670]];

export const Bulb: React.FC<{x: number; y: number; on: number; red?: number; f: number; seed: number; r?: number}> = ({x, y, on, red = 0, f, seed, r = 15}) => {
  const p = pulse(f, seed);
  const halo = on * (0.35 + 0.35 * p);
  return (
    <g>
      <circle cx={x} cy={y} r={r * 3.2} fill={C.glow} opacity={halo * 0.45} />
      <circle cx={x} cy={y} r={r * 1.9} fill={C.glow} opacity={halo * 0.5} />
      {red > 0 ? <circle cx={x} cy={y} r={r * 2.6} fill={C.red} opacity={red * (0.4 + 0.3 * p)} /> : null}
      <circle cx={x} cy={y} r={r} fill={on > 0.05 ? C.bulb : C.dark} stroke="#2a2016" strokeWidth={3} opacity={1} />
      <circle cx={x} cy={y} r={r} fill={C.dark} opacity={1 - on} />
    </g>
  );
};

// flowing current along a wire (live motion)
export const Wire: React.FC<{x1: number; y1: number; x2: number; y2: number; f: number; on?: number; w?: number; color?: string}> = ({x1, y1, x2, y2, f, on = 1, w = 7, color}) => (
  <g>
    <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color || C.wire} strokeWidth={w} strokeLinecap="round" opacity={0.55 + 0.45 * on} />
    {on > 0.05 ? <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={C.bulb} strokeWidth={w * 0.6} strokeDasharray="10 26" strokeDashoffset={-f * 3} strokeLinecap="round" opacity={on * 0.9} /> : null}
  </g>
);

// a power block: half solar panel, half small wind turbine (the new generation the planner sets down)
export const Tile: React.FC<{x: number; y: number; s?: number; f: number; spin?: number}> = ({x, y, s = 1, f, spin = 1}) => {
  const a = (f * 9 * spin) % 360;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <rect x={-46} y={-30} width={92} height={44} rx={6} fill="#26344f" stroke="#e8edf5" strokeWidth={3} />
      <rect x={-40} y={-24} width={38} height={32} fill="#3d78b8" />
      <line x1={-21} y1={-24} x2={-21} y2={8} stroke="#9cc3ea" strokeWidth={2} />
      <line x1={-40} y1={-8} x2={-2} y2={-8} stroke="#9cc3ea" strokeWidth={2} />
      <line x1={22} y1={8} x2={22} y2={-46} stroke="#e8edf5" strokeWidth={4} />
      <g transform={`translate(22 -46) rotate(${a})`}>
        {[0, 120, 240].map((r) => <line key={r} x1={0} y1={0} x2={0} y2={-30} stroke="#e8edf5" strokeWidth={5} strokeLinecap="round" transform={`rotate(${r})`} />)}
      </g>
      <circle cx={22} cy={-46} r={5} fill="#e8edf5" />
    </g>
  );
};

// the planner: a person in a cardigan with glasses. armR/armL are shoulder and elbow angles in degrees
export const Planner: React.FC<{x: number; y: number; s?: number; f: number; armR?: [number, number]; armL?: [number, number];
  lean?: number; look?: number; held?: React.ReactNode; mouth?: number; brow?: number; hideR?: boolean}> = ({x, y, s = 1, f, armR = [20, 30], armL = [-20, -30], lean = 0, look = 0, held, mouth = 0, brow = 0, hideR = false}) => {
  const breathe = Math.sin(f / 30 * 2.2) * 3;
  const blink = (Math.floor(f / 30 * 10) % 37) === 0 ? 0.15 : 1;
  const arm = (side: number, [sh, el]: [number, number], hand?: React.ReactNode) => {
    const L1 = 92, L2 = 86;
    const a1 = (sh * Math.PI) / 180, a2 = ((sh + el) * Math.PI) / 180;
    const sx = side * 58, sy = -150;
    const ex = sx + Math.sin(a1) * L1, ey = sy + Math.cos(a1) * L1;
    const hx = ex + Math.sin(a2) * L2, hy = ey + Math.cos(a2) * L2;
    return (
      <g>
        <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} stroke="#7d4b3a" strokeWidth={34} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={hx} cy={hy} r={19} fill={C.skin} />
        {hand ? <g transform={`translate(${hx} ${hy - 26})`}>{hand}</g> : null}
      </g>
    );
  };
  return (
    <g transform={`translate(${x} ${y}) scale(${s}) rotate(${lean})`}>
      <path d="M-70 -170 Q-80 40 -64 60 L64 60 Q80 40 70 -170 Q0 -200 -70 -170 Z" fill="#7d4b3a" />
      <path d="M-22 -176 L0 -120 L22 -176 Z" fill="#e9e2d0" />
      <rect x={-14} y={-214 + breathe * 0.3} width={28} height={40} fill={C.skin2} />
      <g transform={`translate(${look * 8} ${breathe * 0.5})`}>
        <ellipse cx={0} cy={-262} rx={56} ry={62} fill={C.skin} />
        <path d="M-58 -270 Q-56 -335 0 -332 Q58 -335 58 -272 Q40 -300 0 -298 Q-40 -300 -58 -270 Z" fill={C.hair} />
        <g transform={`translate(${look * 6} 0)`}>
          <circle cx={-21} cy={-262} r={15} fill="none" stroke="#222" strokeWidth={4} />
          <circle cx={21} cy={-262} r={15} fill="none" stroke="#222" strokeWidth={4} />
          <line x1={-6} y1={-262} x2={6} y2={-262} stroke="#222" strokeWidth={4} />
          <ellipse cx={-21} cy={-262} rx={5} ry={5 * blink} fill="#222" />
          <ellipse cx={21} cy={-262} rx={5} ry={5 * blink} fill="#222" />
          <line x1={-34} y1={-286 - brow} x2={-10} y2={-288 - brow * 0.4} stroke={C.hair} strokeWidth={5} strokeLinecap="round" />
          <line x1={10} y1={-288 - brow * 0.4} x2={34} y2={-286 - brow} stroke={C.hair} strokeWidth={5} strokeLinecap="round" />
          <path d={`M-16 -228 Q0 ${-228 + 6 + mouth * 10} 16 -228`} stroke="#6b3b2b" strokeWidth={4} fill="none" strokeLinecap="round" />
        </g>
      </g>
      {arm(-1, armL)}
      {hideR ? null : arm(1, armR, held)}
    </g>
  );
};

// the machine learning model drawn as a working character: a box head with one reading lens
export const Model: React.FC<{x: number; y: number; s?: number; f: number; color?: string; plate: string;
  armR?: [number, number]; armL?: [number, number]; lens?: number; heldR?: React.ReactNode; heldL?: React.ReactNode; tilt?: number; shrug?: number}> = ({x, y, s = 1, f, color = C.teal, plate, armR = [20, 30], armL = [-20, -30], lens = 0, heldR, heldL, tilt = 0, shrug = 0}) => {
  const hum = Math.sin(f / 30 * 3.1) * 3;
  const scan = Math.sin(f / 30 * 4.0) * 10;
  const sh = -shrug * 22;
  const arm = (side: number, [a, e]: [number, number], hand?: React.ReactNode) => {
    const L1 = 90, L2 = 84;
    const a1 = (a * Math.PI) / 180, a2 = ((a + e) * Math.PI) / 180;
    const sx = side * 92, sy = -140 + sh;
    const ex = sx + Math.sin(a1) * L1, ey = sy + Math.cos(a1) * L1;
    const hx = ex + Math.sin(a2) * L2, hy = ey + Math.cos(a2) * L2;
    return (
      <g>
        <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} stroke="#5e6b80" strokeWidth={22} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={hx} cy={hy} r={17} fill="#c9d2df" />
        {hand ? <g transform={`translate(${hx} ${hy - 20})`}>{hand}</g> : null}
      </g>
    );
  };
  return (
    <g transform={`translate(${x} ${y + hum * 0.4}) scale(${s})`}>
      <rect x={-100} y={-160} width={200} height={220} rx={26} fill="#3b475c" stroke={color} strokeWidth={4} />
      <rect x={-86} y={-110} width={172} height={84} rx={8} fill={color} opacity={0.92} />
      <text x={0} y={-74} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={900} fill={C.ink}>{plate.split(' ')[0]}</text>
      <text x={0} y={-38} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={900} fill={C.ink}>{plate.split(' ').slice(1).join(' ')}</text>
      <g transform={`translate(0 ${sh}) rotate(${tilt} 0 -240)`}>
        <rect x={-10} y={-186} width={20} height={30} fill="#5e6b80" />
        <rect x={-74} y={-310} width={148} height={128} rx={30} fill="#4a5872" stroke={color} strokeWidth={4} />
        <circle cx={0} cy={-246} r={40} fill="#101624" stroke={color} strokeWidth={6} />
        <circle cx={scan * 0.8} cy={-246} r={14 + lens * 8} fill={color} opacity={0.95} />
        <circle cx={scan * 0.8 - 5} cy={-251} r={4} fill="#fff" opacity={0.8} />
        <line x1={0} y1={-310} x2={0} y2={-338} stroke="#5e6b80" strokeWidth={6} />
        <circle cx={0} cy={-344} r={10} fill={color} opacity={0.5 + 0.5 * pulse(f, 3, 0.9)} />
      </g>
      {arm(-1, armL, heldL)}
      {arm(1, armR, heldR)}
    </g>
  );
};

export const Card: React.FC<{text: string; w?: number; color?: string; fs?: number}> = ({text, w = 300, color = C.paper, fs = 52}) => (
  <g>
    <rect x={-w / 2} y={-76} width={w} height={84} rx={8} fill={color} stroke="#2a2016" strokeWidth={3} />
    <text x={0} y={-20} textAnchor="middle" fontFamily={SANS} fontSize={fs} fontWeight={800} fill={C.ink}>{text}</text>
  </g>
);

export const Room: React.FC<{f: number; tint?: string}> = ({f, tint = C.wall}) => (
  <g>
    <rect x={0} y={0} width={1080} height={1920} fill={C.night} />
    <rect x={0} y={0} width={1080} height={900} fill={tint} />
    <circle cx={540} cy={120} r={420 + 10 * Math.sin(f / 30 * 1.3)} fill="#2b3a5e" opacity={0.35} />
  </g>
);

export const TableTop: React.FC<{y?: number}> = ({y = 600}) => (
  <g>
    <path d={`M-40 ${y} L1120 ${y} L1120 1920 L-40 1920 Z`} fill={C.table} />
    <path d={`M-40 ${y} L1120 ${y} L1120 ${y + 18} L-40 ${y + 18} Z`} fill={C.tableTop} />
    {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M-40 ${y + 90 + i * 140} Q540 ${y + 60 + i * 140} 1120 ${y + 100 + i * 140}`} stroke={C.tableEdge} strokeWidth={3} fill="none" opacity={0.35} />)}
  </g>
);

export const Label: React.FC<{x: number; y: number; text: string; k: number; fs?: number; color?: string; bg?: string; anchor?: 'start' | 'middle'; w?: number}> = ({x, y, text, k, fs = 52, color = C.paper, bg = 'rgba(14,20,34,0.82)', anchor = 'start', w}) => {
  if (k <= 0) return null;
  const width = w || text.length * fs * 0.74 + 40;
  const bx = anchor === 'middle' ? x - width / 2 : x - 20;
  return (
    <g opacity={k} transform={`translate(0 ${(1 - k) * 14})`}>
      <rect x={bx} y={y - fs - 14} width={width} height={fs + 34} rx={8} fill={bg} />
      <text x={anchor === 'middle' ? x : x} y={y} textAnchor={anchor} fontFamily={SANS} fontSize={fs} fontWeight={800} fill={color}>{text}</text>
    </g>
  );
};

const V1Kit: React.FC = () => null;
export default V1Kit;

export const Tag: React.FC = () => (
  <g>
    <rect x={548} y={252} width={352} height={64} rx={8} fill="rgba(10,14,24,0.78)" />
    <text x={724} y={302} textAnchor="middle" fontFamily={MONO} fontSize={48} fontWeight={700} fill="#f2b84b">ILLUSTRATION</text>
  </g>
);

// two-bone arm solver in the kit's angle convention (0 = straight down, positive toward +x), degrees.
// Returns [shoulder, elbow] so that the hand lands on (dx, dy) from the shoulder. bend picks the elbow side.
export const ik = (dx: number, dy: number, L1: number, L2: number, bend = 1): [number, number] => {
  const D = Math.max(1, Math.min(L1 + L2 - 1, Math.hypot(dx, dy)));
  const phi = Math.atan2(dx, dy);
  const al = Math.acos(Math.max(-1, Math.min(1, (L1 * L1 + D * D - L2 * L2) / (2 * L1 * D))));
  const a1 = phi + bend * al;
  const ex = Math.sin(a1) * L1, ey = Math.cos(a1) * L1;
  const sc = D / Math.hypot(dx, dy || 1e-6);
  const a2 = Math.atan2(dx * sc - ex, dy * sc - ey);
  return [(a1 * 180) / Math.PI, ((a2 - a1) * 180) / Math.PI];
};

// a jointed sleeve arm from a visible shoulder point: upper arm, elbow, tapered forearm, cuff and a hand
// with a thumb and fingers. All in screen units. sleeve and cuff colours set whose arm it is.
export const Arm: React.FC<{sx: number; sy: number; ex: number; ey: number; hx: number; hy: number; w?: number;
  sleeve?: string; cuff?: string; skin?: string; grip?: number}> = ({sx, sy, ex, ey, hx, hy, w = 60, sleeve = '#7d4b3a', cuff = '#e9e2d0', skin = C.skin, grip = 0}) => {
  const ang = Math.atan2(hy - ey, hx - ex);
  const deg = (ang * 180) / Math.PI;
  const fl = Math.hypot(hx - ex, hy - ey);
  const cx = ex + Math.cos(ang) * (fl - w * 0.55), cy = ey + Math.sin(ang) * (fl - w * 0.55);
  const nx = -Math.sin(ang), ny = Math.cos(ang);
  const poly = (ax: number, ay: number, aw: number, bx: number, by: number, bw: number) => {
    const a = Math.atan2(by - ay, bx - ax); const px = -Math.sin(a), py = Math.cos(a);
    return `M${ax + px * aw / 2} ${ay + py * aw / 2} L${bx + px * bw / 2} ${by + py * bw / 2} L${bx - px * bw / 2} ${by - py * bw / 2} L${ax - px * aw / 2} ${ay - py * aw / 2} Z`;
  };
  return (
    <g>
      <path d={poly(sx, sy, w * 1.15, ex, ey, w)} fill={sleeve} />
      <circle cx={ex} cy={ey} r={w / 2} fill={sleeve} />
      <path d={poly(ex, ey, w, cx, cy, w * 0.82)} fill={sleeve} />
      <path d={`M${ex + nx * w * 0.3} ${ey + ny * w * 0.3} L${cx + nx * w * 0.2} ${cy + ny * w * 0.2}`} stroke="rgba(0,0,0,0.18)" strokeWidth={4} />
      <path d={poly(cx, cy, w * 0.86, cx + Math.cos(ang) * w * 0.22, cy + Math.sin(ang) * w * 0.22, w * 0.86)} fill={cuff} />
      <g transform={`translate(${hx} ${hy}) rotate(${deg})`}>
        <rect x={-w * 0.36} y={-w * 0.17} width={w * 0.3} height={w * 0.34} fill={skin} />
        <ellipse cx={0} cy={0} rx={w * 0.42} ry={w * 0.36} fill={skin} />
        {[-0.24, -0.08, 0.08, 0.24].map((o, i) => (
          <rect key={i} x={w * 0.22} y={w * o - w * 0.07} width={w * (0.36 - 0.18 * grip) * (i === 0 || i === 3 ? 0.85 : 1)} height={w * 0.14} rx={w * 0.07} fill={skin} stroke="rgba(120,70,50,0.35)" strokeWidth={1.5} />
        ))}
        <rect x={-w * 0.05} y={-w * 0.42} width={w * 0.34} height={w * 0.15} rx={w * 0.07} fill={skin} stroke="rgba(120,70,50,0.35)" strokeWidth={1.5} transform={`rotate(25 ${-w * 0.05} ${-w * 0.42})`} />
      </g>
    </g>
  );
};

// a small house at the end of a spur: its windows are lit while it has power (the people a blackout reaches)
export const House: React.FC<{x: number; y: number; s?: number; on: number}> = ({x, y, s = 1, on}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-26 0 L-26 -30 L0 -52 L26 -30 L26 0 Z" fill="#4b5470" stroke="#2a2016" strokeWidth={3} />
    <path d="M-32 -28 L0 -56 L32 -28" stroke="#2a2016" strokeWidth={5} fill="none" strokeLinecap="round" />
    <rect x={-17} y={-26} width={13} height={12} fill={on > 0.05 ? C.bulb : '#20242e'} opacity={0.35 + 0.65 * on} />
    <rect x={4} y={-26} width={13} height={12} fill={on > 0.05 ? C.bulb : '#20242e'} opacity={0.35 + 0.65 * on} />
    <rect x={-6} y={-12} width={12} height={12} fill="#2a2016" />
    {on > 0.05 ? <circle cx={0} cy={-20} r={34} fill={C.glow} opacity={0.18 * on} /> : null}
  </g>
);

export const armPts = (sx: number, sy: number, tx: number, ty: number, L1: number, L2: number, bend = 1) => {
  const [a, e] = ik(tx - sx, ty - sy, L1, L2, bend);
  const a1 = (a * Math.PI) / 180, a2 = ((a + e) * Math.PI) / 180;
  const ex = sx + Math.sin(a1) * L1, ey = sy + Math.cos(a1) * L1;
  return {sx, sy, ex, ey, hx: ex + Math.sin(a2) * L2, hy: ey + Math.cos(a2) * L2};
};

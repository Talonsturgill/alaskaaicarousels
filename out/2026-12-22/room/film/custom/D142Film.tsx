import React from 'react';
import {EASE, H, W, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';

// Deck Reel No.142, December 22nd: Hilcorp ice road seal survey rule. Round 1 rebuild.
// One sun (low southwest), snow and shadow blue. Gold ONLY on the 50 m ring, the 150 m ring and the stake top.
// No map anywhere. Survey passes are plain bands of light. Every time is read from the voice, never typed.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const C = {
  snow: '#EEF3F6', lit: '#FAFCFD', road: '#C4D3D9', sb: '#8FA9C4', deep: '#5D7891', ink: '#15212D',
  steel: '#4A5E70', mach: '#3A4652', seal: '#6B6660', sealRing: '#A8A49C', gold: '#FFC72C',
  horizon: '#F4F1E8', sun: '#FFF4E0', parka: '#23395B', glove: '#1E2833', skin: '#C99A7E',
  fur: '#D8CFC2', grey: '#C9D1D8', greyD: '#9AA6B0', beanie: '#C0392B', pale: '#DDEFF5',
};

const FPS = 30;
const ramp = (t: number, a: number, b: number) => clamp01((t - a) / (b - a));
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const rnd = (i: number, s = 1) => {
  const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const ss = (k: number) => {
  const c = clamp01(k);
  return c * c * (3 - 2 * c);
};
const pulse = (t: number, a: number, len: number) => Math.sin(Math.PI * ramp(t, a, a + len));

// ---------- word times, read from the locked voice ----------
let TIM: any = null;
const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const wt = (line: string, word: string, occ = 1): number => {
  const L = TIM && TIM.lines ? TIM.lines.find((l: any) => l.line_id === line) : null;
  if (!L) return 0;
  let n = 0;
  for (const w of L.words) {
    if (norm(w.w) === norm(word)) {
      n++;
      if (n === occ) return w.s;
    }
  }
  return L.start_s;
};
const times = () => ({
  drones: wt('l1', 'drones'), fly: wt('l1', 'fly'), sixty: wt('l1', 'sixty'), one1: wt('l1', 'one'),
  meters1: wt('l1', 'meters'), hilcorp: wt('l1', "Hilcorp's"), avoid: wt('l1', 'avoid'), seals: wt('l1', 'seals'),
  operator: wt('l2', 'operator'), flies: wt('l2', 'flies'), observer: wt('l2', 'observer'), watches: wt('l2', 'watches'),
  feed: wt('l2', 'feed'), commission: wt('l3', 'Commission'), called: wt('l3', 'called'), every: wt('l3', 'every'),
  three: wt('l3', 'three'), nmfs: wt('l3', 'NMFS'), kept: wt('l3', 'kept'), weekly: wt('l3', 'weekly'), turned: wt('l3', 'turned'),
  sniffing: wt('l3', 'sniffing'), dogs: wt('l3', 'dogs'), spots: wt('l4', 'spots'), n50: wt('l4', '50'),
  meters4: wt('l4', 'meters'), away: wt('l4', 'away'), rerouted: wt('l5', 'rerouted'), around: wt('l5', 'around'),
  lair: wt('l5', 'lair'), one5: wt('l5', 'one'), fifty: wt('l5', 'fifty'), meters5: wt('l5', 'meters'),
});
type TT = ReturnType<typeof times>;
type SP = {t: number; T: TT; s0: number; s1: number};

// ---------- shared drawing ----------

// label plate: ink on white, always kept inside x 120 to 900 and y 240 to 1248
const Label: React.FC<{x: number; y: number; text: string; t: number; t0: number; size?: number; anchor?: 'start' | 'middle' | 'end'}> = ({x, y, text, t, t0, size = 54, anchor = 'middle'}) => {
  const k = EASE.decel(ramp(t, t0, t0 + 0.2));
  if (k <= 0) return null;
  const w = text.length * size * 0.62 + 40;
  let x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
  x0 = Math.max(120, Math.min(900 - w, x0));
  const top = Math.max(240, Math.min(1248 - size * 1.35, y - size * 0.95));
  return (
    <g opacity={k} transform={`translate(0 ${(1 - k) * 14})`}>
      <rect x={x0} y={top} width={w} height={size * 1.35} rx={10} fill={C.lit} stroke={C.ink} strokeWidth={3} />
      <text x={x0 + w / 2} y={top + size * 0.95} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} fill={C.ink} letterSpacing={2}>
        {text}
      </text>
    </g>
  );
};

const Tag: React.FC = () => (
  <g>
    <rect x={120} y={252} width={12 * 48 * 0.6 + 40} height={66} rx={8} fill="#FFFFFF" stroke={C.ink} strokeWidth={2.5} />
    <text x={140} y={302} fontFamily={MONO} fontWeight={700} fontSize={48} fill={C.ink}>ILLUSTRATION</text>
  </g>
);

// gold ring keylined in ink
const Ring: React.FC<{cx: number; cy: number; r: number; w?: number}> = ({cx, cy, r, w = 9}) =>
  r <= 0.5 ? null : (
    <g>
      <circle cx={cx} cy={cy} r={r} fill={C.gold} opacity={0.1} />
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.ink} strokeWidth={w + 4} />
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.gold} strokeWidth={w} />
    </g>
  );

const Spindrift: React.FC<{t: number; n?: number; x0?: number; y0?: number; w?: number; h?: number; color?: string; op?: number; speed?: number; len?: number}> = ({t, n = 60, x0 = 0, y0 = 0, w = W, h = H, color = C.lit, op = 0.7, speed = 260, len = 70}) => {
  const out = [];
  for (let i = 0; i < n; i++) {
    const sp = speed * (0.6 + rnd(i, 3) * 0.8);
    const x = x0 + ((rnd(i, 1) * (w + 300) + t * sp) % (w + 300)) - 150;
    const y = y0 + ((((rnd(i, 2) * h - t * sp * 0.18) % h) + h) % h);
    const l = len * (0.5 + rnd(i, 4));
    out.push(<line key={i} x1={x} y1={y} x2={x + l} y2={y - l * 0.18} stroke={color} strokeWidth={2 + rnd(i, 5) * 3} strokeLinecap="round" opacity={op * (0.4 + rnd(i, 6) * 0.6)} />);
  }
  return <g>{out}</g>;
};

const CloudShadows: React.FC<{t: number; op?: number}> = ({t, op = 0.12}) => (
  <g opacity={op}>
    {[0, 1, 2].map((i) => {
      const x = ((rnd(i, 9) * 1600 + t * 70) % 1700) - 300;
      const y = 300 + i * 520 + Math.sin(t * 0.4 + i) * 30;
      return <ellipse key={i} cx={x} cy={y} rx={360 + i * 60} ry={190} fill={C.deep} filter="url(#d142soft)" />;
    })}
  </g>
);

const Defs: React.FC = () => (
  <defs>
    <filter id="d142soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40" /></filter>
    <filter id="d142blur3" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3" /></filter>
    <filter id="d142blur8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8" /></filter>
    <linearGradient id="d142sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#D5E2EF" />
      <stop offset="1" stopColor={C.horizon} />
    </linearGradient>
    <linearGradient id="d142ice" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stopColor="#E3EAEF" />
      <stop offset="1" stopColor={C.lit} />
    </linearGradient>
    <radialGradient id="d142sun" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stopColor="#FFFDF6" />
      <stop offset="0.25" stopColor={C.sun} stopOpacity={0.9} />
      <stop offset="1" stopColor={C.sun} stopOpacity={0} />
    </radialGradient>
    <linearGradient id="d142band" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stopColor={C.sb} stopOpacity={0.15} />
      <stop offset="0.5" stopColor={C.sb} stopOpacity={0.6} />
      <stop offset="1" stopColor={C.sb} stopOpacity={0.15} />
    </linearGradient>
  </defs>
);

const Sastrugi: React.FC<{seed?: number; n?: number}> = ({seed = 7, n = 140}) => {
  const out = [];
  for (let i = 0; i < n; i++) {
    const x = rnd(i, seed) * W * 1.4 - 150;
    const y = rnd(i, seed + 1) * H;
    const l = 40 + rnd(i, seed + 2) * 110;
    out.push(<path key={i} d={`M${x} ${y} q ${l / 2} ${-10 - rnd(i, seed + 3) * 8} ${l} ${-l * 0.12}`} stroke="#D6E1E9" strokeWidth={3 + rnd(i, seed + 4) * 4} fill="none" strokeLinecap="round" />);
  }
  return <g>{out}</g>;
};

// the drift's side silhouette, shared by s3d and the start of s5a (same shape, same scale)
const driftPath = (cx: number, base: number, w: number, h: number) => {
  const x0 = cx - w / 2;
  const X = (f: number) => x0 + f * w;
  return `M${X(0)} ${base} C${X(0.13)} ${base - h * 0.35} ${X(0.3)} ${base - h * 0.82} ${X(0.52)} ${base - h * 0.93} C${X(0.7)} ${base - h} ${X(0.86)} ${base - h * 0.88} ${X(0.94)} ${base - h * 0.55} C${X(0.97)} ${base - h * 0.35} ${X(0.99)} ${base - h * 0.12} ${X(1)} ${base} Z`;
};

// ---------- drones ----------

const DroneTop: React.FC<{x: number; y: number; s: number; rot: number; t: number; bank?: number}> = ({x, y, s, rot, t, bank = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s * (1 - Math.abs(bank) * 0.25)} ${s})`}>
    {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b], i) => (
      <g key={i}>
        <line x1={0} y1={0} x2={a * 34} y2={b * 34} stroke={C.mach} strokeWidth={7} />
        <circle cx={a * 34} cy={b * 34} r={22} fill="#9AA8B4" opacity={0.45 + 0.1 * Math.sin(t * 30 + i)} />
        <circle cx={a * 34} cy={b * 34} r={22} fill="none" stroke={C.ink} strokeWidth={1.2} opacity={0.4} />
      </g>
    ))}
    <rect x={-16} y={-20} width={32} height={40} rx={10} fill={C.mach} stroke={C.ink} strokeWidth={2.5} />
    <circle cx={0} cy={-14} r={4} fill="#E85D4A" opacity={0.6 + 0.4 * Math.sin(t * 9)} />
  </g>
);

const DroneSide: React.FC<{x: number; y: number; s: number; roll: number; gimbal: number; t: number}> = ({x, y, s, roll, gimbal, t}) => {
  const b = 0.5 + 0.2 * Math.sin(t * 37);
  return (
    <g transform={`translate(${x} ${y}) rotate(${roll}) scale(${s})`}>
      {[-1, 1].map((d) => (
        <g key={d}>
          <line x1={d * 30} y1={-6} x2={d * 92} y2={-16} stroke={C.mach} strokeWidth={10} strokeLinecap="round" />
          <rect x={d * 92 - 7} y={-30} width={14} height={18} rx={4} fill={C.ink} />
          <ellipse cx={d * 92} cy={-34} rx={66} ry={6} fill="#9AA8B4" opacity={b} />
          <line x1={d * 26} y1={14} x2={d * 44} y2={52} stroke={C.ink} strokeWidth={5} strokeLinecap="round" />
          <line x1={d * 34} y1={52} x2={d * 56} y2={52} stroke={C.ink} strokeWidth={5} strokeLinecap="round" />
        </g>
      ))}
      <path d="M-46 -4 Q-44 -24 -10 -24 L30 -24 Q50 -22 52 -2 Q50 16 30 18 L-30 18 Q-46 16 -46 -4 Z" fill={C.mach} stroke={C.ink} strokeWidth={3} />
      <rect x={-20} y={-18} width={44} height={8} rx={4} fill="#6E7C88" />
      <circle cx={-34} cy={2} r={4} fill="#E85D4A" opacity={0.6 + 0.4 * Math.sin(t * 9)} />
      <g transform={`translate(10 22) rotate(${gimbal})`}>
        <line x1={0} y1={0} x2={0} y2={10} stroke={C.ink} strokeWidth={5} />
        <rect x={-14} y={8} width={30} height={24} rx={7} fill={C.ink} />
        <circle cx={14} cy={20} r={8} fill="#2B4A66" stroke="#9FB6C9" strokeWidth={2} />
      </g>
    </g>
  );
};

// ---------- seals ----------

const SealTop: React.FC<{x: number; y: number; s: number; rot?: number; t: number; scratch?: number; hole?: boolean}> = ({x, y, s, rot = -20, t, scratch = 0, hole = true}) => {
  const br = 1 + 0.03 * Math.sin(t * 2.4);
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {hole && <ellipse cx={-46} cy={22} rx={20} ry={14} fill="#1F3A52" stroke={C.lit} strokeWidth={4} />}
      <g transform={`rotate(${rot}) scale(1 ${br})`}>
        <ellipse cx={8} cy={-6} rx={34} ry={15} fill={C.deep} opacity={0.3} />
        <path d="M-30 0 Q-28 -16 0 -16 Q26 -15 34 -4 Q38 2 34 8 Q26 16 0 16 Q-28 16 -30 0 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
        <path d="M34 -4 L46 -10 L44 0 L46 10 L34 8 Z" fill={C.seal} stroke={C.ink} strokeWidth={1.5} />
        <circle cx={-30} cy={0} r={11} fill={C.seal} stroke={C.ink} strokeWidth={2} />
        {[[-6, -6], [6, 4], [16, -5], [-12, 6], [22, 5]].map(([a, b], i) => (
          <circle key={i} cx={a} cy={b} r={3.2} fill="none" stroke={C.sealRing} strokeWidth={1.6} />
        ))}
        <path d={`M-14 14 l ${-6 + scratch * 8} ${10 - scratch * 6}`} stroke={C.seal} strokeWidth={6} strokeLinecap="round" />
      </g>
    </g>
  );
};

const SealSide: React.FC<{x: number; y: number; s: number; t: number}> = ({x, y, s, t}) => {
  const sc = Math.sin(t * 14) * 0.5 + 0.5;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={-6} cy={14} rx={56} ry={7} fill={C.deep} opacity={0.35} />
      <path d="M-58 8 Q-50 -12 -20 -14 Q10 -16 26 -4 Q34 4 30 12 L-52 14 Q-62 13 -58 8 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
      <path d="M26 -4 Q34 -12 40 -6 Q42 0 34 4 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
      <circle cx={36} cy={-4} r={1.8} fill={C.ink} />
      <path d={`M-4 6 q ${-4} ${-10 - sc * 8} ${-14 + sc * 4} ${-14 - sc * 6}`} stroke={C.seal} strokeWidth={6} strokeLinecap="round" fill="none" />
      <path d="M-58 8 L-70 2 L-68 12 Z" fill={C.seal} stroke={C.ink} strokeWidth={1.5} />
    </g>
  );
};

// ---------- vehicles ----------

const PickupTop: React.FC<{x: number; y: number; s: number; rot: number}> = ({x, y, s, rot}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-22 + 9} y={-48 + 9} width={44} height={96} rx={10} fill={C.deep} opacity={0.4} filter="url(#d142blur3)" />
    <rect x={-22} y={-48} width={44} height={96} rx={10} fill="#F7F9FA" stroke={C.ink} strokeWidth={2.5} />
    <rect x={-18} y={-30} width={36} height={22} rx={5} fill="#2B4A66" />
    <rect x={-17} y={6} width={34} height={38} rx={3} fill="#8E9AA5" stroke={C.ink} strokeWidth={1.5} />
  </g>
);

const PickupSide: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={0} y={60} width={460} height={130} rx={18} fill="#F7F9FA" stroke={C.ink} strokeWidth={4} />
    <path d="M150 60 L190 0 L330 0 L360 60 Z" fill="#F7F9FA" stroke={C.ink} strokeWidth={4} />
    <path d="M200 12 L320 12 L340 58 L178 58 Z" fill="#2B4A66" />
    <circle cx={100} cy={196} r={44} fill={C.ink} />
    <circle cx={380} cy={196} r={44} fill={C.ink} />
    <ellipse cx={240} cy={244} rx={260} ry={14} fill={C.deep} opacity={0.3} />
  </g>
);

// road grader, plan view, heading up at rot 0; 140 units long (true 8.5 m). blade 0 down, 1 lifted. Ink and steel only.
const GraderTop: React.FC<{x: number; y: number; s: number; rot: number; blade: number}> = ({x, y, s, rot, blade}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-16 + 10} y={-70 + 10} width={32} height={140} rx={6} fill={C.deep} opacity={0.4} filter="url(#d142blur3)" />
    {[-60, 34, 54].map((wy, i) => (
      <g key={i}>
        <rect x={-24} y={wy - 8} width={10} height={17} rx={3} fill={C.ink} />
        <rect x={14} y={wy - 8} width={10} height={17} rx={3} fill={C.ink} />
      </g>
    ))}
    <rect x={-4} y={-66} width={8} height={70} fill={C.mach} stroke={C.ink} strokeWidth={1.5} />
    <rect x={-14} y={-70} width={28} height={10} rx={3} fill={C.mach} stroke={C.ink} strokeWidth={1.5} />
    <g transform={`translate(0 ${-14 + blade * 3}) rotate(-24)`} opacity={1 - blade * 0.25}>
      <rect x={-34} y={-4} width={68} height={9} rx={2} fill="#2A323B" stroke={C.ink} strokeWidth={1.5} />
    </g>
    <rect x={-15} y={6} width={30} height={30} rx={4} fill="#5A6773" stroke={C.ink} strokeWidth={2} />
    <rect x={-11} y={10} width={22} height={18} rx={3} fill="#2B4A66" />
    <rect x={-16} y={38} width={32} height={30} rx={4} fill={C.mach} stroke={C.ink} strokeWidth={2} />
  </g>
);

// side view grader, facing right, 8.5 m long at s px per meter; turn 0..1 foreshortens it as it swings
const GraderSide: React.FC<{x: number; y: number; s: number; turn: number; blade: number}> = ({x, y, s, turn, blade}) => (
  <g transform={`translate(${x} ${y}) scale(${(s / 10) * (1 - 0.35 * turn)} ${s / 10})`}>
    <ellipse cx={0} cy={2} rx={46} ry={4} fill={C.deep} opacity={0.35} />
    <rect x={-42} y={-22} width={84} height={8} fill={C.mach} stroke={C.ink} strokeWidth={1.5} />
    <rect x={-42} y={-34} width={20} height={20} rx={2} fill="#5A6773" stroke={C.ink} strokeWidth={1.5} />
    <rect x={-40} y={-31} width={14} height={9} fill="#2B4A66" />
    <rect x={-22} y={-26} width={14} height={12} fill={C.mach} stroke={C.ink} strokeWidth={1.5} />
    <g transform={`translate(4 ${-8 - blade * 4}) rotate(${-10 + turn * 20})`}>
      <rect x={-12} y={-3} width={24} height={6} fill="#2A323B" stroke={C.ink} strokeWidth={1.2} />
    </g>
    {[-34, -18, 36].map((wx, i) => <circle key={i} cx={wx} cy={-5} r={6} fill={C.ink} />)}
  </g>
);

// ---------- people ----------

const Operator: React.FC<{x: number; y: number; s: number; t: number; thumb: number; look: number}> = ({x, y, s, t, thumb, look}) => {
  const breath = Math.sin(t * 2.2) * 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <rect x={-120} y={700} width={100} height={900} fill="#1A2430" />
      <rect x={20} y={700} width={100} height={900} fill="#1A2430" />
      <path d={`M-215 760 Q-200 420 -170 300 Q-150 140 -90 90 Q0 50 90 90 Q150 140 170 300 Q200 420 215 760 Q0 790 -215 760 Z`} fill={C.parka} stroke={C.ink} strokeWidth={4} />
      <path d="M0 80 L0 770" stroke="#1A2C47" strokeWidth={5} />
      <path d="M-210 730 Q0 760 210 730" stroke={C.fur} strokeWidth={10} fill="none" opacity={0.6} />
      <rect x={-130} y={250} width={260} height={14} fill="#B8C4CE" opacity={0.75} />
      <g transform={`translate(0 ${20 + breath}) rotate(${lerp(14, -16, look)})`}>
        <ellipse cx={0} cy={-10} rx={92} ry={104} fill={C.parka} stroke={C.ink} strokeWidth={4} />
        <ellipse cx={8} cy={-6} rx={70} ry={82} fill={C.fur} stroke="#B9AE9F" strokeWidth={3} />
        {[...Array(16)].map((_, i) => {
          const a = (i / 16) * Math.PI * 2;
          return <line key={i} x1={8 + Math.cos(a) * 62} y1={-6 + Math.sin(a) * 74} x2={8 + Math.cos(a) * 76} y2={-6 + Math.sin(a) * 88} stroke="#C7BBAA" strokeWidth={5} strokeLinecap="round" />;
        })}
        <ellipse cx={14} cy={4} rx={48} ry={58} fill={C.skin} />
        <path d="M-30 -16 Q14 -40 60 -16 L58 12 Q14 24 -30 12 Z" fill="#20303F" stroke={C.ink} strokeWidth={3} />
        <path d="M-18 -12 Q10 -28 46 -12" stroke="#BFD3EA" strokeWidth={5} fill="none" opacity={0.8} />
        <path d="M-22 32 Q14 56 54 32 L52 54 Q14 70 -20 54 Z" fill="#2A3B52" />
      </g>
      <path d="M-140 200 Q-150 300 -60 330" stroke={C.parka} strokeWidth={70} fill="none" strokeLinecap="round" />
      <path d="M140 200 Q150 300 60 330" stroke={C.parka} strokeWidth={70} fill="none" strokeLinecap="round" />
      <g transform="translate(0 330)">
        <line x1={-70} y1={-30} x2={-96} y2={-120} stroke={C.ink} strokeWidth={6} />
        <line x1={70} y1={-30} x2={96} y2={-120} stroke={C.ink} strokeWidth={6} />
        <rect x={-110} y={-36} width={220} height={78} rx={30} fill="#2A323B" stroke={C.ink} strokeWidth={4} />
        <rect x={-46} y={-26} width={92} height={46} rx={6} fill="#5E7A93" />
        <circle cx={-76} cy={4} r={14} fill="#11161C" />
        <circle cx={76} cy={4} r={14} fill="#11161C" />
        <circle cx={-76 + thumb * 10} cy={4 - thumb * 7} r={8} fill="#7A8794" />
        <circle cx={76 - thumb * 10} cy={4 - thumb * 7} r={8} fill="#7A8794" />
        <ellipse cx={-92} cy={14} rx={44} ry={34} fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <ellipse cx={92} cy={14} rx={44} ry={34} fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <ellipse cx={-70 + thumb * 10} cy={-6 - thumb * 7} rx={14} ry={20} fill={C.glove} stroke={C.ink} strokeWidth={3} transform={`rotate(${20 + thumb * 20} ${-70 + thumb * 10} ${-6 - thumb * 7})`} />
        <ellipse cx={70 - thumb * 10} cy={-6 - thumb * 7} rx={14} ry={20} fill={C.glove} stroke={C.ink} strokeWidth={3} transform={`rotate(${-20 - thumb * 20} ${70 - thumb * 10} ${-6 - thumb * 7})`} />
      </g>
    </g>
  );
};

// the observer's head: red beanie, pale grey parka collar with no fur ruff
const ObserverHead: React.FC<{x: number; y: number; rot: number; s?: number}> = ({x, y, rot, s = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M-70 70 Q-80 150 -20 170 L40 170 Q30 120 20 80 Z" fill="#B88B70" />
    <ellipse cx={0} cy={40} rx={92} ry={110} fill={C.skin} />
    <path d="M-92 30 Q-118 120 -60 150" stroke="#4B3A30" strokeWidth={24} fill="none" strokeLinecap="round" />
    <path d="M-98 20 Q-104 -120 0 -124 Q100 -122 98 0 L98 14 L-98 14 Z" fill={C.beanie} stroke={C.ink} strokeWidth={4} />
    <rect x={-102} y={-6} width={204} height={34} rx={10} fill="#A93226" stroke={C.ink} strokeWidth={3} />
    {[-70, -40, -10, 20, 50, 80].map((xx, i) => <line key={i} x1={xx} y1={-2} x2={xx} y2={24} stroke="#8E2A20" strokeWidth={4} />)}
    <path d="M40 70 Q60 64 78 72" stroke={C.ink} strokeWidth={6} fill="none" strokeLinecap="round" />
    <path d="M84 84 Q102 112 80 120" stroke="#8C6650" strokeWidth={5} fill="none" />
    <path d="M44 148 Q70 146 84 136" stroke="#8C6650" strokeWidth={5} fill="none" />
  </g>
);

const Glove: React.FC<{x: number; y: number; rot: number; s?: number}> = ({x, y, rot, s = 1}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-13} y={0} width={26} height={70} rx={13} fill={C.glove} stroke={C.ink} strokeWidth={3} />
    <path d="M-50 56 Q-60 170 0 200 Q66 192 58 64 Z" fill={C.glove} stroke={C.ink} strokeWidth={3} />
  </g>
);

// overhead ice picture as the drone camera sees it (no boxes, tags or overlays)
const FeedPicture: React.FC<{w: number; h: number; t: number; seal: boolean; sealX?: number; sealY?: number; sealS?: number}> = ({w, h, t, seal, sealX = 0.88, sealY = 0.4, sealS = 0.5}) => {
  const drift = (t * 18) % 40;
  return (
    <g>
      <rect x={0} y={0} width={w} height={h} fill={C.snow} />
      {[...Array(14)].map((_, i) => (
        <path key={i} d={`M${rnd(i, 21) * w} ${(rnd(i, 22) * h + drift * 2) % h} q 20 -6 44 -4`} stroke="#D6E1E9" strokeWidth={3} fill="none" />
      ))}
      <rect x={w * 0.34} y={0} width={w * 0.26} height={h} fill={C.road} />
      <line x1={w * 0.34} y1={0} x2={w * 0.34} y2={h} stroke={C.sb} strokeWidth={4} />
      <line x1={w * 0.6} y1={0} x2={w * 0.6} y2={h} stroke={C.lit} strokeWidth={5} />
      {[0.42, 0.52].map((f, i) => (
        <line key={i} x1={w * f} y1={0} x2={w * f} y2={h} stroke="#AEC0C9" strokeWidth={3} strokeDasharray="18 10" strokeDashoffset={-drift} />
      ))}
      {seal && <SealTop x={w * sealX} y={h * sealY} s={sealS} t={t} />}
    </g>
  );
};

// ---------- the ring plan world (meters, screen axes: x right, y down) ----------

const SEAL = {x: 42, y: -130};
const LAIR = {x: 40, y: 130};
const R50EDGE = SEAL.y - Math.sqrt(50 * 50 - SEAL.x * SEAL.x); // where the old road enters the 50 m ring
const STOPY = R50EDGE - 2 - 4.25; // grader center when it brakes: its blade one blade width outside the ring
// r1b (C10, C11): the new route branches 32 m north of the stop point, so the grader and the road keep well clear of the seal's 50 m ring
const BRANCHY = STOPY - 32;
// r1b (C11): the 150 m ring is measured to the road's inner edge plus a bare ice strip, not the centerline
const LAIR_CLEAR = 175;
const bump = (y: number) => ss((y - BRANCHY) / 60) * ss((480 - y) / 130);
const routeX = (y: number, A: number) => -A * bump(y);
const minDist = (A: number) => {
  let m = 1e9;
  for (let y = BRANCHY; y <= 700; y += 0.5) {
    const d = Math.hypot(routeX(y, A) - LAIR.x, y - LAIR.y);
    if (d < m) m = d;
  }
  return m;
};
const ROUTE_A = (() => {
  let lo = 0, hi = 400;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (minDist(mid) < LAIR_CLEAR) lo = mid;
    else hi = mid;
  }
  return (lo + hi) / 2;
})();
const routeD = (y0: number, y1: number, P: (x: number, y: number) => [number, number], dx = 0) => {
  let d = '';
  const n = 140;
  for (let i = 0; i <= n; i++) {
    const y = lerp(y0, y1, i / n);
    const [a, b] = P(routeX(y, ROUTE_A) + dx, y);
    d += `${i ? 'L' : 'M'}${a.toFixed(1)} ${b.toFixed(1)} `;
  }
  return d;
};
// world anchored sastrugi
const WSAS = [...Array(260)].map((_, i) => ({x: -500 + rnd(i, 51) * 1000, y: -700 + rnd(i, 52) * 1500, l: 10 + rnd(i, 53) * 22, b: rnd(i, 54)}));

type WorldOpts = {
  t: number; k: number; fx: number; fy: number; cx: number; cy: number; th: number;
  r50: number; r150: number; rerouted: boolean; routeTo: number; oldDash: number; stake: boolean;
  grader: null | {x: number; y: number; rot: number; blade: number; turn: number; moving: number};
  hollow: number; pickup?: null | {x: number; y: number}; scratch?: number; sealS?: number; noDrift?: boolean;
};

const RingWorld: React.FC<WorldOpts> = (o) => {
  const {t, k, fx, fy, cx, cy, th} = o;
  const sn = Math.sin(th), cs = Math.cos(th);
  const ox = cx - fx * k, oy = cy - fy * k;
  const P = (x: number, y: number): [number, number] => [ox + x * k, oy + y * k];
  const Pp = (x: number, y: number): [number, number] => [ox + x * k, cy + (oy + y * k - cy) * sn];
  const planA = ramp(th, 0.55, 1.0);
  const roadW = Math.max(26, 18 * k);
  const horizon = cy - (380 * k * sn) / Math.max(0.01, cs);
  const [sx, sy] = P(SEAL.x, SEAL.y);
  const [lx, ly] = P(LAIR.x, LAIR.y);
  const rx = 47 * k, ry = 0.6 * rx;
  const sealS = o.sealS || Math.max(0.5, Math.min(1.3, k * 0.22));
  const top = -4000, bot = 4000;
  const [rx0] = P(0, 0);
  const g = o.grader;
  return (
    <g>
      {horizon > -10 && (
        <g>
          <rect x={0} y={0} width={W} height={Math.max(0, horizon)} fill="url(#d142sky)" />
          <circle cx={120} cy={horizon - 20} r={240} fill="url(#d142sun)" />
          <path d={`M0 ${horizon} L0 ${horizon - 12} L200 ${horizon - 20} L420 ${horizon - 8} L700 ${horizon - 18} L1080 ${horizon - 10} L1080 ${horizon} Z`} fill="#CAD7E1" />
        </g>
      )}
      <g transform={`translate(0 ${cy}) scale(1 ${sn}) translate(0 ${-cy})`}>
        {WSAS.map((s, i) => {
          const [a, b] = P(s.x, s.y);
          if (a < -300 || a > W + 100 || (b - cy) * sn + cy < horizon) return null;
          const l = s.l * k;
          return <path key={i} d={`M${a} ${b} q ${l / 2} ${-0.4 * k - s.b * 0.4 * k} ${l} ${-l * 0.12}`} stroke="#D6E1E9" strokeWidth={Math.min(8, 1 + 0.6 * k)} fill="none" strokeLinecap="round" />;
        })}
        {/* drift around the lair, long blue shadow to the northeast (final: only in shots whose plan names it) */}
        {!o.noDrift && <ellipse cx={lx + rx * 0.35} cy={ly - ry * 0.45} rx={rx * 1.12} ry={ry * 1.05} fill={C.sb} opacity={0.4} filter="url(#d142blur3)" />}
        {!o.noDrift && <ellipse cx={lx} cy={ly} rx={rx} ry={ry} fill={C.lit} stroke="#C9D6E0" strokeWidth={Math.max(2, k * 0.6)} />}
        {!o.noDrift && <path d={`M${lx - rx * 0.6} ${ly + ry * 0.1} q ${rx * 0.6} ${-ry * 0.5} ${rx * 1.2} ${-ry * 0.1}`} stroke="#D3DEE6" strokeWidth={Math.max(2, k * 0.5)} fill="none" />}
        {!o.noDrift && o.hollow > 0 && <ellipse cx={lx + rx * 0.05} cy={ly + ry * 0.05} rx={rx * 0.42} ry={ry * 0.42} fill="none" stroke={C.steel} strokeWidth={Math.max(2.5, k * 0.6)} strokeDasharray={`${Math.max(6, k * 2.5)} ${Math.max(5, k * 2)}`} opacity={o.hollow} />}
        <g opacity={Math.max(planA, ramp(th, 0.3, 0.6))}>
        {/* road north of the stop point, always built */}
        <rect x={rx0 - roadW / 2} y={P(0, top)[1]} width={roadW} height={P(0, STOPY)[1] - P(0, top)[1] + 1} fill={C.road} />
        {/* old straight line south of the stop point */}
        {o.oldDash < 1 && <rect x={rx0 - roadW / 2} y={P(0, STOPY)[1]} width={roadW} height={P(0, 480)[1] - P(0, STOPY)[1]} fill={C.road} opacity={1 - o.oldDash} />}
        {o.oldDash > 0 && <line x1={rx0} y1={P(0, STOPY)[1]} x2={rx0} y2={P(0, 480)[1]} stroke={C.road} strokeWidth={roadW * 0.6} strokeDasharray={`${roadW * 0.7} ${roadW * 0.6}`} opacity={o.oldDash * 0.8} />}
        <rect x={rx0 - roadW / 2} y={P(0, 480)[1]} width={roadW} height={P(0, bot)[1] - P(0, 480)[1]} fill={C.road} />
        <line x1={rx0 - roadW / 2} y1={P(0, top)[1]} x2={rx0 - roadW / 2} y2={P(0, STOPY)[1]} stroke={C.sb} strokeWidth={3} />
        <line x1={rx0 - roadW / 2} y1={P(0, 480)[1]} x2={rx0 - roadW / 2} y2={P(0, bot)[1]} stroke={C.sb} strokeWidth={3} />
        {/* new route as it is laid */}
        {o.rerouted && o.routeTo > BRANCHY + 1 && (
          <g>
            <path d={routeD(BRANCHY, o.routeTo, P)} stroke={C.road} strokeWidth={roadW} fill="none" strokeLinecap="round" />
            <path d={routeD(BRANCHY, o.routeTo, P, -roadW / 2 / k)} stroke={C.sb} strokeWidth={3} fill="none" opacity={0.8} />
          </g>
        )}
        </g>
        <Ring cx={sx} cy={sy} r={o.r50 * k} w={Math.max(6, k * 1.6)} />
        <Ring cx={lx} cy={ly} r={o.r150 * k} w={Math.max(6, k * 1.6)} />
        <g opacity={planA}>
          <SealTop x={sx} y={sy} s={sealS} t={t} scratch={o.scratch || 0} />
          {g && (() => {
            const [gx, gy] = P(g.x, g.y);
            return (
              <g>
                {g.moving > 0.05 && [0, 1, 2, 3].map((i) => (
                  <circle key={i} cx={gx + (rnd(i + Math.floor(t * 10), 61) - 0.5) * 2 * k} cy={gy - (5 + i * 2.2) * k * Math.cos((g.rot * Math.PI) / 180)} r={(1.2 + i * 0.5) * k} fill={C.lit} opacity={g.moving * (0.8 - i * 0.18)} />
                ))}
                <GraderTop x={gx} y={gy} s={(8.5 * k) / 140} rot={g.rot} blade={g.blade} />
              </g>
            );
          })()}
          {o.pickup && (() => {
            const [px, py] = P(o.pickup.x, o.pickup.y);
            return <PickupTop x={px} y={py} s={0.6} rot={180} />;
          })()}
        </g>
      </g>
      {/* billboards for the low angles, far to near */}
      {planA < 1 && (
        <g opacity={1 - planA}>
          {th < 0.6 && <path d={`M${rx0 - 6} ${horizon} L${rx0 + 6} ${horizon} L${rx0 + roadW * 1.5} ${H} L${rx0 - roadW * 1.5} ${H} Z`} fill={C.road} opacity={1 - ramp(th, 0.3, 0.6)} />}
          {g && (() => {
            const [gx, gy] = Pp(g.x, g.y);
            return <GraderSide x={gx} y={gy} s={k} turn={g.turn} blade={g.blade} />;
          })()}
          {(() => {
            const [a, b] = Pp(SEAL.x, SEAL.y);
            return <SealSide x={a} y={b} s={0.95} t={t} />;
          })()}
          {!o.noDrift && (() => {
            const [a, b] = Pp(LAIR.x, LAIR.y);
            const base = b + ry * sn;
            const w = rx * 2, h = 0.22 * w * cs;
            return (
              <g>
                <path d={driftPath(a, base, w, h)} fill={C.lit} stroke="#C2D1DC" strokeWidth={4} />
                <path d={`M${a - w * 0.3} ${base - h * 0.3} C${a - w * 0.1} ${base - h * 0.6} ${a + w * 0.2} ${base - h * 0.66} ${a + w * 0.45} ${base - h * 0.4}`} stroke="#D6E1E9" strokeWidth={4} fill="none" />
              </g>
            );
          })()}
        </g>
      )}
      {o.stake && (() => {
        const [a, b] = Pp(LAIR.x, LAIR.y);
        const w = rx * 2, h = 0.22 * w * cs * (1 - planA);
        const base = b + ry * sn * (1 - planA) - h * 0.93;
        const L = 80 * cs;
        const sq = Math.max(10, Math.min(16, k * 2));
        return (
          <g>
            {L > 1 && <line x1={a} y1={base} x2={a} y2={base - L} stroke="#8A7A62" strokeWidth={6} />}
            {L > 1 && <line x1={a} y1={base} x2={a} y2={base - L} stroke={C.ink} strokeWidth={1.5} opacity={0.5} />}
            <rect x={a - sq / 2} y={base - L - sq / 2} width={sq} height={sq} fill={C.gold} stroke={C.ink} strokeWidth={2.5} />
          </g>
        );
      })()}
    </g>
  );
};

// final framing shared by s5b and the loop to frame 0
const PAY = {k: 1.42, fx: 40, fy: 40, cx: 540, cy: 636};

// ---------- shots ----------

const S1a: React.FC<SP> = ({t, T}) => {
  const tilt = EASE.standard(ramp(t, T.fly, T.fly + 0.5));
  const th = lerp(1.16, 0.98, tilt);
  const fy = lerp(-110, -130, ramp(t, 0, 1.5));
  const scratch = 0.5 + 0.5 * Math.sin(t * 14);
  const roadX = PAY.cx + (0 - 25) * 3.0;
  const bank = EASE.standard(ramp(t, T.drones - 0.35, T.drones)) * (1 - 0.7 * EASE.standard(ramp(t, T.drones + 0.1, T.drones + 0.5)));
  const dx = lerp(roadX + 110, roadX, EASE.inOut(ramp(t, 0, T.drones)));
  const dy = lerp(900, 790, ramp(t, 0, 1.5)) - 40 * tilt;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <RingWorld t={t} k={3.0} fx={25} fy={fy} cx={540} cy={640} th={th} r50={0} r150={0} rerouted={false} routeTo={STOPY} oldDash={0} stake={false} grader={null} hollow={0} pickup={{x: 0, y: lerp(-212, -220, ramp(t, 0, 1.5))}} scratch={scratch} sealS={1.05} noDrift />
      <CloudShadows t={t} op={0.08} />
      <Spindrift t={t} n={40} color={C.lit} op={0.85} speed={260} len={70} />
      <DroneTop x={dx} y={dy} s={1.5 + 0.15 * tilt} rot={-18 * bank} t={t} bank={bank} />
    </g>
  );
};

const S1b: React.FC<SP> = ({t, T, s0}) => {
  const lt = t - s0;
  const camY = -30 * EASE.standard(ramp(t, s0, T.meters1));
  const y60 = 900, y120 = 430;
  // final: the 60 M plate lights on 'sixty'; the drone crosses the band floor 0.38 s later (whoosh there), before 120 M
  const tCross = Math.max(T.sixty, s0) + 0.38;
  const u1 = ramp(t, s0, tCross);
  const below = 0.5 * u1 + 0.5 * u1 * u1;
  const above = EASE.decel(ramp(t, tCross, T.meters1));
  const rise = t < tCross ? 0.2 * below : 0.2 + 0.8 * above;
  const dy = (t < tCross ? lerp(975, 900, below) : lerp(900, 640, above)) + Math.sin(t * 2.6) * 8 * ramp(t, T.meters1, T.meters1 + 0.3);
  const l60 = ramp(t, T.sixty, T.sixty + 0.15);
  const l120 = ramp(t, T.one1, T.one1 + 0.15);
  return (
    <g>
      <g transform={`translate(0 ${-camY})`}>
        <rect x={0} y={-100} width={W} height={H + 200} fill="url(#d142sky)" />
        {[0, 1, 2, 3].map((i) => {
          const x = ((((rnd(i, 31) * 1400 - t * (40 + i * 18)) % 1500) + 1500) % 1500) - 200;
          return <ellipse key={i} cx={x} cy={300 + i * 280} rx={200 + i * 30} ry={34} fill="#FFFFFF" opacity={0.55} />;
        })}
        <Spindrift t={t} n={26} color="#FFFFFF" op={0.5} speed={340} len={90} />
        <rect x={0} y={y120} width={W} height={y60 - y120} fill={C.sb} opacity={0.28} />
        <line x1={0} y1={y120} x2={W} y2={y120} stroke={C.steel} strokeWidth={3} strokeDasharray="22 14" strokeDashoffset={lt * 60} />
        <line x1={0} y1={y60} x2={W} y2={y60} stroke={C.steel} strokeWidth={3} strokeDasharray="22 14" strokeDashoffset={lt * 60} />
        {/* ruler: starts at 60 M with a break mark below, no zero tick, no surface */}
        <line x1={880} y1={y120 - 60} x2={880} y2={y60 + 26} stroke={C.steel} strokeWidth={6} />
        <line x1={862} y1={y60 + 46} x2={898} y2={y60 + 34} stroke={C.steel} strokeWidth={5} />
        <line x1={862} y1={y60 + 60} x2={898} y2={y60 + 48} stroke={C.steel} strokeWidth={5} />
        {[y120, y60].map((y, i) => <line key={i} x1={852} y1={y} x2={900} y2={y} stroke={C.ink} strokeWidth={6} />)}
        <circle cx={880} cy={y60} r={10 + 6 * l60} fill={l60 > 0 ? C.ink : C.steel} opacity={0.3 + 0.7 * l60} />
        <circle cx={880} cy={y120} r={10 + 6 * l120} fill={l120 > 0 ? C.ink : C.steel} opacity={0.3 + 0.7 * l120} />
        <Label x={835} y={y60 + 34} text="60 M" t={t} t0={T.sixty} size={96} anchor="end" />
        <Label x={835} y={y120 + 34} text="120 M" t={t} t0={T.one1} size={96} anchor="end" />
        <DroneSide x={360} y={dy} s={1.7} roll={lerp(-10, 0, rise) + Math.sin(t * 3) * 2} gimbal={20} t={t} />
      </g>
    </g>
  );
};

const S1c: React.FC<SP> = ({t, T, s0}) => {
  const tilt = EASE.standard(ramp(t, s0, s0 + 0.8));
  const panY = lerp(360, 0, tilt);
  const py = lerp(1000, 640, EASE.inOut(ramp(t, s0, s0 + 1.5)));
  const roll = EASE.decel(ramp(t, T.hilcorp - 0.1, T.hilcorp + 0.2));
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <g transform={`translate(0 ${panY})`}>
        <Sastrugi seed={3} n={120} />
        <rect x={360} y={-600} width={250} height={H + 800} fill={C.road} />
        <line x1={360} y1={-600} x2={360} y2={H + 400} stroke={C.sb} strokeWidth={8} />
        <line x1={610} y1={-600} x2={610} y2={H + 400} stroke={C.lit} strokeWidth={10} />
        {[440, 530].map((x, i) => <line key={i} x1={x} y1={-600} x2={x} y2={H + 400} stroke="#A9BCC6" strokeWidth={5} strokeDasharray="40 18" />)}
        <SealTop x={820} y={400} s={1.5} t={t} scratch={0.5 + 0.5 * Math.sin(t * 9)} />
        <PickupTop x={485} y={py - 20 * roll} s={1.2} rot={0} />
      </g>
      <DroneTop x={760} y={lerp(560, 120, tilt)} s={2.6} rot={4} t={t} />
      <CloudShadows t={t} />
      <Spindrift t={t} n={40} color={C.lit} op={0.85} speed={300} len={80} />
    </g>
  );
};

// low at ice height, close on the seal; the pickup rolls past behind in soft focus
const S1d: React.FC<SP> = ({t, T, s0, s1}) => {
  const push = EASE.standard(ramp(t, s0, s1));
  const z = lerp(1, 1.08, push);
  const lift = EASE.standard(ramp(t, T.avoid, T.avoid + 0.25));
  const turn = EASE.standard(ramp(t, T.seals, T.seals + 0.2));
  const HZ = 600;
  const pkx = lerp(260, 900, ramp(t, s0, s1));
  const br = Math.sin(t * 2.4) * 3;
  return (
    <g transform={`translate(540 820) scale(${z}) translate(-540 -820)`}>
      <rect x={-100} y={-100} width={W + 200} height={HZ + 100} fill="url(#d142sky)" />
      <circle cx={140} cy={HZ - 40} r={260} fill="url(#d142sun)" />
      <rect x={-100} y={HZ} width={W + 200} height={H} fill="url(#d142ice)" />
      <rect x={-100} y={HZ + 10} width={W + 200} height={26} fill={C.road} filter="url(#d142blur8)" />
      <g filter="url(#d142blur8)" opacity={0.85}>
        <PickupSide x={pkx} y={HZ - 70} s={0.42} />
      </g>
      <Spindrift t={t} n={30} y0={HZ} h={500} color={C.lit} op={0.9} speed={380} len={90} />
      {/* breathing hole */}
      <ellipse cx={250} cy={930} rx={120} ry={26} fill="#1F3A52" stroke={C.lit} strokeWidth={8} />
      <g transform={`translate(520 ${880 + br * 0.3})`}>
        <ellipse cx={0} cy={40} rx={330} ry={26} fill={C.deep} opacity={0.3} />
        <path d="M-330 20 Q-300 -60 -150 -80 Q40 -100 170 -60 Q230 -36 220 30 L-300 40 Q-345 36 -330 20 Z" fill={C.seal} stroke={C.ink} strokeWidth={5} />
        {[[-200, -30], [-120, -50], [-40, -40], [40, -54], [100, -20], [-160, 10], [0, 0]].map(([a, b], i) => <ellipse key={i} cx={a} cy={b} rx={16} ry={11} fill="none" stroke={C.sealRing} strokeWidth={4} />)}
        <path d="M-330 20 L-390 -10 L-380 40 Z" fill={C.seal} stroke={C.ink} strokeWidth={4} />
        <path d="M20 20 Q40 60 90 54" stroke={C.seal} strokeWidth={30} strokeLinecap="round" fill="none" />
        {/* head: lifts on 'avoid', turns toward the pickup on 'seals' */}
        <g transform={`translate(190 -30) rotate(${-28 * lift - 10 * turn})`}>
          <path d="M-30 -20 Q20 -70 100 -50 Q140 -36 136 -6 Q120 22 60 24 Q0 26 -30 10 Z" fill={C.seal} stroke={C.ink} strokeWidth={5} />
          <circle cx={78} cy={-34} r={9} fill={C.ink} />
          <circle cx={81} cy={-37} r={3} fill="#FFFFFF" />
          <ellipse cx={130} cy={-12} rx={8} ry={6} fill={C.ink} />
          {[-10, 0, 10].map((d, i) => (
            <line key={i} x1={118} y1={0 + d * 0.4} x2={118 + 50 + 20 * turn} y2={d * (1.6 + turn * 1.4) - 6 * turn} stroke="#E8E4DC" strokeWidth={2.5} />
          ))}
        </g>
      </g>
    </g>
  );
};

const S2a: React.FC<SP> = ({t, T, s0, s1}) => {
  const push = EASE.standard(ramp(t, s0, s1));
  const z = lerp(1, 1.1, push);
  const look = EASE.decel(ramp(t, T.operator - 0.12, T.operator + 0.06));
  const thumb = EASE.standard(ramp(t, T.operator, T.operator + 0.15));
  const back = EASE.standard(ramp(t, T.operator + 0.1, T.operator + 0.6));
  const drift = 1 - back;
  const dxs = 800 + drift * 70 + Math.sin(t * 2) * 5 + (1 - drift) * 0;
  const dys = 320 + Math.sin(t * 3) * 4;
  return (
    <g>
      <rect x={0} y={0} width={W} height={760} fill="url(#d142sky)" />
      <circle cx={80} cy={700} r={300} fill="url(#d142sun)" />
      <rect x={0} y={740} width={W} height={H - 740} fill="url(#d142ice)" />
      <path d="M0 760 L1080 744 L1080 770 L0 780 Z" fill="#CAD7E1" />
      <Spindrift t={t} n={36} y0={740} h={600} color={C.lit} op={0.9} speed={380} len={100} />
      <DroneTop x={dxs} y={dys} s={0.95} rot={drift * 24} t={t} bank={drift * 0.6} />
      <path d={`M${dxs - 70} ${dys + 30} q -40 30 -90 40`} stroke={C.steel} strokeWidth={4} fill="none" opacity={drift * 0.5} strokeDasharray="8 8" />
      <g transform={`translate(430 800) scale(${z}) translate(-430 -800)`}>
        <Operator x={430} y={470} s={1.0} t={t} thumb={thumb} look={look} />
      </g>
    </g>
  );
};

const S2b: React.FC<SP> = ({t, T, s0}) => {
  const bank = EASE.standard(ramp(t, T.flies - 0.05, T.flies + 0.15));
  const gim = lerp(15, 70, EASE.standard(ramp(t, T.flies + 0.1, T.flies + 0.45)));
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill="url(#d142sky)" />
      {[0, 1, 2].map((i) => {
        const x = ((((rnd(i, 41) * 1500 - (t - s0) * 900) % 1500) + 1500) % 1500) - 200;
        return <ellipse key={i} cx={x} cy={360 + i * 300} rx={260} ry={40} fill="#FFFFFF" opacity={0.6} />;
      })}
      <Spindrift t={t} n={26} color="#FFFFFF" op={0.6} speed={900} len={160} />
      <DroneSide x={560 - bank * 30} y={640 + bank * 20} s={3.9} roll={-16 * bank + Math.sin(t * 5) * 1.5} gimbal={gim} t={t} />
    </g>
  );
};

const CabBack: React.FC<{t: number}> = ({t}) => (
  <g>
    <rect x={0} y={0} width={W} height={H} fill="#2A3442" />
    <path d="M60 140 L1020 140 L1060 640 L20 640 Z" fill="url(#d142sky)" />
    <rect x={20} y={470} width={1040} height={170} fill="url(#d142ice)" />
    <circle cx={160} cy={470} r={240} fill="url(#d142sun)" />
    <Spindrift t={t} n={20} x0={20} y0={470} w={1040} h={160} color={C.lit} op={0.9} speed={300} len={60} />
    <path d="M60 140 L1020 140 L1060 640 L20 640 Z" fill="none" stroke="#1B222C" strokeWidth={26} />
    <path d="M0 640 L1080 640 L1080 1920 L0 1920 Z" fill="#1F2732" />
  </g>
);

const S2c: React.FC<SP> = ({t, T}) => {
  const rack = EASE.inOut(ramp(t, T.observer - 0.05, T.observer + 0.3));
  const lean = EASE.standard(ramp(t, T.watches - 0.12, T.watches + 0.14));
  const lift = EASE.decel(ramp(t, T.watches - 0.05, T.watches + 0.2));
  const tabX = 520, tabY = 560, tw = 420, th = 320;
  const fx = lerp(tabX + tw * 0.5, tabX + tw * 0.62, lift), fy = lerp(tabY + th + 70, tabY + th * 0.55, lift);
  const hx = 300 + lean * 40, hy = 560 + lean * 30;
  return (
    <g>
      <CabBack t={t} />
      <g style={{filter: `blur(${(1 - rack) * 9}px)`}}>
        <path d={`M-60 1920 Q-80 1060 ${hx - 170} ${hy + 230} Q${hx} ${hy + 170} ${hx + 170} ${hy + 240} Q${hx + 300} ${hy + 340} 560 1920 Z`} fill={C.grey} stroke={C.ink} strokeWidth={4} />
        <path d={`M${hx - 40} ${hy + 200} L${hx - 10} ${hy + 330}`} stroke={C.greyD} strokeWidth={5} />
        <ObserverHead x={hx} y={hy} rot={10 + lean * 10} />
      </g>
      <g style={{filter: `blur(${rack * 5}px)`}}>
        <g transform={`translate(${tabX} ${tabY}) rotate(-4)`}>
          <rect x={-24} y={-24} width={tw + 48} height={th + 48} rx={30} fill="#11161C" />
          <svg x={0} y={0} width={tw} height={th}>
            <FeedPicture w={tw} h={th} t={t} seal={false} />
          </svg>
        </g>
      </g>
      <g style={{filter: `blur(${(1 - rack) * 6}px)`}}>
        <path d={`M${hx + 120} ${hy + 300} Q${hx + 220} ${hy + 420} ${fx - 30} ${fy + 120}`} stroke={C.grey} strokeWidth={84} fill="none" strokeLinecap="round" />
        <path d={`M${hx + 120} ${hy + 300} Q${hx + 220} ${hy + 420} ${fx - 30} ${fy + 120}`} stroke={C.ink} strokeWidth={3} fill="none" opacity={0.4} />
        <Glove x={fx} y={fy} rot={-30 + 10 * (1 - lift)} s={0.8} />
      </g>
    </g>
  );
};

// her view of the tablet, sharp, fingertip tracing the road edge toward a grey speck
const S2d: React.FC<SP> = ({t, s0, s1}) => {
  const bx = 130, by = 372, bw = 820, bh = 580;
  const u = EASE.inOut(ramp(t, s0 - 0.1, s1));
  const edge = bx + bw * 0.6;
  const fx = u < 0.5 ? edge : lerp(edge, bx + bw * 0.84, (u - 0.5) * 2);
  const fy = u < 0.5 ? lerp(by + bh * 0.9, by + bh * 0.5, u * 2) : lerp(by + bh * 0.5, by + bh * 0.36, (u - 0.5) * 2);
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill="#1F2732" />
      <rect x={bx - 30} y={by - 30} width={bw + 60} height={bh + 60} rx={36} fill="#11161C" />
      <svg x={bx} y={by} width={bw} height={bh}>
        <FeedPicture w={bw} h={bh} t={t} seal={true} sealX={0.9} sealY={0.33} sealS={0.26} />
      </svg>
      <path d={`M${fx + 40} ${fy + 160} Q${fx + 140} ${fy + 360} ${fx + 300} ${fy + 900}`} stroke={C.grey} strokeWidth={170} fill="none" strokeLinecap="round" />
      <Glove x={fx} y={fy} rot={-22} s={1.1} />
    </g>
  );
};

// final: the strip sits inside x 148 to 932 so each day mark reads inside x 120 to 900
const WEEK = {x0: 148, y: 700, seg: 112};
const DAYS = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
const segX = (d: number) => WEEK.x0 + d * WEEK.seg;

const WeekTop: React.FC<SP & {shot: string}> = ({t, T, s0, shot}) => {
  let z = 1;
  if (shot === 's3a') z = lerp(1.35, 1.0, EASE.decel(ramp(t, s0, s0 + 0.9)));
  if (shot === 's3c') z = lerp(1.2, 1.0, EASE.decel(ramp(t, s0, s0 + 0.45)));
  const draw = (i: number) => (shot === 's3a' ? EASE.inOut(ramp(t, T.called + i * 0.12, T.called + i * 0.12 + 0.45)) : 1);
  const out = shot === 's3c' ? EASE.accel(ramp(t, T.weekly - 0.04, T.weekly + 0.07)) : 0;
  const tN = Math.max(T.nmfs, s0 + 0.03);
  const stampK = shot === 's3c' ? EASE.decel(ramp(t, tN, tN + 0.12)) : 0;
  const dip = shot === 's3c' ? 12 * pulse(t, tN + 0.06, 0.32) : 0;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <g transform={`translate(540 ${WEEK.y}) scale(${z}) translate(-540 ${-WEEK.y})`}>
        <Sastrugi seed={11} n={150} />
        <g transform={`translate(0 ${dip})`}>
          <rect x={-400} y={WEEK.y - 55} width={2000} height={110} fill={C.road} />
          <line x1={-400} y1={WEEK.y - 55} x2={1600} y2={WEEK.y - 55} stroke={C.sb} strokeWidth={6} />
          <line x1={-400} y1={WEEK.y + 55} x2={1600} y2={WEEK.y + 55} stroke={C.lit} strokeWidth={8} />
          {[0.38, 0.62].map((f, i) => <line key={i} x1={-400} y1={WEEK.y - 55 + 110 * f} x2={1600} y2={WEEK.y - 55 + 110 * f} stroke="#AEC0C9" strokeWidth={3} strokeDasharray="18 10" />)}
          {[...Array(8)].map((_, d) => <line key={d} x1={segX(d)} y1={WEEK.y - 120} x2={segX(d)} y2={WEEK.y + 120} stroke={C.deep} strokeWidth={4} opacity={0.4} />)}
          {/* drift on day four's edge, seal by its hole on day four */}
          <ellipse cx={segX(4) + 14} cy={WEEK.y - 150} rx={62} ry={34} fill={C.sb} opacity={0.35} filter="url(#d142blur3)" />
          <ellipse cx={segX(4) - 4} cy={WEEK.y - 140} rx={58} ry={32} fill={C.lit} stroke="#C9D6E0" strokeWidth={3} />
          <SealTop x={segX(3) + WEEK.seg * 0.6} y={WEEK.y + 110} s={0.75} t={t} />
          {/* the solid weekly pass on day one: a plain band of light */}
          <rect x={segX(0) + 8} y={WEEK.y - 100} width={WEEK.seg - 16} height={200} rx={14} fill="url(#d142band)" />
          <rect x={segX(0) + 8} y={WEEK.y - 100} width={WEEK.seg - 16} height={200} rx={14} fill={C.sb} opacity={0.35} />
          {/* the asked passes on days four and seven: pale outlined bands that travel the day */}
          {[3, 6].map((d, i) => {
            const k = draw(i);
            const sh = 1 - out;
            const w = (WEEK.seg - 16) * k * (shot === 's3c' ? sh : 1);
            const h = 200 * (shot === 's3c' ? lerp(0.4, 1, sh) : 1);
            if (w < 1 || sh <= 0.01) return null;
            return <rect key={d} x={segX(d) + 8} y={WEEK.y - h / 2} width={w} height={h} rx={14} fill={C.sb} fillOpacity={0.18} stroke={C.steel} strokeWidth={4} strokeDasharray="14 9" opacity={sh} />;
          })}
        </g>
      </g>
      <CloudShadows t={t} op={0.09} />
      <Spindrift t={t} n={40} color={C.lit} op={0.9} speed={260} len={80} />
      {/* final (sound off): a day mark under each of the seven days, ink, 46 px, inside x 120 to 900 */}
      {DAYS.map((d, i) => {
        const cx = segX(i) + WEEK.seg / 2;
        const X = Math.max(134, Math.min(886, 540 + (cx - 540) * z));
        const Y = WEEK.y + (884 + dip - WEEK.y) * z;
        return <text key={i} x={X} y={Y} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={46} fill={C.ink}>{d}</text>;
      })}
      {shot === 's3c' && <Label x={660} y={516} text="WEEKLY" t={t} t0={Math.max(T.kept, T.weekly + 0.2)} size={52} anchor="start" />}
      {shot === 's3a' && <Label x={540} y={470} text="COMMISSION ASKED" t={t} t0={T.commission} size={50} />}
      {shot === 's3c' && stampK > 0 && (
        <g transform={`translate(380 500) rotate(-4) scale(${lerp(1.35, 1, stampK)})`} opacity={stampK}>
          <rect x={-250} y={-48} width={500} height={86} rx={6} fill={C.lit} stroke={C.ink} strokeWidth={7} />
          <rect x={-240} y={-38} width={480} height={66} rx={4} fill="none" stroke={C.ink} strokeWidth={2.5} />
          <text x={0} y={12} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={44} fill={C.ink} letterSpacing={2}>NMFS FEDERAL RULE</text>
        </g>
      )}
    </g>
  );
};

// low oblique at ice height, about 20 degrees above the ice, looking along day four
const WeekLow: React.FC<SP> = ({t, T, s0, s1}) => {
  const HZ = 380, f = 900, h = 7;
  const camZ = (t - s0) * 2.2;
  const pr = (X: number, Z: number): [number, number] => {
    const z = Math.max(0.6, Z - camZ);
    return [540 + (X * f) / z, HZ + (h * f) / z];
  };
  const quad = (x0: number, x1: number, z0: number, z1: number) => {
    const a = pr(x0, z0), b = pr(x1, z0), c = pr(x1, z1), d = pr(x0, z1);
    return `M${a[0]} ${a[1]} L${b[0]} ${b[1]} L${c[0]} ${c[1]} L${d[0]} ${d[1]} Z`;
  };
  const zc = lerp(5, 62, ramp(t, s0, s1));
  const [sx, sy] = pr(8.5, 26);
  const sealS = (3.2 * f) / Math.max(1, 26 - camZ) / 110;
  return (
    <g>
      <rect x={0} y={0} width={W} height={HZ} fill="url(#d142sky)" />
      <circle cx={130} cy={HZ - 30} r={260} fill="url(#d142sun)" />
      <rect x={0} y={HZ} width={W} height={H - HZ} fill="url(#d142ice)" />
      <path d={`M0 ${HZ} L0 ${HZ - 12} L240 ${HZ - 18} L520 ${HZ - 8} L820 ${HZ - 16} L1080 ${HZ - 10} L1080 ${HZ} Z`} fill="#CAD7E1" />
      {[...Array(40)].map((_, i) => {
        const Z = 4 + rnd(i, 71) * 150, X = (rnd(i, 72) - 0.5) * 80;
        const [a, b] = pr(X, Z);
        const l = (1.4 * f) / Math.max(1, Z - camZ);
        return <line key={i} x1={a} y1={b} x2={a + l} y2={b - l * 0.04} stroke="#D3DEE6" strokeWidth={Math.max(1, 24 / Math.max(1, Z - camZ))} strokeLinecap="round" />;
      })}
      <path d={quad(-7, 3, 1, 400)} fill={C.road} />
      <path d={quad(-7.3, -6.7, 1, 400)} fill={C.sb} />
      <path d={quad(2.7, 3.3, 1, 400)} fill={C.lit} />
      {[10, 40, 70, 100].map((Z, i) => <path key={i} d={quad(-9, 5, Z - 0.15, Z + 0.15)} fill={C.deep} opacity={0.45} />)}
      <ellipse cx={pr(6, 25)[0]} cy={pr(6, 25)[1]} rx={sealS * 34} ry={sealS * 7} fill="#1F3A52" stroke={C.lit} strokeWidth={3} />
      <SealSide x={sx} y={sy} s={sealS} t={t} />
      {/* the pale outlined pass sweeping along day four, a plain band of light */}
      <path d={quad(-13, 15, zc - 3, zc + 3)} fill={C.sb} fillOpacity={0.45} stroke={C.steel} strokeWidth={5} strokeDasharray="16 8" />
      <Spindrift t={t} n={34} y0={HZ} h={700} color={C.lit} op={0.9} speed={380} len={90} />
      <Label x={540} y={420} text="EVERY 3 DAYS" t={t} t0={T.three} size={56} />
    </g>
  );
};

const Drift: React.FC<SP> = ({t, T, s0, s1}) => {
  const push = EASE.standard(ramp(t, s0, s1));
  const z = lerp(1.32, 1.4, push);
  const walk = EASE.decel(ramp(t, s0, T.dogs));
  const dogX = lerp(200, 380, walk);
  const sniff = EASE.standard(ramp(t, T.sniffing - 0.2, T.sniffing)) * (1 - 0.6 * ramp(t, T.dogs - 0.2, T.dogs)) + 0.3 * Math.max(0, Math.sin((t - s0) * 6)) * (1 - ramp(t, T.sniffing - 0.3, T.sniffing - 0.2));
  const fade = 1 - 0.72 * EASE.standard(ramp(t, T.dogs, T.dogs + 0.3));
  const legs = Math.sin((t - s0) * 11) * (1 - ramp(t, T.dogs - 0.2, T.dogs));
  const G = 880;
  const cx = 720, dw = 760, dh = 175;
  return (
    <g>
      <rect x={0} y={0} width={W} height={G} fill="url(#d142sky)" />
      <circle cx={70} cy={G - 80} r={280} fill="url(#d142sun)" />
      <g transform={`translate(540 ${G}) scale(${z}) translate(-540 ${-G})`}>
        <rect x={-200} y={G - 110} width={1500} height={110} fill="#E8EEF2" />
        <path d={`M-200 ${G - 110} L200 ${G - 118} L520 ${G - 106} L900 ${G - 116} L1300 ${G - 108}`} stroke="#CAD7E1" strokeWidth={5} fill="none" />
        {/* sea ice in section, high key, then pale water */}
        <rect x={-200} y={G} width={1500} height={140} fill="#DCEBF1" />
        {[0, 1, 2].map((i) => <line key={i} x1={-200} y1={G + 34 + i * 34} x2={1300} y2={G + 38 + i * 32} stroke="#C8DCE5" strokeWidth={3} />)}
        <rect x={-200} y={G + 140} width={1500} height={900} fill="#C6DEE8" />
        <rect x={-200} y={G - 12} width={330} height={14} fill={C.road} />
        {/* the drift, cut away in a pale cyan section */}
        <path d={driftPath(cx, G, dw, dh)} fill={C.lit} stroke="#C2D1DC" strokeWidth={4} />
        <path d={`M${cx - dw * 0.3} ${G - dh * 0.3} C${cx - dw * 0.1} ${G - dh * 0.6} ${cx + dw * 0.2} ${G - dh * 0.66} ${cx + dw * 0.45} ${G - dh * 0.4}`} stroke="#D6E1E9" strokeWidth={4} fill="none" />
        <path d={`M${cx - 120} ${G} C${cx - 110} ${G - 90} ${cx + 110} ${G - 100} ${cx + 150} ${G} Z`} fill={C.pale} stroke={C.deep} strokeWidth={3} />
        <path d={`M${cx - 150} ${G} C${cx - 140} ${G - 120} ${cx + 140} ${G - 132} ${cx + 180} ${G}`} stroke="#B9D9E4" strokeWidth={3} fill="none" strokeDasharray="10 8" />
        {/* the seal curled in the hollow */}
        <g transform={`translate(${cx + 10} ${G - 30})`}>
          <path d="M-80 18 Q-90 -30 -30 -42 Q40 -50 70 -16 Q86 6 66 22 Q20 30 -20 26 Q-40 40 -60 34 Z" fill={C.seal} stroke={C.ink} strokeWidth={3} />
          <path d="M-60 34 Q-80 30 -86 16" stroke={C.seal} strokeWidth={10} strokeLinecap="round" fill="none" />
          <circle cx={52} cy={-14} r={4} fill={C.ink} />
          {[[-30, -20], [0, -26], [24, -6], [-50, 8]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={5} fill="none" stroke={C.sealRing} strokeWidth={2} />)}
          <ellipse cx={-10} cy={30} rx={30} ry={6} fill="#5E89A4" opacity={0.5} />
        </g>
        {/* dotted dog outline, nose down along the snow */}
        <g transform={`translate(${dogX} ${G - 4}) scale(1.2)`} opacity={fade} fill="none" stroke={C.ink} strokeWidth={7 * (0.55 + 0.45 * fade)} strokeDasharray="2 13" strokeLinecap="round">
          <path d="M-120 -110 Q-60 -130 10 -118 Q40 -114 52 -100 Q30 -70 -40 -72 Q-110 -76 -120 -110" />
          <path d="M-120 -108 Q-150 -112 -168 -146" />
          <path d={`M-112 -86 L${-124 + legs * 14} 0 M-92 -80 L${-84 - legs * 14} 0 M18 -88 L${12 + legs * 14} 0 M38 -96 L${44 - legs * 14} 0`} />
          <g transform={`translate(52 -104) rotate(${10 + sniff * 50})`}>
            <path d="M0 0 Q24 -30 60 -24 L92 -10 Q98 2 84 8 L40 16 Q8 16 0 0" />
            <path d="M22 -24 L16 -54 L36 -30" />
          </g>
        </g>
        <Spindrift t={t} n={36} y0={G - 420} h={430} color={C.lit} op={0.95} speed={360} len={70} />
      </g>
      <Label x={640} y={480} text="NMFS SAID NO" t={t} t0={T.turned} size={56} />
    </g>
  );
};

const S4a: React.FC<SP> = ({t, T, s0, s1}) => {
  const push = EASE.standard(ramp(t, s0, s1));
  const z = lerp(1, 1.07, push);
  const reach = EASE.decel(ramp(t, s0 + 0.05, T.spots));
  const tabX = 140, tabY = 372, tw = 800, th = 560;
  const sx = tabX + tw * 0.88, sy = tabY + th * 0.4;
  const press = ramp(t, T.spots, T.spots + 0.06) * (1 - 0.5 * ramp(t, T.spots + 0.1, T.spots + 0.4));
  const fx = lerp(tabX + 420, sx + 2, reach), fy = lerp(tabY + th + 200, sy + 10, reach) + press * 4;
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#2A3442" />
      <rect x={-100} y={-100} width={W + 200} height={320} fill="#3A4A5C" />
      <g transform={`translate(${tabX} ${tabY})`}>
        <rect x={-30} y={-30} width={tw + 60} height={th + 60} rx={36} fill="#11161C" />
        <svg x={0} y={0} width={tw} height={th}>
          <FeedPicture w={tw} h={th} t={t} seal={true} sealX={0.88} sealY={0.4} sealS={0.5} />
        </svg>
      </g>
      <path d={`M${fx + 30} ${fy + 150} Q${fx + 60} ${fy + 400} ${fx - 40} ${fy + 900}`} stroke={C.grey} strokeWidth={170} fill="none" strokeLinecap="round" />
      <Glove x={fx} y={fy} rot={-12} s={0.9} />
      {/* her red beanie and pale grey parka, soft in the foreground */}
      <g style={{filter: 'blur(6px)'}}>
        <path d="M-180 1500 Q-190 960 60 880 Q240 850 330 960 Q370 1140 320 1500 Z" fill={C.grey} />
        <ellipse cx={70} cy={790} rx={160} ry={170} fill="#4B3A30" />
        <path d="M-90 760 Q-96 600 70 590 Q236 600 230 760 Z" fill={C.beanie} />
        <rect x={-96} y={730} width={330} height={46} rx={14} fill="#A93226" />
      </g>
    </g>
  );
};

const RingShot: React.FC<SP & {shot: string}> = ({t, T, s0, s1, shot}) => {
  let k = 5, fx = SEAL.x - 12, fy = SEAL.y, cy = 730, th = Math.PI / 2;
  let r50 = 50, r150 = 0, rerouted = false, routeTo = STOPY, oldDash = 0, stake = false, hollow = 0;
  let grader: WorldOpts['grader'] = null;
  if (shot === 's4b') {
    r50 = 50 * EASE.decel(ramp(t, T.n50, T.n50 + 0.17));
    const kk = EASE.decel(ramp(t, s0, T.away));
    const gy = lerp(STOPY - 44, STOPY, kk);
    const moving = 1 - ramp(t, T.away - 0.25, T.away);
    grader = {x: 0, y: gy, rot: 180, blade: EASE.standard(ramp(t, T.away, T.away + 0.25)), turn: 0, moving};
    const settle = 1 + 0.015 * pulse(t, T.n50, 0.4);
    k *= settle;
  } else {
    stake = true;
    // grader on the new route from 'rerouted'
    const lay = ramp(t, T.rerouted, s1);
    const gy = lerp(BRANCHY, BRANCHY + 62, EASE.inOut(ramp(t, T.rerouted, s1)));
    const dyy = 1.5;
    const ddx = routeX(gy + dyy, ROUTE_A) - routeX(gy - dyy, ROUTE_A);
    const heading = (Math.atan2(-ddx, 2 * dyy) * 180) / Math.PI;
    rerouted = t >= T.rerouted;
    routeTo = shot === 's5b' ? 700 : lerp(BRANCHY, 700, EASE.inOut(ramp(t, T.rerouted, T.lair - 0.3)));
    oldDash = shot === 's5b' ? 1 : EASE.standard(ramp(t, T.rerouted, T.around + 0.6));
    hollow = shot === 's5b' ? 1 : ramp(t, T.around + 0.6, T.around + 1.0);
    const sw = EASE.standard(ramp(t, T.rerouted - 0.05, T.rerouted + 0.3));
    grader = {x: routeX(gy, ROUTE_A), y: gy, rot: 180 + heading * sw, blade: 1 - EASE.standard(ramp(t, T.rerouted - 0.1, T.rerouted + 0.2)), turn: sw, moving: lay > 0 && lay < 1 ? 1 : 0};
    if (shot === 's5a') {
      const crane = EASE.inOut(ramp(t, T.around, T.around + 1.0));
      const zoom = EASE.inOut(ramp(t, T.around - 0.15, T.around + 1.1));
      th = lerp(0.15, Math.PI / 2, crane);
      k = Math.exp(lerp(Math.log(10.9), Math.log(PAY.k), zoom)) * (1 - 0.04 * ramp(t, s0, T.around));
      fx = lerp(20, PAY.fx, zoom);
      fy = lerp(LAIR.y, PAY.fy, zoom);
      cy = lerp(900, PAY.cy, zoom);
    } else {
      k = PAY.k; fx = PAY.fx; fy = PAY.fy; cy = PAY.cy;
      r150 = 150 * EASE.standard(ramp(t, T.one5, T.fifty));
    }
  }
  const lx = 540 + (LAIR.x - fx) * k, ly = cy + (LAIR.y - fy) * k;
  const sx = 540 + (SEAL.x - fx) * k, sy = cy + (SEAL.y - fy) * k;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <RingWorld t={t} k={k} fx={fx} fy={fy} cx={540} cy={cy} th={th} r50={r50} r150={r150} rerouted={rerouted} routeTo={routeTo} oldDash={oldDash} stake={stake} grader={grader} hollow={hollow} noDrift={shot === 's4b'} />
      <CloudShadows t={t} op={0.08} />
      <Spindrift t={t} n={36} color={C.lit} op={0.9} speed={240} len={70} />
      {shot === 's4b' && <Label x={sx + 50 * k * 0.72} y={sy - 50 * k * 0.72 + 40} text="50 M" t={t} t0={T.meters4} size={96} />}
      {shot !== 's4b' && <Label x={lx + 35} y={ly - 47 * k * 0.6 - 30} text="SUSPECTED LAIR" t={t} t0={T.lair} size={48} />}
      {shot === 's5b' && <Label x={lx + 150 * k * 0.71} y={ly + 150 * k * 0.71 + 15} text="150 M" t={t} t0={T.meters5} size={96} />}
    </g>
  );
};

const D142Film: React.FC<Props> = ({film, shot, frame}) => {
  TIM = (film as any).timing;
  const T = times();
  const t = frame / FPS;
  const s0 = shot.from / FPS, s1 = (shot.from + shot.dur) / FPS;
  const id = shot.shot_id;
  const p = {t, T, s0, s1};
  let body: React.ReactNode = null;
  if (id === 's1a') body = <S1a {...p} />;
  else if (id === 's1b') body = <S1b {...p} />;
  else if (id === 's1c') body = <S1c {...p} />;
  else if (id === 's1d') body = <S1d {...p} />;
  else if (id === 's2a') body = <S2a {...p} />;
  else if (id === 's2b') body = <S2b {...p} />;
  else if (id === 's2c') body = <S2c {...p} />;
  else if (id === 's2d') body = <S2d {...p} />;
  else if (id === 's3a' || id === 's3c') body = <WeekTop {...p} shot={id} />;
  else if (id === 's3b') body = <WeekLow {...p} />;
  else if (id === 's3d') body = <Drift {...p} />;
  else if (id === 's4a') body = <S4a {...p} />;
  else body = <RingShot {...p} shot={id} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      {body}
      <Tag />
    </svg>
  );
};

export default D142Film;
export const D142_ROUTE_A = ROUTE_A;

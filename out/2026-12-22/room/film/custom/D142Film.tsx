import React from 'react';
import {EASE, H, W, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';
import {AK_GEO_PATH, akProject, akHeight} from '../../lib/akgeo';

// Deck Reel No.142, December 22nd: Hilcorp ice road seal survey rule.
// One sun (low southwest), snow and shadow blue, gold only on the 50 m and 150 m rings and the stake top.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const C = {
  snow: '#EEF3F6', lit: '#FAFCFD', road: '#BCCDD4', sb: '#8FA9C4', deep: '#5D7891', ink: '#15212D',
  steel: '#4A5E70', water: '#1F3A52', mach: '#3A4652', seal: '#6B6660', sealRing: '#A8A49C',
  gold: '#FFC72C', sky: '#BFD3EA', horizon: '#F4F1E8', sun: '#FFF4E0', parka: '#23395B',
  parka2: '#2F5D62', glove: '#1E2833', skin: '#C99A7E', fur: '#D8CFC2',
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

// ---------- shared drawing ----------

const Label: React.FC<{x: number; y: number; text: string; t: number; t0: number; size?: number; anchor?: 'start' | 'middle' | 'end'}> = ({x, y, text, t, t0, size = 54, anchor = 'middle'}) => {
  const k = EASE.decel(ramp(t, t0, t0 + 0.22));
  if (k <= 0) return null;
  const w = text.length * size * 0.62 + 40;
  const x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
  return (
    <g opacity={k} transform={`translate(0 ${(1 - k) * 14})`}>
      <rect x={x0} y={y - size * 0.95} width={w} height={size * 1.35} rx={10} fill={C.lit} opacity={0.94} />
      <text x={x0 + w / 2} y={y} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} fill={C.ink} letterSpacing={2}>
        {text}
      </text>
    </g>
  );
};

// gold ring keylined in ink
const Ring: React.FC<{cx: number; cy: number; r: number; w?: number}> = ({cx, cy, r, w = 9}) =>
  r <= 0.5 ? null : (
    <g>
      <circle cx={cx} cy={cy} r={r} fill={C.gold} opacity={0.1} />
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.ink} strokeWidth={w + 4} />
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.gold} strokeWidth={w} />
    </g>
  );

// wind blown spindrift streaks over a rect, moving with the wind (to the upper right)
const Spindrift: React.FC<{t: number; n?: number; x0?: number; y0?: number; w?: number; h?: number; color?: string; op?: number; speed?: number; len?: number}> = ({t, n = 60, x0 = 0, y0 = 0, w = W, h = H, color = C.lit, op = 0.7, speed = 260, len = 70}) => {
  const out = [];
  for (let i = 0; i < n; i++) {
    const sp = speed * (0.6 + rnd(i, 3) * 0.8);
    const x = x0 + ((rnd(i, 1) * (w + 300) + t * sp) % (w + 300)) - 150;
    const y = y0 + ((rnd(i, 2) * h - t * sp * 0.18) % h + h) % h;
    const l = len * (0.5 + rnd(i, 4));
    out.push(<line key={i} x1={x} y1={y} x2={x + l} y2={y - l * 0.18} stroke={color} strokeWidth={2 + rnd(i, 5) * 3} strokeLinecap="round" opacity={op * (0.4 + rnd(i, 6) * 0.6)} />);
  }
  return <g>{out}</g>;
};

// soft cloud shadows sliding across a plan view
const CloudShadows: React.FC<{t: number; op?: number}> = ({t, op = 0.13}) => (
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
    <filter id="d142shadow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6" /></filter>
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
  </defs>
);

// static sastrugi texture for a plan view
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

// ---------- drones ----------

// rear three quarter view, looking slightly down on it
const DroneRear: React.FC<{x: number; y: number; s: number; roll: number; t: number}> = ({x, y, s, roll, t}) => {
  const blur = 0.55 + 0.15 * Math.sin(t * 40);
  const arms = [[-1, -0.5], [1, -0.5], [-1, 0.45], [1, 0.45]];
  return (
    <g transform={`translate(${x} ${y}) rotate(${roll}) scale(${s})`}>
      {arms.map(([ax, ay], i) => (
        <g key={i}>
          <line x1={0} y1={0} x2={ax * 62} y2={ay * 34} stroke={C.mach} strokeWidth={9} strokeLinecap="round" />
          <circle cx={ax * 62} cy={ay * 34} r={7} fill={C.ink} />
          <ellipse cx={ax * 62} cy={ay * 34 - 6} rx={44} ry={11} fill="#9AA8B4" opacity={blur * 0.55} />
          <ellipse cx={ax * 62} cy={ay * 34 - 6} rx={44} ry={11} fill="none" stroke={C.ink} strokeWidth={1.2} opacity={0.35} />
        </g>
      ))}
      <rect x={-30} y={-20} width={60} height={38} rx={14} fill={C.mach} stroke={C.ink} strokeWidth={3} />
      <rect x={-18} y={-16} width={36} height={8} rx={4} fill="#6E7C88" />
      <circle cx={0} cy={26} r={9} fill={C.ink} />
      <circle cx={-14} cy={14} r={3.5} fill="#E85D4A" opacity={0.6 + 0.4 * Math.sin(t * 9)} />
    </g>
  );
};

// side view; gimbal angle in degrees (0 forward, 90 straight down)
const DroneSide: React.FC<{x: number; y: number; s: number; roll: number; gimbal: number; t: number}> = ({x, y, s, roll, gimbal, t}) => {
  const b = 0.5 + 0.2 * Math.sin(t * 37);
  return (
    <g transform={`translate(${x} ${y}) rotate(${roll}) scale(${s})`}>
      {[-1, 1].map((d) => (
        <g key={d}>
          <line x1={d * 30} y1={-6} x2={d * 92} y2={-16} stroke={C.mach} strokeWidth={10} strokeLinecap="round" />
          <rect x={d * 92 - 7} y={-30} width={14} height={18} rx={4} fill={C.ink} />
          <ellipse cx={d * 92} cy={-34} rx={66} ry={6} fill="#9AA8B4" opacity={b} />
          <line x1={d * 92 - 60 + 120 * ((t * 7 + (d > 0 ? 0.5 : 0)) % 1)} y1={-34} x2={d * 92} y2={-34} stroke={C.ink} strokeWidth={3} opacity={0.25} />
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

// top down drone for plan views
const DroneTop: React.FC<{x: number; y: number; s: number; rot: number; t: number}> = ({x, y, s, rot, t}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b], i) => (
      <g key={i}>
        <line x1={0} y1={0} x2={a * 34} y2={b * 34} stroke={C.mach} strokeWidth={7} />
        <circle cx={a * 34} cy={b * 34} r={22} fill="#9AA8B4" opacity={0.45 + 0.1 * Math.sin(t * 30 + i)} />
      </g>
    ))}
    <rect x={-16} y={-20} width={32} height={40} rx={10} fill={C.mach} stroke={C.ink} strokeWidth={2.5} />
  </g>
);

// ---------- seals ----------

// plan view seal by its breathing hole
const SealTop: React.FC<{x: number; y: number; s: number; rot?: number; t: number; scratch?: number}> = ({x, y, s, rot = -20, t, scratch = 0}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={-46} cy={22} rx={20} ry={14} fill={C.water} stroke={C.lit} strokeWidth={4} />
    <g transform={`rotate(${rot})`}>
      <ellipse cx={8} cy={-6} rx={34} ry={15} fill={C.deep} opacity={0.35} />
      <path d="M-30 0 Q-28 -16 0 -16 Q26 -15 34 -4 Q38 2 34 8 Q26 16 0 16 Q-28 16 -30 0 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
      <path d="M34 -4 L46 -10 L44 0 L46 10 L34 8 Z" fill={C.seal} stroke={C.ink} strokeWidth={1.5} />
      <circle cx={-30} cy={0} r={11} fill={C.seal} stroke={C.ink} strokeWidth={2} />
      {[[-6, -6], [6, 4], [16, -5], [-12, 6], [22, 5]].map(([a, b], i) => (
        <circle key={i} cx={a} cy={b} r={3.2} fill="none" stroke={C.sealRing} strokeWidth={1.6} />
      ))}
      <path d={`M-14 14 l ${-6 + scratch * 6} ${10 - scratch * 4}`} stroke={C.seal} strokeWidth={6} strokeLinecap="round" />
    </g>
  </g>
);

// perspective side view of a seal resting, fore flipper scratching
const SealSide: React.FC<{x: number; y: number; s: number; t: number}> = ({x, y, s, t}) => {
  const sc = Math.sin(t * 14) * 0.5 + 0.5;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={46} cy={18} rx={30} ry={7} fill={C.water} stroke="#DDE6EC" strokeWidth={3} />
      <ellipse cx={-6} cy={14} rx={56} ry={7} fill={C.deep} opacity={0.4} />
      <path d="M-58 8 Q-50 -12 -20 -14 Q10 -16 26 -4 Q34 4 30 12 L-52 14 Q-62 13 -58 8 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
      <path d="M26 -4 Q34 -12 40 -6 Q42 0 34 4 Z" fill={C.seal} stroke={C.ink} strokeWidth={2} />
      <circle cx={36} cy={-4} r={1.8} fill={C.ink} />
      <path d={`M-4 6 q ${-4} ${-10 - sc * 8} ${-14 + sc * 4} ${-14 - sc * 6}`} stroke={C.seal} strokeWidth={6} strokeLinecap="round" fill="none" />
      {[[-30, -4], [-14, -8], [4, -6], [-40, 2]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={2.6} fill="none" stroke={C.sealRing} strokeWidth={1.4} />)}
      <path d="M-58 8 L-70 2 L-68 12 Z" fill={C.seal} stroke={C.ink} strokeWidth={1.5} />
    </g>
  );
};

// ---------- vehicles (plan view) ----------

const PickupTop: React.FC<{x: number; y: number; s: number; rot: number}> = ({x, y, s, rot}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-22 + 9} y={-48 + 9} width={44} height={96} rx={10} fill={C.deep} opacity={0.4} filter="url(#d142blur3)" />
    <rect x={-22} y={-48} width={44} height={96} rx={10} fill="#F7F9FA" stroke={C.ink} strokeWidth={2.5} />
    <rect x={-18} y={-30} width={36} height={22} rx={5} fill="#2B4A66" />
    <rect x={-17} y={6} width={34} height={38} rx={3} fill="#8E9AA5" stroke={C.ink} strokeWidth={1.5} />
    <rect x={-20} y={-48} width={10} height={5} rx={2} fill="#FFF7D6" />
    <rect x={10} y={-48} width={10} height={5} rx={2} fill="#FFF7D6" />
  </g>
);

// road grader, plan view, heading up (rot 0). blade = 0 down, 1 lifted.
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
      <rect x={-30} y={-3} width={60} height={7} rx={2} fill="#2A323B" stroke={C.ink} strokeWidth={1.5} />
    </g>
    {blade > 0.05 && <rect x={-30} y={-6} width={60} height={4} rx={2} fill={C.deep} opacity={0.35 * blade} transform="translate(6 -8) rotate(-24)" />}
    <rect x={-15} y={6} width={30} height={30} rx={4} fill="#5A6773" stroke={C.ink} strokeWidth={2} />
    <rect x={-11} y={10} width={22} height={18} rx={3} fill="#2B4A66" />
    <rect x={-16} y={38} width={32} height={30} rx={4} fill={C.mach} stroke={C.ink} strokeWidth={2} />
    <rect x={-10} y={44} width={20} height={4} fill="#7A8794" />
    <rect x={-10} y={52} width={20} height={4} fill="#7A8794" />
    <circle cx={10} cy={14} r={3} fill="#FFB347" />
  </g>
);

// ---------- people ----------

// operator on the ice, three quarter, holding the controller, looking up right
const Operator: React.FC<{x: number; y: number; s: number; t: number; thumb: number; look: number}> = ({x, y, s, t, thumb, look}) => {
  const breath = Math.sin(t * 2.2) * 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {/* body */}
      <path d={`M-170 420 Q-180 160 -90 90 Q0 50 90 90 Q180 160 170 420 Z`} fill={C.parka} stroke={C.ink} strokeWidth={4} />
      <path d="M0 80 L0 420" stroke="#1A2C47" strokeWidth={5} />
      <rect x={-120} y={250} width={240} height={14} fill="#B8C4CE" opacity={0.75} />
      {/* hood and head, tilted up toward the drone */}
      <g transform={`translate(0 ${20 + breath}) rotate(${-8 - look * 10})`}>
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
      {/* arms to the controller */}
      <path d="M-140 200 Q-150 300 -60 330" stroke={C.parka} strokeWidth={70} fill="none" strokeLinecap="round" />
      <path d="M140 200 Q150 300 60 330" stroke={C.parka} strokeWidth={70} fill="none" strokeLinecap="round" />
      {/* controller */}
      <g transform="translate(0 330)">
        <line x1={-70} y1={-30} x2={-96} y2={-120} stroke={C.ink} strokeWidth={6} />
        <line x1={70} y1={-30} x2={96} y2={-120} stroke={C.ink} strokeWidth={6} />
        <rect x={-110} y={-36} width={220} height={78} rx={30} fill="#2A323B" stroke={C.ink} strokeWidth={4} />
        <rect x={-46} y={-26} width={92} height={46} rx={6} fill="#5E7A93" />
        <circle cx={-76} cy={4} r={14} fill="#11161C" />
        <circle cx={76} cy={4} r={14} fill="#11161C" />
        <circle cx={-76 + thumb * 9} cy={4 - thumb * 6} r={8} fill="#7A8794" />
        {/* mittens */}
        <ellipse cx={-92} cy={14} rx={44} ry={34} fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <ellipse cx={92} cy={14} rx={44} ry={34} fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <ellipse cx={-70 + thumb * 9} cy={-6 - thumb * 6} rx={14} ry={20} fill={C.glove} stroke={C.ink} strokeWidth={3} transform={`rotate(${20 + thumb * 20} ${-70 + thumb * 9} ${-6 - thumb * 6})`} />
        <ellipse cx={70} cy={-6} rx={14} ry={20} fill={C.glove} stroke={C.ink} strokeWidth={3} />
      </g>
    </g>
  );
};

// overhead ice picture as the drone camera sees it (no boxes, tags or overlays)
const FeedPicture: React.FC<{w: number; h: number; t: number; seal: boolean; sealX?: number; sealY?: number}> = ({w, h, t, seal, sealX = 0.86, sealY = 0.42}) => {
  const drift = (t * 18) % 40;
  return (
    <g>
      <rect x={0} y={0} width={w} height={h} fill={C.snow} />
      {[...Array(14)].map((_, i) => (
        <path key={i} d={`M${rnd(i, 21) * w} ${((rnd(i, 22) * h + drift * 2) % h)} q 20 -6 44 -4`} stroke="#D6E1E9" strokeWidth={3} fill="none" />
      ))}
      <rect x={w * 0.34} y={0} width={w * 0.26} height={h} fill={C.road} />
      <line x1={w * 0.34} y1={0} x2={w * 0.34} y2={h} stroke={C.sb} strokeWidth={4} />
      <line x1={w * 0.6} y1={0} x2={w * 0.6} y2={h} stroke={C.lit} strokeWidth={5} />
      {[0.42, 0.52].map((f, i) => (
        <line key={i} x1={w * f} y1={0} x2={w * f} y2={h} stroke="#AEC0C9" strokeWidth={3} strokeDasharray="18 10" strokeDashoffset={-drift} />
      ))}
      {seal && <SealTop x={w * sealX} y={h * sealY} s={0.5} t={t} />}
    </g>
  );
};

// ---------- ring plan world (meters, north up, y grows south) ----------

const LAIR = {x: 40, y: -200};
const SEAL = {x: 30, y: 100};
const bump = (y: number) => ss((180 - y) / 140) * ss((y + 440) / 140);
const routeX = (y: number, A: number) => -A * bump(y);
const minDist = (A: number) => {
  let m = 1e9;
  for (let y = -500; y <= 260; y += 0.5) {
    const d = Math.hypot(routeX(y, A) - LAIR.x, y - LAIR.y);
    if (d < m) m = d;
  }
  return m;
};
const ROUTE_A = (() => {
  let lo = 0, hi = 400;
  for (let i = 0; i < 60; i++) {
    const mid = (lo + hi) / 2;
    if (minDist(mid) < 150) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
})();
const routePath = (y0: number, y1: number, k: number, ox: number, oy: number) => {
  // from y0 (south) to y1 (north) in world meters, scaled by k px per meter about origin (ox, oy)
  let d = '';
  const n = 160;
  for (let i = 0; i <= n; i++) {
    const y = lerp(y0, y1, i / n);
    d += `${i ? 'L' : 'M'}${(ox + routeX(y, ROUTE_A) * k).toFixed(1)} ${(oy + y * k).toFixed(1)} `;
  }
  return d;
};

const RingWorld: React.FC<{t: number; k: number; cx: number; cy: number; fx: number; fy: number; shot: string}> = ({t, k, cx, cy, fx, fy, shot}) => {
  // screen = (cx, cy) + (world - (fx, fy)) * k
  const ox = cx - fx * k;
  const oy = cy - fy * k;
  const P = (x: number, y: number): [number, number] => [ox + x * k, oy + y * k];
  const V = 3.2; // vehicles and seal drawn larger than true scale (illustration)
  const roadW = Math.max(26, 12 * k);
  // the 50 m ring around the seal
  const r50 = shot === 's4b' ? 50 * k * EASE.decel(ramp(t, 21.082, 21.5)) : 50 * k;
  // grader
  let gx = 0, gy = 0, grot = 0, blade = 0;
  const ringEdgeY = SEAL.y + Math.sqrt(50 * 50 - SEAL.x * SEAL.x); // where the old road enters the 50 m ring
  const graderLen = 70 * V / k * (k / 1) / 1; // px length of grader art = 140 * s
  const gs = (V * k) / 9;
  const halfLenM = (70 * gs) / k; // meters from grader center to blade front
  if (shot === 's4b') {
    const stopY = ringEdgeY + halfLenM * 0.55;
    const kk = EASE.decel(ramp(t, 20.25, 21.947));
    gy = lerp(stopY + 95, stopY, kk);
    gx = 0;
    blade = EASE.standard(ramp(t, 21.947, 22.3));
  } else if (shot === 's5a') {
    const stopY = ringEdgeY + halfLenM * 0.55;
    const u = EASE.inOut(ramp(t, 22.5, 25.45));
    gy = lerp(stopY, -470, u);
    gx = routeX(gy, ROUTE_A);
    const dy = 2;
    const ddx = routeX(gy - dy, ROUTE_A) - routeX(gy + dy, ROUTE_A);
    grot = (Math.atan2(ddx, 2 * dy) * 180) / Math.PI;
  } else {
    gy = -560; gx = 0;
  }
  void graderLen;
  // how much of the new route exists
  let builtTo = 260;
  if (shot === 's5a') builtTo = gy + halfLenM * 0.9;
  if (shot === 's5b') builtTo = -700;
  const [sx, sy] = P(SEAL.x, SEAL.y);
  const [lx, ly] = P(LAIR.x, LAIR.y);
  const r150 = shot === 's5b' ? 150 * k * EASE.decel(ramp(t, 26.791, 27.2)) : 0;
  const stakeK = shot === 's4b' ? 0 : shot === 's5a' ? EASE.decel(ramp(t, 24.615, 24.95)) : 1;
  return (
    <g>
      {/* drift around the lair, shaded on the northeast */}
      <ellipse cx={lx + 0.9 * k * 6} cy={ly - 0.9 * k * 4} rx={32 * k / 1.8 + 30} ry={20 * k / 1.8 + 18} fill={C.sb} opacity={0.35} filter="url(#d142blur3)" />
      <ellipse cx={lx} cy={ly} rx={30 * k / 1.8 + 26} ry={18 * k / 1.8 + 16} fill={C.lit} stroke="#D3DEE6" strokeWidth={3} />
      <path d={`M${lx - 30} ${ly + 6} q 30 -18 62 -4`} stroke="#D3DEE6" strokeWidth={4} fill="none" />
      {/* old straight line: faint scraped trace north of the bend start */}
      <line x1={ox} y1={oy + 180 * k} x2={ox} y2={oy - 700 * k} stroke={C.road} strokeWidth={roadW * 0.8} opacity={shot === 's4b' ? 1 : 0.35} strokeDasharray={shot === 's4b' ? undefined : `${18} ${16}`} />
      {/* built road south of the bend, always there */}
      <line x1={ox} y1={oy + 900 * k} x2={ox} y2={oy + 180 * k} stroke={C.road} strokeWidth={roadW} />
      <line x1={ox - roadW / 2} y1={oy + 900 * k} x2={ox - roadW / 2} y2={oy + 180 * k} stroke={C.sb} strokeWidth={3} />
      {shot === 's4b' && <line x1={ox} y1={oy + 180 * k} x2={ox} y2={oy - 700 * k} stroke={C.road} strokeWidth={roadW} />}
      {/* new route as built */}
      {shot !== 's4b' && builtTo < 180 && (
        <g>
          <path d={routePath(180, builtTo, k, ox, oy)} stroke={C.road} strokeWidth={roadW} fill="none" strokeLinecap="round" />
          <path d={routePath(180, builtTo, k, ox - roadW / 2, oy)} stroke={C.sb} strokeWidth={3} fill="none" opacity={0.8} />
          <path d={routePath(180, builtTo, k, ox, oy)} stroke="#AEC0C9" strokeWidth={2} fill="none" strokeDasharray="14 12" />
        </g>
      )}
      {/* rings */}
      <Ring cx={sx} cy={sy} r={r50} w={Math.max(6, k * 1.6)} />
      {r150 > 0 && <Ring cx={lx} cy={ly} r={r150} w={Math.max(6, k * 1.6)} />}
      {/* seal by its hole */}
      <SealTop x={sx} y={sy} s={(V * k) / 7.5} t={t} />
      {/* marker stake in the drift, gold top */}
      {stakeK > 0 && (
        <g transform={`translate(${lx} ${ly}) scale(${stakeK})`}>
          <line x1={4} y1={0} x2={22} y2={-14} stroke={C.deep} strokeWidth={5} opacity={0.5} />
          <rect x={-5} y={-5} width={10} height={10} fill={C.gold} stroke={C.ink} strokeWidth={2} />
        </g>
      )}
      {/* grader */}
      {(shot !== 's5b' || gy > -540) && (() => {
        const [px, py] = P(gx, gy);
        return <GraderTop x={px} y={py} s={gs} rot={grot} blade={blade} />;
      })()}
    </g>
  );
};

// ---------- shots ----------

const S1a: React.FC<{t: number}> = ({t}) => {
  const HZ = 560, f = 900, h = 3;
  const camZ = t * 9;
  const proj = (X: number, Z: number, Y = 0): [number, number] => [540 + (X * f) / Z, HZ + ((h - Y) * f) / Z];
  const roadC = -1.5;
  const marks = [];
  for (let i = 0; i < 90; i++) {
    const zw = i * 3.2 + rnd(i, 4) * 2;
    let zr = zw - (camZ % 288);
    if (zr < 2) zr += 288;
    if (zr > 200) continue;
    const X = roadC + (rnd(i, 5) - 0.5) * 60;
    const [x, y] = proj(X, zr);
    const l = (1.6 * f) / zr;
    marks.push(<line key={i} x1={x} y1={y} x2={x + l} y2={y - l * 0.05} stroke={Math.abs(X - roadC) < 6 ? '#A9BCC6' : '#D3DEE6'} strokeWidth={Math.max(1, 26 / zr)} strokeLinecap="round" />);
  }
  const tracks = [];
  for (let i = 0; i < 40; i++) {
    let zr = i * 4 - (camZ % 4);
    if (zr < 1.5) continue;
    const z2 = zr + 2.2;
    for (const X of [roadC - 1.2, roadC + 1.2]) {
      const [a, b] = proj(X, zr);
      const [c, d] = proj(X, z2);
      tracks.push(<line key={`${i}${X}`} x1={a} y1={b} x2={c} y2={d} stroke="#9FB2BD" strokeWidth={Math.max(1, 60 / zr)} strokeLinecap="round" />);
    }
  }
  const [r1x, r1y] = proj(roadC - 6, 1.2);
  const [r2x, r2y] = proj(roadC + 6, 1.2);
  const vx = 540 + 0;
  const sealZ = 56 - camZ;
  const [sx, sy] = proj(15, sealZ);
  const sealS = (1.6 * f) / sealZ / 55 * 2.3;
  const bank = EASE.standard(ramp(t, 0.45, 0.82)) * -13 * (1 - EASE.standard(ramp(t, 1.0, 1.5)) * 0.6);
  const lift = EASE.standard(ramp(t, 1.15, 1.5));
  const dZ = 6.5 + Math.sin(t * 1.7) * 0.2;
  const [dx, dy] = proj(roadC + 0.6 + Math.sin(t * 2) * 0.15, dZ, 5 + lift * 0.6);
  return (
    <g>
      <rect x={0} y={0} width={W} height={HZ} fill="url(#d142sky)" />
      <circle cx={110} cy={HZ - 30} r={260} fill="url(#d142sun)" />
      <path d={`M0 ${HZ} L0 ${HZ - 14} L120 ${HZ - 22} L240 ${HZ - 10} L400 ${HZ - 18} L620 ${HZ - 8} L820 ${HZ - 20} L1080 ${HZ - 12} L1080 ${HZ} Z`} fill="#CAD7E1" />
      <rect x={0} y={HZ} width={W} height={H - HZ} fill="url(#d142ice)" />
      <path d={`M${vx + (roadC - 6) * 4} ${HZ + 1} L${vx + (roadC + 6) * 4} ${HZ + 1} L${r2x} ${r2y} L${r1x} ${r1y} Z`} fill={C.road} />
      <path d={`M${vx + (roadC - 6) * 4} ${HZ + 1} L${r1x} ${r1y}`} stroke={C.sb} strokeWidth={10} />
      <path d={`M${vx + (roadC + 6) * 4} ${HZ + 1} L${r2x} ${r2y}`} stroke={C.lit} strokeWidth={12} />
      {marks}
      {tracks}
      {sealZ > 2 && <SealSide x={sx} y={sy} s={sealS} t={t} />}
      <Spindrift t={t} n={46} y0={HZ + 20} h={H - HZ - 20} color={C.lit} op={0.9} speed={520} len={110} />
      <DroneRear x={dx} y={dy} s={1.35} roll={bank} t={t} />
    </g>
  );
};

const S1b: React.FC<{t: number}> = ({t}) => {
  const lt = t - 1.5;
  const rise = EASE.decel(ramp(t, 1.5, 2.15));
  const camY = -40 * EASE.standard(ramp(t, 1.5, 2.4));
  const y60 = 980, y120 = 520;
  const dy = lerp(1240, 760, rise) + Math.sin(t * 2.6) * 10 * ramp(t, 2.2, 2.6);
  const l60 = ramp(t, 1.714, 1.9);
  const l120 = ramp(t, 3.055, 3.25);
  return (
    <g transform={`translate(0 ${-camY})`}>
      <rect x={0} y={-100} width={W} height={H + 200} fill="url(#d142sky)" />
      {[0, 1, 2, 3].map((i) => {
        const x = ((rnd(i, 31) * 1400 - t * (40 + i * 18)) % 1500 + 1500) % 1500 - 200;
        return <ellipse key={i} cx={x} cy={260 + i * 300} rx={200 + i * 30} ry={34} fill="#FFFFFF" opacity={0.55} />;
      })}
      <Spindrift t={t} n={30} color="#FFFFFF" op={0.55} speed={340} len={90} />
      {/* the band, floor and ceiling */}
      <rect x={0} y={y120} width={W} height={y60 - y120} fill={C.sb} opacity={0.3} />
      <line x1={0} y1={y120} x2={W} y2={y120} stroke={C.steel} strokeWidth={3} strokeDasharray="22 14" strokeDashoffset={lt * 60} />
      <line x1={0} y1={y60} x2={W} y2={y60} stroke={C.steel} strokeWidth={3} strokeDasharray="22 14" strokeDashoffset={lt * 60} />
      {/* ruler, no zero tick, no surface */}
      <line x1={900} y1={y120 - 120} x2={900} y2={y60 + 120} stroke={C.steel} strokeWidth={5} />
      {[y120, y60].map((y, i) => <line key={i} x1={870} y1={y} x2={930} y2={y} stroke={C.ink} strokeWidth={6} />)}
      <circle cx={900} cy={y60} r={12 + 6 * l60} fill={l60 > 0 ? C.ink : C.steel} opacity={0.3 + 0.7 * l60} />
      <circle cx={900} cy={y120} r={12 + 6 * l120} fill={l120 > 0 ? C.ink : C.steel} opacity={0.3 + 0.7 * l120} />
      <Label x={840} y={y60 + 20} text="60 M" t={t} t0={1.72} anchor="end" />
      <Label x={840} y={y120 + 20} text="120 M" t={t} t0={3.06} anchor="end" />
      <DroneSide x={430} y={dy} s={1.9} roll={lerp(-10, 0, rise) + Math.sin(t * 3) * 2} gimbal={20} t={t} />
    </g>
  );
};

const S1c: React.FC<{t: number}> = ({t}) => {
  const tilt = EASE.standard(ramp(t, 3.75, 4.7));
  const panY = lerp(-260, 0, tilt);
  const py = lerp(1500, 260, EASE.inOut(ramp(t, 3.75, 5.7)));
  // inset locator map, house projection
  const mw = 400, mx = 620, my = 330;
  const mh = akHeight(mw);
  const [bx, by] = akProject(-142.6809287, 70.1374822, {x: mx, y: my, w: mw});
  const pinK = EASE.decel(ramp(t, 5.067, 5.3));
  return (
    <g>
      <g transform={`translate(0 ${panY})`}>
        <rect x={0} y={-400} width={W} height={H + 800} fill={C.snow} />
        <Sastrugi seed={3} n={120} />
        <rect x={360} y={-400} width={250} height={H + 800} fill={C.road} />
        <line x1={360} y1={-400} x2={360} y2={H + 400} stroke={C.sb} strokeWidth={8} />
        <line x1={610} y1={-400} x2={610} y2={H + 400} stroke={C.lit} strokeWidth={10} />
        {[440, 530].map((x, i) => <line key={i} x1={x} y1={-400} x2={x} y2={H + 400} stroke="#A9BCC6" strokeWidth={5} strokeDasharray="40 18" />)}
        <SealTop x={830} y={820} s={1.3} t={t} />
        <PickupTop x={485} y={py} s={2.3} rot={0} />
        <DroneTop x={470} y={-170 + (t - 3.75) * 40} s={2.2} rot={8} t={t} />
      </g>
      <CloudShadows t={t} />
      <Spindrift t={t} n={40} color={C.lit} op={0.85} speed={300} len={80} />
      <g opacity={ramp(t, 4.6, 4.9)}>
        <rect x={mx - 20} y={my - 20} width={mw + 40} height={mh + 40} rx={14} fill={C.lit} stroke={C.steel} strokeWidth={3} />
        <path d={AK_GEO_PATH} transform={`translate(${mx} ${my}) scale(${mw / 1000})`} fill="#C3D1DC" stroke={C.ink} strokeWidth={1000 / mw * 2.4} />
        {pinK > 0 && (
          <g>
            <circle cx={bx} cy={by} r={9 * pinK} fill={C.ink} />
            <circle cx={bx} cy={by} r={18 * pinK} fill="none" stroke={C.ink} strokeWidth={3} opacity={1 - ramp(t, 5.3, 5.7)} />
          </g>
        )}
      </g>
      <Label x={mx + mw / 2} y={my + mh + 90} text="BEAUFORT SEA" t={t} t0={5.07} size={50} />
    </g>
  );
};

const S2a: React.FC<{t: number}> = ({t}) => {
  const push = EASE.standard(ramp(t, 5.7, 7.14));
  const z = lerp(1, 1.12, push);
  const thumb = EASE.standard(ramp(t, 6.2, 6.4)) * (1 - 0.5 * ramp(t, 6.7, 7.0));
  const drift = 1 - EASE.standard(ramp(t, 6.4, 7.0));
  const dxs = 860 + drift * 120 + Math.sin(t * 2) * 6;
  const dys = 300 - drift * 40;
  return (
    <g>
      <rect x={0} y={0} width={W} height={980} fill="url(#d142sky)" />
      <circle cx={80} cy={900} r={300} fill="url(#d142sun)" />
      <rect x={0} y={960} width={W} height={H - 960} fill="url(#d142ice)" />
      <path d="M0 980 L1080 960 L1080 990 L0 1000 Z" fill="#CAD7E1" />
      {/* pickup side view behind */}
      <g transform="translate(40 760)">
        <rect x={0} y={60} width={460} height={130} rx={18} fill="#F7F9FA" stroke={C.ink} strokeWidth={4} />
        <path d="M150 60 L190 0 L330 0 L360 60 Z" fill="#F7F9FA" stroke={C.ink} strokeWidth={4} />
        <path d="M200 12 L320 12 L340 58 L178 58 Z" fill="#2B4A66" />
        <circle cx={100} cy={196} r={44} fill={C.ink} />
        <circle cx={380} cy={196} r={44} fill={C.ink} />
        <ellipse cx={240} cy={244} rx={260} ry={14} fill={C.deep} opacity={0.35} />
      </g>
      <Spindrift t={t} n={40} y0={960} h={600} color={C.lit} op={0.9} speed={380} len={100} />
      <DroneTop x={dxs} y={dys} s={0.9} rot={drift * 25} t={t} />
      <path d={`M${dxs - 60} ${dys + 30} q -40 30 -80 40`} stroke={C.steel} strokeWidth={4} fill="none" opacity={drift * 0.6} strokeDasharray="8 8" />
      <g transform={`translate(540 1180) scale(${z}) translate(-540 -1180)`}>
        <Operator x={520} y={700} s={1.3} t={t} thumb={thumb} look={1} />
      </g>
    </g>
  );
};

const S2b: React.FC<{t: number}> = ({t}) => {
  const bank = EASE.standard(ramp(t, 7.0, 7.2));
  const gim = lerp(15, 70, EASE.standard(ramp(t, 7.2, 7.55)));
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill="url(#d142sky)" />
      {[0, 1, 2].map((i) => {
        const x = ((rnd(i, 41) * 1500 - (t - 7) * 900) % 1500 + 1500) % 1500 - 200;
        return <ellipse key={i} cx={x} cy={300 + i * 380} rx={260} ry={40} fill="#FFFFFF" opacity={0.6} />;
      })}
      <Spindrift t={t} n={26} color="#FFFFFF" op={0.6} speed={900} len={160} />
      <DroneSide x={560 - bank * 30} y={680 + bank * 20} s={4.2} roll={-16 * bank + Math.sin(t * 5) * 1.5} gimbal={gim} t={t} />
    </g>
  );
};

// inside the pickup cab
const CabBack: React.FC<{t: number}> = ({t}) => (
  <g>
    <rect x={0} y={0} width={W} height={H} fill="#2A3442" />
    <path d="M60 120 L1020 120 L1060 760 L20 760 Z" fill="url(#d142sky)" />
    <rect x={20} y={560} width={1040} height={200} fill="url(#d142ice)" />
    <circle cx={160} cy={560} r={240} fill="url(#d142sun)" />
    <Spindrift t={t} n={20} x0={20} y0={560} w={1040} h={190} color={C.lit} op={0.9} speed={300} len={60} />
    <path d="M60 120 L1020 120 L1060 760 L20 760 Z" fill="none" stroke="#1B222C" strokeWidth={26} />
    <path d="M0 760 L1080 760 L1080 1000 Q540 940 0 1000 Z" fill="#1B222C" />
  </g>
);

const S2c: React.FC<{t: number}> = ({t}) => {
  const rack = EASE.inOut(ramp(t, 8.7, 9.1));
  const lean = EASE.standard(ramp(t, 9.2, 9.556));
  const trace = EASE.inOut(ramp(t, 9.556, 10.2));
  const tabX = 500, tabY = 760, tw = 520, th = 380;
  // finger tip in screen space, tracing down the road edge in the picture
  const fx = tabX + tw * 0.6 + trace * 40 - lean * 30, fy = tabY + 60 + trace * 240 + lean * 30;
  const hx = 300 + lean * 30, hy = 620 + lean * 40;
  return (
    <g>
      <CabBack t={t} />
      <g style={{filter: `blur(${(1 - rack) * 9}px)`}}>
        {/* body, seated, turned toward the tablet */}
        <path d={`M-60 1920 Q-80 1060 ${hx - 170} ${hy + 230} Q${hx} ${hy + 170} ${hx + 170} ${hy + 240} Q${hx + 300} ${hy + 340} 560 1920 Z`} fill={C.parka2} stroke={C.ink} strokeWidth={4} />
        <path d={`M${hx - 60} ${hy + 190} Q${hx} ${hy + 230} ${hx + 70} ${hy + 195}`} stroke={C.fur} strokeWidth={30} fill="none" strokeLinecap="round" />
        {/* head, three quarter profile, eyes down to the tablet */}
        <g transform={`translate(${hx} ${hy}) rotate(${10 + lean * 8})`}>
          <path d="M-70 70 Q-80 150 -20 170 L40 170 Q30 120 20 80 Z" fill="#B88B70" />
          <ellipse cx={0} cy={40} rx={92} ry={110} fill={C.skin} />
          <path d="M-98 20 Q-104 -120 0 -124 Q100 -122 98 0 L98 14 L-98 14 Z" fill="#C8D3DC" stroke={C.ink} strokeWidth={4} />
          <rect x={-102} y={-2} width={204} height={30} rx={10} fill="#A9B7C3" stroke={C.ink} strokeWidth={3} />
          <path d="M40 70 Q60 64 78 72" stroke={C.ink} strokeWidth={6} fill="none" strokeLinecap="round" />
          <path d="M84 84 Q102 112 80 120" stroke="#8C6650" strokeWidth={5} fill="none" />
          <path d="M44 148 Q70 146 84 136" stroke="#8C6650" strokeWidth={5} fill="none" />
          <path d="M-92 30 Q-118 120 -60 150" stroke="#4B3A30" strokeWidth={24} fill="none" strokeLinecap="round" />
        </g>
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
          {/* arm to the tablet */}
        <path d={`M${hx + 120} ${hy + 300} Q${hx + 220} ${hy + 420} ${fx - 40} ${fy + 70}`} stroke={C.parka2} strokeWidth={84} fill="none" strokeLinecap="round" />
        <path d={`M${hx + 120} ${hy + 300} Q${hx + 220} ${hy + 420} ${fx - 40} ${fy + 70}`} stroke={C.ink} strokeWidth={3} fill="none" opacity={0.4} />
        <g transform={`translate(${fx} ${fy}) rotate(-35)`}>
          <path d="M-12 0 Q0 -10 12 0 L14 48 Q40 50 46 76 Q48 118 6 126 Q-40 128 -48 96 Q-54 64 -14 50 Z" fill={C.glove} stroke={C.ink} strokeWidth={3} />
          <path d="M-14 50 Q-30 40 -40 56" stroke={C.ink} strokeWidth={3} fill="none" />
        </g>
      </g>
    </g>
  );
};

const WEEK = {x0: 50, y: 720, seg: 140, h: 120};
const WeekStrip: React.FC<{t: number; shot: string}> = ({t, shot}) => {
  const segX = (d: number) => WEEK.x0 + d * WEEK.seg;
  let z = 1, fxs = 540, fys = 720;
  if (shot === 's3a') z = lerp(1.25, 1.0, EASE.decel(ramp(t, 10.2, 11.4)));
  if (shot === 's3b') { z = lerp(1.6, 1.85, EASE.standard(ramp(t, 12.75, 15.0))); fxs = segX(5); }
  if (shot === 's3c') z = lerp(1.25, 1.0, EASE.decel(ramp(t, 15.0, 15.6)));
  const sketch = (d: number) => EASE.inOut(ramp(t, 12.452 + d * 0.07, 12.452 + d * 0.07 + 0.4));
  const pale = shot === 's3a' ? 1 : shot === 's3b' ? 1 : 1 - EASE.accel(ramp(t, 15.823, 16.15));
  const pulse = (i: number) => shot === 's3b' ? 0.5 + 0.5 * Math.max(0, Math.sin((t - 13.818) * 7 - i * 1.6)) * ramp(t, 13.818, 13.9) : 0;
  const dronePos = ((t - 10.2) * 0.45) % 1;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <g transform={`translate(540 ${fys}) scale(${z}) translate(${-fxs} ${-fys})`}>
        <Sastrugi seed={11} n={150} />
        <rect x={-400} y={WEEK.y - 60} width={2000} height={120} fill={C.road} />
        <line x1={-400} y1={WEEK.y - 60} x2={1600} y2={WEEK.y - 60} stroke={C.sb} strokeWidth={6} />
        <line x1={-400} y1={WEEK.y + 60} x2={1600} y2={WEEK.y + 60} stroke={C.lit} strokeWidth={8} />
        {[...Array(8)].map((_, d) => <line key={d} x1={segX(d)} y1={WEEK.y - 150} x2={segX(d)} y2={WEEK.y + 150} stroke={C.deep} strokeWidth={4} opacity={0.55} />)}
        {/* the weekly pass, solid */}
        <rect x={segX(0) + 10} y={WEEK.y - 100} width={WEEK.seg - 20} height={200} rx={14} fill={C.deep} opacity={0.55} />
        <DroneTop x={segX(0) + 30 + dronePos * (WEEK.seg - 60)} y={WEEK.y} s={0.75} rot={90} t={t} />
        {/* the asked passes, pale outlines on days 1, 4, 7 */}
        {[0, 3, 6].map((d, i) => {
          const k = shot === 's3a' ? sketch(i) : 1;
          const per = 2 * (WEEK.seg - 4 + 216);
          return (
            <rect key={d} x={segX(d) + 2} y={WEEK.y - 108} width={WEEK.seg - 4} height={216} rx={16} fill={C.sb} fillOpacity={0.18 * k * pale + (i ? pulse(i) * 0.25 : 0)} stroke={C.steel} strokeWidth={5 * (0.3 + 0.7 * pale)} strokeDasharray={`${per * k} ${per}`} opacity={pale} />
          );
        })}
      </g>
      <CloudShadows t={t} op={0.1} />
      <Spindrift t={t} n={44} color={C.lit} op={0.9} speed={260} len={80} />
      {shot === 's3a' && <Label x={760} y={480} text="COMMISSION ASKED" t={t} t0={11.769} size={50} />}
      {shot === 's3b' && <Label x={540} y={1040} text="EVERY 3 DAYS" t={t} t0={14.502} size={56} />}
      {shot === 's3c' && <Label x={60} y={980} text="KEPT WEEKLY" t={t} t0={15.367} size={54} anchor="start" />}
    </g>
  );
};

const Drift: React.FC<{t: number}> = ({t}) => {
  const push = EASE.standard(ramp(t, 16.2, 18.9));
  const z = lerp(1.0, 1.1, push);
  const walk = EASE.decel(ramp(t, 16.2, 18.282));
  const dogX = lerp(120, 500, walk);
  const sniff = EASE.standard(ramp(t, 17.6, 17.827)) * (1 - 0.6 * ramp(t, 18.0, 18.282)) + 0.3 * Math.max(0, Math.sin((t - 16.2) * 6)) * (1 - ramp(t, 17.5, 17.6));
  const fade = 1 - 0.72 * EASE.standard(ramp(t, 18.282, 18.6));
  const legs = Math.sin((t - 16.2) * 11) * (1 - ramp(t, 18.1, 18.3));
  const G = 1000;
  return (
    <g>
      <rect x={0} y={0} width={W} height={G} fill="url(#d142sky)" />
      <circle cx={60} cy={G - 60} r={280} fill="url(#d142sun)" />
      <g transform={`translate(540 ${G}) scale(${z}) translate(-540 ${-G})`}>
        {/* far ice */}
        <rect x={-200} y={G - 120} width={1500} height={120} fill="#E6EDF2" />
        <path d={`M-200 ${G - 120} L200 ${G - 128} L520 ${G - 116} L900 ${G - 126} L1300 ${G - 118}`} stroke="#CAD7E1" strokeWidth={6} fill="none" />
        {/* sea ice in section, then water */}
        <rect x={-200} y={G} width={1500} height={150} fill="#CFE0E8" />
        {[0, 1, 2, 3].map((i) => <line key={i} x1={-200} y1={G + 30 + i * 32} x2={1300} y2={G + 34 + i * 30} stroke="#BBD2DD" strokeWidth={3} />)}
        <rect x={-200} y={G + 150} width={1500} height={900} fill={C.water} />
        {/* road berm at left */}
        <rect x={-200} y={G - 14} width={330} height={16} fill={C.road} />
        {/* wind packed drift, long and low with a steep lee face, cut open at the front */}
        <path d={`M460 ${G} C560 ${G - 60} 700 ${G - 140} 860 ${G - 158} C1000 ${G - 170} 1120 ${G - 150} 1300 ${G - 120} L1300 ${G} Z`} fill={C.lit} stroke="#C2D1DC" strokeWidth={4} />
        <path d={`M600 ${G} C640 ${G - 40} 700 ${G - 70} 760 ${G - 80} L1300 ${G - 70} L1300 ${G} Z`} fill="#E2EBF1" />
        {[0, 1].map((i) => <path key={i} d={`M${560 + i * 60} ${G - 40 - i * 46} C760 ${G - 100 - i * 30} 980 ${G - 110 - i * 30} 1300 ${G - 70 - i * 40}`} stroke="#D6E1E9" strokeWidth={4} fill="none" />)}
        {/* the hollow, low and irregular, over a small hole kept open in the ice */}
        <path d={`M720 ${G} C722 ${G - 30} 770 ${G - 56} 840 ${G - 52} C910 ${G - 50} 960 ${G - 30} 980 ${G} Z`} fill="#7E97AE" stroke={C.deep} strokeWidth={3} />
        <path d={`M600 ${G} C640 ${G - 40} 700 ${G - 70} 760 ${G - 80} L1060 ${G - 74} C1040 ${G - 40} 1030 ${G - 20} 1040 ${G} Z`} fill="#D3DFE8" opacity={0.7} />
        {/* dotted dog outline, nose down, working along the snow toward the drift */}
        <g transform={`translate(${dogX} ${G - 4}) scale(1.25)`} opacity={fade} fill="none" stroke={C.ink} strokeWidth={7 * (0.55 + 0.45 * fade)} strokeDasharray="2 13" strokeLinecap="round">
          <path d="M-120 -110 Q-60 -130 10 -118 Q40 -114 52 -100 Q30 -70 -40 -72 Q-110 -76 -120 -110" />
          <path d="M-120 -108 Q-150 -112 -168 -146" />
          <path d={`M-112 -86 L${-124 + legs * 14} 0 M-92 -80 L${-84 - legs * 14} 0 M18 -88 L${12 + legs * 14} 0 M38 -96 L${44 - legs * 14} 0`} />
          <g transform={`translate(52 -104) rotate(${10 + sniff * 50})`}>
            <path d="M0 0 Q24 -30 60 -24 L92 -10 Q98 2 84 8 L40 16 Q8 16 0 0" />
            <path d="M22 -24 L16 -54 L36 -30" />
          </g>
        </g>
        <Spindrift t={t} n={40} y0={G - 420} h={430} color={C.lit} op={0.95} speed={360} len={70} />
      </g>
    </g>
  );
};

const S4a: React.FC<{t: number}> = ({t}) => {
  const push = EASE.standard(ramp(t, 18.9, 20.25));
  const z = lerp(1, 1.08, push);
  const reach = EASE.decel(ramp(t, 19.2, 19.892));
  const tabX = 140, tabY = 330, tw = 800, th = 600;
  const sx = tabX + tw * 0.88, sy = tabY + th * 0.4;
  const fx = lerp(tabX + 300, sx + 6, reach), fy = lerp(tabY + th + 260, sy + 14, reach);
  const press = ramp(t, 19.892, 19.95) * (1 - 0.5 * ramp(t, 20.0, 20.25));
  return (
    <g transform={`translate(540 700) scale(${z}) translate(-540 -700)`}>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#2A3442" />
      <rect x={-100} y={-100} width={W + 200} height={300} fill="#3A4A5C" />
      <g transform={`translate(${tabX} ${tabY})`}>
        <rect x={-30} y={-30} width={tw + 60} height={th + 60} rx={36} fill="#11161C" />
        <svg x={0} y={0} width={tw} height={th}>
          <FeedPicture w={tw} h={th} t={t} seal={true} sealX={0.88} sealY={0.4} />
        </svg>
      </g>
      {press > 0 && <circle cx={sx} cy={sy} r={40 + press * 10} fill="none" stroke={C.ink} strokeWidth={0} />}
      {/* gloved finger comes in and stops on the seal */}
      <g transform={`translate(${fx} ${fy + press * 4}) rotate(-20)`}>
        <rect x={-16} y={0} width={32} height={100} rx={16} fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <path d="M-60 80 Q-70 220 0 260 Q80 250 70 90 Z" fill={C.glove} stroke={C.ink} strokeWidth={3} />
        <path d="M-60 250 Q0 300 60 250 L80 600 L-80 600 Z" fill={C.parka2} />
      </g>
      {/* her hood and shoulder, out of focus in the foreground */}
      <g style={{filter: 'blur(7px)'}}>
        <path d="M-160 1500 Q-170 920 80 840 Q240 810 320 930 Q360 1120 300 1500 Z" fill={C.parka2} />
        <ellipse cx={60} cy={760} rx={170} ry={190} fill={C.parka2} />
        <ellipse cx={110} cy={770} rx={120} ry={150} fill="none" stroke={C.fur} strokeWidth={26} />
      </g>
    </g>
  );
};

const RingShot: React.FC<{t: number; shot: string}> = ({t, shot}) => {
  let k = 4.5, fx = SEAL.x - 18, fy = SEAL.y + 20, cy = 700;
  if (shot === 's5a') {
    const u = EASE.inOut(ramp(t, 22.5, 25.4));
    k = lerp(4.2, 1.85, u);
    fx = lerp(SEAL.x - 18, 30, u);
    fy = lerp(SEAL.y + 40, -95, u);
  }
  if (shot === 's5b') {
    const u = EASE.decel(ramp(t, 25.5, 26.4));
    k = lerp(1.85, 1.75, u);
    fx = 30; fy = -95;
  }
  const settle = shot === 's4b' ? 1 + 0.02 * (1 - EASE.decel(ramp(t, 21.3, 21.8))) * ramp(t, 21.08, 21.3) : 1;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={C.snow} />
      <g transform={`translate(540 ${cy}) scale(${settle}) translate(-540 ${-cy})`}>
        <Sastrugi seed={19} n={160} />
        <RingWorld t={t} k={k} cx={540} cy={cy} fx={fx} fy={fy} shot={shot} />
      </g>
      <CloudShadows t={t} op={0.1} />
      <Spindrift t={t} n={38} color={C.lit} op={0.9} speed={240} len={70} />
      {shot === 's4b' && (() => {
        const sx = 540 + (SEAL.x - fx) * k, sy = cy + (SEAL.y - fy) * k;
        return <Label x={sx + 50 * k * 0.72 + 40} y={sy - 50 * k * 0.72 - 20} text="50 M" t={t} t0={21.515} size={60} />;
      })()}
      {shot === 's5b' && (() => {
        const lx = 540 + (LAIR.x - fx) * k, ly = cy + (LAIR.y - fy) * k;
        const sx = 540 + (SEAL.x - fx) * k, sy = cy + (SEAL.y - fy) * k;
        return (
          <g>
            <Label x={lx + 150 * k * 0.71 + 70} y={ly + 150 * k * 0.71 + 60} text="150 M" t={t} t0={27.275} size={60} />
            <Label x={sx + 150} y={sy + 20} text="50 M" t={t} t0={25.5} size={44} />
          </g>
        );
      })()}
    </g>
  );
};

const D142Film: React.FC<Props> = ({shot, frame}) => {
  const t = frame / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  if (id === 's1a') body = <S1a t={t} />;
  else if (id === 's1b') body = <S1b t={t} />;
  else if (id === 's1c') body = <S1c t={t} />;
  else if (id === 's2a') body = <S2a t={t} />;
  else if (id === 's2b') body = <S2b t={t} />;
  else if (id === 's2c') body = <S2c t={t} />;
  else if (id === 's3a' || id === 's3b' || id === 's3c') body = <WeekStrip t={t} shot={id} />;
  else if (id === 's3d') body = <Drift t={t} />;
  else if (id === 's4a') body = <S4a t={t} />;
  else body = <RingShot t={t} shot={id} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      {body}
    </svg>
  );
};

export default D142Film;
export const D142_ROUTE_A = ROUTE_A;

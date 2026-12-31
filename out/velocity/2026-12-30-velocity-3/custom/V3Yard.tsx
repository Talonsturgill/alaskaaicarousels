import React from 'react';
import {H, W} from '../core';

// SUBZERO YARD AT NIGHT, edition 2026-12-30-velocity-3. Every shot of the film is drawn here.
// Palette: ice #CFE3EE, frost #F2F6F8, steel #4A5560, night slate #1E2830, sodium amber #E39B3A.

const ICE = '#CFE3EE';
const FROST = '#F2F6F8';
const STEEL = '#4A5560';
const SLATE = '#1E2830';
const NIGHT = '#0E151B';
const AMBER = '#E39B3A';
const INK = '#141B21';
const SANS = 'Inter, DejaVu Sans, sans-serif';
const MONO = 'JetBrains Mono, DejaVu Sans Mono, monospace';
const FPS = 30;
const TX = 510; // centre of the text-safe band x 120 to 900

type Props = {film: any; shot: any; frame: number; cam: any; scene: any};

const c01 = (x: number) => Math.max(0, Math.min(1, x));
const sm = (x: number) => {
  const t = c01(x);
  return t * t * (3 - 2 * t);
};
const outCubic = (x: number) => 1 - Math.pow(1 - c01(x), 3);
const backOut = (x: number) => {
  const t = c01(x);
  const s = 1.6;
  return 1 + (s + 1) * Math.pow(t - 1, 3) + s * Math.pow(t - 1, 2);
};
const hash = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

// word time in film seconds, from prep's film.json timing
function wordS(film: any, line: string, word: string, occ = 1): number {
  const L = (film?.timing?.lines || []).find((l: any) => l.line_id === line);
  if (!L) return 0;
  const norm = (s: string) => s.toLowerCase().replace(/[^a-z0-9]/g, '');
  let n = 0;
  for (const w of L.words || []) {
    if (norm(w.w) === norm(word)) {
      n += 1;
      if (n === occ) return w.s;
    }
  }
  return L.start_s;
}

const Label: React.FC<{x?: number; y: number; size: number; text: string; k: number; color?: string; font?: string; weight?: number; anchor?: string; spacing?: number}> = ({
  x = TX, y, size, text, k, color = FROST, font = SANS, weight = 800, anchor = 'middle', spacing = 1,
}) => (
  <text x={x} y={y + (1 - outCubic(k)) * 18} fontFamily={font} fontWeight={weight} fontSize={size}
    fill={color} textAnchor={anchor as any} letterSpacing={spacing} opacity={outCubic(k)}
    style={{paintOrder: 'stroke'}} stroke={NIGHT} strokeWidth={size * 0.08} strokeOpacity={0.55}>
    {text}
  </text>
);

// ---------------------------------------------------------------- snow

function Snow({T, n, wind, speed, seed, big = 1}: {T: number; n: number; wind: number; speed: number; seed: number; big?: number}) {
  const out: any[] = [];
  for (let i = 0; i < n; i++) {
    const r = (1.2 + hash(i + seed) * 3.2) * big;
    const sp = speed * (0.6 + hash(i * 3 + seed) * 0.8);
    const x = ((hash(i * 7 + seed) * (W + 300) + wind * sp * T + Math.sin(T * 1.3 + i) * 12) % (W + 300) + (W + 300)) % (W + 300) - 150;
    const y = ((hash(i * 11 + seed) * (H + 200) + sp * T) % (H + 200)) - 100;
    out.push(<circle key={i} cx={x} cy={y} r={r} fill={FROST} opacity={0.35 + hash(i + 9) * 0.45} />);
  }
  return <g>{out}</g>;
}

// ---------------------------------------------------------------- truck (side view, facing left)
function Truck({x, y, s, T, frost = 0, lampOn = 0, puff = 1}: {x: number; y: number; s: number; T: number; frost?: number; lampOn?: number; puff?: number}) {
  const puffs: any[] = [];
  for (let i = 0; i < 9; i++) {
    const age = ((T * 0.55 + i / 9) % 1);
    const px = 520 + age * 160 + Math.sin(age * 6 + i) * 18;
    const py = -360 - age * 420;
    puffs.push(<circle key={i} cx={px} cy={py} r={(26 + age * 90) * puff} fill={ICE} opacity={(1 - age) * 0.22} />);
  }
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {/* shadow */}
      <ellipse cx={420} cy={6} rx={520} ry={22} fill={NIGHT} opacity={0.6} />
      {/* frame rail and fuel tank */}
      <rect x={-20} y={-150} width={880} height={36} fill={INK} />
      <rect x={300} y={-140} width={190} height={84} rx={36} fill={STEEL} />
      <rect x={300} y={-128} width={190} height={14} rx={7} fill={FROST} opacity={0.5} />
      {/* hood */}
      <path d="M -40 -150 L -40 -300 Q -36 -340 10 -348 L 250 -362 L 262 -150 Z" fill={'#2C3843'} />
      <path d="M -36 -296 L 250 -330" stroke={ICE} strokeWidth={4} opacity={0.35} />
      {/* grille and bumper */}
      <rect x={-58} y={-312} width={34} height={150} rx={6} fill={STEEL} />
      {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={-54} y={-302 + i * 20} width={26} height={7} fill={INK} />)}
      <rect x={-74} y={-170} width={70} height={40} rx={6} fill={STEEL} />
      {/* headlight */}
      <circle cx={-34} cy={-200} r={14} fill={FROST} opacity={0.9} />
      <path d="M -40 -200 L -420 -260 L -420 -120 Z" fill={FROST} opacity={0.06} />
      {/* cab */}
      <path d="M 250 -362 L 300 -560 Q 306 -582 330 -582 L 470 -582 L 470 -150 L 262 -150 Z" fill={'#33414D'} />
      {/* windshield with frost */}
      <path d="M 280 -380 L 318 -540 L 452 -540 L 452 -380 Z" fill={'#0b1116'} />
      <path d="M 280 -380 L 318 -540 L 452 -540 L 452 -380 Z" fill={FROST} opacity={0.12 + 0.55 * frost} />
      {frost > 0.02 && [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => (
        <path key={i} d={`M ${300 + i * 15} ${-385 - hash(i) * 20} l ${8 + hash(i + 3) * 30} ${-40 * frost - hash(i + 5) * 60 * frost} l ${10} ${-20 * frost}`}
          stroke={FROST} strokeWidth={2.4} opacity={0.75 * frost} fill="none" />
      ))}
      {/* dash glow seen through the glass */}
      <rect x={300} y={-400} width={60} height={18} fill={AMBER} opacity={0.15 + 0.6 * lampOn} />
      {/* door, step, mirror */}
      <rect x={330} y={-360} width={120} height={190} rx={8} fill="none" stroke={INK} strokeWidth={5} />
      <rect x={350} y={-250} width={34} height={8} rx={4} fill={FROST} opacity={0.6} />
      <rect x={340} y={-150} width={90} height={14} fill={STEEL} />
      <rect x={262} y={-520} width={10} height={110} fill={STEEL} />
      {/* sleeper */}
      <rect x={470} y={-600} width={200} height={450} rx={10} fill={'#2C3843'} />
      <rect x={470} y={-600} width={200} height={12} fill={ICE} opacity={0.6} />
      {/* stack */}
      <rect x={510} y={-760} width={26} height={600} rx={8} fill={'#8A98A4'} />
      <rect x={514} y={-760} width={8} height={600} fill={FROST} opacity={0.6} />
      {/* frost on top edges */}
      <path d="M -40 -300 Q -36 -340 10 -348 L 250 -362" stroke={FROST} strokeWidth={7} fill="none" opacity={0.75} />
      <path d="M 300 -580 L 470 -582" stroke={FROST} strokeWidth={8} opacity={0.8} />
      {/* fifth wheel and back */}
      <rect x={670} y={-200} width={210} height={50} fill={INK} />
      {/* wheels */}
      {[60, 640, 790].map((wx, i) => (
        <g key={i}>
          <circle cx={wx} cy={-60} r={78} fill={INK} />
          <circle cx={wx} cy={-60} r={40} fill={STEEL} />
          <circle cx={wx} cy={-60} r={14} fill={ICE} opacity={0.7} />
          <path d={`M ${wx - 70} ${-112} A 78 78 0 0 1 ${wx + 70} ${-112}`} stroke={FROST} strokeWidth={5} fill="none" opacity={0.5} />
        </g>
      ))}
      {/* exhaust in the lamp light */}
      <g>{puffs}</g>
    </g>
  );
}

// ---------------------------------------------------------------- driver (hooded parka, no face)
function Driver({x, y, s, turn, lean = 0, T}: {x: number; y: number; s: number; turn: number; lean?: number; T: number}) {
  // turn 0 faces the viewer's left, 1 faces the truck (right)
  const fx = lerp(-14, 16, turn);
  const breath = (T * 0.8) % 1;
  return (
    <g transform={`translate(${x},${y}) rotate(${lean}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={90} ry={12} fill={NIGHT} opacity={0.6} />
      {/* boots and legs */}
      <rect x={-46} y={-150} width={36} height={150} rx={10} fill={INK} />
      <rect x={10} y={-150} width={36} height={150} rx={10} fill={INK} />
      {/* parka */}
      <path d="M -78 -150 Q -86 -330 -54 -380 L 54 -380 Q 86 -330 78 -150 Z" fill={'#26313B'} />
      <path d="M 0 -380 L 0 -150" stroke={INK} strokeWidth={4} />
      <path d="M -78 -170 L 78 -170" stroke={AMBER} strokeWidth={8} opacity={0.85} />
      {/* arm toward the truck */}
      <path d={`M 50 -350 Q ${90 + turn * 20} -280 ${70 + turn * 30} -210`} stroke={'#26313B'} strokeWidth={34} strokeLinecap="round" fill="none" />
      {/* hood with fur ring and dark opening */}
      <ellipse cx={0} cy={-430} rx={62} ry={70} fill={'#26313B'} />
      <ellipse cx={fx} cy={-424} rx={40} ry={48} fill={"#8FA1AD"} opacity={0.85} />
      <ellipse cx={fx * 1.2} cy={-422} rx={28} ry={36} fill={INK} />
      {/* breath */}
      <circle cx={fx * 3 + (turn > 0.5 ? 40 : -40) * breath} cy={-420 - breath * 30} r={10 + breath * 26} fill={FROST} opacity={(1 - breath) * 0.3} />
    </g>
  );
}

// ---------------------------------------------------------------- lamp
function Lamp({x, top, ground, glow}: {x: number; top: number; ground: number; glow: number}) {
  return (
    <g>
      <defs>
        <linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={AMBER} stopOpacity={0.55 * glow} />
          <stop offset="1" stopColor={AMBER} stopOpacity={0.05} />
        </linearGradient>
        <radialGradient id="pool">
          <stop offset="0" stopColor={AMBER} stopOpacity={0.45 * glow} />
          <stop offset="1" stopColor={AMBER} stopOpacity={0} />
        </radialGradient>
      </defs>
      <ellipse cx={x - 260} cy={ground} rx={520} ry={90} fill="url(#pool)" />
      <path d={`M ${x - 40} ${top + 20} L ${x - 680} ${ground} L ${x + 120} ${ground} Z`} fill="url(#cone)" />
      <rect x={x} y={top} width={16} height={ground - top} fill={INK} />
      <path d={`M ${x + 8} ${top} L ${x - 50} ${top} L ${x - 60} ${top + 18}`} stroke={INK} strokeWidth={12} fill="none" />
      <ellipse cx={x - 58} cy={top + 22} rx={34} ry={12} fill={AMBER} />
      <circle cx={x - 58} cy={top + 26} r={60} fill={AMBER} opacity={0.25 * glow} />
    </g>
  );
}


// ---------------------------------------------------------------- paper
function Paper({x, y, w, h, rot = 0, children}: {x: number; y: number; w: number; h: number; rot?: number; children?: any}) {
  return (
    <g transform={`rotate(${rot} ${x + w / 2} ${y + h / 2})`}>
      <rect x={x + 14} y={y + 18} width={w} height={h} fill={NIGHT} opacity={0.55} />
      <rect x={x} y={y} width={w} height={h} fill={FROST} />
      <rect x={x} y={y} width={w} height={h} fill={ICE} opacity={0.35} />
      {children}
    </g>
  );
}

function Rows({x, y, w, n, gap, k = 1, color = '#9AA9B4', seed = 1, h = 12}: {x: number; y: number; w: number; n: number; gap: number; k?: number; color?: string; seed?: number; h?: number}) {
  const out: any[] = [];
  for (let i = 0; i < n; i++) {
    const ki = c01(k * (n + 3) - i);
    const len = w * (0.62 + hash(i + seed) * 0.38) * (i % 6 === 5 ? 0.55 : 1);
    out.push(<rect key={i} x={x} y={y + i * gap} width={len * outCubic(ki)} height={h} rx={3} fill={color} opacity={0.85} />);
  }
  return <g>{out}</g>;
}

function Stamp({x, y, text, size, k, rot = -6, color = AMBER}: {x: number; y: number; text: string; size: number; k: number; rot?: number; color?: string}) {
  const sc = lerp(1.35, 1, outCubic(k));
  const w = text.length * size * 0.62 + 50;
  return (
    <g opacity={c01(k * 3)} transform={`translate(${x},${y}) rotate(${rot}) scale(${sc})`}>
      <rect x={-w / 2} y={-size * 0.95} width={w} height={size * 1.3} rx={10} fill="none" stroke={color} strokeWidth={8} />
      <text x={0} y={0} fontFamily={MONO} fontWeight={800} fontSize={size} fill={color} textAnchor="middle">{text}</text>
    </g>
  );
}


// ---------------------------------------------------------------- oversize backdrop, so no push or drift shows a canvas edge
const BG: React.FC<{fill: string}> = ({fill}) => <rect x={-400} y={-400} width={W + 800} height={H + 800} fill={fill} />;

// ---------------------------------------------------------------- the yard (s1-a, s5-b, s6-c)
function Yard({T, film, variant, shot}: {T: number; film: any; variant: 'low' | 'high'; shot: any}) {
  const low = variant === 'low';
  const horizon = low ? 1010 : 640;
  const ground = low ? 1180 : 1080;
  let frost = 0.15;
  let turn = 0;
  let lean = 0;
  let dx = 0;
  let merc = 1; // 1 = above the zero mark (frame 0 state), 0 = below it
  const sid = shot.shot_id;
  const end = (shot.from + shot.dur) / FPS;
  if (sid === 's1-a') {
    const tz = wordS(film, 'l1', 'zero');
    const tc = wordS(film, 'l1', 'commenters');
    merc = 1 - sm((T - (tz - 0.3)) / 0.35);
    turn = sm((T - (tc - 0.3)) / 0.35);
  }
  if (sid === 's5-b') {
    const te = wordS(film, 'l5', 'extreme');
    const tc = wordS(film, 'l5', 'conditions');
    lean = -9 * sm((T - (te - 0.3)) / 0.35);
    dx = 40 * sm((T - (te - 0.3)) / 1.6);
    frost = 0.15 + 0.85 * sm((T - (tc - 0.35)) / 0.55);
    turn = 1;
    merc = 0;
  }
  if (sid === 's6-c') {
    const tb = wordS(film, 'l6', 'below');
    turn = sm((T - (tb - 0.3)) / 0.35) * (1 - sm((T - (end - 0.55)) / 0.45));
    merc = sm((T - (end - 0.55)) / 0.45);
  }
  const mercY = lerp(800, 720, merc);
  return (
    <g>
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={'#081016'} />
          <stop offset="1" stopColor={SLATE} />
        </linearGradient>
        <linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={'#7C909D'} />
          <stop offset="1" stopColor={ICE} />
        </linearGradient>
      </defs>
      <rect x={-400} y={-400} width={W + 800} height={horizon + 400} fill="url(#sky)" />
      <path d={`M -400 ${horizon - 60} L 160 ${horizon - 130} L 330 ${horizon - 80} L 520 ${horizon - 170} L 760 ${horizon - 90} L 1480 ${horizon - 150} L 1480 ${horizon} L -400 ${horizon} Z`} fill={'#233039'} />
      <path d={`M -400 ${horizon - 60} L 160 ${horizon - 130} L 330 ${horizon - 80} L 520 ${horizon - 170} L 760 ${horizon - 90} L 1480 ${horizon - 150}`} stroke={ICE} strokeWidth={3} opacity={0.35} fill="none" />
      <rect x={-400} y={horizon} width={W + 800} height={H - horizon + 600} fill="url(#snowg)" />
      {[...Array(20)].map((_, i) => (
        <rect key={i} x={-240 + i * 80} y={horizon - 50} width={5} height={50} fill={INK} opacity={0.7} />
      ))}
      <rect x={-400} y={horizon - 44} width={W + 800} height={3} fill={INK} opacity={0.6} />
      <rect x={-400} y={horizon - 24} width={W + 800} height={3} fill={INK} opacity={0.6} />
      <path d={`M -400 ${ground + 50} Q 540 ${ground - 20} 1480 ${ground + 40}`} stroke={'#93A8B5'} strokeWidth={18} fill="none" opacity={0.5} />
      {low ? (
        <>
          <Lamp x={930} top={250} ground={ground} glow={1} />
          <Truck x={210} y={ground} s={0.92} T={T} frost={frost} puff={0.6} />
          <Driver x={200 + dx} y={ground + 20} s={0.95} turn={turn} lean={lean} T={T} />
          {/* yard thermometer clamped to the lamp post, clear of the truck */}
          <g>
            <rect x={946} y={620} width={20} height={12} fill={INK} />
            <rect x={962} y={560} width={56} height={330} rx={28} fill={'#0b1116'} stroke={ICE} strokeWidth={5} />
            <rect x={982} y={mercY} width={16} height={860 - mercY} rx={8} fill={FROST} />
            <circle cx={990} cy={872} r={22} fill={FROST} />
            <rect x={950} y={652} width={80} height={6} fill={AMBER} />
          </g>
        </>
      ) : (
        <>
          <Lamp x={1000} top={330} ground={ground} glow={1} />
          <Truck x={300} y={ground - 60} s={0.6} T={T} frost={frost} />
          <Driver x={230 + dx} y={ground - 30} s={0.6} turn={turn} lean={lean} T={T} />
        </>
      )}
      <Snow T={T} n={low ? 70 : 150} wind={low ? 0.3 : 1.6} speed={low ? 90 : 220} seed={low ? 3 : 17} big={low ? 1.1 : 1.3} />
    </g>
  );
}

function Payoff({T, film, endS}: {T: number; film: any; endS: number}) {
  const te = wordS(film, 'l6', 'every');
  const k = c01((T - te) / 0.18);
  const fade = 1 - sm((T - (endS - 0.55)) / 0.45);
  if (k <= 0 || fade <= 0) return null;
  return (
    <g opacity={fade}>
      <g transform={`translate(335,495) scale(${lerp(1.25, 1, outCubic(k))}) translate(-335,-495)`} opacity={c01(k * 3)}>
        <rect x={140} y={335} width={390} height={320} rx={18} fill={NIGHT} opacity={0.78} />
        <rect x={140} y={335} width={390} height={320} rx={18} fill="none" stroke={AMBER} strokeWidth={7} />
        <text x={335} y={482} fontFamily={MONO} fontWeight={800} fontSize={140} fill={AMBER} textAnchor="middle">200</text>
        <text x={335} y={552} fontFamily={MONO} fontWeight={800} fontSize={50} fill={FROST} textAnchor="middle">mg/hp-hr NOx</text>
        <text x={335} y={620} fontFamily={SANS} fontWeight={800} fontSize={50} fill={ICE} textAnchor="middle">UPPER LIMIT</text>
      </g>
    </g>
  );
}

// ---------------------------------------------------------------- s1-b the derate lamp
function Dash({T, film}: {T: number; film: any}) {
  const td = wordS(film, 'l1', 'derates');
  const on = sm((T - (td - 0.05)) / 0.12);
  const flick = on * (0.85 + 0.15 * Math.sin(T * 40));
  return (
    <g>
      <BG fill={NIGHT} />
      <rect x={40} y={420} width={1000} height={620} rx={60} fill={'#121a20'} stroke={STEEL} strokeWidth={6} />
      {[260, 820].map((cx, i) => (
        <g key={i}>
          <circle cx={cx} cy={720} r={170} fill={'#0b1116'} stroke={STEEL} strokeWidth={8} />
          {[...Array(13)].map((_, j) => {
            const a = (-210 + j * 20) * Math.PI / 180;
            return <line key={j} x1={cx + Math.cos(a) * 150} y1={720 + Math.sin(a) * 150} x2={cx + Math.cos(a) * 128} y2={720 + Math.sin(a) * 128} stroke={ICE} strokeWidth={4} opacity={0.7} />;
          })}
          <line x1={cx} y1={720} x2={cx + Math.cos((i ? -150 : -120) * Math.PI / 180) * 120} y2={720 + Math.sin((i ? -150 : -120) * Math.PI / 180) * 120} stroke={ICE} strokeWidth={6} />
        </g>
      ))}
      <g transform="translate(540,640)" opacity={0.25 + 0.75 * flick}>
        <circle cx={0} cy={20} r={120 * on} fill={AMBER} opacity={0.25} />
        <path d="M -70 -10 L -40 -10 L -40 -30 L 30 -30 L 30 -10 L 60 -10 L 60 30 L 76 30 L 76 -2 L 90 -2 L 90 70 L 76 70 L 76 46 L 60 46 L 60 70 L -20 70 L -40 50 L -70 50 Z"
          fill={on > 0.5 ? AMBER : STEEL} />
      </g>
      <text x={TX} y={830} fontFamily={MONO} fontWeight={800} fontSize={72} fill={on > 0.5 ? AMBER : '#33414D'} textAnchor="middle" opacity={0.4 + 0.6 * flick}>DERATE</text>
      {[...Array(40)].map((_, i) => {
        const side = i % 4;
        const px = side === 0 ? hash(i) * 200 : side === 1 ? W - hash(i) * 200 : hash(i) * W;
        const py = side === 2 ? 380 + hash(i + 1) * 120 : side === 3 ? 1060 - hash(i + 1) * 100 : 400 + hash(i + 2) * 700;
        return <ellipse key={i} cx={px} cy={py} rx={10 + hash(i + 4) * 26} ry={6 + hash(i + 6) * 12} fill={FROST} opacity={0.12 + 0.1 * hash(i + 8)} />;
      })}
    </g>
  );
}

// ---------------------------------------------------------------- s1-c the comment letter, written in the cab
function Letter({T, film}: {T: number; film: any}) {
  const ts = wordS(film, 'l1', 'safety');
  const hk = sm((T - (ts - 0.1)) / 0.5);
  const hx = lerp(180, 860, hk);
  const tl = wordS(film, 'l1', 'concern') + 0.4;
  const lift = sm((T - (tl - 0.15)) / 0.3);
  return (
    <g>
      <BG fill={STEEL} />
      {[...Array(60)].map((_, i) => (
        <path key={i} d={`M ${hash(i) * W} ${hash(i + 2) * H} l ${30 - hash(i + 4) * 60} ${30 - hash(i + 6) * 60}`} stroke={FROST} strokeWidth={2} opacity={0.35} />
      ))}
      <g transform={`translate(${30 * lift},${-40 * lift}) rotate(${3 * lift} 540 720)`}>
      <Paper x={140} y={360} w={800} h={720} rot={-2}>
        <text x={185} y={450} fontFamily={SANS} fontWeight={800} fontSize={56} fill={SLATE}>COMMENT TO EPA</text>
        <text x={185} y={516} fontFamily={MONO} fontWeight={800} fontSize={48} fill={STEEL}>FROM ALASKA</text>
        <rect x={180} y={540} width={700} height={5} fill={AMBER} />
        <Rows x={185} y={580} w={680} n={4} gap={34} color={'#8E9DA8'} seed={12} />
        <rect x={176} y={740} width={hx - 176} height={84} rx={8} fill={AMBER} opacity={0.55} />
        <text x={190} y={800} fontFamily={SANS} fontWeight={800} fontSize={54} fill={SLATE}>SAFETY OF SCR DERATES</text>
        <Rows x={185} y={860} w={680} n={5} gap={34} color={'#8E9DA8'} seed={19} />
      </Paper>
      </g>
      {/* gloved hand and marker following the highlight, then lifting the letter */}
      <g transform={`translate(${hx + 30 * lift},${830 - 40 * lift})`}>
        <path d="M 0 0 L 120 150 L 560 420" stroke={'#26313B'} strokeWidth={96} strokeLinecap="round" fill="none" />
        <rect x={-10} y={-8} width={150} height={30} rx={10} fill={AMBER} transform="rotate(48)" />
      </g>
    </g>
  );
}

// ---------------------------------------------------------------- s2-a EPA's desk: the letters land, the rule lands
function Desk({T, film, T0}: {T: number; film: any; T0: number}) {
  const tr = wordS(film, 'l2', 'epa');
  const te = tr;
  const pk = outCubic((T - (tr - 0.25)) / 0.25);
  const sc = lerp(1.18, 1, pk);
  const blur = 8 * (1 - sm((T - T0) / 0.5));
  return (
    <g>
      <BG fill={SLATE} />
      <ellipse cx={540} cy={700} rx={640} ry={560} fill={ICE} opacity={0.07} />
      <defs><filter id="rack2"><feGaussianBlur stdDeviation={blur} /></filter></defs>
      <g filter="url(#rack2)">
        {/* comment tray at the foot of the desk */}
        <rect x={150} y={930} width={780} height={150} rx={14} fill={'#26313B'} stroke={STEEL} strokeWidth={6} />
        {[0, 1, 2, 3].map((i) => {
          const drop = outCubic((T - (T0 + 0.02 + i * 0.05)) / 0.22);
          return <rect key={i} x={200 + i * 16} y={lerp(700, 905 - i * 10, drop)} width={680} height={40} rx={4} fill={FROST} opacity={c01(drop * 4)} />;
        })}
        <text x={TX} y={1050} fontFamily={MONO} fontWeight={800} fontSize={48} fill={ICE} textAnchor="middle">COMMENTS</text>
        {pk > 0 && (
          <g transform={`translate(540,620) scale(${sc}) translate(-540,-620)`} opacity={c01(pk * 3)}>
            <Paper x={160} y={360} w={760} h={520} rot={-1}>
              <text x={200} y={450} fontFamily={SANS} fontWeight={800} fontSize={64} fill={SLATE}>FINAL RULE</text>
              <text x={200} y={510} fontFamily={SANS} fontWeight={700} fontSize={48} fill={STEEL}>NOx UPPER LIMIT FOR NCP</text>
              <rect x={190} y={530} width={700} height={5} fill={AMBER} />
              <text x={200} y={600} fontFamily={MONO} fontWeight={800} fontSize={50} fill={SLATE}>91 FR 87508</text>
              <Rows x={200} y={640} w={680} n={7} gap={30} color={'#8E9DA8'} seed={4} />
            </Paper>
          </g>
        )}
      </g>
    </g>
  );
}

// ---------------------------------------------------------------- s2-b and s4-a the tool panel
function Tool({T, film, mode}: {T: number; film: any; mode: 'open' | 'close'}) {
  const ts = wordS(film, 'l2', 'super');
  const tn = wordS(film, 'l4', 'nothing');
  const tt = wordS(film, 'l4', 'says');
  const k = mode === 'open' ? outCubic((T - (ts - 0.2)) / 0.3) : 1;
  const shut = mode === 'close' ? sm((T - (tn - 0.2)) / 0.3) : 0;
  const blink = mode === 'open' || shut < 0.5 ? (Math.floor(T * 3) % 2 === 0 ? 1 : 0) : 0;
  const big = mode === 'close';
  return (
    <g>
      <BG fill={SLATE} />
      <Paper x={110} y={360} w={860} h={760} rot={-1}>
        <text x={175} y={450} fontFamily={SANS} fontWeight={800} fontSize={50} fill={SLATE}>NEW DIESEL RULE</text>
        <Rows x={175} y={500} w={720} n={18} gap={33} color={'#8E9DA8'} seed={33} />
      </Paper>
      <g transform={`translate(540,760) scale(${big ? 1.08 : 1},${(big ? 1.08 : 1) * k}) translate(-540,-760)`} opacity={c01(k * 2)}>
        <rect x={170} y={600} width={740} height={320} rx={22} fill={NIGHT} stroke={AMBER} strokeWidth={6} />
        <text x={TX} y={700} fontFamily={SANS} fontWeight={800} fontSize={58} fill={AMBER} textAnchor="middle">EPA-APPROVED</text>
        <text x={TX} y={772} fontFamily={SANS} fontWeight={800} fontSize={58} fill={FROST} textAnchor="middle">SI CHAT TOOL</text>
        <rect x={220} y={826} width={360} height={10} rx={5} fill={ICE} opacity={0.5} />
        <rect x={600} y={808} width={18} height={46} fill={AMBER} opacity={blink} />
        {shut > 0 && <rect x={176} y={796} width={728} height={118 * shut} fill={STEEL} />}
      </g>
      {mode === 'close' && (
        <g opacity={outCubic((T - tt) / 0.3)}>
          <rect x={170} y={980} width={740} height={92} rx={14} fill={AMBER} />
          <text x={TX} y={1044} fontFamily={SANS} fontWeight={800} fontSize={52} fill={NIGHT} textAnchor="middle">USED AS A WRITING TOOL</text>
        </g>
      )}
    </g>
  );
}

// ---------------------------------------------------------------- s2-c, s3-a and s3-b the drafted text
function Boxes({T, film, mode, T0}: {T: number; film: any; mode: 'draft' | 'edit'; T0: number}) {
  const drafted = [1, 3];
  const td = wordS(film, 'l2', 'draft');
  const ts = wordS(film, 'l2', 'some');
  const tdz = wordS(film, 'l2', 'diesel');
  const tm = wordS(film, 'l3', 'many');
  const tp = wordS(film, 'l3', 'people');
  const tE = wordS(film, 'l3', 'edited');
  const y0 = 560;
  const bh = 96, gap = 12;
  const typeK = mode === 'draft' ? c01((T - (td - 0.35)) / 1.4) : 1;
  const tR = wordS(film, 'l3', 'reviewed');
  const editK = mode === 'edit' ? sm((T - (tE - 0.15)) / 0.45) : 0;
  const hands = [0, 1, 2].map((i) => outCubic((T - (T0 + 0.02 + i * 0.14)) / 0.4));
  return (
    <g>
      <BG fill={mode === 'edit' ? STEEL : SLATE} />
      <g transform={mode === 'edit' ? 'rotate(-3 540 800)' : ''}>
        <Paper x={110} y={460} w={860} h={640}>
          <text x={150} y={530} fontFamily={SANS} fontWeight={800} fontSize={50} fill={SLATE}>NEW DIESEL RULE</text>
          {mode === 'draft' && <rect x={150} y={545} width={470 * outCubic((T - (tdz - 0.1)) / 0.35)} height={8} fill={AMBER} />}
          {[0, 1, 2, 3, 4].map((i) => {
            const y = y0 + i * (bh + gap);
            const isD = drafted.includes(i);
            const k = isD ? c01(typeK * 2 - (i === 3 ? 0.6 : 0)) : 1;
            return (
              <g key={i}>
                <rect x={150} y={y} width={780} height={bh} rx={10} fill="none" stroke={isD ? AMBER : '#8E9DA8'} strokeWidth={isD ? 5 : 3} />
                <Rows x={176} y={y + 20} w={isD ? 560 : 600} n={3} gap={25} k={k} color={isD ? AMBER : '#8E9DA8'} seed={i * 5 + 2} h={11} />
                {isD && mode === 'draft' && k > 0 && k < 1 && Math.floor(T * 4) % 2 === 0 && (
                  <rect x={176 + 560 * outCubic(k)} y={y + 20} width={14} height={64} fill={AMBER} />
                )}
                {isD && mode === 'edit' && (
                  <g>
                    {[0, 1, 2].map((r) => (
                      <line key={r} x1={176} y1={y + 26 + r * 25} x2={176 + 520 * c01(editK * 3 - r)} y2={y + 24 + r * 25} stroke={SLATE} strokeWidth={5} />
                    ))}
                    <path d={`M 720 ${y + 60} q 20 -30 40 0 t 40 0 t 40 0`} stroke={SLATE} strokeWidth={6} fill="none" opacity={editK} />
                  </g>
                )}
              </g>
            );
          })}
        </Paper>
      </g>
      {mode === 'draft' && (
        <g opacity={outCubic((T - ts) / 0.3)}>
          <rect x={170} y={350} width={740} height={84} rx={14} fill={AMBER} />
          <text x={TX} y={412} fontFamily={SANS} fontWeight={800} fontSize={52} fill={NIGHT} textAnchor="middle">SOME, AS FIRST DRAFTS</text>
        </g>
      )}
      {mode === 'edit' && (
        <>
          {/* three reviewers' hands with pencils, no faces */}
          {[
            {sx: 1400, sy: 1300, ex: 760, ey: 700, c: INK},
            {sx: -320, sy: 1250, ex: 330, ey: 900, c: '#26313B'},
            {sx: 1400, sy: 700, ex: 820, ey: 1000, c: '#33414D'},
          ].map((h, i) => {
            const t = hands[i];
            const wob = mode === 'edit' ? Math.sin(T * 9 + i) * 8 * editK : 0;
            const hx = lerp(h.sx, h.ex, t) + wob;
            const hy = lerp(h.sy, h.ey, t);
            return (
              <g key={i} opacity={c01(t * 3)}>
                <path d={`M ${h.sx + (h.sx > 540 ? 300 : -300)} ${h.sy + 300} L ${hx} ${hy}`} stroke={h.c} strokeWidth={84} strokeLinecap="round" />
                <circle cx={hx} cy={hy} r={46} fill={h.c} />
                <line x1={hx} y1={hy} x2={hx + (h.sx > 540 ? -90 : 90)} y2={hy - 50} stroke={AMBER} strokeWidth={14} strokeLinecap="round" />
              </g>
            );
          })}
          <g opacity={outCubic((T - tR) / 0.3)}>
            <rect x={170} y={350} width={740} height={84} rx={14} fill={FROST} />
            <text x={TX} y={412} fontFamily={SANS} fontWeight={800} fontSize={52} fill={NIGHT} textAnchor="middle">SUBSTANTIALLY EDITED</text>
          </g>
        </>
      )}
    </g>
  );
}

function Checks({T, film}: {T: number; film: any}) {
  const tv = wordS(film, 'l3', 'verified');
  const ta = wordS(film, 'l3', 'accurate');
  return (
    <g>
      <BG fill={NIGHT} />
      {[0, 1, 2].map((i) => {
        const y = 520 + i * 180;
        const ck = outCubic((T - (tv + i * 0.22)) / 0.25);
        const isD = i !== 1;
        return (
          <g key={i}>
            <rect x={150} y={y} width={780} height={150} rx={14} fill={FROST} />
            <rect x={150} y={y} width={780} height={150} rx={14} fill="none" stroke={isD ? AMBER : '#8E9DA8'} strokeWidth={6} />
            <Rows x={180} y={y + 30} w={520} n={3} gap={34} color={isD ? '#B07A2E' : '#8E9DA8'} seed={i * 7 + 3} h={14} />
            {ck > 0 && (
              <g transform={`translate(810,${y + 75}) scale(${lerp(1.5, 1, ck)})`} opacity={c01(ck * 3)}>
                <circle cx={0} cy={0} r={54} fill={'#2E7D5B'} />
                <path d="M -26 0 l 18 20 l 34 -40" stroke={FROST} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              </g>
            )}
          </g>
        );
      })}
      <Label y={410} size={56} text="FACTUALLY ACCURATE," k={c01((T - ta) / 0.3)} color={FROST} />
      <Label y={1080} size={52} text="EPA SAYS" k={c01((T - ta - 0.3) / 0.3)} color={ICE} />
    </g>
  );
}

// ---------------------------------------------------------------- s4-b the decision in a person's hand
function Sign({T, film}: {T: number; film: any}) {
  const td = wordS(film, 'l4', 'decide');
  const tp = wordS(film, 'l4', 'part');
  const sk = sm((T - (td - 0.15)) / 0.6);
  const px = lerp(260, 700, sk);
  const py = 900 + Math.sin(sk * 18) * 16 * (sk > 0 && sk < 1 ? 1 : 0);
  const pts: string[] = [];
  for (let i = 0; i <= 40; i++) {
    const t = (i / 40) * sk;
    pts.push(`${lerp(260, 700, t)},${900 + Math.sin(t * 18) * 16}`);
  }
  return (
    <g>
      <BG fill={SLATE} />
      <ellipse cx={540} cy={760} rx={620} ry={520} fill={ICE} opacity={0.08} />
      {/* the tool, set aside and dark at the desk's edge */}
      <rect x={-200} y={560} width={300} height={200} rx={20} fill={NIGHT} stroke={STEEL} strokeWidth={5} opacity={0.8} />
      <Paper x={150} y={500} w={780} h={600} rot={1}>
        <text x={200} y={590} fontFamily={SANS} fontWeight={800} fontSize={60} fill={SLATE}>FINAL RULE</text>
        <rect x={190} y={612} width={700} height={5} fill={AMBER} />
        <Rows x={200} y={650} w={660} n={6} gap={30} color={'#8E9DA8'} seed={51} />
        <rect x={240} y={940} width={520} height={4} fill={STEEL} />
        <polyline points={pts.join(' ')} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />
      </Paper>
      {/* official, silhouette sleeve and pen, no likeness */}
      <g transform={`translate(${px - 700},${py - 900})`}>
        <path d="M 1700 860 Q 1150 900 760 960" stroke={INK} strokeWidth={110} strokeLinecap="round" fill="none" />
        <circle cx={740} cy={940} r={54} fill={INK} />
        <line x1={720} y1={920} x2={700} y2={900} stroke={AMBER} strokeWidth={14} strokeLinecap="round" />
      </g>
      <Label y={410} size={56} text="NO SI MATERIAL IN" k={c01((T - tp) / 0.3)} color={FROST} />
      <Label y={476} size={56} text="ANY DECISION" k={c01((T - tp - 0.08) / 0.3)} color={AMBER} />
    </g>
  );
}

// ---------------------------------------------------------------- s3-a to s3-d ONE review-desk scene (lines 3 and 4, beat b3)
// Every mark is a function of film time, so the edits, checks, shutter and signature persist across the four cuts.
function Review({T, film, T0, sid}: {T: number; film: any; T0: number; sid: string}) {
  const drafted = [1, 3];
  const tE = wordS(film, 'l3', 'edited');
  const tv = wordS(film, 'l3', 'verified');
  const tn = wordS(film, 'l4', 'nothing');
  const td = wordS(film, 'l4', 'decide');
  const tA = wordS(film, 'l3', 'many');
  const editK = sm((T - (tE - 0.15)) / 0.45);
  const shut = sm((T - (tn - 0.2)) / 0.3);
  const blink = shut < 0.5 ? (Math.floor(T * 3) % 2 === 0 ? 1 : 0) : 0;
  const lift = sm((T - (tv - 0.55)) / 0.45);
  const hands = [0, 1, 2].map((i) => outCubic((T - (tA + 0.3 + i * 0.14)) / 0.4) * (1 - lift));
  const sk = sm((T - (td - 0.15)) / 0.6);
  const sleeveIn = sid === 's3-d' ? 1 : 0;
  const bob = sk > 0 ? 0 : Math.sin(T * 5) * 6;
  const SY = 1046;
  const pts: string[] = [];
  for (let i = 0; i <= 40; i++) {
    const t = (i / 40) * sk;
    pts.push(`${lerp(260, 700, t)},${SY + Math.sin(t * 18) * 14}`);
  }
  const px = lerp(260, 700, sk);
  const py = SY + Math.sin(sk * 18) * 14 * (sk > 0 && sk < 1 ? 1 : 0);
  const y0 = 528, bh = 64, gap = 8;
  return (
    <g>
      <BG fill={STEEL} />
      <ellipse cx={540} cy={780} rx={640} ry={560} fill={ICE} opacity={0.06} />
      <Paper x={110} y={440} w={860} h={680} rot={-1}>
        <text x={190} y={506} fontFamily={SANS} fontWeight={800} fontSize={50} fill={SLATE}>NEW DIESEL RULE</text>
        {[0, 1, 2, 3, 4].map((i) => {
          const y = y0 + i * (bh + gap);
          const isD = drafted.includes(i);
          const ck = isD ? outCubic((T - (tv + (i === 1 ? 0 : 0.12))) / 0.25) : 0;
          return (
            <g key={i}>
              {isD && ck > 0 && <rect x={150} y={y} width={780} height={bh} rx={10} fill={'#2E7D5B'} opacity={0.16 * c01(ck)} />}
              <rect x={150} y={y} width={780} height={bh} rx={10} fill="none" stroke={isD ? AMBER : '#8E9DA8'} strokeWidth={isD ? 5 : 3} />
              <Rows x={176} y={y + 16} w={isD ? 560 : 600} n={2} gap={24} color={isD ? AMBER : '#8E9DA8'} seed={i * 5 + 2} h={10} />
              {isD && [0, 1].map((r) => (
                <line key={r} x1={176} y1={y + 22 + r * 24} x2={176 + 540 * c01(editK * 2 - r)} y2={y + 20 + r * 24} stroke={SLATE} strokeWidth={5} />
              ))}
              {isD && <path d={`M 730 ${y + 40} q 18 -26 36 0 t 36 0 t 36 0`} stroke={SLATE} strokeWidth={6} fill="none" opacity={editK} />}
              {ck > 0 && (
                <g transform={`translate(886,${y + bh / 2}) scale(${lerp(1.5, 1, ck)})`} opacity={c01(ck * 3)}>
                  <circle cx={0} cy={0} r={27} fill={'#2E7D5B'} />
                  <path d="M -13 0 l 9 10 l 17 -20" stroke={FROST} strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" />
                </g>
              )}
            </g>
          );
        })}
        {/* the tool, docked at the page's foot */}
        <rect x={150} y={896} width={780} height={120} rx={14} fill={NIGHT} stroke={AMBER} strokeWidth={5} />
        <text x={TX} y={946} fontFamily={SANS} fontWeight={800} fontSize={48} fill={AMBER} textAnchor="middle">EPA-APPROVED</text>
        <text x={TX} y={998} fontFamily={SANS} fontWeight={800} fontSize={48} fill={FROST} textAnchor="middle">SI CHAT TOOL</text>
        <rect x={858} y={930} width={16} height={54} fill={AMBER} opacity={blink} />
        {shut > 0 && <rect x={155} y={901} width={770} height={110 * shut} rx={10} fill={'#5E6B76'} />}
        {shut > 0 && [0, 1, 2].map((i) => <rect key={i} x={170} y={901 + (i + 1) * 27 * shut} width={740} height={4} fill={INK} opacity={0.5} />)}
        <rect x={240} y={1072} width={520} height={4} fill={STEEL} />
        {sk > 0.01 && <polyline points={pts.join(' ')} stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" />}
      </Paper>
      {/* three reviewers' hands with pencils, no faces */}
      {[
        {sx: 1400, sy: 1300, ex: 760, ey: 640, c: INK},
        {sx: -320, sy: 1250, ex: 330, ey: 800, c: '#26313B'},
        {sx: 1400, sy: 700, ex: 820, ey: 860, c: '#33414D'},
      ].map((h, i) => {
        const t = hands[i];
        if (t <= 0.001) return null;
        const wob = Math.sin(T * 9 + i) * 8 * editK * (1 - lift);
        const hx = lerp(h.sx, h.ex, t) + wob;
        const hy = lerp(h.sy, h.ey, t);
        return (
          <g key={i} opacity={c01(t * 3)}>
            <path d={`M ${h.sx + (h.sx > 540 ? 300 : -300)} ${h.sy + 300} L ${hx} ${hy}`} stroke={h.c} strokeWidth={84} strokeLinecap="round" />
            <circle cx={hx} cy={hy} r={46} fill={h.c} />
            <line x1={hx} y1={hy} x2={hx + (h.sx > 540 ? -90 : 90)} y2={hy - 50} stroke={AMBER} strokeWidth={14} strokeLinecap="round" />
          </g>
        );
      })}
      {/* EPA official, silhouette sleeve and pen, no likeness, at the signature line */}
      {sleeveIn > 0.001 && (
        <g transform={`translate(${px - 700},${py - SY + bob})`}>
          <path d={`M 1700 ${SY - 40} Q 1150 ${SY} 760 ${SY + 60}`} stroke={INK} strokeWidth={110} strokeLinecap="round" fill="none" />
          <circle cx={740} cy={SY + 40} r={54} fill={INK} />
          <line x1={720} y1={SY + 20} x2={700} y2={SY} stroke={AMBER} strokeWidth={14} strokeLinecap="round" />
        </g>
      )}
    </g>
  );
}

// the review scene's one top bar, drawn over the camera: its words build across lines 3 and 4
function ReviewBar({T, film, sid}: {T: number; film: any; sid: string}) {
  const tR = wordS(film, 'l3', 'reviewed');
  const ta = wordS(film, 'l3', 'accurate');
  const ts = wordS(film, 'l4', 'epa') + 0.14;
  const tp = wordS(film, 'l4', 'part');
  const steps = [
    {t: tR, a: 'SUBSTANTIALLY EDITED', b: '', fill: FROST, ink: NIGHT},
    {t: ta, a: 'FACTUALLY ACCURATE,', b: 'EPA SAYS OF THE DRAFTS', fill: FROST, ink: NIGHT},
    {t: ts, a: 'USED AS A WRITING TOOL', b: '', fill: AMBER, ink: NIGHT},
    {t: tp, a: 'NO SI MATERIAL IN', b: 'ANY DECISION', fill: FROST, ink: NIGHT},
  ];
  let cur = -1;
  steps.forEach((s, i) => { if (T >= s.t) cur = i; });
  if (cur < 0) return null;
  if (sid === 's3-c' && cur < 2) return null;
  const s = steps[cur];
  const oy = sid === 's3-c' ? 668 : 0;
  const k = outCubic((T - s.t) / 0.25);
  const h = s.b ? 140 : 84;
  return (
    <g transform={`translate(0,${oy})`}>
      <rect x={110} y={322} width={800} height={h} rx={14} fill={s.fill} opacity={cur === 0 ? k : 1} />
      {cur === 1 && <rect x={110} y={322} width={800} height={h} rx={14} fill="none" stroke={AMBER} strokeWidth={6} />}
      <text x={TX} y={384} fontFamily={SANS} fontWeight={800} fontSize={52} fill={s.ink} textAnchor="middle" opacity={k}>{s.a}</text>
      {s.b && <text x={TX} y={446} fontFamily={SANS} fontWeight={800} fontSize={52} fill={s.b === 'ANY DECISION' ? '#7A4508' : STEEL} textAnchor="middle" opacity={c01(k * 1.2 - 0.1)}>{s.b}</text>}
    </g>
  );
}

// ---------------------------------------------------------------- s5-a the ask, above 200
function Cards({T, film}: {T: number; film: any}) {
  const tl = wordS(film, 'l5', 'looser');
  const tx = wordS(film, 'l5', 'asked');
  const mk = outCubic((T - (tl - 0.4)) / 0.5);
  const tick = 560;
  const mx = lerp(300, 840, mk);
  return (
    <g>
      <BG fill={STEEL} />
      {[...Array(60)].map((_, i) => (
        <path key={i} d={`M ${hash(i) * W} ${hash(i + 2) * H} l ${30 - hash(i + 4) * 60} ${30 - hash(i + 6) * 60}`} stroke={FROST} strokeWidth={2} opacity={0.35} />
      ))}
      <Paper x={170} y={370} w={760} h={720} rot={5} />
      <Paper x={130} y={350} w={820} h={740} rot={0}>
        <text x={170} y={440} fontFamily={SANS} fontWeight={800} fontSize={56} fill={SLATE}>COMMENTS TO EPA</text>
        <Rows x={170} y={480} w={720} n={5} gap={32} color={'#8E9DA8'} seed={9} />
        <text x={tick} y={760} fontFamily={MONO} fontWeight={800} fontSize={110} fill={SLATE} textAnchor="middle">200</text>
        <rect x={170} y={800} width={720} height={18} rx={9} fill={'#B8C6CF'} />
        <rect x={tick - 5} y={780} width={10} height={60} fill={SLATE} />
        <rect x={170} y={800} width={mx - 170} height={18} rx={9} fill={AMBER} />
        <path d={`M ${mx} 780 l 28 29 l -28 29 Z`} fill={AMBER} />
        <text x={tick} y={900} fontFamily={MONO} fontWeight={800} fontSize={52} fill={STEEL} textAnchor="middle">mg/hp-hr NOx</text>
      </Paper>
      <g opacity={outCubic((T - tx) / 0.3)}>
        <rect x={190} y={950} width={700} height={96} rx={14} fill={AMBER} />
        <text x={TX} y={1018} fontFamily={SANS} fontWeight={800} fontSize={58} fill={NIGHT} textAnchor="middle">ASKED: ABOVE 200</text>
      </g>
    </g>
  );
}

function ReliTag({T, film}: {T: number; film: any}) {
  const ta = wordS(film, 'l5', 'alaska');
  return <Label y={440} size={52} text="FOR ENGINE RELIABILITY" k={c01((T - ta) / 0.3)} color={FROST} />;
}

// ---------------------------------------------------------------- s6-a the limit set on the page
function StampSet({T, film, T0}: {T: number; film: any; T0: number}) {
  const tset = wordS(film, 'l6', 'set');
  const inK = sm((T - (tset - 0.5)) / 0.4);
  const down = sm((T - (tset - 0.12)) / 0.12);
  const up = sm((T - (tset + 0.25)) / 0.4);
  const ink = c01((T - tset) / 0.05);
  // the head travels in from the right at the imprint's own height, then away to the right
  const hx = 0;
  const hs = lerp(1.2, 1, down) + up * 0.25 + (1 - down) * Math.sin(T * 5) * 0.01;
  const ho = 1 - up;
  return (
    <g>
      <BG fill={SLATE} />
      <ellipse cx={540} cy={760} rx={620} ry={520} fill={ICE} opacity={0.08} />
      <Paper x={130} y={340} w={820} h={780} rot={0}>
        <text x={180} y={430} fontFamily={SANS} fontWeight={800} fontSize={60} fill={SLATE}>FINAL RULE</text>
        <text x={180} y={492} fontFamily={SANS} fontWeight={700} fontSize={48} fill={STEEL}>NOx UPPER LIMIT FOR NCP</text>
        <rect x={170} y={515} width={740} height={5} fill={AMBER} />
        <Rows x={180} y={550} w={700} n={2} gap={30} color={'#8E9DA8'} seed={61} />
        <Rows x={180} y={960} w={700} n={4} gap={30} color={'#8E9DA8'} seed={62} />
      </Paper>
      {ink > 0 && (
        <g opacity={ink} transform="rotate(-4 520 770)">
          <rect x={250} y={630} width={540} height={290} rx={14} fill="none" stroke={'#7A4508'} strokeWidth={9} />
          <text x={520} y={690} fontFamily={SANS} fontWeight={800} fontSize={48} fill={'#7A4508'} textAnchor="middle">UPPER LIMIT</text>
          <text x={520} y={840} fontFamily={MONO} fontWeight={800} fontSize={150} fill={'#7A4508'} textAnchor="middle">200</text>
          <text x={520} y={900} fontFamily={MONO} fontWeight={800} fontSize={50} fill={'#7A4508'} textAnchor="middle">mg/hp-hr NOx</text>
        </g>
      )}
      {/* stamp head and the official's sleeve, no likeness */}
      <g opacity={ho} transform={`translate(${hx},${-120 * up}) translate(520,775) scale(${hs}) translate(-520,-775)`}>
        <path d="M 790 775 L 1700 700" stroke={INK} strokeWidth={120} strokeLinecap="round" />
        <rect x={250} y={630} width={540} height={290} rx={14} fill={'#26313B'} stroke={STEEL} strokeWidth={6} />
        <rect x={250} y={900} width={540} height={20} fill={AMBER} opacity={0.85} />
      </g>
    </g>
  );
}

// ---------------------------------------------------------------- s6-b every engine under the line
function Plates({T, film, T0}: {T: number; film: any; T0: number}) {
  const tc = wordS(film, 'l6', 'certify');
  const tsd = wordS(film, 'l6', 'standard');
  const line = 870, base = 1040;
  const fr = [0.62, 0.86, 0.74, 0.95, 0.8];
  const done = sm((T - (tc + 0.5)) / 0.3);
  const track = -24 * sm((T - T0) / 2);
  return (
    <g>
      <BG fill={NIGHT} />
      <g transform={`translate(${track},0)`}>
        {fr.map((f, i) => {
          const x = 150 + i * 160;
          const k = outCubic((T - (tc - 0.3 + i * 0.12)) / 0.6);
          const h = (base - line - 14) * f * k;
          return (
            <g key={i}>
              <rect x={x} y={820} width={140} height={240} rx={12} fill={STEEL} />
              <rect x={x} y={820} width={140} height={8} fill={FROST} opacity={0.6} />
              {[0, 1].map((b) => <circle key={b} cx={x + 18 + b * 104} cy={1042} r={7} fill={ICE} />)}
              <rect x={x + 32} y={base - h} width={76} height={h} rx={6} fill={ICE} />
            </g>
          );
        })}
      </g>
      <rect x={110} y={line - 4} width={880} height={8 + 6 * done} fill={AMBER} />
      <rect x={110} y={line - 20} width={880} height={40} fill={AMBER} opacity={0.25 * done} />
      <text x={170} y={790} fontFamily={MONO} fontWeight={800} fontSize={120} fill={AMBER}>200</text>
      <text x={420} y={790} fontFamily={MONO} fontWeight={800} fontSize={52} fill={AMBER}>mg/hp-hr NOx</text>
      <Label y={470} size={52} text="MY 2026 STANDARD LEVEL" k={c01((T - tsd) / 0.3)} color={ICE} />
      <Label y={560} size={48} text="NOT REAL ENGINE DATA" k={1} color={ICE} weight={600} />
    </g>
  );
}

// ---------------------------------------------------------------- the 48 px ILLUSTRATION tag, off the lamp head
const Tag: React.FC = () => (
  <g>
    <rect x={130} y={250} width={400} height={66} rx={10} fill={NIGHT} opacity={0.72} />
    <text x={330} y={300} fontFamily={MONO} fontWeight={800} fontSize={48} fill={ICE} textAnchor="middle" letterSpacing={2}>ILLUSTRATION</text>
  </g>
);

// ---------------------------------------------------------------- camera per shot (scale stays at or under 1.06, backdrops are oversize)
function camOf(sid: string, k: number): {s: number; cx: number; cy: number; dy: number} {
  switch (sid) {
    case 's1-a': return {s: lerp(1.0, 1.03, k), cx: 540, cy: 1100, dy: 0};
    case 's1-b': return {s: lerp(1.0, 1.06, k), cx: 540, cy: 680, dy: 0};
    case 's1-c': return {s: 1.0, cx: 540, cy: 720, dy: lerp(14, -14, k)};
    case 's2-a': return {s: 1.0, cx: 540, cy: 720, dy: 0};
    case 's2-b': return {s: lerp(1.0, 1.04, k), cx: 540, cy: 740, dy: 0};
    case 's2-c': return {s: lerp(1.0, 1.03, k), cx: 540, cy: 740, dy: 0};
    case 's3-a': return {s: 1.0, cx: 540, cy: 740, dy: lerp(12, -12, k)};
    case 's3-b': return {s: 1.10, cx: 540, cy: 560, dy: 30};
    case 's3-c': return {s: lerp(1.15, 1.17, k), cx: 540, cy: 980, dy: -55};
    case 's3-d': return {s: 0.97, cx: 540, cy: 760, dy: 30};
    case 's5-a': return {s: 1.0, cx: 540, cy: 720, dy: lerp(10, -10, k)};
    case 's5-b': return {s: 1.0, cx: 540, cy: 900, dy: lerp(-60, 0, k)};
    case 's6-a': return {s: 1.0, cx: 540, cy: 760, dy: 0};
    case 's6-b': return {s: 1.0, cx: 540, cy: 760, dy: 0};
    default: return {s: 1.0, cx: 540, cy: 1100, dy: 0};
  }
}

const V3Yard: React.FC<Props> = ({film, shot, frame}) => {
  const T = frame / FPS;
  const T0 = shot.from / FPS;
  const endS = (shot.from + shot.dur) / FPS;
  const k = sm((frame - shot.from) / Math.max(1, shot.dur));
  const sid: string = shot.shot_id;
  const c = camOf(sid, k);
  let body: any = null;
  let over: any = null;
  switch (sid) {
    case 's1-a': body = <Yard T={T} film={film} variant="low" shot={shot} />; break;
    case 's1-b': body = <Dash T={T} film={film} />; break;
    case 's1-c': body = <Letter T={T} film={film} />; break;
    case 's2-a': body = <Desk T={T} film={film} T0={T0} />; break;
    case 's2-b': body = <Tool T={T} film={film} mode="open" />; break;
    case 's2-c': body = <Boxes T={T} film={film} mode="draft" T0={T0} />; break;
    case 's3-a': case 's3-b': case 's3-c': case 's3-d':
      body = <Review T={T} film={film} T0={T0} sid={sid} />; over = <ReviewBar T={T} film={film} sid={sid} />; break;
    case 's5-a': body = <Cards T={T} film={film} />; break;
    case 's5-b': body = <Yard T={T} film={film} variant="high" shot={shot} />; over = <ReliTag T={T} film={film} />; break;
    case 's6-a': body = <StampSet T={T} film={film} T0={T0} />; break;
    case 's6-b': body = <Plates T={T} film={film} T0={T0} />; break;
    default: body = <Yard T={T} film={film} variant="low" shot={shot} />; over = <Payoff T={T} film={film} endS={endS} />;
  }
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <rect x={0} y={0} width={W} height={H} fill={NIGHT} />
      <g transform={`translate(${c.cx},${c.cy + c.dy}) scale(${c.s}) translate(${-c.cx},${-c.cy})`}>{body}</g>
      {over}
      <Tag />
    </svg>
  );
};

export default V3Yard;

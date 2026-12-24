import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

// 2026-12-23-velocity-1, round 2. The hand painted holiday card. Desk shots (s1a, s5b) look down on
// the card, the DECEMBER 31 calendar, an AI IMAGE print and a palette; card shots (s1c, s3b) fill the
// frame with the card face while the brush works. Paint state is a function of film time, so every shot
// agrees, and the last frame settles back on the desk of frame 0 with the brush hovering at the 31.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

export const PAPER = '#f4efe4';
export const INK = '#1f2a36';
export const RED = '#b8322a';
const GREEN = '#57d68d';
const SPRUCE = '#1f4a36';
const GOLD = '#f2c14e';

export const ws = (film: FilmData, line: string, word: string, occurrence = 1) =>
  resolveAt({line, word, occurrence}, film.timing) / FPS;

type P = [number, number];
const wave = (n: number, f: (u: number) => P): P[] => Array.from({length: n + 1}, (_, i) => f(i / n));
const AURORA: P[] = wave(40, (u) => [40 + u * 420, 190 - Math.sin(u * Math.PI * 1.6) * 60 + u * 20]);
const AURORA2: P[] = wave(40, (u) => [60 + u * 400, 240 - Math.sin(u * Math.PI * 1.6 + 0.6) * 45 + u * 10]);
const DRIFT: P[] = wave(30, (u) => [30 + u * 440, 520 + Math.sin(u * Math.PI * 2) * 14]);
const TREES: P[] = [[70, 560], [130, 540], [380, 548], [430, 566], [250, 575]];
// the Big Dipper and the North Star of Alaska's flag, dabbed in gold on "Alaska"
const DIPPER: P[] = [[300, 128], [336, 120], [366, 132], [392, 150], [404, 186], [446, 188], [446, 150], [430, 64]];

const upTo = (pts: P[], k: number): P[] => {
  if (k <= 0) return [];
  const n = (pts.length - 1) * clamp01(k);
  const i = Math.floor(n);
  const out = pts.slice(0, i + 1);
  if (i < pts.length - 1) {
    const a = pts[i], b = pts[i + 1], f = n - i;
    out.push([lerp(a[0], b[0], f), lerp(a[1], b[1], f)]);
  }
  return out;
};
const tipOf = (pts: P[], k: number): P => {
  const u = upTo(pts, Math.max(k, 0.0001));
  return u[u.length - 1];
};
const poly = (pts: P[]) => pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ');

/** The ILLUSTRATION tag, drawn by each custom shot at a readable size (kit.tag is hidden). */
// Round 3 (judge T4, T5): inside x 120 to 900 and y 240 to 1248, 66 px lettering (48 px caps). Every
// shot keeps its picture below y 330 so nothing slides under or over the chip.
export const Tag: React.FC<{x?: number}> = ({x = 400}) => (
  <g transform={`translate(${x} 242)`}>
    <rect x={0} y={0} width={500} height={84} rx={12} fill="#0d1117" opacity={0.82} />
    <text x={250} y={65} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={66} fill="#f3ecdc">ILLUSTRATION</text>
  </g>
);

type K = {drift: number; aurora: number; trees: number; letter: number; holly: number; dipper: number};

/** The card face in card units (500 x 700). */
export const CardFace: React.FC<{k: K; shimmer: number}> = ({k, shimmer}) => (
  <g>
    <defs>
      <linearGradient id="v1sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0f1d3a" />
        <stop offset="0.7" stopColor="#2b3f6b" />
        <stop offset="1" stopColor="#5a6f98" />
      </linearGradient>
      <clipPath id="v1clip"><rect x={18} y={18} width={464} height={664} rx={4} /></clipPath>
      <clipPath id="v1let"><rect x={90} y={590} width={320 * k.letter} height={100} /></clipPath>
    </defs>
    <rect x={0} y={0} width={500} height={700} rx={8} fill={PAPER} />
    <g clipPath="url(#v1clip)">
      <rect x={18} y={18} width={464} height={500} fill="url(#v1sky)" />
      {[[80, 70], [150, 110], [210, 50]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={3.2} fill="#f8f2d8" opacity={0.75 + 0.25 * Math.sin(shimmer * 2 + i)} />
      ))}
      {k.aurora > 0 && (
        <g opacity={0.9}>
          <polyline points={poly(upTo(AURORA, k.aurora))} fill="none" stroke={GREEN} strokeWidth={46}
            strokeLinecap="round" strokeLinejoin="round" opacity={0.55 + 0.1 * Math.sin(shimmer)} />
          <polyline points={poly(upTo(AURORA2, k.aurora))} fill="none" stroke="#9af0c0" strokeWidth={18}
            strokeLinecap="round" strokeLinejoin="round" opacity={0.6 + 0.15 * Math.sin(shimmer * 1.3 + 1)} />
        </g>
      )}
      {DIPPER.map(([x, y], i) => {
        const s = EASE.decel(clamp01(k.dipper * DIPPER.length - i));
        return s > 0 ? <circle key={i} cx={x} cy={y} r={(i === 7 ? 11 : 8) * s} fill={GOLD} /> : null;
      })}
      <polygon points="18,470 120,300 175,360 255,250 340,350 395,305 482,420 482,520 18,520" fill="#e8eef6" />
      <polygon points="120,300 150,350 135,345 108,330 92,350" fill="#ffffff" />
      <polygon points="255,250 290,300 268,296 245,310 225,290" fill="#ffffff" />
      <polygon points="18,470 120,300 175,360 255,250 340,350 395,305 482,420 482,520 18,520" fill="none" stroke="#9fb0c8" strokeWidth={4} strokeLinejoin="round" opacity={0.6} />
      <rect x={18} y={500} width={464} height={182} fill="#dfe7f1" />
      <polyline points={poly(upTo(DRIFT, k.drift))} fill="none" stroke="#ffffff" strokeWidth={30} strokeLinecap="round" />
      {TREES.map(([x, y], i) => {
        const s = EASE.decel(clamp01(k.trees * 5 - i));
        return s > 0 ? (
          <g key={i} transform={`translate(${x} ${y}) scale(${s})`}>
            <polygon points="0,-90 26,-30 14,-30 34,10 -34,10 -14,-30 -26,-30" fill={SPRUCE} />
            <rect x={-5} y={10} width={10} height={14} fill="#4a3424" />
          </g>
        ) : null;
      })}
      <g clipPath="url(#v1let)">
        <text x={250} y={664} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700}
          fontSize={92} fill={RED}>2027</text>
      </g>
      {k.holly > 0 && (
        <g transform={`translate(420 610) scale(${EASE.decel(k.holly)})`}>
          <ellipse cx={-22} cy={0} rx={26} ry={11} fill="#2f6b3e" transform="rotate(-25)" />
          <ellipse cx={20} cy={-4} rx={26} ry={11} fill="#2f6b3e" transform="rotate(25)" />
          <circle cx={0} cy={-8} r={9} fill={RED} />
          <circle cx={10} cy={4} r={8} fill={RED} />
          <circle cx={-9} cy={5} r={8} fill={RED} />
        </g>
      )}
    </g>
    <rect x={0} y={0} width={500} height={700} rx={8} fill="none" stroke="#cfc6b3" strokeWidth={3} />
  </g>
);

/** The artist's hand and sleeve; `point` true shows an index finger at the origin, else a fist. */
export const Hand: React.FC<{x: number; y: number; s: number; rot: number; point?: boolean}> = ({x, y, s, rot, point = true}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-56} y={60} width={112} height={1700} rx={36} fill="#2e4a5c" />
    <rect x={-60} y={52} width={120} height={26} rx={10} fill="#26404f" />
    {point && <rect x={-11} y={-8} width={22} height={70} rx={11} fill="#d79c78" stroke="#8a5a40" strokeWidth={3} />}
    <path d="M-44,40 C-52,70 -44,104 -16,112 L24,112 C48,104 52,72 44,40 C30,30 -30,30 -44,40 Z" fill="#c98d6a" stroke="#8a5a40" strokeWidth={3} />
    {[-24, -4, 16].map((dx) => <path key={dx} d={`M${dx},44 q6,14 0,30`} fill="none" stroke="#8a5a40" strokeWidth={3} strokeLinecap="round" />)}
    <path d="M40,60 C62,52 70,74 54,86 C46,92 40,90 38,84 Z" fill="#d79c78" stroke="#8a5a40" strokeWidth={3} />
  </g>
);

/** A brush held in a hand, tip at the origin, in screen units. */
export const Brush: React.FC<{x: number; y: number; s: number; rot: number; paint: string}> = ({x, y, s, rot, paint}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M0,0 C-6,-14 -9,-30 -8,-46 L8,-46 C9,-30 6,-14 0,0 Z" fill={paint} />
    <rect x={-10} y={-80} width={20} height={36} rx={3} fill="#b9bec6" />
    <rect x={-8} y={-250} width={16} height={172} rx={7} fill="#8c2f24" />
    <g transform="translate(0 -200)">
      <rect x={-46} y={-1750} width={92} height={1720} rx={30} fill="#2e4a5c" />
      <rect x={-50} y={-44} width={100} height={22} rx={8} fill="#26404f" />
      <path d="M-40,-30 C-48,-6 -44,30 -20,40 L26,40 C44,34 48,6 40,-30 Z" fill="#c98d6a" stroke="#8a5a40" strokeWidth={3} />
      {[-18, 0, 18].map((y) => <path key={y} d={`M10,${y} q22,4 30,14`} fill="none" stroke="#8a5a40" strokeWidth={3} strokeLinecap="round" />)}
      <path d="M-30,10 C-44,30 -26,52 -6,52 C2,52 6,44 2,38 C-10,36 -18,26 -18,14 Z" fill="#d79c78" stroke="#8a5a40" strokeWidth={3} />
    </g>
  </g>
);

/** The glossy generated print: too smooth, too symmetric, with an AI IMAGE chip. 300 x 300 units. */
export const AiPrint: React.FC<{t: number; id: string}> = ({t, id}) => (
  <g>
    <defs>
      <linearGradient id={`${id}sky`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#5b2a86" />
        <stop offset="0.5" stopColor="#ff5e8a" />
        <stop offset="1" stopColor="#ffb347" />
      </linearGradient>
      <linearGradient id={`${id}mtn`} x1="0" y1="0" x2="1" y2="0">
        <stop offset="0" stopColor="#3b4cc0" />
        <stop offset="0.5" stopColor="#e3e8ff" />
        <stop offset="1" stopColor="#3b4cc0" />
      </linearGradient>
      <clipPath id={`${id}clip`}><rect x={0} y={0} width={300} height={300} rx={4} /></clipPath>
    </defs>
    <rect x={6} y={10} width={300} height={300} rx={4} fill="#000" opacity={0.4} />
    <g clipPath={`url(#${id}clip)`}>
      <rect x={0} y={0} width={300} height={300} fill={`url(#${id}sky)`} />
      <circle cx={150} cy={150} r={60} fill="#ffe3a3" />
      <circle cx={150} cy={150} r={84 + Math.sin(t * 3) * 3} fill="#fff1c9" opacity={0.25} />
      <polygon points="0,272 150,120 300,272" fill={`url(#${id}mtn)`} />
      <polygon points="0,300 0,252 75,208 150,252 225,208 300,252 300,300" fill="#2a2f7a" />
    </g>
    <rect x={0} y={0} width={300} height={300} rx={4} fill="none" stroke="#e6e9ef" strokeWidth={8} />
    <rect x={10} y={12} width={280} height={80} rx={8} fill="#11151c" opacity={0.9} />
    <text x={150} y={72} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={60} fill="#e6e9ef" letterSpacing={-1}>AI IMAGE</text>
  </g>
);

type Key = [number, number, number];
const along = (keys: Key[], t: number): P => {
  if (t <= keys[0][0]) return [keys[0][1], keys[0][2]];
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i], b = keys[i + 1];
    if (t <= b[0]) {
      const f = EASE.inOut(clamp01((t - a[0]) / Math.max(1e-6, b[0] - a[0])));
      return [lerp(a[1], b[1], f), lerp(a[2], b[2], f)];
    }
  }
  const z = keys[keys.length - 1];
  return [z[1], z[2]];
};

export const paintState = (film: FilmData, t: number): K => {
  const t27 = ws(film, 'l1', '2027');
  const tHol = ws(film, 'l1', 'holiday');
  const tCul = ws(film, 'l3', 'culture');
  const tVal = ws(film, 'l3', 'values');
  const tAk = ws(film, 'l3', 'alaska');
  return {
    drift: lerp(0.35, 1, EASE.inOut(clamp01((t - 3.4) / 1.2))),
    letter: EASE.inOut(clamp01((t - (t27 - 0.08)) / 0.6)),
    holly: clamp01((t - (tHol - 0.05)) / 0.25),
    aurora: EASE.inOut(clamp01((t - (tCul - 0.12)) / 0.7)),
    trees: clamp01((t - (tVal - 0.1)) / 0.45),
    dipper: clamp01((t - (tAk - 0.05)) / 0.6),
  };
};

// desk geometry (screen px)
const RING_C: P = [732, 578];
const RING_R: P = [112, 98];
const HOVER: P = [RING_C[0] + RING_R[0], RING_C[1]];
const PRINT_A: P = [560, 842];
const PRINT_B: P = [730, 905];

const V1Card: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const t31 = ws(film, 'l1', '31st');
  const tW = ws(film, 'l1', 'without');
  const t27 = ws(film, 'l1', '2027');
  const tHol = ws(film, 'l1', 'holiday');
  const tCul = ws(film, 'l3', 'culture');
  const tVal = ws(film, 'l3', 'values');
  const tAk = ws(film, 'l3', 'alaska');
  const tTh = ws(film, 'l5', 'thousands');
  const end = Number((film as any).plan?.length_s ?? 32.93);
  const s0 = shot.from / FPS;
  const s1 = (shot.from + shot.dur) / FPS;
  const id = shot.shot_id;
  const k = paintState(film, t);
  const shimmer = t * 2.4;
  const breath = Math.sin(t * 1.7) * 3;

  if (id === 's1c' || id === 's3b') {
    // ---- the card face fills the frame
    const S = 1.15, CX = 252, CY = 340;
    const scr = (p: P): P => [CX + p[0] * S, CY + p[1] * S];
    let tip: P;
    let paint = GREEN;
    if (id === 's1c') {
      paint = RED;
      const letterTip: P = [90 + 320 * k.letter, 640];
      const keys: Key[] = [[s0, 470, 420], [t27 - 0.1, 92, 640], [t27 + 0.55, 410, 640], [tHol - 0.05, 420, 610], [tHol + 0.3, 430, 600], [s1, 330, 560]];
      tip = t >= t27 - 0.08 && t <= t27 + 0.52 ? letterTip : along(keys, t);
    } else {
      const auroraOn = t >= tCul - 0.12 && t <= tCul + 0.58;
      const dipOn = t >= tAk - 0.05 && t <= tAk + 0.6;
      const keys: Key[] = [[s0, 470, 330], [tCul - 0.15, 40, 190], [tCul + 0.6, 460, 210], [tVal - 0.1, 70, 520], [tVal + 0.35, 430, 520],
        [tAk - 0.05, 300, 128], [tAk + 0.6, 430, 64], [s1, 360, 300]];
      if (auroraOn) tip = tipOf(AURORA, k.aurora);
      else if (t > tVal - 0.1 && t < tVal + 0.36) {
        const i = Math.min(TREES.length - 1, Math.floor(k.trees * 5));
        tip = [TREES[i][0], TREES[i][1] - 60];
      } else if (dipOn) {
        const i = Math.min(DIPPER.length - 1, Math.floor(k.dipper * DIPPER.length));
        tip = DIPPER[i];
      } else tip = along(keys, t);
      if (t > tVal - 0.1) paint = SPRUCE;
      if (t > tAk - 0.1) paint = GOLD;
    }
    const [bx, by] = scr(tip);
    const push = id === 's1c' ? lerp(1, 1.03, EASE.inOut(clamp01((t - s0) / (s1 - s0)))) : 1;
    const track = id === 's3b' ? lerp(18, -18, EASE.inOut(clamp01((t - s0) / (s1 - s0)))) : 0;
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
        background: 'radial-gradient(ellipse at 45% 35%, #4a3626 0%, #2c1f15 55%, #150e09 100%)'}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <g transform={`translate(${540 + track} 620) scale(${push}) translate(-540 -620)`}>
            <LowerDesk t={t} />
            <rect x={CX + 14} y={CY + 18} width={500 * S} height={700 * S} rx={10} fill="#000" opacity={0.4} />
            <g transform={`translate(${CX} ${CY}) scale(${S})`}>
              <CardFace k={k} shimmer={shimmer} />
            </g>
            <Brush x={bx} y={by} s={1.15} rot={100 + breath} paint={paint} />
          </g>
          <Tag />
        </svg>
      </div>
    );
  }

  // ---- overhead desk (s1a, s5b)
  const S = 0.72, CX = 150, CY = 440;
  const creep = id === 's1a' ? lerp(1, 1.04, EASE.decel(clamp01(t / 3.3))) : 1;
  // the red ring drawn around the 31 on "31st"
  const ring = EASE.inOut(clamp01((t - (t31 - 0.04)) / 0.42));
  const ringTip: P = [RING_C[0] + Math.cos(ring * Math.PI * 2) * RING_R[0], RING_C[1] + Math.sin(ring * Math.PI * 2) * RING_R[1]];
  // the AI IMAGE print, swept off the card on "without"
  const sweep = EASE.inOut(clamp01((t - (tW - 0.2)) / 0.42));
  const pc: P = [lerp(PRINT_A[0], PRINT_B[0], sweep), lerp(PRINT_A[1], PRINT_B[1], sweep)];
  const prot = lerp(14, 4, sweep);
  // envelopes stream off the card on "thousands" (s5b)
  const stream = id === 's5b' ? clamp01((t - (tTh - 0.15)) / 1.6) : 0;
  // the brush: hover at the 31, ring it, sweep the print, then the card
  let tip: P;
  let rot = 30 + breath;
  const hover: P = [HOVER[0] + Math.sin(t * 2.1) * 6, HOVER[1] + Math.cos(t * 1.7) * 5];
  const pushTip: P = [pc[0] - 150, pc[1] + 10];
  const HROT = 95 + Math.sin(t * 1.3) * 3;
  if (id === 's1a') {
    rot = t < t31 + 0.4 ? HROT : t < tW - 0.2 ? lerp(HROT, 290, EASE.inOut(clamp01((t - t31 - 0.4) / Math.max(0.1, tW - 0.6 - t31)))) : t < tW + 0.25 ? 290 : lerp(290, 100, EASE.inOut(clamp01((t - tW - 0.25) / 0.5)));
    if (t < t31 - 0.04) tip = hover;
    else if (ring < 1) tip = ringTip;
    else if (t < tW - 0.2) tip = along([[t31 + 0.4, ringTip[0], ringTip[1]], [tW - 0.2, PRINT_A[0] - 150, PRINT_A[1] + 10]], t);
    else if (sweep < 1) tip = pushTip;
    else {
      const dk: P = [CX + DRIFT[0][0] * S, CY + DRIFT[0][1] * S];
      tip = along([[tW + 0.25, pushTip[0], pushTip[1]], [s1, dk[0] + 60, dk[1] - 10]], t);
    }
  } else {
    // s5b: the brush rests by the palette while the envelopes fly, then returns to hover at the 31,
    // so the last frame is frame 0's desk
    const rest: P = [530, 1075];
    tip = along([[s0, 430, 990], [tTh - 0.2, rest[0], rest[1]], [tTh + 1.3, rest[0], rest[1]], [end - 0.6, hover[0], hover[1]]], t);
    if (t > end - 0.6) tip = hover;
    rot = lerp(62, HROT, EASE.inOut(clamp01((t - (tTh + 1.3)) / Math.max(0.1, end - 0.6 - tTh - 1.3))));
  }
  const N = 46;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'linear-gradient(170deg, #4b3424 0%, #36251a 50%, #22170f 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <radialGradient id="v1lamp" cx="0.4" cy="0.35" r="0.65">
            <stop offset="0" stopColor="#ffe9c4" stopOpacity={0.22} />
            <stop offset="1" stopColor="#ffe9c4" stopOpacity={0} />
          </radialGradient>
        </defs>
        {Array.from({length: 26}).map((_, i) => (
          <rect key={i} x={0} y={i * 74 + (i % 3) * 9} width={W} height={2} fill="#000" opacity={0.12} />
        ))}
        <g transform={`translate(540 700) scale(${creep}) translate(-540 -700)`}>
          <rect x={0} y={0} width={W} height={1400} fill="url(#v1lamp)" />
          <LowerDesk t={t} />
          {/* palette and water jar */}
          <g transform="translate(110 1015)">
            <ellipse cx={180} cy={90} rx={190} ry={100} fill="#d9c9a8" />
            {[['#c0392b', 80, 60], ['#2f6b3e', 160, 40], ['#57d68d', 240, 60], ['#ffffff', 120, 130], ['#2b3f6b', 220, 135], [GOLD, 300, 110]].map(([c, x, y], i) => (
              <circle key={i} cx={x as number} cy={y as number} r={24} fill={c as string} />
            ))}
          </g>
          <circle cx={700} cy={1160} r={62} fill="#9fb6c9" opacity={0.55} />
          <circle cx={700} cy={1160} r={62} fill="none" stroke="#dfe9f2" strokeWidth={6} opacity={0.7} />
          {/* card */}
          <g transform={`rotate(-4 ${CX + 180} ${CY + 250})`}>
            <rect x={CX + 10} y={CY + 14} width={500 * S} height={700 * S} rx={8} fill="#000" opacity={0.45} />
            <g transform={`translate(${CX} ${CY}) scale(${S})`}>
              <CardFace k={k} shimmer={shimmer} />
            </g>
          </g>
          {/* calendar, on its last page */}
          <g transform="translate(580 360) rotate(5 150 170)">
            <rect x={8} y={12} width={300} height={340} rx={12} fill="#000" opacity={0.4} />
            <rect x={0} y={0} width={300} height={340} rx={12} fill={PAPER} />
            <rect x={0} y={0} width={300} height={84} rx={12} fill={RED} />
            <rect x={0} y={50} width={300} height={34} fill={RED} />
            <text x={150} y={64} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={50} fill={PAPER} letterSpacing={2}>DECEMBER</text>
            <text x={150} y={290} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={200} fill={INK}>31</text>
            {[60, 120, 180, 240].map((x) => <rect key={x} x={x - 6} y={-14} width={12} height={30} rx={6} fill="#8d939c" />)}
          </g>
          {ring > 0 && (
            <path d={`M${RING_C[0] + RING_R[0]},${RING_C[1]} A${RING_R[0]},${RING_R[1]} 0 1 1 ${RING_C[0] - RING_R[0]},${RING_C[1]} A${RING_R[0]},${RING_R[1]} 0 1 1 ${RING_C[0] + RING_R[0]},${RING_C[1]}`}
              fill="none" stroke={RED} strokeWidth={12} strokeLinecap="round" pathLength={1} strokeDasharray={`${ring} 1`} opacity={0.92} />
          )}
          {/* the AI IMAGE print */}
          <g transform={`translate(${pc[0]} ${pc[1]}) rotate(${prot}) scale(0.95) translate(-150 -150)`}>
            <AiPrint t={t} id="v1dp" />
          </g>
          {/* the stream of envelopes to thousands */}
          {stream > 0 && stream < 1 && Array.from({length: N}).map((_, i) => {
            const d = clamp01(stream * 1.8 - (i / N) * 0.8);
            if (d <= 0 || d >= 1) return null;
            const ang = -Math.PI / 2 + ((i * 2.399) % 2.4) - 1.2;
            const r = 60 + EASE.accel(d) * 1400;
            const x = 330 + Math.cos(ang) * r;
            const y = 690 + Math.sin(ang) * r * 0.9;
            const s = lerp(0.35, 0.6, (i * 0.37) % 1);
            return (
              <g key={i} transform={`translate(${x} ${y}) rotate(${(i * 47) % 60 - 30 + d * 90}) scale(${s})`}>
                <Envelope />
              </g>
            );
          })}
          <Brush x={tip[0]} y={tip[1]} s={0.8} rot={rot} paint={id === 's1a' && t < tW ? RED : '#ffffff'} />
        </g>
        <Tag />
      </svg>
    </div>
  );
};

/** The rest of the desk, below the square crop: a sketchbook of studies, pencils and a rag. */
export const LowerDesk: React.FC<{t: number}> = ({t}) => (
  <g>
    <g transform="translate(120 1360) rotate(-6)">
      <rect x={8} y={12} width={520} height={360} rx={10} fill="#000" opacity={0.35} />
      <rect x={0} y={0} width={520} height={360} rx={10} fill="#efe8d8" />
      <rect x={250} y={0} width={20} height={360} fill="#d8cfbb" />
      <path d="M30,250 L90,150 L130,200 L190,120 L240,230" fill="none" stroke="#7a7468" strokeWidth={5} strokeLinejoin="round" />
      <path d="M40,90 Q130,40 230,80" fill="none" stroke="#7fb79a" strokeWidth={8} strokeLinecap="round" opacity={0.8} />
      {[0, 1, 2, 3].map((i) => (
        <polygon key={i} points={`${320 + i * 48},300 ${340 + i * 48},230 ${360 + i * 48},300`} fill="none" stroke="#5b6f61" strokeWidth={5} />
      ))}
      <path d="M300,120 Q390,80 490,110" fill="none" stroke="#7a7468" strokeWidth={4} strokeDasharray="10 8" />
    </g>
    {[0, 1, 2].map((i) => (
      <g key={i} transform={`translate(${700 + i * 60} ${1420 + i * 30}) rotate(${58 + i * 9 + Math.sin(t * 0.7 + i) * 0.6})`}>
        <rect x={0} y={-9} width={300} height={18} rx={4} fill={['#d9a441', '#3d6e8f', '#a34b3c'][i]} />
        <polygon points="300,-9 340,0 300,9" fill="#e8c9a0" />
        <polygon points="326,-3 340,0 326,3" fill="#333" />
      </g>
    ))}
    <path d="M640,1700 q80,-40 170,-10 q70,30 140,-6 l20,120 q-120,40 -330,10 Z" fill="#7d8f9e" opacity={0.85} />
  </g>
);

export const Envelope: React.FC = () => (
  <g>
    <rect x={-150} y={-95} width={300} height={190} rx={8} fill="#000" opacity={0.3} transform="translate(6 8)" />
    <rect x={-150} y={-95} width={300} height={190} rx={8} fill="#efe6d2" />
    <path d="M-150,-95 L0,10 L150,-95" fill="none" stroke="#cdbf9f" strokeWidth={4} />
    <rect x={92} y={-82} width={44} height={52} fill="#2f6b3e" />
    <circle cx={70} cy={-50} r={30} fill="none" stroke="#3a3a3a" strokeWidth={3} opacity={0.7} />
    <rect x={-90} y={30} width={150} height={9} rx={4} fill="#6b6253" />
    <rect x={-90} y={52} width={110} height={9} rx={4} fill="#6b6253" />
  </g>
);

export default V1Card;

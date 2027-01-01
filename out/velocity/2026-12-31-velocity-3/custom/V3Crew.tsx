import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';

// 2026-12-31-velocity-3, round 2: the cargo rides on aircraft, AI flags a repeat issue on a part,
// and a mechanic checks it and decides. One continuous picture: cargo > aircraft > part > flag >
// the mechanic's stamp. No logo, livery, tail, airfield, savings number or percent anywhere.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
type Ctx = {f: number; film: FilmData; from: number; end: number};

const INK = '#141c26';
const PAPER = '#f4efe4';
const TEAL = '#35d6c4';
const RED = '#c8321f';
const HIVIS = '#f08a1c';
const STRIPE = '#e9eef2';
const SKIN = '#b5856a';
const GLOVE = '#2f3a46';
const GLOVE_HI = '#46525f';
const SANS = 'Helvetica, Arial, sans-serif';

const E = (x: number) => EASE.standard(clamp01(x));
const D = (x: number) => EASE.decel(clamp01(x));
const sec = (s: number) => s * FPS;
const at = (film: FilmData, line: string, word: string, occ = 1) => resolveAt({line, word, occurrence: occ}, film.timing);
const pr = (f: number, a: number, d: number) => clamp01((f - a) / (d * FPS));
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

// ------------------------------------------------------------------ shared pieces

const Defs: React.FC = () => (
  <defs>
    <linearGradient id="c3sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#15223a" />
      <stop offset="45%" stopColor="#3b4f73" />
      <stop offset="80%" stopColor="#c9805a" />
      <stop offset="100%" stopColor="#efb27a" />
    </linearGradient>
    <linearGradient id="c3body" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#f3f5f7" />
      <stop offset="60%" stopColor="#d9dee3" />
      <stop offset="100%" stopColor="#9aa4ae" />
    </linearGradient>
    <linearGradient id="c3steel" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stopColor="#d8dee4" />
      <stop offset="100%" stopColor="#6f7b87" />
    </linearGradient>
    <linearGradient id="c3hangar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#0d141c" />
      <stop offset="70%" stopColor="#1c2732" />
      <stop offset="100%" stopColor="#2a3540" />
    </linearGradient>
    <radialGradient id="c3pool" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stopColor="#fff6dc" stopOpacity="0.55" />
      <stop offset="100%" stopColor="#fff6dc" stopOpacity="0" />
    </radialGradient>
    <radialGradient id="c3beam" cx="0%" cy="50%" r="100%">
      <stop offset="0%" stopColor="#fffbe6" stopOpacity="0.75" />
      <stop offset="100%" stopColor="#fffbe6" stopOpacity="0" />
    </radialGradient>
    <filter id="c3glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="8" />
    </filter>
    <filter id="c3shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="14" floodColor="#000" floodOpacity="0.45" />
    </filter>
  </defs>
);

const Label: React.FC<{x: number; y: number; text: string; a: number; size?: number; fill?: string}> = ({x, y, text, a, size = 50, fill = '#ffffff'}) => {
  if (a <= 0.001) return null;
  const w = text.length * size * 0.62 + 44;
  return (
    <g opacity={a} transform={`translate(0 ${(1 - a) * 12})`}>
      <rect x={x - w / 2} y={y - size * 0.98} width={w} height={size * 1.36} rx={12} fill="#080d13" opacity={0.92} />
      <text x={x} y={y} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} fill={fill}>{text}</text>
    </g>
  );
};

// A two-bone arm from the shoulder to the hand, so the hand is always on the end of the arm.
const ik = (sx: number, sy: number, hx: number, hy: number, l1: number, l2: number, bend: 1 | -1): [number, number] => {
  const dx = hx - sx, dy = hy - sy;
  const d = Math.min(Math.max(Math.hypot(dx, dy), Math.abs(l1 - l2) + 1), l1 + l2 - 1);
  const a = Math.atan2(dy, dx);
  const c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d);
  const b = Math.acos(Math.max(-1, Math.min(1, c)));
  return [sx + Math.cos(a + bend * b) * l1, sy + Math.sin(a + bend * b) * l1];
};

// A gloved hand: palm, four fingers and a thumb, turned along the forearm.
const Glove: React.FC<{x: number; y: number; ang: number; s?: number; grip?: boolean}> = ({x, y, ang, s = 1, grip = true}) => (
  <g transform={`translate(${x} ${y}) rotate(${(ang * 180) / Math.PI}) scale(${s})`}>
    <rect x={-8} y={-22} width={40} height={44} rx={14} fill={GLOVE} />
    {grip
      ? [0, 1, 2, 3].map((i) => <rect key={i} x={24} y={-20 + i * 10.5} width={18} height={11} rx={5} fill={GLOVE_HI} stroke={GLOVE} strokeWidth={1.5} />)
      : [0, 1, 2, 3].map((i) => <rect key={i} x={26} y={-19 + i * 10} width={30 - Math.abs(i - 1.5) * 4} height={10} rx={5} fill={GLOVE_HI} stroke={GLOVE} strokeWidth={1.5} />)}
    <rect x={6} y={-30} width={24} height={13} rx={6} fill={GLOVE_HI} stroke={GLOVE} strokeWidth={1.5} transform="rotate(-24 6 -24)" />
    <rect x={-16} y={-20} width={12} height={40} rx={4} fill="#1c242d" />
  </g>
);

const Arm: React.FC<{sx: number; sy: number; hx: number; hy: number; l1?: number; l2?: number; bend?: 1 | -1; w?: number; grip?: boolean; gs?: number}> = ({sx, sy, hx, hy, l1 = 150, l2 = 140, bend = 1, w = 38, grip = true, gs = 1}) => {
  const [ex, ey] = ik(sx, sy, hx, hy, l1, l2, bend);
  const ang = Math.atan2(hy - ey, hx - ex);
  const wx = hx - Math.cos(ang) * 14 * gs, wy = hy - Math.sin(ang) * 14 * gs;
  return (
    <g>
      <line x1={sx} y1={sy} x2={ex} y2={ey} stroke={HIVIS} strokeWidth={w} strokeLinecap="round" />
      <line x1={ex} y1={ey} x2={wx} y2={wy} stroke={HIVIS} strokeWidth={w * 0.86} strokeLinecap="round" />
      <line x1={lerp(ex, wx, 0.55)} y1={lerp(ey, wy, 0.55)} x2={lerp(ex, wx, 0.72)} y2={lerp(ey, wy, 0.72)} stroke={STRIPE} strokeWidth={w * 0.86} />
      <Glove x={wx} y={wy} ang={ang} s={gs} grip={grip} />
    </g>
  );
};

// ------------------------------------------------------------------ the ramp world (s1 to s4, s11)

const BOX_PERIOD = 0.9; // seconds between boxes on the belt
const BELT_A: [number, number] = [1010, 1000]; // foot of the belt
const BELT_B: [number, number] = [770, 752]; // the door sill
const beltAt = (u: number): [number, number] => [lerp(BELT_A[0], BELT_B[0], u), lerp(BELT_A[1], BELT_B[1], u)];
const BELT_ANG = (Math.atan2(BELT_B[1] - BELT_A[1], BELT_B[0] - BELT_A[0]) * 180) / Math.PI;

const Box: React.FC<{x: number; y: number; r: number; i: number}> = ({x, y, r, i}) => {
  const w = 70 + rnd(i) * 26, h = 46 + rnd(i + 3) * 18;
  const col = ['#b8895a', '#a9794b', '#c29866', '#9b7048'][i % 4];
  return (
    <g transform={`translate(${x} ${y}) rotate(${r})`}>
      <rect x={-w / 2} y={-h} width={w} height={h} rx={4} fill={col} stroke="#6b4a2c" strokeWidth={2.5} />
      <rect x={-w / 2} y={-h * 0.58} width={w} height={8} fill="#e2c79d" opacity={0.75} />
      <rect x={-4} y={-h} width={8} height={h} fill="#e2c79d" opacity={0.5} />
    </g>
  );
};

const Mountains: React.FC = () => (
  <g>
    <path d="M -200 960 L 40 770 L 170 850 L 330 700 L 470 820 L 610 730 L 790 860 L 930 760 L 1280 960 Z" fill="#46556d" />
    <path d="M 40 770 L 95 815 L 70 812 L 40 790 L 12 812 Z" fill="#e8eef5" />
    <path d="M 330 700 L 392 752 L 360 748 L 330 724 L 298 750 L 270 748 Z" fill="#eef3f8" />
    <path d="M 610 730 L 664 772 L 634 770 L 610 752 L 585 770 Z" fill="#e8eef5" />
    <path d="M 930 760 L 990 800 L 958 798 L 930 780 L 902 800 Z" fill="#e8eef5" />
    <path d="M -200 960 L 120 880 L 300 930 L 520 870 L 760 940 L 1000 880 L 1280 960 Z" fill="#35425a" />
  </g>
);

// The same sign-off sheet as the hangar close, on a stand on the ramp: SIGN-OFF, then FOUND BY AI, REVIEWED
// and FINAL SAY. Empty at the open; at the payoff it carries the REPEAT flag, the tick and DECIDED BY CREW,
// the stamp drawn with its one red outline (no box outline under it). Every word 48 px, inside x 120 to 900
// under the s1 push, and the board ends at y 1124, above the caption rect.
const RampSheet: React.FC<{f: number; stamped: boolean; blink: number}> = ({stamped, blink}) => {
  const BX = 470, BW = 230;
  const rows = [{y: 862, h: 72}, {y: 946, h: 72}, {y: 1048, h: 112}];
  return (
    <g filter="url(#c3shadow)">
      <rect x={394} y={1120} width={14} height={150} fill="#39434e" />
      <rect x={346} y={1256} width={110} height={14} rx={6} fill="#39434e" />
      <rect x={118} y={748} width={600} height={376} rx={14} fill="#5a4330" />
      <rect x={130} y={760} width={576} height={352} rx={6} fill={PAPER} />
      <rect x={368} y={738} width={100} height={30} rx={8} fill="#8a939c" />
      <text x={144} y={808} fontFamily={SANS} fontWeight={800} fontSize={48} fill={INK}>SIGN-OFF</text>
      <rect x={144} y={820} width={548} height={3} fill="#c9c0ad" />
      {['FOUND BY AI', 'REVIEWED', 'FINAL SAY'].map((t, i) => {
        const r = rows[i];
        const empty = i === 2 && !stamped;
        return (
          <g key={t}>
            <text x={144} y={r.y + 17} fontFamily={SANS} fontWeight={700} fontSize={48} fill="#2c3642">{t}</text>
            {!(i === 2 && stamped) && (
              <rect x={BX} y={r.y - r.h / 2} width={BW} height={r.h} rx={8} fill="#fffdf7" stroke="#7d8894" strokeWidth={4}
                strokeDasharray={empty ? '14 10' : '0'} opacity={empty ? 0.6 + 0.4 * blink : 1} />
            )}
          </g>
        );
      })}
      {stamped && (
        <g>
          <path d={`M ${BX + 8} ${rows[0].y - 28} L ${BX + 214} ${rows[0].y - 28} L ${BX + 192} ${rows[0].y} L ${BX + 214} ${rows[0].y + 28} L ${BX + 8} ${rows[0].y + 28} Z`} fill={TEAL} stroke="#0b3b36" strokeWidth={3} />
          <text x={BX + 18} y={rows[0].y + 17} fontFamily={MONO} fontWeight={800} fontSize={48} fill="#06201d">REPEAT</text>
          <path d={`M ${BX + 70} ${rows[1].y} L ${BX + 108} ${rows[1].y + 26} L ${BX + 170} ${rows[1].y - 28}`} fill="none" stroke="#1f5fbf" strokeWidth={12} strokeLinecap="round" strokeLinejoin="round" />
          <g transform={`rotate(-2 ${BX + BW / 2} ${rows[2].y})`}>
            <rect x={BX + 4} y={rows[2].y - 52} width={BW - 8} height={104} rx={8} fill={PAPER} stroke={RED} strokeWidth={6} />
            <text x={BX + BW / 2} y={rows[2].y - 7} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={RED}>DECIDED</text>
            <text x={BX + BW / 2} y={rows[2].y + 38} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={RED}>BY CREW</text>
          </g>
        </g>
      )}
    </g>
  );
};

const Ramp: React.FC<{f: number; film: FilmData; stamped: boolean; beacon?: number; sheet?: boolean}> = ({f, film, stamped, beacon = 0, sheet = true}) => {
  const t = f / FPS;
  const cargo = at(film, 'l1', 'cargo') / FPS;
  // boxes: one reaches the door (u = 1) at the word cargo, then every BOX_PERIOD
  const boxes = [];
  for (let k = 0; k < 4; k++) {
    const u = (t - cargo) / (4 * BOX_PERIOD) + 0.995 - k / 4;
    const uu = u - Math.floor(u);
    if (uu < 0.94) {
      const [x, y] = beltAt(uu);
      boxes.push(<Box key={k} x={x} y={y - 8} r={BELT_ANG} i={k} />);
    } else {
      const tip = (uu - 0.94) / 0.06;
      boxes.push(<g key={k} opacity={1 - clamp01((tip - 0.7) / 0.3)}><Box x={lerp(BELT_B[0], 690, tip)} y={BELT_B[1] - 8 - tip * 4} r={lerp(BELT_ANG, 0, tip)} i={k} /></g>);
    }
  }
  const rollers = [];
  for (let i = 0; i < 16; i++) {
    const uu = ((i / 16 + t * 0.35) % 1);
    const [x, y] = beltAt(uu);
    rollers.push(<circle key={i} cx={x} cy={y + 8} r={4} fill="#1d252e" />);
  }
  const windows = [];
  for (let i = 0; i < 26; i++) windows.push(<rect key={i} x={-120 + i * 58} y={520} width={24} height={34} rx={11} fill="#2a3644" />);
  return (
    <g>
      <rect x={-600} y={-400} width={2400} height={1400} fill="url(#c3sky)" />
      <Mountains />
      <rect x={-600} y={958} width={2400} height={1400} fill="#2b3139" />
      <rect x={-600} y={958} width={2400} height={8} fill="#3e4650" />
      {[0, 1, 2].map((i) => <rect key={i} x={-400 + i * 700} y={1180} width={420} height={12} fill="#c9a23a" opacity={0.7} />)}
      {/* far wing and engine behind the body */}
      <path d="M 40 640 L 420 640 L 360 700 L -60 690 Z" fill="#aab3bc" />
      {/* fuselage */}
      <rect x={-500} y={430} width={2200} height={330} rx={165} fill="url(#c3body)" />
      <rect x={-500} y={700} width={2200} height={60} fill="#8d97a1" opacity={0.35} />
      {windows}
      <rect x={-200} y={430} width={20} height={330} fill="#c3cad1" opacity={0.6} />
      <rect x={1040} y={430} width={20} height={330} fill="#c3cad1" opacity={0.6} />
      {/* cargo door, open, the panel raised */}
      <rect x={640} y={650} width={150} height={104} rx={8} fill="#11171e" />
      <rect x={640} y={650} width={150} height={104} rx={8} fill="none" stroke="#7b8590" strokeWidth={4} />
      <path d="M 636 650 L 794 650 L 800 598 L 630 598 Z" fill="#cfd5db" stroke="#7b8590" strokeWidth={3} />
      <rect x={650} y={700} width={130} height={50} fill="#1c242d" />
      {/* beacon on the belly */}
      <ellipse cx={520} cy={764} rx={16} ry={8} fill={beacon > 0.5 ? '#ff3b2f' : '#7a2a24'} />
      {beacon > 0.5 && <circle cx={520} cy={768} r={46} fill="#ff3b2f" opacity={0.35} filter="url(#c3glow)" />}
      {/* near wing root and engine */}
      <path d="M 60 650 L 460 650 L 300 780 L -160 800 Z" fill="#c7ced5" stroke="#8e99a4" strokeWidth={3} />
      <rect x={-40} y={760} width={300} height={118} rx={58} fill="#b9c2ca" stroke="#808b96" strokeWidth={3} />
      <ellipse cx={-38} cy={819} rx={22} ry={56} fill="#2a323b" />
      <rect x={60} y={748} width={90} height={24} fill="#aeb7c0" />
      {/* main gear */}
      <rect x={410} y={756} width={22} height={150} fill="#59636d" />
      <rect x={398} y={850} width={46} height={14} fill="#59636d" />
      <circle cx={420} cy={902} r={60} fill="#1b2026" />
      <circle cx={420} cy={902} r={30} fill="#6d7782" />
      <circle cx={420} cy={902} r={10} fill="#2b3139" />
      {/* belt loader */}
      <g>
        <rect x={860} y={960} width={260} height={60} rx={10} fill="#d9b23a" />
        <circle cx={900} cy={1030} r={24} fill="#1b2026" />
        <circle cx={1080} cy={1030} r={24} fill="#1b2026" />
        <line x1={BELT_A[0] + 30} y1={BELT_A[1] + 14} x2={BELT_B[0]} y2={BELT_B[1] + 14} stroke="#2b3139" strokeWidth={26} strokeLinecap="round" />
        <line x1={BELT_A[0] + 30} y1={BELT_A[1] + 30} x2={BELT_B[0] + 10} y2={BELT_B[1] + 30} stroke="#c9a23a" strokeWidth={10} />
        <line x1={960} y1={968} x2={900} y2={870} stroke="#9aa3ac" strokeWidth={10} />
        {rollers}
      </g>
      {boxes}
      {sheet && <RampSheet f={f} stamped={stamped} blink={0.5 + 0.5 * Math.sin(t * 6)} />}
    </g>
  );
};

const camT = (cx: number, cy: number, z: number) => `translate(540 960) scale(${z}) translate(${-cx} ${-cy})`;

// s1: the opening wide, and the question label
const S1: React.FC<Ctx> = ({f, film, from, end}) => {
  const z = lerp(1, 1.04, E((f - from) / (end - from)));
  const q = at(film, 'l1', "hawaiian's");
  return (
    <g>
      <g transform={camT(540, 960, z)}><Ramp f={f} film={film} stamped={false} /></g>
      <Label x={540} y={392} text="WHO HAS THE FINAL SAY?" a={E(pr(f, q, 0.3))} />
    </g>
  );
};

// s2: close on the door. Three separate frames on "million": the push lands first (0.2 s before the word),
// the total stamps on the heard word, and the BOTH AIRLINES line drops on the plan's hit at 4.525 s.
const S2: React.FC<Ctx> = ({f, film, from, end}) => {
  const m = at(film, 'l1', 'million');
  const pushEnd = m - sec(0.2);
  const z = lerp(2.0, 2.12, E((f - from) / Math.max(1, pushEnd - from)));
  const k = f >= m ? D((f - m) / sec(0.14)) : 0;
  const hit = Math.round(4.525 * FPS);
  const k2 = f >= hit ? D((f - hit) / sec(0.12)) : 0;
  return (
    <g>
      <g transform={camT(735, 740, z)}><Ramp f={f} film={film} stamped={false} sheet={false} /></g>
      {f >= m && (
        <g transform={`translate(540 560) scale(${lerp(1.3, 1, k)}) translate(-540 -560)`} opacity={k}>
          <rect x={150} y={380} width={780} height={330} rx={22} fill="#0a0f15" opacity={0.93} />
          <text x={540} y={560} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={190} fill="#ffffff">69.7</text>
          <text x={540} y={650} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={74} fill="#ffd27a">MILLION POUNDS</text>
        </g>
      )}
      {k2 > 0 && (
        <g opacity={k2} transform={`translate(0 ${(1 - k2) * -40})`}>
          <rect x={200} y={730} width={680} height={70} rx={12} fill="#0a0f15" opacity={0.93} />
          <text x={540} y={782} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#ffffff">BOTH AIRLINES, TOGETHER</text>
        </g>
      )}
    </g>
  );
};

// s3: medium on the belly, a box tips in on "from", then the camera trucks toward the wing
const S3: React.FC<Ctx> = ({f, film, from, end}) => {
  const fr = at(film, 'l1', 'from');
  const u = E(pr(f, fr, (end - fr) / FPS));
  return <g transform={camT(lerp(760, 600, u), lerp(760, 790, u), 1.5)}><Ramp f={f} film={film} stamped={false} sheet={false} /></g>;
};

// s4: wide, low, under the wing: the gear, the beacon starts on "Alaska"
const S4: React.FC<Ctx> = ({f, film, from, end}) => {
  const ak = at(film, 'l1', 'alaska', 2);
  const u = E((f - from) / (end - from));
  const on = f >= ak ? (Math.floor((f - ak) / sec(0.45)) % 2 === 0 ? 1 : 0) : 0;
  return <g transform={camT(lerp(560, 440, u), 860, 1.75)}><Ramp f={f} film={film} stamped={false} beacon={on} sheet={false} /></g>;
};

// s11: back to the opening wide, signed
const S11: React.FC<Ctx> = ({f, film}) => (
  <g transform={camT(540, 960, 1)}><Ramp f={f} film={film} stamped={true} /></g>
);

// ------------------------------------------------------------------ the hangar (s5 to s10)

const Hangar: React.FC<{f: number; lights: number[]}> = ({f, lights}) => {
  const t = f / FPS;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill="url(#c3hangar)" />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M ${-100 + i * 240} 80 L ${40 + i * 240} 300 L ${180 + i * 240} 80`} fill="none" stroke="#2c3844" strokeWidth={10} />
      ))}
      <rect x={0} y={76} width={W} height={12} fill="#2c3844" />
      {lights.map((a, i) => (
        <g key={i} opacity={a}>
          <rect x={190 + i * 290} y={150} width={120} height={26} rx={6} fill="#fff8df" />
          <ellipse cx={250 + i * 290} cy={176} rx={120} ry={46} fill="#fff8df" opacity={0.55} filter="url(#c3glow)" />
          <path d={`M ${200 + i * 290} 176 L ${300 + i * 290} 176 L ${420 + i * 290} 1300 L ${80 + i * 290} 1300 Z`} fill="#fff6dc" opacity={0.07} />
        </g>
      ))}
      <rect x={0} y={1240} width={W} height={H - 1240} fill="#343f4a" />
      <rect x={0} y={1240} width={W} height={6} fill="#4b5661" />
      <ellipse cx={540} cy={1250} rx={520} ry={40} fill="url(#c3pool)" opacity={Math.max(...lights, 0.1)} />
      {[0, 1, 2].map((i) => <circle key={i} cx={200 + i * 320 + Math.sin(t + i) * 10} cy={1300} r={2} fill="#9fb0c0" opacity={0.3} />)}
    </g>
  );
};

// The main wheel, big, with its brake stack. Spot = the flagged spot on the brake.
const WX = 540, WY = 860;
const SPOT: [number, number] = [668, 700];
const Wheel: React.FC<{f: number; lit: number}> = ({f, lit}) => (
  <g>
    <rect x={WX - 30} y={240} width={60} height={380} fill="#59636d" />
    <rect x={WX - 60} y={560} width={120} height={46} rx={8} fill="#4a535c" />
    {/* brake housing behind the rim, upper right */}
    <g>
      <rect x={560} y={610} width={230} height={170} rx={16} fill="#5e666f" stroke="#2c333a" strokeWidth={4} />
      {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={580 + i * 40} y={630} width={26} height={130} rx={5} fill={i % 2 ? '#6e4a3a' : '#85624f'} />)}
      <circle cx={760} cy={640} r={14} fill="#2c333a" />
      <circle cx={760} cy={750} r={14} fill="#2c333a" />
    </g>
    <circle cx={WX} cy={WY} r={330} fill="#151a20" />
    <circle cx={WX} cy={WY} r={318} fill="none" stroke="#242b33" strokeWidth={14} />
    {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => {
      const a = (i / 8) * Math.PI * 2;
      return <rect key={i} x={WX + Math.cos(a) * 300 - 14} y={WY + Math.sin(a) * 300 - 6} width={28} height={12} fill="#1f252c" transform={`rotate(${(a * 180) / Math.PI + 90} ${WX + Math.cos(a) * 300} ${WY + Math.sin(a) * 300})`} />;
    })}
    <circle cx={WX} cy={WY} r={190} fill="url(#c3steel)" />
    <circle cx={WX} cy={WY} r={150} fill="#8a949e" />
    {[0, 1, 2, 3, 4, 5].map((i) => {
      const a = (i / 6) * Math.PI * 2 + 0.3;
      return <circle key={i} cx={WX + Math.cos(a) * 110} cy={WY + Math.sin(a) * 110} r={14} fill="#4a535c" />;
    })}
    <circle cx={WX} cy={WY} r={56} fill="#5e666f" />
    <circle cx={WX} cy={WY} r={20} fill="#2c333a" />
    {/* the brake shows through the upper right of the rim */}
    <path d={`M ${WX + 60} ${WY - 180} A 190 190 0 0 1 ${WX + 185} ${WY - 40} L ${WX + 90} ${WY - 30} Z`} fill="#85624f" opacity={0.9} />
    <ellipse cx={WX} cy={WY - 80} rx={300} ry={260} fill="#fff6dc" opacity={0.1 * lit} />
  </g>
);

const Flag: React.FC<{x: number; y: number; s?: number; a?: number; words?: boolean}> = ({x, y, s = 1, a = 1, words = true}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={a}>
    <line x1={0} y1={0} x2={0} y2={-120} stroke="#e9fbf8" strokeWidth={6} strokeLinecap="round" />
    <path d="M 0 -120 L 230 -120 L 200 -84 L 230 -48 L 0 -48 Z" fill={TEAL} stroke="#0b3b36" strokeWidth={3} />
    {words && <text x={18} y={-66} fontFamily={MONO} fontWeight={800} fontSize={48} fill="#06201d">REPEAT</text>}
    <circle cx={0} cy={0} r={10} fill={TEAL} stroke="#0b3b36" strokeWidth={3} />
  </g>
);

// s5: the same wheel in the hangar, floodlights snap on, the third on "teams"
const S5: React.FC<Ctx> = ({f, film, from, end}) => {
  const tm = at(film, 'l2', 'teams');
  const hang = at(film, 'l2', 'airlines');
  const lights = [tm - sec(0.5), tm - sec(0.25), tm].map((a) => (f >= a ? 1 : 0.08));
  const z = lerp(1.0, 1.1, E((f - from) / (end - from)));
  return (
    <g>
      <g transform={`translate(540 860) scale(${z}) translate(-540 -860)`}>
        <Hangar f={f} lights={lights} />
        <Wheel f={f} lit={lights[2]} />
      </g>
      <Label x={540} y={400} text="IN THE HANGAR" a={E(pr(f, hang, 0.3))} />
    </g>
  );
};

// the earlier write-up on the same spot lights before the flag
const Tags: React.FC<{f: number; t0: number}> = ({f, t0}) => {
  // one earlier write-up on the same spot: it came back, with no count drawn (no claim gives one)
  const P: [number, number][] = [[SPOT[0] - 180, SPOT[1] + 40]];
  return (
    <g>
      {P.map((p, i) => {
        const a = E(pr(f, t0 + sec(0.15 * i), 0.15));
        if (a <= 0) return null;
        return (
          <g key={i} opacity={a}>
            <line x1={p[0]} y1={p[1]} x2={SPOT[0]} y2={SPOT[1]} stroke={TEAL} strokeWidth={4} strokeDasharray="10 8" opacity={0.8} />
            <g transform={`translate(${p[0]} ${p[1]}) rotate(${-6 + i * 8})`}>
              <rect x={-44} y={-28} width={88} height={56} rx={6} fill="#e8dcc0" stroke="#8d7a55" strokeWidth={3} opacity={0.88} />
              <circle cx={-30} cy={0} r={6} fill="#8d7a55" />
              <rect x={-16} y={-12} width={48} height={7} fill="#8d7a55" />
              <rect x={-16} y={4} width={36} height={7} fill="#8d7a55" />
            </g>
          </g>
        );
      })}
    </g>
  );
};

// s6: the AI at work: scan, the earlier write-up lights, the REPEAT flag pins on "repeat"
const S6: React.FC<Ctx> = ({f, film, from, end}) => {
  const rp = at(film, 'l2', 'repeat');
  const so = at(film, 'l2', 'sooner');
  const z = lerp(1.55, 1.68, E((f - from) / (end - from)));
  const scanA = from + sec(0.1);
  const scanB = rp - sec(0.5);
  const sx = lerp(300, 900, E((f - scanA) / Math.max(1, scanB - scanA)));
  const scanOn = f < scanB + sec(0.2) ? 1 - pr(f, scanB, 0.2) : 0;
  const pin = f >= rp ? D((f - rp) / sec(0.16)) : 0;
  const pulse = f >= rp ? 0.5 + 0.5 * Math.sin((f - rp) / FPS * 5) : 0;
  const ret = E(pr(f, scanB, 0.25));
  return (
    <g>
      <g transform={`translate(${SPOT[0]} ${SPOT[1]}) scale(${z}) translate(${-SPOT[0]} ${-SPOT[1] + 40})`}>
        <Hangar f={f} lights={[1, 1, 1]} />
        <Wheel f={f} lit={1} />
        <Tags f={f} t0={scanB - sec(0.2)} />
        {scanOn > 0 && (
          <g opacity={scanOn}>
            <rect x={sx - 3} y={520} width={6} height={420} fill={TEAL} />
            <rect x={sx - 40} y={520} width={80} height={420} fill={TEAL} opacity={0.12} />
          </g>
        )}
        {ret > 0 && (
          <g opacity={ret} stroke={TEAL} strokeWidth={5} fill="none">
            <path d={`M ${SPOT[0] - 60} ${SPOT[1] - 30} v -30 h 30 M ${SPOT[0] + 60} ${SPOT[1] - 30} v -30 h -30 M ${SPOT[0] - 60} ${SPOT[1] + 30} v 30 h 30 M ${SPOT[0] + 60} ${SPOT[1] + 30} v 30 h -30`} />
            <circle cx={SPOT[0]} cy={SPOT[1]} r={44 + pulse * 10} opacity={0.5} />
          </g>
        )}
      </g>
      {/* screen-space: flag and AI chip at the projected spot */}
      {pin > 0 && <Flag x={540} y={lerp(560, 740, pin)} s={1.15} a={pin} />}
      {ret > 0 && (
        <g opacity={ret}>
          <rect x={410} y={830} width={110} height={70} rx={10} fill="#06201d" stroke={TEAL} strokeWidth={4} />
          <text x={465} y={882} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={48} fill={TEAL}>AI</text>
        </g>
      )}
      <Label x={540} y={400} text="REPEAT ISSUE" a={E(pr(f, so, 0.3))} />
    </g>
  );
};

// The sign-off sheet, close. Rows: FOUND BY AI, REVIEWED, FINAL SAY.
const SX0 = 150, SY0 = 470, SW0 = 720;
const Sheet: React.FC<{flag: number; tick: number; stamp: number; blink: number; oy?: number}> = ({flag, tick, stamp, blink, oy = 0}) => {
  const row = (i: number) => SY0 + 170 + i * 190;
  // oy is the sheet's screen offset during a move: a word fades in only once its top is below the tag chip, y 340 (T4 line 240)
  const ta = (top: number) => clamp01((top + oy - 340) / 40);
  return (
    <g filter="url(#c3shadow)">
      <rect x={SX0 - 26} y={SY0 - 30} width={SW0 + 52} height={700} rx={22} fill="#5a4330" />
      <rect x={SX0} y={SY0} width={SW0} height={650} rx={8} fill={PAPER} />
      <rect x={SX0 + 250} y={SY0 - 46} width={220} height={52} rx={12} fill="#8a939c" />
      <text x={SX0 + 36} y={SY0 + 82} fontFamily={SANS} fontWeight={800} fontSize={56} fill={INK} opacity={ta(SY0 + 40)}>SIGN-OFF</text>
      <rect x={SX0 + 36} y={SY0 + 106} width={SW0 - 72} height={4} fill="#c9c0ad" />
      {['FOUND BY AI', 'REVIEWED', 'FINAL SAY'].map((t, i) => (
        <g key={t}>
          <text x={SX0 + 36} y={row(i) + 20} fontFamily={SANS} fontWeight={700} fontSize={50} fill="#2c3642" opacity={ta(row(i) - 20)}>{t}</text>
          <rect x={SX0 + 400} y={row(i) - 52} width={284} height={104} rx={10} fill="#fffdf7" stroke="#7d8894" strokeWidth={4}
            strokeDasharray={i === 2 && stamp < 1 ? '14 10' : '0'} opacity={i === 2 && stamp < 1 ? 0.55 + 0.45 * blink : 1} />
        </g>
      ))}
      {flag > 0 && (
        <g opacity={flag}>
          <path d={`M ${SX0 + 420} ${row(0) - 36} L ${SX0 + 640} ${row(0) - 36} L ${SX0 + 612} ${row(0)} L ${SX0 + 640} ${row(0) + 36} L ${SX0 + 420} ${row(0) + 36} Z`} fill={TEAL} stroke="#0b3b36" strokeWidth={3} />
          <text x={SX0 + 436} y={row(0) + 17} fontFamily={MONO} fontWeight={800} fontSize={48} fill="#06201d">REPEAT</text>
        </g>
      )}
      {tick > 0 && (
        <path d={`M ${SX0 + 480} ${row(1)} L ${SX0 + 530} ${row(1) + 40} L ${SX0 + 620} ${row(1) - 44}`} fill="none" stroke="#1f5fbf" strokeWidth={14}
          strokeLinecap="round" strokeLinejoin="round" strokeDasharray={260} strokeDashoffset={260 * (1 - tick)} />
      )}
      {stamp > 0 && (
        <g transform={`translate(${SX0 + 542} ${row(2)}) rotate(-5) scale(${lerp(1.25, 1, stamp)})`} opacity={Math.min(1, stamp * 3)}>
          <rect x={-150} y={-62} width={300} height={124} rx={10} fill={PAPER} stroke={RED} strokeWidth={8} />
          <text x={0} y={-8} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={50} fill={RED}>DECIDED</text>
          <text x={0} y={46} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={50} fill={RED}>BY CREW</text>
        </g>
      )}
    </g>
  );
};
const ROW = (i: number) => SY0 + 170 + i * 190;

// s7: the camera tilts UP off the brake (the wheel drops out of frame) onto the sign-off sheet, which settles in
// the first 0.6 s; the flag rises with the tilt and docks in FOUND BY AI on "final"; FINAL SAY stays empty.
// The sheet comes down from above, so no row ever passes under the caption rect or below y 1248, and each
// word fades in only as its top crosses y 250.
const S7: React.FC<Ctx> = ({f, film, from, end}) => {
  const fi = at(film, 'l3', 'final');
  const fd = at(film, 'l3', 'finds');
  const t = f / FPS;
  const u = D((f - from) / sec(0.6));
  const uf = E((f - from) / Math.max(1, fi - from));
  const oy = lerp(-700, 0, u);
  const wy = lerp(0, 820, u);
  const fx = lerp(560, SX0 + 420, uf), fy = lerp(900, ROW(0) + 36, uf);
  const docked = f >= fi;
  return (
    <g>
      <g transform={`translate(0 ${oy * 0.35})`}><rect x={0} y={1240} width={W} height={1000} fill="#343f4a" /><Hangar f={f} lights={[1, 1, 1]} /></g>
      <g transform={`translate(0 ${wy}) translate(540 860) scale(1.2) translate(-540 -860)`}><Wheel f={f} lit={1} /></g>
      <g transform={`translate(0 ${oy})`}>
        <Sheet flag={docked ? 1 : 0} tick={0} stamp={0} blink={0.5 + 0.5 * Math.sin(t * 6)} oy={oy} />
      </g>
      {!docked && (
        <g transform={`translate(${fx} ${fy}) scale(${lerp(1.15, 1.0, uf)})`}>
          <path d="M 0 -72 L 220 -72 L 192 -36 L 220 0 L 0 0 Z" fill={TEAL} stroke="#0b3b36" strokeWidth={3} />
          <text x={16} y={-19} fontFamily={MONO} fontWeight={800} fontSize={48} fill="#06201d">REPEAT</text>
        </g>
      )}
      <Label x={540} y={400} text="FLAGGED, NOT DECIDED" a={E(pr(f, fd, 0.3))} />
    </g>
  );
};

// The mechanic, full figure, crouched at the wheel: body from hips to head, both arms by IK.
const Mechanic: React.FC<{x: number; y: number; light: [number, number]; sheet: [number, number]; s?: number}> = ({x, y, light, sheet, s = 1}) => {
  // local shoulder points
  const shR: [number, number] = [x + 34 * s, y - 250 * s];
  const shL: [number, number] = [x - 20 * s, y - 256 * s];
  return (
    <g>
      {/* far arm holds the sheet low */}
      <g transform={`translate(${sheet[0]} ${sheet[1]}) rotate(-8)`}>
        <rect x={-20} y={-10} width={130} height={170} rx={8} fill="#5a4330" />
        <rect x={-12} y={0} width={114} height={150} rx={4} fill={PAPER} />
        <rect x={0} y={20} width={60} height={8} fill="#9aa3ac" />
        <rect x={0} y={50} width={80} height={8} fill="#9aa3ac" />
        <rect x={0} y={80} width={70} height={8} fill="#9aa3ac" />
      </g>
      <Arm sx={shL[0]} sy={shL[1]} hx={sheet[0]} hy={sheet[1]} l1={120 * s} l2={115 * s} bend={1} w={34 * s} gs={s} />
      {/* legs: crouched, one knee down */}
      <path d={`M ${x - 40 * s} ${y - 40 * s} L ${x + 80 * s} ${y + 30 * s} L ${x + 70 * s} ${y + 150 * s}`} fill="none" stroke="#263240" strokeWidth={46 * s} strokeLinecap="round" strokeLinejoin="round" />
      <path d={`M ${x - 30 * s} ${y - 30 * s} L ${x - 60 * s} ${y + 120 * s} L ${x - 160 * s} ${y + 140 * s}`} fill="none" stroke="#1f2935" strokeWidth={46 * s} strokeLinecap="round" strokeLinejoin="round" />
      <rect x={x + 44 * s} y={y + 136 * s} width={70 * s} height={30 * s} rx={10 * s} fill="#11161c" />
      <rect x={x - 200 * s} y={y + 124 * s} width={60 * s} height={34 * s} rx={10 * s} fill="#11161c" />
      {/* torso, leaning in */}
      <path d={`M ${x - 64 * s} ${y - 20 * s} Q ${x - 80 * s} ${y - 200 * s} ${x - 20 * s} ${y - 280 * s} L ${x + 60 * s} ${y - 270 * s} Q ${x + 80 * s} ${y - 150 * s} ${x + 40 * s} ${y - 10 * s} Z`} fill={HIVIS} />
      <path d={`M ${x - 70 * s} ${y - 110 * s} L ${x + 64 * s} ${y - 104 * s}`} stroke={STRIPE} strokeWidth={14 * s} />
      <path d={`M ${x - 64 * s} ${y - 60 * s} L ${x + 52 * s} ${y - 56 * s}`} stroke={STRIPE} strokeWidth={14 * s} />
      {/* neck and head, in profile facing right */}
      <rect x={x + 4 * s} y={y - 312 * s} width={34 * s} height={40 * s} fill={SKIN} />
      <ellipse cx={x + 26 * s} cy={y - 352 * s} rx={44 * s} ry={50 * s} fill={SKIN} />
      <path d={`M ${x - 20 * s} ${y - 362 * s} Q ${x - 14 * s} ${y - 410 * s} ${x + 30 * s} ${y - 408 * s} Q ${x + 70 * s} ${y - 404 * s} ${x + 72 * s} ${y - 366 * s} Z`} fill="#22344a" />
      <path d={`M ${x + 64 * s} ${y - 372 * s} L ${x + 106 * s} ${y - 364 * s} L ${x + 64 * s} ${y - 356 * s} Z`} fill="#22344a" />
      <path d={`M ${x - 20 * s} ${y - 360 * s} Q ${x - 30 * s} ${y - 320 * s} ${x - 6 * s} ${y - 306 * s}`} fill="#3a2a20" />
      <circle cx={x + 50 * s} cy={y - 352 * s} r={5 * s} fill="#2b1f1a" />
      <path d={`M ${x + 68 * s} ${y - 330 * s} Q ${x + 58 * s} ${y - 322 * s} ${x + 50 * s} ${y - 326 * s}`} fill="none" stroke="#7b5040" strokeWidth={4 * s} />
      {/* near arm holds the flashlight */}
      <Arm sx={shR[0]} sy={shR[1]} hx={light[0]} hy={light[1]} l1={125 * s} l2={120 * s} bend={1} w={38 * s} gs={s} />
    </g>
  );
};

// s8: wide in the hangar, the mechanic raises her light onto the flagged brake on "review"
const S8: React.FC<Ctx> = ({f, film, from, end}) => {
  const rv = at(film, 'l4', 'review');
  const up = E(pr(f, rv - sec(0.35), 0.35));
  const z = lerp(1.0, 1.05, E((f - from) / (end - from)));
  const s = 1.15;
  const mx = 250, my = 930;
  const hand: [number, number] = [lerp(mx + 170 * s, mx + 215 * s, up), lerp(my - 110 * s, my - 300 * s, up)];
  const tgt: [number, number] = [720, 790];
  const ang = Math.atan2(tgt[1] - hand[1], tgt[0] - hand[0]);
  return (
    <g transform={`translate(540 900) scale(${z}) translate(-540 -900)`}>
      <Hangar f={f} lights={[1, 1, 1]} />
      <g transform="translate(300 330) scale(0.62)"><Wheel f={f} lit={1} /></g>
      {/* the REPEAT flag still on the brake */}
      <Flag x={720} y={760} s={0.55} words={false} />
      {/* beam */}
      <g opacity={0.25 + 0.75 * up}>
        <path d={`M ${hand[0] + Math.cos(ang) * 40} ${hand[1] + Math.sin(ang) * 40} L ${tgt[0] + 60} ${tgt[1] - 70} L ${tgt[0] + 60} ${tgt[1] + 70} Z`} fill="#fff6c8" opacity={0.28} />
        <circle cx={tgt[0]} cy={tgt[1]} r={70} fill="#fff6c8" opacity={0.35} filter="url(#c3glow)" />
      </g>
      <Mechanic x={mx} y={my} s={s} light={hand} sheet={[mx - 165 * s, my - 120 * s]} />
      {/* the flashlight in her glove */}
      <g transform={`translate(${hand[0]} ${hand[1]}) rotate(${(ang * 180) / Math.PI})`}>
        <rect x={-6} y={-13} width={70} height={26} rx={8} fill="#2a2f35" />
        <rect x={58} y={-17} width={16} height={34} rx={4} fill="#d7dde2" />
      </g>
    </g>
  );
};

// s9: over her shoulder on the sheet: her pen runs down to the flag, then ticks REVIEWED on "review"
const S9: React.FC<Ctx> = ({f, film, from, end}) => {
  const src = at(film, 'l4', 'airline');
  const rv2 = at(film, 'l4', 'review', 2);
  const t = f / FPS;
  const tick = f >= rv2 ? E((f - rv2) / sec(0.3)) : 0;
  // pen path: rests by the flag, then moves to REVIEWED and ticks
  const u = E(pr(f, rv2 - sec(0.5), 0.45));
  const tipX = lerp(SX0 + 560, SX0 + 480, u) + (f >= rv2 ? lerp(0, 140, tick) : 0);
  const tipY = 50 + lerp(ROW(0) + 60, ROW(1), u) + (f >= rv2 ? (tick < 0.35 ? tick / 0.35 * 40 : 40 - (tick - 0.35) / 0.65 * 84) : 0);
  const sway = Math.sin(t * 1.4) * 3;
  return (
    <g>
      <Hangar f={f} lights={[1, 1, 1]} />
      <g style={{filter: 'blur(5px)'}} transform="translate(560 90) scale(0.9)"><Wheel f={f} lit={1} /></g>
      <g transform="translate(0 50)"><Sheet flag={1} tick={tick} stamp={0} blink={0.5 + 0.5 * Math.sin(t * 6)} /></g>
      {/* her shoulder and head at the lower left, BELOW the sheet, so her head never covers FINAL SAY;
          the arm runs from her right shoulder to the pen and passes right of the FINAL SAY words */}
      <g transform={`translate(30 ${270 + sway})`}>
        <path d="M -60 1700 L -40 1120 Q 40 1040 170 1050 Q 250 1060 280 1140 L 330 1700 Z" fill={HIVIS} />
        <rect x={-40} y={1180} width={330} height={20} fill={STRIPE} />
        <ellipse cx={90} cy={990} rx={84} ry={96} fill={SKIN} />
        <path d="M 4 980 Q 10 880 100 880 Q 180 884 180 970 Z" fill="#22344a" />
        <path d="M 4 990 Q -8 1050 30 1080" fill="#3a2a20" />
      </g>
      <Arm sx={340} sy={1350 + sway} hx={tipX - 30} hy={tipY + 60} l1={340} l2={320} bend={1} w={60} gs={1.7} />
      {/* pen in the glove, tip at (tipX, tipY) */}
      <line x1={tipX} y1={tipY} x2={tipX - 44} y2={tipY + 86} stroke="#1f5fbf" strokeWidth={14} strokeLinecap="round" />
      <Label x={540} y={372} text="THE AIRLINE'S REVIEW" a={E(pr(f, src, 0.3))} />
      <Label x={540} y={446} text="DECEMBER 29TH" a={E(pr(f, src + sec(0.12), 0.3))} fill="#ffd27a" />
    </g>
  );
};

// s10: insert on the FINAL SAY box, her arm brings the stamp down on "final"
const S10: React.FC<Ctx> = ({f, film, from, end}) => {
  const fi = at(film, 'l5', 'final');
  const t = f / FPS;
  const down = f < fi ? E(pr(f, fi - sec(0.35), 0.35)) : 0;
  const lift = f >= fi ? E(pr(f, fi + sec(0.2), 0.8)) : 0; // slower than round 2, so the lift never skips a whole stamp width in a frame
  const stamp = f >= fi ? 1 : 0;
  // framed lower and a little wider than round 2, so the sheet's top edge sits below the ILLUSTRATION chip
  const z = 1.15;
  const mx = 530 + 162, my = ROW(2); // the stamp mark's centre on the sheet
  const cx = 540 + (mx - 530) * z, cy = 1030;
  // the stamp waits low at the right, comes down on "final", then lifts away to the right
  const bx = f < fi ? lerp(930, cx, down) : lerp(cx, 1250, lift);
  const by = f < fi ? lerp(700, cy + 20, down) : lerp(cy + 20, 560, lift);
  return (
    <g>
      <g transform={`translate(540 ${cy}) scale(${z}) translate(-530 ${-my})`}>
        <Hangar f={f} lights={[1, 1, 1]} />
        <Sheet flag={1} tick={1} stamp={stamp ? Math.min(1, (f - fi) / sec(0.1) + 0.001) : 0} blink={0.5 + 0.5 * Math.sin(t * 6)} />
      </g>
      {/* her arm, from her shoulder at the right edge, to the stamp handle */}
      <g>
        <Arm sx={1180} sy={1060} hx={bx + 10} hy={by - 190} l1={300} l2={280} bend={1} w={110} gs={2.4} grip />
        <rect x={bx - 22} y={by - 190} width={44} height={120} rx={14} fill="#6b4a2c" />
        <ellipse cx={bx} cy={by - 196} rx={38} ry={22} fill="#7e5836" />
        <rect x={bx - 190} y={by - 80} width={380} height={60} rx={12} fill="#4a3321" />
        <rect x={bx - 196} y={by - 26} width={392} height={26} rx={6} fill={RED} />
      </g>
    </g>
  );
};

// ------------------------------------------------------------------ dispatch

const V3Crew: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const c: Ctx = {f: frame, film, from: shot.from, end: shot.from + shot.dur};
  let body: React.ReactNode = null;
  if (id === 's1') body = <S1 {...c} />;
  else if (id === 's2') body = <S2 {...c} />;
  else if (id === 's3') body = <S3 {...c} />;
  else if (id === 's4') body = <S4 {...c} />;
  else if (id === 's5') body = <S5 {...c} />;
  else if (id === 's6') body = <S6 {...c} />;
  else if (id === 's7') body = <S7 {...c} />;
  else if (id === 's8') body = <S8 {...c} />;
  else if (id === 's9') body = <S9 {...c} />;
  else if (id === 's10') body = <S10 {...c} />;
  else if (id === 's11') body = <S11 {...c} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <rect x={0} y={0} width={W} height={H} fill="#0b1016" />
      {body}
    </svg>
  );
};
export default V3Crew;

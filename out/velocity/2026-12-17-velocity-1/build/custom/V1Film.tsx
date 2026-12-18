import React from 'react';
import {FPS, H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akHeight, akProject} from '../../lib/akgeo';
import {V1T} from './V1Times';

// 2026-12-17-velocity-1: Alaska's governor on data center rules, as the Juneau Independent reported.
// Every fact on screen is in claims.json (C04 C05 C07 C09 C10 C12). Juneau is plotted from the
// gazetteer (USGS GNIS 1404263, 58.3019444 N, 134.4197222 W) through akProject.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SKY0 = '#0a1322';
const SKY1 = '#1b2c48';
const SNOW = '#eef3f8';
const GOLD = '#f2c14e';
const WARM = '#ffd27f';
const RED = '#d0412f';
const TEAL = '#45c4b0';
const ORANGE = '#f08a3c';
const PAPER = '#f5efe1';
const INK = '#1b2433';
const COAT = '#26354f';
const SKIN = '#b98463';
const HAIR = '#2a211c';
const WOOD = '#6e4a31';
const WOOD2 = '#55371f';
const SANS = 'Inter, "DejaVu Sans", Arial, sans-serif';
const HAND = '"DejaVu Sans", Arial, sans-serif';

const c01 = (x: number) => Math.max(0, Math.min(1, x));
const outCubic = (x: number) => 1 - Math.pow(1 - c01(x), 3);
const inOut = (x: number) => {
  const k = c01(x);
  return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
};
const outBack = (x: number) => {
  const k = c01(x);
  const s = 1.70158;
  return 1 + (s + 1) * Math.pow(k - 1, 3) + s * Math.pow(k - 1, 2);
};
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

// --------------------------------------------------------------- shared pieces
const Sky: React.FC = () => (
  <>
    <defs>
      <linearGradient id="v1sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={SKY0} />
        <stop offset="0.6" stopColor={SKY1} />
        <stop offset="1" stopColor="#2c3f5e" />
      </linearGradient>
      <radialGradient id="v1glow" cx="0.5" cy="0.5" r="0.5">
        <stop offset="0" stopColor={WARM} stopOpacity="0.55" />
        <stop offset="1" stopColor={WARM} stopOpacity="0" />
      </radialGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill="url(#v1sky)" />
  </>
);

// Falling snow: big soft flakes so the frame is alive in every scene.
const Snow: React.FC<{f: number; n?: number; o?: number; seed?: number}> = ({f, n = 120, o = 1, seed = 1}) => {
  const t = f / FPS;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < n; i++) {
    const a = rnd(i * 3 + seed);
    const b = rnd(i * 7 + seed * 11);
    const c = rnd(i * 13 + seed * 5);
    const r = 3 + c * 7;
    const sp = 70 + r * 22;
    const y = ((b * (H + 60) + sp * t) % (H + 60)) - 30;
    const x = a * W + Math.sin(t * (0.6 + c) + i) * (12 + r * 3);
    out.push(<circle key={i} cx={x} cy={y} r={r} fill={SNOW} opacity={(0.35 + c * 0.55) * o} />);
  }
  return <g>{out}</g>;
};

// Every on-screen word is at least 50 px and sits inside x 120 to 900, y 240 to 1248 (T4, T5).
const Chip: React.FC<{x: number; y: number; text: string; k: number; fill?: string; color?: string; size?: number; anchor?: 'start' | 'middle' | 'end'}> = ({
  x, y, text, k, fill = PAPER, color = INK, size = 50, anchor = 'middle',
}) => {
  if (k <= 0) return null;
  const rows = text.split('\n');
  const longest = Math.max(...rows.map((r) => r.length));
  const w = longest * size * 0.68 + 40;
  const lh = size * 1.12;
  const h = lh * rows.length + 22;
  const x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
  const s = outBack(k);
  return (
    <g transform={`translate(${x0 + w / 2} ${y + h / 2}) scale(${s}) translate(${-w / 2} ${-h / 2})`} opacity={c01(k * 3)}>
      <rect x={3} y={6} width={w} height={h} rx={12} fill="#000" opacity={0.3} />
      <rect x={0} y={0} width={w} height={h} rx={12} fill={fill} />
      {rows.map((r, i) => (
        <text key={i} x={w / 2} y={11 + lh * i + lh / 2 + size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={size} fill={color}>
          {r}
        </text>
      ))}
    </g>
  );
};

// The tag and the source, top left inside the safe area, over the snow and every scene.
const Slug: React.FC = () => (
  <g>
    <rect x={120} y={246} width={436} height={66} rx={10} fill="#0b1322" opacity={0.86} />
    <text x={138} y={297} fontFamily={SANS} fontWeight={800} fontSize={50} fill={GOLD} letterSpacing={1}>ILLUSTRATION</text>
    <rect x={120} y={320} width={776} height={66} rx={10} fill="#0b1322" opacity={0.86} />
    <text x={138} y={371} fontFamily={SANS} fontWeight={800} fontSize={50} fill={PAPER}>VIA JUNEAU INDEPENDENT</text>
  </g>
);

// A drawn hand: palm, four fingers and a thumb, pointing along +x.
const Hand: React.FC<{x: number; y: number; rot?: number; s?: number; cuff?: string}> = ({x, y, rot = 0, s = 1, cuff = '#f3f1ea'}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-34} y={-17} width={16} height={34} rx={5} fill={cuff} />
    <ellipse cx={0} cy={0} rx={24} ry={18} fill={SKIN} stroke="#8a5a40" strokeWidth={2} />
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={12} y={-15 + i * 8} width={i === 0 || i === 3 ? 20 : 25} height={7.5} rx={3.7} fill={SKIN} stroke="#8a5a40" strokeWidth={1.5} />
    ))}
    <rect x={-2} y={-30} width={9} height={22} rx={4.5} fill={SKIN} stroke="#8a5a40" strokeWidth={1.5} transform="rotate(-40 2 -10)" />
  </g>
);

// A flat, faceless figure: coat, shirt, tie, head with hair. Arms by angle (degrees, 0 = down).
type Arm = [number, number];
const Person: React.FC<{x: number; y: number; s?: number; coat?: string; tie?: string; hair?: string; l?: Arm; r?: Arm; head?: number; hat?: string; hood?: boolean; vest?: boolean; prop?: React.ReactNode}> = ({
  x, y, s = 1, coat = COAT, tie = RED, hair = HAIR, l = [8, 10], r = [-8, -10], head = 0, hat, hood, vest, prop,
}) => {
  const arm = (side: number, a: Arm) => {
    const sx = side * 92;
    const sy = -400;
    const a1 = ((side * a[0]) * Math.PI) / 180;
    const ex = sx + Math.sin(a1) * 130;
    const ey = sy + Math.cos(a1) * 130;
    const a2 = ((side * (a[0] + a[1])) * Math.PI) / 180;
    const hx = ex + Math.sin(a2) * 120;
    const hy = ey + Math.cos(a2) * 120;
    return (
      <g>
        <path d={`M${sx} ${sy} L${ex} ${ey} L${hx} ${hy}`} stroke={coat} strokeWidth={50} strokeLinecap="round" strokeLinejoin="round" fill="none" />
        <Hand x={hx} y={hy} rot={(Math.atan2(Math.cos(a2), Math.sin(a2)) * 180) / Math.PI} s={1.05} cuff={coat} />
      </g>
    );
  };
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <rect x={-70} y={-140} width={58} height={140} rx={20} fill="#151d2b" />
      <rect x={12} y={-140} width={58} height={140} rx={20} fill="#151d2b" />
      <path d="M-110 -150 Q-118 -420 -70 -440 L70 -440 Q118 -420 110 -150 Z" fill={coat} />
      {!hood && !vest && <path d="M-34 -440 L0 -330 L34 -440 Z" fill="#f3f1ea" />}
      {!hood && !vest && <path d="M-9 -425 L9 -425 L14 -330 L0 -300 L-14 -330 Z" fill={tie} />}
      {vest && <path d="M-80 -420 L80 -420 L86 -170 L-86 -170 Z" fill={ORANGE} />}
      {vest && <rect x={-86} y={-280} width={172} height={18} fill="#e9eef2" />}
      {arm(-1, l)}
      {arm(1, r)}
      <g transform={`rotate(${head} 0 -470)`}>
        <rect x={-22} y={-470} width={44} height={40} fill={SKIN} />
        {hood && <circle cx={0} cy={-505} r={78} fill="#e9dcc6" />}
        {hood && <circle cx={0} cy={-505} r={66} fill={coat} />}
        <ellipse cx={0} cy={-505} rx={50} ry={56} fill={SKIN} />
        {!hat && !hood && <path d="M-52 -505 Q-54 -575 0 -572 Q54 -575 52 -505 Q40 -540 0 -540 Q-40 -540 -52 -505 Z" fill={hair} />}
        {hat && <path d="M-64 -520 Q-60 -590 0 -592 Q60 -590 64 -520 Z" fill={hat} />}
        {hat && <rect x={-78} y={-526} width={156} height={14} rx={7} fill={hat} />}
      </g>
      {prop}
    </g>
  );
};

const Lectern: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-170 -300 L170 -300 L140 0 L-140 0 Z" fill={WOOD} />
    <rect x={-190} y={-320} width={380} height={34} rx={8} fill={WOOD2} />
    <path d="M-120 -250 L120 -250 L104 -40 L-104 -40 Z" fill="none" stroke={GOLD} strokeWidth={4} opacity={0.6} />
  </g>
);

// The Governor's House in Juneau: white, columned portico, warm windows, holiday wreaths.
const House: React.FC<{f: number}> = ({f}) => {
  const cols = [];
  for (let i = 0; i < 6; i++) cols.push(<rect key={i} x={150 + i * 150} y={420} width={40} height={470} fill="#f4f1ea" />);
  const wins = [];
  for (let row = 0; row < 2; row++)
    for (let i = 0; i < 5; i++) {
      const wx = 205 + i * 150;
      const wy = 470 + row * 210;
      const flick = 0.85 + 0.15 * Math.sin(f / 9 + i * 2 + row);
      wins.push(
        <g key={`${row}-${i}`}>
          <rect x={wx} y={wy} width={80} height={130} fill={WARM} opacity={flick} />
          <rect x={wx} y={wy} width={80} height={130} fill="none" stroke="#d9d4c8" strokeWidth={6} />
          <line x1={wx + 40} y1={wy} x2={wx + 40} y2={wy + 130} stroke="#d9d4c8" strokeWidth={4} />
          {row === 1 && <circle cx={wx + 40} cy={wy + 60} r={26} fill="none" stroke="#2f6b45" strokeWidth={12} />}
          {row === 1 && <circle cx={wx + 40} cy={wy + 88} r={7} fill={RED} />}
        </g>,
      );
    }
  return (
    <g>
      <rect x={80} y={380} width={920} height={520} fill="#e6e2d8" />
      <path d="M60 390 L540 250 L1020 390 Z" fill="#cfc9bb" />
      <rect x={60} y={380} width={960} height={26} fill="#f4f1ea" />
      {wins}
      {cols}
      <rect x={80} y={880} width={920} height={30} fill="#d8d3c6" />
    </g>
  );
};

const Mic: React.FC<{side: number; k: number}> = ({side, k}) => {
  // boom from the frame edge to the lectern top
  const x0 = side < 0 ? -40 : W + 40;
  const y0 = side < 0 ? 760 : 700;
  const tx = side < 0 ? 470 : 610;
  const ty = 690;
  const ang = (1 - outBack(k)) * 26 * side;
  const ex = lerp(x0, tx, 1);
  return (
    <g transform={`rotate(${ang} ${x0} ${y0})`}>
      <line x1={x0} y1={y0} x2={ex} y2={ty} stroke="#9aa6b8" strokeWidth={10} strokeLinecap="round" />
      <rect x={ex - 30} y={ty - 30} width={60} height={46} rx={20} fill="#3a4152" />
      <rect x={ex - 30} y={ty - 6} width={60} height={20} fill={side < 0 ? TEAL : GOLD} />
    </g>
  );
};

// The page's heading is three stacked words at 62 px on the page, so it reads at 50 px or more on
// screen only when the page is drawn at scale 0.8 or larger; smaller pages carry no words.
const HEAD = ['DATA', 'CENTER', 'RULES'];
const Page: React.FC<{x: number; y: number; s?: number; rot?: number; title?: string; titleK?: number; tbd?: number; glow?: number}> = ({
  x, y, s = 1, rot = 0, title = '', titleK = 1, tbd = 0, glow = 0,
}) => {
  const show = title !== '' && s >= 0.79;
  let left = Math.round(15 * c01(titleK));
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      {glow > 0 && <rect x={-200} y={-260} width={400} height={520} rx={30} fill={GOLD} opacity={0.35 * glow} />}
      <rect x={-166} y={-216} width={340} height={440} fill="#000" opacity={0.28} />
      <rect x={-170} y={-220} width={340} height={440} fill={PAPER} />
      {show &&
        HEAD.map((w, i) => {
          const n = Math.max(0, Math.min(w.length, left));
          left -= w.length;
          return (
            <text key={i} x={0} y={-140 + i * 64} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={62} fill={INK}>
              {w.slice(0, n)}
            </text>
          );
        })}
      {[0, 1, 2, 3, 4].map((i) => (
        <rect key={i} x={-130} y={(show ? 40 : -150) + i * (show ? 34 : 60)} width={i % 3 === 2 ? 170 : 260} height={10} rx={5} fill="#d9d1bf" />
      ))}
      {tbd > 0 && (
        <g transform={`translate(0 110) rotate(-9) scale(${lerp(1.6, 1, outCubic(tbd))})`} opacity={c01(tbd * 4)}>
          <rect x={-130} y={-62} width={260} height={124} rx={10} fill="none" stroke={RED} strokeWidth={10} />
          <text x={0} y={36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={104} fill={RED} letterSpacing={6}>
            TBD
          </text>
        </g>
      )}
    </g>
  );
};

const Bubble: React.FC<{x: number; y: number; k: number; color: string; flip?: boolean; s?: number}> = ({x, y, k, color, flip, s = 1}) => {
  if (k <= 0) return null;
  const sc = outBack(k) * s;
  return (
    <g transform={`translate(${x} ${y}) scale(${flip ? -sc : sc} ${sc})`} opacity={c01(k * 3)}>
      <path d="M-90 -60 Q-90 -100 -50 -100 L90 -100 Q130 -100 130 -60 L130 0 Q130 40 90 40 L-30 40 L-80 80 L-60 40 Q-90 40 -90 0 Z" fill={color} />
      <path d="M-56 -46 Q-36 -66 -16 -46 T24 -46 T64 -46 T100 -46" stroke="#fff" strokeWidth={9} fill="none" strokeLinecap="round" />
      <path d="M-56 -8 Q-36 -28 -16 -8 T24 -8 T64 -8" stroke="#fff" strokeWidth={9} fill="none" strokeLinecap="round" />
    </g>
  );
};

// The press seen from behind: a TV camera on a tripod and reporters holding up recorders.
const Press: React.FC<{f: number}> = ({f}) => {
  const ppl = [
    {x: 150, c: '#2b2f3a', h: '#3b2b22'},
    {x: 420, c: '#3a3346', h: '#1f1a17'},
    {x: 700, c: '#283a3a', h: '#6b4a33'},
    {x: 950, c: '#342a2a', h: '#2a211c'},
  ];
  return (
    <g>
      {ppl.map((p, i) => {
        const bob = Math.sin(f / 11 + i * 1.7) * 6;
        return (
          <g key={i} transform={`translate(${p.x} ${1330 + bob})`}>
            <path d="M-150 260 Q-150 40 -60 20 L60 20 Q150 40 150 260 Z" fill={p.c} />
            <ellipse cx={0} cy={-40} rx={66} ry={74} fill={p.h} />
            {i % 2 === 1 && (
              <g transform={`translate(${i === 1 ? 90 : -90} -120) rotate(${i === 1 ? 14 : -14})`}>
                <rect x={-14} y={0} width={28} height={140} rx={12} fill={p.c} />
                <rect x={-22} y={-70} width={44} height={76} rx={10} fill="#11151c" />
                <circle cx={0} cy={-50} r={7} fill={RED} opacity={0.6 + 0.4 * Math.sin(f / 4)} />
              </g>
            )}
          </g>
        );
      })}
      <g transform="translate(560 1230)">
        <rect x={-110} y={-70} width={190} height={120} rx={14} fill="#1a1f29" />
        <rect x={80} y={-50} width={70} height={80} rx={10} fill="#11151c" />
        <circle cx={150} cy={-10} r={30} fill="#2d3646" />
        <line x1={-20} y1={50} x2={-90} y2={400} stroke="#1a1f29" strokeWidth={14} />
        <line x1={-20} y1={50} x2={50} y2={400} stroke="#1a1f29" strokeWidth={14} />
      </g>
    </g>
  );
};

// --------------------------------------------------------------- the podium (s1, s2, s10, s13)
// hold lifts the page off the lectern and up beside his head (screen right), so his face stays clear.
const Podium: React.FC<{f: number; mic: number; gov: {l: Arm; r: Arm; head: number}; hold?: number; glow?: number; zoom?: number; cx?: number; cy?: number; press?: boolean}> = ({
  f, mic, gov, hold = 0, glow = 0, zoom = 1, cx = 540, cy = 760, press = false,
}) => {
  const h = outCubic(hold);
  return (
    <g transform={`translate(${cx} ${cy}) scale(${zoom}) translate(${-540} ${-760})`}>
      <House f={f} />
      <ellipse cx={540} cy={640} rx={360} ry={260} fill="url(#v1glow)" />
      <rect x={0} y={900} width={W} height={H - 900} fill="#dfe6ee" />
      <rect x={0} y={900} width={W} height={18} fill="#c3cdd9" />
      <Person x={540} y={1060} s={0.82} l={gov.l} r={gov.r} head={gov.head} />
      {hold <= 0 && <Page x={540} y={800} s={0.34} rot={-4} />}
      <Lectern x={540} y={1100} s={0.9} />
      <Mic side={-1} k={mic} />
      <Mic side={1} k={mic} />
      {hold > 0 && (
        <>
          <Page x={lerp(540, 760, h)} y={lerp(800, 640, h)} s={lerp(0.34, 0.8, h)} rot={lerp(-4, 3, h)} title={h > 0.99 ? 'DATA CENTER RULES' : ''} glow={glow} />
          <Hand x={lerp(560, 676, h)} y={lerp(810, 808, h)} rot={-70} s={0.9} />
        </>
      )}
      {press && <Press f={f} />}
    </g>
  );
};

// --------------------------------------------------------------- Alaska map (s5, s11)
const MAPW = 920;
const MAPX = 80;
const MAPY = 360;
const NS_POLY = (() => {
  // the band north of 68.5 N, closed above the coast; clipped by the state outline
  const pts: string[] = [];
  for (let lon = -170; lon <= -140; lon += 1) {
    const [x, y] = akProject(lon, 68.5, {x: MAPX, y: MAPY, w: MAPW});
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }
  for (let lon = -140; lon >= -170; lon -= 1) {
    const [x, y] = akProject(lon, 73, {x: MAPX, y: MAPY, w: MAPW});
    pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
  }
  return pts.join(' ');
})();
const JNU = akProject(-134.4197222, 58.3019444, {x: MAPX, y: MAPY, w: MAPW});

// The sea behind the map, with the real graticule (every 5 degrees of latitude, 10 of longitude)
// projected through akProject, so the frame below the coast is chart, not empty ground.
const GRAT = (() => {
  const o = {x: MAPX, y: MAPY, w: MAPW};
  const ls: string[] = [];
  for (let lat = 35; lat <= 80; lat += 5) {
    const pts: string[] = [];
    for (let lon = -200; lon <= -110; lon += 2) {
      const [x, y] = akProject(lon, lat, o);
      pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
    }
    ls.push(pts.join(' '));
  }
  for (let lon = -200; lon <= -110; lon += 10) {
    const pts: string[] = [];
    for (let lat = 30; lat <= 80; lat += 2) {
      const [x, y] = akProject(lon, lat, o);
      pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
    }
    ls.push(pts.join(' '));
  }
  return ls;
})();
const Sea: React.FC = () => (
  <g>
    <rect x={-100} y={-600} width={W + 200} height={H + 1200} fill="#10243d" />
    {GRAT.map((pts, i) => (
      <polyline key={i} points={pts} fill="none" stroke="#2c4a70" strokeWidth={3} opacity={0.8} />
    ))}
  </g>
);

const AkMap: React.FC<{draw?: number; fill?: number; grid?: number; frameK?: number; ns?: number; line?: number; pin?: number}> = ({
  draw = 1, fill = 1, grid = 0, frameK = 0, ns = 0, line = 0, pin = 0,
}) => {
  const sc = MAPW / 1000;
  const mh = akHeight(MAPW);
  const gl: React.ReactNode[] = [];
  const nLines = 14;
  for (let i = 0; i < nLines; i++) {
    const k = c01(grid * nLines - (nLines - 1 - i) * 0.6);
    const y = MAPY + mh - (i + 0.5) * (mh / nLines);
    gl.push(<rect key={i} x={MAPX} y={y - 3} width={MAPW * outCubic(k)} height={6} fill={GOLD} opacity={0.75} />);
  }
  const [nx, ny] = akProject(-151, 70.0, {x: MAPX, y: MAPY, w: MAPW});
  const lk = outCubic(line);
  return (
    <g>
      <defs>
        <clipPath id="v1ak">
          <path d={AK_GEO_PATH} transform={`translate(${MAPX} ${MAPY}) scale(${sc})`} />
        </clipPath>
      </defs>
      <path d={AK_GEO_PATH} transform={`translate(${MAPX} ${MAPY}) scale(${sc})`} fill="#3d5a82" opacity={fill} />
      <path d={AK_GEO_PATH} transform={`translate(${MAPX} ${MAPY}) scale(${sc})`} fill="none" stroke={SNOW} strokeWidth={2.2 / sc}
        pathLength={1} strokeDasharray={`${draw} 1`} />
      <g clipPath="url(#v1ak)">{gl}</g>
      {ns > 0 && <polygon points={NS_POLY} fill={GOLD} opacity={0.55 * outCubic(ns)} clipPath="url(#v1ak)" />}
      {frameK > 0 && (
        <rect x={MAPX - 20} y={MAPY - 20} width={MAPW + 40} height={mh + 40} rx={18} fill="none" stroke={GOLD} strokeWidth={8}
          strokeDasharray="28 18" opacity={outCubic(frameK)} />
      )}
      {line > 0 && (
        <>
          <clipPath id="v1ln">
            <circle cx={JNU[0]} cy={JNU[1]} r={lk * 1300} />
          </clipPath>
          <path d={`M${JNU[0]} ${JNU[1]} Q${(JNU[0] + nx) / 2 + 60} ${(JNU[1] + ny) / 2 + 40} ${nx} ${ny}`} fill="none" stroke={SNOW}
            strokeWidth={8} strokeDasharray="22 16" strokeLinecap="round" clipPath="url(#v1ln)" />
        </>
      )}
      {pin > 0 && (
        <g transform={`translate(${JNU[0]} ${JNU[1]}) scale(${outBack(pin)})`}>
          <circle r={16} fill={RED} stroke="#fff" strokeWidth={5} />
        </g>
      )}
      {pin > 0 && (
        <text x={JNU[0] - 30} y={JNU[1] + 66} textAnchor="end" fontFamily={SANS} fontWeight={800} fontSize={50} fill={SNOW} opacity={c01(pin * 2)}
          stroke={SKY0} strokeWidth={10} strokeLinejoin="round" paintOrder="stroke">
          JUNEAU
        </text>
      )}
    </g>
  );
};

// --------------------------------------------------------------- the component
// A seated figure in profile facing +x (dir -1 mirrors it): chair, legs, torso with a whole tie,
// head with ear, eye and nose, and the near arm ending in a drawn hand. reach 0 rests the hand on
// the table, 1 lifts it in a talking gesture.
const CHAIR = '#2b1d14';
const Seated: React.FC<{x: number; y: number; s: number; dir: 1 | -1; coat: string; rim: string; tie: string; hair: string; trouser: string; reach?: number; nod?: number}> = ({
  x, y, s, dir, coat, rim, tie, hair, trouser, reach = 0, nod = 0,
}) => {
  const ex = 52;
  const ey = -150;
  const hx = lerp(158, 150, reach);
  const hy = lerp(-176, -262, reach);
  return (
    <g transform={`translate(${x} ${y}) scale(${dir * s} ${s})`}>
      {/* chair: back post, back rest, seat, legs */}
      <rect x={-104} y={-330} width={24} height={334} rx={8} fill={CHAIR} />
      <rect x={-112} y={-330} width={40} height={170} rx={14} fill="#4a3224" />
      <rect x={-80} y={-6} width={22} height={250} rx={6} fill={CHAIR} />
      <rect x={60} y={-6} width={22} height={250} rx={6} fill={CHAIR} />
      <rect x={-96} y={-14} width={190} height={26} rx={8} fill="#4a3224" />
      {/* legs */}
      <path d="M-56 -60 L122 -52 Q146 -50 146 -24 L144 6 L-56 6 Z" fill={trouser} />
      <rect x={104} y={-30} width={44} height={262} rx={18} fill={trouser} />
      <path d="M100 222 L182 222 Q198 236 184 248 L100 248 Z" fill="#14181f" />
      {/* torso, leaning a little toward the table */}
      <path d="M-66 0 Q-80 -160 -50 -300 Q-22 -336 32 -332 Q76 -324 80 -284 L70 -150 Q64 -50 52 0 Z" fill={coat} stroke={rim} strokeWidth={5} />
      <path d="M48 -326 L78 -300 L70 -210 L54 -246 Z" fill="#f3f1ea" />
      <path d="M66 -306 L76 -300 L74 -176 L66 -160 L59 -176 Z" fill={tie} />
      {/* neck and head */}
      <rect x={6} y={-370} width={38} height={50} fill={SKIN} />
      <g transform={`rotate(${nod} 26 -350)`}>
        <ellipse cx={30} cy={-418} rx={54} ry={62} fill={SKIN} />
        <path d="M80 -428 Q100 -410 82 -398 Z" fill={SKIN} />
        <path d="M-26 -404 Q-34 -486 30 -482 Q84 -484 86 -440 Q64 -458 30 -456 Q4 -454 -2 -404 Q-10 -382 -26 -386 Z" fill={hair} />
        <ellipse cx={12} cy={-412} rx={11} ry={16} fill="#a06e52" />
        <circle cx={64} cy={-428} r={5.5} fill={INK} />
        <path d="M54 -442 Q64 -447 74 -442" stroke={hair} strokeWidth={4} fill="none" strokeLinecap="round" />
      </g>
      {/* near arm: upper arm, forearm, drawn hand */}
      <path d={`M24 -292 L${ex} ${ey} L${hx - 26} ${hy}`} stroke={coat} strokeWidth={46} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <path d={`M24 -292 L${ex} ${ey} L${hx - 26} ${hy}`} stroke={rim} strokeWidth={3} fill="none" opacity={0.6} />
      <Hand x={hx} y={hy} rot={lerp(4, -32, reach)} s={1.05} />
    </g>
  );
};

const V1Film: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  // word starts from the room's locked (whisper) timing, the same times the plan was validated on
  const at = (line: string, word: string, off = 0) => {
    const k = `${line}|${word.toLowerCase().replace(/[^a-z0-9']/g, '')}`;
    const v = V1T[k];
    return v && v.length ? (v[0] + off) * FPS : shot.from;
  };
  const after = (fr: number, s: number) => c01((f - fr) / (s * FPS));
  const ramp = (fr: number, s: number) => outCubic(after(fr, s));
  const local = (f - shot.from) / Math.max(1, shot.dur);
  const id = shot.shot_id;
  const pinArt = (film as any).kit && (film as any).kit.pin_art === true; // wordless hero for the Pinterest pin
  let body: React.ReactNode = null; // the scene, under the snow
  let over: React.ReactNode = null; // labels and foreground, over the snow
  let snow = 1;

  if (id === 's1') {
    const mic = after(at('l1', '15th', 0.08) - 10, 0.33);
    body = <Podium f={f} mic={lerp(0.55, 1, mic)} gov={{l: [10, 12], r: [-10, -12], head: lerp(-6, 0, local)}} zoom={lerp(1, 1.04, local)} press />;
    over = <Chip x={540} y={960} text={"GOVERNOR'S HOUSE\nJUNEAU"} k={pinArt ? 0 : after(at('l1', '15th'), 0.3)} />;
  } else if (id === 's2') {
    const catchL = after(at('l1', 'fielded', 0.1) - 6, 0.25);
    const card1 = after(at('l1', 'data', 0.08) - 9, 0.3);
    const card2 = after(at('l1', 'AI') - 7, 0.25);
    const gov = {l: [lerp(10, 120, outBack(catchL)), lerp(12, 30, catchL)] as Arm, r: [lerp(-10, 120, outBack(card2)), lerp(-12, 30, card2)] as Arm, head: lerp(0, -10, card1) + lerp(0, 18, card2)};
    const z = lerp(1.85, 1.95, local);
    body = <Podium f={f} mic={1} gov={gov} zoom={z} cx={540} cy={1150} />;
    over = (
      <>
        <g transform={`translate(${lerp(-420, 360, outCubic(card1))} ${lerp(420, 700, outCubic(card1))}) rotate(${lerp(-30, -6, card1)})`}>
          <rect x={-230} y={-70} width={460} height={140} rx={14} fill={PAPER} />
          <text x={0} y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={54} fill={INK}>DATA CENTERS?</text>
        </g>
        <g transform={`translate(${lerp(W + 300, 765, outCubic(card2))} ${lerp(420, 700, outCubic(card2))}) rotate(${lerp(30, 6, card2)})`}>
          <rect x={-110} y={-70} width={220} height={140} rx={14} fill={GOLD} />
          <text x={0} y={22} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={64} fill={INK}>AI?</text>
        </g>
        <Chip x={540} y={420} text={"GOVERNOR'S HOUSE\nJUNEAU"} k={1 - after(shot.from + 18, 0.3)} />
      </>
    );
  } else if (id === 's3') {
    const write = ramp(shot.from, 0.9);
    const under = ramp(at('l1', 'reported', 0.05) - 5, 0.35);
    const badge = after(at('l1', 'Juneau') - 6, 0.3);
    const penX = 220 + 600 * (under > 0 ? under : write);
    const penY = under > 0 ? 770 : 630 + (write > 0.5 ? 124 : 0);
    body = (
      <g transform={`rotate(-4 540 760) translate(0 ${lerp(10, -10, local)})`}>
        <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#3b2a1e" />
        <rect x={160} y={430} width={720} height={860} rx={10} fill="#f7e88a" />
        <rect x={160} y={430} width={720} height={90} fill="#c2412f" />
        {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => (
          <line key={i} x1={160} y1={560 + i * 62} x2={880} y2={560 + i * 62} stroke="#8fb3d9" strokeWidth={3} />
        ))}
        <clipPath id="v1w1"><rect x={190} y={560} width={680 * c01(write * 2)} height={80} /></clipPath>
        <clipPath id="v1w2"><rect x={190} y={684} width={680 * c01(write * 2 - 1)} height={80} /></clipPath>
        <text x={200} y={618} fontFamily={HAND} fontStyle="italic" fontSize={52} fill="#1d3a75" clipPath="url(#v1w1)">Governor's House</text>
        <text x={200} y={742} fontFamily={HAND} fontStyle="italic" fontWeight={700} fontSize={52} fill="#1d3a75" clipPath="url(#v1w2)">Q: data centers, AI?</text>
        <rect x={200} y={762} width={560 * under} height={9} rx={4} fill="#1d3a75" />
        <g transform={`translate(${penX} ${penY}) rotate(35)`}>
          <rect x={-12} y={-230} width={24} height={230} rx={8} fill="#22324d" />
          <path d="M-12 0 L12 0 L0 34 Z" fill="#c9b27a" />
        </g>
        <g transform={`translate(520 ${lerp(1500, 960, outBack(badge))}) rotate(5)`}>
          <rect x={-300} y={-115} width={600} height={240} rx={18} fill={PAPER} stroke="#9aa6b8" strokeWidth={4} />
          <rect x={-300} y={-115} width={600} height={78} rx={18} fill={INK} />
          <text x={0} y={-58} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={50} fill={GOLD} letterSpacing={3}>TUESDAY</text>
          <text x={0} y={28} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} fill={INK}>PRESS</text>
          <text x={0} y={92} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} fill={INK}>CONFERENCE</text>
        </g>
      </g>
    );
    snow = 0;
  } else if (id === 's4') {
    const set = after(at('l2', 'interested', 0.03) - 12, 0.4);
    const typ = after(at('l2', 'interested', 0.1), 0.6);
    const handIn = outCubic(set);
    const out = after(at('l2', 'interested', 0.03) + 6, 0.5);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={WOOD2} />
        {[0, 1, 2, 3, 4, 5, 6].map((i) => (
          <path key={i} d={`M0 ${200 + i * 260} Q540 ${170 + i * 260 + 30 * Math.sin(i)} 1080 ${210 + i * 260}`} stroke={WOOD} strokeWidth={30} fill="none" opacity={0.5} />
        ))}
        <g transform="translate(900 1480)">
          <circle r={95} fill="#d9d3c6" />
          <circle r={74} fill="#3a2418" />
        </g>
        <rect x={150} y={1420} width={300} height={22} rx={10} fill="#22324d" transform="rotate(-18 300 1430)" />
        <Page x={lerp(560, 520, handIn)} y={lerp(1500, 740, handIn)} s={1.35} rot={lerp(14, -3, handIn)} title="DATA CENTER RULES" titleK={typ} />
        <g transform={`translate(${lerp(600, 560, handIn) + 200 * out} ${lerp(1720, 1020, handIn) + 900 * outCubic(out)})`}>
          <rect x={-70} y={0} width={140} height={700} fill={COAT} />
          <rect x={-74} y={-14} width={148} height={34} rx={6} fill="#f3f1ea" />
          <rect x={-60} y={-110} width={120} height={104} rx={34} fill={SKIN} />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-56 + i * 30} y={-150} width={24} height={60} rx={12} fill={SKIN} />)}
          <rect x={-92} y={-96} width={40} height={70} rx={18} fill={SKIN} transform="rotate(-30 -72 -60)" />
        </g>
      </g>
    );
    snow = 0;
  } else if (id === 's5') {
    const grid = after(at('l2', 'regulating') - 3, at('l2', 'development', 0.02) / FPS - at('l2', 'regulating') / FPS + 0.1);
    const fr = after(at('l2', 'Alaska') - 8, 0.4);
    const z = lerp(1, 1.04, local);
    body = (
      <g transform={`translate(540 800) scale(${z}) translate(-540 -800)`}>
        <g transform="translate(0 190)">
          <Sea />
          <AkMap draw={ramp(shot.from, 0.7)} fill={ramp(shot.from + 6, 0.6)} grid={grid} frameK={fr} />
        </g>
      </g>
    );
    over = (
      <>
        <Chip x={540} y={408} text="DATA CENTER RULES" k={1} />
        <Chip x={540} y={1040} text="STATEWIDE" k={after(at('l2', 'Alaska', 0.03) - 6, 0.35)} fill={GOLD} />
      </>
    );
    snow = 0.4;
  } else if (id === 's6') {
    const swingL = after(at('l3', 'Legislature', 0.07) - 9, 0.35);
    const swingR = after(at('l3', 'administration') + 6, 0.4);
    const back = after(at('l3', 'still') - 6, 0.5);
    const ang = lerp(lerp(0, -20, inOut(swingL)), 20, inOut(swingR)) * (1 - inOut(back)) + Math.sin(f / 7) * 2;
    const desks = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) desks.push(<rect key={`${r}${c}`} x={40 + c * 105 + r * 12} y={860 + r * 90} width={84} height={40} rx={6} fill={WOOD} />);
    body = (
      <g transform={`translate(${lerp(-20, 20, local)} 0)`}>
        <rect x={-100} y={0} width={W + 200} height={H} fill="#1c2638" />
        <rect x={-60} y={300} width={580} height={1000} fill="#5a2f28" />
        {[0, 1, 2, 3].map((i) => <rect key={i} x={60 + i * 120} y={340} width={36} height={420} fill="#ece6da" />)}
        <rect x={40} y={300} width={460} height={40} fill="#ece6da" />
        <rect x={150} y={770} width={240} height={70} fill={WOOD2} />
        {desks}
        <rect x={560} y={300} width={580} height={1000} fill="#22344f" />
        <rect x={640} y={820} width={360} height={60} rx={8} fill={WOOD} />
        <rect x={660} y={880} width={30} height={260} fill={WOOD2} />
        <rect x={950} y={880} width={30} height={260} fill={WOOD2} />
        <rect x={930} y={420} width={8} height={400} fill="#b9b2a2" />
        <rect x={938} y={430} width={110} height={74} fill="#1f3f8a" />
        {[[952, 488], [964, 480], [976, 482], [986, 488], [998, 478], [1012, 482], [1010, 492], [1036, 446]].map(([x, y], i) => (
          <circle key={i} cx={x} cy={y} r={i === 7 ? 7 : 4.5} fill={GOLD} />
        ))}
        <rect x={720} y={760} width={200} height={60} rx={6} fill="#3a4152" />
        <rect x={536} y={300} width={8} height={1000} fill={GOLD} opacity={0.5} />
        {/* the floor of both rooms, carpet and rail, up to the frame's bottom */}
        <rect x={-100} y={1290} width={W + 200} height={H - 1290} fill="#4a2424" />
        <rect x={-100} y={1290} width={W + 200} height={24} fill={WOOD} />
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <path key={i} d={`M${540 - 30 * i} 1314 L${540 - 260 * i} ${H}`} stroke="#5a2f2f" strokeWidth={6} />
        ))}
        {[1, 2, 3, 4, 5].map((i) => (
          <path key={`r${i}`} d={`M${540 + 30 * i} 1314 L${540 + 260 * i} ${H}`} stroke="#5a2f2f" strokeWidth={6} />
        ))}
        <rect x={150} y={1440} width={300} height={90} rx={10} fill={WOOD2} />
        <rect x={630} y={1440} width={300} height={90} rx={10} fill={WOOD2} />
        <g transform={`translate(540 230) rotate(${ang})`}>
          <line x1={0} y1={0} x2={0} y2={244} stroke="#9aa6b8" strokeWidth={5} />
          <Page x={0} y={420} s={0.8} title="DATA CENTER RULES" />
        </g>
        <Chip x={320} y={990} text={'HOUSE AND\nSENATE'} k={after(at('l3', 'or') + 1, 0.35)} />
        <Chip x={700} y={990} text={'EXECUTIVE\nBRANCH'} k={after(at('l3', 'administration', 0.03), 0.35)} />
      </g>
    );
    snow = 0;
  } else if (id === 's7') {
    const hit = at('l3', 'determined', 0.04);
    const down = c01((f - (hit - 9)) / 9);
    const up = c01((f - hit - 6) / 12);
    const stampY = f < hit ? lerp(-300, 935, Math.pow(down, 2)) + Math.sin(f / 4) * (1 - down) * 14 : lerp(935, -400, outCubic(up));
    const shake = f >= hit && f < hit + 5 ? (hit + 5 - f) * 3 : 0;
    body = (
      <g transform={`translate(${shake} 0)`}>
        <rect x={-40} y={0} width={W + 80} height={H} fill={WOOD2} />
        <Page x={540} y={800} s={1.9} rot={-2} title="DATA CENTER RULES" tbd={after(hit, 0.15)} />
        <g transform={`translate(540 ${stampY})`}>
          <rect x={-150} y={0} width={300} height={70} rx={10} fill="#7d2a1f" />
          <rect x={-40} y={-260} width={80} height={260} rx={20} fill={WOOD} />
          <ellipse cx={0} cy={-270} rx={90} ry={50} fill={WOOD2} />
        </g>
      </g>
    );
    snow = 0;
  } else if (id === 's8') {
    const open = after(at('l4', 'executive', 0.05) - 8, 0.45);
    body = (
      <g transform={`translate(540 700) scale(${lerp(1, 1.06, local)}) translate(-540 -700)`}>
        <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={WOOD2} />
        <Page x={300} y={760} s={1.0} rot={-6} title="DATA CENTER RULES" tbd={1} />
        <g transform="translate(510 480)">
          <rect x={0} y={0} width={380} height={540} rx={16} fill="#1f3f8a" opacity={0.35} stroke={GOLD} strokeWidth={8} strokeDasharray="30 20" />
          <g transform={`translate(0 0) skewY(${lerp(0, -12, open)}) scale(${lerp(1, 0.2, outCubic(open))} 1)`}>
            <rect x={0} y={0} width={380} height={540} rx={16} fill="#2a4f9e" stroke={GOLD} strokeWidth={8} strokeDasharray="30 20" />
            <text x={190} y={250} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={PAPER} opacity={1 - open}>EXECUTIVE</text>
            <text x={190} y={318} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={PAPER} opacity={1 - open}>ORDER</text>
          </g>
          <text x={200} y={340} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={220} fill={GOLD} opacity={c01(open * 2 - 0.6)}>?</text>
        </g>
      </g>
    );
    snow = 0;
  } else if (id === 's9') {
    // A conversation: the governor (slate suit, rim light) and a DNR official in profile, seated
    // across a table. The table holds only an empty dashed outline: no order is on it yet.
    const talk = after(at('l4', 'conversation', 0.08) - 8, 0.35);
    const reply = after(at('l4', 'Natural') - 4, 0.3);
    const plate = after(at('l4', 'Department') - 6, 0.35);
    const nod = Math.sin(c01((f - at('l4', 'Resources', 0.1) + 6) / 18) * Math.PI) * 8;
    const bob = Math.sin(f / 6) * 5;
    const TY = 872;
    body = (
      <g transform={`translate(540 860) scale(${lerp(1, 1.05, local)}) translate(-540 -860)`}>
        <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#6a5647" />
        <rect x={-100} y={760} width={W + 200} height={700} fill="#54402f" />
        <rect x={-100} y={748} width={W + 200} height={16} fill="#8a6f58" />
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <rect key={i} x={-40 + i * 200} y={800} width={160} height={600} rx={6} fill="none" stroke="#6a5240" strokeWidth={6} />
        ))}
        {/* window with Juneau's mountains, high and to the side, clear of the talk */}
        <rect x={860} y={420} width={180} height={260} fill="#9fbad6" stroke="#d9d4c8" strokeWidth={12} />
        <path d="M866 674 L920 560 L960 620 L1000 520 L1034 600 L1034 674 Z" fill="#e9eef4" />
        <rect x={-100} y={1440} width={W + 200} height={H} fill="#3b2a1e" />
        {[0, 1, 2, 3, 4, 5, 6].map((i) => (
          <line key={i} x1={-100} y1={1500 + i * 70} x2={W + 100} y2={1500 + i * 70} stroke="#2e2117" strokeWidth={4} />
        ))}
        <ellipse cx={540} cy={1520} rx={520} ry={150} fill="#7a3a30" />
        <ellipse cx={540} cy={1520} rx={470} ry={120} fill="none" stroke="#c9b27a" strokeWidth={6} opacity={0.6} />
        <ellipse cx={540} cy={1452} rx={260} ry={26} fill="#000" opacity={0.25} />
        {/* table */}
        <rect x={392} y={TY + 20} width={26} height={560} fill={WOOD2} />
        <rect x={662} y={TY + 20} width={26} height={560} fill={WOOD2} />
        <path d={`M360 ${TY - 26} L720 ${TY - 26} L740 ${TY} L340 ${TY} Z`} fill="#8a5f3e" />
        <rect x={340} y={TY} width={400} height={26} rx={4} fill={WOOD} />
        <path d={`M410 ${TY - 20} L500 ${TY - 20} L494 ${TY - 4} L400 ${TY - 4} Z`} fill="none" stroke={GOLD} strokeWidth={3} strokeDasharray="8 6" />
        <Seated x={220} y={1110} s={1.3} dir={1} coat="#5d7aa6" rim="#a9c3e6" tie={RED} hair={HAIR} trouser="#2f3e57" reach={talk * (1 - reply * 0.6)} />
        <Seated x={860} y={1110} s={1.3} dir={-1} coat="#3f5a46" rim="#8fb08f" tie="#c9b27a" hair="#6b5a4a" trouser="#2a3329" reach={reply} nod={nod} />
        <g transform={`translate(612 ${TY - 26}) scale(1 ${outBack(plate)})`}>
          <path d="M-82 0 L-64 -76 L64 -76 L82 0 Z" fill={GOLD} />
          <text x={0} y={-20} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill={INK}>DNR</text>
        </g>
      </g>
    );
    over = (
      <g transform={`translate(540 860) scale(${lerp(1, 1.05, local)}) translate(-540 -860)`}>
        <Bubble x={440} y={500 + bob} k={talk} color={TEAL} s={0.72} />
        <Bubble x={640} y={560 - bob} k={reply} color="#8fb08f" flip s={0.72} />
      </g>
    );
    snow = 0;
  } else if (id === 's10') {
    const pt = after(at('l5', 'pointed', 0.08) - 8, 0.3);
    const gov = {l: [10, 12] as Arm, r: [lerp(-10, 125, outBack(pt)), lerp(-12, -8, pt)] as Arm, head: lerp(0, 16, pt)};
    body = <Podium f={f} mic={1} gov={gov} zoom={lerp(1.45, 1.55, local)} cx={420} cy={950} />;
    over = (
      <g transform="translate(780 560)" opacity={c01(pt * 2)}>
        <circle r={70} fill="#0b1322" opacity={0.7} />
        <polygon points="0,-58 16,0 0,-10 -16,0" fill={GOLD} />
        <polygon points="0,58 16,0 0,10 -16,0" fill={PAPER} opacity={0.5} />
        <text x={0} y={-84} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={54} fill={GOLD} stroke={SKY0} strokeWidth={8} paintOrder="stroke">N</text>
      </g>
    );
  } else if (id === 's11') {
    // The pin and JUNEAU are on the map when the shot opens; only the tag lands, on "million".
    const tag = after(at('l5', 'million', 0.03) - 9, 0.4);
    const lineK = after(at('l5', 'data', 0) - 4, at('l5', 'North') / FPS - at('l5', 'data') / FPS + 0.1);
    const ns = after(at('l5', 'North') - 3, 0.4);
    const sway = Math.sin(f / 9) * 2 * (1 - c01(tag - 1));
    const z = lerp(1.0, 1.03, local);
    body = (
      <g transform={`translate(540 590) scale(${z}) translate(-540 -590)`}>
        <g transform="translate(0 230)">
          <Sea />
          <AkMap draw={1} fill={1} ns={ns} line={lineK} pin={1} />
        </g>
      </g>
    );
    over = (
      <>
        <g transform={`translate(510 ${lerp(-260, 394, outBack(tag))}) rotate(${-1 + sway})`}>
          <line x1={-200} y1={0} x2={-200} y2={-300} stroke="#9aa6b8" strokeWidth={4} />
          <rect x={-380} y={0} width={760} height={178} rx={18} fill={GOLD} />
          <circle cx={-200} cy={20} r={10} fill={SKY0} />
          <text x={0} y={102} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={94} fill={INK}>$500 MILLION</text>
          <text x={0} y={160} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={52} fill={INK} letterSpacing={3}>PROPOSED</text>
        </g>
        <Chip x={120} y={630} text={'SHADING\nILLUSTRATIVE'} k={ns} fill="#0b1322" color={SNOW} anchor="start" />
      </>
    );
    snow = 0.4;
  } else if (id === 's12') {
    const pub = after(at('l6', 'public', 0.05) - 8, 0.35);
    const ind = after(at('l6', 'industry', 0.05) - 8, 0.35);
    const lift = (k: number, i: number) => lerp(0, -40, outBack(c01(k * 1.4 - i * 0.15)));
    const parka = [RED, TEAL, GOLD];
    const tree = (x: number, y: number, s: number, k: number) => (
      <g key={k} transform={`translate(${x} ${y}) scale(${s})`}>
        <rect x={-14} y={-20} width={28} height={80} fill="#3b2a1e" />
        <path d="M0 -420 L120 -150 L60 -150 L160 40 L-160 40 L-60 -150 L-120 -150 Z" fill="#1f3b2e" />
        <path d="M0 -420 L50 -300 L-50 -300 Z M-60 -150 L60 -150 L80 -110 L-80 -110 Z" fill={SNOW} opacity={0.85} />
      </g>
    );
    body = (
      <g transform={`translate(${lerp(30, -30, local)} 0)`}>
        <path d="M-120 900 L180 640 L330 780 L520 560 L700 760 L860 620 L1200 860 L1200 900 Z" fill="#40597a" />
        <rect x={-120} y={900} width={W + 240} height={H - 900} fill="#dfe6ee" />
        {[0, 1, 2].map((i) => (
          <Person key={`p${i}`} x={90 + i * 140} y={1120 - (i % 2) * 30} s={0.5} coat={parka[i]} hood l={[10, 12]} r={[lerp(-10, -150, outBack(c01(pub * 1.4 - i * 0.15))), -20]} head={lift(pub, i) / 8} />
        ))}
        {[0, 1, 2].map((i) => (
          <Person key={`i${i}`} x={730 + i * 140} y={1120 - ((i + 1) % 2) * 30} s={0.5} coat="#3a4152" vest hat="#f4f1ea" l={[lerp(10, 150, outBack(c01(ind * 1.4 - i * 0.15))), 20]} r={[-10, -12]} head={-lift(ind, i) / 8} />
        ))}
        {/* foreground: drifts and spruce close to the lens fill the lower frame */}
        <path d={`M-120 1360 Q200 1300 520 1380 Q820 1450 1200 1360 L1200 ${H} L-120 ${H} Z`} fill="#c9d4e0" />
        <path d={`M-120 1560 Q300 1480 640 1580 Q900 1650 1200 1560 L1200 ${H} L-120 ${H} Z`} fill="#eef3f8" />
        {tree(40, 1720, 1.15, 1)}
        {tree(1040, 1760, 1.25, 2)}
        {tree(300, 1880, 0.8, 3)}
      </g>
    );
    over = (
      <>
        <Bubble x={250} y={550 + Math.sin(f / 6) * 8} k={pub} color={TEAL} />
        <Bubble x={800} y={540 - Math.sin(f / 6) * 8} k={ind} color={ORANGE} flip />
      </>
    );
  } else if (id === 's13') {
    // Payoff: the voices converge above his head, he lifts the page beside his face, JANUARY lands.
    const conv = after(at('l6', 'converge', 0.06) - 12, 0.4);
    const lift = after(at('l6', 'session', 0.06) - 8, 0.4);
    const jan = after(at('l6', 'January') - 6, 0.35);
    const b = outCubic(conv);
    const gov = {l: [10, 12] as Arm, r: [lerp(-10, -14.7, lift), lerp(-12, 125.7, lift)] as Arm, head: lerp(0, 5, lift)};
    body = <Podium f={f} mic={1} gov={gov} hold={lift} glow={b} press />;
    over = (
      <>
        {conv > 0 && (
          <>
            <Bubble x={lerp(-160, 495, b)} y={lerp(420, 480, b)} k={c01(conv * 2)} color={TEAL} s={lerp(1, 0.5, b)} />
            <Bubble x={lerp(W + 160, 600, b)} y={lerp(380, 455, b)} k={c01(conv * 2)} color={ORANGE} flip s={lerp(1, 0.5, b)} />
          </>
        )}
        {jan > 0 && (
          <g transform={`translate(290 420) rotate(${lerp(-90, 0, outBack(jan))})`} opacity={c01(jan * 3)}>
            <rect x={-150} y={-20} width={300} height={250} rx={14} fill={PAPER} />
            <rect x={-150} y={-20} width={300} height={74} rx={14} fill={RED} />
            <text x={0} y={36} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill="#fff">
              JANUARY
            </text>
            {[0, 1, 2, 3].map((r) =>
              [0, 1, 2, 3, 4, 5].map((c) => <rect key={`${r}${c}`} x={-126 + c * 42} y={78 + r * 36} width={30} height={24} rx={4} fill="#d9d1bf" />),
            )}
          </g>
        )}
      </>
    );
  }

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <Sky />
      {body}
      {snow > 0 && <Snow f={f} o={snow} />}
      {!pinArt && over}
      {!pinArt && <Slug />}
    </svg>
  );
};
export default V1Film;

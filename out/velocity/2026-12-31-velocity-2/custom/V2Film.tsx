import React from 'react';
import {EASE, H, W, clamp01, lerp, wordTime} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';

// 2026-12-31-velocity-2: a flood-threatened Kuskokwim city rebuilt as a browser game.
// One component draws every shot; each shot is keyed to the words it lands on.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const C = {
  night: '#0d1626', night2: '#16233a', tundra: '#3d4f3a', tundra2: '#52663f', moss: '#6b7f4a',
  water: '#58788e', flood: '#3f82b5', bank: '#a89a78', paper: '#f4efe4', ink: '#1d2430',
  roofA: '#c8553d', roofB: '#d9a441', roofC: '#8fa8b8', wall: '#e8dcc2', green: '#6fd08c', red: '#ef5a42',
  amber: '#f2b33d', cyan: '#5fd3e6', white: '#f5f2ea', soil: '#6b4f36', soil2: '#4e3a29', perma: '#7d99a8',
};

const rnd = (i: number, s = 1) => {
  const x = Math.sin(i * 127.1 + s * 311.7) * 43758.5453;
  return x - Math.floor(x);
};
const ez = (t: number, t0: number, d: number) => EASE.standard(clamp01((t - t0) / d));
const io = (t: number, t0: number, d: number) => EASE.inOut(clamp01((t - t0) / d));

// ---------------------------------------------------------------- the river city (overhead)
const RIVER: [number, number][] = [[-60, 110], [150, 120], [330, 205], [520, 315], [700, 385], [860, 495], [980, 640]];
const riverY = (x: number) => {
  for (let i = 0; i < RIVER.length - 1; i++) {
    const [x0, y0] = RIVER[i];
    const [x1, y1] = RIVER[i + 1];
    if (x >= x0 && x <= x1) return lerp(y0, y1, (x - x0) / (x1 - x0));
  }
  return 640;
};
const riverPath = (() => {
  let d = `M ${RIVER[0][0]} ${RIVER[0][1]}`;
  for (let i = 1; i < RIVER.length - 1; i++) {
    const [x, y] = RIVER[i];
    const [nx, ny] = RIVER[i + 1];
    d += ` Q ${x} ${y} ${(x + nx) / 2} ${(y + ny) / 2}`;
  }
  const l = RIVER[RIVER.length - 1];
  return d + ` L ${l[0]} ${l[1]}`;
})();
const HOUSES = (() => {
  const out: {x: number; y: number; r: number; c: string}[] = [];
  let k = 0;
  for (let r = 0; r < 7; r++) {
    for (let c = 0; c < 11; c++) {
      k++;
      const x = 70 + c * 76 + (r % 2) * 24 + rnd(k) * 14;
      const y = 300 + r * 64 + rnd(k, 2) * 12;
      if (y < riverY(x) + 92 || y > 735 || rnd(k, 3) < 0.18) continue;
      out.push({x, y, r: (rnd(k, 4) - 0.5) * 10, c: [C.roofA, C.roofB, C.roofC, C.wall][Math.floor(rnd(k, 5) * 4)]});
    }
  }
  return out;
})();
const HUB: [number, number] = [430, 590];
const DEST = [
  {p: [640, 430] as [number, number], route: [[430, 590], [560, 520], [640, 430]] as [number, number][], cut: true, icon: 'cross'},
  {p: [170, 700] as [number, number], route: [[430, 590], [300, 640], [170, 700]] as [number, number][], cut: false, icon: 'book'},
  {p: [700, 705] as [number, number], route: [[430, 590], [560, 665], [700, 705]] as [number, number][], cut: false, icon: 'store'},
  {p: [800, 700] as [number, number], route: [[430, 590], [640, 640], [800, 700]] as [number, number][], cut: false, icon: 'plane'},
];
const routeLen = (r: [number, number][]) => r.slice(1).reduce((a, p, i) => a + Math.hypot(p[0] - r[i][0], p[1] - r[i][1]), 0);

const Icon: React.FC<{kind: string; x: number; y: number; s: number}> = ({kind, x, y, s}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <circle r={24} fill={C.white} stroke={C.ink} strokeWidth={3} />
    {kind === 'cross' && <path d="M -5 -14 H 5 V -5 H 14 V 5 H 5 V 14 H -5 V 5 H -14 V -5 H -5 Z" fill={C.red} />}
    {kind === 'book' && <path d="M -14 -10 L 0 -6 L 14 -10 V 12 L 0 16 L -14 12 Z M 0 -6 V 16" fill="none" stroke={C.ink} strokeWidth={3} />}
    {kind === 'store' && <path d="M -14 -4 L -10 -14 H 10 L 14 -4 Z M -12 -4 V 14 H 12 V -4 M -4 14 V 4 H 4 V 14" fill="none" stroke={C.ink} strokeWidth={3} />}
    {kind === 'plane' && <path d="M 0 -16 L 3 -4 L 15 2 L 15 6 L 3 3 L 2 11 L 6 14 L 6 16 L 0 14 L -6 16 L -6 14 L -2 11 L -3 3 L -15 6 L -15 2 L -3 -4 Z" fill={C.ink} />}
  </g>
);

type CityProps = {flood: number; markers?: number; routes?: number; cutShow?: number; t: number; ponds?: number};
const City: React.FC<CityProps> = ({flood, markers = 0, routes = 0, cutShow = 0, t, ponds = 1}) => {
  const ww = 118 + 190 * flood;
  return (
    <g>
      <defs>
        <linearGradient id="v2land" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={C.tundra2} />
          <stop offset="1" stopColor={C.tundra} />
        </linearGradient>
      </defs>
      <rect x={-80} y={-60} width={1060} height={880} fill="url(#v2land)" />
      {Array.from({length: 26}, (_, i) => (
        <ellipse key={i} cx={rnd(i, 7) * 900} cy={rnd(i, 8) * 760} rx={8 + rnd(i, 9) * 22} ry={5 + rnd(i, 10) * 10}
                 fill={i % 3 ? C.moss : '#4a6a78'} opacity={i % 3 ? 0.35 : Math.min(1, 0.55 * ponds)} />
      ))}
      {[0, 1, 2, 3, 4, 5, 6].map((r) => (
        <path key={r} d={`M 40 ${336 + r * 64} H 900`} stroke="#8c8672" strokeWidth={6} opacity={0.55} />
      ))}
      {HOUSES.map((h, i) => (
        <g key={i} transform={`translate(${h.x} ${h.y}) rotate(${h.r})`}>
          <rect x={-17} y={-13} width={34} height={26} fill={h.c} stroke={C.ink} strokeWidth={2} />
          <path d="M -17 0 H 17" stroke={C.ink} strokeWidth={1.5} opacity={0.5} />
        </g>
      ))}
      <path d={riverPath} stroke={C.bank} strokeWidth={ww + 26} fill="none" strokeLinecap="round" opacity={0.9} />
      <path d={riverPath} stroke={C.water} strokeWidth={ww} fill="none" strokeLinecap="round" />
      <path d={riverPath} stroke={C.flood} strokeWidth={Math.max(0, ww - 118)} fill="none" strokeLinecap="round" opacity={0.8} />
      {[0, 1, 2, 3, 4].map((i) => (
        <path key={i} d={riverPath} stroke="#a9c3d1" strokeWidth={2} fill="none" opacity={0.35}
              strokeDasharray="40 160" strokeDashoffset={-((t * 60 + i * 41) % 200)} transform={`translate(0 ${(i - 2) * 16})`} />
      ))}
      {DEST.map((d, i) => {
        const L = routeLen(d.route);
        const k = clamp01(routes * 1.25 - i * 0.08);
        const col = d.cut ? C.red : C.green;
        const pts = d.route.map((p) => p.join(',')).join(' ');
        return (
          <g key={i}>
            {routes > 0 && <polyline points={pts} fill="none" stroke={C.ink} strokeWidth={15} strokeLinecap="round" strokeLinejoin="round"
                                     strokeDasharray={`${L * k} ${L}`} opacity={0.7} />}
            {routes > 0 && <polyline points={pts} fill="none" stroke={col} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round"
                                     strokeDasharray={d.cut ? `${L * k * 0.71} ${L}` : `${L * k} ${L}`} />}
            {d.cut && cutShow > 0 && (
              <g transform={`translate(595 481) scale(${0.6 + 0.4 * cutShow})`} opacity={cutShow}>
                <circle r={22} fill={C.red} stroke={C.ink} strokeWidth={3} />
                <path d="M -9 -9 L 9 9 M 9 -9 L -9 9" stroke={C.white} strokeWidth={5} strokeLinecap="round" />
              </g>
            )}
            {markers > 0 && <Icon kind={d.icon} x={d.p[0]} y={d.p[1]} s={EASE.decel(clamp01(markers * 1.4 - i * 0.12)) * 1.05} />}
          </g>
        );
      })}
      {markers > 0 && DEST.map((d, i) => <circle key={`r${i}`} cx={d.p[0]} cy={d.p[1]} r={30 + ((t * 30 + i * 11) % 24)} fill="none" stroke={C.white} strokeWidth={3} opacity={0.5 * markers * (1 - ((t * 30 + i * 11) % 24) / 24)} />)}
      {markers > 0 && <circle cx={HUB[0]} cy={HUB[1]} r={14 * clamp01(markers * 2)} fill={C.amber} stroke={C.ink} strokeWidth={3} />}
    </g>
  );
};

// ---------------------------------------------------------------- the paper
const Paper: React.FC<{fan: number; lift: number}> = ({fan, lift}) => (
  <g>
    {Array.from({length: 10}, (_, i) => {
      const j = 9 - i; // j = 0 is the top page
      const rot = fan * (4.5 - j) * 3.6;
      const up = j < 3 ? lift * (1 - j * 0.18) : 0;
      return (
        <g key={i} transform={`translate(0 ${-up * 900}) rotate(${rot + up * (j + 1) * 14} 540 990)`} opacity={j < 3 ? 1 - clamp01(up * 5) : 1}>
          <rect x={290} y={340} width={500} height={650} rx={6} fill={C.paper} stroke="#b9b09c" strokeWidth={2} />
          {j === 0 ? (
            <g>
              {[0, 1, 2].map((k) => (
                <rect key={k} x={k === 2 ? 390 : 330} y={400 + k * 62} width={k === 2 ? 300 : 420} height={34} rx={8} fill={C.ink} />
              ))}
              {Array.from({length: 9}, (_, k) => (
                <rect key={k} x={330} y={690 + k * 30} width={k % 4 === 3 ? 260 : 420} height={10} rx={5} fill="#c9c1ae" />
              ))}
            </g>
          ) : (
            Array.from({length: 14}, (_, k) => (
              <rect key={k} x={330} y={390 + k * 38} width={k % 5 === 4 ? 240 : 420} height={10} rx={5} fill="#d6cfbe" />
            ))
          )}
        </g>
      );
    })}
  </g>
);

// the paper lies small over the middle of the city, so frame 0 is the place with the document on it
const PS = 0.6;
const PaperAt: React.FC<{fan: number; lift: number; s?: number}> = ({fan, lift, s = PS}) => (
  <g transform={`translate(${540 - 540 * s} ${665 - 665 * s}) scale(${s})`}>
    <Paper fan={fan} lift={lift} />
  </g>
);

// the ILLUSTRATION disclosure, drawn at reading size (the kit chip draws its letters near 16 px)
const Tag: React.FC = () => (
  <g>
    <rect x={126} y={250} width={540} height={86} rx={12} fill={C.night} opacity={0.8} />
    <text x={146} y={318} fontFamily={MONO} fontSize={68} fontWeight={700} fill={C.white}>ILLUSTRATION</text>
  </g>
);

const Label: React.FC<{x: number; y: number; lines: string[]; k: number; size?: number; color?: string; anchor?: 'start' | 'middle'}> = (
  {x, y, lines, k, size: size0 = 68, color = C.white, anchor = 'start'}) => {
  if (k <= 0) return null;
  const size = Math.max(size0, 68); // capitals at least 48 px tall on the 1080 frame (T5)
  const wMax = Math.max(...lines.map((l) => l.length)) * size * 0.62 + 36;
  const bx = anchor === 'middle' ? x - wMax / 2 : x - 18;
  return (
    <g opacity={k} transform={`translate(0 ${(1 - k) * 18})`}>
      <rect x={bx} y={y - size} width={wMax} height={lines.length * size * 1.15 + 20} rx={10} fill={C.night} opacity={0.86} />
      {lines.map((l, i) => (
        <text key={i} x={x} y={y + i * size * 1.15} fontFamily={MONO} fontSize={size} fontWeight={700}
              fill={color} textAnchor={anchor}>{l}</text>
      ))}
    </g>
  );
};

const Bg: React.FC<{a?: string; b?: string}> = ({a = C.night2, b = C.night}) => (
  <>
    <defs>
      <linearGradient id={`v2bg${a.slice(1)}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={a} />
        <stop offset="1" stopColor={b} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill={`url(#v2bg${a.slice(1)})`} />
  </>
);

// the city box sits at (90, 300) and is 900 x 760
const CityAt: React.FC<CityProps & {s?: number}> = ({s = 1, ...p}) => (
  <g transform={`translate(${540 - 450 * s} ${680 - 380 * s}) scale(${s})`}>
    <City {...p} />
  </g>
);

const Browser: React.FC<{x: number; y: number; w: number; h: number; k: number; children: React.ReactNode}> = ({x, y, w, h, k, children}) => (
  <g>
    <defs>
      <clipPath id={`v2clip${x}${y}`}>
        <rect x={x} y={y + 58} width={w} height={h - 58} rx={4} />
      </clipPath>
    </defs>
    <rect x={x - 6} y={y - 6} width={w + 12} height={h + 12} rx={22} fill="#000" opacity={0.35 * k} />
    <g clipPath={`url(#v2clip${x}${y})`}>{children}</g>
    <g opacity={k}>
      <rect x={x} y={y} width={w} height={h} rx={18} fill="none" stroke="#c9d1dc" strokeWidth={6} />
      <path d={`M ${x + 18} ${y} H ${x + w - 18} Q ${x + w} ${y} ${x + w} ${y + 18} V ${y + 58} H ${x} V ${y + 18} Q ${x} ${y} ${x + 18} ${y} Z`} fill="#dfe5ec" />
      {[0, 1, 2].map((i) => <circle key={i} cx={x + 34 + i * 30} cy={y + 29} r={9} fill={['#ef6b5b', '#f2c14e', '#5cc46a'][i]} />)}
      <rect x={x + 140} y={y + 14} width={w - 180} height={30} rx={15} fill="#ffffff" />
    </g>
  </g>
);

// ---------------------------------------------------------------- splat helpers
const SPLAT_COL = [C.roofA, '#b6452f', C.wall, '#cdbf9f', '#2d3a4a', C.moss];
const houseSplats = (n: number, seed: number) =>
  Array.from({length: n}, (_, i) => {
    const u = rnd(i, seed);
    const v = rnd(i, seed + 1);
    let x = (u - 0.5) * 2;
    let y = v * 2 - 1;
    let c = 2;
    if (y < -0.2) {
      const top = -1 + Math.abs(x) * 0.8;
      if (y < top) y = top + rnd(i, seed + 2) * 0.1;
      c = rnd(i, seed + 3) < 0.7 ? 0 : 1;
    } else if (y > 0.85) {
      c = 5;
    } else if (Math.abs(x + 0.35) < 0.18 && y > 0.05 && y < 0.45) {
      c = 4;
    } else c = rnd(i, seed + 4) < 0.7 ? 2 : 3;
    x *= 0.9;
    return {x, y, c, rx: 0.05 + rnd(i, seed + 5) * 0.09, ry: 0.025 + rnd(i, seed + 6) * 0.045, a: rnd(i, seed + 7) * 180, d: rnd(i, seed + 8)};
  });
const SPL = houseSplats(260, 11);
const Splats: React.FC<{cx: number; cy: number; s: number; k: number; op?: number; t?: number}> = ({cx, cy, s, k, op = 0.75, t = 0}) => (
  <g>
    {SPL.map((p, i) => {
      const kk = EASE.decel(clamp01(k * 1.6 - p.d * 0.6));
      if (kk <= 0) return null;
      const px = cx + p.x * s;
      const py = cy + p.y * s;
      return (
        <ellipse key={i} cx={px} cy={py} rx={p.rx * s * kk} ry={p.ry * s * kk} transform={`rotate(${p.a + Math.sin(t * 2.2 + i) * 9} ${px} ${py})`}
                 fill={SPLAT_COL[p.c]} opacity={op} />
      );
    })}
  </g>
);

// ---------------------------------------------------------------- the player (over the shoulder)
const Player: React.FC<{hx: number; hy: number; s: number; reach: number; handTo: [number, number]}> = ({hx, hy, s, reach, handTo}) => {
  const sh: [number, number] = [hx - 175 * s, hy + 150 * s];
  const rest: [number, number] = [hx - 230 * s, hy + 330 * s];
  const hand: [number, number] = [lerp(rest[0], handTo[0], reach), lerp(rest[1], handTo[1], reach)];
  const elb: [number, number] = [lerp(sh[0], hand[0], 0.5) + 70 * s, lerp(sh[1], hand[1], 0.5) + 60 * s];
  return (
    <g>
      <path d={`M ${hx - 310 * s} ${H} L ${hx - 305 * s} ${hy + 290 * s} Q ${hx - 290 * s} ${hy + 110 * s} ${hx} ${hy + 95 * s} Q ${hx + 290 * s} ${hy + 110 * s} ${hx + 305 * s} ${hy + 290 * s} L ${hx + 310 * s} ${H} Z`} fill="#8e3b2e" />
      <path d={`M ${hx + 40 * s} ${hy + 140 * s} Q ${hx + 60 * s} ${hy + 300 * s} ${hx + 50 * s} ${H}`} stroke="#6f2c22" strokeWidth={6 * s} fill="none" />
      <ellipse cx={hx} cy={hy + 100 * s} rx={150 * s} ry={48 * s} fill="none" stroke="#d8c7a4" strokeWidth={44 * s} />
      <ellipse cx={hx} cy={hy + 100 * s} rx={150 * s} ry={48 * s} fill="none" stroke="#a8946e" strokeWidth={44 * s} strokeDasharray={`${5 * s} ${9 * s}`} opacity={0.7} />
      <ellipse cx={hx} cy={hy} rx={92 * s} ry={106 * s} fill="#2b2119" />
      <ellipse cx={hx + 8 * s} cy={hy - 96 * s} rx={38 * s} ry={30 * s} fill="#2b2119" />
      <path d={`M ${hx - 80 * s} ${hy - 20 * s} Q ${hx - 40 * s} ${hy - 100 * s} ${hx + 50 * s} ${hy - 96 * s}`} stroke="#4a3626" strokeWidth={8 * s} fill="none" opacity={0.9} />
      <path d={`M ${hx - 60 * s} ${hy + 30 * s} Q ${hx} ${hy - 40 * s} ${hx + 70 * s} ${hy + 20 * s}`} stroke="#3c2c20" strokeWidth={6 * s} fill="none" opacity={0.8} />
      <ellipse cx={hx - 90 * s} cy={hy + 8 * s} rx={15 * s} ry={24 * s} fill="#b07a52" />
      <path d={`M ${sh[0]} ${sh[1]} Q ${elb[0]} ${elb[1]} ${hand[0]} ${hand[1]}`} stroke="#6f2c22" strokeWidth={80 * s} fill="none" strokeLinecap="round" />
      <path d={`M ${sh[0]} ${sh[1]} Q ${elb[0]} ${elb[1]} ${hand[0]} ${hand[1]}`} stroke="#8e3b2e" strokeWidth={64 * s} fill="none" strokeLinecap="round" />
      <circle cx={hand[0] + 10 * s} cy={hand[1] + 18 * s} r={30 * s} fill="#d8c7a4" />
      <ellipse cx={hand[0]} cy={hand[1]} rx={26 * s} ry={30 * s} fill="#b07a52" stroke="#5b3b26" strokeWidth={3} />
      <path d={`M ${hand[0] - 8 * s} ${hand[1] - 20 * s} L ${hand[0] - 12 * s} ${hand[1] - 50 * s}`} stroke="#b07a52" strokeWidth={17 * s} strokeLinecap="round" />
    </g>
  );
};

const Dial: React.FC<{x: number; y: number; v: number; col: string}> = ({x, y, v, col}) => {
  const a = -135 + 270 * v;
  return (
    <g transform={`translate(${x} ${y})`}>
      <circle r={54} fill="#1c2738" stroke="#c9d1dc" strokeWidth={5} />
      {Array.from({length: 11}, (_, i) => {
        const aa = ((-225 + i * 27) * Math.PI) / 180;
        return <line key={i} x1={40 * Math.cos(aa)} y1={40 * Math.sin(aa)} x2={48 * Math.cos(aa)} y2={48 * Math.sin(aa)} stroke="#c9d1dc" strokeWidth={3} />;
      })}
      <g transform={`rotate(${a})`}>
        <line x1={0} y1={0} x2={0} y2={-40} stroke={col} strokeWidth={8} strokeLinecap="round" />
      </g>
      <circle r={10} fill={col} />
    </g>
  );
};

// ---------------------------------------------------------------- shots
const V2Film: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / 30;
  const wt = (line: string, word: string, occ = 1) => wordTime(film.timing as any, line, word, occ) ?? 0;
  const from = shot.from / 30;
  const dur = shot.dur / 30;
  const lt = t - from;
  const id = shot.shot_id;
  let body: React.ReactNode = null;

  if (id === 's1-a' || id === 's6-b') {
    const last = id === 's6-b';
    const end = from + dur;
    const settle = last ? io(t, end - 0.5, 0.45) : 1; // the loop back to frame 0
    const fan = last ? 0 : ez(t, wt('l1', 'pages') - 0.15, 0.45);
    const flood = last ? lerp(0.95, 0, settle) : 0;
    const markers = last ? ez(t, wt('l6', 'destinations') - 0.1, 0.5) * (1 - settle) : 0;
    const routes = last ? io(t, wt('l6', 'reachable') - 0.35, 0.8) * (1 - settle) : 0;
    const cutShow = last ? ez(t, wt('l6', 'reachable') + 0.35, 0.3) * (1 - settle) : 0;
    const dim = 0.12 * settle;
    const tag = last ? ez(t, wt('l6', 'dials') - 0.05, 0.3) * (1 - settle) : 0;
    const tenK = last ? ez(t, end - 0.4, 0.3) : 1; // up on frame 0, and back up as the loop lands
    body = (
      <>
        <Bg />
        <CityAt flood={flood} markers={markers} routes={routes} cutShow={cutShow} t={t} />
        <Label x={560} y={650} lines={['CUT OFF']} k={tag} size={50} color={C.red} />
        <rect x={0} y={0} width={W} height={H} fill={C.night} opacity={dim} />
        {settle > 0 && (
          <g opacity={last ? clamp01(settle * 1.6) : 1}>
            <PaperAt fan={fan} lift={0} s={PS * (1.25 - 0.25 * settle)} />
          </g>
        )}
        <Label x={540} y={1050} lines={['10 PAGES']} k={tenK} size={96} color={C.amber} anchor="middle" />
      </>
    );
  } else if (id === 's1-b') {
    const flood = io(t, wt('l1', 'flood-threatened') - 0.1, 1.6);
    const s = lerp(1.0, 1.1, io(lt, 0, dur));
    const lift = ez(lt, 0, 0.45);
    const threat = ez(t, wt('l1', 'kuskokwim') + 0.2, 0.3);
    body = (
      <>
        <Bg />
        <CityAt flood={flood} t={t} s={s} ponds={1 + threat * 0.6} />
        <rect x={0} y={0} width={W} height={H} fill={C.night} opacity={0.12 * (1 - lift)} />
        {lift < 1 && <PaperAt fan={1} lift={lift} s={PS * s} />}
        <Label x={150} y={1010} lines={['PERMAFROST THAW', 'AND FLOODING']} k={threat} size={52} />
      </>
    );
  } else if (id === 's1-c') {
    const k = io(t, wt('l1', 'browser') - 0.55, 0.6);
    const s = lerp(1.22, 1.0, k);
    const pulse = ez(t, wt('l1', 'play'), 0.18) * (1 - ez(t, wt('l1', 'play') + 0.25, 0.4));
    body = (
      <>
        <Bg />
        <g transform={`translate(${540 - 540 * s} ${680 - 680 * s}) scale(${s})`}>
          <Browser x={110} y={300} w={860} h={760} k={k}>
            <CityAt flood={1} t={t} s={1} />
          </Browser>
          <g transform={`translate(540 940) scale(${1 + 0.25 * pulse})`} opacity={k}>
            <circle r={62} fill={C.amber} stroke={C.ink} strokeWidth={5} />
            <path d="M -18 -28 L 30 0 L -18 28 Z" fill={C.ink} />
          </g>
        </g>
      </>
    );
  } else if (id === 's2-a') {
    const t0 = wt('l2', 'rebuilds') - 0.85;
    const sweep = io(t, t0, 1.9);
    const sx = lerp(80, 1000, sweep);
    const houses = [170, 330, 490, 650, 810, 950];
    body = (
      <>
        <Bg a="#0c1424" b="#05080f" />
        {Array.from({length: 13}, (_, i) => (
          <line key={`h${i}`} x1={0} y1={760 + i * i * 4.2} x2={W} y2={760 + i * i * 4.2} stroke={C.cyan} strokeWidth={1.5} opacity={0.22} />
        ))}
        {Array.from({length: 17}, (_, i) => (
          <line key={`v${i}`} x1={540 + (i - 8) * 40} y1={760} x2={540 + (i - 8) * 190} y2={1480} stroke={C.cyan} strokeWidth={1.5} opacity={0.22} />
        ))}
        {houses.map((hx, hi) => {
          const built = ez(sx, hx - 40, 160);
          const w0 = 110 - (hi % 2) * 20;
          const h0 = 90 + (hi % 3) * 24;
          const by = 860 + (hi % 2) * 40;
          const pts: [number, number][] = [];
          for (let q = 0; q < 34; q++) {
            const u = q / 34;
            if (u < 0.5) pts.push([hx - w0 / 2 + (u / 0.5) * w0, by]);
            else if (u < 0.7) pts.push([hx - w0 / 2, by - ((u - 0.5) / 0.2) * h0]);
            else if (u < 0.85) pts.push([hx - w0 / 2 + ((u - 0.7) / 0.15) * (w0 / 2), by - h0 - ((u - 0.7) / 0.15) * 55]);
            else pts.push([hx + ((u - 0.85) / 0.15) * (w0 / 2), by - h0 - 55 + ((u - 0.85) / 0.15) * 55]);
          }
          return (
            <g key={hi}>
              <path d={`M ${hx - w0 / 2} ${by} V ${by - h0} L ${hx} ${by - h0 - 55} L ${hx + w0 / 2} ${by - h0} V ${by} Z`}
                    fill={[C.roofA, C.roofB, C.roofC][hi % 3]} opacity={0.75 * clamp01(built * 1.4 - 0.4)} stroke={C.cyan} strokeWidth={2} />
              {pts.map((p, i) => {
                const k = EASE.decel(clamp01(built * 1.3 - rnd(i, hi) * 0.3));
                const x = lerp(hx + (rnd(i, hi + 20) - 0.5) * 420, p[0], k);
                const y = lerp(500 + rnd(i, hi + 30) * 700, p[1], k);
                return <circle key={i} cx={x} cy={y} r={4.5} fill={C.cyan} opacity={0.25 + 0.75 * k} />;
              })}
            </g>
          );
        })}
        <g transform={`translate(${sx} 700)`}>
          <rect x={-70} y={-260} width={140} height={420} fill={C.cyan} opacity={0.08} />
          <path d="M -70 -160 L 0 -200 L 70 -160 L 70 40 L 0 80 L -70 40 Z M -70 -160 L 0 -120 L 70 -160 M 0 -120 V 80" fill="none" stroke={C.cyan} strokeWidth={5} />
          <circle cx={0} cy={-40} r={24} fill="#0c1424" stroke={C.cyan} strokeWidth={5} />
          <circle cx={6} cy={-36} r={10} fill={C.cyan} />
          <line x1={0} y1={80} x2={0} y2={170} stroke={C.cyan} strokeWidth={3} strokeDasharray="6 8" />
        </g>
      </>
    );
  } else if (id === 's2-b') {
    const droneX = (tt: number) => lerp(60, 1000, io(tt - from, 0, dur + 0.3));
    const dx = droneX(t);
    const roofs = [150, 300, 450, 600, 750, 900];
    body = (
      <>
        <Bg a="#f0b98a" b="#6a86a6" />
        <path d="M 0 860 Q 270 760 540 830 T 1080 800 V 1300 H 0 Z" fill="#56708a" opacity={0.6} />
        <rect x={0} y={1010} width={W} height={300} fill={C.water} />
        {[0, 1, 2, 3].map((i) => (
          <path key={i} d={`M ${-100 + ((t * 80 + i * 300) % 1300)} ${1040 + i * 18} h 140`} stroke="#a9c3d1" strokeWidth={4} opacity={0.5} />
        ))}
        <rect x={0} y={940} width={W} height={74} fill={C.tundra} />
        {roofs.map((x, i) => (
          <g key={i}>
            <rect x={x - 50} y={900} width={100} height={60} fill={C.wall} stroke={C.ink} strokeWidth={3} />
            <path d={`M ${x - 62} 902 L ${x} 850 L ${x + 62} 902 Z`} fill={[C.roofA, C.roofB, C.roofC][i % 3]} stroke={C.ink} strokeWidth={3} />
          </g>
        ))}
        {roofs.map((x, i) => {
          const rel = wt('l2', 'drone') + 0.05 + i * 0.22;
          if (t < rel) return null;
          const k = EASE.accel(clamp01((t - rel) / 0.55));
          const x0 = droneX(rel);
          return (
            <g key={`p${i}`} transform={`translate(${lerp(x0, x, k)} ${lerp(490, 800, k)}) rotate(${(rnd(i, 3) - 0.5) * 16 * k})`}>
              <rect x={-52} y={-40} width={104} height={80} fill={C.white} stroke={C.ink} strokeWidth={2} />
              <rect x={-44} y={-32} width={88} height={56} fill="#9fb4c4" />
              <path d="M -30 24 V 2 L 0 -18 L 30 2 V 24 Z" fill={[C.roofA, C.roofB, C.roofC][i % 3]} />
            </g>
          );
        })}
        <g transform={`translate(${dx} 450)`}>
          <rect x={-46} y={-14} width={92} height={28} rx={10} fill="#2a3442" />
          <circle cx={0} cy={22} r={12} fill="#11161d" stroke="#8ea0b3" strokeWidth={3} />
          {[-1, 1].map((sgn) => (
            <g key={sgn}>
              <line x1={sgn * 40} y1={-10} x2={sgn * 72} y2={-26} stroke="#2a3442" strokeWidth={8} />
              <ellipse cx={sgn * 76} cy={-30} rx={44 * Math.abs(Math.cos(t * 40 + sgn))} ry={5} fill="#cfd8e3" opacity={0.8} />
            </g>
          ))}
        </g>
      </>
    );
  } else if (id === 's2-c') {
    const k = io(t, wt('l2', 'gaussian') - 0.45, 0.9);
    const s = lerp(1500, 330, io(lt, 0, dur));
    body = (
      <>
        <Bg a="#1a2436" b="#0b111c" />
        <Splats cx={540} cy={660} s={s} k={k} t={t} />
      </>
    );
  } else if (id === 's3-a') {
    // the ghost town: plain house shapes made of splats, and the water rising straight through them,
    // drawn both behind and in front so the houses stay whole and unmoved inside it
    const tf = wt('l3', 'flood');
    const lvl = lerp(905, 640, ez(t, from + 0.03, Math.max(0.6, tf + 0.1 - from)));
    const HX = [200, 540, 880];
    const house = (x: number, i: number) => (
      <g key={i}>
        <path d={`M ${x - 120} 880 V 700 L ${x} 590 L ${x + 120} 700 V 880 Z`} fill={C.wall} opacity={0.55} />
        <path d={`M ${x - 140} 712 L ${x} 580 L ${x + 140} 712 Z`} fill={C.roofA} opacity={0.75} />
        <rect x={x - 70} y={760} width={50} height={120} fill={C.ink} opacity={0.55} />
        <rect x={x + 20} y={740} width={60} height={50} fill={C.ink} opacity={0.45} />
        <Splats cx={x} cy={735} s={140} k={1} op={0.6} t={t + i} />
        <path d={`M ${x - 120} 880 V 700 L ${x} 590 L ${x + 120} 700 V 880`} fill="none" stroke={C.white} strokeWidth={5}
              strokeDasharray="14 10" opacity={0.9} />
      </g>
    );
    body = (
      <>
        <Bg a="#8fb0c8" b="#d9d4c3" />
        <rect x={0} y={lvl} width={W} height={Math.max(0, 884 - lvl)} fill={C.flood} opacity={0.35} />
        <rect x={0} y={900} width={W} height={H - 900} fill={C.soil} />
        <rect x={0} y={1000} width={W} height={H - 1000} fill={C.perma} opacity={0.5} />
        <rect x={0} y={880} width={W} height={24} fill={C.tundra} />
        {HX.map(house)}
        <rect x={0} y={lvl} width={W} height={Math.max(0, 884 - lvl)} fill={C.flood} opacity={0.42} />
        <line x1={0} y1={lvl} x2={W} y2={lvl} stroke="#eaf6fc" strokeWidth={6} />
      </>
    );
  } else if (id === 's3-b') {
    const tc = wt('l3', 'coupled');
    const snap = EASE.decel(clamp01((t - (tc - 0.12)) / 0.22));
    const gap = lerp(70, 0, snap);
    body = (
      <>
        <Bg a="#121c2e" b="#070b13" />
        <g transform={`translate(${-gap} 0)`}>
          <rect x={90} y={420} width={440} height={520} rx={16} fill="#1d2a40" stroke="#c9d1dc" strokeWidth={4} />
          <Splats cx={310} cy={690} s={150} k={1} t={t} />
        </g>
        <g transform={`translate(${gap} 0)`}>
          <rect x={550} y={420} width={440} height={520} rx={16} fill="#1d2a40" stroke="#c9d1dc" strokeWidth={4} />
          {SPL.slice(0, 180).map((p, i) => (
            <circle key={i} cx={770 + Math.round((p.x * 150) / 16) * 16} cy={690 + Math.round((p.y * 150) / 16) * 16} r={6} fill={C.cyan} opacity={0.8} />
          ))}
        </g>
        {[-1, 1].map((sg) => {
          const y = 680 + sg * (330 - 50 * snap);
          return <path key={sg} d={`M 450 ${y - sg * 40} V ${y} H 630 V ${y - sg * 40}`} stroke={C.amber} strokeWidth={16} fill="none" strokeLinecap="round" />;
        })}
        <rect x={535} y={420} width={10} height={520} fill={C.amber} opacity={snap} />
      </>
    );
  } else if (id === 's3-c') {
    const tp = wt('l3', 'physics');
    const slump = io(t, tp - 0.15, 0.9);
    const mpm = ez(t, wt('l3', 'material') + 0.05, 0.3);
    const parts: React.ReactNode[] = [];
    let n = 0;
    for (let gx = 0; gx < 48; gx++) {
      for (let gy = 0; gy < 26; gy++) {
        const x = 40 + gx * 21;
        const y = 760 + gy * 21;
        const bankTop = x < 380 ? 990 : x < 520 ? lerp(990, 760, (x - 380) / 140) : 760;
        if (y < bankTop) continue;
        n++;
        const near = clamp01(1 - Math.abs(x - 470) / 170) * clamp01(1 - (y - 760) / 260);
        parts.push(<circle key={n} cx={x - near * 110 * slump} cy={y + near * 90 * slump} r={9} fill={y > 900 ? C.soil2 : C.soil} stroke="#2e2218" strokeWidth={1} />);
      }
    }
    const water: React.ReactNode[] = [];
    for (let i = 0; i < 90; i++) {
      const x = 40 + (i % 18) * 21 + Math.sin(t * 5 + i) * 3 + slump * 30 * clamp01(((i % 18) - 8) / 10);
      const y = 880 + Math.floor(i / 18) * 21 + Math.cos(t * 4 + i) * 3;
      water.push(<circle key={i} cx={x} cy={y} r={9} fill={C.flood} opacity={0.9} />);
    }
    body = (
      <>
        <Bg a="#9fb8cc" b="#e3dccb" />
        {parts}
        {water}
        <g transform={`translate(${600 - 70 * slump} ${760 + 40 * slump}) rotate(${-14 * slump})`}>
          <rect x={-60} y={-80} width={120} height={80} fill={C.wall} stroke={C.ink} strokeWidth={4} />
          <path d="M -74 -78 L 0 -130 L 74 -78 Z" fill={C.roofA} stroke={C.ink} strokeWidth={4} />
          <rect x={-18} y={-50} width={36} height={50} fill={C.ink} opacity={0.7} />
        </g>
        <Label x={150} y={430} lines={['MPM PARTICLES']} k={mpm} size={52} color={C.cyan} />
      </>
    );
  } else if (id === 's4-a') {
    const tf = wt('l4', 'four');
    const lit = ez(t, wt('l4', 'starts'), 0.3);
    body = (
      <>
        <Bg a="#1a2438" b="#0b111c" />
        {[0, 1, 2, 3].map((i) => {
          const k = EASE.decel(clamp01((t - (tf - 0.2 + i * 0.09)) / 0.35));
          const x = 135 + i * 210;
          const on = i === 0 ? lit : 0;
          return (
            <g key={i} transform={`translate(0 ${(1 - k) * -700 + Math.sin(t * 3 + i * 1.3) * 5})`}>
              <rect x={x} y={560} width={180} height={240} rx={18} fill={C.amber} stroke="#c9d1dc" strokeWidth={4} />
              <rect x={x} y={560} width={180} height={240} rx={18} fill="#24324a" opacity={1 - on} />
              {Array.from({length: i + 1}, (_, d) => (
                <circle key={d} cx={x + 90 + (d - i / 2) * 34} cy={680} r={11} fill={on > 0.5 ? C.ink : '#c9d1dc'} />
              ))}
            </g>
          );
        })}
        <Label x={290} y={900} lines={['CAPTURE']} k={lit} size={50} color={C.amber} anchor="middle" />
      </>
    );
  } else if (id === 's4-b') {
    const tc = wt('l4', 'capturing');
    const flash = ez(t, tc - 0.02, 0.06) * (1 - ez(t, tc + 0.08, 0.25));
    const tp = wt('l4', 'place');
    body = (
      <>
        <Bg a="#a9c6dc" b="#e8e1cf" />
        <rect x={0} y={880} width={W} height={420} fill={C.water} />
        <path d="M 0 860 L 380 860 Q 520 860 600 800 L 1080 790 V 1000 L 0 1000 Z" fill={C.tundra} />
        <path d="M 0 900 L 360 900 Q 500 900 620 840 L 1080 830" stroke={C.bank} strokeWidth={14} fill="none" />
        {[680, 820, 950].map((x, i) => (
          <g key={i}>
            <rect x={x - 45} y={730} width={90} height={62} fill={C.wall} stroke={C.ink} strokeWidth={3} />
            <path d={`M ${x - 56} 732 L ${x} 688 L ${x + 56} 732 Z`} fill={[C.roofA, C.roofB, C.roofC][i]} stroke={C.ink} strokeWidth={3} />
          </g>
        ))}
        <g stroke={C.white} strokeWidth={8} fill="none">
          <path d="M 140 380 v -60 h 60 M 880 320 h 60 v 60 M 940 1000 v 60 h -60 M 200 1060 h -60 v -60" />
          <path d="M 520 690 h 40 M 540 670 v 40" strokeWidth={4} />
        </g>
        <circle cx={200} cy={420} r={14} fill={C.red} opacity={Math.sin(t * 6) > 0 ? 1 : 0.4} />
        {[0, 1, 2].map((i) => {
          const k = ez(t, tp - 0.1 + i * 0.12, 0.3);
          return k > 0 ? (
            <rect key={i} x={760 + i * 14} y={900 - i * 14} width={150} height={100} fill="#dfe8ef" stroke={C.ink} strokeWidth={3}
                  transform={`translate(${(1 - k) * -400} ${(1 - k) * -300})`} />
          ) : null;
        })}
        <rect x={0} y={0} width={W} height={H} fill="#ffffff" opacity={flash * 0.9} />
      </>
    );
  } else if (id === 's4-c') {
    const te = wt('l4', 'encoding');
    const tg = wt('l4', 'governance');
    const lid = io(t, tg - 0.45, 0.35);
    const seal = EASE.decel(clamp01((t - (tg - 0.08)) / 0.16));
    const enc = ez(t, wt('l4', 'knowledge') + 0.05, 0.3);
    const cards = ['river', 'house', 'fish'];
    body = (
      <>
        <Bg a="#1a2438" b="#0b111c" />
        <rect x={330} y={760} width={420} height={250} rx={12} fill="#6b4f36" stroke={C.ink} strokeWidth={5} />
        <rect x={330} y={760} width={420} height={40} fill="#5a4230" />
        {cards.map((c, i) => {
          const k = io(t, te - 0.25 + i * 0.28, 0.6);
          if (k >= 1) return null;
          const x = lerp(200 + i * 340, 540, k);
          const y = lerp(560, 800, k);
          return (
            <g key={c} transform={`translate(${x} ${y}) rotate(${(1 - k) * (i - 1) * 12}) scale(${1 - 0.35 * k})`}>
              <rect x={-80} y={-100} width={160} height={200} rx={12} fill={C.paper} stroke={C.ink} strokeWidth={4} />
              {c === 'river' && <path d="M -50 -20 q 25 -20 50 0 t 50 0 M -50 20 q 25 -20 50 0 t 50 0" stroke={C.flood} strokeWidth={8} fill="none" />}
              {c === 'house' && <path d="M -40 40 V 0 L 0 -35 L 40 0 V 40 Z" fill={C.roofA} stroke={C.ink} strokeWidth={4} />}
              {c === 'fish' && <path d="M -45 0 Q 0 -35 35 0 Q 0 35 -45 0 Z M 35 0 L 55 -18 V 18 Z" fill={C.roofC} stroke={C.ink} strokeWidth={4} />}
            </g>
          );
        })}
        <g transform={`rotate(${lerp(-70, 0, lid)} 330 760)`}>
          <rect x={330} y={730} width={420} height={32} rx={8} fill="#7d5c40" stroke={C.ink} strokeWidth={5} />
        </g>
        {t > tg - 0.08 && (
          <g transform={`translate(540 ${lerp(520, 800, seal)}) scale(${1 + 0.15 * (1 - seal)})`}>
            <circle r={70} fill={C.red} stroke="#7a1f14" strokeWidth={6} />
            <rect x={-24} y={-6} width={48} height={38} rx={5} fill={C.white} />
            <path d="M -14 -6 V -20 A 14 14 0 0 1 14 -20 V -6" stroke={C.white} strokeWidth={8} fill="none" />
          </g>
        )}
        <Label x={540} y={440} lines={['ENCODE']} k={enc} size={52} color={C.amber} anchor="middle" />
      </>
    );
  } else if (id === 's5-a' || id === 's5-b' || id === 's6-a') {
    const tfl = wt('l5', 'flood');
    const tw = wt('l5', 'warming');
    const vf = lerp(0.2, 0.8, io(t, tfl - 0.1, 0.45));
    const vw = lerp(0.25, 0.7, io(t, tw - 0.1, 0.45));
    const flood = id === 's6-a' ? 0.62 : id === 's5-b' ? lerp(0.35, 0.62, io(t, wt('l5', 'city') - 0.2, 0.9)) : lerp(0, 0.35, io(t, tfl - 0.1, 0.9));
    if (id === 's5-b') {
      const pre = ez(t, wt('l5', 'browser') + 0.05, 0.3);
      const s = lerp(1.0, 1.08, io(lt, 0, dur));
      body = (
        <>
          <Bg />
          <g transform={`translate(${540 - 540 * s} ${680 - 680 * s}) scale(${s})`}>
            <Browser x={90} y={290} w={900} h={800} k={1}>
              <rect x={90} y={290} width={900} height={800} fill="#2c3b2f" />
              <g transform="translate(540 700) scale(1.15 0.66) rotate(-24) translate(-450 -380)">
                <City flood={flood} t={t} />
              </g>
              <rect x={110} y={960} width={340} height={110} rx={14} fill="#0d1626" opacity={0.85} />
              <g transform="translate(190 1015) scale(0.6)"><Dial x={0} y={0} v={vf} col={C.flood} /></g>
              <g transform="translate(360 1015) scale(0.6)"><Dial x={0} y={0} v={vw} col={C.amber} /></g>
            </Browser>
          </g>
          <Label x={400} y={430} lines={['PRECOMPUTED', 'SCENARIOS']} k={pre} size={48} />
        </>
      );
    } else {
      const close = id === 's6-a';
      const reach = close ? 0 : io(t, wt('l5', 'sets') - 0.3, 0.45);
      const handTo: [number, number] = t < tw - 0.05 ? [300, 790] : [530, 790];
      const lean = close ? io(t, wt('l6', 'learns') - 0.25, 0.5) : 0;
      const sc = close ? 1.22 + 0.06 * lean : 1.0;
      const lflood = ez(t, tfl + 0.05, 0.3);
      const lwarm = ez(t, tw + 0.05, 0.3);
      body = (
        <>
          <Bg a="#24384a" b="#101a26" />
          <g transform={`translate(${540 - 540 * sc} ${620 - 620 * sc}) scale(${sc})`}>
            <rect x={70} y={300} width={940} height={660} rx={26} fill="#0b0f16" />
            <Browser x={100} y={330} w={880} h={600} k={1}>
              <rect x={100} y={330} width={880} height={600} fill="#2c3b2f" />
              <g transform="translate(140 388) scale(0.88 0.5)"><City flood={flood} t={t} /></g>
              <rect x={100} y={710} width={880} height={220} fill="#0d1626" opacity={0.94} />
              <Dial x={300} y={775} v={vf} col={C.flood} />
              <Dial x={530} y={775} v={vw} col={C.amber} />
            </Browser>
            <rect x={0} y={975} width={W} height={400} fill="#3a2c22" />
            <rect x={0} y={975} width={W} height={10} fill="#4d3b2d" />
            <Player hx={close ? 760 : 800} hy={close ? 1010 - 50 * lean : 1040} s={close ? 0.9 : 0.8} reach={reach} handTo={handTo} />
          </g>
          {!close && <Label x={250} y={895} anchor="middle" lines={['FLOOD']} k={lflood} size={48} color={C.flood} />}
          {!close && <Label x={560} y={895} anchor="middle" lines={['WARMING']} k={lwarm} size={48} color={C.amber} />}
        </>
      );
    }
  }

  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      {body}
      <Tag />
    </svg>
  );
};
export default V2Film;

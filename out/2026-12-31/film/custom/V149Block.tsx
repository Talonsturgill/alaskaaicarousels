import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

// Deck Reel No.149, 2026-12-31: the Fairbanks data center moratorium, THE ORDINANCE BLOCK MODEL.
// Every shot is drawn here; the kit adds the grade, the ILLUSTRATION tag and the captions.
// Round 2 (room first look): every word 48 px or more, 23 OF 24 from frame 0, the ordinance page as the landing object.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const G0 = '#0B1722';
const G1 = '#132433';
const G2 = '#1C2E3E';
const POOL = '#22364A';
const HAZE = '#7D97A6';
const SNOW = '#F4F8FF';
const BODY = '#C9D4DA';
const SEC = '#9FB0BB';
const ICE = '#8ED8E8';
const ICE_T = '#BFEAF2';
const ICE_L = '#4F8FA0';
const BIRCH = '#E3CFAE';
const BIRCH_L = '#A8926E';
const BIRCH_T = '#F1E4CC';
const SPRUCE = '#2F5E55';
const SPRUCE_T = '#3F7A6E';
const RED = '#F0563A';
const STAMP = '#8A1A12'; // stamp ink dark enough for 4.5 to 1 on the paper
const FIX = '#46545F';
const SANS = "Inter, 'Helvetica Neue', Arial, sans-serif";

const FB = {lon: -147.7163889, lat: 64.8377778};
const SK = {lon: -135.33, lat: 57.0530556};

const E = (x: number) => EASE.standard(clamp01(x));
const D = (x: number) => EASE.decel(clamp01(x));
const back = (x: number) => {
  const u = clamp01(x);
  const c = 1.7;
  return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2);
};
const rnd = (i: number) => {
  const x = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};

type T = (line: number, word: string, occ?: number) => number;
const mkT = (film: FilmData): T => (line, word, occ) =>
  resolveAt(occ ? {line: `l${line}`, word, occurrence: occ} : {line: `l${line}`, word}, film.timing);
const S = (s: number) => s * FPS;

// ------------------------------------------------------------ dimetric world

type Pj = {ox: number; oy: number; u: number};
const CDM = 0.894;
const SDM = 0.447;
const pj = (c: Pj, x: number, y: number, z: number): [number, number] => [c.ox + (x - z) * c.u * CDM, c.oy + (x + z) * c.u * SDM - y * c.u];
const poly = (pts: [number, number][]) => pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ');

type Cols = {top: string; left: string; right: string; edge?: string};
const ICEC: Cols = {top: ICE_T, left: ICE, right: ICE_L, edge: '#DDF5FA'};
const BIRC: Cols = {top: BIRCH_T, left: BIRCH, right: BIRCH_L, edge: '#FFF4E0'};

const Box: React.FC<{c: Pj; x: number; y: number; z: number; dx: number; dy: number; dz: number; col: Cols; op?: number}> = ({c, x, y, z, dx, dy, dz, col, op = 1}) => {
  const P = (a: number, b: number, d: number) => pj(c, a, b, d);
  const top = [P(x, y + dy, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)];
  const right = [P(x + dx, y, z), P(x + dx, y + dy, z), P(x + dx, y + dy, z + dz), P(x + dx, y, z + dz)];
  const left = [P(x, y, z + dz), P(x + dx, y, z + dz), P(x + dx, y + dy, z + dz), P(x, y + dy, z + dz)];
  return (
    <g opacity={op}>
      <polygon points={poly(right)} fill={col.right} />
      <polygon points={poly(left)} fill={col.left} />
      <polygon points={poly(top)} fill={col.top} />
      {col.edge ? <polyline points={poly([top[3], top[0], top[1]])} fill="none" stroke={col.edge} strokeWidth={1.4} opacity={0.7} /> : null}
    </g>
  );
};

// the soft cast shadow of a box on the bench, thrown to the southeast
const Shadow: React.FC<{c: Pj; x: number; z: number; dx: number; dz: number; h: number; op?: number}> = ({c, x, z, dx, dz, h, op = 0.55}) => {
  const sh = h * 0.55;
  const pts = [pj(c, x, 0, z), pj(c, x + dx + sh, 0, z), pj(c, x + dx + sh, 0, z + dz + sh * 0.3), pj(c, x, 0, z + dz)];
  return <polygon points={poly(pts)} fill="#050C12" opacity={op} filter="url(#v149soft)" />;
};

const DashCube: React.FC<{c: Pj; x: number; y: number; z: number; s: number; solid: number; op?: number}> = ({c, x, y, z, s, solid, op = 1}) => {
  const P = (a: number, b: number, d: number) => pj(c, a, b, d);
  const v = [P(x, y, z), P(x + s, y, z), P(x + s, y, z + s), P(x, y, z + s), P(x, y + s, z), P(x + s, y + s, z), P(x + s, y + s, z + s), P(x, y + s, z + s)];
  const edges: [number, number][] = [[4, 5], [5, 6], [6, 7], [7, 4], [1, 5], [2, 6], [3, 7], [1, 2], [2, 3]];
  const dash = `${(0.08 * c.u).toFixed(1)} ${(0.06 * c.u).toFixed(1)}`;
  return (
    <g opacity={op}>
      {solid > 0 ? <Box c={c} x={x} y={y} z={z} dx={s} dy={s} dz={s} col={{top: SNOW, left: '#DCE6EE', right: '#A9B9C6', edge: '#FFFFFF'}} op={solid} /> : null}
      {edges.map(([a, b], i) => (
        <line key={i} x1={v[a][0]} y1={v[a][1]} x2={v[b][0]} y2={v[b][1]} stroke={SNOW} strokeWidth={2.2} strokeDasharray={solid > 0.9 ? undefined : dash} opacity={0.85 * (1 - solid * 0.6)} />
      ))}
    </g>
  );
};

// the ordinance block: 24 unit cubes, 4 x 3 x 2, the birch cube at x 3, y 1, z 2
type CubePos = {x: number; y: number; z: number; birch: boolean};
const BLOCK: CubePos[] = (() => {
  const out: CubePos[] = [];
  for (let y = 0; y < 2; y++) for (let z = 0; z < 3; z++) for (let x = 0; x < 4; x++) out.push({x, y, z, birch: x === 3 && y === 1 && z === 2});
  return out;
})();
const G = 0.04;

const Block: React.FC<{c: Pj; lift?: number; glow?: number}> = ({c, lift = 0}) => {
  const cubes = BLOCK.map((p) => (p.birch ? {...p, y: p.y + lift * 1.35, x: p.x + lift * 0.55} : p));
  const order = [...cubes].sort((a, b) => a.x + a.z - (b.x + b.z) || a.y - b.y);
  return (
    <g>
      <Shadow c={c} x={0} z={0} dx={4} dz={3} h={2} op={0.6} />
      {lift > 0.05 ? <Shadow c={c} x={3.55 + lift * 0.55} z={2} dx={0.9} dz={0.9} h={0.3} op={0.35 * lift} /> : null}
      {order.map((p, i) => (
        <Box key={i} c={c} x={p.x + G / 2} y={p.y + G / 2} z={p.z + G / 2} dx={1 - G} dy={1 - G} dz={1 - G} col={p.birch ? BIRC : ICEC} />
      ))}
    </g>
  );
};

// the calendar strip: one tile a day along +z from the block's front left corner, JAN 14TH at the block
const STATION: number[] = []; // no unnamed station tiles (room note c9)
const Strip: React.FC<{c: Pj; n?: number; lit7?: number; skipFirst?: boolean}> = ({c, n = 29, lit7 = 0, skipFirst = false}) => {
  const tiles = [];
  for (let k = n - 1; k >= (skipFirst ? 1 : 0); k--) {
    const z = 3.1 + k;
    const h = k === 0 ? 0.6 : STATION.includes(k) ? 0.3 : 0.12;
    const col: Cols = k === 0 ? {top: SNOW, left: '#DCE6EE', right: '#A9B9C6'} : STATION.includes(k) ? {top: k === 7 ? lerpc(SPRUCE_T, ICE_T, lit7) : SPRUCE_T, left: SPRUCE, right: '#22463F'} : {top: '#2A4257', left: POOL, right: '#182A3A'};
    tiles.push(
      <g key={k}>
        <Shadow c={c} x={0.05} z={z} dx={0.9} dz={0.9} h={h} op={0.45} />
        <Box c={c} x={0.05} y={0} z={z} dx={0.9} dy={h} dz={0.9} col={col} />
      </g>,
    );
  }
  return <g>{tiles.reverse()}</g>;
};

function lerpc(a: string, b: string, k: number): string {
  const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16));
  const pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
  const q = pa.map((v, i) => Math.round(lerp(v, pb[i], clamp01(k))));
  return '#' + q.map((v) => v.toString(16).padStart(2, '0')).join('');
}

// ------------------------------------------------------------ shared layers

const Defs: React.FC = () => (
  <defs>
    <radialGradient id="v149pool" cx="50%" cy="55%" r="60%">
      <stop offset="0%" stopColor={POOL} />
      <stop offset="60%" stopColor={G1} />
      <stop offset="100%" stopColor={G0} />
    </radialGradient>
    <linearGradient id="v149wall" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stopColor="#0A141D" />
      <stop offset="100%" stopColor={G1} />
    </linearGradient>
    <linearGradient id="v149paper" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stopColor="#F4F8FF" />
      <stop offset="100%" stopColor="#D9E2EA" />
    </linearGradient>
    <filter id="v149soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="10" />
    </filter>
    <filter id="v149haze" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="46" />
    </filter>
    <filter id="v149glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="8" />
    </filter>
  </defs>
);

// the north window light and ice fog: haze drifting and motes in the beam, so no frame sits still
const Air: React.FC<{f: number; n?: number}> = ({f, n = 70}) => {
  const t = f / FPS;
  const blobs = [];
  for (let i = 0; i < 6; i++) {
    const sp = 14 + rnd(i) * 22;
    const x = ((rnd(i + 11) * 1400 + t * sp * (i % 2 ? 1 : -1)) % 1500 + 1500) % 1500 - 210;
    const y = 300 + rnd(i + 21) * 1100 + Math.sin(t * 0.5 + i) * 60;
    const r = 180 + rnd(i + 31) * 170;
    blobs.push(<ellipse key={i} cx={x} cy={y} rx={r * 1.4} ry={r} fill={HAZE} opacity={0.1} filter="url(#v149haze)" />);
  }
  const motes = [];
  for (let i = 0; i < n; i++) {
    const life = 4 + rnd(i) * 4;
    const ph = ((t + rnd(i + 5) * life) % life) / life;
    const x = 40 + rnd(i + 9) * 1000 + Math.sin(t * 0.9 + i) * 30 + ph * 80;
    const y = 180 + rnd(i + 19) * 1200 + ph * 160;
    const a = Math.sin(ph * Math.PI) * 0.7;
    motes.push(<circle key={i} cx={x} cy={y} r={1.6 + rnd(i + 3) * 2.6} fill={SNOW} opacity={a} />);
  }
  return (
    <g>
      {blobs}
      {motes}
    </g>
  );
};

type Tone = {wt: string; wb: string; fc: string; fe: string};
const TONE: Record<string, Tone> = {
  s1: {wt: '#08121B', wb: '#132433', fc: '#2A4257', fe: '#0B1722'},
  s2: {wt: '#1C3447', wb: '#2A4A60', fc: '#3E6078', fe: '#1C3447'},
  s3: {wt: '#0A141D', wb: '#132433', fc: '#50708A', fe: '#22364A'},
  s4: {wt: '#0B1722', wb: '#132433', fc: '#1C2E3E', fe: '#0B1722'},
  s5: {wt: '#22364A', wb: '#22364A', fc: '#34506A', fe: '#1C2E3E'},
  s6: {wt: '#2B4258', wb: '#3E5A74', fc: '#070E14', fe: '#04080C'},
  s7: {wt: '#0B1722', wb: '#0B1722', fc: '#46647C', fe: '#22364A'},
  s7b: {wt: '#2F5A6A', wb: '#0B1722', fc: '#0B1722', fe: '#050B10'},
  s8: {wt: '#2A4257', wb: '#1C2E3E', fc: '#0E1A24', fe: '#060C12'},
  s9: {wt: '#0B1722', wb: '#132433', fc: '#62849A', fe: '#2A4257'},
  s10: {wt: '#1C3447', wb: '#2A4A60', fc: '#3E6078', fe: '#1C3447'},
  s11: {wt: '#14110E', wb: '#1E1914', fc: '#6A5840', fe: '#2A2119'},
  s12: {wt: '#3A566E', wb: '#22364A', fc: '#0B1722', fe: '#050B10'},
  s11b: {wt: '#1A1610', wb: '#1A1610', fc: '#4A3E2E', fe: '#15110C'},
  s13: {wt: '#08121B', wb: '#132433', fc: '#2A4257', fe: '#0B1722'},
};
const Bench: React.FC<{horizon?: number; cx?: number; cy?: number; tone?: string}> = ({horizon = 560, cx = 50, cy = 62, tone = 's1'}) => {
  const T0 = TONE[tone] || TONE.s1;
  const id = `v149b${tone}`;
  return (
    <>
      <linearGradient id={`${id}w`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor={T0.wt} />
        <stop offset="100%" stopColor={T0.wb} />
      </linearGradient>
      <radialGradient id={`${id}f`} cx={`${cx}%`} cy={`${cy}%`} r="60%">
        <stop offset="0%" stopColor={T0.fc} />
        <stop offset="100%" stopColor={T0.fe} />
      </radialGradient>
      <rect x={0} y={0} width={W} height={H} fill={`url(#${id}f)`} />
      <rect x={0} y={0} width={W} height={horizon} fill={`url(#${id}w)`} />
      {/* the north window key, upper left */}
      <polygon points={`0,0 520,0 1080,${horizon + 700} 380,${horizon + 700}`} fill={SNOW} opacity={0.03} />
    </>
  );
};

// type helpers: every word 48 px or more, inside x 120 to 900
const Kicker: React.FC<{x?: number; y: number; text: string; op?: number; fill?: string; size?: number; anchor?: 'start' | 'middle' | 'end'}> = ({x = 126, y, text, op = 1, fill = SEC, size = 48, anchor = 'start'}) => (
  <text x={x} y={y} fontFamily={MONO} fontWeight={700} fontSize={Math.max(48, size)} letterSpacing={0} fill={fill} opacity={op} textAnchor={anchor}>
    {text}
  </text>
);
const Head: React.FC<{x?: number; y: number; lines: string[]; size: number; op?: number; dy?: number; fill?: string; anchor?: 'start' | 'middle'}> = ({x = 122, y, lines, size, op = 1, dy = 0, fill = SNOW, anchor = 'start'}) => (
  <g opacity={op} transform={`translate(0 ${dy})`}>
    {lines.map((l, i) => (
      <text key={i} x={x} y={y + i * size * 1.02} fontFamily={SANS} fontWeight={800} fontSize={Math.max(48, size)} letterSpacing={-size * 0.02} fill={fill} textAnchor={anchor}>
        {l}
      </text>
    ))}
  </g>
);
const rise = (f: number, at: number, dur = 0.35) => ({op: D((f - at) / S(dur)), dy: (1 - D((f - at) / S(dur))) * 24});

const Zoom: React.FC<{s: number; cx: number; cy: number; dx?: number; dy?: number; children: React.ReactNode}> = ({s, cx, cy, dx = 0, dy = 0, children}) => (
  <g transform={`translate(${cx + dx} ${cy + dy}) scale(${s}) translate(${-cx} ${-cy})`}>{children}</g>
);

// ------------------------------------------------------------ the block shots (s1 and s13 share one framing, so the end meets frame 0)

const BLOCK_CAM: Pj = {ox: 519, oy: 930, u: 84};
const S1_C = {cx: 540, cy: 960};

// the count band: 23 OF 24 at headline size from frame 0, carried through s2 and s3
const CountBand: React.FC<{header?: boolean}> = ({header = true}) => (
  <g>
    {header ? (
      <g>
        <Kicker y={392} text="PROPOSED FAIRBANKS" fill={BODY} />
        <Kicker y={448} text="DATA CENTER MORATORIUM" fill={BODY} />
      </g>
    ) : null}
    <text x={118} y={628} fontFamily={SANS} fontWeight={800} fontSize={180} letterSpacing={-4} fill={SNOW}>
      23 <tspan fill={SEC} fontSize={110}>OF</tspan> 24
    </text>
    <Kicker y={694} text="WRITTEN COMMENTS" fill={ICE} />
  </g>
);

// the ordinance page as a flat slab in the dimetric world: white, a red INTRODUCED band, never a cube
const Page3D: React.FC<{c: Pj; x: number; y: number; z: number; op?: number}> = ({c, x, y, z, op = 1}) => {
  const s = 0.86;
  const th = 0.07;
  const P = (a: number, d: number) => pj(c, x + a, y + th, z + d);
  return (
    <g opacity={op}>
      <Box c={c} x={x} y={y} z={z} dx={s} dy={th} dz={s} col={{top: SNOW, left: '#DCE6EE', right: '#A9B9C6', edge: '#FFFFFF'}} />
      <polygon points={poly([P(0.08, 0.5), P(s - 0.08, 0.5), P(s - 0.08, 0.66), P(0.08, 0.66)])} fill={RED} />
      {[0.14, 0.24, 0.34].map((d, i) => (
        <polygon key={i} points={poly([P(0.1, d), P(s - 0.2 - i * 0.08, d), P(s - 0.2 - i * 0.08, d + 0.04), P(0.1, d + 0.04)])} fill="#8C9AA6" />
      ))}
    </g>
  );
};

const S1: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from}) => {
  // the push runs the whole hook (to the end of s3's count) so s1 alone stays gentle
  const k1 = (f - from) / S(1.51);
  const s = lerp(1.0, 1.14, EASE.inOut(clamp01(k1)));
  const dxc = lerp(0, -36, EASE.inOut(clamp01(k1)));
  const lift0 = t(1, 'twenty-four') - S(0.32);
  const lift = back((f - lift0) / S(0.32));
  return (
    <>
      <Bench tone="s1" horizon={620} cx={50} cy={60} />
      <Zoom s={s} cx={S1_C.cx} cy={S1_C.cy} dx={dxc}>
        <Block c={BLOCK_CAM} lift={lift} />
      </Zoom>
      <CountBand />
    </>
  );
};

const S13: React.FC<{f: number; t: T; from: number; dur: number; end: number}> = ({f, t, from}) => {
  const land = t(6, 'fourteenth');
  // push in to the opening framing, reached on "fourteenth", then hold still to the last frame
  const s = lerp(0.9, 1.0, E((f - from) / (land - from)));
  const drop = clamp01((f - (land - S(0.42))) / S(0.42));
  // the hearing tile stands as tall here as it rose in s12 (330 px), and the page lands on its top
  const TALL = 330 / BLOCK_CAM.u;
  const yy = lerp(TALL + 1.0, TALL, EASE.accel(drop));
  const bounce = f > land ? Math.sin(clamp01((f - land) / S(0.3)) * Math.PI) * 0.1 * (1 - clamp01((f - land) / S(0.3))) : 0;
  const flash = f > land ? Math.max(0, 1 - (f - land) / S(0.6)) : 0;
  const a = rise(f, t(6, 'hearing'));
  const b = rise(f, t(6, 'january'), 0.3);
  const glow = pj(BLOCK_CAM, 0.5, TALL, 3.55);
  return (
    <>
      <Bench tone="s13" horizon={620} cx={50} cy={60} />
      <Zoom s={s} cx={S1_C.cx} cy={S1_C.cy}>
        <Strip c={BLOCK_CAM} n={14} skipFirst />
        <Block c={BLOCK_CAM} />
        <Shadow c={BLOCK_CAM} x={0.05} z={3.1} dx={0.9} dz={0.9} h={TALL} op={0.45} />
        <Box c={BLOCK_CAM} x={0.05} y={0} z={3.1} dx={0.9} dy={TALL} dz={0.9} col={{top: SNOW, left: '#DCE6EE', right: '#A9B9C6'}} />
        {flash > 0 ? <ellipse cx={glow[0]} cy={glow[1]} rx={120} ry={60} fill={SNOW} opacity={0.4 * flash} filter="url(#v149glow)" /> : null}
        {drop > 0 ? <Page3D c={BLOCK_CAM} x={0.07} y={yy + bounce} z={3.12} op={clamp01(drop * 3)} /> : null}
      </Zoom>
      <g opacity={a.op} transform={`translate(0 ${a.dy})`}>
        <Kicker y={440} text="PUBLIC HEARING" fill={ICE} size={56} />
      </g>
      <g opacity={b.op} transform={`translate(0 ${b.dy})`}>
        <Head y={628} lines={['JAN 14TH']} size={150} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s2 the state map, s10 the Southeast close

const MapLayer: React.FC<{x: number; y: number; w: number; f: number; pins: {p: {lon: number; lat: number}; at: number; col: string; fall?: number; height?: number}[]; strokeW?: number; land?: string; coast?: string; coastOp?: number}> = ({x, y, w, f, pins, strokeW = 2, land = G2, coast = SEC, coastOp = 0.6}) => {
  const s = w / 1000;
  return (
    <g>
      <path d={AK_GEO_PATH} transform={`translate(${x + 10} ${y + 14}) scale(${s})`} fill="#050C12" opacity={0.6} filter="url(#v149soft)" />
      <path d={AK_GEO_PATH} transform={`translate(${x} ${y}) scale(${s})`} fill={land} stroke={coast} strokeWidth={strokeW / s} strokeOpacity={coastOp} />
      {pins.map((pn, i) => {
        const [px, py] = akProject(pn.p.lon, pn.p.lat, {x, y, w});
        const fall = pn.fall ?? 0.28;
        const k = clamp01((f - (pn.at - S(fall))) / S(fall));
        const drop = EASE.accel(k);
        const ring = f > pn.at ? clamp01((f - pn.at) / S(1.1)) : 0;
        const py2 = py - (1 - drop) * (pn.height ?? 420);
        return (
          <g key={i} opacity={f >= pn.at - S(fall) ? 1 : 0}>
            {ring > 0 ? <circle cx={px} cy={py} r={16 + ring * 120} fill="none" stroke={pn.col} strokeWidth={4} opacity={0.8 * (1 - ring)} /> : null}
            <ellipse cx={px} cy={py + 2} rx={14} ry={6} fill="#050C12" opacity={0.6 * drop} />
            <line x1={px} y1={py2} x2={px} y2={py2 - 54} stroke={pn.col} strokeWidth={5} />
            <circle cx={px} cy={py2 - 62} r={16} fill={pn.col} stroke={G0} strokeWidth={3} />
            <circle cx={px} cy={py} r={6} fill={pn.col} />
          </g>
        );
      })}
    </g>
  );
};

const MAP2 = {x: 110, y: 740, w: 860};

const S2: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const pinAt = t(1, 'fairbanks');
  const [fx, fy] = akProject(FB.lon, FB.lat, MAP2);
  const s = lerp(1.0, 1.3, E((f - from) / dur));
  const pinLab = D((f - pinAt) / S(0.3));
  // the label sits left of the pin, well inside x 900
  const lx = S1_C.cx + (fx - 34 - S1_C.cx);
  return (
    <>
      <Bench tone="s2" horizon={0} cx={50} cy={62} />
      <Zoom s={s} cx={fx} cy={fy}>
        <MapLayer {...MAP2} f={f} pins={[{p: FB, at: pinAt, col: ICE, fall: (pinAt - from) / FPS, height: 180}]} />
      </Zoom>
      <g opacity={pinLab}>
        <Kicker x={lx} y={fy - 40} text="FAIRBANKS" fill={SNOW} anchor="end" />
      </g>
      <CountBand />
    </>
  );
};

const S10: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from}) => {
  const w = 2400;
  const sk0 = akProject(SK.lon, SK.lat, {x: 0, y: 0, w});
  const at = t(5, 'sitka');
  // the camera tilts down the Southeast coast and arrives on Sitka as the pin lands
  const k = E((f - from) / (at - from + S(0.2)));
  const M = {x: 600 - sk0[0], y: lerp(1060, 860, k) - sk0[1], w};
  const [sx, sy] = akProject(SK.lon, SK.lat, M);
  const credit = rise(f, t(5, 'radio'));
  const sLab = D((f - at) / S(0.3));
  return (
    <>
      <Bench tone="s10" horizon={0} cx={60} cy={62} />
      <MapLayer {...M} f={f} strokeW={4} land="#6F8FA6" coast={SNOW} coastOp={0.95} pins={[{p: SK, at, col: BIRCH, fall: (at - from) / FPS}]} />
      <g opacity={sLab}>
        <Kicker x={sx - 36} y={sy + 18} text="SITKA" fill={BIRCH} size={64} anchor="end" />
      </g>
      <g opacity={credit.op} transform={`translate(0 ${credit.dy})`}>
        <rect x={106} y={346} width={560} height={74} rx={10} fill="#0B1722" opacity={0.85} />
        <Kicker y={400} text="RAVEN RADIO (KCAW)" fill={BIRCH} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s3, the block unpacked from straight overhead

const S3: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const lay = t(1, 'backed');
  const join = t(1, 'opposed');
  const tx = lerp(14, -14, E((f - from) / dur));
  const sz = 84;
  const p = 92;
  const x0 = 172;
  const y0 = 790;
  const kl = back((f - from) / (lay - from));
  const kj = back((f - (join - S(0.35))) / S(0.35));
  const kg = D((f - join) / S(0.4));
  const tiles = [];
  // bottom layer: cols 0-3; the top layer lies over it, lifts and lands in cols 4-7
  for (let layer = 0; layer < 2; layer++) {
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 4; c++) {
        const birch = layer === 1 && r === 2 && c === 3;
        const col = layer === 0 ? c : lerp(c, c + 4, kl);
        let x = x0 + col * p;
        let y = y0 + r * p;
        const lift = layer === 1 ? Math.sin(clamp01(kl) * Math.PI) * 30 + (1 - clamp01(kl * 4)) * 14 : 0;
        // on "opposed" the 23 close ranks into one block and the birch tile is left outside it
        if (birch) x += kj * 70;
        else x = lerp(x, x0 + col * (p - 8) + 16, kj);
        y -= lift;
        const fill = birch ? BIRCH : lerpc(ICE_L, ICE, kg);
        const topc = birch ? BIRCH_T : lerpc(ICE, ICE_T, kg);
        tiles.push(
          <g key={`${layer}-${r}-${c}`}>
            <rect x={x + 8 + lift * 0.4} y={y + 10 + lift * 0.6} width={sz} height={sz} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
            <rect x={x} y={y} width={sz} height={sz} rx={5} fill={fill} />
            <rect x={x + 6} y={y + 6} width={sz - 12} height={sz - 12} rx={3} fill={topc} opacity={0.55} />
          </g>,
        );
      }
    }
  }
  return (
    <>
      <Bench tone="s3" horizon={0} cx={50} cy={62} />
      <g transform={`translate(${tx} 0)`}>{tiles}</g>
      <CountBand header={false} />
    </>
  );
};

// ------------------------------------------------------------ s4, the ordinance page

const S4: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(2, 'introduced');
  const rev = t(2, 'revised');
  const s = lerp(1.0, 1.07, E((f - from) / dur));
  const ks = clamp01((f - (hit - S(0.18))) / S(0.18));
  const stampS = lerp(1.7, 1.0, EASE.accel(ks));
  const shake = f > hit && f < hit + S(0.2) ? Math.sin((f - hit) * 2.4) * 4 * (1 - (f - hit) / S(0.2)) : 0;
  const tab = D((f - rev) / S(0.35));
  const lines = [];
  for (let i = 0; i < 10; i++) {
    const w = 470 - (rnd(i + 7) * 180) * (i % 4 === 3 ? 1.6 : 0.5);
    lines.push(<rect key={i} x={200} y={700 + i * 36} width={w} height={12} rx={3} fill="#8C9AA6" opacity={0.55} />);
  }
  return (
    <>
      <Bench tone="s4" horizon={0} cx={45} cy={50} />
      <Zoom s={s} cx={500} cy={800} dx={shake}>
        <g transform="rotate(-3 500 800)">
          <rect x={160} y={440} width={620} height={1300} fill="#050C12" opacity={0.6} filter="url(#v149soft)" transform="translate(18 22)" />
          <rect x={150} y={430} width={620} height={1300} fill="url(#v149paper)" />
          <text x={200} y={540} fontFamily={SANS} fontWeight={800} fontSize={60} fill={G0}>DATA CENTER</text>
          <text x={200} y={606} fontFamily={SANS} fontWeight={800} fontSize={60} fill={G0}>MORATORIUM</text>
          {lines}
          {/* the REVISED tab folds out of the right margin with its word on it */}
          <g transform={`translate(770 470) scale(${tab} 1)`} opacity={tab > 0 ? 1 : 0}>
            <rect x={0} y={0} width={76} height={300} rx={6} fill={ICE} />
            <text transform="translate(54 30) rotate(90)" fontFamily={MONO} fontWeight={700} fontSize={48} fill={G0}>REVISED</text>
          </g>
          <g transform={`rotate(-9 460 940) translate(460 940) scale(${stampS}) translate(-460 -940)`} opacity={ks}>
            <rect x={230} y={880} width={460} height={116} rx={10} fill="#EEF3F8" fillOpacity={0.92} stroke={STAMP} strokeWidth={9} />
            <text x={460} y={962} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={64} fill={STAMP}>INTRODUCED</text>
          </g>
        </g>
      </Zoom>
    </>
  );
};

// ------------------------------------------------------------ s5, the 29 day strip from straight overhead

const S5: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(2, 'seventeenth');
  const tx = lerp(20, -20, E((f - from) / dur));
  const lab = rise(f, S(11.85));
  const up = back((f - (hit - S(0.3))) / S(0.3));
  const tiles = [];
  const x0 = 172;
  const y0 = 640;
  const p = 106;
  const sz = 92;
  for (let d = 0; d < 29; d++) {
    const r = Math.floor(d / 7);
    const c = d % 7;
    const x = x0 + c * p;
    const y = y0 + r * p;
    const first = d === 0;
    const past = d <= 14; // December 17th to 31st are days gone; the rest of the road is drawn as outlines
    const h = first ? 6 + up * 18 : 6;
    tiles.push(
      <g key={d}>
        {past ? <rect x={x + h * 0.7} y={y + h * 0.9} width={sz} height={sz} fill="#050C12" opacity={0.55} filter="url(#v149soft)" /> : null}
        {past ? (
          <rect x={x} y={y} width={sz} height={sz} rx={4} fill={first ? lerpc('#2A4257', ICE_T, up) : '#2A4257'} />
        ) : (
          <rect x={x + 3} y={y + 3} width={sz - 6} height={sz - 6} rx={4} fill="none" stroke={SEC} strokeOpacity={0.45} strokeWidth={3} strokeDasharray="8 7" />
        )}
      </g>,
    );
  }
  return (
    <>
      <Bench tone="s5" horizon={0} cx={50} cy={55} />
      <g transform={`translate(${tx} 0)`}>
        {tiles}
        <text x={x0 + sz / 2} y={y0 + sz / 2 + 17} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill={up > 0.5 ? G0 : SEC}>17</text>
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={500} lines={['DEC 17TH']} size={120} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s6, the 2005 plan on its shelf

const S6: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(3, 'updated');
  const lab = rise(f, t(3, 'plan'));
  const lift = back((f - (hit - S(0.4))) / S(0.4));
  const tilt = lerp(30, -30, E((f - from) / dur));
  const tab = D((f - hit) / S(0.4));
  const spines = [];
  const xs = [120, 250, 400, 510, 620, 730, 830];
  for (let i = 0; i < xs.length; i++) {
    const main = i === 1;
    const w = main ? 140 : 90 + rnd(i) * 10;
    const hgt = main ? 580 : 460 + rnd(i + 4) * 80;
    const y = 1080 - hgt - (main ? lift * 160 : 0);
    spines.push(
      <g key={i}>
        <rect x={xs[i] + 10} y={y + 12} width={w} height={hgt} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <rect x={xs[i]} y={y} width={w} height={hgt} rx={6} fill={main ? '#2D4A60' : i % 2 ? '#1E3344' : '#243B4E'} />
        <rect x={xs[i] + 12} y={y + 40} width={w - 24} height={6} fill={main ? ICE : SEC} opacity={main ? 0.9 : 0.25} />
      </g>,
    );
  }
  const my = 1080 - 580 - lift * 160;
  // dust falls off the binder's top edge when it lifts
  const dust = [];
  if (f > hit - S(0.1)) {
    for (let i = 0; i < 26; i++) {
      const tt = (f - hit) / FPS + rnd(i) * 0.2;
      if (tt < 0) continue;
      const x = 250 + rnd(i + 3) * 140 + Math.sin(tt * 3 + i) * 12;
      const y = my + tt * tt * 260 + rnd(i + 9) * 20;
      dust.push(<circle key={i} cx={x} cy={y} r={2 + rnd(i + 1) * 3} fill={BODY} opacity={Math.max(0, 0.8 - tt * 0.45)} />);
    }
  }
  return (
    <>
      <Bench tone="s6" horizon={1080} cx={50} cy={40} />
      <g transform={`translate(0 ${tilt})`}>
        <rect x={100} y={1080} width={880} height={36} fill="#2A3E50" />
        <rect x={100} y={1116} width={880} height={30} fill="#050C12" opacity={0.6} />
        {spines}
        <g opacity={0.4 + lab.op * 0.6}>
          <text transform={`translate(${250 + 82} ${my + 70}) rotate(90)`} fontFamily={SANS} fontWeight={800} fontSize={48} fill={SNOW}>COMPREHENSIVE</text>
          <text transform={`translate(${250 + 24} ${my + 70}) rotate(90)`} fontFamily={SANS} fontWeight={800} fontSize={48} fill={SNOW}>PLAN</text>
        </g>
        {/* the LAST UPDATED tab unfolds from the binder's edge as it lifts: nothing of it shows before */}
        <g transform={`translate(390 ${my + 300}) scale(${tab} 1)`} opacity={tab > 0.02 ? 1 : 0}>
          <rect x={0} y={0} width={400} height={84} rx={8} fill={SNOW} />
          <text x={24} y={58} fontFamily={MONO} fontWeight={700} fontSize={50} fill={G0}>LAST UPDATED</text>
        </g>
        {dust}
      </g>
    </>
  );
};

// ------------------------------------------------------------ s7 and s7b, one year ruler from 2005 to now

const RX0 = 170;
const RX1 = 860;
const RY = 900;
const yearX = (y: number) => lerp(RX0, RX1, (y - 2005) / 21);
const curveStart = 2016;
const YearRuler: React.FC<{lit: number; labels: boolean; curve: number}> = ({lit, labels, curve}) => {
  const ticks = [];
  for (let yr = 2005; yr <= 2026; yr++) {
    const x = yearX(yr);
    const on = (yr - 2005) / 21 <= lit;
    const big = yr === 2005 || yr === 2026;
    ticks.push(<rect key={yr} x={x - 2} y={RY - (big ? 44 : 22)} width={4} height={big ? 44 : 22} fill={on ? ICE : FIX} />);
  }
  const pts: [number, number][] = [];
  const N = 40;
  for (let i = 0; i <= N * curve; i++) {
    const u = i / N;
    pts.push([lerp(yearX(curveStart), RX1 + 10, u), RY - 30 - Math.pow(u, 2.6) * 380]);
  }
  return (
    <g>
      <rect x={RX0 - 30} y={RY} width={RX1 - RX0 + 60} height={30} fill="#2A4257" />
      <rect x={RX0 - 30} y={RY + 30} width={RX1 - RX0 + 60} height={14} fill="#050C12" opacity={0.5} />
      <rect x={RX0} y={RY + 8} width={(RX1 - RX0) * lit} height={14} fill={ICE} opacity={0.5} />
      {ticks}
      {labels ? (
        <g>
          <Kicker x={RX0} y={RY + 100} text="2005" fill={SNOW} anchor="middle" />
          <Kicker x={RX1} y={RY + 100} text="NOW" fill={SEC} anchor="middle" />
        </g>
      ) : null}
      {pts.length > 1 ? <polyline points={poly(pts)} fill="none" stroke={ICE} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" filter="url(#v149glow)" opacity={0.6} /> : null}
      {pts.length > 1 ? <polyline points={poly(pts)} fill="none" stroke={ICE_T} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" /> : null}
      {pts.length > 1 ? <circle cx={pts[pts.length - 1][0]} cy={pts[pts.length - 1][1]} r={12} fill={SNOW} /> : null}
    </g>
  );
};

const S7: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(3, 'five');
  const tx = lerp(40, -60, E((f - from) / dur));
  const ks = clamp01((f - (hit - S(0.16))) / S(0.16));
  const lit = f > hit ? D((f - hit) / S(0.9)) * 0.45 : 0;
  const mx = yearX(2005);
  return (
    <>
      <Bench tone="s7" horizon={0} cx={30} cy={55} />
      <Zoom s={2.0} cx={90} cy={RY} dx={tx}>
        <YearRuler lit={lit} labels={false} curve={0} />
        <g transform={`translate(${mx} ${RY}) scale(${lerp(1.6, 1, EASE.accel(ks))})`} opacity={ks}>
          <polygon points="0,0 -14,-26 14,-26" fill={SNOW} />
          <rect x={-3} y={-150} width={6} height={124} fill={SNOW} />
        </g>
      </Zoom>
      <g opacity={ks}>
        <Head y={560} lines={['2005']} size={190} />
      </g>
    </>
  );
};

const S7b: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from}) => {
  const hit = t(3, 'grew');
  const lab = rise(f, t(3, 'demand'));
  // the pull back from the 2005 end to the whole ruler, then the curve climbs on "grew"
  const kp = E((f - from) / S(0.55));
  const s = lerp(2.0, 1.0, kp);
  const cx = lerp(90, 515, kp);
  const dx = lerp(-60, 0, kp);
  const g = D((f - (hit - S(0.45))) / S(0.45));
  return (
    <>
      <Bench tone="s7b" horizon={1100} cx={70} cy={50} />
      <Zoom s={s} cx={cx} cy={RY} dx={dx}>
        <YearRuler lit={1} labels={false} curve={g} />
      </Zoom>
      {/* the year labels ride the ruler at their own size, held inside x 124 to 896 on every frame */}
      <Kicker x={Math.max(124, cx + dx + s * (RX0 - cx) - 58)} y={RY + 100} text="2005" fill={SNOW} />
      <g opacity={D((kp - 0.75) / 0.25)}>
        <Kicker x={Math.min(896, cx + dx + s * (RX1 - cx) + 44)} y={RY + 100} text="NOW" fill={SEC} anchor="end" />
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={470} lines={['AI DEMAND']} size={110} fill={ICE} />
        <Kicker y={536} text="ILLUSTRATIVE, NOT DATA" fill={BODY} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s8, the permit slot

const S8: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(4, 'permits');
  const lab = rise(f, t(4, 'large'));
  const s = lerp(1.0, 1.06, E((f - from) / dur));
  const bar = EASE.accel(clamp01((f - (hit - S(0.22))) / S(0.22)));
  const jolt = f > hit && f < hit + S(0.25) ? Math.sin((f - hit) * 2.2) * 6 * (1 - (f - hit) / S(0.25)) : 0;
  const slotX = 690;
  const beltY = 1000;
  const barY = beltY - 150; // the bar's underside: small cards pass under it, large ones can't
  const cards = [];
  const sec = (f - from) / FPS;
  const secHit = (hit - from) / FPS;
  const stopRight = slotX - 24;
  let queued = 0;
  // cards run left to right; once the bar is down the large ones queue against it, the small ones pass under it
  for (let i = 5; i >= 0; i--) {
    const big = i % 2 === 0;
    const w = big ? 170 : 90;
    const hgt = big ? 230 : 100;
    let x = -260 + i * 200 + sec * 150;
    const through = -260 + i * 200 + secHit * 150 + w > slotX + 10;
    if (big && !through && f >= hit) {
      const lim = stopRight - queued * (w + 30) - w;
      if (x > lim) x = lim;
      queued += 1;
    }
    const lift = big ? 14 : 0;
    cards.push(
      <g key={i}>
        <rect x={x + 16} y={beltY - hgt + 14} width={w} height={hgt} fill="#050C12" opacity={big ? 0.75 : 0.5} filter="url(#v149soft)" />
        <rect x={x} y={beltY - hgt - lift} width={w} height={hgt} rx={8} fill={big ? SNOW : '#8FA1AD'} stroke={big ? '#FFFFFF' : 'none'} strokeWidth={3} />
        <rect x={x + 16} y={beltY - hgt - lift + 20} width={w - 32} height={big ? 64 : 26} fill={big ? ICE_L : '#5E6F7C'} />
        {/* a large card carries a server rack mark; a small one a plain line */}
        {big ? [0, 1, 2].map((r) => <rect key={r} x={x + 30} y={beltY - hgt - lift + 110 + r * 30} width={w - 60} height={18} rx={3} fill="#5E6F7C" />) : <rect x={x + 14} y={beltY - hgt + 62} width={w * 0.55} height={8} fill="#5E6F7C" />}
      </g>,
    );
  }
  return (
    <>
      <Bench tone="s8" horizon={beltY} cx={55} cy={60} />
      <Zoom s={s} cx={slotX} cy={beltY - 160} dx={jolt}>
        <rect x={0} y={beltY} width={W} height={24} fill="#2A4257" />
        <rect x={0} y={beltY + 24} width={W} height={18} fill="#050C12" opacity={0.5} />
        {cards}
        {/* the counter with its slot mouth open to the belt */}
        <rect x={slotX} y={beltY - 360} width={320} height={360} fill="#34506A" />
        <rect x={slotX} y={beltY - 360} width={320} height={16} fill="#2A4257" />
        <rect x={slotX - 4} y={beltY - 250} width={28} height={250} fill="#050C12" opacity={0.8} />
        <rect x={slotX + 22} y={barY - 44} width={16} height={beltY - barY + 44} fill={SEC} />
        {/* the moratorium bar swings down across the slot mouth */}
        <g transform={`rotate(${lerp(-80, 0, bar)} ${slotX + 30} ${barY - 18})`}>
          <rect x={slotX - 150} y={barY - 36} width={200} height={36} rx={6} fill={RED} />
          <rect x={slotX - 150} y={barY - 36} width={200} height={10} rx={4} fill="#FF8C72" />
        </g>
      </Zoom>
      <Kicker y={400} text="PERMITS" fill={BODY} />
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={510} lines={['LARGE DATA', 'CENTERS']} size={96} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s9, the pause as a solid on a month floor, seen from high and wide

const S9: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(4, 'thirtieth');
  const lab = rise(f, t(4, 'twenty-eight'));
  const run0 = t(4, 'would');
  const ext = D((f - run0) / (hit - run0));
  const tx = lerp(10, -30, E((f - from) / dur));
  const c: Pj = {ox: 262, oy: 760, u: 38.5};
  const m0 = 14 / 31; // January 14th, the hearing: nothing runs before it is adopted
  const m1 = 18; // June 30th, 2028
  const xe = lerp(m0, m1, ext);
  const ticks = [];
  for (let m = 0; m <= 18; m++) {
    const a = pj(c, m, 0, 2.5);
    const b = pj(c, m, 0, m % 6 === 0 ? 3.3 : 2.9);
    ticks.push(<line key={m} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={m <= xe ? ICE : FIX} strokeWidth={4} />);
  }
  const floor = [pj(c, -0.5, 0, -0.4), pj(c, 19, 0, -0.4), pj(c, 19, 0, 2.5), pj(c, -0.5, 0, 2.5)];
  const st = pj(c, m0, 0, 2.5);
  const en = pj(c, m1, 0, 2.5);
  return (
    <>
      <Bench tone="s9" horizon={0} cx={50} cy={65} />
      <g transform={`translate(${tx} 0)`}>
        <polygon points={poly(floor)} fill="#2A4257" opacity={0.6} />
        {ticks}
        <Shadow c={c} x={m0} z={0} dx={Math.max(0.01, xe - m0)} dz={2} h={4} op={0.5} />
        {ext > 0.01 ? <Box c={c} x={m0} y={0} z={0} dx={xe - m0} dy={4} dz={2} col={ICEC} /> : null}
        {/* the start post at the hearing and the end post at June 30th, 2028 */}
        <line x1={st[0]} y1={st[1]} x2={st[0] - 40} y2={st[1] + 80} stroke={SNOW} strokeWidth={3} />
        <Kicker x={st[0] - 44} y={st[1] + 128} text="IF ADOPTED" fill={SNOW} anchor="start" />
        <g opacity={ext > 0.97 ? 1 : 0}>
          <line x1={en[0]} y1={en[1] + 40} x2={en[0]} y2={en[1] - 330} stroke={SNOW} strokeWidth={5} />
        </g>
      </g>
      <Kicker y={400} text="WOULD RUN THROUGH" fill={BODY} />
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={505} lines={['JUNE 30TH, 2028']} size={92} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s11, Sitka's one year bar, dashed: not final

const S11: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(5, 'ban');
  const full = t(5, 'year') + S(0.08);
  const ext = back((f - (full - S(0.6))) / S(0.6));
  const s = lerp(1.0, 1.15, D((f - from) / dur));
  const head = rise(f, t(5, 'one'));
  const x0 = 170;
  const step = 56;
  const x1 = x0 + 12 * step * clamp01(ext);
  const y = 860;
  return (
    <>
      <Bench tone="s11" horizon={760} cx={45} cy={68} />
      <Zoom s={s} cx={x0 + 340} cy={y}>
        <rect x={x0 - 10} y={y + 110} width={12 * step + 20} height={6} fill={FIX} />
        {Array.from({length: 13}).map((_, m) => (
          <rect key={m} x={x0 + m * step - 2} y={y + 110} width={4} height={22} fill={BIRCH} />
        ))}
        {/* the whole year drawn in one dashed style: approved on first reading, not final */}
        <rect x={x0} y={y} width={Math.max(0, x1 - x0)} height={84} fill={BIRCH} opacity={0.22} />
        <rect x={x0} y={y} width={Math.max(0, x1 - x0)} height={84} fill="none" stroke={BIRCH} strokeWidth={5} strokeDasharray="14 10" />
      </Zoom>
      <Kicker y={400} text="SITKA" fill={BIRCH} />
      <g opacity={head.op} transform={`translate(0 ${head.dy})`}>
        <Head y={515} lines={['ONE YEAR BAN']} size={100} />
      </g>
    </>
  );
};

// s11b, straight overhead on two pages: Fairbanks only introduced, Sitka approved on first reading
const S11b: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const st = t(5, 'reading');
  const ks = clamp01((f - (st - S(0.16))) / S(0.16));
  const drift = lerp(-12, 12, E((f - from) / dur));
  const page = (x: number, y: number, rot: number, key: string) => (
    <g key={key} transform={`rotate(${rot} ${x + 170} ${y + 230})`}>
      <rect x={x + 14} y={y + 18} width={340} height={460} fill="#050C12" opacity={0.6} filter="url(#v149soft)" />
      <rect x={x} y={y} width={340} height={460} fill="url(#v149paper)" />
      {[0, 1, 2, 3, 4, 5, 6].map((i) => (
        <rect key={i} x={x + 34} y={y + 60 + i * 34} width={260 - (i % 3) * 50} height={11} rx={3} fill="#8C9AA6" opacity={0.55} />
      ))}
    </g>
  );
  return (
    <>
      <Bench tone="s11b" horizon={0} cx={50} cy={55} />
      <g transform={`translate(${drift} 0)`}>
        {page(120, 600, -4, 'fb')}
        {page(560, 600, 3, 'sk')}
        {/* the Fairbanks page carries the stamp it got on December 17th */}
        <g transform="rotate(-12 290 900)">
          <rect x={136} y={860} width={308} height={84} rx={8} fill="#EEF3F8" fillOpacity={0.92} stroke={STAMP} strokeWidth={6} />
          <text x={290} y={918} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill={STAMP}>INTRODUCED</text>
        </g>
        {/* Sitka's stamp strikes on "reading", its border dashed: a first vote, not the last */}
        <g transform={`rotate(8 730 880) translate(730 880) scale(${lerp(1.7, 1, EASE.accel(ks))}) translate(-730 -880)`} opacity={ks}>
          <rect x={585} y={760} width={290} height={236} rx={10} fill="none" stroke="#8A7048" strokeWidth={7} strokeDasharray="18 10" />
          <text x={730} y={830} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#6E5836">FIRST</text>
          <text x={730} y={888} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#6E5836">READING</text>
          <text x={730} y={962} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52} fill={G0}>DEC 29TH</text>
        </g>
      </g>
      <Kicker x={130} y={540} text="FAIRBANKS" fill={ICE} />
      <Kicker x={590} y={540} text="SITKA" fill={BIRCH} />
    </>
  );
};

// ------------------------------------------------------------ s12, the ordinance page travels the calendar toward the hearing

const S12: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(6, 'set');
  const lab = rise(f, t(6, 'fairbanks'));
  const tx = lerp(24, -24, E((f - from) / dur));
  // the January strip, big and centred: 14 day tiles across x 152 to 928, hearing tile last
  const p = 56;
  const tw = 48;
  const x0 = 540 - (13 * p + tw + 16) / 2;
  const y = 900;
  const base = 40;
  const grow = back((f - (hit - S(0.3))) / S(0.3));
  const tiles = [];
  for (let d = 1; d <= 14; d++) {
    const x = x0 + (d - 1) * p;
    const h = d === 14 ? lerp(base, 330, grow) : base;
    const top = d === 14 ? lerpc('#3E6078', SNOW, grow) : '#3E6078';
    const front = d === 14 ? lerpc('#2A4257', '#DCE6EE', grow) : '#2A4257';
    tiles.push(
      <g key={d}>
        <rect x={x + 12} y={y + 6} width={tw} height={22} fill="#050C12" opacity={0.55} filter="url(#v149soft)" />
        <polygon points={poly([[x, y - h], [x + 16, y - h - 12], [x + tw + 16, y - h - 12], [x + tw, y - h]])} fill={top} />
        <rect x={x} y={y - h} width={tw} height={h} fill={front} />
      </g>,
    );
  }
  // the page rides the strip from the first days of January toward the hearing tile
  const k = D((f - from) / (hit - from));
  const px = lerp(x0 - 24, x0 + 12 * p + 2, k);
  const hop = Math.abs(Math.sin(k * Math.PI * 6)) * 28 * (1 - k);
  const py = y - base - 12 - 92 - hop;
  return (
    <>
      <Bench tone="s12" horizon={760} cx={50} cy={68} />
      <g transform={`translate(${tx} 0)`}>
        {tiles}
        <g transform={`translate(${px} ${py}) rotate(-6)`}>
          <rect x={6} y={8} width={76} height={94} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
          <rect x={0} y={0} width={76} height={94} fill={SNOW} />
          {[0, 1, 2].map((i) => (
            <rect key={i} x={10} y={14 + i * 12} width={56 - (i % 2) * 18} height={5} rx={2} fill="#8C9AA6" opacity={0.6} />
          ))}
          <rect x={10} y={58} width={56} height={12} fill={RED} />
        </g>
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={440} text="FAIRBANKS" fill={ICE} size={56} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ the film

const V149Block: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const from = shot.from;
  const dur = shot.dur;
  const end = from + dur;
  const f = frame;
  const t = mkT(film);
  const P = {f, t, from, dur};
  let body: React.ReactNode = null;
  if (id === 's1') body = <S1 {...P} />;
  else if (id === 's2') body = <S2 {...P} />;
  else if (id === 's3') body = <S3 {...P} />;
  else if (id === 's4') body = <S4 {...P} />;
  else if (id === 's5') body = <S5 {...P} />;
  else if (id === 's6') body = <S6 {...P} />;
  else if (id === 's7') body = <S7 {...P} />;
  else if (id === 's7b') body = <S7b {...P} />;
  else if (id === 's8') body = <S8 {...P} />;
  else if (id === 's9') body = <S9 {...P} />;
  else if (id === 's10') body = <S10 {...P} />;
  else if (id === 's11') body = <S11 {...P} />;
  else if (id === 's11b') body = <S11b {...P} />;
  else if (id === 's12') body = <S12 {...P} />;
  else if (id === 's13') body = <S13 {...P} end={end} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      {body}
      <Air f={f} />
      {/* repaint the caption band every frame: without damage here the browser reused a stale buffer under the caption card on alternate frames (f0404 to f0407 in silent_final) */}
      <rect x={0} y={1080} width={W} height={200} fill="#000000" opacity={0.004 + (f % 2) * 0.002} />
    </svg>
  );
};
export default V149Block;

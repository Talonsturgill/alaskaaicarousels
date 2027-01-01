import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AK_GEO_PATH, akProject} from '../../lib/akgeo';

// Deck Reel No.149, 2026-12-31: the Fairbanks data center moratorium, THE ORDINANCE BLOCK MODEL.
// Every shot is drawn here; the kit adds the grade, the ILLUSTRATION tag and the captions.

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
const STATION = [7, 14]; // tiles k: Jan 7th (k 7), Dec 31st (k 14)
const Strip: React.FC<{c: Pj; n?: number; lit7?: number}> = ({c, n = 29, lit7 = 0}) => {
  const tiles = [];
  for (let k = n - 1; k >= 0; k--) {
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
const Air: React.FC<{f: number; n?: number}> = ({f, n = 40}) => {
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
  s10: {wt: '#050B10', wb: '#050B10', fc: '#0B1722', fe: '#03070A'},
  s11: {wt: '#14110E', wb: '#1E1914', fc: '#6A5840', fe: '#2A2119'},
  s12: {wt: '#3A566E', wb: '#22364A', fc: '#0B1722', fe: '#050B10'},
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

// type helpers, every text inside x 120 to 900 and y 300 to 1100
const Kicker: React.FC<{x?: number; y: number; text: string; op?: number; fill?: string; size?: number}> = ({x = 130, y, text, op = 1, fill = SEC, size = 30}) => (
  <text x={x} y={y} fontFamily={MONO} fontWeight={700} fontSize={size} letterSpacing={2} fill={fill} opacity={op}>
    {text}
  </text>
);
const Head: React.FC<{x?: number; y: number; lines: string[]; size: number; op?: number; dy?: number; fill?: string; anchor?: 'start' | 'middle'}> = ({x = 126, y, lines, size, op = 1, dy = 0, fill = SNOW, anchor = 'start'}) => (
  <g opacity={op} transform={`translate(0 ${dy})`}>
    {lines.map((l, i) => (
      <text key={i} x={x} y={y + i * size * 1.02} fontFamily={SANS} fontWeight={800} fontSize={size} letterSpacing={-size * 0.02} fill={fill} textAnchor={anchor}>
        {l}
      </text>
    ))}
  </g>
);
const rise = (f: number, at: number, dur = 0.35) => ({op: D((f - at) / S(dur)), dy: (1 - D((f - at) / S(dur))) * 24});

// zoom the art around a point by a camera factor
const Zoom: React.FC<{s: number; cx: number; cy: number; dx?: number; dy?: number; children: React.ReactNode}> = ({s, cx, cy, dx = 0, dy = 0, children}) => (
  <g transform={`translate(${cx + dx} ${cy + dy}) scale(${s}) translate(${-cx} ${-cy})`}>{children}</g>
);

// ------------------------------------------------------------ the block shots (s1 and s13 share one station family)

const BLOCK_CAM: Pj = {ox: 519, oy: 884, u: 92};
const S1_C = {cx: 540, cy: 930};

const Header: React.FC<{op: number}> = ({op}) => <Kicker y={352} text="FAIRBANKS DATA CENTER MORATORIUM" op={op} fill={BODY} size={30} />;

const S1: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const k = (f - from) / dur;
  const s = lerp(1.0, 1.05, E(k));
  const lift0 = t(1, 'twenty-four') - S(0.32);
  const lift = back((f - lift0) / S(0.32));
  const cnt = rise(f, t(1, 'written'));
  return (
    <>
      <Bench tone="s1" horizon={620} cx={50} cy={60} />
      <Zoom s={s} cx={S1_C.cx} cy={S1_C.cy}>
        <Strip c={BLOCK_CAM} n={12} />
        <Block c={BLOCK_CAM} lift={lift} />
        <DashCube c={BLOCK_CAM} x={0.1} y={3.2 + Math.sin(f / 14) * 0.05} z={3.15} s={0.8} solid={0} />
      </Zoom>
      <Header op={1} />
      <g opacity={cnt.op} transform={`translate(0 ${cnt.dy})`}>
        <text x={124} y={548} fontFamily={SANS} fontWeight={800} fontSize={150} letterSpacing={-3} fill={SNOW}>
          23 <tspan fill={SEC} fontSize={96}>OF</tspan> 24
        </text>
        <Kicker y={608} text="WRITTEN COMMENTS" fill={ICE} size={32} />
      </g>
    </>
  );
};

const S13: React.FC<{f: number; t: T; from: number; dur: number; end: number}> = ({f, t, from, end}) => {
  const land = t(6, 'fourteenth');
  const settle0 = end - S(0.75);
  const kz = E((f - from) / (land - from));
  const ks = E((f - settle0) / S(0.72));
  const s = lerp(lerp(0.64, 0.68, kz), 1.0, ks);
  const dyCam = lerp(-40, 0, ks);
  // the 25th cube: dashed high, drops and turns solid on "fourteenth", lands on the JAN 14TH tile (top at y 0.6)
  const drop = clamp01((f - (land - S(0.42))) / S(0.42));
  const yy = lerp(3.2, 0.6, EASE.accel(drop));
  const bounce = f > land ? Math.sin(clamp01((f - land) / S(0.3)) * Math.PI) * 0.12 * (1 - clamp01((f - land) / S(0.3))) : 0;
  const solid = clamp01((f - (land - S(0.1))) / S(0.2));
  // loop: the landed cube fades back to the dashed state in the settle so the last frame meets frame 0
  const back0 = ks;
  const cubeY = lerp(yy + bounce, 3.2, back0);
  const cubeSolid = solid * (1 - back0);
  const lab = rise(f, t(6, 'hearing'));
  const flash = f > land ? Math.max(0, 1 - (f - land) / S(0.6)) : 0;
  return (
    <>
      <Bench tone="s13" horizon={620} cx={50} cy={60} />
      <Zoom s={s} cx={S1_C.cx} cy={S1_C.cy} dy={dyCam}>
        <Strip c={BLOCK_CAM} n={29} />
        <Block c={BLOCK_CAM} />
        {flash > 0 ? <ellipse cx={pj(BLOCK_CAM, 0.5, 0.6, 3.55)[0]} cy={pj(BLOCK_CAM, 0.5, 0.6, 3.55)[1]} rx={120} ry={60} fill={SNOW} opacity={0.35 * flash} filter="url(#v149glow)" /> : null}
        <DashCube c={BLOCK_CAM} x={0.1} y={cubeY} z={3.15} s={0.8} solid={cubeSolid} />
      </Zoom>
      <Header op={ks} />
      <g opacity={lab.op * (1 - ks)} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={430} text="PUBLIC HEARING" fill={ICE} size={34} />
        <Head y={556} lines={['JAN 14TH']} size={132} />
        <Kicker y={622} text="AFTER COMMITTEE ON JAN 7TH" fill={SEC} size={26} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s2 and s10, the map

const MapLayer: React.FC<{x: number; y: number; w: number; f: number; pins: {p: {lon: number; lat: number}; at: number; col: string; label: string; side?: number}[]; strokeW?: number; land?: string}> = ({x, y, w, f, pins, strokeW = 2, land = G2}) => {
  const s = w / 1000;
  return (
    <g>
      <path d={AK_GEO_PATH} transform={`translate(${x + 10} ${y + 14}) scale(${s})`} fill="#050C12" opacity={0.6} filter="url(#v149soft)" />
      <path d={AK_GEO_PATH} transform={`translate(${x} ${y}) scale(${s})`} fill={land} stroke={SEC} strokeWidth={strokeW / s} strokeOpacity={0.55} />
      {pins.map((pn, i) => {
        const [px, py] = akProject(pn.p.lon, pn.p.lat, {x, y, w});
        const k = clamp01((f - (pn.at - S(0.28))) / S(0.28));
        const drop = EASE.accel(k);
        const ring = f > pn.at ? clamp01((f - pn.at) / S(1.1)) : 0;
        const py2 = py - (1 - drop) * 150;
        return (
          <g key={i} opacity={k > 0 ? 1 : 0}>
            {ring > 0 ? <circle cx={px} cy={py} r={14 + ring * 90} fill="none" stroke={pn.col} strokeWidth={3} opacity={0.8 * (1 - ring)} /> : null}
            <ellipse cx={px} cy={py + 2} rx={12} ry={5} fill="#050C12" opacity={0.6 * drop} />
            <line x1={px} y1={py2} x2={px} y2={py2 - 46} stroke={pn.col} strokeWidth={4} />
            <circle cx={px} cy={py2 - 52} r={13} fill={pn.col} stroke={G0} strokeWidth={3} />
            <circle cx={px} cy={py} r={5} fill={pn.col} />
          </g>
        );
      })}
    </g>
  );
};

const MAP2 = {x: 70, y: 585, w: 940};

const S2: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const pinAt = t(1, 'fairbanks');
  const [fx, fy] = akProject(FB.lon, FB.lat, MAP2);
  const s = lerp(1.0, 1.1, E((f - from) / dur));
  const lab = rise(f, t(1, 'center'));
  const pinLab = D((f - pinAt) / S(0.3));
  return (
    <>
      <Bench tone="s2" horizon={0} cx={50} cy={62} />
      <Zoom s={s} cx={fx} cy={fy}>
        <MapLayer {...MAP2} f={f} pins={[{p: FB, at: pinAt, col: ICE, label: 'FAIRBANKS'}]} />
      </Zoom>
      <g opacity={pinLab}>
        <Kicker x={fx + 30} y={fy - 60} text="FAIRBANKS" fill={SNOW} size={30} />
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={352} text="PROPOSED" fill={ICE} size={32} />
        <Head y={440} lines={['DATA CENTER', 'MORATORIUM']} size={80} />
      </g>
    </>
  );
};

const S10: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const w = 1450;
  const f0 = akProject(FB.lon, FB.lat, {x: 0, y: 0, w});
  const s0 = akProject(SK.lon, SK.lat, {x: 0, y: 0, w});
  const k = E((f - from) / (t(5, 'sitka') - from + S(0.3)));
  // pan from Fairbanks toward Sitka: the map origin moves so the pair ends framed
  const tx = lerp(430 - f0[0], 700 - s0[0] - 40, k);
  const ty = lerp(640 - f0[1], 900 - s0[1], k);
  const M = {x: tx, y: ty, w};
  const [fx, fy] = akProject(FB.lon, FB.lat, M);
  const [sx, sy] = akProject(SK.lon, SK.lat, M);
  const lab = rise(f, t(5, 'radio'));
  const sLab = D((f - t(5, 'sitka')) / S(0.3));
  const clampX = (x: number, len: number) => Math.max(130, Math.min(890 - len * 19, x));
  return (
    <>
      <Bench tone="s10" horizon={0} cx={60} cy={62} />
      <MapLayer {...M} f={f} strokeW={2.5} land="#3A566E" pins={[{p: FB, at: from - S(1), col: ICE, label: 'FAIRBANKS'}, {p: SK, at: t(5, 'sitka'), col: BIRCH, label: 'SITKA'}]} />
      {fy > 330 && fy < 1080 ? <Kicker x={clampX(fx + 30, 9)} y={fy - 60} text="FAIRBANKS" fill={SNOW} size={30} /> : null}
      <g opacity={sLab}>
        <Kicker x={clampX(sx - 40, 5)} y={sy + 62} text="SITKA" fill={BIRCH} size={34} />
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={352} text="PER RAVEN RADIO, KCAW" fill={BIRCH} size={32} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s3, the 24 unpacked

const S3: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(1, 'backed');
  const tx = lerp(18, -18, E((f - from) / dur));
  const u = 56;
  const cubes = [];
  // front elevation with cabinet depth: two rows of 12 ice, the birch alone at the end of row 2
  for (let i = 0; i < 24; i++) {
    const row = i < 12 ? 0 : 1;
    const col = i < 12 ? i : i - 12;
    const birch = i === 23;
    const gx = 142 + col * (u + 6) + (birch ? 14 : 0);
    const gy = 860 + row * (u + 40);
    const st = from + S(0.03) * i * 0.35;
    const k = back((f - st) / (hit - st));
    const sx0 = 540 + (rnd(i) - 0.5) * 240;
    const sy0 = 760 + (rnd(i + 40) - 0.5) * 160;
    const x = lerp(sx0, gx, k);
    const y = lerp(sy0, gy, k);
    const d = u * 0.32;
    const cTop = birch ? BIRCH_T : ICE_T;
    const cFront = birch ? BIRCH : ICE;
    const cSide = birch ? BIRCH_L : ICE_L;
    cubes.push(
      <g key={i} transform={`translate(${tx} 0)`}>
        <rect x={x + 6} y={y + u - 4} width={u + d} height={14} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <polygon points={poly([[x, y], [x + d, y - d], [x + u + d, y - d], [x + u, y]])} fill={cTop} />
        <polygon points={poly([[x + u, y], [x + u + d, y - d], [x + u + d, y + u - d], [x + u, y + u]])} fill={cSide} />
        <rect x={x} y={y} width={u} height={u} fill={cFront} />
      </g>,
    );
  }
  const a = rise(f, t(1, 'pause'));
  const b = rise(f, t(1, 'opposed'));
  return (
    <>
      <Bench tone="s3" horizon={760} cx={50} cy={70} />
      <Kicker y={352} text="FAIRBANKS DATA CENTER MORATORIUM" op={1} fill={SEC} size={26} />
      <Kicker y={420} text="23 OF 24 WRITTEN COMMENTS" fill={ICE} size={32} />
      <g opacity={a.op} transform={`translate(0 ${a.dy})`}>
        <Head y={540} lines={['SUPPORTED THE', 'MORATORIUM']} size={66} />
      </g>
      <g opacity={b.op} transform={`translate(0 ${b.dy})`}>
        <Head y={700} lines={['OR OPPOSED DATA CENTERS']} size={48} fill={ICE} />
      </g>
      {cubes}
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
  const stampOp = ks;
  const shake = f > hit && f < hit + S(0.2) ? Math.sin((f - hit) * 2.4) * 4 * (1 - (f - hit) / S(0.2)) : 0;
  const tab = D((f - rev) / S(0.35));
  const lines = [];
  for (let i = 0; i < 11; i++) {
    const w = 520 - (rnd(i + 7) * 180) * (i % 4 === 3 ? 1.6 : 0.5);
    lines.push(<rect key={i} x={250} y={640 + i * 34} width={w} height={11} rx={3} fill="#8C9AA6" opacity={0.55} />);
  }
  return (
    <>
      <Bench tone="s4" horizon={0} cx={45} cy={50} />
      <Zoom s={s} cx={540} cy={760} dx={shake}>
        <g transform="rotate(-3 540 760)">
          <rect x={206} y={420} width={660} height={1340} fill="#050C12" opacity={0.6} filter="url(#v149soft)" transform="translate(18 22)" />
          <rect x={196} y={410} width={660} height={1340} fill="url(#v149paper)" />
          <text x={250} y={476} fontFamily={MONO} fontWeight={700} fontSize={24} letterSpacing={2} fill="#4A5A68">FAIRBANKS NORTH STAR BOROUGH</text>
          <text x={250} y={546} fontFamily={SANS} fontWeight={800} fontSize={44} fill={G0}>DATA CENTER</text>
          <text x={250} y={596} fontFamily={SANS} fontWeight={800} fontSize={44} fill={G0}>MORATORIUM</text>
          {lines}
          {/* the REVISED tab folds out of the right margin */}
          <g transform={`translate(${856} ${500}) scale(${tab} 1)`} opacity={tab > 0 ? 1 : 0}>
            <rect x={0} y={0} width={44} height={150} fill={ICE} />
          </g>
          <g transform={`rotate(-9 540 880) translate(540 880) scale(${stampS}) translate(-540 -880)`} opacity={stampOp}>
            <rect x={330} y={830} width={420} height={104} rx={10} fill="none" stroke={RED} strokeWidth={8} />
            <text x={540} y={902} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={54} letterSpacing={4} fill={RED}>INTRODUCED</text>
          </g>
        </g>
      </Zoom>
      <g opacity={tab}>
        <Kicker y={352} text="REVISED ORDINANCE 2026-42" fill={SNOW} size={32} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s5, the calendar strip from straight overhead

const S5: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(2, 'seventeenth');
  const tx = lerp(24, -24, E((f - from) / dur));
  const lab = rise(f, S(11.85)); // the plan's label time, after the tile rises
  const up = back((f - (hit - S(0.3))) / S(0.3));
  const tiles = [];
  const cols = ['THU', 'FRI', 'SAT', 'SUN', 'MON', 'TUE', 'WED'];
  const x0 = 172;
  const y0 = 560;
  const p = 106;
  const sz = 92;
  for (let d = 0; d < 29; d++) {
    const r = Math.floor(d / 7);
    const c = d % 7;
    const x = x0 + c * p;
    const y = y0 + r * p;
    const first = d === 0;
    const last = d === 28;
    const station = d === 14 || d === 21;
    const h = first ? 6 + up * 16 : last ? 26 : station ? 14 : 6;
    const fill = first ? lerpc('#2A4257', ICE_T, up) : last ? SNOW : station ? SPRUCE_T : '#2A4257';
    tiles.push(
      <g key={d}>
        <rect x={x + h * 0.7} y={y + h * 0.9} width={sz} height={sz} fill="#050C12" opacity={0.55} filter="url(#v149soft)" />
        <rect x={x} y={y} width={sz} height={sz} rx={4} fill={fill} />
      </g>,
    );
  }
  const j = [x0 + 0 * p, y0 + 4 * p];
  return (
    <>
      <Bench tone="s5" horizon={0} cx={50} cy={55} />
      <g transform={`translate(${tx} 0)`}>
        {cols.map((c, i) => (
          <text key={c} x={x0 + i * p + sz / 2} y={y0 - 22} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={22} fill={SEC}>{c}</text>
        ))}
        {tiles}
        <text x={x0 + sz / 2} y={y0 + sz / 2 + 12} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={34} fill={up > 0.5 ? G0 : SEC}>17</text>
        <text x={j[0] + sz / 2} y={j[1] + sz / 2 + 12} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={34} fill={G0}>14</text>
        {/* the 25th cube in plan: a dashed square offset from its dotted shadow */}
        <rect x={j[0] + 30} y={j[1] - 28 + Math.sin(f / 12) * 3} width={sz} height={sz} fill="none" stroke={SNOW} strokeWidth={3} strokeDasharray="9 7" />
        <text x={j[0] + sz + 48} y={j[1] + sz / 2 + 12} fontFamily={MONO} fontWeight={700} fontSize={30} fill={SNOW}>JAN 14TH HEARING</text>
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={400} text="INTRODUCED" fill={ICE} size={34} />
        <Head y={490} lines={['DEC 17TH']} size={88} />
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
  const spines = [];
  const xs = [150, 250, 350, 470, 610, 720, 820];
  for (let i = 0; i < xs.length; i++) {
    const main = i === 3;
    const w = main ? 130 : 88 + rnd(i) * 10;
    const hgt = main ? 560 : 460 + rnd(i + 4) * 80;
    const y = 1080 - hgt - (main ? lift * 150 : 0);
    spines.push(
      <g key={i}>
        <rect x={xs[i] + 10} y={y + 12} width={w} height={hgt} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <rect x={xs[i]} y={y} width={w} height={hgt} rx={6} fill={main ? '#2D4A60' : i % 2 ? '#1E3344' : '#243B4E'} />
        <rect x={xs[i] + 12} y={y + 40} width={w - 24} height={6} fill={main ? ICE : SEC} opacity={main ? 0.9 : 0.25} />
        {main ? (
          <g>
            <text transform={`translate(${xs[i] + w / 2 + 14} ${y + 90}) rotate(90)`} fontFamily={SANS} fontWeight={800} fontSize={40} fill={SNOW} opacity={0.35 + lab.op * 0.65}>COMPREHENSIVE PLAN</text>
            {/* the LAST UPDATED tab swings out as the binder lifts */}
            <g transform={`translate(${xs[i] + w} ${y + 330}) rotate(${lerp(-90, 0, D((f - hit) / S(0.45)))})`}>
              <rect x={0} y={0} width={170} height={54} rx={6} fill={SNOW} />
              <text x={14} y={36} fontFamily={MONO} fontWeight={700} fontSize={22} fill={G0}>LAST UPDATED</text>
            </g>
          </g>
        ) : null}
      </g>,
    );
  }
  // dust falls off the binder's top edge when it lifts
  const dust = [];
  if (f > hit - S(0.1)) {
    for (let i = 0; i < 26; i++) {
      const tt = (f - hit) / FPS + rnd(i) * 0.2;
      if (tt < 0) continue;
      const x = 470 + rnd(i + 3) * 130 + Math.sin(tt * 3 + i) * 12;
      const y = 1080 - 560 - 150 + tt * tt * 260 + rnd(i + 9) * 20;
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
        {dust}
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={352} text="THE BOROUGH'S OWN PLAN" fill={ICE} size={32} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s7 and s7b, the year ruler and the curve

const RX0 = 160;
const RX1 = 880;
const yearX = (y: number) => lerp(RX0, RX1, (y - 2005) / 21);
const Ruler: React.FC<{y: number; lit: number}> = ({y, lit}) => {
  const ticks = [];
  for (let yr = 2005; yr <= 2026; yr++) {
    const x = yearX(yr);
    const on = (yr - 2005) / 21 <= lit;
    ticks.push(<rect key={yr} x={x - 2} y={y - (yr % 5 === 0 ? 40 : 22)} width={4} height={yr % 5 === 0 ? 40 : 22} fill={on ? ICE : FIX} />);
  }
  return (
    <g>
      <rect x={RX0 - 30} y={y} width={RX1 - RX0 + 60} height={30} fill="#2A4257" />
      <rect x={RX0 - 30} y={y + 30} width={RX1 - RX0 + 60} height={14} fill="#050C12" opacity={0.5} />
      <rect x={RX0} y={y + 8} width={(RX1 - RX0) * lit} height={14} fill={ICE} opacity={0.5} />
      {ticks}
    </g>
  );
};

const S7: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(3, 'five');
  const tx = lerp(60, 0, E((f - from) / dur));
  const ks = clamp01((f - (hit - S(0.16))) / S(0.16));
  const lit = f > hit ? D((f - hit) / S(0.8)) : 0;
  const mx = yearX(2005);
  return (
    <>
      <Bench tone="s7" horizon={0} cx={30} cy={55} />
      <g transform={`translate(${tx} 0) translate(540 760) scale(1.0) translate(-540 -760)`}>
        <Ruler y={860} lit={lit} />
        <g transform={`translate(${mx} ${860}) scale(${lerp(1.6, 1, EASE.accel(ks))})`} opacity={ks}>
          <polygon points="0,0 -22,-40 22,-40" fill={SNOW} />
          <rect x={-4} y={-230} width={8} height={192} fill={SNOW} />
        </g>
        <g opacity={ks}>
          <text x={mx - 24} y={520} fontFamily={SANS} fontWeight={800} fontSize={150} letterSpacing={-3} fill={SNOW}>2005</text>
          <text x={mx + 20} y={580} fontFamily={MONO} fontWeight={700} fontSize={30} fill={ICE}>PLAN</text>
        </g>
      </g>
      <Kicker y={352} text="LAST UPDATED" fill={SEC} size={30} />
    </>
  );
};

const S7b: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(3, 'grew');
  const lab = rise(f, t(3, 'demand'));
  const tilt = lerp(40, -20, E((f - from) / dur));
  const g = clamp01((f - (hit - S(0.5))) / S(0.5));
  const pts: [number, number][] = [];
  const N = 40;
  for (let i = 0; i <= N * D(g); i++) {
    const u = i / N;
    pts.push([lerp(300, 880, u), 900 - Math.pow(u, 3.2) * 520]);
  }
  // the insert: the last years of the ruler at twice the scale
  const x0 = -1300;
  const ticks = [];
  for (let yr = 2014; yr <= 2026; yr++) {
    const x = x0 + (yr - 2005) * 96;
    ticks.push(<rect key={yr} x={x - 3} y={900 - (yr % 5 === 0 ? 56 : 30)} width={6} height={yr % 5 === 0 ? 56 : 30} fill={ICE} />);
  }
  return (
    <>
      <Bench tone="s7b" horizon={1100} cx={70} cy={50} />
      <g transform={`translate(0 ${tilt})`}>
        <rect x={0} y={900} width={W} height={40} fill="#2A4257" />
        <rect x={0} y={910} width={W} height={18} fill={ICE} opacity={0.5} />
        {ticks}
        {pts.length > 1 ? <polyline points={poly(pts)} fill="none" stroke={ICE} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" filter="url(#v149glow)" opacity={0.6} /> : null}
        {pts.length > 1 ? <polyline points={poly(pts)} fill="none" stroke={ICE_T} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" /> : null}
        {pts.length > 1 ? <circle cx={pts[pts.length - 1][0]} cy={pts[pts.length - 1][1]} r={12} fill={SNOW} /> : null}
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={470} lines={['AI DEMAND']} size={96} fill={ICE} />
        <Kicker y={530} text="ILLUSTRATIVE, NOT DATA" fill={SEC} size={26} />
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
  const slotX = 700;
  const beltY = 900;
  const cards = [];
  const sec = (f - from) / FPS;
  // cards run left to right; big ones stop at the bar once it is down, small ones pass under it
  for (let i = 0; i < 7; i++) {
    const big = i % 2 === 0;
    const w = big ? 150 : 84;
    const hgt = big ? 190 : 96;
    let x = -200 + i * 190 + sec * 150;
    const stopAt = slotX - 60 - w - (i % 3) * 8;
    if (big && bar > 0.99 && x > stopAt - 30 && x < slotX + 40) x = Math.min(x, stopAt - (Math.floor(i / 2) % 2) * 0);
    if (big && x > slotX - w - 50 && x < slotX + 80 && bar > 0.99) x = stopAt;
    cards.push(
      <g key={i}>
        <rect x={x + 8} y={beltY - hgt + 10} width={w} height={hgt} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <rect x={x} y={beltY - hgt} width={w} height={hgt} rx={6} fill={big ? '#DCE6EE' : '#9FB0BB'} />
        <rect x={x + 14} y={beltY - hgt + 18} width={w - 28} height={big ? 56 : 26} fill={big ? ICE_L : '#5E6F7C'} />
        <rect x={x + 14} y={beltY - hgt + (big ? 92 : 56)} width={w * 0.55} height={8} fill="#5E6F7C" />
        {big ? <rect x={x + 14} y={beltY - hgt + 112} width={w * 0.7} height={8} fill="#5E6F7C" /> : null}
      </g>,
    );
  }
  return (
    <>
      <Bench tone="s8" horizon={beltY} cx={55} cy={60} />
      <Zoom s={s} cx={slotX} cy={beltY - 120} dx={jolt}>
        <rect x={0} y={beltY} width={W} height={24} fill="#2A4257" />
        <rect x={0} y={beltY + 24} width={W} height={18} fill="#050C12" opacity={0.5} />
        {cards}
        {/* the counter with its slot */}
        <rect x={slotX} y={beltY - 330} width={300} height={330} fill={G2} />
        <rect x={slotX} y={beltY - 330} width={300} height={16} fill="#2A4257" />
        <rect x={slotX - 6} y={beltY - 230} width={20} height={230} fill="#050C12" opacity={0.7} />
        {/* the moratorium bar drops across the slot */}
        <rect x={slotX - 40} y={lerp(beltY - 760, beltY - 250, bar)} width={28} height={250} fill={RED} />
        <rect x={slotX - 40} y={lerp(beltY - 760, beltY - 250, bar)} width={28} height={10} fill="#FF8C72" />
      </Zoom>
      <Kicker y={352} text="PERMITS" fill={SEC} size={30} />
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={470} lines={['LARGE DATA', 'CENTERS ONLY']} size={84} />
      </g>
      <Kicker y={1090} text="ILLUSTRATIVE" fill={FIX} size={22} />
    </>
  );
};

// ------------------------------------------------------------ s9, the volume to June 30th, 2028

const MX = (m: number) => 188 + m * 36; // months from December 31st, 2026 (NOW)
const S9: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(4, 'thirtieth');
  const lab = rise(f, t(4, 'twenty-eight'));
  const run0 = t(4, 'run');
  const ext = D((f - run0) / (hit - run0));
  const tx = lerp(20, -20, E((f - from) / dur));
  const endM = 18;
  const xe = lerp(MX(0), MX(endM), ext);
  const y = 820;
  const h = 130;
  const d = 60;
  const ticks = [];
  for (let m = 0; m <= 19; m++) {
    const x = MX(m);
    const yearMark = m === 0 || m === 12;
    ticks.push(<rect key={m} x={x - 2} y={y + h + 24} width={4} height={yearMark ? 34 : 18} fill={x <= xe + 1 ? ICE : FIX} />);
  }
  return (
    <>
      <Bench tone="s9" horizon={700} cx={50} cy={65} />
      <g transform={`translate(${tx} 0)`}>
        <rect x={MX(0) - 10} y={y + h + 20} width={MX(19) - MX(0) + 20} height={6} fill={FIX} />
        {ticks}
        <text x={MX(0)} y={y + h + 100} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={26} fill={SEC}>NOW</text>
        <text x={MX(12)} y={y + h + 100} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={26} fill={SEC}>2028</text>
        {/* the cabinet oblique volume */}
        <polygon points={poly([[MX(0) + 30, y + h + 16], [xe + 30 + d * 0.6, y + h + 16], [xe + d * 0.6 + 60, y + h - 6], [MX(0) + 60, y + h - 6]])} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <polygon points={poly([[MX(0), y], [MX(0) + d, y - d * 0.6], [xe + d, y - d * 0.6], [xe, y]])} fill={ICE_T} />
        <rect x={MX(0)} y={y} width={Math.max(0, xe - MX(0))} height={h} fill={ICE} />
        <polygon points={poly([[xe, y], [xe + d, y - d * 0.6], [xe + d, y + h - d * 0.6], [xe, y + h]])} fill={ICE_L} />
        <g opacity={ext > 0.98 ? 1 : 0}>
          <rect x={MX(endM) - 2} y={y - 90} width={4} height={90 + h + 60} fill={SNOW} />
        </g>
      </g>
      <Kicker y={352} text="IN EFFECT THROUGH" fill={SEC} size={30} />
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Head y={480} lines={['JUNE 30TH, 2028']} size={76} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s11, Sitka's shorter, open ended bar

const S11: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(5, 'ban');
  const ext = back((f - (hit - S(0.55))) / S(0.55));
  const s = lerp(1.0, 1.08, E((f - from) / dur));
  const ord = rise(f, t(5, 'first'));
  const st = t(5, 'reading');
  const ks = clamp01((f - (st - S(0.16))) / S(0.16));
  const d29 = rise(f, t(5, 'twenty-ninth'));
  const x0 = 180;
  const x1 = x0 + 12 * 52 * ext;
  const y = 860;
  return (
    <>
      <Bench tone="s11" horizon={760} cx={45} cy={68} />
      <Zoom s={s} cx={x0 + 300} cy={y}>
        <rect x={x0 - 10} y={y + 100} width={12 * 52 + 40} height={6} fill={FIX} />
        {Array.from({length: 13}).map((_, m) => (
          <rect key={m} x={x0 + m * 52 - 2} y={y + 100} width={4} height={m % 6 === 0 ? 30 : 16} fill={x0 + m * 52 <= x1 + 1 ? BIRCH : FIX} />
        ))}
        <rect x={x0 + 16} y={y + 20} width={Math.max(0, x1 - x0 - 40)} height={70} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <rect x={x0} y={y} width={Math.max(0, x1 - x0 - 50)} height={70} fill={BIRCH} />
        <rect x={x0} y={y} width={Math.max(0, x1 - x0 - 50)} height={12} fill={BIRCH_T} />
        {/* the open, dashed far end: not final */}
        {ext > 0.3 ? <rect x={x1 - 50} y={y} width={50} height={70} fill="none" stroke={BIRCH} strokeWidth={4} strokeDasharray="10 8" /> : null}
        <rect x={x0 - 3} y={y - 30} width={6} height={150} fill={SNOW} opacity={d29.op} />
      </Zoom>
      <g opacity={ord.op} transform={`translate(0 ${ord.dy})`}>
        <Kicker y={352} text="SITKA ORD 26-32" fill={BIRCH} size={32} />
        <Head y={462} lines={['ONE YEAR BAN']} size={90} />
      </g>
      <g transform={`rotate(-6 520 640) translate(520 640) scale(${lerp(1.6, 1, EASE.accel(ks))}) translate(-520 -640)`} opacity={ks}>
        <rect x={270} y={590} width={500} height={96} rx={10} fill="none" stroke={BIRCH} strokeWidth={7} />
        <text x={520} y={656} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} letterSpacing={3} fill={BIRCH}>FIRST READING</text>
      </g>
      <g opacity={d29.op} transform={`translate(0 ${d29.dy})`}>
        <Kicker y={1062} text="DEC 29TH, PER KCAW" fill={SNOW} size={30} />
      </g>
    </>
  );
};

// ------------------------------------------------------------ s12, the strip toward the hearing, cabinet front view

const S12: React.FC<{f: number; t: T; from: number; dur: number}> = ({f, t, from, dur}) => {
  const hit = t(6, 'set');
  const lab = rise(f, t(6, 'fairbanks'));
  const tx = lerp(30, -30, E((f - from) / dur));
  const x0 = 132;
  const p = 52;
  const y = 900;
  // tiles from January 1st to January 14th
  const tiles = [];
  for (let d = 1; d <= 14; d++) {
    const x = x0 + (d - 1) * p;
    const h = d === 14 ? 120 : d === 7 ? 56 : 18;
    const lit = d === 7 ? D((f - hit) / S(0.3)) : 0;
    const top = d === 14 ? SNOW : d === 7 ? lerpc(SPRUCE_T, ICE_T, lit) : '#2A4257';
    const front = d === 14 ? '#DCE6EE' : d === 7 ? lerpc(SPRUCE, ICE, lit) : POOL;
    tiles.push(
      <g key={d}>
        <rect x={x + 10} y={y + 4} width={44} height={16} fill="#050C12" opacity={0.5} filter="url(#v149soft)" />
        <polygon points={poly([[x, y - h], [x + 14, y - h - 10], [x + 58, y - h - 10], [x + 44, y - h]])} fill={top} />
        <rect x={x} y={y - h} width={44} height={h} fill={front} />
      </g>,
    );
  }
  const puckX = lerp(x0 - 40, x0 + 6 * p + 22, D((f - from) / (hit - from)));
  return (
    <>
      <Bench tone="s12" horizon={760} cx={50} cy={68} />
      <g transform={`translate(${tx} 0)`}>
        {tiles}
        <circle cx={puckX} cy={y - 56 - 34} r={20} fill={ICE_T} />
        <circle cx={puckX} cy={y - 56 - 34} r={32} fill={ICE} opacity={0.25} filter="url(#v149glow)" />
        <text x={x0 + 6 * p + 22} y={y + 60} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={26} fill={SEC}>JAN 7TH</text>
        <text x={x0 + 13 * p + 22} y={y + 60} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={26} fill={SNOW}>JAN 14TH</text>
        <rect x={x0 + 13 * p + 4} y={y - 120 - 110 + Math.sin(f / 12) * 4} width={40} height={40} fill="none" stroke={SNOW} strokeWidth={3} strokeDasharray="7 6" />
      </g>
      <g opacity={lab.op} transform={`translate(0 ${lab.dy})`}>
        <Kicker y={400} text="COMMITTEE OF THE WHOLE FIRST" fill={ICE} size={30} />
        <Head y={500} lines={['JAN 7TH']} size={96} />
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
  else if (id === 's12') body = <S12 {...P} />;
  else if (id === 's13') body = <S13 {...P} end={end} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      {body}
      <Air f={f} />
    </svg>
  );
};
export default V149Block;

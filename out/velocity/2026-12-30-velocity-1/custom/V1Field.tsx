// 2026-12-30-velocity-1, round 2: FIELD SEASON, LOW SUN. Every shot is drawn here, keyed by shot_id.
// Times are the room's locked word times (room/voice_timing.json), in seconds of the film.
// No land shape is drawn anywhere: no map, no globe. Every text plate is 48 px or more, light on dark.
import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const MOSS = '#5E6B3A', PEAT = '#3B2F25', LICHEN = '#C9C08A', SLATE = '#8FA3AD', ORANGE = '#D9622B';
const THAW = '#5A4632', FROZEN = '#6E7A80', INKD = '#15120D', PAPER = '#EEE9DA', CREAM = '#F4EFD8';
const SANS = "Inter, 'DejaVu Sans', sans-serif";

// locked word times (s)
const T = {
  eighteen: 0.15, measured: 1.31, wet: 1.99, ground: 2.41, alaska: 3.07, canada: 4.15, years: 5.09,
  spots: 7.40, stood: 8.02,
  of3: 9.59, line: 10.31, place: 11.27, nasa: 12.39, radar: 12.75, overhead: 13.53,
  check: 15.87, tune: 16.31, satellites: 17.49, see: 17.83, above: 18.41,
  over: 19.827, thousand: 21.816, readings: 22.314, one: 23.308, dataset: 24.054,
  maps: 26.0, alaskas: 26.7, ground2: 27.46, checked: 28.24, stood2: 29.4, end: 32.2,
};

const E = (x: number) => EASE.standard(clamp01(x));
const ramp = (t: number, a: number, d: number) => E((t - a) / d);
function rng(seed: number) {
  let s = seed >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) >>> 0;
    let t = s;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// pin mode (captions off in the pin's film copy): the wordless hero for the Pinterest pin
let PIN = false;
// ---------- text plates: 48 px or more, cream on near black ----------
const Plate: React.FC<{x: number; y: number; text: string; k: number; size?: number; anchor?: 'start' | 'middle' | 'end'; fill?: string; color?: string}> =
  ({x, y, text, k, size = 54, anchor = 'start', fill = INKD, color = CREAM}) => {
    if (k <= 0 || PIN) return null;
    const w = text.length * size * 0.64 + 52;
    const h = size + 34;
    const x0 = anchor === 'start' ? x : anchor === 'middle' ? x - w / 2 : x - w;
    return (
      <g opacity={k} transform={`translate(0 ${(1 - k) * 16})`}>
        <rect x={x0} y={y} width={w} height={h} rx={14} fill={fill} opacity={0.94} />
        <text x={x0 + w / 2} y={y + h / 2 + size * 0.36} textAnchor="middle" fontFamily={SANS} fontWeight={800}
          fontSize={size} letterSpacing={1.5} fill={color}>{text}</text>
      </g>
    );
  };

// the ILLUSTRATION tag, drawn by the film itself at 48 px (kit tag is off)
const Tag: React.FC = () => (
  <g>
    <rect x={460} y={250} width={440} height={70} rx={35} fill={INKD} opacity={0.9} />
    <text x={680} y={302} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} letterSpacing={2} fill={CREAM}>ILLUSTRATION</text>
  </g>
);

// ---------- ground seen from above ----------
type Spot = {x: number; y: number; r: number; c: string; rot: number; rx: number};
function tundraSpots(seed: number, n: number, w: number, h: number): Spot[] {
  const r = rng(seed);
  const cs = ['#56633A', '#525E37', '#5E6A3D', '#4C5733', '#636B40', '#4F4532', '#5E6B3A'];
  const out: Spot[] = [];
  for (let i = 0; i < n; i++) out.push({x: r() * w, y: r() * h, r: 30 + r() * 90, c: cs[Math.floor(r() * cs.length)], rot: r() * 180, rx: 0.5 + r() * 0.5});
  return out;
}
const SPOTS = tundraSpots(11, 95, W, H);
const LICH = tundraSpots(23, 45, W, H).map((s) => ({...s, r: 8 + s.r * 0.18}));
const TILES = [-1, 0, 1].flatMap((i) => [-1, 0, 1].map((j) => [i * W, j * H]));
const TILES5 = [-2, -1, 0, 1, 2].flatMap((i) => [-2, -1, 0, 1, 2].map((j) => [i * W, j * H]));
// wide country: ponds in the far ground (no coastline, no place)
const LAKES = (() => {
  const r = rng(61);
  return Array.from({length: 60}, () => ({x: -2000 + r() * 5000, y: -3000 + r() * 7600, rx: 30 + r() * 110, ry: 20 + r() * 60, rot: r() * 180}));
})();

const Tundra: React.FC<{lakes?: boolean}> = ({lakes = false}) => (
  <g>
    <rect x={-2400} y={-4000} width={W + 4800} height={H + 8000} fill="#4E5A33" />
    {(lakes ? TILES5 : TILES).map(([dx, dy], ti) => (
      <g key={ti} transform={`translate(${dx} ${dy})`}>
        {SPOTS.map((s, i) => (
          <g key={i} transform={`rotate(${s.rot} ${s.x} ${s.y})`}>
            <ellipse cx={s.x + s.r * 0.35} cy={s.y + s.r * 0.3} rx={s.r} ry={s.r * s.rx} fill="#2A2419" opacity={0.18} />
            <ellipse cx={s.x} cy={s.y} rx={s.r} ry={s.r * s.rx} fill={s.c} />
            <ellipse cx={s.x - s.r * 0.25} cy={s.y - s.r * 0.2 * s.rx} rx={s.r * 0.55} ry={s.r * 0.45 * s.rx} fill="#8C9152" opacity={0.12} />
          </g>
        ))}
        {LICH.map((s, i) => <circle key={'l' + i} cx={s.x} cy={s.y} r={s.r} fill={LICHEN} opacity={0.3} />)}
      </g>
    ))}
    {lakes && LAKES.map((l, i) => (
      <ellipse key={'k' + i} cx={l.x} cy={l.y} rx={l.rx} ry={l.ry} transform={`rotate(${l.rot} ${l.x} ${l.y})`} fill={SLATE} stroke="#3B4A52" strokeWidth={5} />
    ))}
  </g>
);

// the technician's spot at the centre, and the other seventeen teams' spots (eighteen flags in all)
const HOME = {x: 540, y: 760};
const SITES = (() => {
  const r = rng(7);
  const out: {x: number; y: number}[] = [];
  let guard = 0;
  while (out.length < 17 && guard++ < 5000) {
    const a = r() * Math.PI * 2, d = 520 + r() * 900;
    const p = {x: HOME.x + Math.cos(a) * d * 0.42, y: HOME.y + Math.sin(a) * d * 1.25 * 0.42};
    if (out.every((q) => Math.hypot(q.x - p.x, q.y - p.y) > 140)) out.push(p);
  }
  return out;
})();
const PTS = [{x: HOME.x + 40, y: HOME.y - 60}, ...SITES];

const FlagTop: React.FC<{x: number; y: number; k: number; s?: number; lit?: number}> = ({x, y, k, s = 1, lit = 0}) => {
  if (k <= 0) return null;
  return (
    <g transform={`translate(${x} ${y}) scale(${s * (0.5 + 0.5 * k)})`} opacity={Math.min(1, k * 1.4)}>
      <ellipse cx={18} cy={12} rx={30} ry={10} fill="#16120C" opacity={0.4} />
      <circle cx={0} cy={0} r={9} fill="#E7E2C6" />
      <path d="M 0 0 L 44 -14 L 40 16 Z" fill={lit > 0 ? ORANGE : CREAM} stroke={INKD} strokeWidth={3} />
      {lit > 0 && <circle cx={0} cy={0} r={46 + 10 * lit} fill="none" stroke={ORANGE} strokeWidth={7} opacity={lit} />}
    </g>
  );
};

// steel thaw probe from above, low sun shadow to the lower right
const ProbeTop: React.FC<{x: number; y: number}> = ({x, y}) => (
  <g>
    <line x1={x} y1={y} x2={x + 200} y2={y + 130} stroke="#211C14" strokeWidth={12} opacity={0.45} strokeLinecap="round" />
    <circle cx={x} cy={y} r={18} fill="#2E2A22" opacity={0.6} />
    <line x1={x - 56} y1={y - 9} x2={x + 56} y2={y + 9} stroke="#C9CDD0" strokeWidth={14} strokeLinecap="round" />
    <circle cx={x} cy={y} r={12} fill="#9EA4A8" stroke="#E6E9EB" strokeWidth={3} />
  </g>
);

// a person from above: hood and shoulders, one arm to the probe handle
const PersonTop: React.FC<{x: number; y: number}> = ({x, y}) => (
  <g transform={`translate(${x} ${y})`}>
    <ellipse cx={30} cy={30} rx={70} ry={40} fill="#16120C" opacity={0.35} />
    <ellipse cx={0} cy={0} rx={62} ry={40} fill="#2A2620" />
    <ellipse cx={-8} cy={-4} rx={30} ry={28} fill="#3A342A" stroke={LICHEN} strokeWidth={4} />
    <path d="M 40 -10 L 96 -36" stroke="#2A2620" strokeWidth={18} strokeLinecap="round" />
  </g>
);

// ---------- side view pieces ----------
function Sky({sunX, sunY, dark = 0}: {sunX: number; sunY: number; dark?: number}) {
  return (
    <g>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={SLATE} />
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#3E4C57" opacity={dark} />
      <circle cx={sunX} cy={sunY} r={300} fill="#F3E7BE" opacity={0.18} />
      <circle cx={sunX} cy={sunY} r={130} fill="#F6EDC9" opacity={0.3} />
      <circle cx={sunX} cy={sunY} r={46} fill="#FBF4DA" />
    </g>
  );
}

// field technician, side view, back lit by a low sun from the left, facing right
const Tech: React.FC<{x: number; y: number; s?: number; push?: number; look?: number}> = ({x, y, s = 1, push = 0, look = 0}) => {
  const dip = push * 26;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={70} cy={4} rx={200} ry={18} fill="#16120C" opacity={0.45} />
      <path d={`M -30 0 L -18 ${-190 + dip} L 18 ${-190 + dip} L 34 0 Z`} fill="#1B1A17" />
      <rect x={-44} y={-14} width={46} height={16} rx={6} fill="#141310" />
      <rect x={16} y={-14} width={50} height={16} rx={6} fill="#141310" />
      <g transform={`translate(0 ${dip}) rotate(${8 + push * 10 - look * 8} 0 -190)`}>
        <path d="M -58 -180 C -70 -260 -60 -360 -20 -400 L 30 -400 C 70 -360 76 -260 62 -180 Z" fill="#2A2620" />
        <path d="M -58 -180 C -70 -260 -60 -360 -20 -400 L -8 -400 C -40 -350 -46 -260 -40 -180 Z" fill={LICHEN} opacity={0.35} />
        <g transform={`rotate(${-look * 42} 6 -410)`}>
          <ellipse cx={6} cy={-436} rx={44} ry={50} fill="#262219" />
          <path d="M -36 -440 C -36 -480 -6 -490 10 -488" stroke={LICHEN} strokeWidth={6} fill="none" opacity={0.6} />
          <ellipse cx={30} cy={-430} rx={16} ry={24} fill="#5A4A3A" />
        </g>
        <path d={`M 20 -360 C 70 -330 96 -300 110 -${270 - push * 10}`} stroke="#2A2620" strokeWidth={30} fill="none" strokeLinecap="round" />
      </g>
      <g transform={`translate(0 ${push * 70})`}>
        <line x1={120} y1={-262} x2={120} y2={30} stroke="#B9BEC2" strokeWidth={9} />
        <line x1={80} y1={-266} x2={160} y2={-266} stroke="#D7DBDE" strokeWidth={14} strokeLinecap="round" />
      </g>
    </g>
  );
};

const TUSS = Array.from({length: 14}, (_, i) => ({x: i * 90 - 20, y: 1150 + (i % 3) * 40, c: i % 2 ? '#56623A' : '#3F4A2C'}));
const LOW = (() => {
  const r = rng(17);
  return Array.from({length: 26}, (_, i) => ({x: r() * W, y: 1300 + (i / 26) * 640 + r() * 30, rx: 60 + (i / 26) * 140 + r() * 40, c: i % 3 ? '#46512F' : (i % 2 ? '#56623A' : '#323A23')}));
})();
function SideGround({horizon = 780}: {horizon?: number}) {
  return (
    <g>
      <path d={`M -100 ${horizon} C 200 ${horizon - 40} 420 ${horizon - 10} 620 ${horizon - 25} C 820 ${horizon - 40} 1000 ${horizon} 1200 ${horizon - 20} L 1200 2000 L -100 2000 Z`} fill="#4C5732" />
      <path d={`M -100 ${horizon + 60} C 300 ${horizon + 50} 700 ${horizon + 80} 1200 ${horizon + 60} L 1200 2000 L -100 2000 Z`} fill="#424C2C" />
      {Array.from({length: 9}, (_, i) => <path key={'sp' + i} d={`M ${60 + i * 125} ${horizon - 22 + (i % 3) * 6} l 10 -60 l 10 60 Z`} fill="#2F3A26" opacity={0.8} />)}
      {TUSS.map((u, i) => <ellipse key={i} cx={u.x} cy={u.y} rx={80} ry={36} fill={u.c} />)}
      <rect x={-100} y={1240} width={W + 200} height={800} fill="#3A4228" />
      {LOW.map((u, i) => <ellipse key={'lo' + i} cx={u.x} cy={u.y} rx={u.rx} ry={u.rx * 0.38} fill={u.c} />)}
    </g>
  );
}

// a reading bar on a plate: a label and a fill that runs to v
const ReadBar: React.FC<{x: number; y: number; w: number; label: string; v: number; color: string; k: number}> = ({x, y, w, label, v, color, k}) => {
  if (k <= 0) return null;
  return (
    <g opacity={k}>
      <rect x={x} y={y} width={w} height={150} rx={16} fill={INKD} opacity={0.94} />
      <text x={x + 26} y={y + 64} fontFamily={SANS} fontWeight={800} fontSize={48} letterSpacing={1} fill={CREAM}>{label}</text>
      <rect x={x + 26} y={y + 90} width={w - 52} height={34} rx={8} fill="#3A352C" />
      <rect x={x + 26} y={y + 90} width={(w - 52) * clamp01(v)} height={34} rx={8} fill={color} />
    </g>
  );
};

// ---------- s1-a and s6-b: one technician at one spot (frame 0 and the payoff share this frame) ----------
function OneSpot({t, payoff}: {t: number; payoff: boolean}) {
  const z = payoff ? lerp(1.04, 1.0, E((t - 26.87) / 1.2)) : lerp(1.0, 1.04, E(t / 1.9));
  let push = 0;
  if (!payoff) push = ramp(t, T.measured - 0.3, 0.3) - ramp(t, T.measured + 0.25, 0.45);
  else push = ramp(t, T.stood2 - 0.3, 0.3) - ramp(t, T.stood2 + 0.3, 0.6);
  const teamsK = payoff ? 0 : ramp(t, T.eighteen, 0.3);
  const wetK = payoff ? 0 : ramp(t, T.wet - 0.15, 0.3);
  const fade = payoff ? 1 - ramp(t, 31.3, 0.6) : 1;
  const mapK = payoff ? ramp(t, 26.87, 0.3) * fade : 0;
  const ok = payoff ? ramp(t, T.checked, 0.35) * fade : 0;
  const pix = payoff ? ramp(t, 26.87, 0.4) * fade : 0;
  return (
    <g>
      <g transform={`translate(400 1000) scale(${z}) translate(-400 -1000)`}>
        <Sky sunX={150} sunY={640} />
        <SideGround />
        {pix > 0 && <path d="M 330 1050 L 840 1050 L 930 1120 L 240 1120 Z" fill={ORANGE} opacity={0.3 * pix} />}
        <Tech x={360} y={1090} s={1.05} push={push} />
      </g>
      <Plate x={120} y={360} text="18 FIELD TEAMS" k={teamsK} size={58} />
      <ReadBar x={500} y={480} w={400} label="SOIL WATER" v={0.62 * wetK} color={LICHEN} k={wetK} />
      {payoff && (
        <g>
          <ReadBar x={500} y={360} w={400} label="MAP PIXEL" v={0.62} color={ORANGE} k={mapK} />
          <ReadBar x={500} y={525} w={400} label="HER READING" v={0.62} color={LICHEN} k={mapK} />
          {ok > 0 && (
            <g opacity={ok}>
              <circle cx={420} cy={420} r={58} fill={LICHEN} />
              <path d="M 392 422 L 414 446 L 452 394" stroke={INKD} strokeWidth={13} fill="none" strokeLinecap="round" strokeLinejoin="round"
                strokeDasharray={120} strokeDashoffset={120 * (1 - ok)} />
            </g>
          )}
        </g>
      )}
    </g>
  );
}

// ---------- s1-b: crane up from her spot, the other teams' flags land ----------
function CraneUp({t, from, dur}: {t: number; from: number; dur: number}) {
  const s = lerp(1.7, 1.0, E((t - from) / dur));
  const flagAt = (i: number) => T.alaska + (i * (T.canada - T.alaska)) / 16;
  const eachK = ramp(t, T.years, 0.3);
  return (
    <g>
      <g transform={`translate(${HOME.x} ${HOME.y}) scale(${s}) translate(${-HOME.x} ${-HOME.y})`}>
        <Tundra />
        <ProbeTop x={HOME.x} y={HOME.y} />
        <PersonTop x={HOME.x - 110} y={HOME.y + 40} />
        <FlagTop x={PTS[0].x} y={PTS[0].y} k={1} s={1.2 / s} />
        {SITES.map((p, i) => {
          const k = clamp01((t - flagAt(i) + 0.06) / 0.2);
          return <FlagTop key={i} x={p.x} y={p.y} k={k} s={1.2 / s} />;
        })}
      </g>
      <Plate x={120} y={1000} text="ONE FLAG, ONE TEAM" k={eachK} size={52} />
    </g>
  );
}

// ---------- s2-a and s3-a: the wide country, only the spots are known ----------
function Wide({t, from, dur, swath}: {t: number; from: number; dur: number; swath: boolean}) {
  const s = swath ? lerp(0.32, 0.30, E((t - from) / dur)) : lerp(1.0, 0.32, E((t - from) / dur));
  const dim = swath ? 1 : ramp(t, T.spots - 0.1, 0.35);
  const unK = swath ? 0 : ramp(t, T.stood, 0.3);
  const c = swath ? lerp(-900, 60, E((t - from) / (T.line - from))) : -9999;
  const lit = swath ? ramp(t, T.line - 0.05, 0.3) : 0;
  const swK = swath ? ramp(t, T.of3, 0.3) : 0;
  const inBand = (p: {x: number; y: number}) => Math.abs((p.x - HOME.x) * 0.5 - (p.y - HOME.y) * 0.866 - c) < 230;
  const mid = swath ? 'v1m2' : 'v1m1';
  const tf = `translate(${HOME.x} ${HOME.y}) scale(${s}) translate(${-HOME.x} ${-HOME.y})`;
  return (
    <g>
      <defs>
        <mask id={mid}>
          <rect x={-3000} y={-3000} width={8000} height={8000} fill="white" />
          {PTS.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={120} fill="black" />)}
        </mask>
        <linearGradient id="v1fade" gradientUnits="userSpaceOnUse" x1={0} y1={460} x2={0} y2={600}>
          <stop offset="0" stopColor="black" />
          <stop offset="1" stopColor="white" />
        </linearGradient>
        <mask id="v1below" maskUnits="userSpaceOnUse" x={-200} y={-200} width={W + 400} height={H + 400}>
          <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="url(#v1fade)" />
        </mask>
      </defs>
      <g transform={tf}>
        <Tundra lakes />
        <rect x={-3000} y={-3000} width={8000} height={8000} fill="#0E0D0A" opacity={0.52 * dim} mask={`url(#${mid})`} />
        {PTS.map((p, i) => dim > 0 && <circle key={'r' + i} cx={p.x} cy={p.y} r={120} fill="none" stroke={CREAM} strokeWidth={9} opacity={0.85 * dim} />)}
      </g>
      {swath && (
        <g mask="url(#v1below)">
          <g transform={tf}>
            <g transform={`translate(${HOME.x} ${HOME.y}) rotate(-60)`}>
              <rect x={c - 230} y={-4000} width={460} height={8000} fill={ORANGE} opacity={0.3} />
              <line x1={c - 230} y1={-4000} x2={c - 230} y2={4000} stroke={ORANGE} strokeWidth={10} opacity={0.9} />
              <line x1={c + 230} y1={-4000} x2={c + 230} y2={4000} stroke={ORANGE} strokeWidth={10} opacity={0.9} />
            </g>
          </g>
        </g>
      )}
      <g transform={tf}>
        {PTS.map((p, i) => <FlagTop key={i} x={p.x} y={p.y} k={1} s={1.2 / s} lit={swath && inBand(p) ? lit : 0} />)}
      </g>
      <Plate x={120} y={360} text="UNMEASURED GROUND" k={unK} size={56} />
      <Plate x={120} y={360} text="RADAR SWATH" k={swK} size={58} fill="#3A1B0C" />
    </g>
  );
}

// symmetric airplane planform seen from below; one half and its mirror
const PLANE_HALF = 'M 0 -150 C 10 -146 16 -128 17 -100 L 18 -20 L 170 30 L 172 52 L 18 26 L 14 100 L 66 126 L 66 142 L 0 132 Z';
const PlaneBelow: React.FC<{x: number; y: number; s?: number; rot?: number}> = ({x, y, s = 1, rot = 90}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d={PLANE_HALF} fill="#232A30" />
    <path d={PLANE_HALF} fill="#232A30" transform="scale(-1 1)" />
    <rect x={-7} y={-10} width={14} height={40} rx={4} fill={ORANGE} />
  </g>
);

// ---------- s3-b: under the flight, she looks up at the plane ----------
function Flight({t, from, dur}: {t: number; from: number; dur: number}) {
  const px = lerp(-180, 1260, clamp01((t - from) / dur));
  const py = 565;
  const beam = ramp(t, T.radar - 0.15, 0.3);
  const look = ramp(t, T.overhead - 0.3, 0.4);
  const nasaK = ramp(t, T.nasa, 0.3);
  const tilt = lerp(30, 0, E((t - from) / dur));
  return (
    <g>
      <g transform={`translate(0 ${tilt})`}>
        <Sky sunX={140} sunY={980} />
        {beam > 0 && <path d={`M ${px - 10} ${py + 20} L ${px - 260} 1050 L ${px + 240} 1050 L ${px + 10} ${py + 20} Z`} fill={ORANGE} opacity={0.24 * beam} />}
        <SideGround horizon={1010} />
        {beam > 0 && <path d={`M ${px - 290} 1035 L ${px + 270} 1035 L ${px + 330} 1105 L ${px - 350} 1105 Z`} fill={ORANGE} opacity={0.4 * beam} />}
        <PlaneBelow x={px} y={py} s={0.62} />
        <Tech x={380} y={1090} s={0.85} look={look} />
      </g>
      <Plate x={120} y={360} text="NASA AIRBORNE RADAR" k={nasaK} size={54} fill="#3A1B0C" />
    </g>
  );
}

// ---------- s4-a: the check, the radar estimate tuned to the ground reading ----------
function Check({t, from, dur}: {t: number; from: number; dur: number}) {
  const groundV = 0.6;
  const radarV = lerp(0.9, groundV, ramp(t, T.tune - 0.3, 0.3));
  const k1 = ramp(t, from, 0.25);
  const k2 = ramp(t, T.check - 0.25, 0.25);
  const drift = lerp(0, -30, E((t - from) / dur));
  const sayK = ramp(t, from + 0.05, 0.3);
  return (
    <g>
      <g transform={`translate(0 ${drift})`}>
        <g transform="translate(0 -300)"><Tundra /></g>
        <ProbeTop x={760} y={1060} />
        <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#0E0D0A" opacity={0.38} />
      </g>
      <Plate x={120} y={360} text="THE AUTHORS SAY" k={sayK} size={52} />
      <ReadBar x={120} y={560} w={780} label="RADAR ESTIMATE" v={radarV} color={ORANGE} k={k1} />
      <ReadBar x={120} y={760} w={780} label="GROUND READING" v={groundV} color={LICHEN} k={k2} />
    </g>
  );
}

// symmetric satellite: body and two panels
const Satellite: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[-1, 1].map((d) => (
      <g key={d} transform={`scale(${d} 1)`}>
        <line x1={36} y1={0} x2={60} y2={0} stroke="#B9BEC2" strokeWidth={6} />
        <rect x={60} y={-34} width={150} height={68} fill="#2F4A5A" stroke="#D7DBDE" strokeWidth={4} />
        {[1, 2].map((j) => <line key={j} x1={60 + j * 50} y1={-34} x2={60 + j * 50} y2={34} stroke="#D7DBDE" strokeWidth={3} />)}
      </g>
    ))}
    <rect x={-36} y={-44} width={72} height={88} rx={8} fill="#C9CDD0" stroke="#5B6166" strokeWidth={4} />
    <circle cx={0} cy={48} r={14} fill="#5B6166" />
  </g>
);

const WETC = ['#3F5A4E', '#55704F', '#7C8A55', '#A89F68', '#6E8A6A'];
const GRID = (() => {
  const r = rng(91);
  return Array.from({length: 25}, (_, i) => ({i, gx: i % 5, gy: Math.floor(i / 5), c: WETC[Math.floor(r() * WETC.length)], d: r()}));
})();

// ---------- s4-b: the satellite and its pixels over the ground ----------
function Pixels({t, from, dur}: {t: number; from: number; dur: number}) {
  const sx = lerp(150, 930, clamp01((t - (T.satellites - 0.6)) / 2.0));
  const fill = (d: number) => ramp(t, T.see - 0.1 + d * 0.3, 0.2);
  const labK = ramp(t, T.above, 0.3);
  const crane = lerp(40, 0, E((t - from) / dur));
  return (
    <g>
      <g transform={`translate(0 ${crane})`}>
        <Sky sunX={980} sunY={760} dark={0.35} />
        <SideGround horizon={820} />
        <path d={`M ${sx - 10} 600 L 260 880 L 820 880 L ${sx + 10} 600 Z`} fill={CREAM} opacity={0.12} />
        {GRID.map((g) => {
          const y0 = 880 + g.gy * 60, y1 = y0 + 60;
          const wTop = 560 + g.gy * 90, wBot = wTop + 90;
          const xa = 540 - wTop / 2 + (g.gx * wTop) / 5, xb = 540 - wTop / 2 + ((g.gx + 1) * wTop) / 5;
          const xc = 540 - wBot / 2 + ((g.gx + 1) * wBot) / 5, xd = 540 - wBot / 2 + (g.gx * wBot) / 5;
          const k = fill(g.d);
          return <path key={g.i} d={`M ${xa} ${y0} L ${xb} ${y0} L ${xc} ${y1} L ${xd} ${y1} Z`} fill={g.c} fillOpacity={0.92 * k} stroke={CREAM} strokeWidth={3} strokeOpacity={0.7} />;
        })}
        <Satellite x={sx} y={600} s={0.9} />
      </g>
      <Plate x={120} y={360} text="SATELLITE PIXELS" k={labK} size={56} />
    </g>
  );
}

// ---------- s5-a: the soil column fills with readings, the count lands on its words ----------
const LAYERS = [
  {name: 'MOSS', y0: 600, y1: 660, c: '#55623A'},
  {name: 'PEAT', y0: 660, y1: 790, c: PEAT},
  {name: 'THAWED', y0: 790, y1: 950, c: THAW},
  {name: 'FROZEN', y0: 950, y1: 2000, c: FROZEN},
];
const COLM = (() => {
  const r = rng(31);
  return Array.from({length: 160}, () => ({x: 130 + r() * 820, y: 620 + r() * 340, d: r()}));
})();
function Column({t, from, dur}: {t: number; from: number; dur: number}) {
  const push = lerp(1.0, 1.06, E((t - from) / dur));
  const countK = ramp(t, T.thousand - 0.2, 0.2);
  const pop = countK > 0 ? 1 + 0.08 * Math.max(0, 1 - Math.abs(t - T.thousand) / 0.25) : 1;
  const r = rng(77);
  const ice = Array.from({length: 30}, () => ({x: 60 + r() * 960, y: 975 + r() * 280, w: 30 + r() * 110}));
  const tufts = Array.from({length: 40}, (_, i) => ({x: i * 28 + r() * 20, h: 20 + r() * 40}));
  return (
    <g>
      <g transform={`translate(540 800) scale(${push}) translate(-540 -800)`}>
        <rect x={-100} y={-100} width={W + 200} height={720} fill={SLATE} />
        <rect x={-100} y={-100} width={W + 200} height={720} fill="url(#v1sun)" />
        {LAYERS.map((l) => <rect key={l.name} x={-100} y={l.y0} width={W + 200} height={l.y1 - l.y0} fill={l.c} />)}
        {ice.map((s, i) => <line key={i} x1={s.x} y1={s.y} x2={s.x + s.w} y2={s.y + 4} stroke="#B8C6CC" strokeWidth={5} opacity={0.5} strokeLinecap="round" />)}
        <line x1={-100} y1={950} x2={W + 100} y2={950} stroke="#C8D4D8" strokeWidth={3} strokeDasharray="14 10" opacity={0.7} />
        {tufts.map((s, i) => <path key={'t' + i} d={`M ${s.x} 610 q 8 ${-s.h} 18 0`} fill="#6E7A44" />)}
        <line x1={760} y1={520} x2={760} y2={940} stroke="#C2C7CB" strokeWidth={12} />
        <line x1={708} y1={520} x2={812} y2={520} stroke="#E0E3E6" strokeWidth={18} strokeLinecap="round" />
        {COLM.map((m, i) => {
          const at = T.over + m.d * (T.thousand - T.over - 0.1);
          const k = clamp01((t - at) / 0.15);
          if (k <= 0) return null;
          return <circle key={i} cx={m.x} cy={m.y} r={8 * k} fill={LICHEN} stroke={INKD} strokeWidth={2} />;
        })}
      </g>
      {countK > 0 && (
        <g opacity={countK} transform={`translate(510 445) scale(${pop}) translate(-510 -445)`}>
          <rect x={120} y={370} width={780} height={150} rx={22} fill={INKD} opacity={0.94} />
          <text x={510} y={478} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={96} letterSpacing={2} fill={CREAM}>OVER 385,000</text>
        </g>
      )}
    </g>
  );
}

// ---------- s5-b: the readings gather into one open dataset, stamped on its word ----------
function Dataset({t, from, dur}: {t: number; from: number; dur: number}) {
  const gather = (d: number) => E((t - (from + d * (T.one - from - 0.25))) / 0.25);
  const sheetK = ramp(t, from, 0.2);
  const sk = clamp01((t - (T.dataset - 0.12)) / 0.12); // the stamp falls and lands exactly on "dataset"
  const sScale = lerp(1.5, 1.0, sk);
  const r = rng(53);
  const marks = Array.from({length: 60}, (_, i) => ({x0: -60 + r() * 200, y0: 600 + r() * 500, row: i % 10, col: Math.floor(i / 10) % 5, d: r()}));
  const drift = lerp(0, -24, E((t - from) / dur));
  return (
    <g>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={PEAT} />
      <g transform={`translate(${drift} 0)`}>
        {Array.from({length: 30}, (_, i) => <ellipse key={i} cx={(i * 137) % 1100} cy={240 + ((i * 211) % 1100)} rx={90} ry={40} fill="#4A3B2E" opacity={0.6} />)}
      </g>
      <g opacity={sheetK}>
        <rect x={150} y={560} width={720} height={540} rx={10} fill="#1A1610" opacity={0.4} transform="translate(16 16)" />
        <rect x={150} y={560} width={720} height={540} rx={10} fill={PAPER} />
        <rect x={150} y={560} width={720} height={100} rx={10} fill="#2F4A5A" />
        <text x={510} y={629} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={52} letterSpacing={2} fill={CREAM}>SCIENTIFIC DATA</text>
        {Array.from({length: 10}, (_, i) => <line key={i} x1={190} y1={700 + i * 40} x2={830} y2={700 + i * 40} stroke="#C9C2AE" strokeWidth={3} />)}
        {marks.map((m, i) => {
          const k = gather(m.d);
          const tx = 254 + m.col * 128, ty = 700 + m.row * 40 - 10;
          return <circle key={i} cx={lerp(m.x0, tx, k)} cy={lerp(m.y0, ty, k)} r={9} fill={k >= 1 ? MOSS : LICHEN} stroke={INKD} strokeWidth={2} />;
        })}
      </g>
      <g>
        <rect x={120} y={370} width={780} height={150} rx={22} fill={INKD} opacity={0.94} />
        <text x={510} y={478} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={96} letterSpacing={2} fill={CREAM}>OVER 385,000</text>
      </g>
      {sk > 0 && (
        <g opacity={Math.min(1, sk * 2)} transform={`translate(510 890) rotate(-6) scale(${sScale})`}>
          <rect x={-300} y={-110} width={600} height={220} rx={14} fill={PAPER} opacity={0.92} />
          <rect x={-300} y={-110} width={600} height={220} rx={14} fill="none" stroke="#8A2E12" strokeWidth={9} />
          <text x={0} y={-18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} letterSpacing={2} fill="#8A2E12">PUBLISHED</text>
          <text x={0} y={62} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={56} letterSpacing={1} fill="#8A2E12">DECEMBER 30TH</text>
        </g>
      )}
    </g>
  );
}

// ---------- s6-a: the satellite map tile lands on her own spot ----------
function TileLand({t, from, dur}: {t: number; from: number; dur: number}) {
  const land = E((t - from) / (T.maps - from));
  const sc = lerp(2.6, 1.0, land);
  const op = Math.min(1, 0.25 + land);
  const mapK = ramp(t, T.alaskas, 0.3);
  const cam = lerp(1.0, 1.12, E((t - from) / dur));
  const ring = clamp01((t - T.maps) / 0.3);
  const cell = 110;
  return (
    <g>
      <g transform={`translate(${HOME.x} ${HOME.y}) scale(${cam}) translate(${-HOME.x} ${-HOME.y})`}>
        <Tundra />
        <ProbeTop x={HOME.x} y={HOME.y} />
        <PersonTop x={HOME.x - 110} y={HOME.y + 40} />
        <FlagTop x={PTS[0].x} y={PTS[0].y} k={1} s={1.2} />
        <g transform={`translate(${HOME.x} ${HOME.y}) scale(${sc}) translate(${-HOME.x} ${-HOME.y})`} opacity={op}>
          {GRID.map((g) => (
            <rect key={g.i} x={HOME.x - 2.5 * cell + g.gx * cell} y={HOME.y - 2.5 * cell + g.gy * cell} width={cell} height={cell}
              fill={g.i === 12 ? ORANGE : g.c} fillOpacity={g.i === 12 ? 0.42 : 0.55} stroke={CREAM} strokeWidth={4} />
          ))}
        </g>
        {ring > 0 && ring < 1 && <rect x={HOME.x - cell / 2 - 30 * ring} y={HOME.y - cell / 2 - 30 * ring} width={cell + 60 * ring} height={cell + 60 * ring} fill="none" stroke={ORANGE} strokeWidth={9 * (1 - ring)} />}
      </g>
      <Plate x={120} y={1010} text="SATELLITE MAP" k={mapK} size={56} />
    </g>
  );
}

const V1Field: React.FC<Props> = ({film, shot, frame}) => {
  PIN = (film as any)?.kit?.captions === false;
  const t = frame / FPS;
  const from = shot.from / FPS, dur = shot.dur / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  if (id === 's1-a') body = <OneSpot t={t} payoff={false} />;
  else if (id === 's6-b') body = <OneSpot t={t} payoff />;
  else if (id === 's1-b') body = <CraneUp t={t} from={from} dur={dur} />;
  else if (id === 's2-a') body = <Wide t={t} from={from} dur={dur} swath={false} />;
  else if (id === 's3-a') body = <Wide t={t} from={from} dur={dur} swath />;
  else if (id === 's3-b') body = <Flight t={t} from={from} dur={dur} />;
  else if (id === 's4-a') body = <Check t={t} from={from} dur={dur} />;
  else if (id === 's4-b') body = <Pixels t={t} from={from} dur={dur} />;
  else if (id === 's5-a') body = <Column t={t} from={from} dur={dur} />;
  else if (id === 's5-b') body = <Dataset t={t} from={from} dur={dur} />;
  else if (id === 's6-a') body = <TileLand t={t} from={from} dur={dur} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v1sun" cx="0.15" cy="0.9" r="0.9">
          <stop offset="0" stopColor="#F3E7BE" stopOpacity={0.55} />
          <stop offset="1" stopColor="#F3E7BE" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="v1cloud">
          <stop offset="0" stopColor="#141A1E" stopOpacity={0.26} />
          <stop offset="0.6" stopColor="#141A1E" stopOpacity={0.2} />
          <stop offset="1" stopColor="#141A1E" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="v1low" x1="0" y1="0" x2="1" y2="0.3">
          <stop offset="0" stopColor="#F6EBC4" stopOpacity={0.12} />
          <stop offset="0.6" stopColor="#F6EBC4" stopOpacity={0} />
          <stop offset="1" stopColor="#1A2228" stopOpacity={0.14} />
        </linearGradient>
      </defs>
      {body}
      {/* cloud shadows drifting over the land on a field day */}
      {Array.from({length: 5}, (_, i) => {
        const x = ((i * 520 + t * (120 + i * 22)) % 2000) - 500;
        const y = ((i * 610 + t * (70 + i * 12)) % 2600) - 400;
        return <ellipse key={'cs' + i} cx={x} cy={y} rx={420 + i * 60} ry={260 + i * 40} fill="url(#v1cloud)" />;
      })}
      <rect x={0} y={0} width={W} height={H} fill="url(#v1low)" />
      {!PIN && <Tag />}
    </svg>
  );
};
export default V1Field;

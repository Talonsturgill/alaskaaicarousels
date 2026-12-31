// 2026-12-30-velocity-1: FIELD SEASON, LOW SUN. Every shot of the film is drawn here, keyed by shot_id.
// Times are the room's locked word times (voice_timing.json), in seconds of the film.
import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const MOSS = '#5E6B3A', PEAT = '#3B2F25', LICHEN = '#C9C08A', SLATE = '#8FA3AD', ORANGE = '#D9622B';
const THAW = '#5A4632', FROZEN = '#6E7A80', INKD = '#1E1A15', PAPER = '#EEE9DA';
const SANS = "Inter, 'DejaVu Sans', sans-serif";
const SERIFF = "Fraunces, 'DejaVu Serif', Georgia, serif";

// word times (s)
const T = {
  alaska: 1.03, soil: 2.57, readings: 2.91, now: 3.25, one2: 4.61,
  eighteen: 6.54, field: 7.01, teams: 7.24, twentyfour: 9.67, gather: 10.71, them: 11.18,
  line: 12.87, place: 13.79, nasa: 15.21, radar: 15.55, flights: 16.05, overhead: 16.43,
  authors: 18.28, it: 18.90, calibrate: 19.26, satellite: 21.3, sensing: 22.14, algorithms: 22.54,
  past: 25.78, tuning: 27.14, models: 28.16,
  th30: 30.03, open: 32.61, anyone: 33.05, end: 35.35,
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

// ---------- shared pieces ----------
const Label: React.FC<{x: number; y: number; text: string; t: number; at: number; size?: number; anchor?: 'start' | 'middle' | 'end'; color?: string; alpha?: number}> =
  ({x, y, text, t, at, size = 50, anchor = 'start', color = LICHEN, alpha = 1}) => {
    const k = ramp(t, at, 0.3) * alpha;
    if (k <= 0) return null;
    return (
      <g opacity={k} transform={`translate(0 ${(1 - k) * 14})`}>
        <text x={x} y={y} fontFamily={SANS} fontWeight={800} fontSize={size} letterSpacing={1.5} textAnchor={anchor}
          fill={color} stroke={INKD} strokeWidth={7} strokeOpacity={0.55} paintOrder="stroke">{text}</text>
      </g>
    );
  };

// tundra seen from above, hand scale
type Spot = {x: number; y: number; r: number; c: string; rot: number; rx: number};
function tundraSpots(seed: number, n: number, w: number, h: number): Spot[] {
  const r = rng(seed);
  const cs = ['#56633A', '#525E37', '#5E6A3D', '#4C5733', '#636B40', '#4F4532', '#5E6B3A'];
  const out: Spot[] = [];
  for (let i = 0; i < n; i++) {
    out.push({x: r() * w, y: r() * h, r: 30 + r() * 90, c: cs[Math.floor(r() * cs.length)], rot: r() * 180, rx: 0.5 + r() * 0.5});
  }
  return out;
}
const SPOTS = tundraSpots(11, 95, W, H);
const LICH = tundraSpots(23, 45, W, H).map((s) => ({...s, r: 8 + s.r * 0.18}));

const Tundra: React.FC<{shadow?: boolean}> = ({shadow = true}) => (
  <g>
    <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="#4E5A33" />
    {SPOTS.map((s, i) => (
      <g key={i} transform={`rotate(${s.rot} ${s.x} ${s.y})`}>
        {shadow && <ellipse cx={s.x + s.r * 0.35} cy={s.y + s.r * 0.3} rx={s.r} ry={s.r * s.rx} fill="#2A2419" opacity={0.18} />}
        <ellipse cx={s.x} cy={s.y} rx={s.r} ry={s.r * s.rx} fill={s.c} />
        <ellipse cx={s.x - s.r * 0.25} cy={s.y - s.r * 0.2 * s.rx} rx={s.r * 0.55} ry={s.r * 0.45 * s.rx} fill="#8C9152" opacity={0.12} />
      </g>
    ))}
    {LICH.map((s, i) => (
      <g key={'l' + i}>
        <circle cx={s.x} cy={s.y} r={s.r} fill={LICHEN} opacity={0.3} />
        <circle cx={s.x + s.r * 0.8} cy={s.y + s.r * 0.3} r={s.r * 0.6} fill={LICHEN} opacity={0.25} />
      </g>
    ))}
  </g>
);

// reading marks across the ground (overhead): base marks at frame 0, new marks ripple in on "Alaska"
const PROBE = {x: 540, y: 820};
const BASE_MARKS = (() => {
  const r = rng(5);
  const out: {x: number; y: number}[] = [];
  while (out.length < 34) {
    const x = 80 + r() * 920, y = 560 + r() * 1250;
    if (Math.hypot(x - PROBE.x, y - PROBE.y) > 110) out.push({x, y});
  }
  return out;
})();
const NEW_MARKS = (() => {
  const r = rng(9);
  const out: {x: number; y: number; d: number}[] = [];
  while (out.length < 120) {
    const x = 40 + r() * 1000, y = 520 + r() * 1360;
    const d = Math.hypot(x - PROBE.x, y - PROBE.y);
    if (d > 90) out.push({x, y, d});
  }
  return out;
})();

const Mark: React.FC<{x: number; y: number; k: number; lit?: number}> = ({x, y, k, lit = 0}) => {
  if (k <= 0) return null;
  return (
    <g opacity={k}>
      <circle cx={x} cy={y} r={11 * (0.6 + 0.4 * k) + lit * 5} fill="none" stroke={LICHEN} strokeWidth={4} />
      <circle cx={x} cy={y} r={4} fill={lit > 0 ? '#FFF6C8' : LICHEN} />
    </g>
  );
};

// a steel T handle thaw probe seen from above, low sun shadow to the lower right
const ProbeTop: React.FC<{x: number; y: number}> = ({x, y}) => (
  <g>
    <line x1={x} y1={y} x2={x + 260} y2={y + 170} stroke="#211C14" strokeWidth={14} opacity={0.45} strokeLinecap="round" />
    <line x1={x - 60 + 230} y1={y - 8 + 150} x2={x + 60 + 230} y2={y + 8 + 150} stroke="#211C14" strokeWidth={12} opacity={0.4} strokeLinecap="round" />
    <circle cx={x} cy={y} r={20} fill="#2E2A22" opacity={0.6} />
    <line x1={x - 64} y1={y - 10} x2={x + 64} y2={y + 10} stroke="#C9CDD0" strokeWidth={16} strokeLinecap="round" />
    <line x1={x - 64} y1={y - 14} x2={x + 64} y2={y + 6} stroke="#F2F4F5" strokeWidth={4} strokeLinecap="round" opacity={0.8} />
    <circle cx={x} cy={y} r={13} fill="#9EA4A8" stroke="#E6E9EB" strokeWidth={3} />
  </g>
);

const Count: React.FC<{alpha?: number}> = ({alpha = 1}) => (
  <g opacity={alpha}>
    <rect x={120} y={330} width={780} height={220} rx={24} fill={INKD} opacity={0.6} />
    <text x={510} y={446} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={100} letterSpacing={2} fill={LICHEN}>OVER 385,000</text>
    <text x={510} y={522} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={50} letterSpacing={8} fill="#E9E4C8">SOIL READINGS</text>
  </g>
);

// field technician, side view silhouette, back lit by a low sun from the left
const Tech: React.FC<{x: number; y: number; s?: number; push?: number; look?: number; book?: number; probe?: boolean}> =
  ({x, y, s = 1, push = 0, look = 0, book = -1, probe = true}) => {
    const dip = push * 26;
    return (
      <g transform={`translate(${x} ${y}) scale(${s})`}>
        <ellipse cx={60} cy={4} rx={190} ry={18} fill="#16120C" opacity={0.45} />
        {/* legs */}
        <path d={`M -30 0 L -18 ${-190 + dip} L 18 ${-190 + dip} L 34 0 Z`} fill="#1B1A17" />
        <rect x={-44} y={-14} width={46} height={16} rx={6} fill="#141310" />
        <rect x={16} y={-14} width={50} height={16} rx={6} fill="#141310" />
        {/* parka body, leaning */}
        <g transform={`translate(0 ${dip}) rotate(${8 + push * 10} 0 -190)`}>
          <path d="M -58 -180 C -70 -260 -60 -360 -20 -400 L 30 -400 C 70 -360 76 -260 62 -180 Z" fill="#2A2620" />
          <path d="M -58 -180 C -70 -260 -60 -360 -20 -400 L -8 -400 C -40 -350 -46 -260 -40 -180 Z" fill={LICHEN} opacity={0.35} />
          {/* hood and head */}
          <g transform={`rotate(${-look * 28} 6 -420)`}>
            <ellipse cx={6} cy={-436} rx={44} ry={50} fill="#262219" />
            <path d="M -36 -440 C -36 -480 -6 -490 10 -488" stroke={LICHEN} strokeWidth={6} fill="none" opacity={0.6} />
            <ellipse cx={30} cy={-430} rx={16} ry={24} fill="#5A4A3A" />
          </g>
          {/* arms to the probe handle */}
          {probe && <path d={`M 20 -360 C 70 -330 96 -300 110 -${270 - push * 10}`} stroke="#2A2620" strokeWidth={30} fill="none" strokeLinecap="round" />}
          {book >= 0 && (
            <g transform="translate(70 -300)">
              <rect x={-6} y={-46} width={84} height={100} rx={4} fill="#7C6A4C" />
              <g transform={`rotate(${-170 * (1 - book)} -6 4)`}>
                <rect x={-6} y={-46} width={84} height={100} rx={4} fill={PAPER} opacity={0.9} />
              </g>
            </g>
          )}
        </g>
        {probe && (
          <g transform={`translate(0 ${push * 70})`}>
            <line x1={120} y1={-262} x2={120} y2={30} stroke="#B9BEC2" strokeWidth={9} />
            <line x1={80} y1={-266} x2={160} y2={-266} stroke="#D7DBDE" strokeWidth={14} strokeLinecap="round" />
          </g>
        )}
      </g>
    );
  };

// ---------- the shots ----------
function Ground({t, payoff}: {t: number; payoff: boolean}) {
  // camera creep toward the probe
  const z = payoff ? 1.0 : lerp(1.0, 1.035, E(t / 1.67));
  const ripple = payoff ? 1 : ramp(t, T.alaska - 0.05, 0.45);
  const settle = payoff ? 1 - ramp(t, 34.75, 0.5) : 1; // the payoff lifts away into frame 0
  const lineK = payoff ? ramp(t, 30.95, 0.6) * settle : 0;
  const pageK = payoff ? ramp(t, 31.25, 0.4) * settle : 0;
  const openK = payoff ? ramp(t, T.open, 0.35) * settle : 0;
  const ring = payoff ? 0 : clamp01((t - T.alaska + 0.1) / 0.9);
  return (
    <g>
      <g transform={`translate(${PROBE.x} ${PROBE.y}) scale(${z}) translate(${-PROBE.x} ${-PROBE.y})`}>
        <Tundra />
        {BASE_MARKS.map((m, i) => <Mark key={i} x={m.x} y={m.y} k={1} />)}
        {NEW_MARKS.map((m, i) => {
          const k = payoff ? settle : clamp01((t - (T.alaska - 0.08 + m.d / 1400)) / 0.18);
          return <Mark key={'n' + i} x={m.x} y={m.y} k={k} />;
        })}
        {ring > 0 && ring < 1 && (
          <circle cx={PROBE.x} cy={PROBE.y} r={60 + ring * 900} fill="none" stroke={LICHEN} strokeWidth={6 * (1 - ring)} opacity={0.8 * (1 - ring)} />
        )}
        {lineK > 0 && (
          <g opacity={Math.min(1, lineK * 1.5)}>
            <line x1={-40} y1={1260} x2={lerp(-40, 1120, lineK)} y2={lerp(1260, 380, lineK)} stroke={ORANGE} strokeWidth={70} opacity={0.22} />
            <line x1={-40} y1={1260} x2={lerp(-40, 1120, lineK)} y2={lerp(1260, 380, lineK)} stroke={ORANGE} strokeWidth={8} strokeDasharray="34 18" />
          </g>
        )}
        <ProbeTop x={PROBE.x} y={PROBE.y} />
        {pageK > 0 && (
          <g opacity={pageK} transform={`translate(${lerp(760, 690, pageK)} 960) rotate(-7)`}>
            <rect x={-150} y={-120} width={330} height={250} fill="#1A1610" opacity={0.35} transform="translate(14 14)" />
            <rect x={-150} y={-120} width={330} height={250} fill={PAPER} />
            {[0, 1, 2].map((i) => <rect key={i} x={-120} y={-96 + i * 18} width={270 - i * 50} height={8} fill="#BDB6A2" />)}
            <g transform="rotate(-5 15 30)">
              <rect x={-118} y={-22} width={266} height={130} rx={8} fill="none" stroke="#2F4A5A" strokeWidth={6} />
              <text x={15} y={30} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill="#2F4A5A">PUBLISHED</text>
              <text x={15} y={86} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={52} fill="#2F4A5A">DEC. 30TH</text>
            </g>
          </g>
        )}
      </g>
      <Count />
      {openK > 0 && (
        <g opacity={openK} transform={`translate(135 650) scale(1 ${openK})`}>
          <rect x={0} y={-52} width={410} height={84} rx={42} fill={LICHEN} />
          <text x={205} y={6} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} letterSpacing={2} fill={INKD}>OPEN TO READ</text>
        </g>
      )}
    </g>
  );
}

const LAYERS = [
  {name: 'MOSS', y0: 470, y1: 540, c: '#55623A'},
  {name: 'PEAT', y0: 540, y1: 700, c: PEAT},
  {name: 'THAWED SOIL', y0: 700, y1: 900, c: THAW},
  {name: 'FROZEN GROUND', y0: 900, y1: 1500, c: FROZEN},
];
const COL_MARKS = (() => {
  const r = rng(31);
  return Array.from({length: 26}, (_, i) => ({x: 380 + r() * 420, y: 490 + r() * 400, i}));
})();

function Column({t, from, dur}: {t: number; from: number; dur: number}) {
  const crane = lerp(-170, 0, E((t - from) / dur));
  const sink = ramp(t, T.readings - 0.35, 0.5);
  const tip = lerp(500, 890, sink);
  const gatherK = (i: number) => clamp01((t - (T.one2 - 0.35 + i * 0.012)) / 0.35);
  const labelK = ramp(t, T.now, 0.35);
  const r = rng(77);
  const ice = Array.from({length: 22}, () => ({x: 100 + r() * 880, y: 930 + r() * 520, w: 30 + r() * 90}));
  const tufts = Array.from({length: 40}, (_, i) => ({x: i * 28 + r() * 20, h: 20 + r() * 40}));
  return (
    <g transform={`translate(0 ${crane})`}>
      <rect x={0} y={-300} width={W} height={770} fill={SLATE} />
      <rect x={0} y={-300} width={W} height={770} fill="url(#v1sun)" />
      {LAYERS.map((l) => <rect key={l.name} x={0} y={l.y0} width={W} height={l.y1 - l.y0 + 600 * (l.name === 'FROZEN GROUND' ? 1 : 0)} fill={l.c} />)}
      {ice.map((s, i) => <line key={i} x1={s.x} y1={s.y} x2={s.x + s.w} y2={s.y + 4} stroke="#B8C6CC" strokeWidth={5} opacity={0.5} strokeLinecap="round" />)}
      <line x1={0} y1={900} x2={W} y2={900} stroke="#C8D4D8" strokeWidth={3} strokeDasharray="14 10" opacity={0.7} />
      {tufts.map((s, i) => <path key={'t' + i} d={`M ${s.x} 480 q 8 ${-s.h} 18 0`} fill="#6E7A44" />)}
      {/* probe in the column */}
      <line x1={600} y1={330} x2={600} y2={tip} stroke="#C2C7CB" strokeWidth={12} />
      <line x1={548} y1={330} x2={652} y2={330} stroke="#E0E3E6" strokeWidth={18} strokeLinecap="round" />
      {[600, 760, 890].map((d, i) => d <= tip + 1 && (
        <circle key={'s' + i} cx={600} cy={d - 10} r={14 + 6 * Math.sin(t * 6 + i)} fill="none" stroke={LICHEN} strokeWidth={4} opacity={0.9} />
      ))}
      {/* readings through the column fly into one core tube */}
      <rect x={150} y={480} width={110} height={640} rx={20} fill="#1C1812" opacity={0.35} stroke={LICHEN} strokeWidth={4} />
      {COL_MARKS.map((m) => {
        const k = gatherK(m.i);
        const tx = 205, ty = 1090 - m.i * 23;
        return <Mark key={m.i} x={lerp(m.x, tx, k)} y={lerp(m.y, ty, k)} k={1} />;
      })}
      <g opacity={labelK}>
        {LAYERS.map((l) => (
          <text key={l.name} x={900} y={Math.min((l.y0 + l.y1) / 2 + 16, 1050)} textAnchor="end" fontFamily={SANS} fontWeight={800}
            fontSize={l.name === 'MOSS' ? 40 : 48} letterSpacing={1} fill="#F1ECD2" stroke={INKD} strokeWidth={6} strokeOpacity={0.5} paintOrder="stroke">{l.name}</text>
        ))}
      </g>
    </g>
  );
}

function Sky({sunX, sunY, dusk = 0}: {sunX: number; sunY: number; dusk?: number}) {
  return (
    <g>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={SLATE} />
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#3E4C57" opacity={dusk} />
      <circle cx={sunX} cy={sunY} r={300} fill="#F3E7BE" opacity={0.18} />
      <circle cx={sunX} cy={sunY} r={130} fill="#F6EDC9" opacity={0.3} />
      <circle cx={sunX} cy={sunY} r={46} fill="#FBF4DA" />
    </g>
  );
}

const FLAGS = Array.from({length: 18}, (_, i) => ({x: 60 + i * 56 + ((i * 37) % 23), y: 640 - Math.sin(i * 0.7) * 22 - i * 2}));

function Field({t, from, dur}: {t: number; from: number; dur: number}) {
  const truck = lerp(30, -30, E((t - from) / dur));
  const push = ramp(t, T.teams - 0.25, 0.25) - ramp(t, T.teams + 0.35, 0.4) * 0.3;
  const labK = ramp(t, T.field, 0.3);
  return (
    <g>
    <g transform={`translate(${truck} 0)`}>
      <Sky sunX={150} sunY={560} />
      <path d="M -100 650 C 200 600 420 630 620 615 C 820 600 1000 640 1200 620 L 1200 2000 L -100 2000 Z" fill="#4C5732" />
      <path d="M -100 700 C 300 690 700 720 1200 700 L 1200 2000 L -100 2000 Z" fill="#424C2C" />
      {FLAGS.map((f, i) => {
        const at = from + 0.06 + i * ((T.eighteen - from - 0.06) / 17);
        const k = clamp01((t - at) / 0.12);
        if (k <= 0) return null;
        return (
          <g key={i} transform={`translate(${f.x} ${f.y}) scale(${0.6 + 0.4 * k})`} opacity={k}>
            <line x1={0} y1={0} x2={0} y2={-56} stroke="#E7E2C6" strokeWidth={3} />
            <path d="M 0 -56 L 26 -48 L 0 -40 Z" fill={LICHEN} />
          </g>
        );
      })}
      {/* foreground tussocks */}
      {Array.from({length: 14}, (_, i) => (
        <ellipse key={i} cx={i * 90 - 20} cy={1180 + (i % 3) * 40} rx={80} ry={36} fill={i % 2 ? '#56623A' : '#3F4A2C'} />
      ))}
      <rect x={-100} y={1240} width={W + 200} height={800} fill="#3A4228" />
      <Tech x={470} y={1150} s={1.05} push={push} />
    </g>
    <line x1={596 + truck} y1={500} x2={596 + truck} y2={850} stroke={LICHEN} strokeWidth={4} opacity={labK} strokeDasharray="10 8" />
    <Label x={540} y={470} text="THAW DEPTH PROBE" t={t} at={T.field} anchor="middle" size={52} />
    </g>
  );
}

function Seasons({t, from, dur}: {t: number; from: number; dur: number}) {
  // twenty field seasons, faster and faster, stop on "twenty-four"
  const span = T.twentyfour - from;
  const u = clamp01((t - from) / span);
  const phase = 20 * (u * u * 0.55 + u * 0.45); // accelerating
  const year = Math.min(phase, 20);
  const fr = year >= 20 ? 0.9 : year % 1; // 0..1 within a season
  const sunX = lerp(120, 960, fr);
  const sunY = 700 - Math.sin(fr * Math.PI) * 300;
  const snow = year >= 20 ? 0 : Math.max(0, Math.cos(fr * Math.PI * 2)) * 0.85;
  const dusk = year >= 20 ? 0.25 : 0.35 * (1 - Math.sin(fr * Math.PI));
  const bookK = ramp(t, T.gather - 0.2, 0.4);
  return (
    <g>
      <Sky sunX={sunX} sunY={sunY} dusk={dusk} />
      <path d="M -100 720 C 250 690 600 730 1200 700 L 1200 2000 L -100 2000 Z" fill="#4C5732" />
      <path d="M -100 720 C 250 690 600 730 1200 700 L 1200 2000 L -100 2000 Z" fill="#E9EEF0" opacity={snow} />
      {Array.from({length: 18}, (_, i) => (
        <ellipse key={i} cx={i * 66} cy={1000 + (i % 4) * 50} rx={70} ry={28} fill={i % 2 ? '#5E6B3A' : '#4A5530'} opacity={1 - snow * 0.8} />
      ))}
      {/* the same probe site, a stake with a flag */}
      <line x1={300} y1={1020} x2={300} y2={900} stroke="#E7E2C6" strokeWidth={5} />
      <path d="M 300 900 L 336 912 L 300 924 Z" fill={LICHEN} />
      {/* season tally along the horizon, one tick a season, no digits */}
      {Array.from({length: Math.floor(year)}, (_, i) => (
        <line key={'k' + i} x1={170 + i * 37} y1={1080} x2={170 + i * 37} y2={1112} stroke={LICHEN} strokeWidth={6} strokeLinecap="round" />
      ))}
      <Tech x={700} y={1120} s={0.9} probe={false} book={bookK} />
      <Label x={540} y={360} text="FIELD SEASONS" t={t} at={T.them} anchor="middle" size={56} />
    </g>
  );
}

const POLY = (() => {
  const r = rng(41);
  const out: {x: number; y: number; s: number}[] = [];
  for (let gy = 0; gy < 14; gy++) for (let gx = 0; gx < 8; gx++) out.push({x: gx * 150 + (gy % 2) * 75 + r() * 20, y: 300 + gy * 130 + r() * 20, s: 60 + r() * 14});
  return out;
})();
const SW_MARKS = (() => {
  const r = rng(43);
  return Array.from({length: 70}, () => ({x: 40 + r() * 1000, y: 330 + r() * 1500}));
})();
// swath band: a steep diagonal strip; its normal is (0.866, 0.5)
const swathD = (x: number, y: number, c: number) => (x * 0.866 + y * 0.5 - c);

function Swath({t, from, dur}: {t: number; from: number; dur: number}) {
  const drift = lerp(0, -40, E((t - from) / dur));
  const c = lerp(-250, 948, E((t - from) / (T.line - from + 0.05)));
  const lit = ramp(t, T.line - 0.05, 0.25);
  const labK = ramp(t, T.place, 0.3);
  return (
    <g transform={`translate(${drift} ${drift * 0.6})`}>
      <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="#53603A" />
      {POLY.map((p, i) => (
        <polygon key={i} points={Array.from({length: 6}, (_, k) => `${p.x + p.s * Math.cos(k * Math.PI / 3)},${p.y + p.s * 0.9 * Math.sin(k * Math.PI / 3)}`).join(' ')}
          fill={i % 3 ? '#5E6B3A' : '#66723F'} stroke="#2E2A1E" strokeWidth={9} />
      ))}
      <ellipse cx={260} cy={760} rx={130} ry={80} fill={SLATE} stroke="#3B4A52" strokeWidth={4} />
      <ellipse cx={820} cy={1250} rx={160} ry={95} fill={SLATE} stroke="#3B4A52" strokeWidth={4} />
      <ellipse cx={420} cy={1600} rx={110} ry={60} fill={SLATE} stroke="#3B4A52" strokeWidth={4} />
      <g transform="rotate(30)">
        <rect x={c - 150} y={-3000} width={300} height={6000} fill={ORANGE} opacity={0.28} />
        <line x1={c - 150} y1={-3000} x2={c - 150} y2={3000} stroke={ORANGE} strokeWidth={5} opacity={0.8} />
        <line x1={c + 150} y1={-3000} x2={c + 150} y2={3000} stroke={ORANGE} strokeWidth={5} opacity={0.8} />
      </g>
      {SW_MARKS.map((m, i) => {
        const inBand = Math.abs(swathD(m.x, m.y, 948)) < 150;
        return <Mark key={i} x={m.x} y={m.y} k={1} lit={inBand ? lit : 0} />;
      })}
      <g opacity={labK}>
        <Label x={880} y={420} text="RADAR SWATH" t={t} at={T.place} anchor="end" size={54} />
      </g>
    </g>
  );
}

const Plane: React.FC<{x: number; y: number; s?: number}> = ({x, y, s = 1}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -110 0 C -60 -14 60 -14 120 -4 L 130 4 C 60 12 -60 14 -110 6 Z" fill="#2A3138" />
    <path d="M -10 -6 L 40 -6 L 0 -70 L -26 -70 Z" fill="#2A3138" />
    <path d="M -10 6 L 40 6 L 0 56 L -26 56 Z" fill="#232A30" />
    <path d="M 96 -4 L 120 -40 L 132 -40 L 126 0 Z" fill="#2A3138" />
  </g>
);

function Flight({t, from, dur}: {t: number; from: number; dur: number}) {
  const tilt = lerp(120, 0, E((t - from) / 1.2));
  const px = lerp(1250, -250, clamp01((t - (T.radar - 1.7)) / 3.6));
  const py = 560;
  const beam = ramp(t, T.radar - 0.1, 0.35);
  const look = ramp(t, T.overhead - 0.25, 0.4);
  return (
    <g>
      <g transform={`translate(0 ${tilt})`}>
        <rect x={-100} y={-300} width={W + 400} height={H + 400} fill={SLATE} />
        <rect x={-100} y={700} width={W + 400} height={400} fill="#A9B6BB" opacity={0.6} />
        <circle cx={980} cy={1000} r={260} fill="#F3E7BE" opacity={0.2} />
        <line x1={px + 120} y1={py} x2={1300} y2={py - 20} stroke={ORANGE} strokeWidth={6} strokeDasharray="30 16" opacity={px < 1200 ? 0.9 : 0} />
        {beam > 0 && px > -200 && px < 1250 && (
          <polygon points={`${px},${py + 10} ${px - 260 * beam},1240 ${px + 260 * beam},1240`} fill={ORANGE} opacity={0.22 * beam} />
        )}
        <Plane x={px} y={py} s={1.2} />
      </g>
      <path d="M -100 1150 C 200 1100 600 1160 1200 1120 L 1200 2000 L -100 2000 Z" fill="#3E4729" />
      {Array.from({length: 12}, (_, i) => <ellipse key={i} cx={i * 100} cy={1230 + (i % 2) * 30} rx={90} ry={40} fill={i % 2 ? '#4C5732' : '#36402A'} />)}
      <Tech x={200} y={1240} s={0.85} look={look} />
      <Label x={540} y={350} text="NASA ABoVE" t={t} at={T.flights} anchor="middle" size={56} />
      <Label x={540} y={414} text="AIRBORNE RADAR" t={t} at={T.flights} anchor="middle" size={52} />
    </g>
  );
}

function Gauge({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1, 1.06, E((t - from) / dur));
  const hit = ramp(t, T.calibrate - 0.3, 0.3);
  const radarH = lerp(520, 360, hit);
  const groundH = 360;
  const base = 900;
  return (
    <g transform={`translate(540 760) scale(${z}) translate(-540 -760)`}>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={PEAT} />
      {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={300 + ((i * 331) % 1500)} r={6 + (i % 5) * 3} fill="#4A3B2C" opacity={0.7} />)}
      <line x1={160} y1={base} x2={920} y2={base} stroke="#E9E4C8" strokeWidth={4} />
      <rect x={240} y={base - radarH} width={220} height={radarH} rx={10} fill={ORANGE} />
      <rect x={620} y={base - groundH} width={220} height={groundH} rx={10} fill={LICHEN} />
      <line x1={460} y1={base - radarH} x2={620} y2={base - groundH} stroke="#F7F1D6" strokeWidth={5} opacity={hit} strokeDasharray="12 8" />
      <g opacity={ramp(t, T.authors, 0.3)}>
        <text x={350} y={base + 62} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill="#F1ECD2">RADAR</text>
        <text x={350} y={base + 114} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill="#F1ECD2">ESTIMATE</text>
        <text x={730} y={base + 62} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill="#F1ECD2">GROUND</text>
        <text x={730} y={base + 114} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} fill="#F1ECD2">READING</text>
      </g>
      <Label x={540} y={380} text="GROUND TRUTH" t={t} at={T.it} anchor="middle" size={64} />
    </g>
  );
}

function Pixels({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1.08, 1.0, E((t - from) / dur));
  const sat = clamp01((t - (T.satellite - 1.2)) / 2.4);
  const ang = lerp(Math.PI * 0.95, Math.PI * 0.05, sat);
  const sx = 540 + Math.cos(ang) * 620, sy = 760 - Math.sin(ang) * 420;
  const grid = ramp(t, T.satellite, 0.45);
  const cells: {c: number; r: number; m: boolean}[] = [];
  for (let r = 0; r < 6; r++) for (let c = 0; c < 6; c++) cells.push({c, r, m: (c * 7 + r * 3) % 4 === 0});
  // ground in oblique perspective: rows from y 640 to 1260
  const rowY = (r: number) => 640 + Math.pow(r / 6, 1.25) * 620;
  const colX = (c: number, y: number) => 540 + (c / 6 - 0.5) * lerp(700, 1300, (y - 640) / 620);
  return (
    <g transform={`translate(540 900) scale(${z}) translate(-540 -900)`}>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill={SLATE} />
      <path d={`M ${540 - 620} 760 A 620 420 0 0 1 ${540 + 620} 760`} fill="none" stroke="#E9E4C8" strokeWidth={3} strokeDasharray="10 14" opacity={0.8} />
      <rect x={-100} y={640} width={W + 200} height={1400} fill="#4E5A33" />
      {Array.from({length: 30}, (_, i) => <ellipse key={i} cx={(i * 173) % 1080} cy={680 + ((i * 97) % 600)} rx={60 + (i % 4) * 20} ry={16 + (i % 3) * 8} fill={i % 2 ? '#5E6B3A' : '#434E2C'} />)}
      {cells.map(({c, r, m}, i) => {
        const y0 = rowY(r), y1 = rowY(r + 1);
        const pts = `${colX(c, y0)},${y0} ${colX(c + 1, y0)},${y0} ${colX(c + 1, y1)},${y1} ${colX(c, y1)},${y1}`;
        const flash = m ? ramp(t, T.algorithms + (i % 9) * 0.05, 0.2) : 0;
        const cx = (colX(c, y0) + colX(c + 1, y1)) / 2, cy = (y0 + y1) / 2;
        return (
          <g key={i}>
            <polygon points={pts} fill={LICHEN} opacity={0.42 * flash} stroke="#E9E4C8" strokeWidth={2.5} strokeOpacity={0.85 * grid} />
            {m && <Mark x={cx} y={cy} k={1} lit={flash} />}
          </g>
        );
      })}
      {/* satellite */}
      <g transform={`translate(${sx} ${sy}) rotate(${-20 + sat * 40})`}>
        <rect x={-22} y={-16} width={44} height={32} rx={4} fill="#D9DDE0" />
        <rect x={-92} y={-10} width={62} height={20} fill="#2F4A5A" stroke="#D9DDE0" strokeWidth={2} />
        <rect x={30} y={-10} width={62} height={20} fill="#2F4A5A" stroke="#D9DDE0" strokeWidth={2} />
      </g>
      {grid > 0 && <polygon points={`${sx},${sy} ${colX(0, 640)},640 ${colX(6, 640)},640`} fill="#F3E7BE" opacity={0.12 * grid} />}
      <Label x={540} y={560} text="SATELLITE PIXELS" t={t} at={T.sensing} anchor="middle" size={52} />
    </g>
  );
}

function Rise({t, from, dur}: {t: number; from: number; dur: number}) {
  const p = E((t - from) / dur);
  const gz = lerp(1.7, 0.32, p);
  // the plane passes below the climbing camera on "past"
  const q = clamp01((t - (T.past - 0.9)) / 1.25);
  const ps = lerp(0.8, 4.0, q);
  const py = lerp(780, 1900, q * q);
  const curve = ramp(t, from + dur * 0.55, dur * 0.45);
  return (
    <g>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#2B3A44" />
      <g opacity={1 - curve}>
        <g transform={`translate(540 960) scale(${gz}) translate(-540 -960)`}>
          <Tundra shadow={false} />
        </g>
      </g>
      <g opacity={curve}>
        <circle cx={540} cy={2350} r={1900} fill="#9DB0B8" opacity={0.25} />
        <circle cx={540} cy={2350} r={1850} fill="#4E5A33" />
        <circle cx={540} cy={2350} r={1850} fill="none" stroke="#DCE6EA" strokeWidth={10} opacity={0.6} />
        {Array.from({length: 7}, (_, i) => <ellipse key={i} cx={120 + i * 150} cy={700 + (i % 3) * 90} rx={180} ry={20} fill="#E6ECEE" opacity={0.35} />)}
      </g>
      {q > 0 && q < 1 && (
        <g transform={`translate(540 ${py}) rotate(90) scale(${ps})`} opacity={1 - q * 0.3}>
          <Plane x={0} y={0} />
        </g>
      )}
      <line x1={540} y1={q > 0 && q < 1 ? py - 40 * ps : 2100} x2={540} y2={-100} stroke={ORANGE} strokeWidth={q > 0 && q < 1 ? 4 + ps * 2 : 6} strokeDasharray="30 16" opacity={0.85} />
      {Array.from({length: 5}, (_, i) => {
        const cy = ((i * 420 + (t - from) * 900 * (1 + i * 0.2)) % 2400) - 200;
        return <ellipse key={'c' + i} cx={150 + i * 190} cy={cy} rx={220} ry={34} fill="#E6ECEE" opacity={0.22 * (1 - curve)} />;
      })}
    </g>
  );
}

function Model({t, from, dur}: {t: number; from: number; dur: number}) {
  const z = lerp(1, 1.05, E((t - from) / dur));
  const turn = ramp(t, T.tuning - 0.3, 0.35);
  const thaw = lerp(70, 150, turn);
  const open = ramp(t, from + 0.1, 0.6);
  const cx = 540, cy = 560, R = 220;
  const cells: React.ReactElement[] = [];
  for (let la = 0; la < 3; la++) {
    for (let lo = 0; lo < 10; lo++) {
      const a0 = (lo / 10) * Math.PI * 2 + t * 0.45;
      const rr0 = R * (0.25 + la * 0.25), rr1 = R * (0.5 + la * 0.25);
      const x0 = cx + Math.cos(a0) * rr0, y0 = cy - 60 + Math.sin(a0) * rr0 * 0.55;
      const a1 = a0 + Math.PI * 2 / 10;
      const pts = [[rr0, a0], [rr1, a0], [rr1, a1], [rr0, a1]].map(([r, a]) => `${cx + Math.cos(a) * r},${cy - 60 + Math.sin(a) * r * 0.55}`).join(' ');
      cells.push(<polygon key={la + '-' + lo} points={pts} fill="none" stroke="#E9E4C8" strokeWidth={2} opacity={0.55} />);
      void x0; void y0;
    }
  }
  return (
    <g transform={`translate(540 800) scale(${z}) translate(-540 -800)`}>
      <rect x={-100} y={-100} width={W + 200} height={H + 200} fill="#26343D" />
      <circle cx={cx} cy={cy} r={R + 16} fill={SLATE} opacity={0.25} />
      <circle cx={cx} cy={cy} r={R} fill="#3E5A66" />
      <ellipse cx={cx - 60} cy={cy - 70} rx={150} ry={110} fill="#5E6B3A" opacity={0.75} />
      {cells}
      {/* the highlighted cell, opening into the model column */}
      <polygon points={`${cx + 40},${cy - 150} ${cx + 100},${cy - 140} ${cx + 92},${cy - 100} ${cx + 34},${cy - 108}`} fill={LICHEN} opacity={0.8} />
      <g opacity={open}>
        <line x1={cx + 66} y1={cy - 104} x2={430} y2={840} stroke={LICHEN} strokeWidth={3} strokeDasharray="8 8" />
        <rect x={330} y={840} width={200} height={40} fill="#55623A" />
        <rect x={330} y={880} width={200} height={70} fill={PEAT} />
        <rect x={330} y={950} width={200} height={thaw} fill={THAW} />
        <rect x={330} y={950 + thaw} width={200} height={260 - thaw} fill={FROZEN} />
        <rect x={330} y={840} width={200} height={370} fill="none" stroke="#E9E4C8" strokeWidth={4} />
        {/* the measured thaw line from the probes */}
        {[0, 1, 2, 3].map((i) => <Mark key={i} x={560 + i * 20} y={1100} k={1} />)}
        <line x1={540} y1={1100} x2={640} y2={1100} stroke={LICHEN} strokeWidth={3} strokeDasharray="6 6" />
        {/* dial */}
        <circle cx={220} cy={1000} r={74} fill="#1E1A15" stroke="#E9E4C8" strokeWidth={5} />
        <g transform={`rotate(${lerp(-60, 50, turn)} 220 1000)`}>
          <line x1={220} y1={1000} x2={220} y2={944} stroke={LICHEN} strokeWidth={10} strokeLinecap="round" />
        </g>
        <circle cx={220} cy={1000} r={10} fill={LICHEN} />
      </g>
      <Label x={575} y={880} text="MODEL" t={t} at={T.models} size={48} />
      <Label x={575} y={936} text="SOIL" t={t} at={T.models} size={48} />
      <Label x={575} y={992} text="LAYER" t={t} at={T.models} size={48} />
    </g>
  );
}

function Paper({t, from, dur}: {t: number; from: number; dur: number}) {
  const creep = lerp(1.0, 1.03, E((t - from) / dur));
  const st = clamp01((t - (T.th30 - 0.12)) / 0.14);
  const ss = lerp(1.25, 1.0, EASE.decel(st));
  return (
    <g transform={`translate(540 760) scale(${creep}) translate(-540 -760)`}>
      <Tundra />
      <g transform="rotate(-3 540 760)">
        <rect x={150} y={300} width={780} height={940} rx={10} fill="#5B4632" />
        <rect x={180} y={330} width={720} height={890} fill={PAPER} />
        <rect x={430} y={286} width={220} height={60} rx={10} fill="#9EA4A8" />
        <text x={540} y={430} textAnchor="middle" fontFamily={SERIFF} fontSize={64} fill={INKD}>Scientific Data</text>
        <line x1={220} y1={462} x2={860} y2={462} stroke={INKD} strokeWidth={3} />
        {['In-situ soil moisture and', 'active layer thickness', 'in Alaska and', 'Northwestern Canada'].map((s, i) => (
          <text key={i} x={230} y={540 + i * 60} fontFamily={SERIFF} fontWeight={600} fontSize={48} fill={INKD}>{s}</text>
        ))}
        {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={230} y={800 + i * 34} width={600 - (i % 2) * 120} height={12} fill="#BDB6A2" />)}
        {st > 0 && (
          <g opacity={st} transform={`translate(540 1020) rotate(-7) scale(${ss})`}>
            <rect x={-300} y={-80} width={600} height={160} rx={12} fill="none" stroke="#2F4A5A" strokeWidth={8} />
            <text x={0} y={-14} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={48} letterSpacing={4} fill="#2F4A5A">PUBLISHED</text>
            <text x={0} y={52} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={60} letterSpacing={2} fill="#2F4A5A">DECEMBER 30TH</text>
          </g>
        )}
      </g>
    </g>
  );
}

const V1Field: React.FC<Props> = ({shot, frame}) => {
  const t = frame / FPS;
  const from = shot.from / FPS, dur = shot.dur / FPS;
  const id = shot.shot_id;
  let body: React.ReactNode = null;
  if (id === 's1-a') body = <Ground t={t} payoff={false} />;
  else if (id === 's6-b') body = <Ground t={t} payoff />;
  else if (id === 's1-b') body = <Column t={t} from={from} dur={dur} />;
  else if (id === 's2-a') body = <Field t={t} from={from} dur={dur} />;
  else if (id === 's2-b') body = <Seasons t={t} from={from} dur={dur} />;
  else if (id === 's3-a') body = <Swath t={t} from={from} dur={dur} />;
  else if (id === 's3-b') body = <Flight t={t} from={from} dur={dur} />;
  else if (id === 's4-a') body = <Gauge t={t} from={from} dur={dur} />;
  else if (id === 's4-b') body = <Pixels t={t} from={from} dur={dur} />;
  else if (id === 's5-a') body = <Rise t={t} from={from} dur={dur} />;
  else if (id === 's5-b') body = <Model t={t} from={from} dur={dur} />;
  else if (id === 's6-a') body = <Paper t={t} from={from} dur={dur} />;
  return (
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v1sun" cx="0.15" cy="0.9" r="0.9">
          <stop offset="0" stopColor="#F3E7BE" stopOpacity={0.55} />
          <stop offset="1" stopColor="#F3E7BE" stopOpacity={0} />
        </radialGradient>
        <radialGradient id="v1cloud">
          <stop offset="0" stopColor="#141A1E" stopOpacity={0.34} />
          <stop offset="0.6" stopColor="#141A1E" stopOpacity={0.26} />
          <stop offset="1" stopColor="#141A1E" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="v1low" x1="0" y1="0" x2="1" y2="0.3">
          <stop offset="0" stopColor="#F6EBC4" stopOpacity={0.16} />
          <stop offset="0.6" stopColor="#F6EBC4" stopOpacity={0} />
          <stop offset="1" stopColor="#1A2228" stopOpacity={0.18} />
        </linearGradient>
      </defs>
      {body}
      {/* cloud shadows drifting over the land, the light of a field day */}
      {id !== 's5-b' && Array.from({length: 5}, (_, i) => {
        const x = ((i * 520 + t * (120 + i * 22)) % 2000) - 500;
        const y = ((i * 610 + t * (70 + i * 12)) % 2600) - 400;
        return <ellipse key={'cs' + i} cx={x} cy={y} rx={420 + i * 60} ry={260 + i * 40} fill="url(#v1cloud)" />;
      })}
      {/* low cool sun raking from the left over every shot */}
      <rect x={0} y={0} width={W} height={H} fill="url(#v1low)" />
    </svg>
  );
};
export default V1Field;

import React from 'react';
import {staticFile} from 'remotion';
import {EASE, FPS, H, W, clamp01, lerp, resolveAt} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akHeight, akProject} from '../../lib/akgeo';

// 2026-12-27 deck Reel. THE SHEET OVER THE LAND, a ruler of 165 review days, and the grant clock.
// Every shot is drawn here; the kit scene only carries the cue events.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const FontStyles = () => (
  <style>{`@font-face{font-family:'Instrument Serif';src:url('${staticFile('fonts/InstrumentSerif-Regular.ttf')}') format('truetype');font-style:normal;font-display:block;}@font-face{font-family:'Instrument Serif';src:url('${staticFile('fonts/InstrumentSerif-Italic.ttf')}') format('truetype');font-style:italic;font-display:block;}@font-face{font-family:'Archivo';src:url('${staticFile('fonts/Archivo-Var.ttf')}') format('truetype');font-weight:100 900;font-stretch:62% 125%;font-display:block;}`}</style>
);

const SERIF = "'Instrument Serif', Georgia, serif";
const SANS = "'Archivo', 'Helvetica Neue', Arial, sans-serif";
const MONO = "'JetBrains Mono', monospace";

const C = {
  deep: '#050E1A', sea: '#0B2033', fog: '#2C4C5E', fogTop: '#4F7184', zen: '#08162A', hor: '#1E3550',
  lee: '#39444D', mid: '#8A9BA6', snow: '#E6ECEF', tundra: '#5E6C72', glint: '#8FE3F0', sheet: '#CFE6EE',
  ink: '#F4F8FF', ink2: '#A9B6C0', fix: '#46545F', gold: '#FFC72C', paper: '#E9EEF1', paperInk: '#0B2033',
};

const ease = (t: number, t0: number, d: number) => EASE.standard(clamp01((t - t0) / d));
const decel = (t: number, t0: number, d: number) => EASE.decel(clamp01((t - t0) / d));

// ---------- shared pieces
const Backdrop: React.FC<{t: number}> = ({t}) => (
  <>
    <defs>
      <linearGradient id="v0sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={C.zen} />
        <stop offset="0.45" stopColor={C.sea} />
        <stop offset="1" stopColor={C.deep} />
      </linearGradient>
      <radialGradient id="v0glow" cx="0.5" cy="0.38" r="0.6">
        <stop offset="0" stopColor={C.hor} stopOpacity="0.55" />
        <stop offset="1" stopColor={C.hor} stopOpacity="0" />
      </radialGradient>
      <filter id="v0blur30" x="-20%" y="-50%" width="140%" height="200%">
        <feGaussianBlur stdDeviation="30" />
      </filter>
    </defs>
    <rect x={0} y={0} width={W} height={H} fill="url(#v0sky)" />
    <rect x={0} y={0} width={W} height={H} fill="url(#v0glow)" />
    {/* sea-smoke under the square, moving slowly */}
    <g filter="url(#v0blur30)" opacity={0.55}>
      <ellipse cx={300 + 120 * Math.sin(t * 0.45)} cy={1420} rx={520} ry={90} fill={C.fog} />
      <ellipse cx={820 - 120 * Math.sin(t * 0.4)} cy={1560} rx={480} ry={110} fill={C.fog} />
      <ellipse cx={520} cy={1760} rx={700} ry={120} fill={C.fogTop} opacity={0.5} />
    </g>
  </>
);

const Kicker: React.FC<{text: string; k?: number}> = ({text, k = 1}) => (
  <text x={100} y={168} fontFamily={MONO} fontWeight={600} fontSize={30} letterSpacing={3} fill={C.ink2} opacity={k}>
    {text}
  </text>
);

// a camera that scales about a focus point and places it at screen (cx, cy)
const camT = (s: number, fx: number, fy: number, cx = 540, cy = 700) =>
  `translate(${cx} ${cy}) scale(${s}) translate(${-fx} ${-fy})`;
const camP = (p: [number, number], s: number, fx: number, fy: number, cx = 540, cy = 700): [number, number] => [
  cx + (p[0] - fx) * s,
  cy + (p[1] - fy) * s,
];


// December snow across the whole frame: far flakes sharp, near flakes soft. Deterministic by time.
const h01s = (i: number, k: number) => {
  const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453;
  return v - Math.floor(v);
};
const Snow: React.FC<{t: number}> = ({t}) => {
  const far = [];
  for (let i = 0; i < 130; i++) {
    const sp = 38 + 46 * h01s(i, 1);
    const y = ((h01s(i, 2) * (H + 80) + sp * t) % (H + 80)) - 40;
    const x = ((h01s(i, 3) * (W + 60) + 14 * t + 22 * Math.sin(t * 0.7 + i)) % (W + 60)) - 30;
    far.push(<circle key={i} cx={x} cy={y} r={1.6 + 2.2 * h01s(i, 4)} fill="#EAF2F6" opacity={0.35 + 0.4 * h01s(i, 5)} />);
  }
  const near = [];
  for (let i = 0; i < 46; i++) {
    const sp = 90 + 80 * h01s(i, 6);
    const y = ((h01s(i, 7) * (H + 160) + sp * t) % (H + 160)) - 80;
    const x = ((h01s(i, 8) * (W + 120) + 26 * t + 40 * Math.sin(t * 0.5 + i * 1.7)) % (W + 120)) - 60;
    near.push(<circle key={i} cx={x} cy={y} r={8 + 9 * h01s(i, 9)} fill="#EAF2F6" opacity={0.16 + 0.16 * h01s(i, 10)} />);
  }
  return (
    <g>
      <defs>
        <filter id="v0bokeh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.5" /></filter>
      </defs>
      <g>{far}</g>
      <g filter="url(#v0bokeh)">{near}</g>
    </g>
  );
};

// ---------- TIMELINE (s1-a, s2-b, s6-b)
const RX0 = 100, RX1 = 700, RY = 770, DAYS = 165;
const dayX = (i: number) => RX0 + (i * (RX1 - RX0)) / (DAYS - 1);

const Timeline: React.FC<{
  t: number; scan: number; num: number; endGold: number; grant: number; dateLand: number; showEndLabel: number; grantOp?: number;
}> = ({t, scan, num, endGold, grant, dateLand, showEndLabel, grantOp = 1}) => {
  const ticks = [];
  for (let i = 0; i < DAYS; i++) {
    const lit = i / (DAYS - 1) <= scan + 1e-6;
    const last = i === DAYS - 1;
    const h = i % 5 === 0 ? 30 : 16;
    const hh = last ? h + 34 * endGold : h;
    ticks.push(
      <line key={i} x1={dayX(i)} x2={dayX(i)} y1={RY} y2={RY - hh}
        stroke={last && endGold > 0 ? C.gold : lit ? C.snow : C.fog}
        strokeWidth={last ? 2.4 + 1.6 * endGold : i % 5 === 0 ? 2 : 1.3} />,
    );
  }
  const sx = RX0 + scan * (RX1 - RX0);
  const handA = lerp(-30, 150, dateLand); // clock hand sweeps to 5 o'clock
  return (
    <g>
      {/* 165 */}
      <g opacity={num} transform={`translate(0 ${(1 - num) * 18})`}>
        <text x={92} y={600} fontFamily={SERIF} fontSize={330} fill={C.ink} letterSpacing={-6}>165</text>
        <text x={448} y={592} fontFamily={SANS} fontWeight={700} fontSize={64} letterSpacing={4} fill={C.ink}
          style={{fontStretch: '125%'}}>DAYS</text>
      </g>
      {/* ruler */}
      <line x1={RX0} x2={RX1} y1={RY + 2} y2={RY + 2} stroke={C.fix} strokeWidth={2} />
      {endGold > 0 && (
        <circle cx={dayX(DAYS - 1)} cy={RY - 30} r={40 * endGold} fill={C.gold} opacity={0.18 * (1 - 0.5 * endGold)} />
      )}
      {ticks}
      <text x={RX0} y={RY - 96} fontFamily={SANS} fontWeight={650} fontSize={42} fill={C.ink}>JULY 10TH</text>
      <text x={RX0} y={RY - 58} fontFamily={MONO} fontWeight={600} fontSize={26} fill={C.ink2} letterSpacing={2}>RECEIVED</text>
      <g opacity={showEndLabel}>
        <text x={RX1} y={RY + 62} textAnchor="end" fontFamily={SANS} fontWeight={650} fontSize={42} fill={C.ink}>DECEMBER 22ND</text>
        <text x={RX1} y={RY + 98} textAnchor="end" fontFamily={MONO} fontWeight={600} fontSize={26} fill={C.ink2} letterSpacing={2}>REVIEW ENDS</text>
      </g>
      {/* the scan head's light runs with it while it counts */}
      {scan < 1 && (
        <g>
          <defs>
            <linearGradient id="v0beam" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0" stopColor={C.glint} stopOpacity="0" />
              <stop offset="0.8" stopColor={C.glint} stopOpacity="0.16" />
              <stop offset="1" stopColor={C.gold} stopOpacity="0.35" />
            </linearGradient>
          </defs>
          <filter id="v0beamblur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="22" /></filter>
          <rect x={sx - 260} y={RY - 380} width={262} height={480} fill="url(#v0beam)" filter="url(#v0beamblur)" />
        </g>
      )}
      {/* scan head */}
      <g opacity={scan < 1 || endGold === 0 ? 1 : 0.0}>
        <line x1={sx} x2={sx} y1={RY + 18} y2={RY - 46} stroke={C.gold} strokeWidth={3} />
        <path d={`M${sx - 9} ${RY - 52} L${sx + 9} ${RY - 52} L${sx} ${RY - 40} Z`} fill={C.gold} />
      </g>
      {/* phantom run to the Federal Register box */}
      <line x1={RX1 + 10} x2={772} y1={RY - 15} y2={RY - 15} stroke={C.ink2} strokeWidth={2} strokeDasharray="7 7" />
      <text x={784} y={RY - 132} fontFamily={MONO} fontWeight={600} fontSize={28} fill={C.ink2} letterSpacing={1}>FEDERAL</text>
      <text x={784} y={RY - 98} fontFamily={MONO} fontWeight={600} fontSize={28} fill={C.ink2} letterSpacing={1}>REGISTER</text>
      <rect x={784} y={RY - 80} width={200} height={110} rx={6} fill={C.deep} fillOpacity={0.35}
        stroke={C.ink2} strokeWidth={2.2} strokeDasharray="10 8" />
      <text x={784} y={RY + 72} fontFamily={MONO} fontWeight={600} fontSize={28} fill={C.ink2} letterSpacing={2}>NOT YET</text>
      {/* grant clock */}
      <g opacity={lerp(0.28, 1, grant) * grantOp}>
        <line x1={RX0} x2={984} y1={912} y2={912} stroke={C.fix} strokeWidth={1.5} />
        <circle cx={190} cy={1010} r={84} fill={C.sea} stroke={C.snow} strokeWidth={3} />
        {Array.from({length: 12}).map((_, i) => {
          const a = (i / 12) * Math.PI * 2;
          return (
            <line key={i} x1={190 + Math.sin(a) * 70} y1={1010 - Math.cos(a) * 70} x2={190 + Math.sin(a) * 78}
              y2={1010 - Math.cos(a) * 78} stroke={C.snow} strokeWidth={i % 3 === 0 ? 3 : 1.5} />
          );
        })}
        <line x1={190} y1={1010} x2={190} y2={962} stroke={C.snow} strokeWidth={4} strokeLinecap="round" />
        <line x1={190} y1={1010} x2={190 + Math.sin((handA * Math.PI) / 180) * 62}
          y2={1010 - Math.cos((handA * Math.PI) / 180) * 62} stroke={C.snow} strokeWidth={5} strokeLinecap="round" />
        <circle cx={190} cy={1010} r={6} fill={C.snow} />
        <text x={310} y={958} fontFamily={MONO} fontWeight={600} fontSize={28} fill={C.ink2} letterSpacing={2}>DRONE GRANTS DUE</text>
        <g opacity={lerp(0.25, 1, dateLand)} transform={`translate(310 1040) scale(${lerp(1.08, 1, dateLand)}) translate(-310 -1040)`}>
          <text x={310} y={1040} fontFamily={SERIF} fontSize={80} fill={C.ink}>February 19th, 2027</text>
        </g>
        <text x={310} y={1084} fontFamily={MONO} fontWeight={600} fontSize={26} fill={C.ink2} letterSpacing={2}
          opacity={dateLand}>5 P.M. EASTERN</text>
      </g>
    </g>
  );
};

// ---------- MAP (s1-b, s4-b, s4-c, s5-b)
const MX = 90, MY = 470, MW = 900;
const MS = MW / 1000;
const P = (lon: number, lat: number) => akProject(lon, lat, {x: MX, y: MY, w: MW});
// gazetteer (assets/geo/ak-gazetteer.json) coordinates
const TOWNS: Record<string, [number, number]> = {
  ANCHORAGE: [-149.9002778, 61.2180556],
  BETHEL: [-161.7558333, 60.7922222],
  NOME: [-165.4063889, 64.5011111],
  KOTZEBUE: [-162.5966667, 66.8983333],
  FAIRBANKS: [-147.7163889, 64.8377778],
  DILLINGHAM: [-158.4575, 59.0397222],
  KODIAK: [-152.4072222, 57.79],
};
const LABEL_OFF: Record<string, [number, number, 'start' | 'end']> = {
  ANCHORAGE: [16, 42, 'start'], BETHEL: [-14, 30, 'end'], NOME: [-14, -14, 'end'], KOTZEBUE: [14, -14, 'start'],
  FAIRBANKS: [14, -12, 'start'], MCGRATH: [14, -14, 'start'], DILLINGHAM: [-14, 32, 'end'], KODIAK: [16, 30, 'start'],
  JUNEAU: [-10, -18, 'end'],
};
const route = (a: [number, number], b: [number, number], bend = 0.18) => {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  return `M${a[0]} ${a[1]} Q${mx - dy * bend} ${my + dx * bend} ${b[0]} ${b[1]}`;
};
const qPoint = (a: [number, number], b: [number, number], u: number, bend = 0.18): [number, number] => {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const c: [number, number] = [mx - dy * bend, my + dx * bend];
  const x = (1 - u) * (1 - u) * a[0] + 2 * (1 - u) * u * c[0] + u * u * b[0];
  const y = (1 - u) * (1 - u) * a[1] + 2 * (1 - u) * u * c[1] + u * u * b[1];
  return [x, y];
};

const MapDefs: React.FC = () => (
  <defs>
    <linearGradient id="v0land" x1="0" y1="0" x2="0.4" y2="1">
      <stop offset="0" stopColor={C.snow} />
      <stop offset="0.5" stopColor="#B4C2CA" />
      <stop offset="1" stopColor={C.mid} />
    </linearGradient>
    <filter id="v0relief" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="4" seed="1227" result="n" />
      <feDiffuseLighting in="n" surfaceScale="5" lightingColor="#ffffff" result="l">
        <feDistantLight azimuth="225" elevation="38" />
      </feDiffuseLighting>
      <feComposite in="l" in2="SourceGraphic" operator="in" result="lc" />
      <feBlend in="SourceGraphic" in2="lc" mode="multiply" />
    </filter>
    <filter id="v0soft" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="9" />
    </filter>
    <linearGradient id="v0sheet" x1="0" y1="0" x2="1" y2="0.6">
      <stop offset="0" stopColor={C.sheet} stopOpacity="0.05" />
      <stop offset="0.48" stopColor={C.sheet} stopOpacity="0.06" />
      <stop offset="0.52" stopColor={C.glint} stopOpacity="0.22" />
      <stop offset="0.58" stopColor={C.sheet} stopOpacity="0.06" />
      <stop offset="1" stopColor={C.sheet} stopOpacity="0.09" />
    </linearGradient>
  </defs>
);

const Land: React.FC<{dim?: number}> = ({dim = 1}) => (
  <g opacity={dim}>
    <path d={AK_GEO_PATH} transform={`translate(${MX + 10} ${MY + 14}) scale(${MS})`} fill={C.deep} opacity={0.7} />
    <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${MS})`} fill="url(#v0land)" filter="url(#v0relief)" />
    <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${MS})`} fill="none" stroke={C.snow}
      strokeWidth={1.2} vectorEffect="non-scaling-stroke" opacity={0.7} />
  </g>
);

const GoldCoast: React.FC<{reveal: number; op: number; id: string; dx?: number; dy?: number}> = ({reveal, op, id, dx = 0, dy = 0}) => (
  <g>
    <defs>
      <clipPath id={id}>
        <rect x={MX - 20 + dx} y={MY - 40 + dy} width={(MW + 60) * reveal} height={akHeight(MW) + 80} />
      </clipPath>
    </defs>
    <g clipPath={`url(#${id})`} opacity={op}>
      <path d={AK_GEO_PATH} transform={`translate(${MX + dx} ${MY + dy}) scale(${MS})`} fill="none" stroke={C.gold}
        strokeWidth={4.2} strokeDasharray="15 10" vectorEffect="non-scaling-stroke" />
    </g>
  </g>
);

const Sheet: React.FC<{lift: number; op?: number}> = ({lift, op = 1}) => (
  <g opacity={op}>
    <rect x={50 + 20 + lift * 0.6} y={420 + 26 + lift * 0.8} width={980} height={620} rx={18} fill={C.deep}
      opacity={0.32} filter="url(#v0soft)" />
    <rect x={50} y={420 - lift * 0.2} width={980} height={620} rx={18} fill="url(#v0sheet)" />
    <rect x={50} y={420 - lift * 0.2} width={980} height={620} rx={18} fill="none" stroke={C.glint} strokeOpacity={0.7}
      strokeWidth={2} />
    <rect x={53} y={424 - lift * 0.2} width={974} height={612} rx={16} fill="none" stroke={C.sea} strokeOpacity={0.6}
      strokeWidth={2} />
  </g>
);

// ---------- DOCUMENTS
const Paper: React.FC<{x: number; y: number; w: number; h: number; rot?: number; children?: React.ReactNode}> = ({
  x, y, w, h, rot = 0, children,
}) => (
  <g transform={`rotate(${rot} ${x + w / 2} ${y + h / 2})`}>
    <rect x={x + 14} y={y + 22} width={w} height={h} rx={4} fill={C.deep} opacity={0.55} filter="url(#v0soft)" />
    <rect x={x} y={y} width={w} height={h} rx={4} fill={C.paper} />
    <rect x={x} y={y} width={w} height={h} rx={4} fill="none" stroke="#ffffff" strokeOpacity={0.6} />
    {children}
  </g>
);
const DocDefs: React.FC = () => (
  <defs>
    <filter id="v0soft" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="9" />
    </filter>
    <filter id="v0ink" x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale="3" result="d" />
      <feComponentTransfer in="n" result="m">
        <feFuncA type="discrete" tableValues="1 1 0.6 1 1" />
      </feComponentTransfer>
      <feComposite in="d" in2="m" operator="in" />
    </filter>
  </defs>
);
const Bars: React.FC<{x: number; y: number; w: number; n: number; seed: number; gap?: number}> = ({x, y, w, n, seed, gap = 26}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const r = Math.abs(Math.sin(seed * 31 + i * 12.9898) * 43758.5453) % 1;
      const ww = i === n - 1 ? w * (0.35 + 0.3 * r) : w * (0.82 + 0.18 * r);
      return <rect key={i} x={x} y={y + i * gap} width={ww} height={9} rx={2} fill="#9AA7B0" opacity={0.55} />;
    })}
  </g>
);

// ---------- shots
const V0Rule: React.FC<Props> = ({film, shot, frame}) => {
  const t = frame / FPS;
  const at = (line: string, word: string, occurrence?: number) =>
    resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing) / FPS;
  const t0 = shot.from / FPS;
  const dur = shot.dur / FPS;
  const u = clamp01((t - t0) / dur);
  const id = shot.shot_id;

  let body: React.ReactNode = null;
  let kicker = '';

  if (id === 's1-a' || id === 's2-b' || id === 's6-b') {
    kicker = 'THE FAA DRONE RULE, WHITE HOUSE REVIEW';
    const tDays = at('l1', 'days');
    const tSecond = at('l2', 'second');
    const tFeb = at('l6', 'February');
    let scan = 1, num = 1, endGold = 1, grant = 0, dateLand = 0, endLbl = 1;
    let s = 1, fx = 540, fy = 760, cy = 760;
    if (id === 's1-a') {
      // already scanning at frame 0, lands on "days"
      scan = lerp(0.34, 1, ease(t, 0, tDays));
      num = decel(t, tDays - 0.05, 0.35);
      endGold = 0;
      endLbl = decel(t, at('l1', 'review'), 0.3);
      s = lerp(1.0, 1.04, ease(t, 0, dur));
    } else if (id === 's2-b') {
      endGold = decel(t, tSecond - 0.06, 0.3);
      num = 0;
      s = lerp(1.56, 1.62, u);
      fx = 692; fy = 760; cy = 760;
    } else {
      grant = 1;
      dateLand = decel(t, tFeb - 0.12, 0.4);
      s = 1; // the payoff holds still
    }
    body = (
      <g transform={camT(s, fx, fy, 540, cy)}>
        <Timeline t={t} scan={scan} num={num} endGold={endGold} grant={id === 's1-a' ? 0 : grant}
          dateLand={dateLand} showEndLabel={endLbl} grantOp={id === 's2-b' ? 0 : 1} />
      </g>
    );
  } else if (id === 's1-b' || id === 's4-b' || id === 's4-c' || id === 's5-b') {
    if (id === 's1-b') {
      kicker = "THE 2025 DRAFT'S ALASKA CLAUSE";
      const tClause = at('l1', 'clause');
      const tDraft = at('l1', 'draft');
      const tLimbo = at('l1', 'limbo');
      const reveal = ease(t, tClause, 0.85);
      const fl = t > tLimbo ? 0.35 + 0.65 * (0.5 + 0.5 * Math.cos((t - tLimbo) * Math.PI * 2 * 1.6)) : 1;
      const drop = decel(t, t0, 0.5);
      const s = lerp(1.0, 1.05, u);
      body = (
        <>
          <MapDefs />
          <g transform={camT(s, 540, 712, 540, 712)}>
            <Land />
            <GoldCoast reveal={reveal} op={fl} id="v0gc1" />
            <Sheet lift={lerp(60, 26, drop)} />
          </g>
          <text x={100} y={392} fontFamily={MONO} fontWeight={600} fontSize={34} letterSpacing={2} fill={C.ink}
            opacity={decel(t, tDraft, 0.3)}>2025 DRAFT, SECTION 1205</text>
          <text x={100} y={1130} fontFamily={SERIF} fontStyle="italic" fontSize={72} fill={C.ink}
            opacity={decel(t, tLimbo, 0.3)}>Kept or cut, not known</text>
        </>
      );
    } else if (id === 's4-b' || id === 's4-c') {
      kicker = 'WHERE ALASKA FLIES';
      const tIntra = at('l4', 'intrastate');
      const tAv = at('l4', 'aviation');
      const tAk = at('l4', 'Alaska');
      const anc = P(...TOWNS.ANCHORAGE);
      const names = Object.keys(TOWNS).filter((n) => n !== 'ANCHORAGE');
      const draw = ease(t, tIntra, 0.7);
      const pins = decel(t, tAv, 0.25);
      const bet = P(...TOWNS.BETHEL);
      // the arrowhead leaves Anchorage on "aviation" and touches down on Bethel on "Alaska"
      const fu = clamp01((t - tAv) / Math.max(0.2, tAk - tAv));
      const fuE = EASE.inOut(fu);
      const ap = qPoint(anc, bet, fuE);
      const ap2 = qPoint(anc, bet, Math.min(1, fuE + 0.01));
      const ang = (Math.atan2(ap2[1] - ap[1], ap2[0] - ap[0]) * 180) / Math.PI;
      let s = lerp(1.45, 1.5, u), fx = 650, fy = 700, cx = 540, cy = 700;
      if (id === 's4-c') {
        s = lerp(1.9, 2.0, u);
        fx = (anc[0] + bet[0]) / 2; fy = (anc[1] + bet[1]) / 2 + 30; cx = 540; cy = 720;
      }
      const ring = t > tAk ? (t - tAk) / 0.9 : -1;
      const toS = (p: [number, number]) => camP(p, s, fx, fy, cx, cy);
      body = (
        <>
          <MapDefs />
          <g transform={camT(s, fx, fy, cx, cy)}>
            <Land />
            {names.map((n) => (
              <path key={n} d={route(anc, P(...TOWNS[n]))} fill="none" stroke={C.glint}
                strokeWidth={(n === 'BETHEL' && id === 's4-c' ? 3.4 : 2.4) / s} strokeOpacity={0.9} pathLength={1}
                strokeDasharray={`${draw} 1`} strokeLinecap="round" />
            ))}
            {names.map((n) => {
              const p = P(...TOWNS[n]);
              return <circle key={n} cx={p[0]} cy={p[1]} r={(8 * pins) / s} fill={C.ink} stroke={C.deep} strokeWidth={2 / s} />;
            })}
            <circle cx={anc[0]} cy={anc[1]} r={10 / s} fill={C.glint} stroke={C.deep} strokeWidth={2 / s} />
            {ring >= 0 && ring < 1 && (
              <circle cx={bet[0]} cy={bet[1]} r={(10 + 46 * ring) / s} fill="none" stroke={C.glint}
                strokeWidth={3 / s} opacity={1 - ring} />
            )}
            {fu > 0 && (
              <g transform={`translate(${ap[0]} ${ap[1]}) rotate(${ang}) scale(${1 / s})`}>
                <path d="M14 0 L-9 -8 L-4 0 L-9 8 Z" fill={C.ink} stroke={C.deep} strokeWidth={1.5} />
              </g>
            )}
          </g>
          {/* labels in screen space so type stays the same size under the camera */}
          {[['ANCHORAGE', 1] as [string, number], ...names.map((n) => [n, pins] as [string, number])].map(([n, k]) => {
            if (id === 's4-c' && n !== 'ANCHORAGE' && n !== 'BETHEL') return null;
            const p = toS(P(...TOWNS[n]));
            const [ox, oy, anchor] = id === 's4-c' && n === 'ANCHORAGE' ? [-6, 64, 'start' as const] : LABEL_OFF[n];
            const big = id === 's4-c';
            return (
              <text key={n} x={p[0] + ox} y={p[1] + oy} textAnchor={anchor} fontFamily={SANS} fontWeight={700}
                fontSize={big ? 44 : 34} letterSpacing={1.5} fill={C.ink} stroke={C.deep} strokeWidth={5}
                paintOrder="stroke" opacity={k} style={{fontStretch: '110%'}}>
                {n === 'MCGRATH' ? 'MCGRATH' : n}
              </text>
            );
          })}
          <rect x={80} y={1150} width={720} height={60} rx={6} fill={C.deep} opacity={0.85} />
          <text x={100} y={1190} fontFamily={MONO} fontWeight={600} fontSize={28} letterSpacing={2} fill={C.ink2}>
            ILLUSTRATIVE ROUTES, NOT FLIGHT DATA
          </text>
        </>
      );
    } else {
      kicker = 'AN ALASKA VERSION OF THE RULE';
      const tAk = at('l5', 'Alaska');
      const lift = decel(t, tAk - 0.08, 0.5);
      const s = 1.32;
      body = (
        <>
          <MapDefs />
          <g transform={camT(s, 560, 690, 540, 700)}>
            <Land />
            <Sheet lift={26} op={lerp(1, 0.45, lift)} />
            {/* the Alaska piece of the sheet, cut along the coast */}
            <g transform={`translate(${-10 * lift} ${-34 * lift})`}>
              <path d={AK_GEO_PATH} transform={`translate(${MX} ${MY}) scale(${MS})`} fill={C.sheet}
                fillOpacity={0.1 + 0.12 * lift} stroke={C.glint} strokeOpacity={0.5 * lift} strokeWidth={1.4}
                vectorEffect="non-scaling-stroke" />
            </g>
            <GoldCoast reveal={1} op={1} id="v0gc5" dx={-10 * lift} dy={-34 * lift} />
          </g>
          <text x={100} y={1130} fontFamily={SERIF} fontStyle="italic" fontSize={72} fill={C.ink}>If the final rule keeps it</text>
        </>
      );
    }
  } else if (id === 's2-a') {
    kicker = 'THE WHITE HOUSE REVIEW RECORD';
    const tFin = at('l2', 'finished');
    const tRev = at('l2', 'reviewing');
    const tFaa = at('l2', 'FAA');
    const st = clamp01((t - (tFin - 0.12)) / 0.12);
    const stS = lerp(1.7, 1, EASE.accel(st));
    const hl = ease(t, tRev, 0.45);
    const s = lerp(1.0, 1.08, ease(t, t0, dur));
    const rows: [string, string][] = [
      ['AGENCY', 'FAA'], ['STAGE', 'FINAL RULE'], ['RECEIVED', 'JULY 10TH'], ['CONCLUDED', 'DECEMBER 22ND'],
    ];
    body = (
      <>
        <DocDefs />
        <g transform={camT(s, 540, 700, 540, 700)}>
          <Paper x={110} y={330} w={860} h={760} rot={-1.2}>
            <text x={160} y={404} fontFamily={MONO} fontWeight={700} fontSize={28} letterSpacing={2} fill={C.paperInk}>OIRA REGULATORY REVIEW</text>
            <line x1={160} x2={920} y1={426} y2={426} stroke={C.paperInk} strokeWidth={2} />
            {['Normalizing Unmanned Aircraft', 'Systems Beyond Visual Line', 'of Sight Operations'].map((l, i) => (
              <text key={i} x={160} y={492 + i * 54} fontFamily={SERIF} fontSize={52} fill={C.paperInk}>{l}</text>
            ))}
            {rows.map(([k, v], i) => (
              <g key={k}>
                <text x={160} y={700 + i * 60} fontFamily={MONO} fontWeight={600} fontSize={26} fill="#46545F" letterSpacing={1}>{k}</text>
                <text x={400} y={700 + i * 60} fontFamily={SANS} fontWeight={600} fontSize={36} fill={C.paperInk}>{v}</text>
              </g>
            ))}
            <rect x={388} y={960 - 42} width={540 * hl} height={58} fill={C.glint} opacity={0.45} />
            <text x={160} y={960} fontFamily={MONO} fontWeight={600} fontSize={26} fill="#46545F" letterSpacing={1}>DECISION</text>
            <text x={400} y={960} fontFamily={SANS} fontWeight={700} fontSize={36} fill={C.paperInk}>CONSISTENT WITH CHANGE</text>
            <g opacity={decel(t, tFaa, 0.3)}>
              <path d="M574 1040 Q540 1020 540 986" fill="none" stroke="#2C4C5E" strokeWidth={3} />
              <path d="M532 996 L540 978 L550 995" fill="none" stroke="#2C4C5E" strokeWidth={3} />
              <text x={590} y={1056} fontFamily={MONO} fontWeight={700} fontSize={28} fill="#2C4C5E" letterSpacing={1}>NO CHANGE DESCRIBED</text>
            </g>
            {/* the stamp */}
            {t >= tFin - 0.12 && (
              <g transform={`translate(730 590) rotate(-9) scale(${0.86 * stS})`} opacity={0.88 * st} filter="url(#v0ink)">
                <rect x={-205} y={-62} width={410} height={124} rx={8} fill="none" stroke="#1E3550" strokeWidth={7} />
                <rect x={-190} y={-48} width={380} height={96} rx={4} fill="none" stroke="#1E3550" strokeWidth={2.5} />
                <text x={0} y={-6} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={44} fill="#1E3550"
                  letterSpacing={3}>REVIEW</text>
                <text x={0} y={38} textAnchor="middle" fontFamily={SANS} fontWeight={800} fontSize={44} fill="#1E3550"
                  letterSpacing={3}>CONCLUDED</text>
              </g>
            )}
          </Paper>
        </g>
      </>
    );
  } else if (id === 's3-a' || id === 's3-b') {
    kicker = 'THE FINAL TEXT';
    const tPub = at('l3', 'published');
    const tEff = at('l3', 'effect');
    const tRead = at('l3', 'read');
    const tYet = at('l3', 'yet');
    const box = id === 's3-a' ? ease(t, tPub, 0.5) : 1;
    const eff = id === 's3-a' ? decel(t, tEff, 0.3) : 1;
    const cursor = Math.floor(t * 2.2) % 2 === 0 ? 1 : 0;
    const page = (
      <Paper x={120} y={320} w={840} h={780} rot={0.8}>
        <text x={540} y={420} textAnchor="middle" fontFamily={SERIF} fontSize={84} fill={C.paperInk}>Federal Register</text>
        <line x1={170} x2={910} y1={448} y2={448} stroke={C.paperInk} strokeWidth={3} />
        <line x1={170} x2={910} y1={456} y2={456} stroke={C.paperInk} strokeWidth={1} />
        <text x={170} y={500} fontFamily={SERIF} fontStyle="italic" fontSize={36} fill={C.paperInk}>Rules and Regulations</text>
        <text x={910} y={500} textAnchor="end" fontFamily={MONO} fontWeight={700} fontSize={26} fill={C.paperInk}>14 CFR PART 108</text>
        <Bars x={170} y={540} w={740} n={3} seed={3} />
        <defs>
          <mask id={`v0boxm${id}`} maskUnits="userSpaceOnUse" x={0} y={0} width={W} height={H}>
            <rect x={170} y={640} width={740} height={220} rx={6} fill="none" stroke="#fff" strokeWidth={12}
              pathLength={1} strokeDasharray={`${box} 1`} />
          </mask>
        </defs>
        <rect x={170} y={640} width={740} height={220} rx={6} fill="none" stroke={C.paperInk} strokeWidth={3}
          strokeDasharray="14 10" mask={`url(#v0boxm${id})`} />
        <text x={540} y={765} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={36} fill="#7D8B95"
          letterSpacing={3} opacity={clamp01((box - 0.6) / 0.4)}>NOT YET PUBLISHED</text>
        <g opacity={eff}>
          <text x={170} y={944} fontFamily={MONO} fontWeight={700} fontSize={30} fill={C.paperInk} letterSpacing={1}>EFFECTIVE DATE</text>
          <line x1={500} x2={910} y1={948} y2={948} stroke={C.paperInk} strokeWidth={2} />
          <rect x={508} y={910} width={4} height={36} fill={C.paperInk} opacity={cursor} />
        </g>
        <Bars x={170} y={1000} w={740} n={3} seed={9} />
      </Paper>
    );
    if (id === 's3-a') {
      const s = lerp(1.0, 1.04, u);
      body = (
        <>
          <DocDefs />
          <g transform={camT(s, 540, 710, 540, 710)}>{page}</g>
        </>
      );
    } else {
      // the reading lens tracks in and stops on the blank box on "read"
      const k = ease(t, t0, Math.max(0.2, tRead - t0));
      const lx = lerp(260, 540, k), ly = lerp(980, 750, k);
      const s = 1.04;
      const r = 190;
      const m = 1.8;
      body = (
        <>
          <DocDefs />
          <defs>
            <clipPath id="v0lens"><circle cx={lx} cy={ly} r={r} /></clipPath>
          </defs>
          <g transform={camT(s, 540, 710, 540, 710)}>{page}</g>
          <g clipPath="url(#v0lens)">
            <rect x={0} y={0} width={W} height={H} fill={C.paper} />
            <g transform={`translate(${lx} ${ly}) scale(${s * m}) translate(${-(540 + (lx - 540) / s)} ${-(710 + (ly - 710) / s)})`}>{page}</g>
          </g>
          <circle cx={lx} cy={ly} r={r} fill="none" stroke={C.sea} strokeWidth={16} />
          <circle cx={lx} cy={ly} r={r - 8} fill="none" stroke="#ffffff" strokeOpacity={0.5} strokeWidth={2} />
          <line x1={lx + r * 0.72} y1={ly + r * 0.72} x2={lx + r * 1.25} y2={ly + r * 1.25} stroke={C.sea} strokeWidth={34}
            strokeLinecap="round" />
          <g opacity={decel(t, tYet, 0.3)}>
            <rect x={80} y={1150} width={920} height={84} rx={8} fill={C.deep} opacity={0.9} />
            <text x={110} y={1207} fontFamily={SANS} fontWeight={700} fontSize={46} fill={C.ink} letterSpacing={1.5}
              style={{fontStretch: '110%'}}>FEDERAL REGISTER, NOT YET</text>
          </g>
        </>
      );
    }
  } else if (id === 's4-a') {
    kicker = 'THE ONLY PUBLIC TEXT';
    const tDraft = at('l4', 'draft');
    const tAff = at('l4', 'affect');
    const lift = decel(t, t0, 0.6);
    const hl1 = ease(t, tAff, 0.45);
    const hl2 = ease(t, tAff + 0.4, 0.4);
    const s = lerp(1.0, 1.07, ease(t, t0, dur));
    const lines = [
      'Because this proposed rule would apply to',
      'UAS operations for various applications',
      'expected in Alaska (e.g., aerial surveying,',
      'civic interest, etc.),',
    ];
    const hlLines = ['it could, if adopted, affect intrastate', 'aviation in Alaska.'];
    body = (
      <>
        <DocDefs />
        <g transform={camT(s, 540, 760, 540, 720)}>
          <Paper x={150} y={360} w={820} h={740} rot={3} />
          <Paper x={130} y={350} w={820} h={740} rot={1.6} />
          <g transform={`translate(0 ${lerp(30, 0, lift)}) rotate(${lerp(-3, -0.6, lift)} 540 720)`}>
            <Paper x={110} y={330} w={840} h={760}>
              <text x={160} y={400} fontFamily={MONO} fontWeight={700} fontSize={28} letterSpacing={2} fill={C.paperInk}>PROPOSED RULE</text>
              <line x1={160} x2={900} y1={420} y2={420} stroke={C.paperInk} strokeWidth={2} />
              {['Normalizing Unmanned Aircraft Systems', 'Beyond Visual Line of Sight Operations'].map((l, i) => (
                <text key={i} x={160} y={478 + i * 50} fontFamily={SERIF} fontSize={46} fill={C.paperInk}>{l}</text>
              ))}
              <g opacity={decel(t, tDraft, 0.25)} transform={`translate(0 ${lerp(-8, 0, decel(t, tDraft, 0.25))})`}>
                <rect x={160} y={572} width={430} height={62} rx={6} fill="none" stroke={C.paperInk} strokeWidth={3} />
                <text x={182} y={616} fontFamily={SANS} fontWeight={700} fontSize={38} fill={C.paperInk} letterSpacing={1}>AUGUST 7TH, 2025</text>
              </g>
              <defs>
                <clipPath id="v0hl1"><rect x={150} y={880} width={760 * hl1} height={60} /></clipPath>
                <clipPath id="v0hl2"><rect x={150} y={930} width={760 * hl2} height={60} /></clipPath>
              </defs>
              {lines.map((l, i) => (
                <text key={i} x={160} y={706 + i * 50} fontFamily={SERIF} fontSize={40} fill="#3A4852">{l}</text>
              ))}
              {hlLines.map((l, i) => (
                <g key={i}>
                  <text x={160} y={906 + i * 50} fontFamily={SERIF} fontSize={40} fill="none" stroke={C.glint}
                    strokeWidth={34} strokeLinejoin="round" opacity={0.75} clipPath={`url(#v0hl${i + 1})`}>{l}</text>
                  <text x={160} y={906 + i * 50} fontFamily={SERIF} fontSize={40} fill={C.paperInk}>{l}</text>
                </g>
              ))}
              <text x={160} y={1060} fontFamily={MONO} fontWeight={600} fontSize={24} fill="#46545F" letterSpacing={1}>THE FAA, 2025 PROPOSAL</text>
            </Paper>
          </g>
        </g>
      </>
    );
  } else if (id === 's5-a') {
    kicker = "THE FAA'S QUESTION";
    const tAsk = at('l5', 'asked');
    const tDiff = at('l5', 'differently');
    const tab = decel(t, tAsk, 0.35);
    const hinge = ease(t, tDiff - 0.05, 0.55);
    const off = lerp(30, -30, ease(t, t0, dur));
    const SY = 600; // sheet level
    const HX = 560; // hinge
    const akRidge = 'M40 960 L40 860 L90 842 L130 800 L165 812 L205 742 L240 770 L280 690 L318 724 L350 668 L392 716 L430 760 L470 742 L520 812 L560 860 L560 960 Z';
    const l48 = 'M610 960 L610 880 L660 868 L720 846 L780 858 L840 830 L900 846 L960 822 L1040 840 L1040 960 Z';
    body = (
      <>
        <defs>
          <linearGradient id="v0rock" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.snow} />
            <stop offset="0.35" stopColor={C.mid} />
            <stop offset="1" stopColor={C.lee} />
          </linearGradient>
          <filter id="v0soft" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9" /></filter>
        </defs>
        <g transform={`translate(${off} 0)`}>
          {/* ground */}
          <rect x={-60} y={960} width={1200} height={40} fill={C.lee} />
          <path d="M40 960 L40 820 L120 760 L190 700 L250 728 L330 640 L380 680 L450 700 L520 760 L560 800 L560 960 Z" fill={C.fog} opacity={0.8} />
          <path d={akRidge} fill="url(#v0rock)" />
          <path d="M205 742 L222 812 L240 770 M280 690 L300 800 L318 724 M350 668 L372 780 L392 716" fill="none" stroke={C.lee} strokeWidth={3} opacity={0.6} />
          <path d={l48} fill="url(#v0rock)" opacity={0.85} />
          {/* the break between the two places, the section is not continuous */}
          <path d="M574 900 L590 960 M590 900 L606 960" stroke={C.ink2} strokeWidth={3} />
          <text x={60} y={1040} fontFamily={SANS} fontWeight={700} fontSize={50} letterSpacing={4} fill={C.ink}
            style={{fontStretch: '125%'}}>ALASKA</text>
          <text x={630} y={1040} fontFamily={SANS} fontWeight={700} fontSize={50} letterSpacing={4} fill={C.ink2}
            style={{fontStretch: '125%'}}>LOWER 48</text>
          {/* cast shadows */}
          <rect x={HX} y={SY + 120} width={480} height={18} fill={C.deep} opacity={0.35} filter="url(#v0soft)" />
          <g transform={`rotate(${-6 * hinge} ${HX} ${SY + 12})`}>
            <rect x={40} y={SY + 140 - 60 * hinge} width={HX - 40} height={18} fill={C.deep} opacity={0.3} filter="url(#v0soft)" />
          </g>
          {/* the national sheet, right part */}
          <rect x={HX} y={SY} width={480} height={24} fill={C.sheet} fillOpacity={0.22} stroke={C.glint} strokeOpacity={0.8} strokeWidth={2} />
          {/* the Alaska part hinges on its gold seam */}
          <g transform={`rotate(${-6 * hinge} ${HX} ${SY + 12})`}>
            <rect x={40} y={SY} width={HX - 40} height={24} fill={C.sheet} fillOpacity={0.22 + 0.1 * hinge} stroke={C.glint}
              strokeOpacity={0.8} strokeWidth={2} />
            {/* comments tab hangs from the Alaska part */}
            <g opacity={tab} transform={`translate(0 ${lerp(-40, 0, tab)})`}>
              <line x1={300} x2={300} y1={SY + 24} y2={SY + 60} stroke={C.ink2} strokeWidth={2} />
              <rect x={140} y={SY - 200} width={360} height={150} rx={8} fill={C.paper} />
              <text x={160} y={SY - 140} fontFamily={SANS} fontWeight={700} fontSize={36} fill={C.paperInk} letterSpacing={1}>COMMENTS</text>
              <text x={160} y={SY - 96} fontFamily={SANS} fontWeight={700} fontSize={36} fill={C.paperInk} letterSpacing={1}>REQUESTED</text>
              <text x={440} y={SY - 84} textAnchor="middle" fontFamily={SERIF} fontSize={120} fill={C.paperInk}>?</text>
              <line x1={300} x2={300} y1={SY - 50} y2={SY} stroke={C.ink2} strokeWidth={2} />
            </g>
          </g>
          <line x1={HX} x2={HX} y1={SY - 30} y2={SY + 54} stroke={C.gold} strokeWidth={3.5} strokeDasharray="10 7" />
          <text x={600} y={SY - 26} fontFamily={MONO} fontWeight={600} fontSize={28} fill={C.ink2} letterSpacing={2}>ONE NATIONAL RULE</text>
          <text x={600} y={SY + 70} fontFamily={MONO} fontWeight={600} fontSize={24} fill={C.ink2} letterSpacing={2}>LIFT NOT TO SCALE</text>
        </g>
      </>
    );
  } else if (id === 's6-a') {
    kicker = 'THE GRANTS, A FIXED DATE';
    const tGov = at('l6', 'governments');
    const tTri = at('l6', 'Tribal');
    const tInc = at('l6', 'included');
    const g1 = decel(t, tGov, 0.25);
    const g2 = ease(t, tTri, 0.4);
    const g3 = decel(t, tInc, 0.3);
    const ty = lerp(26, -26, ease(t, t0, dur));
    const check = (x: number, y: number, k: number) => (
      <path d={`M${x} ${y} l12 14 l26 -30`} fill="none" stroke={C.paperInk} strokeWidth={6} strokeLinecap="round"
        strokeLinejoin="round" pathLength={1} strokeDasharray={`${k} 1`} />
    );
    const row = (y: number, label: string, k: number, hk = 0) => (
      <g>
        <rect x={150} y={y - 46} width={780 * hk} height={64} fill={C.glint} opacity={0.4} />
        <rect x={160} y={y - 38} width={46} height={46} rx={4} fill="none" stroke={C.paperInk} strokeWidth={3} />
        {check(168, y - 16, k)}
        <text x={232} y={y} fontFamily={SANS} fontWeight={650} fontSize={40} fill={C.paperInk}>{label}</text>
      </g>
    );
    body = (
      <>
        <DocDefs />
        <g transform={`translate(0 ${ty})`}>
          <Paper x={110} y={320} w={860} h={800} rot={-0.8}>
            <text x={160} y={392} fontFamily={MONO} fontWeight={700} fontSize={28} letterSpacing={2} fill={C.paperInk}>USDOT FUNDING NOTICE, FY2026</text>
            <line x1={160} x2={920} y1={412} y2={412} stroke={C.paperInk} strokeWidth={2} />
            <text x={160} y={476} fontFamily={SERIF} fontSize={56} fill={C.paperInk}>Drone Infrastructure</text>
            <text x={160} y={534} fontFamily={SERIF} fontSize={56} fill={C.paperInk}>Inspection Grants</text>
            <text x={160} y={604} fontFamily={MONO} fontWeight={600} fontSize={26} fill="#46545F" letterSpacing={1}>WHO CAN APPLY</text>
            {row(676, 'Governments only', g1)}
            {row(760, 'Tribal governments eligible', g2, g2)}
            {row(844, 'Federal share up to 50 percent', g3)}
            <text x={232} y={884} fontFamily={MONO} fontWeight={600} fontSize={24} fill="#46545F" letterSpacing={1}
              opacity={g3}>UNLESS WAIVED</text>
            <text x={160} y={960} fontFamily={MONO} fontWeight={600} fontSize={26} fill="#46545F" letterSpacing={1}>APPLICATIONS DUE</text>
            <rect x={160} y={978} width={420} height={60} rx={4} fill="none" stroke={C.paperInk} strokeWidth={2.5} strokeDasharray="10 7" />
            <text x={160} y={1090} fontFamily={MONO} fontWeight={700} fontSize={26} fill="#2C4C5E" letterSpacing={1}>THE NOTICE NEVER NAMES ALASKA</text>
          </Paper>
        </g>
      </>
    );
  }

  return (
    <>
    <FontStyles />
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
      <Backdrop t={t} />
      {body}
      <defs>
        <linearGradient id="v0top" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={C.zen} stopOpacity="0.95" />
          <stop offset="0.7" stopColor={C.zen} stopOpacity="0.6" />
          <stop offset="1" stopColor={C.zen} stopOpacity="0" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={W} height={230} fill="url(#v0top)" />
      <Snow t={t} />
      <Kicker text={kicker} />
    </svg>
    </>
  );
};

export default V0Rule;

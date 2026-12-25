import React from 'react';
import {EASE, FPS, W, H, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {AlaskaOutline} from '../../lib/akgeo';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ORANGE = '#E2563E';
const NAVY = '#0F1C2E';
const CREAM = '#F3EEDF';
const INKC = '#1B1A22';
const SNOW = '#E4EBF2';

// progress of an action that starts at frame `at` and lasts `d` seconds
const prog = (f: number, at: number, d: number, ease = EASE.standard) => ease(clamp01((f - at) / Math.max(1, sec(d))));

/* ---------- figures ---------- */

const Snowmachine: React.FC<{x: number; y: number; s?: number; bob?: number; spray?: number; riderOn?: boolean; look?: number}> = ({x, y, s = 1, bob = 0, spray = 0, riderOn = true, look = 0}) => (
  <g transform={`translate(${x} ${y + bob}) scale(${s})`}>
    {spray > 0 && (
      <g opacity={spray}>
        {[0, 1, 2, 3, 4].map((i) => (
          <circle key={i} cx={-150 - i * 34} cy={-12 - (i % 2) * 18} r={16 + i * 5} fill="#FFFFFF" opacity={0.75 - i * 0.12} />
        ))}
      </g>
    )}
    <ellipse cx={10} cy={14} rx={170} ry={12} fill="#000" opacity={0.18} />
    <rect x={-130} y={-28} width={170} height={34} rx={14} fill="#23252E" />
    {[-110, -80, -50, -20, 10].map((cx) => <circle key={cx} cx={cx} cy={-11} r={9} fill="#4A4E5C" />)}
    <path d="M 40 8 L 150 8 Q 178 6 182 -16" stroke="#2C2F38" strokeWidth={9} fill="none" strokeLinecap="round" />
    <path d="M -120 -26 L 80 -26 Q 140 -30 150 -58 L 70 -70 L 30 -104 L -60 -104 L -110 -70 Z" fill={ORANGE} />
    <path d="M -110 -70 L -60 -104 L -20 -104 L -40 -70 Z" fill="#B8402C" />
    <path d="M 30 -104 L 62 -146 L 76 -142 L 58 -100 Z" fill="#A9D8F5" opacity={0.85} />
    <rect x={-70} y={-118} width={70} height={18} rx={8} fill="#2B2D36" />
    {riderOn && (
      <g>
        <path d="M -50 -112 L -10 -112 L 20 -60 L 4 -52 L -22 -92 L -50 -92 Z" fill="#1F2F4D" />
        <path d="M -58 -110 Q -66 -170 -40 -200 L 0 -200 Q 18 -168 4 -112 Z" fill="#2E4A78" />
        <path d="M -8 -186 Q 30 -170 50 -132" stroke="#2E4A78" strokeWidth={22} fill="none" strokeLinecap="round" />
        <circle cx={52} cy={-130} r={11} fill="#14161C" />
        <g transform={`rotate(${look} -20 -228)`}>
          <circle cx={-20} cy={-228} r={32} fill="#1D2B4A" />
          <path d="M -6 -244 Q 16 -236 14 -214 L -4 -214 Z" fill="#7FB7E0" />
        </g>
      </g>
    )}
  </g>
);

const Robot: React.FC<{x: number; y: number; s?: number; spin: number}> = ({x, y, s = 1, spin}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={14} rx={120} ry={11} fill="#000" opacity={0.18} />
    <rect x={-110} y={-36} width={220} height={44} rx={20} fill="#2A2C34" />
    {[-80, -40, 0, 40, 80].map((cx) => <circle key={cx} cx={cx} cy={-14} r={12} fill="#555A66" />)}
    <rect x={-96} y={-112} width={192} height={78} rx={12} fill="#D9DDE3" />
    <rect x={-96} y={-70} width={192} height={12} fill={ORANGE} />
    <rect x={-6} y={-168} width={12} height={58} fill="#8A909C" />
    <rect x={-26} y={-190} width={52} height={24} rx={8} fill="#2A2C34" />
    <rect x={-26 + ((spin * 40) % 52)} y={-186} width={8} height={16} rx={3} fill={ORANGE} />
    <circle cx={84} cy={-92} r={9} fill="#7FE0B0" />
  </g>
);

const Drone: React.FC<{x: number; y: number; s?: number; f: number}> = ({x, y, s = 1, f}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -70 -6 L 70 -6" stroke="#2A2C34" strokeWidth={10} strokeLinecap="round" />
    <rect x={-30} y={-20} width={60} height={30} rx={10} fill="#D9DDE3" />
    <circle cx={0} cy={14} r={9} fill="#2A2C34" />
    {[-70, 70].map((cx) => (
      <g key={cx}>
        <rect x={cx - 4} y={-22} width={8} height={18} fill="#2A2C34" />
        <ellipse cx={cx} cy={-24} rx={46 * Math.abs(Math.cos(f * 1.7 + cx))} ry={5} fill="#8A909C" opacity={0.8} />
      </g>
    ))}
  </g>
);

const Ambulance: React.FC<{x: number; y: number; s?: number; lights: number; f: number}> = ({x, y, s = 1, lights, f}) => {
  const blink = Math.floor(f / 5) % 2 === 0;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={10} rx={190} ry={13} fill="#000" opacity={0.2} />
      <path d="M -180 -10 L -180 -170 L 70 -170 L 120 -110 L 180 -96 L 180 -10 Z" fill="#F7F7F4" />
      <path d="M 76 -160 L 116 -112 L 76 -112 Z" fill="#A9D8F5" />
      <rect x={-180} y={-70} width={360} height={18} fill="#C9302C" />
      <rect x={-110} y={-150} width={22} height={64} fill="#C9302C" />
      <rect x={-131} y={-129} width={64} height={22} fill="#C9302C" />
      <circle cx={-110} cy={-8} r={30} fill="#23252E" />
      <circle cx={110} cy={-8} r={30} fill="#23252E" />
      <circle cx={-110} cy={-8} r={12} fill="#9097A3" />
      <circle cx={110} cy={-8} r={12} fill="#9097A3" />
      <rect x={-40} y={-190} width={36} height={20} rx={5} fill={lights && blink ? '#FF3B30' : '#6B2A28'} />
      <rect x={0} y={-190} width={36} height={20} rx={5} fill={lights && !blink ? '#3B8BFF' : '#26406B'} />
      {lights > 0 && (
        <g opacity={lights * 0.5}>
          <circle cx={blink ? -22 : 18} cy={-180} r={70} fill={blink ? '#FF3B30' : '#3B8BFF'} opacity={0.35} />
        </g>
      )}
    </g>
  );
};

const Wheelchair: React.FC<{x: number; y: number; s?: number; roll: number}> = ({x, y, s = 1, roll}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={8} rx={90} ry={9} fill="#000" opacity={0.18} />
    <g transform={`rotate(${roll} -10 -52)`}>
      <circle cx={-10} cy={-52} r={56} fill="none" stroke="#2A2C34" strokeWidth={10} />
      <path d="M -10 -104 L -10 0 M -62 -52 L 42 -52" stroke="#555A66" strokeWidth={4} />
    </g>
    <circle cx={64} cy={-14} r={14} fill="#2A2C34" />
    <rect x={10} y={-66} width={46} height={30} rx={6} fill="#3B6EA8" />
    <path d="M -46 -160 L -40 -64 L 40 -64" stroke="#2A2C34" strokeWidth={9} fill="none" />
    <path d="M -36 -150 Q -38 -96 -20 -78 L 30 -78 L 34 -94 L -6 -100 Q -4 -140 -12 -160 Z" fill="#5B7FA8" />
    <path d="M 30 -84 L 52 -40 L 70 -40" stroke="#1F2F4D" strokeWidth={16} fill="none" strokeLinecap="round" />
    <circle cx={-18} cy={-186} r={26} fill="#C68F6A" />
    <path d="M -44 -192 Q -18 -226 8 -194 Q -16 -206 -44 -192 Z" fill="#3A2A20" />
  </g>
);

const Worker: React.FC<{x: number; y: number; s?: number; step: number; plant: number}> = ({x, y, s = 1, step, plant}) => {
  const a = Math.sin(step) * 18;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={6} rx={60} ry={8} fill="#000" opacity={0.18} />
      <g transform={`rotate(${a} 0 -100)`}><rect x={-12} y={-100} width={24} height={100} rx={10} fill="#1F2F4D" /></g>
      <g transform={`rotate(${-a} 0 -100)`}><rect x={-12} y={-100} width={24} height={100} rx={10} fill="#2A3B5C" /></g>
      <path d="M -34 -100 L -30 -200 Q 0 -214 30 -200 L 34 -100 Z" fill="#E9C232" />
      <rect x={-34} y={-160} width={68} height={10} fill="#F4F4F0" />
      <circle cx={0} cy={-232} r={26} fill="#C68F6A" />
      <path d="M -32 -238 Q 0 -280 32 -238 L 38 -232 L -38 -232 Z" fill={ORANGE} />
      <g transform={`translate(52 0) rotate(${(1 - plant) * -14} 0 0)`}>
        <rect x={-5} y={-300} width={10} height={300} fill="#F4F4F0" />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={-5} y={-300 + i * 50} width={10} height={25} fill="#C9302C" />)}
      </g>
      <path d="M 24 -190 L 50 -150" stroke="#E9C232" strokeWidth={20} strokeLinecap="round" />
    </g>
  );
};

/* ---------- backdrops ---------- */

const FieldSky: React.FC<{road?: boolean; horizon?: number}> = ({road = false, horizon = 760}) => (
  <g>
    <defs>
      <linearGradient id="v1sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0B1626" />
        <stop offset="1" stopColor="#35507A" />
      </linearGradient>
      <linearGradient id="v1snow" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#DCE5EE" />
        <stop offset="1" stopColor="#9FB0C4" />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={W} height={horizon} fill="url(#v1sky)" />
    {[[120, 160], [300, 240], [520, 130], [760, 210], [940, 150], [860, 330], [210, 380], [640, 300]].map(([sx, sy], i) => (
      <circle key={i} cx={sx} cy={sy} r={2.5} fill="#FFFFFF" opacity={0.6} />
    ))}
    <path d={`M 0 ${horizon} L 0 ${horizon - 120} L 140 ${horizon - 210} L 260 ${horizon - 130} L 420 ${horizon - 260} L 560 ${horizon - 150} L 700 ${horizon - 230} L 860 ${horizon - 120} L 1080 ${horizon - 200} L 1080 ${horizon} Z`} fill="#3A5276" />
    <path d={`M 420 ${horizon - 260} L 470 ${horizon - 210} L 440 ${horizon - 205} L 395 ${horizon - 235} Z M 700 ${horizon - 230} L 740 ${horizon - 192} L 690 ${horizon - 196} Z`} fill="#C9D6E4" opacity={0.7} />
    <rect x={0} y={horizon} width={W} height={H - horizon} fill="url(#v1snow)" />
    {road && <path d={`M 0 ${horizon + 150} L 1080 ${horizon + 150} L 1080 ${horizon + 260} L 0 ${horizon + 260} Z`} fill="#7D8794" />}
    {road && [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={40 + i * 190} y={horizon + 202} width={90} height={8} fill="#E9C232" />)}
  </g>
);

const Paper: React.FC<{x: number; y: number; w: number; h: number}> = ({x, y, w, h}) => (
  <g>
    <rect x={x + 14} y={y + 18} width={w} height={h} fill="#000" opacity={0.35} />
    <rect x={x} y={y} width={w} height={h} fill={CREAM} />
  </g>
);

const Bars: React.FC<{x: number; y: number; w: number; n: number; gap?: number; seed?: number}> = ({x, y, w, n, gap = 34, seed = 1}) => (
  <g>
    {Array.from({length: n}).map((_, i) => (
      <rect key={i} x={x} y={y + i * gap} width={w * (0.72 + 0.28 * Math.abs(Math.sin(i * 2.3 + seed)))} height={12} rx={6} fill="#C9C2AE" />
    ))}
  </g>
);

const Label: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; anchor?: 'start' | 'middle' | 'end'; bg?: string}> = ({x, y, text, k, size = 52, color = '#FFFFFF', anchor = 'middle', bg}) => {
  if (k <= 0) return null;
  const wdt = text.length * size * 0.62 + 40;
  const bx = anchor === 'middle' ? x - wdt / 2 : anchor === 'end' ? x - wdt : x - 20;
  return (
    <g opacity={k} transform={`translate(0 ${(1 - k) * 18})`}>
      {bg && <rect x={bx} y={y - size * 0.95} width={wdt} height={size * 1.35} rx={10} fill={bg} />}
      <text x={x} y={y} textAnchor={anchor} fontFamily={MONO} fontWeight={700} fontSize={size} fill={color} letterSpacing={1}>{text}</text>
    </g>
  );
};

const Stamp: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; rot?: number}> = ({x, y, text, k, size = 64, color = '#C9302C', rot = -7}) => {
  if (k <= 0) return null;
  const sc = lerp(1.7, 1, k);
  const wdt = text.length * size * 0.66 + 60;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`} opacity={Math.min(1, k * 1.6)}>
      <rect x={-wdt / 2} y={-size * 0.95} width={wdt} height={size * 1.5} rx={12} fill="none" stroke={color} strokeWidth={8} />
      <text x={0} y={size * 0.18} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={size} fill={color} letterSpacing={2}>{text}</text>
    </g>
  );
};

/* ---------- the map, shared by frame 0 and the payoff ---------- */

const MapScene: React.FC<{f: number; lit: number; label: number; riderX: number; spray: number; look: number; bar: number; stamp: number}> = ({f, lit, label, riderX, spray, look, bar, stamp}) => {
  const cols = 14;
  const rows = 5;
  return (
    <g>
      <rect x={0} y={0} width={W} height={H} fill={NAVY} />
      <rect x={0} y={1104} width={W} height={H - 1104} fill="#16263C" />
      <AlaskaOutline x={160} y={290} w={760} fill="#E7E2D2" stroke="#1B1A22" strokeWidth={3} shadow={6} />
      <Label x={540} y={150} text="70 MILLION ACRES" k={label} size={76} color={ORANGE} />
      <Label x={540} y={212} text="BLM'S OWN COUNT, ALASKA" k={label} size={40} color="#C9D6E4" />
      {Array.from({length: cols * rows}).map((_, i) => {
        const cx = 236 + (i % cols) * 44;
        const cy = 750 + Math.floor(i / cols) * 44;
        const on = lit * cols * rows > i;
        return <rect key={i} x={cx} y={cy} width={36} height={36} rx={5} fill={on ? ORANGE : 'none'} stroke={on ? ORANGE : '#4A5E7E'} strokeWidth={3} />;
      })}
      <rect x={60} y={1104} width={960} height={6} fill="#2C4060" />
      <Snowmachine x={riderX} y={1100} s={0.62} spray={spray} look={look} bob={Math.sin(f / 3) * (spray > 0 ? 2 : 0)} />
      {bar > 0 && (
        <g>
          <rect x={160} y={714} width={760} height={14} rx={7} fill="#2C4060" />
          <rect x={160} y={714} width={760 * bar} height={14} rx={7} fill="#E9C232" />
        </g>
      )}
      <Stamp x={540} y={520} text="COMMENTS DUE FEB 26" k={stamp} size={50} rot={-5} />
    </g>
  );
};

/* ---------- the component ---------- */

const V1Ohv: React.FC<Props> = ({film, shot, frame: f}) => {
  const at = (line: string, word: string, occurrence = 1) => resolveAt({line, word, occurrence}, film.timing);
  const id = shot.shot_id;
  const s0 = shot.from;
  const s1 = shot.from + shot.dur;
  const life = clamp01((f - s0) / Math.max(1, s1 - s0));
  let push = 1;
  let truck = 0;
  const mv = String(shot.move || '');
  if (/push|creep/.test(mv)) push = lerp(1, 1.05, EASE.inOut(life));
  if (/truck/.test(mv)) {
    truck = lerp(0, -30, EASE.inOut(life));
    push = 1.07;
  }
  let body: React.ReactNode = null;

  if (id === 's1a' || id === 's6b') {
    const first = id === 's1a';
    const tR = at('l1', 'riders');
    const t70 = at('l1', 'seventy');
    const tAc = at('l1', 'acres');
    const lit = first ? prog(f, t70, 0.9, EASE.inOut) : 1;
    const label = first ? prog(f, tAc, 0.35) : 1;
    const go = first ? prog(f, tR - sec(0.25), 0.5) : 1;
    const riderX = lerp(420, 520, go);
    const spray = first ? Math.max(0, 1 - Math.abs(f - tR) / sec(0.6)) : 0;
    const tC = at('l6', 'comment');
    const tF = at('l6', 'February');
    const bar = first ? 0 : prog(f, tC, (tF - tC) / FPS, EASE.inOut);
    const stamp = first ? 0 : prog(f, tF - sec(0.12), 0.16, EASE.decel);
    const look = first ? 0 : -14 * prog(f, tF - sec(0.2), 0.3);
    body = <MapScene f={f} lit={lit} label={label} riderX={riderX} spray={spray} look={look} bar={bar === 1 && !first ? 1 : bar} stamp={stamp} />;
  } else if (id === 's1b') {
    const tP = at('l1', 'proposed');
    const tF = at('l1', 'federal');
    const rin = prog(f, tF, 0.3);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1B1E26" />
        <Paper x={80} y={150} w={920} h={1080} />
        <text x={140} y={250} fontFamily={MONO} fontSize={34} fill="#6B6656" letterSpacing={3}>FEDERAL REGISTER</text>
        <rect x={140} y={272} width={480} height={4} fill={INKC} />
        <text x={140} y={350} fontFamily={SERIF} fontWeight={700} fontSize={50} fill={INKC}>DEPARTMENT OF THE INTERIOR</text>
        <text x={140} y={414} fontFamily={SERIF} fontSize={46} fill={INKC}>Bureau of Land Management</text>
        <g>
          {rin > 0 && <rect x={128} y={446} width={420} height={68} rx={8} fill="#E9C232" opacity={0.55 * rin} />}
          <text x={140} y={496} fontFamily={MONO} fontWeight={700} fontSize={48} fill={INKC}>RIN 1004-AF55</text>
        </g>
        <text x={140} y={612} fontFamily={SERIF} fontWeight={800} fontSize={86} fill={INKC}>Off-Highway</text>
        <text x={140} y={706} fontFamily={SERIF} fontWeight={800} fontSize={86} fill={INKC}>Vehicles</text>
        <Bars x={140} y={780} w={800} n={8} gap={40} seed={2} />
        <Stamp x={560} y={960} text="PROPOSED RULE" k={prog(f, tP - sec(0.1), 0.15, EASE.decel)} size={62} />
      </g>
    );
  } else if (id === 's2a') {
    const tD = at('l2', 'definition');
    const tFi = at('l2', 'filed');
    const hl = prog(f, tD - sec(0.15), 0.5, EASE.inOut);
    const lines = ['Off-highway vehicle means any', 'manned and unmanned motorized', 'vehicle capable of, or designed', 'for, travel on or immediately', 'over land, water, or other', 'natural terrain'];
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1B1E26" />
        <Paper x={60} y={120} w={960} h={1120} />
        <text x={120} y={240} fontFamily={SERIF} fontWeight={700} fontSize={56} fill={INKC}>Definitions</text>
        <rect x={120} y={266} width={300} height={4} fill={INKC} />
        <rect x={112} y={318} width={850 * hl} height={64} fill="#F2D64B" opacity={0.75} />
        <rect x={112} y={392} width={Math.max(0, 850 * (hl * 2 - 1))} height={64} fill="#F2D64B" opacity={0.75} />
        {lines.map((l, i) => (
          <text key={i} x={120} y={366 + i * 74} fontFamily={SERIF} fontSize={52} fill={INKC}>{l}</text>
        ))}
        <Bars x={120} y={860} w={820} n={3} gap={40} seed={5} />
        <Stamp x={640} y={990} text="FILED DEC 23" k={prog(f, tFi - sec(0.1), 0.15, EASE.decel)} size={56} color="#2A4C8C" rot={-5} />
      </g>
    );
  } else if (id === 's2b') {
    const tM = at('l2', 'manned');
    const tU = at('l2', 'unmanned');
    const tMo = at('l2', 'motorized');
    const tV = at('l2', 'vehicle');
    const rx = lerp(-260, 230, prog(f, tM - sec(0.7), 0.7, EASE.decel));
    const bx = lerp(1300, 600, prog(f, tU - sec(0.7), 0.7, EASE.decel));
    const dy = lerp(960, 600, prog(f, tMo - sec(0.3), 0.8, EASE.decel));
    const lab = prog(f, tV, 0.35);
    body = (
      <g>
        <FieldSky />
        <Snowmachine x={rx} y={990} s={1.05} spray={rx < 220 ? 0.6 : 0} bob={Math.sin(f / 3) * 2} />
        <Robot x={bx} y={990} s={1.1} spin={f / 6} />
        <Drone x={880} y={dy} s={1.5} f={f} />
        <Label x={540} y={440} text="ON OR IMMEDIATELY OVER LAND" k={lab} size={46} bg="#0B1626" />
        {lab > 0 && <path d={`M 80 1050 L 80 1072 L 1000 1072 L 1000 1050`} stroke="#E9C232" strokeWidth={6} fill="none" opacity={lab} />}
      </g>
    );
  } else if (id === 's3a') {
    const tS = at('l3', 'self-driving');
    const y = lerp(820, 600, EASE.inOut(life));
    const ring = (f - tS) / sec(0.9);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#E9EEF4" />
        {Array.from({length: 14}).map((_, i) => (
          <path key={i} d={`M 0 ${140 + i * 80} Q 540 ${110 + i * 80 + (i % 3) * 20} 1080 ${150 + i * 80}`} stroke="#D3DCE7" strokeWidth={5} fill="none" />
        ))}
        <rect x={440} y={y + 110} width={26} height={1300 - y} fill="#C6D1DE" />
        <rect x={614} y={y + 110} width={26} height={1300 - y} fill="#C6D1DE" />
        {[0, 1, 2].map((i) => {
          const r = ring - i * 0.33;
          if (r <= 0 || r > 1.6) return null;
          return <circle key={i} cx={540} cy={y - 70} r={60 + r * 340} fill="none" stroke={ORANGE} strokeWidth={8} opacity={Math.max(0, 1 - r / 1.6)} />;
        })}
        <g transform={`translate(540 ${y})`}>
          <rect x={-130} y={-150} width={50} height={300} rx={18} fill="#2A2C34" />
          <rect x={80} y={-150} width={50} height={300} rx={18} fill="#2A2C34" />
          <rect x={-90} y={-170} width={180} height={320} rx={22} fill="#D9DDE3" />
          <rect x={-90} y={-30} width={180} height={18} fill={ORANGE} />
          <circle cx={0} cy={-70} r={40} fill="#2A2C34" />
          <circle cx={0} cy={-70} r={14} fill={ring > 0 ? ORANGE : '#555A66'} />
          <rect x={-60} y={40} width={120} height={70} rx={10} fill="#BFC5CE" />
        </g>
      </g>
    );
  } else if (id === 's3b') {
    const tP = at('l3', 'proposal');
    const tM = at('l3', 'machines');
    const u = prog(f, tP - sec(0.2), 0.45, EASE.inOut);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill="#1B1E26" />
        <g transform="rotate(-3 540 640)">
          <path d="M 50 360 L 1030 330 L 1040 960 L 40 990 Z" fill={CREAM} />
          <Bars x={110} y={420} w={840} n={2} gap={40} seed={9} />
          <text x={110} y={600} fontFamily={SERIF} fontSize={74} fill={INKC}>including unmanned</text>
          <text x={110} y={700} fontFamily={SERIF} fontSize={74} fill={INKC}>and self-driving</text>
          <text x={110} y={800} fontFamily={SERIF} fontSize={74} fill={INKC}>vehicles</text>
          <rect x={108} y={614} width={660 * clamp01(u * 3)} height={10} fill={ORANGE} />
          <rect x={108} y={714} width={540 * clamp01(u * 3 - 1)} height={10} fill={ORANGE} />
          <rect x={108} y={814} width={300 * clamp01(u * 3 - 2)} height={10} fill={ORANGE} />
          <Bars x={110} y={870} w={840} n={2} gap={40} seed={4} />
        </g>
        <Label x={540} y={230} text="FEDERAL REGISTER TEXT" k={prog(f, tM, 0.3)} size={50} color="#C9D6E4" />
      </g>
    );
  } else if (id === 's4a') {
    const t7 = at('l4', 'seven');
    const tX = at('l4', 'exclusions');
    const tDef = at('l4', 'definition');
    const rows: (string | null)[] = [null, 'Emergency vehicles in emergency use', null, 'Vehicles in official use', 'Qualifying e-bikes', null, 'Powered wheelchairs'];
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        <Label x={540} y={220} text="EXCLUDED FROM THE DEFINITION" k={prog(f, tDef, 0.3)} size={48} color="#E9C232" />
        {rows.map((r, i) => {
          const k = prog(f, t7 - sec(0.1) + sec(0.06) * i, 0.25, EASE.decel);
          const x = prog(f, tX + sec(0.05) * i, 0.2, EASE.decel);
          const y = 300 + i * 112;
          return (
            <g key={i} opacity={k} transform={`translate(0 ${(1 - k) * -40})`}>
              <rect x={70} y={y} width={940} height={96} rx={14} fill="#1C2E48" />
              {r ? (
                <text x={110} y={y + 64} fontFamily={SERIF} fontSize={46} fill="#F3EEDF">{r}</text>
              ) : (
                <rect x={110} y={y + 40} width={520 + (i % 3) * 60} height={16} rx={8} fill="#3A4F70" />
              )}
              <g opacity={x} transform={`translate(950 ${y + 48})`}>
                <circle r={28} fill="none" stroke="#9FB0C4" strokeWidth={6} />
                <path d="M -18 18 L 18 -18" stroke="#9FB0C4" strokeWidth={6} />
              </g>
            </g>
          );
        })}
      </g>
    );
  } else if (id === 's4b') {
    const tE = at('l4', 'emergency', 2);
    const tW = at('l4', 'wheelchairs');
    const tN = at('l4', 'and');
    const ax = lerp(-300, 330, prog(f, s0, 1.0, EASE.decel));
    const lights = f >= tE - sec(0.05) ? 1 : 0;
    const cx = lerp(1250, 820, prog(f, tW - sec(0.8), 0.8, EASE.decel));
    const r1 = prog(f, tE + sec(0.3), 0.3);
    const r2 = prog(f, tW + sec(0.15), 0.3);
    body = (
      <g>
        <FieldSky road />
        <Ambulance x={ax} y={1000} s={1} lights={lights} f={f} />
        <Wheelchair x={cx} y={1000} s={1.05} roll={(1250 - cx) * 0.9} />
        {r1 > 0 && <ellipse cx={330} cy={905} rx={250 * lerp(1.2, 1, r1)} ry={150 * lerp(1.2, 1, r1)} fill="none" stroke="#F3EEDF" strokeWidth={6} strokeDasharray="22 14" opacity={r1} />}
        {r2 > 0 && <ellipse cx={820} cy={905} rx={150 * lerp(1.2, 1, r2)} ry={150 * lerp(1.2, 1, r2)} fill="none" stroke="#F3EEDF" strokeWidth={6} strokeDasharray="22 14" opacity={r2} />}
        <Label x={540} y={440} text="NOT COUNTED AS OHVS" k={prog(f, tN, 0.3)} size={52} bg="#0B1626" />
      </g>
    );
  } else if (id === 's5a') {
    const tE = at('l5', 'email');
    const close = prog(f, s0, (tE - s0) / FPS, EASE.inOut);
    const fly = prog(f, tE, 0.6, EASE.accel);
    const y = lerp(0, -700, fly);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        {fly > 0 && <path d={`M 540 ${760 + y} L 540 ${900}`} stroke="#E9C232" strokeWidth={10} opacity={0.6 * (1 - fly)} strokeLinecap="round" />}
        <g transform={`translate(0 ${y}) rotate(${-8 * fly} 540 600)`}>
          <rect x={250} y={430} width={580} height={360} rx={18} fill={CREAM} />
          <path d={`M 250 790 L 540 600 L 830 790`} fill="none" stroke="#C9C2AE" strokeWidth={6} />
          <path d={`M 250 430 L 540 ${lerp(250, 640, close)} L 830 430 Z`} fill="#E3DBC5" stroke="#C9C2AE" strokeWidth={6} />
          <circle cx={540} cy={lerp(330, 640, close)} r={70} fill="#2A4C8C" opacity={close} />
          <text x={540} y={lerp(330, 640, close) + 18} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={50} fill="#F3EEDF" opacity={close}>BLM</text>
        </g>
      </g>
    );
  } else if (id === 's5b') {
    const tH = at('l5', 'hundred');
    const tA = at('l5', 'Alaska');
    const tC = at('l5', 'Corporations');
    const lit = prog(f, tA, (tC - tA) / FPS, EASE.inOut);
    body = (
      <g>
        <rect x={0} y={0} width={W} height={H} fill={NAVY} />
        <Label x={540} y={420} text="ABOUT 200" k={prog(f, tH, 0.3)} size={110} color="#E9C232" />
        {Array.from({length: 200}).map((_, i) => {
          const cx = 122 + (i % 20) * 44;
          const cy = 520 + Math.floor(i / 20) * 44;
          const order = ((i * 37) % 200) / 200;
          const on = lit >= order && lit > 0;
          return <circle key={i} cx={cx} cy={cy} r={on ? 15 : 12} fill={on ? '#E9C232' : '#2C4060'} />;
        })}
        <text x={540} y={1030} textAnchor="middle" fontFamily={MONO} fontSize={48} fill="#7E90AC">DOTS ARE ILLUSTRATIVE</text>
      </g>
    );
  } else if (id === 's6a') {
    const tR = at('l6', 'rides');
    const tFl = at('l6', 'flies');
    const tWk = at('l6', 'works');
    const rx = lerp(-200, 360, prog(f, tR - sec(0.9), 1.0, EASE.decel));
    const dx = lerp(1250, 700, prog(f, tFl - sec(0.5), 0.6, EASE.decel));
    const wx = lerp(1220, 900, prog(f, tWk - sec(0.7), 0.7, EASE.decel));
    const walking = f < tWk ? 1 : 0;
    body = (
      <g>
        <FieldSky horizon={700} />
        <Snowmachine x={rx} y={1010} s={1.05} spray={Math.max(0, 1 - Math.abs(f - tR) / sec(0.7))} bob={Math.sin(f / 3) * 2} />
        <Drone x={dx} y={430 + Math.sin(f / 9) * 8} s={1.5} f={f} />
        <Worker x={wx} y={1010} s={1.0} step={walking ? f / 3 : 0} plant={prog(f, tWk, 0.25)} />
      </g>
    );
  }

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={`translate(${540 + truck} 680) scale(${push}) translate(-540 -680)`}>{body}</g>
    </svg>
  );
};

export default V1Ohv;

import React from 'react';
import {EASE, W, H, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

/* 2026-12-24-velocity-3, corrected render (fix round). Every text sits inside x 120 to 900, y 240 to 1248,
   at 48 px or more. No drone dock stands at the town: the dock exists only as a CONCEPT SKETCH (C11 is an
   interest). No Corax drone and no Corax label near the surveys (C14 is Conway and Morino's work). */

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ORANGE = '#E2563E';
const NAVY = '#0F1C2E';
const CREAM = '#F3EEDF';
const INKC = '#1B1A22';
const ROCK = '#8A6A55';
const ROCK2 = '#6E5444';
const SNOW = '#DDE6EF';
const RIVER = '#5B8FC2';
const GLOW = '#F6C552';
const SKIN1 = '#C99B7A';
const SKIN2 = '#E0B48E';
const SKIN3 = '#A87452';
const TEAL = '#2F8C8A';
const YEL = '#F2C14E';
const BLUEPRINT = '#1D4A7E';

const prog = (f: number, at: number, d: number, ease = EASE.standard) => ease(clamp01((f - at) / Math.max(1, sec(d))));

/* ---------- shared pieces ---------- */

const Sky: React.FC<{f: number; top?: string; bot?: string}> = ({f, top = '#13233A', bot = '#3A5578'}) => (
  <g>
    <defs>
      <linearGradient id="v3sky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset="1" stopColor={bot} />
      </linearGradient>
    </defs>
    <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="url(#v3sky)" />
    {[0, 1, 2].map((i) => {
      const x = ((f * (1.2 + i * 0.5) + i * 420) % 1500) - 300;
      return <ellipse key={i} cx={x} cy={360 + i * 130} rx={260} ry={34} fill="#FFFFFF" opacity={0.07} />;
    })}
  </g>
);

const Snowfall: React.FC<{f: number; n?: number}> = ({f, n = 70}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const sp = 2.2 + (i % 5) * 0.7;
      const x0 = (i * 137.5) % W;
      const y = ((f * sp + i * 97) % 1960) - 20;
      const x = x0 + Math.sin((f + i * 11) / 18) * 22;
      const r = 3.5 + (i % 3) * 2;
      return <circle key={i} cx={x} cy={y} r={r} fill="#FFFFFF" opacity={0.7} />;
    })}
  </g>
);

const Spruce: React.FC<{x: number; y: number; s?: number; c?: string}> = ({x, y, s = 1, c = '#1E3A34'}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-6} y={-10} width={12} height={22} fill="#3B2A20" />
    <path d="M 0 -150 L 34 -90 L 18 -90 L 48 -40 L 28 -40 L 60 0 L -60 0 L -28 -40 L -48 -40 L -18 -90 L -34 -90 Z" fill={c} />
    <path d="M 0 -150 L 14 -124 L -14 -124 Z" fill="#E9EEF3" opacity={0.8} />
  </g>
);

/* the lower band of every outdoor 9:16 frame: snow bank, a row of spruce, boulders, dark ground */
const Foreground: React.FC<{y0?: number; tone?: string}> = ({y0 = 1250, tone = '#22303F'}) => (
  <g>
    <path d={`M -300 ${y0 + 30} Q 200 ${y0 - 10} 540 ${y0 + 20} Q 860 ${y0 + 50} 1380 ${y0 + 10} L 1380 ${H + 300} L -300 ${H + 300} Z`} fill="#C9D4E0" />
    <path d={`M -300 ${y0 + 150} Q 300 ${y0 + 110} 700 ${y0 + 150} Q 1000 ${y0 + 175} 1380 ${y0 + 140} L 1380 ${H + 300} L -300 ${H + 300} Z`} fill={tone} />
    {[[60, 1.0], [170, 1.3], [300, 0.9], [760, 1.2], [880, 1.5], [1010, 1.0]].map(([x, s], i) => (
      <Spruce key={i} x={x} y={y0 + 160 + (i % 2) * 20} s={s} />
    ))}
    {[[420, 1520, 46], [560, 1560, 30], [640, 1500, 22], [240, 1650, 38], [900, 1700, 52]].map(([x, y, r], i) => (
      <ellipse key={i} cx={x} cy={y + (y0 - 1250)} rx={r * 1.4} ry={r} fill="#3A4656" />
    ))}
    {[[200, 1780, 1.6], [520, 1820, 2.0], [820, 1860, 1.7]].map(([x, y, s], i) => (
      <Spruce key={i} x={x} y={y + (y0 - 1250)} s={s} c="#173029" />
    ))}
  </g>
);

/* a face with eyes, brows, nose and mouth that blinks on its own clock */
type HeadSpec = {skin?: string; hair?: string; style?: 'short' | 'long' | 'beanie' | 'cap' | 'bald'; hat?: string; beard?: boolean; glasses?: boolean; seed?: number};
const Head: React.FC<HeadSpec & {cx: number; cy: number; r: number; f: number; lx?: number; ly?: number; talk?: number}> = ({cx, cy, r, f, lx = 0, ly = 0, talk = 0, skin = SKIN1, hair = '#3B2A20', style = 'short', hat = '#C9302C', beard = false, glasses = false, seed = 0}) => {
  const period = 84 + seed * 17;
  const ph = (f + seed * 23) % period;
  const blink = ph < 4 ? 0.12 : 1;
  const ex = r * 0.36;
  const ey = cy - r * 0.04 + ly * r * 0.1;
  const ox = lx * r * 0.14;
  return (
    <g>
      {style === 'long' && <path d={`M ${cx - r * 1.05} ${cy - r * 0.2} Q ${cx - r * 1.2} ${cy + r * 1.3} ${cx - r * 0.5} ${cy + r * 1.35} L ${cx + r * 0.5} ${cy + r * 1.35} Q ${cx + r * 1.2} ${cy + r * 1.3} ${cx + r * 1.05} ${cy - r * 0.2} Z`} fill={hair} />}
      <circle cx={cx - r * 0.98} cy={cy + r * 0.05} r={r * 0.2} fill={skin} />
      <circle cx={cx + r * 0.98} cy={cy + r * 0.05} r={r * 0.2} fill={skin} />
      <ellipse cx={cx} cy={cy} rx={r} ry={r * 1.08} fill={skin} />
      {beard && <path d={`M ${cx - r * 0.95} ${cy + r * 0.05} Q ${cx - r * 0.9} ${cy + r * 1.15} ${cx} ${cy + r * 1.2} Q ${cx + r * 0.9} ${cy + r * 1.15} ${cx + r * 0.95} ${cy + r * 0.05} Q ${cx + r * 0.55} ${cy + r * 0.55} ${cx} ${cy + r * 0.5} Q ${cx - r * 0.55} ${cy + r * 0.55} ${cx - r * 0.95} ${cy + r * 0.05} Z`} fill={hair} />}
      {(style === 'short' || style === 'long') && <path d={`M ${cx - r * 1.02} ${cy - r * 0.1} Q ${cx - r * 1.0} ${cy - r * 1.25} ${cx} ${cy - r * 1.15} Q ${cx + r * 1.05} ${cy - r * 1.2} ${cx + r * 1.02} ${cy - r * 0.1} Q ${cx + r * 0.6} ${cy - r * 0.7} ${cx - r * 0.2} ${cy - r * 0.62} Q ${cx - r * 0.7} ${cy - r * 0.55} ${cx - r * 1.02} ${cy - r * 0.1} Z`} fill={hair} />}
      {style === 'beanie' && (
        <g>
          <path d={`M ${cx - r * 1.04} ${cy - r * 0.3} Q ${cx} ${cy - r * 1.75} ${cx + r * 1.04} ${cy - r * 0.3} Z`} fill={hat} />
          <rect x={cx - r * 1.08} y={cy - r * 0.48} width={r * 2.16} height={r * 0.3} rx={r * 0.1} fill={hat} opacity={0.85} />
          <circle cx={cx} cy={cy - r * 1.35} r={r * 0.22} fill={hat} />
        </g>
      )}
      {style === 'cap' && (
        <g>
          <path d={`M ${cx - r * 1.02} ${cy - r * 0.35} Q ${cx} ${cy - r * 1.6} ${cx + r * 1.02} ${cy - r * 0.35} Z`} fill={hat} />
          <path d={`M ${cx + r * 0.2} ${cy - r * 0.42} L ${cx + r * 1.5} ${cy - r * 0.36} L ${cx + r * 1.0} ${cy - r * 0.22} Z`} fill={hat} />
        </g>
      )}
      <path d={`M ${cx - ex - r * 0.18 + ox} ${ey - r * 0.3} L ${cx - ex + r * 0.16 + ox} ${ey - r * 0.34}`} stroke={hair === '#E9E4DA' ? '#8A8478' : hair} strokeWidth={r * 0.09} strokeLinecap="round" />
      <path d={`M ${cx + ex - r * 0.16 + ox} ${ey - r * 0.34} L ${cx + ex + r * 0.18 + ox} ${ey - r * 0.3}`} stroke={hair === '#E9E4DA' ? '#8A8478' : hair} strokeWidth={r * 0.09} strokeLinecap="round" />
      <ellipse cx={cx - ex + ox} cy={ey} rx={r * 0.12} ry={r * 0.15 * blink} fill="#FFFFFF" />
      <ellipse cx={cx + ex + ox} cy={ey} rx={r * 0.12} ry={r * 0.15 * blink} fill="#FFFFFF" />
      <circle cx={cx - ex + ox * 1.4} cy={ey + ly * r * 0.04} r={r * 0.075 * blink} fill="#1B1A22" />
      <circle cx={cx + ex + ox * 1.4} cy={ey + ly * r * 0.04} r={r * 0.075 * blink} fill="#1B1A22" />
      {glasses && (
        <g fill="none" stroke="#1B1A22" strokeWidth={r * 0.06}>
          <circle cx={cx - ex + ox} cy={ey} r={r * 0.25} />
          <circle cx={cx + ex + ox} cy={ey} r={r * 0.25} />
          <path d={`M ${cx - ex + r * 0.25 + ox} ${ey} L ${cx + ex - r * 0.25 + ox} ${ey}`} />
        </g>
      )}
      <path d={`M ${cx + ox * 0.8} ${cy + r * 0.05} Q ${cx + r * 0.12 + ox} ${cy + r * 0.32} ${cx - r * 0.06 + ox * 0.8} ${cy + r * 0.34}`} stroke="#8A5A40" strokeWidth={r * 0.06} fill="none" strokeLinecap="round" />
      <path d={`M ${cx - r * 0.26 + ox * 0.6} ${cy + r * 0.58} Q ${cx + ox * 0.6} ${cy + r * (0.7 + 0.12 * talk)} ${cx + r * 0.26 + ox * 0.6} ${cy + r * 0.58}`} stroke="#6E3328" strokeWidth={r * 0.08} fill={talk > 0.2 ? '#6E3328' : 'none'} strokeLinecap="round" />
    </g>
  );
};

const Drone: React.FC<{x: number; y: number; s?: number; f: number; spin?: boolean; body?: string; band?: string}> = ({x, y, s = 1, f, spin = true, body = '#E3E7EC', band = ORANGE}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -70 -6 L 70 -6" stroke="#2A2C34" strokeWidth={10} strokeLinecap="round" />
    <rect x={-30} y={-20} width={60} height={30} rx={10} fill={body} />
    <rect x={-30} y={-6} width={60} height={6} fill={band} />
    <circle cx={0} cy={16} r={9} fill="#2A2C34" />
    {[-70, 70].map((cx) => (
      <g key={cx}>
        <rect x={cx - 4} y={-22} width={8} height={18} fill="#2A2C34" />
        <ellipse cx={cx} cy={-24} rx={spin ? 46 * Math.abs(Math.cos(f * 1.7 + cx)) + 6 : 40} ry={5} fill="#8A909C" opacity={0.85} />
      </g>
    ))}
  </g>
);

const Label: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; bg?: string}> = ({x, y, text, k, size = 52, color = '#FFFFFF', bg = 'rgba(15,28,46,0.86)'}) => {
  if (k <= 0) return null;
  const wdt = text.length * size * 0.62 + 44;
  return (
    <g opacity={Math.min(1, k * 1.5)} transform={`translate(0 ${(1 - k) * 18})`}>
      <rect x={x - wdt / 2} y={y - size * 0.98} width={wdt} height={size * 1.4} rx={10} fill={bg} />
      <text x={x} y={y} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={size} fill={color} letterSpacing={1}>{text}</text>
    </g>
  );
};

const Stamp: React.FC<{x: number; y: number; text: string; k: number; size?: number; color?: string; rot?: number; from?: number}> = ({x, y, text, k, size = 64, color = '#C9302C', rot = -7, from = 1.25}) => {
  if (k <= 0) return null;
  const sc = lerp(from, 1, k);
  const wdt = text.length * size * 0.66 + 60;
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sc})`} opacity={Math.min(1, k * 1.6)}>
      <rect x={-wdt / 2} y={-size * 0.95} width={wdt} height={size * 1.5} rx={12} fill="rgba(243,238,223,0.92)" stroke={color} strokeWidth={8} />
      <text x={0} y={size * 0.18} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={size} fill={color} letterSpacing={2}>{text}</text>
    </g>
  );
};

/* a full figure for field shots, with a real face */
const Person: React.FC<{x: number; y: number; s?: number; f: number; coat?: string; pants?: string; head?: HeadSpec; step?: number; arm?: number; kneel?: number; look?: number; lx?: number; children?: React.ReactNode}> = ({x, y, s = 1, f, coat = '#2E4A78', pants = '#1F2F4D', head = {}, step = 0, arm = 0, kneel = 0, look = 0, lx = 0, children}) => {
  const sw = Math.sin(step) * 16;
  const bob = Math.abs(Math.sin(step)) * -4;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={60} ry={9} fill="#000" opacity={0.2} />
      {kneel > 0.5 ? (
        <path d="M -18 -70 L -40 -20 L -10 -4 L 30 -4" stroke={pants} strokeWidth={22} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      ) : (
        <g>
          <path d={`M -10 -90 L ${-16 + sw} -2`} stroke={pants} strokeWidth={22} strokeLinecap="round" />
          <path d={`M 10 -90 L ${16 - sw} -2`} stroke={pants} strokeWidth={22} strokeLinecap="round" />
          <path d={`M ${-28 + sw} -2 L ${-4 + sw} -2`} stroke="#2A2C34" strokeWidth={12} strokeLinecap="round" />
          <path d={`M ${4 - sw} -2 L ${28 - sw} -2`} stroke="#2A2C34" strokeWidth={12} strokeLinecap="round" />
        </g>
      )}
      <g transform={`translate(0 ${(kneel > 0.5 ? 26 : 0) + bob})`}>
        <path d="M -34 -96 Q -40 -170 -20 -196 L 20 -196 Q 40 -170 34 -96 Z" fill={coat} />
        <path d="M 0 -196 L 0 -100" stroke="#000" strokeWidth={3} opacity={0.25} />
        <path d={`M 24 -180 Q ${50 + arm * 10} ${-150 - arm * 60} ${56 + arm * 6} ${-120 - arm * 90}`} stroke={coat} strokeWidth={20} fill="none" strokeLinecap="round" />
        <circle cx={56 + arm * 6} cy={-120 - arm * 90} r={10} fill={head.skin || SKIN1} />
        <path d={`M -24 -180 Q -44 -150 -40 -116`} stroke={coat} strokeWidth={20} fill="none" strokeLinecap="round" />
        <circle cx={-40} cy={-112} r={10} fill={head.skin || SKIN1} />
        <rect x={-10} y={-206} width={20} height={14} fill={head.skin || SKIN1} />
        <g transform={`rotate(${look} 0 -230)`}>
          <Head cx={0} cy={-232} r={30} f={f} lx={lx} {...head} />
        </g>
        {children}
      </g>
    </g>
  );
};

/* ---------- the slope, frame 0 and the payoff ---------- */

const MASS = 'M 600 470 Q 700 430 820 470 Q 900 540 880 640 Q 790 700 690 680 Q 610 620 600 470 Z';
const SENSORS: [number, number][] = [[640, 560], [720, 520], [800, 560], [700, 630], [820, 640], [560, 720], [880, 720], [760, 760]];

/* the number panel: drawn outside the camera push so its box stays inside x 130 to 890 at the pulse peak (T4) */
const NumCard: React.FC<{num: number; pulse: number}> = ({num, pulse}) => (
  <g opacity={num} transform={`translate(540 440) scale(${1 + 0.03 * pulse}) translate(-540 -440)`}>
    <rect x={205} y={318} width={670} height={262} rx={18} fill="rgba(15,28,46,0.62)" />
    <text x={540} y={424} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={96} fill={ORANGE}>130 MILLION</text>
    <text x={540} y={494} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={54} fill="#E7EEF5" letterSpacing={4}>CUBIC YARDS</text>
    <text x={540} y={556} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill={GLOW} letterSpacing={2}>HIGMAN'S ESTIMATE</text>
  </g>
);

const SlopeScene: React.FC<{f: number; lit: number; mass: number; num: number; pulse: number; sensors: number; op: number; droneT: number; sight: number; stamp: number; bare?: boolean}> = ({f, lit, mass, num, pulse, sensors, op, droneT, sight, stamp, bare = false}) => {
  // the drone starts above the operator, inside his line of sight, and flies up past its end toward the rock mass
  const sx = 520;
  const sy = 930;
  const dx = lerp(560, 760, EASE.inOut(droneT));
  const dy = lerp(840, 590, EASE.inOut(droneT)) - Math.sin(droneT * Math.PI) * 50;
  const creep = (f % 60) / 60;
  const endX = lerp(sx, 640, sight);
  const endY = lerp(sy - 40, 740, sight);
  return (
    <g>
      <Sky f={f} />
      <path d="M -300 1010 L 180 960 L 380 900 L 520 820 L 640 600 L 760 380 L 880 330 L 1380 460 L 1380 1010 Z" fill="#4A607E" />
      <path d="M 760 380 L 880 330 L 960 370 L 900 400 L 820 390 Z" fill={SNOW} opacity={0.9} />
      <path d="M 520 820 L 640 600 L 760 380 L 1380 460 L 1380 1010 L 380 1010 Z" fill="#56677F" opacity={0.6} />
      <path d={MASS} fill={ORANGE} opacity={0.35 + 0.35 * mass} stroke={ORANGE} strokeWidth={6} strokeDasharray="18 10" strokeDashoffset={-f * 1.5} />
      {[0, 1, 2].map((i) => {
        const t = (creep + i / 3) % 1;
        return <path key={i} d={`M ${660 + i * 60} ${500 + t * 120} l -24 34 m 0 0 l 30 4`} stroke="#FFD3C7" strokeWidth={5} fill="none" opacity={(0.3 + 0.5 * mass) * Math.sin(t * Math.PI)} />;
      })}
      {sensors > 0 && SENSORS.map(([x, y], i) => {
        const on = clamp01(sensors * 8 - i);
        const ring = (f + i * 9) % 36;
        return on > 0 ? (
          <g key={i} opacity={on}>
            <circle cx={x} cy={y} r={7} fill={YEL} stroke="#1B1A22" strokeWidth={2} />
            <circle cx={x} cy={y} r={7 + ring * 0.7} fill="none" stroke={YEL} strokeWidth={2.5} opacity={1 - ring / 36} />
          </g>
        ) : null;
      })}
      <rect x={-300} y={1000} width={W + 600} height={H} fill="#2B3A4F" />
      <path d="M -300 1060 Q 400 1040 1380 1084 L 1380 1114 Q 400 1072 -300 1092 Z" fill={RIVER} opacity={0.85} />
      <rect x={-300} y={1020} width={W + 600} height={12} fill="#7D8794" />
      <Town x={250} y={1000} s={0.95} lit={lit} f={f} />
      {!bare && <Foreground />}
      {op > 0 && (
        <g opacity={op}>
          <Person x={sx} y={1004} s={0.32} f={f} coat="#3F5E46" head={{style: 'beanie', hat: '#2E4A78', skin: SKIN2, seed: 3}} arm={0.6} look={-12} />
          {sight > 0 && (
            <g>
              <path d={`M ${sx + 4} ${sy - 18} L ${endX} ${endY}`} stroke="#FFFFFF" strokeWidth={5} strokeDasharray="14 10" opacity={sight} />
              <path d={`M ${endX - 38} ${endY - 30} L ${endX + 38} ${endY + 30}`} stroke="#FFFFFF" strokeWidth={5} opacity={sight} />
            </g>
          )}
          <Drone x={dx} y={dy} s={0.5} f={f} spin />
        </g>
      )}
      {num > 0 && <NumCard num={num} pulse={pulse} />}
      <Stamp x={540} y={390} text="PROPOSED PART 108" k={stamp} size={50} rot={-3} />
    </g>
  );
};

const House: React.FC<{x: number; y: number; s?: number; lit: number; c?: string}> = ({x, y, s = 1, lit, c = '#5C4A3E'}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-34} y={-44} width={68} height={44} fill={c} />
    <path d="M -42 -42 L 0 -78 L 42 -42 Z" fill="#E9EEF3" />
    <rect x={-20} y={-32} width={16} height={16} fill={lit > 0 ? GLOW : '#2A2F3A'} opacity={0.35 + 0.65 * lit} />
    <rect x={6} y={-32} width={16} height={16} fill={lit > 0 ? GLOW : '#2A2F3A'} opacity={0.35 + 0.65 * lit} />
  </g>
);

const Town: React.FC<{x: number; y: number; s?: number; lit: number; f: number}> = ({x, y, s = 1, lit, f}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {[[-120, 0, '#5C4A3E'], [-30, 12, '#4D5A6E'], [60, -4, '#6B3E36'], [150, 10, '#4F5B48'], [-80, 52, '#4D5A6E'], [20, 60, '#5C4A3E'], [118, 56, '#6B3E36']].map(([hx, hy, c], i) => (
      <House key={i} x={hx as number} y={hy as number} lit={clamp01(lit * 1.4 - i * 0.06)} c={c as string} />
    ))}
    {lit > 0.2 && [0, 1, 2].map((i) => (
      <circle key={i} cx={-120 + 6 + i * 4} cy={-96 - ((f * 1.5 + i * 22) % 70)} r={10 + i * 3} fill="#C9D3DE" opacity={0.25} />
    ))}
  </g>
);

/* a concept dock drawn in white line on blueprint paper (never standing on the real slope) */
const DockSketch: React.FC<{x: number; y: number; s?: number; open: number; f: number}> = ({x, y, s = 1, open, f}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} fill="none" stroke="#EAF2FB" strokeWidth={5} strokeLinejoin="round">
    <rect x={-120} y={-90} width={240} height={90} rx={10} />
    <path d="M -120 -30 L 120 -30" strokeDasharray="12 8" />
    <path d="M -150 6 L 150 6" strokeWidth={3} strokeDasharray="6 8" />
    {open > 0.25 && (
      <g transform={`translate(0 ${-102 - 26 * open})`}>
        <path d="M -60 0 L 60 0" />
        <rect x={-24} y={-16} width={48} height={24} rx={8} />
        <path d="M -60 -10 L -60 0 M 60 -10 L 60 0" />
        <ellipse cx={-60} cy={-14} rx={8 + 30 * Math.abs(Math.cos(f * 1.7))} ry={4} strokeWidth={3} />
        <ellipse cx={60} cy={-14} rx={8 + 30 * Math.abs(Math.cos(f * 1.7 + 1))} ry={4} strokeWidth={3} />
      </g>
    )}
    <g transform={`rotate(${-75 * open} -120 -90)`}><rect x={-124} y={-104} width={124} height={14} rx={5} /></g>
    <g transform={`rotate(${75 * open} 120 -90)`}><rect x={0} y={-104} width={124} height={14} rx={5} /></g>
  </g>
);

const Grid: React.FC<{bg?: string; step?: number}> = ({bg = BLUEPRINT, step = 54}) => (
  <g>
    <rect x={-300} y={-300} width={W + 600} height={H + 600} fill={bg} />
    {Array.from({length: Math.ceil((W + 600) / step)}).map((_, i) => <rect key={`v${i}`} x={-300 + i * step} y={-300} width={2} height={H + 600} fill="#FFFFFF" opacity={0.1} />)}
    {Array.from({length: Math.ceil((H + 600) / step)}).map((_, i) => <rect key={`h${i}`} x={-300} y={-300 + i * step} width={W + 600} height={2} fill="#FFFFFF" opacity={0.1} />)}
  </g>
);

/* ---------- the component ---------- */

const V3Slope: React.FC<Props> = ({film, shot, frame: f}) => {
  const at = (line: string, word: string, occurrence = 1) => resolveAt({line, word, occurrence}, film.timing);
  const id = shot.shot_id;
  const s0 = shot.from;
  const s1 = shot.from + shot.dur;
  const life = clamp01((f - s0) / Math.max(1, s1 - s0));
  const mv = String(shot.move || '');
  let push = 1;
  let truck = 0;
  if (/push|creep/.test(mv)) push = lerp(1, 1.05, EASE.inOut(life));
  if (/truck/.test(mv)) {
    truck = lerp(0, -36, EASE.inOut(life));
    push = 1.08;
  }
  let body: React.ReactNode = null;
  let overlay: React.ReactNode = null;
  let snow = true;
  // the wordless Pinterest art: no tag, no foreground under the pin's words (film_pin.json sets plan.pin_art)
  const pinArt = !!((film as any).plan && (film as any).plan.pin_art);

  if (id === 's1a' || id === 's6b') {
    if (id === 's1a') {
      const tV = at('l1', 'View');
      const tM = at('l1', 'million');
      const pulse = Math.max(0, 1 - Math.abs(f - tM) / sec(0.25));
      body = <SlopeScene f={f} lit={prog(f, tV - sec(0.15), 0.3)} mass={prog(f, 0, 1.6, EASE.inOut)} num={0} pulse={0} sensors={0} op={0} droneT={0} sight={0} stamp={0} />;
      overlay = <NumCard num={1} pulse={pulse} />;
    } else {
      const tO = at('l6', 'open');
      const tB = at('l6', 'beyond');
      const tL = at('l6', 'line');
      const lift = prog(f, tO - sec(0.25), 0.4);
      // the drone passes the end of the operator's sight line on beyond
      const droneT = clamp01((f - (tO - sec(0.1))) / Math.max(1, (tB - (tO - sec(0.1))) * 1.55));
      body = <SlopeScene f={f} lit={1} mass={0.6} num={0} pulse={0} sensors={prog(f, s0, 0.8)} op={prog(f, s0, 0.3)} droneT={droneT * lift} sight={prog(f, s0 + sec(0.2), 0.5)} stamp={pinArt ? 0 : prog(f, tL - sec(0.1), 0.15, EASE.decel)} bare={pinArt} />;
    }
  } else if (id === 's1b') {
    const tU = at('l1', 'unstable');
    const tE = at('l1', 'estimate');
    const tBut = at('l2', 'But');
    const crack = prog(f, tU - sec(0.2), 0.5, EASE.inOut);
    const shift = prog(f, tU, 2.2, EASE.inOut) + prog(f, tBut - sec(0.05), 0.25) * 0.8;
    const warn = prog(f, tBut - sec(0.05), 0.2);
    const cols = 6;
    const rows = 7;
    const sz = 150;
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#2B2420" />
        {Array.from({length: cols * rows}).map((_, i) => {
          const c = i % cols;
          const r = Math.floor(i / cols);
          const jx = (crack * (8 + ((i * 37) % 13)) + shift * (10 + r * 6)) * (c % 2 ? 1 : 0.7);
          const jy = crack * ((i * 53) % 9) + shift * (14 + c * 4);
          const x = 90 + c * sz + jx;
          const y = 330 + r * sz * 0.8 + jy;
          const hot = c >= 2 && c <= 4 && r >= 1 && r <= 4;
          return (
            <g key={i}>
              <path d={`M ${x} ${y + 26} L ${x + 26} ${y} L ${x + sz} ${y} L ${x + sz - 26} ${y + 26} Z`} fill="#A98468" />
              <rect x={x} y={y + 26} width={sz - 26} height={sz * 0.8 - 26} fill={hot ? '#B4563F' : (c + r) % 2 ? ROCK : ROCK2} />
              <path d={`M ${x + sz - 26} ${y + 26} L ${x + sz} ${y} L ${x + sz} ${y + sz * 0.8 - 26} L ${x + sz - 26} ${y + sz * 0.8}`} fill="#5A4436" />
            </g>
          );
        })}
        {[[160, 330, 300, 1150], [520, 330, 470, 1150], [820, 330, 900, 1150], [90, 640, 1000, 700]].map(([x1, y1, x2, y2], i) => (
          <path key={i} d={`M ${x1} ${y1} L ${lerp(x1, x2, crack)} ${lerp(y1, y2, crack)}`} stroke="#120E0C" strokeWidth={14 + 10 * warn} strokeLinecap="round" />
        ))}
        {Array.from({length: 18}).map((_, i) => {
          const t = ((f - tU) / sec(1.4) + i / 18) % 1;
          return f > tU ? <circle key={i} cx={120 + ((i * 151) % 860)} cy={700 + t * 420} r={8 + (i % 4) * 3} fill="#C9B8A6" opacity={0.5 * (1 - t)} /> : null;
        })}
        <rect x={-300} y={1250} width={W + 600} height={H} fill="#1C1714" />
        {Array.from({length: 22}).map((_, i) => (
          <ellipse key={i} cx={(i * 173) % 1100} cy={1300 + ((i * 97) % 560)} rx={30 + (i % 5) * 14} ry={18 + (i % 4) * 8} fill={i % 2 ? '#3A2E27' : '#4A3B31'} />
        ))}
        <rect x={0} y={0} width={W} height={H} fill="#C9302C" opacity={0.18 * warn} />
        <Label x={540} y={420} text="A SLUMPING MOUNTAIN" k={prog(f, tE - sec(0.05), 0.3)} size={50} />
      </g>
    );
    snow = false;
  } else if (id === 's2a') {
    const tC = at('l2', 'collapse');
    const slide = prog(f, tC - sec(0.25), 1.2, EASE.inOut);
    const dust = prog(f, tC, 1.0);
    const sx = lerp(0, -330, slide);
    const sy = lerp(0, 380, slide);
    body = (
      <g>
        <Sky f={f} />
        <path d="M 1380 300 L 1380 1270 L -300 1270 L -300 1040 L 160 1030 Z" fill="#4A607E" />
        <rect x={-300} y={1040} width={W + 600} height={H} fill="#2B3A4F" />
        <rect x={-300} y={1058} width={W + 600} height={12} fill="#7D8794" />
        <path d="M -300 1100 L 1380 1120 L 1380 1150 L -300 1130 Z" fill={RIVER} />
        <path d="M 760 560 Q 620 800 420 1010" stroke="#FFD3C7" strokeWidth={6} strokeDasharray="20 14" fill="none" opacity={0.7 * (1 - slide)} />
        <path d="M 400 1000 l 40 -6 m -40 6 l 10 -38" stroke="#FFD3C7" strokeWidth={6} fill="none" opacity={0.7 * (1 - slide)} />
        <g transform={`translate(${sx} ${sy}) rotate(${-8 * slide} 760 560)`}>
          <path d="M 620 560 L 900 420 L 990 470 L 960 600 L 700 690 Z" fill={ORANGE} />
          <path d="M 700 690 L 960 600 L 960 640 L 720 720 Z" fill="#A8402C" />
          <path d="M 680 600 L 760 560 L 820 590 M 790 520 L 870 500 L 900 540 M 740 650 L 840 620" stroke="#8E3424" strokeWidth={6} fill="none" strokeLinecap="round" />
          {[[700, 640, 22], [930, 500, 18], [860, 610, 14]].map(([bx, by, r], i) => <circle key={i} cx={bx} cy={by} r={r} fill="#B8482F" />)}
        </g>
        {dust > 0 && [0, 1, 2, 3, 4, 5].map((i) => (
          <circle key={i} cx={360 + i * 90 + sx * 0.2} cy={980 - (i % 3) * 50} r={40 + dust * (90 + i * 20)} fill="#B9A897" opacity={0.55 * (1 - dust * 0.6)} />
        ))}
        <Foreground />
      </g>
    );
  } else if (id === 's2b') {
    const tA = at('l2', 'access');
    const tAnd = at('l2', 'and');
    const tCut = at('l2', 'cut');
    const tU = at('l2', 'utilities');
    const fan = prog(f, tA - sec(0.35), 0.5, EASE.decel);
    const river = prog(f, tAnd - sec(0.2), 0.35);
    const snap = prog(f, tCut - sec(0.08), 0.25);
    const dark = prog(f, tU - sec(0.1), 0.3);
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#24303F" />
        {Array.from({length: 9}).map((_, i) => (
          <path key={i} d={`M ${700 + i * 40} 200 Q ${760 + i * 40} 700 ${700 + i * 44} 1270 Q ${660 + i * 40} 1600 ${720 + i * 40} 1960`} stroke="#3B4A5E" strokeWidth={4} fill="none" />
        ))}
        <path d="M 520 200 Q 440 640 600 900 Q 700 1080 560 1270 Q 430 1500 560 1960" stroke={RIVER} strokeWidth={46} fill="none" />
        <path d="M 120 1270 L 300 980 L 420 760 L 380 520 L 240 380 M 120 1270 L 40 1500 L 120 1960" stroke="#8C95A2" strokeWidth={30} fill="none" strokeLinecap="round" />
        <path d="M 120 1270 L 300 980 L 420 760 L 380 520 L 240 380 M 120 1270 L 40 1500 L 120 1960" stroke="#E9C232" strokeWidth={4} strokeDasharray="20 18" fill="none" />
        {Array.from({length: 14}).map((_, i) => (
          <Spruce key={i} x={250 + ((i * 131) % 760)} y={1360 + ((i * 67) % 480)} s={0.55} c="#1F3A33" />
        ))}
        {[[160, 1200], [260, 1030], [350, 870], [420, 700], [380, 540], [300, 430]].map(([px, py], i) => {
          const broken = i === 3 ? snap : 0;
          return (
            <g key={i}>
              <rect x={px + 60 - 6} y={py - 10} width={12} height={20} fill="#C9CFD6" />
              {i < 5 && (
                <path d={`M ${px + 60} ${py} L ${[260, 350, 420, 380, 300][i] + 60 - (i === 3 ? 30 * broken : 0)} ${[1030, 870, 700, 540, 430][i] + (i === 3 ? 60 * broken : 0)}`} stroke={GLOW} strokeWidth={5} opacity={i === 3 ? 1 - 0.5 * broken : 1} />
              )}
            </g>
          );
        })}
        {fan > 0 && (
          <g transform={`translate(1000 700) scale(${fan}) translate(-1000 -700)`}>
            <path d="M 1100 520 Q 760 540 640 620 Q 470 640 350 700 Q 330 770 420 800 Q 520 830 640 800 Q 820 880 1100 880 Z" fill="#8A6A55" />
            {[[560, 700], [700, 680], [820, 720], [460, 740], [900, 640]].map(([bx, by], i) => <circle key={i} cx={bx} cy={by} r={18 + (i % 3) * 8} fill="#6E5444" />)}
          </g>
        )}
        {river > 0 && <path d="M 560 780 Q 600 860 520 900 Q 480 880 500 820 Z" fill="#8A6A55" opacity={river} />}
        {fan > 0.6 && <path d="M 380 740 l 50 50 m 0 -50 l -50 50" stroke="#FF6B5A" strokeWidth={12} strokeLinecap="round" opacity={clamp01((fan - 0.6) * 3)} />}
        <g transform="translate(230 400) scale(2.2)">
          {[[-40, -30], [10, -40], [50, -10], [-20, 10], [30, 26], [-60, 20]].map(([hx, hy], i) => (
            <g key={i}>
              <rect x={hx - 14} y={hy - 14} width={28} height={28} fill="#5C4A3E" />
              <rect x={hx - 6} y={hy - 6} width={12} height={12} fill={GLOW} opacity={1 - 0.85 * dark} />
            </g>
          ))}
        </g>
        <Label x={510} y={1010} text="COULD BLOCK THE RIVER" k={river} size={48} />
      </g>
    );
    snow = false;
  } else if (id === 's3a') {
    const t3 = at('l3', 'three');
    const draw = clamp01((f - s0) / sec(1.2));
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#3A2C22" />
        {Array.from({length: 16}).map((_, i) => <rect key={i} x={-300} y={i * 130} width={W + 600} height={3} fill="#2A1F18" opacity={0.6} />)}
        <g transform={`rotate(-3 540 700)`}>
          <rect x={114} y={318} width={860} height={860} fill="#000" opacity={0.35} />
          <rect x={100} y={300} width={860} height={860} fill={CREAM} />
          {Array.from({length: 14}).map((_, i) => <rect key={i} x={100} y={360 + i * 56} width={860} height={2} fill="#C8D3E0" />)}
          <path d="M 160 1000 L 360 900 L 520 700 L 640 520 L 760 480 L 900 560" stroke="#3B3A40" strokeWidth={6} fill="none" strokeDasharray="1400" strokeDashoffset={1400 * (1 - draw)} />
          <path d="M 560 640 Q 620 600 700 610 Q 720 680 640 700 Z" stroke={ORANGE} strokeWidth={5} fill="none" opacity={draw} />
          <path d="M 600 660 l 40 40 m -20 -40 l 30 50" stroke="#3B3A40" strokeWidth={4} opacity={draw} />
        </g>
        <g transform="rotate(-18 600 1420)">
          <rect x={300} y={1400} width={560} height={30} rx={6} fill={YEL} />
          <path d="M 860 1400 L 920 1415 L 860 1430 Z" fill="#E9C9A0" />
          <rect x={270} y={1400} width={34} height={30} rx={4} fill="#C9302C" />
        </g>
        <rect x={160} y={1560} width={260} height={180} rx={14} fill="#55606C" transform="rotate(8 290 1650)" />
        <Stamp x={300} y={470} text="2023" k={prog(f, t3 - sec(0.1), 0.15, EASE.decel)} size={110} rot={-8} />
      </g>
    );
    snow = false;
  } else if (id === 's3b') {
    const tH = at('l3', 'Higman');
    const tC = at('l3', 'contacted');
    const lift = prog(f, tH - sec(0.2), 0.4);
    const arc = prog(f, tC - sec(0.2), 0.7, EASE.inOut);
    const cr = prog(f, s0, 1.0, EASE.inOut);
    const px = 660;
    const py = 1060;
    const S = 1.7;
    const hx = 170;
    const hy = 1040;
    const ph = {x: px + (56 + lift * 6 + 10) * S, y: py + (26 - 120 - lift * 90 - 20) * S};
    const t = arc;
    const ax = (1 - t) * (1 - t) * ph.x + 2 * (1 - t) * t * 420 + t * t * hx;
    const ay = (1 - t) * (1 - t) * ph.y + 2 * (1 - t) * t * 520 + t * t * (hy - 80);
    body = (
      <g>
        <Sky f={f} />
        <path d="M -300 1080 L 300 1060 L 560 1000 L 1380 760 L 1380 1300 L -300 1300 Z" fill="#5A6D86" />
        <rect x={-300} y={1080} width={W + 600} height={H} fill="#2B3A4F" />
        <path d={`M 380 1070 l ${70 * cr} ${-22 * cr} l ${50 * cr} ${16 * cr} l ${80 * cr} ${-38 * cr}`} stroke="#120E0C" strokeWidth={10} fill="none" strokeLinecap="round" />
        <g transform={`translate(${hx} ${hy})`}>
          <rect x={-60} y={-70} width={120} height={70} fill="#4D5A6E" />
          <path d="M -70 -68 L 0 -110 L 70 -68 Z" fill="#DDE6EF" />
          <rect x={-16} y={-50} width={32} height={26} fill={GLOW} opacity={0.4 + 0.6 * arc} />
        </g>
        <Person x={px} y={py} s={S} f={f} coat="#3F5E46" head={{style: 'beanie', hat: '#C9302C', hair: '#6B4A32', beard: true, skin: SKIN1, seed: 1}} kneel={1} arm={lift} look={-6 * lift} lx={lerp(-0.6, 0.6, lift)}>
          <rect x={46 + lift * 6} y={-150 - lift * 90} width={22} height={38} rx={4} fill="#1B1A22" />
          <rect x={-70} y={-130} width={40} height={52} rx={4} fill={CREAM} stroke="#6B6656" strokeWidth={3} />
        </Person>
        {arc > 0 && arc < 1 && <circle cx={ax} cy={ay} r={14} fill={GLOW} />}
        {arc > 0 && [0, 1, 2].map((i) => <circle key={i} cx={ph.x} cy={ph.y} r={20 + ((f * 3 + i * 20) % 60)} fill="none" stroke={GLOW} strokeWidth={4} opacity={0.6 * (1 - ((f * 3 + i * 20) % 60) / 60)} />)}
        <Foreground y0={1260} />
      </g>
    );
  } else if (id === 's3c') {
    const tC = at('l3', 'Corax');
    const tL = at('l3', 'local');
    const tCo = at('l3', 'company');
    const lit = prog(f, tC - sec(0.1), 0.25);
    const scan = (f - s0) / sec(2.0);
    body = (
      <g>
        <Sky f={f} />
        <path d="M -300 820 L 260 600 L 420 680 L 640 470 L 860 640 L 1380 560 L 1380 1020 L -300 1020 Z" fill="#4A607E" />
        <path d="M 640 470 L 700 520 L 660 530 L 600 510 Z" fill={SNOW} />
        <rect x={-300} y={1000} width={W + 600} height={H} fill="#2B3A4F" />
        <rect x={250} y={740} width={580} height={280} fill="#5E6B7A" />
        <path d="M 230 750 L 540 640 L 850 750 Z" fill="#E9EEF3" />
        <rect x={290} y={800} width={240} height={170} fill="#1D2633" />
        <rect x={290} y={800} width={240} height={170} fill={GLOW} opacity={0.55 * lit} />
        <rect x={330} y={830} width={160} height={100} rx={6} fill="#10161F" opacity={0.3 + 0.7 * lit} />
        {lit > 0 && [0, 1, 2, 3, 4].map((i) => (
          <path key={i} d={`M 340 ${850 + i * 16} Q 380 ${838 + i * 16 + Math.sin(scan + i) * 6} 420 ${852 + i * 16} T 480 ${848 + i * 16}`} stroke={i === 2 ? ORANGE : '#7FE0B0'} strokeWidth={3} fill="none" opacity={lit} />
        ))}
        <rect x={410} y={930} width={6} height={30} fill="#10161F" />
        <rect x={600} y={850} width={150} height={170} fill="#3B4654" />
        <circle cx={735} cy={940} r={6} fill="#C9CFD6" />
        <path d="M 290 800 L 530 800 L 530 970 L 290 970 Z M 410 800 L 410 970" stroke="#C9CFD6" strokeWidth={8} fill="none" />
        <Foreground y0={1255} />
        <Label x={540} y={400} text="CORAX LLC" k={prog(f, tC + sec(0.2), 0.25)} size={54} color={GLOW} />
        <Label x={510} y={500} text="BILLMEIER AND YOUNG" k={prog(f, tL - sec(0.05), 0.3)} size={48} />
        <Label x={540} y={600} text="GEOSPATIAL DATA" k={prog(f, tCo - sec(0.05), 0.3)} size={48} />
      </g>
    );
  } else if (id === 's4a') {
    const tH = at('l4', 'Higman');
    const walk = clamp01((f - s0) / Math.max(1, s1 - s0));
    const x1 = lerp(250, 560, walk);
    const x2 = lerp(-40, 300, walk);
    const yOn = (x: number) => 1120 - (x / 1080) * 380;
    body = (
      <g>
        <Sky f={f} />
        <path d="M 620 940 L 1080 540 L 1380 540 L 1380 800 Z" fill="#4A607E" />
        <path d="M 860 740 Q 940 700 1000 730 Q 1010 780 950 790 Q 880 790 860 740 Z" fill={ORANGE} opacity={0.6} />
        <path d="M -300 1222 L 1380 625 L 1380 2300 L -300 2300 Z" fill="#E1E8EF" />
        {[[120, 1300, 34], [700, 1240, 26], [930, 1120, 40], [420, 1500, 50], [820, 1620, 36]].map(([x, y, r], i) => (
          <ellipse key={i} cx={x} cy={y} rx={r * 1.4} ry={r} fill="#9AA6B4" />
        ))}
        {[[80, 1760, 1.6], [980, 1700, 1.8], [560, 1900, 1.4]].map(([x, y, s], i) => <Spruce key={i} x={x} y={y} s={s} />)}
        <Person x={x2} y={yOn(x2)} s={1.38} f={f} coat={ORANGE} pants="#2A2C34" head={{style: 'cap', hat: '#55606C', hair: '#2A1C14', glasses: true, skin: SKIN3, seed: 2}} step={f / 3 + 2} arm={0.15} look={-6} lx={0.5}>
          <rect x={52} y={-200} width={10} height={170} fill="#C9CFD6" />
          <circle cx={57} cy={-204} r={13} fill={YEL} stroke="#1B1A22" strokeWidth={3} />
        </Person>
        <Person x={x1} y={yOn(x1)} s={1.5} f={f} coat={TEAL} pants="#1F2F4D" head={{style: 'long', hair: '#6B3A22', skin: SKIN2, seed: 5}} step={f / 3} arm={0.25} look={-8} lx={0.6}>
          <rect x={50} y={-210} width={10} height={170} fill="#C9CFD6" />
          <circle cx={55} cy={-214} r={13} fill={YEL} stroke="#1B1A22" strokeWidth={3} />
          <g transform="translate(-62 -128) scale(0.72)">
            <Drone x={0} y={0} f={f} spin={false} body={YEL} band={TEAL} />
          </g>
        </Person>
        <Label x={510} y={400} text="GEOMORPHOLOGISTS" k={prog(f, s0, 0.3)} size={54} />
        <Label x={510} y={490} text="CONWAY AND MORINO" k={prog(f, tH - sec(0.05), 0.3)} size={48} color={GLOW} />
      </g>
    );
    snow = true;
  } else if (id === 's4b') {
    const tC = at('l4', 'covered');
    const tD = at('l4', 'drone');
    const spread = prog(f, tC - sec(0.1), 1.6, EASE.inOut);
    const move = prog(f, tC + sec(0.6), 2.4, EASE.inOut);
    const fly = clamp01((f - (tD - sec(0.6))) / Math.max(1, s1 - (tD - sec(0.6))));
    const lanes = 4;
    const laneT = fly * lanes;
    const li = Math.min(lanes - 1, Math.floor(laneT));
    const lt = laneT - li;
    const dxx = li % 2 ? lerp(880, 200, lt) : lerp(200, 880, lt);
    const dyy = 520 + li * 140;
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#C9D3DE" />
        {Array.from({length: 18}).map((_, i) => (
          <path key={i} d={`M -100 ${280 + i * 92} Q 540 ${240 + i * 92 + (i % 2) * 40} 1180 ${300 + i * 92}`} stroke="#8F9DAE" strokeWidth={3} fill="none" />
        ))}
        <path d="M 380 440 Q 640 410 860 500 Q 920 720 800 900 Q 560 940 420 840 Q 330 640 380 440 Z" fill={ORANGE} opacity={0.18} stroke={ORANGE} strokeWidth={4} strokeDasharray="14 10" />
        {Array.from({length: 24}).map((_, i) => {
          const x = 160 + (i % 6) * 150 + ((i * 29) % 40);
          const y = 470 + Math.floor(i / 6) * 150 + ((i * 17) % 50);
          const on = spread * 24 > i;
          const inMass = x > 380 && x < 880 && y > 440 && y < 920;
          const len = (inMass ? 46 : 14) * move;
          return on ? (
            <g key={i}>
              {len > 1 && <path d={`M ${x} ${y} l ${-len * 0.45} ${len}`} stroke={inMass ? '#C9302C' : '#55606C'} strokeWidth={6} strokeLinecap="round" />}
              {len > 8 && <path d={`M ${x - len * 0.45} ${y + len} l -12 -8 m 12 8 l 4 -14`} stroke={inMass ? '#C9302C' : '#55606C'} strokeWidth={5} strokeLinecap="round" />}
              <circle cx={x} cy={y} r={12} fill={YEL} stroke="#1B1A22" strokeWidth={3} />
            </g>
          ) : null;
        })}
        {fly > 0 && (
          <g transform={`translate(${dxx} ${dyy})`}>
            <circle cx={0} cy={0} r={70} fill="#000" opacity={0.08} />
            {[[-38, -38], [38, -38], [-38, 38], [38, 38]].map(([rx, ry], i) => (
              <g key={i}>
                <path d={`M 0 0 L ${rx} ${ry}`} stroke="#2A2C34" strokeWidth={9} />
                <circle cx={rx} cy={ry} r={22} fill="#8A909C" opacity={0.6} />
              </g>
            ))}
            <rect x={-18} y={-18} width={36} height={36} rx={8} fill={YEL} stroke={TEAL} strokeWidth={5} />
          </g>
        )}
        {/* Conway and Morino from above, the drone's controller in hand */}
        {[[200, 1030, TEAL, '#6B3A22'], [290, 1060, ORANGE, '#55606C']].map(([x, y, c, h], i) => (
          <g key={i} transform={`translate(${x} ${y})`}>
            <ellipse cx={0} cy={6} rx={40} ry={30} fill="#000" opacity={0.12} />
            <ellipse cx={0} cy={0} rx={36} ry={26} fill={c as string} />
            <circle cx={0} cy={-4} r={18} fill={h as string} />
            {i === 0 && <rect x={22} y={-14} width={26} height={16} rx={4} fill="#1B1A22" />}
          </g>
        ))}
        {fly > 0 && <path d={`M 248 1016 L ${dxx} ${dyy}`} stroke={TEAL} strokeWidth={3} strokeDasharray="6 10" opacity={0.6} />}
        {Array.from({length: 10}).map((_, i) => (
          <Spruce key={i} x={120 + ((i * 113) % 860)} y={1380 + ((i * 71) % 420)} s={0.6} c="#3F5E46" />
        ))}
        <Label x={540} y={400} text="THE SLOPE IS MOVING" k={prog(f, tC + sec(0.9), 0.3)} size={50} />
      </g>
    );
    snow = false;
  } else if (id === 's5a') {
    const tB = at('l5', 'Billmeier');
    const tI = at('l5', 'interested');
    const tIn = at('l5', 'in');
    const up = prog(f, tB - sec(0.2), 0.4);
    const down = prog(f, tI - sec(0.3), 0.35);
    const sketch = prog(f, tI - sec(0.1), Math.max(0.6, (tIn - tI) / 30 + 0.5), EASE.inOut);
    const lx = lerp(0, 0.9, up) * (1 - down) + lerp(0, -0.2, down);
    const ly = lerp(0, -0.5, up) * (1 - down) + 0.8 * down;
    // the sketch path on the tablet screen (tablet local px), the stylus follows its drawing point
    const pts: [number, number][] = [[60, 150], [60, 110], [200, 110], [200, 150], [60, 150], [70, 100], [130, 72], [190, 100]];
    const segs = pts.length - 1;
    const sp = sketch * segs;
    const si = Math.min(segs - 1, Math.floor(sp));
    const stt = sp - si;
    const tip: [number, number] = [lerp(pts[si][0], pts[si + 1][0], stt), lerp(pts[si][1], pts[si + 1][1], stt)];
    const drawn = pts.slice(0, si + 1).concat([tip]);
    const TX = 400;
    const TY = 880;
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#28313E" />
        <rect x={500} y={300} width={480} height={600} fill="#1C2B44" />
        <path d="M 500 780 L 620 600 L 720 660 L 830 470 L 980 640 L 980 900 L 500 900 Z" fill="#4A607E" />
        <path d="M 790 520 Q 850 490 910 530 Q 920 590 860 600 Q 800 580 790 520 Z" fill={ORANGE} opacity={0.65} />
        <path d="M 560 860 L 760 650" stroke="#FFFFFF" strokeWidth={5} strokeDasharray="14 10" opacity={0.85} />
        <path d="M 735 625 L 785 675" stroke="#FFFFFF" strokeWidth={6} />
        {Array.from({length: 14}).map((_, i) => (
          <circle key={i} cx={510 + ((i * 97 + f * 2) % 460)} cy={310 + ((i * 61 + f * 3) % 580)} r={4} fill="#FFFFFF" opacity={0.7} />
        ))}
        <rect x={500} y={300} width={480} height={600} fill="none" stroke="#5E6B7A" strokeWidth={18} />
        <rect x={733} y={300} width={14} height={600} fill="#5E6B7A" />
        {/* Billmeier, chest up, a tablet in his hands */}
        <path d="M 60 1260 Q 70 1000 200 950 L 460 950 Q 590 1000 600 1260 Z" fill="#2E4A78" />
        <path d="M 290 950 L 330 1020 L 370 950 Z" fill="#E9EEF3" />
        <rect x={300} y={880} width={60} height={80} fill={SKIN1} />
        <Head cx={330} cy={780} r={100} f={f} lx={lx} ly={ly} skin={SKIN1} hair="#E9E4DA" style="short" beard seed={4} />
        <g transform={`translate(${TX} ${TY}) rotate(-6)`}>
          <rect x={0} y={0} width={260} height={190} rx={16} fill="#1B1A22" />
          <rect x={12} y={12} width={236} height={166} rx={8} fill="#EAF1F7" />
          <path d="M 30 165 L 90 130 L 140 150 L 230 80" stroke="#8F9DAE" strokeWidth={4} fill="none" />
          <polyline points={drawn.map((p) => p.join(',')).join(' ')} stroke="#2E4A78" strokeWidth={6} fill="none" strokeLinejoin="round" strokeLinecap="round" />
          <circle cx={-8} cy={120} r={26} fill={SKIN1} />
          <g transform={`translate(${tip[0]} ${tip[1]})`}>
            <path d="M 0 0 L 40 70" stroke="#1B1A22" strokeWidth={8} strokeLinecap="round" />
            <circle cx={46} cy={86} r={26} fill={SKIN1} />
          </g>
        </g>
        <rect x={-300} y={1250} width={W + 600} height={H} fill="#5C4A3E" />
        <rect x={-300} y={1250} width={W + 600} height={18} fill="#7A6352" />
        <rect x={640} y={1330} width={110} height={130} rx={14} fill="#C9302C" />
        <path d="M 750 1360 Q 800 1395 750 1430" stroke="#C9302C" strokeWidth={14} fill="none" />
        {Array.from({length: 7}).map((_, i) => <rect key={i} x={-300} y={1400 + i * 80} width={W + 600} height={3} fill="#4A3B31" />)}
        <Label x={510} y={400} text="BILLMEIER, CORAX" k={prog(f, tB - sec(0.05), 0.3)} size={48} />
      </g>
    );
    snow = false;
  } else if (id === 's5b') {
    const tD = at('l5', 'docks');
    const tU = at('l5', 'unstable');
    const tM = at('l5', 'mountains');
    const open = prog(f, tD - sec(0.25), 0.4, EASE.inOut);
    const p1 = prog(f, tU - sec(0.08), 0.3);
    const p2 = prog(f, tU + sec(0.36), 0.3);
    const p3 = prog(f, tM - sec(0.05), 0.3);
    const draw = prog(f, s0, 0.6, EASE.inOut);
    body = (
      <g>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#3A2C22" />
        <g>
          <rect x={60} y={260} width={960} height={1000} fill={BLUEPRINT} />
          <g clipPath="url(#v3bp)">
            <Grid />
          </g>
          <defs><clipPath id="v3bp"><rect x={60} y={260} width={960} height={1000} /></clipPath></defs>
          <rect x={60} y={260} width={960} height={1000} fill="none" stroke="#EAF2FB" strokeWidth={4} opacity={0.6} />
          <path d="M 90 1180 L 300 960 L 420 1020 L 560 880 L 700 960" stroke="#EAF2FB" strokeWidth={3} fill="none" opacity={0.35 * draw} strokeDasharray="10 10" />
          <g opacity={draw}>
            <DockSketch x={520} y={880} s={1.2} open={open} f={f} />
          </g>
          <g opacity={p1} fill="none" stroke="#EAF2FB" strokeWidth={4}>
            <path d="M 170 700 L 310 700 L 290 640 L 190 640 Z M 200 670 L 300 670 M 240 640 L 230 700 M 270 640 L 270 700 M 240 700 L 240 760 M 200 760 L 280 760" />
          </g>
          <g opacity={p2} fill="none" stroke="#EAF2FB" strokeWidth={4}>
            <path d="M 800 780 L 800 640 M 780 780 L 820 780" />
            {[0, 1, 2].map((i) => <path key={i} d={`M ${800 - 26 - i * 20} ${628 - i * 16} Q 800 ${604 - i * 26} ${800 + 26 + i * 20} ${628 - i * 16}`} opacity={0.5 + 0.5 * Math.sin((f + i * 6) / 4)} />)}
          </g>
          <g opacity={p3} fill="none" stroke="#EAF2FB" strokeWidth={4}>
            {[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={i} d={`M ${300 + i * 70} 930 L ${300 + i * 70} 990`} />)}
            <path d="M 300 945 L 720 945 M 300 975 L 720 975" />
          </g>
        </g>
        <rect x={700} y={1330} width={360} height={26} rx={6} fill={YEL} transform="rotate(-10 880 1343)" />
        <rect x={120} y={1420} width={420} height={60} rx={6} fill="#C9CFD6" transform="rotate(4 330 1450)" />
        {Array.from({length: 9}).map((_, i) => <rect key={i} x={140 + i * 44} y={1424} width={3} height={20} fill="#55606C" transform="rotate(4 330 1450)" />)}
        <Label x={510} y={370} text="CONCEPT SKETCH" k={draw} size={50} color={GLOW} />
        <Label x={250} y={570} text="POWER" k={p1} size={50} />
        <Label x={670} y={570} text="CONNECTIVITY" k={p2} size={50} />
        <Label x={520} y={1080} text="WILDLIFE PROTECTION" k={p3} size={50} color={GLOW} />
      </g>
    );
    snow = false;
  } else if (id === 's6a') {
    const tP = at('l6', 'proposed');
    const tPa = at('l6', 'Part');
    const slide = prog(f, s0, 0.35, EASE.decel);
    const hl = prog(f, tPa - sec(0.08), 0.3, EASE.inOut);
    const dia = 1;
    const fly = prog(f, s0 + sec(0.3), Math.max(0.3, (s1 - s0) / 30 - 0.4), EASE.inOut);
    const oy = lerp(700, 0, slide);
    body = (
      <g>
        <Grid />
        <g transform={`translate(0 ${oy})`}>
          <rect x={94} y={218} width={900} height={1030} fill="#000" opacity={0.35} />
          <rect x={80} y={200} width={900} height={1030} fill={CREAM} />
          <rect x={128} y={330} width={500 * hl} height={130} fill="#F2D64B" opacity={0.7} />
          <text x={150} y={430} fontFamily={SERIF} fontWeight={800} fontSize={110} fill={INKC}>Part 108</text>
          <rect x={150} y={480} width={640} height={4} fill={INKC} />
          {/* diagram: the pilot's sight circle, a drone outside it */}
          <g opacity={dia}>
            <circle cx={300} cy={680} r={140} fill="rgba(46,74,120,0.10)" stroke="#1F2F4D" strokeWidth={8} strokeDasharray="18 12" />
            <circle cx={300} cy={662} r={20} fill="#1F2F4D" />
            <path d="M 300 684 L 300 744 M 274 712 L 326 712 M 300 744 L 282 780 M 300 744 L 318 780" stroke="#1F2F4D" strokeWidth={9} strokeLinecap="round" />
            <path d={`M 330 640 Q 560 560 ${lerp(400, 800, fly)} ${lerp(620, 600, fly)}`} stroke={ORANGE} strokeWidth={7} strokeDasharray="10 10" fill="none" />
            <g transform={`translate(${lerp(400, 800, fly)} ${lerp(620, 600, fly)}) scale(0.9)`}>
              <path d="M -64 0 L 64 0" stroke={INKC} strokeWidth={12} strokeLinecap="round" />
              <rect x={-28} y={-16} width={56} height={30} rx={8} fill={ORANGE} stroke={INKC} strokeWidth={4} />
            </g>
          </g>
          {Array.from({length: 4}).map((_, i) => (
            <rect key={i} x={150} y={860 + i * 40} width={700 * (0.7 + 0.3 * Math.abs(Math.sin(i * 2.1)))} height={12} rx={6} fill="#C9C2AE" />
          ))}
          <Stamp x={600} y={900} text="PROPOSED" k={prog(f, tP - sec(0.1), 0.15, EASE.decel)} size={86} />
          <Label x={540} y={1060} text="NOT YET FINAL" k={prog(f, tP + sec(0.25), 0.25)} size={64} bg="#B3261E" />
        </g>
        <rect x={680} y={1420} width={380} height={28} rx={6} fill={YEL} transform="rotate(-14 870 1434)" />
      </g>
    );
    snow = false;
  }

  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect x={0} y={0} width={W} height={H} fill={NAVY} />
      <g transform={`translate(${540 + truck} 700) scale(${push}) translate(-540 -700)`}>{body}</g>
      {overlay}
      {snow && <Snowfall f={f} />}
      {!pinArt && <g>
        <rect x={130} y={250} width={420} height={64} rx={10} fill="rgba(15,28,46,0.84)" />
        <text x={340} y={298} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48} fill="#E7EEF5" letterSpacing={3}>ILLUSTRATION</text>
      </g>}
    </svg>
  );
};

export default V3Slope;

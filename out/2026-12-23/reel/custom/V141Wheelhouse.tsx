import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World} from '../World';
import type {RScene} from '../World';
import {SETS} from '../sets/sets';
import {PLAN_MIX} from './V141Bank_img';
import {GOLD, ICE, ramp, wf} from './V141Util';
import {Block, Tag} from './V141Common';

// No.141 r2, scene "wheelhouse" (s2-a, s6-a). In s6-a the gold cell lights on "cell", the deckhand
// leans in on "fish", and on "protect" the cell's rock edge lights in ice with ABOUT 78% PRECISE on it.
// A night wheelhouse: window over dark water, the console,
// the chart plotter on its pedestal, and the kit's deckhand rig standing at it (marine work). The set
// is drawn here in the puppet's own world units (feet on y = 0), so the kit's invisible "screen" chip
// (x 700, y -450) is the plotter's centre and the deckhand's taps land on it.
(SETS as any).v141wheelhouse = () => [];

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SX = 700, SY = -450, SW = 250, SH = 180; // plotter screen centre and size, world units

const camFor = (id: string, t: number, push = 0) => {
  if (id === 's2-a') {
    const k = EASE.standard(t);
    return {cx: lerp(560, 600, k), cy: lerp(-262, -300, k), z: lerp(1.38, 1.55, k)};
  }
  // s6-a: over the shoulder, then on "protect" a push onto the plotter (a second composition in the shot)
  const k = EASE.standard(t);
  return {cx: lerp(lerp(600, 630, k), 585, push), cy: lerp(lerp(-400, -420, k), -445, push), z: lerp(lerp(2.25, 2.45, k), 2.85, push)};
};

const V141Wheelhouse: React.FC<Props> = ({film, shot, frame, scene}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const push = id === 's6-a' ? ramp(frame, wf(film, 'l6', 'protect') - 8, 12, EASE.inOut) : 0;
  const c = camFor(id, t, push);
  const cam: Cam = {cx: c.cx, cy: c.cy, zoom: c.z, dolly: 0, panX: 0, panY: 0, roll: 0, focus: 1, aperture: 0};
  const g = `translate(${540 - c.cx * c.z} ${960 - c.cy * c.z}) scale(${c.z})`;
  // window at a little depth: moves less than the console
  const zw = c.z * 0.9;
  const gw = `translate(${540 - c.cx * zw} ${960 - (c.cy - 40) * zw}) scale(${zw})`;

  const on = id === 's2-a' ? ramp(frame, wf(film, 'l2', 'get'), 10) : 1;
  const bloom = id === 's2-a' ? Math.max(0, 1 - Math.abs(frame - wf(film, 'l2', 'get') - 4) / 14) : 0;
  const f30 = id === 's6-a' ? wf(film, 'l6', 'cell') : 1e9;
  const fpro = id === 's6-a' ? wf(film, 'l6', 'protect') : 1e9;
  const cellOn = ramp(frame, f30, 6);
  const ringOn = ramp(frame, fpro - 6, 6);
  const glint = (i: number) => 0.25 + 0.25 * Math.sin(frame / 9 + i * 1.7);
  // cell on the plotter: the screen shows PLAN_MIX (300 m); the 30 m cell at its centre
  const cell = SH * 0.1;

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'linear-gradient(180deg, #0B1624 0%, #08111C 55%, #05090F 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="v141sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#0A1A2E" />
            <stop offset="0.48" stopColor="#13304A" />
            <stop offset="0.5" stopColor="#061524" />
            <stop offset="1" stopColor="#030B14" />
          </linearGradient>
          <radialGradient id="v141glow" cx="0.5" cy="0.5" r="0.5">
            <stop offset="0" stopColor="#5AC8F0" stopOpacity="0.55" />
            <stop offset="1" stopColor="#5AC8F0" stopOpacity="0" />
          </radialGradient>
          <clipPath id="v141scr"><rect x={SX - SW / 2} y={SY - SH / 2} width={SW} height={SH} rx={6} /></clipPath>
        </defs>
        <g transform={gw}>
          <rect x={60} y={-900} width={1060} height={380} fill="url(#v141sky)" />
          {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
            <ellipse key={i} cx={140 + i * 120 + ((frame * 0.6 + i * 37) % 60)} cy={-690 + (i % 3) * 30} rx={26 + (i % 2) * 14} ry={2.2}
              fill="#9FC7D6" opacity={glint(i) * 0.6} />
          ))}
          {/* window frame and mullions */}
          <rect x={60} y={-900} width={1060} height={380} fill="none" stroke="#18222E" strokeWidth={26} />
          {[330, 600, 870].map((x) => <rect key={x} x={x - 10} y={-900} width={20} height={380} fill="#18222E" />)}
        </g>
        <g transform={g}>
          {/* console along the back wall */}
          <rect x={-200} y={-330} width={1500} height={600} fill="#111A24" />
          <rect x={-200} y={-336} width={1500} height={12} fill="#2A3644" />
          <rect x={120} y={-300} width={150} height={70} rx={6} fill="#0A1018" stroke="#2A3644" strokeWidth={3} />
          {[0, 1, 2].map((i) => <circle key={i} cx={150 + i * 45} cy={-265} r={9} fill="#1E2A36" stroke="#3A4756" strokeWidth={2} />)}
          <circle cx={290} cy={-300} r={4} fill="#3CE6B4" opacity={0.7} />
          <circle cx={310} cy={-300} r={4} fill="#E0863A" opacity={0.5} />
          {/* plotter on its pedestal */}
          <rect x={SX - 18} y={SY + SH / 2} width={36} height={-SY - SH / 2 - 330} fill="#1A2430" />
          <rect x={SX - SW / 2 - 16} y={SY - SH / 2 - 16} width={SW + 32} height={SH + 32} rx={14} fill="#0E141B" stroke="#2A3644" strokeWidth={3} />
          <rect x={SX - SW / 2} y={SY - SH / 2} width={SW} height={SH} rx={6} fill="#02060A" />
          <g clipPath="url(#v141scr)" opacity={on}>
            <image href={PLAN_MIX} x={SX - SW / 2} y={SY - SH / 2 - (SW - SH) / 2} width={SW} height={SW} preserveAspectRatio="none" opacity={0.92} />
            <rect x={SX - SW / 2} y={SY - SH / 2} width={SW} height={SH} fill="#06192A" opacity={0.25} />
            {Array.from({length: 11}, (_, i) => (
              <line key={i} x1={SX - SW / 2 + i * cell + (SW / 2 - 5 * cell - cell / 2) % cell} y1={SY - SH / 2}
                x2={SX - SW / 2 + i * cell + (SW / 2 - 5 * cell - cell / 2) % cell} y2={SY + SH / 2} stroke={ICE} strokeWidth={0.6} opacity={0.35} />
            ))}
            <path d={`M ${SX - 6} ${SY - SH / 2 + 10} l 6 -10 l 6 10 z`} fill="#F4F8FF" opacity={0.8} />
          </g>
          <circle cx={SX} cy={SY} r={300} fill="url(#v141glow)" opacity={0.35 * on + 0.6 * bloom} />
        </g>
      </svg>
      <World sc={scene} f={frame} cam={cam} angle={'front'} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, pointerEvents: 'none'}}>
        <g transform={g}>
          {/* gold 30 m cell lights on "30", ice boundary rings it on "protect" */}
          {cellOn > 0 && (
            <rect x={SX - cell / 2} y={SY - cell / 2} width={cell} height={cell} fill={GOLD} fillOpacity={0.25 * cellOn}
              stroke={GOLD} strokeWidth={2.2} opacity={cellOn} />
          )}
          {ringOn > 0 && (
            <line x1={SX + cell / 2} y1={SY - cell / 2} x2={SX + cell / 2} y2={SY - cell / 2 + cell * ringOn} stroke={ICE} strokeWidth={2.6} strokeLinecap="round" />
          )}
          <circle cx={SX} cy={SY} r={420} fill="url(#v141glow)" opacity={0.18 * on + 0.25 * bloom} style={{mixBlendMode: 'screen'}} />
        </g>
        {id === 's6-a' && ringOn > 0 && (
          <g>
            <line x1={800} y1={566} x2={540 + (SX + cell / 2 - c.cx) * c.z} y2={960 + (SY - c.cy) * c.z} stroke={ICE} strokeWidth={3} opacity={0.85 * ringOn} />
            <Block lines={[{text: 'ABOUT 78%', size: 94}, {text: 'PRECISE', size: 94}]} x={870} top={350} f={frame} by={fpro} dur={6} anchor="end" />
          </g>
        )}
        <Tag text="ILLUSTRATION" />
      </svg>
    </div>
  );
};
export default V141Wheelhouse;
